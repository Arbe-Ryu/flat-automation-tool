-- 0006_rls_policies.sql  (PRD 14-3) — 모든 표에 RLS. service_role(서버 전용 키)은 RLS를 우회한다.
create extension if not exists pgcrypto;

-- 헬퍼: 부모 버전이 DRAFT 인가 (security definer: style_versions RLS와 무관하게 판정)
create or replace function version_editable(v uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((select status = 'DRAFT' from style_versions where id = v), false);
$$;

-- 1) 조직·사람
alter table organizations enable row level security;
create policy org_sel on organizations for select using (is_member(id));
create policy org_upd on organizations for update using (has_role(id, array['owner']::member_role[]));
-- insert 는 가입 트리거 handle_new_user() (security definer) 만

alter table profiles enable row level security;
create policy prof_sel on profiles for select using (
  id = auth.uid() or exists (select 1 from memberships a join memberships b on a.org_id = b.org_id
                             where a.user_id = auth.uid() and b.user_id = profiles.id));
create policy prof_upd on profiles for update using (id = auth.uid()) with check (id = auth.uid());

alter table memberships enable row level security;
create policy mem_sel on memberships for select using (is_member(org_id));
create policy mem_ins on memberships for insert with check (has_role(org_id, array['owner']::member_role[]));
create policy mem_upd on memberships for update using (has_role(org_id, array['owner']::member_role[]));
create policy mem_del on memberships for delete using (has_role(org_id, array['owner']::member_role[]) and user_id <> auth.uid());

alter table org_settings enable row level security;
create policy set_sel on org_settings for select using (is_member(org_id));
create policy set_ins on org_settings for insert with check (has_role(org_id, array['owner']::member_role[]));
create policy set_upd on org_settings for update using (has_role(org_id, array['owner']::member_role[]));

-- 2) 스타일·버전
alter table styles enable row level security;
create policy sty_sel on styles for select using (is_member(org_id));
create policy sty_ins on styles for insert with check (has_role(org_id, array['owner','editor','approver']::member_role[]));
create policy sty_upd on styles for update using (has_role(org_id, array['owner','editor','approver']::member_role[]));
-- delete 없음: 보관은 archived_at update

alter table style_versions enable row level security;
create policy ver_sel on style_versions for select using (is_member(org_id));
create policy ver_ins on style_versions for insert with check (
  has_role(org_id, array['owner','editor','approver']::member_role[]) and status = 'DRAFT');
create policy ver_upd on style_versions for update
  using (has_role(org_id, array['owner','editor','approver']::member_role[]) and status = 'DRAFT')
  with check (status = 'DRAFT');           -- 상태 전이는 submit_version / approve_version 함수만

-- 3) 버전 하위 표: 읽기 = 구성원, 쓰기 = editor+ 이고 부모 버전이 DRAFT
do $$ declare t text; begin
  foreach t in array array['field_values','custom_sections','flats','poms','bom_items','seam_specs',
                           'label_specs','colorways','sample_requests'] loop
    execute format('alter table %I enable row level security', t);
    execute format('create policy %I on %I for select using (is_member(org_id))', t||'_sel', t);
    execute format('create policy %I on %I for insert with check (has_role(org_id, array[''owner'',''editor'',''approver'']::member_role[]) and version_editable(version_id))', t||'_ins', t);
    execute format('create policy %I on %I for update using (has_role(org_id, array[''owner'',''editor'',''approver'']::member_role[]) and version_editable(version_id))', t||'_upd', t);
    execute format('create policy %I on %I for delete using (has_role(org_id, array[''owner'',''editor'',''approver'']::member_role[]) and version_editable(version_id))', t||'_del', t);
  end loop; end $$;

-- 코멘트: 모든 구성원(viewer 포함)이 어느 상태의 버전에도 작성, 본인 것만 수정·삭제
alter table comments enable row level security;
create policy com_sel on comments for select using (is_member(org_id));
create policy com_ins on comments for insert with check (is_member(org_id) and author_id = auth.uid());
create policy com_upd on comments for update using (author_id = auth.uid());
create policy com_del on comments for delete using (author_id = auth.uid());

-- 검사 결과·내보내기·분석 작업·업로드: 읽기 = 구성원, 생성 = editor+, 상태 갱신은 서버(service_role)
do $$ declare t text; begin
  foreach t in array array['checks','compliance_results','exports','analysis_jobs','assets'] loop
    execute format('alter table %I enable row level security', t);
    execute format('create policy %I on %I for select using (is_member(org_id))', t||'_sel', t);
    execute format('create policy %I on %I for insert with check (has_role(org_id, array[''owner'',''editor'',''approver'']::member_role[]))', t||'_ins', t);
  end loop; end $$;
create policy assets_del on assets for delete using (has_role(org_id, array['owner','editor','approver']::member_role[]));

-- 감사 로그: 읽기만. 쓰기는 audit_row_change() 트리거(security definer)
alter table tech_pack_audit_logs enable row level security;
create policy audit_sel on tech_pack_audit_logs for select using (is_member(org_id));

-- 4) 표준(org_id null) + 조직 사용자 정의가 섞인 표: 읽기 = 표준 또는 내 조직, 쓰기 = 내 조직 owner
do $$ declare t text; begin
  foreach t in array array['field_definitions','garment_templates','size_charts','seam_type_presets','compliance_rules'] loop
    execute format('alter table %I enable row level security', t);
    execute format('create policy %I on %I for select using (org_id is null or is_member(org_id))', t||'_sel', t);
    execute format('create policy %I on %I for insert with check (org_id is not null and has_role(org_id, array[''owner'']::member_role[]))', t||'_ins', t);
    execute format('create policy %I on %I for update using (org_id is not null and has_role(org_id, array[''owner'']::member_role[]))', t||'_upd', t);
    execute format('create policy %I on %I for delete using (org_id is not null and has_role(org_id, array[''owner'']::member_role[]))', t||'_del', t);
  end loop; end $$;

-- 5) org_id 가 없는 전역 참조 표: 로그인 사용자 읽기 전용, 쓰기는 service_role(시드·관리 스크립트)
do $$ declare t text; begin
  foreach t in array array['glossary_terms','stitch_types','checklist_items'] loop
    execute format('alter table %I enable row level security', t);
    execute format('create policy %I on %I for select to authenticated using (true)', t||'_sel', t);
  end loop; end $$;
alter table size_chart_rows enable row level security;
create policy scr_sel on size_chart_rows for select using (
  exists (select 1 from size_charts c where c.id = chart_id and (c.org_id is null or is_member(c.org_id))));

-- 6) Storage: bucket 'assets', 경로 첫 세그먼트 = org_id
create policy assets_obj_sel on storage.objects for select
  using (bucket_id = 'assets' and is_member(((storage.foldername(name))[1])::uuid));
create policy assets_obj_ins on storage.objects for insert
  with check (bucket_id = 'assets' and has_role(((storage.foldername(name))[1])::uuid, array['owner','editor','approver']::member_role[]));
create policy assets_obj_del on storage.objects for delete
  using (bucket_id = 'assets' and has_role(((storage.foldername(name))[1])::uuid, array['owner','editor','approver']::member_role[]));
