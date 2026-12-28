-- 0007_functions_triggers.sql  (PRD 14-3, 21장)

-- (1) 승인 버전 잠금: 부모 버전이 DRAFT 가 아니면 하위 표 쓰기 거부 (service_role 포함)
create or replace function block_approved_edit() returns trigger
language plpgsql set search_path = public as $$
declare v uuid := coalesce(new.version_id, old.version_id); s version_status;
begin
  if tg_op = 'DELETE' and current_setting('app.cascade_delete', true) = 'on' then return old; end if;
  select status into s from style_versions where id = v;
  if s is distinct from 'DRAFT' then
    raise exception 'VERSION_LOCKED' using errcode = 'P0001', detail = format('version %s is %s', v, s);
  end if;
  return coalesce(new, old);
end $$;

-- style_versions 자체: DRAFT 가 아닌 행은 상태 전이 함수(app.allow_status_change=on)만 바꿀 수 있다
create or replace function block_version_edit() returns trigger
language plpgsql set search_path = public as $$
begin
  if old.status <> 'DRAFT' and current_setting('app.allow_status_change', true) is distinct from 'on' then
    raise exception 'VERSION_LOCKED' using errcode = 'P0001', detail = format('version %s is %s', old.id, old.status);
  end if;
  if new.status <> old.status and current_setting('app.allow_status_change', true) is distinct from 'on' then
    raise exception 'STATUS_CHANGE_VIA_FUNCTION_ONLY' using errcode = 'P0001';
  end if;
  return new;
end $$;
create trigger trg_block_version_edit before update on style_versions for each row execute function block_version_edit();

-- (2) 감사 로그: 바뀐 열마다 한 줄. 같은 사용자·같은 경로 60초 안 연속 변경은 한 줄로 합침(처음 old, 마지막 new)
create or replace function audit_row_change() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  o jsonb := case when tg_op <> 'INSERT' then to_jsonb(old) end;
  n jsonb := case when tg_op <> 'DELETE' then to_jsonb(new) end;
  r jsonb := coalesce(n, o);
  v uuid := (r->>'version_id')::uuid;
  sid uuid; base text; k text; pk text; path text; ov jsonb; nv jsonb;
  actor uuid := auth.uid(); reason text := nullif(current_setting('app.change_reason', true), '');
  act text := lower(tg_op); hit bigint;
begin
  select style_id into sid from style_versions where id = v;
  base := case tg_table_name
            when 'field_values' then 'fields.' || (r->>'field_key')
            when 'flats' then 'flats'
            when 'poms' then 'poms[' || (r->>'code') || ']'
            else tg_table_name || '[' || (r->>'id') || ']' end;
  for k in select jsonb_object_keys(coalesce(n, o)) loop
    continue when k in ('id','org_id','version_id','updated_at','updated_by','geometry','svg_front','svg_back','rule_results');
    ov := o->k; nv := n->k;
    continue when tg_op = 'UPDATE' and ov is not distinct from nv;
    if k = 'params' and tg_table_name = 'flats' then          -- 파라미터는 키 단위
      for pk in select jsonb_object_keys(coalesce(nv,'{}'::jsonb) || coalesce(ov,'{}'::jsonb)) loop
        continue when (ov->pk) is not distinct from (nv->pk);
        perform audit_put(r, sid, v, actor, act, 'flats.params.' || pk, ov->pk, nv->pk, reason);
      end loop;
      continue;
    end if;
    path := case when tg_table_name = 'field_values' and k = 'value' then base else base || '.' || k end;
    perform audit_put(r, sid, v, actor, act, path, ov, nv, reason);
  end loop;
  return null;
end $$;

create or replace function audit_put(r jsonb, sid uuid, v uuid, actor uuid, act text, path text, ov jsonb, nv jsonb, reason text)
returns void language plpgsql security definer set search_path = public as $$
declare hit bigint;
begin
  if act = 'update' then
    select id into hit from tech_pack_audit_logs
     where version_id = v and field_path = path and actor_id is not distinct from actor and action = 'update'
       and created_at > now() - interval '60 seconds' order by id desc limit 1;
    if hit is not null then
      update tech_pack_audit_logs set new_value = nv, change_reason = coalesce(reason, change_reason) where id = hit;
      return;
    end if;
  end if;
  insert into tech_pack_audit_logs (org_id, style_id, version_id, actor_id, action, field_path, old_value, new_value, change_reason)
  values ((r->>'org_id')::uuid, sid, v, actor, act, path, ov, nv, reason);
end $$;

do $$ declare t text; begin
  foreach t in array array['field_values','custom_sections','flats','poms','bom_items','seam_specs','label_specs','colorways','sample_requests'] loop
    execute format('create trigger trg_block before insert or update or delete on %I for each row execute function block_approved_edit()', t);
    execute format('create trigger trg_audit after insert or update or delete on %I for each row execute function audit_row_change()', t);
  end loop; end $$;

-- (3) 상태 전이: 검토 요청 / 승인 (한 트랜잭션, 실패 시 예외 → API 422/403/409)
create or replace function submit_version(v uuid) returns version_status
language plpgsql security definer set search_path = public as $$
declare sv style_versions; red int;
begin
  select * into sv from style_versions where id = v for update;
  if sv.id is null or not has_role(sv.org_id, array['owner','editor','approver']::member_role[]) then raise exception 'FORBIDDEN' using errcode='42501'; end if;
  if sv.status <> 'DRAFT' then raise exception 'INVALID_STATE' using errcode='P0001'; end if;
  select red_count into red from checks where version_id = v order by run_at desc limit 1;
  if red is null or red > 0 then raise exception 'RED_NOT_ZERO' using errcode='P0001', detail = coalesce(red::text,'no check run'); end if;
  perform set_config('app.allow_status_change','on', true);
  update style_versions set status = 'IN_REVIEW', submitted_at = now() where id = v;
  perform set_config('app.allow_status_change','off', true);
  insert into tech_pack_audit_logs (org_id, style_id, version_id, actor_id, action, field_path, old_value, new_value)
  values (sv.org_id, sv.style_id, v, auth.uid(), 'status_change', 'style_versions.status', to_jsonb('DRAFT'::text), to_jsonb('IN_REVIEW'::text));
  return 'IN_REVIEW';
end $$;

create or replace function approve_version(v uuid, signature_name text) returns text
language plpgsql security definer set search_path = public as $$
declare sv style_versions; red int; errs int; prev uuid; new_minor int;
begin
  select * into sv from style_versions where id = v for update;
  if sv.id is null or not has_role(sv.org_id, array['owner','approver']::member_role[]) then raise exception 'FORBIDDEN' using errcode='42501'; end if;
  if sv.status <> 'IN_REVIEW' then raise exception 'INVALID_STATE' using errcode='P0001'; end if;
  if coalesce(trim(signature_name),'') = '' then raise exception 'SIGNATURE_REQUIRED' using errcode='P0001'; end if;
  -- ① 빨강 0 (최신 checks)
  select red_count into red from checks where version_id = v order by run_at desc limit 1;
  if red is null or red > 0 then raise exception 'RED_NOT_ZERO' using errcode='P0001'; end if;
  -- ② 규칙 엔진 error 0 (최신 compliance_results)
  select count(*) into errs from (select violations from compliance_results where version_id = v order by run_at desc limit 1) c,
         jsonb_array_elements(c.violations) x where x->>'severity' = 'error';
  if not exists (select 1 from compliance_results where version_id = v) then raise exception 'COMPLIANCE_NOT_RUN' using errcode='P0001'; end if;
  if errs > 0 then raise exception 'COMPLIANCE_VIOLATION' using errcode='P0001', detail = errs::text; end if;
  perform set_config('app.allow_status_change','on', true);
  -- ③ 기존 ACTIVE_APPROVED → SUPERSEDED
  update style_versions set status = 'SUPERSEDED' where style_id = sv.style_id and status = 'ACTIVE_APPROVED' returning id into prev;
  -- ④ 대상 → ACTIVE_APPROVED, minor 확정: 같은 major 의 다른 버전 최대 minor + 1 (v1.0 초안 → v1.1)  // DECISION(Q5)
  select coalesce(max(minor), 0) + 1 into new_minor from style_versions where style_id = sv.style_id and major = sv.major and id <> v;
  update style_versions set status = 'ACTIVE_APPROVED', minor = greatest(new_minor, sv.minor), approved_at = now(), approved_by = auth.uid() where id = v;
  perform set_config('app.allow_status_change','off', true);
  -- ⑤ 감사 로그
  insert into tech_pack_audit_logs (org_id, style_id, version_id, actor_id, action, field_path, old_value, new_value, change_reason)
  values (sv.org_id, sv.style_id, v, auth.uid(), 'approve', 'style_versions.status', to_jsonb('IN_REVIEW'::text), to_jsonb('ACTIVE_APPROVED'::text), 'signed: ' || signature_name);
  if prev is not null then
    insert into tech_pack_audit_logs (org_id, style_id, version_id, actor_id, action, field_path, old_value, new_value)
    values (sv.org_id, sv.style_id, prev, auth.uid(), 'status_change', 'style_versions.status', to_jsonb('ACTIVE_APPROVED'::text), to_jsonb('SUPERSEDED'::text));
  end if;
  return (select label from style_versions where id = v);
end $$;

-- (4) 가입 시 프로필·조직·owner 멤버십 생성 (T02)
create or replace function handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
declare o uuid;
begin
  insert into profiles (id, display_name) values (new.id, split_part(coalesce(new.email,''),'@',1));
  insert into organizations (name) values (coalesce(new.email,'org')) returning id into o;
  insert into memberships (org_id, user_id, role) values (o, new.id, 'owner');
  return new;
end $$;
create trigger on_auth_user_created after insert on auth.users for each row execute function handle_new_user();

-- 권한: 함수는 로그인 사용자만, 표는 Supabase 기본 grant + RLS
revoke all on function submit_version(uuid), approve_version(uuid, text), audit_put(jsonb,uuid,uuid,uuid,text,text,jsonb,jsonb,text) from public;
grant execute on function submit_version(uuid), approve_version(uuid, text) to authenticated;
grant usage on schema public to anon, authenticated, service_role;
grant select, insert, update, delete on all tables in schema public to authenticated, service_role;
grant usage, select on all sequences in schema public to authenticated, service_role;
grant select, insert, delete on storage.objects to authenticated;
