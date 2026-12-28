## 14. 데이터베이스 (Supabase Postgres DDL + RLS)

### 14-1. 설계 원칙
- 통합 보고서의 4대 모듈을 표로 나눈다: ① 스타일 기본·버전, ② 치수·그레이딩(poms, size_charts), ③ 자재(bom_items), ④ 봉제(seam_specs). 도식은 ⑤ flats 모듈로 추가.
- **버전 단위 복제.** 편집은 항상 DRAFT 버전에서 한다. 승인된 버전은 읽기 전용(트리거로 차단). 새 수정은 승인 버전을 복제한 새 DRAFT에서 시작한다.
- 모든 표에 `org_id uuid not null`과 RLS. 헬퍼 `is_member(org_id)`, `has_role(org_id, roles[])`.
- 숫자 치수는 `numeric(7,2)` cm. 섬유 비율은 `numeric(5,2)`.
- 2·3차 대비 컬럼은 미리 만든다: `vendor_ack_*`, `external_ref`(PLM/ERP), `illustrator_sync_*`.

### 14-2. DDL

```sql
-- 0001_core.sql
create extension if not exists pgcrypto;

create table organizations (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  default_ui_locale text not null default 'ko' check (default_ui_locale in ('ko','en')),
  created_at timestamptz not null default now()
);

create table profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  display_name text,
  ui_locale text not null default 'ko' check (ui_locale in ('ko','en')),
  created_at timestamptz not null default now()
);

create type member_role as enum ('owner','editor','approver','viewer','vendor');
create table memberships (
  org_id uuid not null references organizations(id) on delete cascade,
  user_id uuid not null references profiles(id) on delete cascade,
  role member_role not null,
  vendor_id uuid,                                  -- 2차: 공장 포털
  primary key (org_id, user_id)
);

create or replace function is_member(o uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from memberships m where m.org_id = o and m.user_id = auth.uid());
$$;
create or replace function has_role(o uuid, r member_role[]) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from memberships m where m.org_id = o and m.user_id = auth.uid() and m.role = any(r));
$$;

create table styles (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  style_no text not null,
  name jsonb not null default '{}',                -- {ko,en}
  category text not null,                          -- 템플릿 category
  season text,
  target_markets text[] not null default '{}',     -- ISO 3166-1 alpha-2 ('KR','US')
  factory_country text,                            -- ISO alpha-2
  factory_locale text check (factory_locale in ('ko','en')),
  external_ref jsonb,                              -- 3차 PLM/ERP
  archived_at timestamptz,
  created_by uuid references profiles(id),
  created_at timestamptz not null default now(),
  unique (org_id, style_no)
);

create type version_status as enum ('DRAFT','IN_REVIEW','ACTIVE_APPROVED','SUPERSEDED','ARCHIVED');
create table style_versions (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  style_id uuid not null references styles(id) on delete cascade,
  major int not null default 1,                    -- 샘플 단계 변경 시 +1 (21장)
  minor int not null default 0,                    -- 체크포인트·발행 시 +1
  label text generated always as ('v' || major || '.' || minor) stored,
  sample_stage text,                               -- proto, fit, size_set, pp, top
  status version_status not null default 'DRAFT',
  parent_version_id uuid references style_versions(id),
  change_summary jsonb,                            -- {ko,en}
  submitted_at timestamptz, approved_at timestamptz, approved_by uuid references profiles(id),
  vendor_ack_required boolean not null default false,   -- 2차
  created_by uuid references profiles(id),
  created_at timestamptz not null default now(),
  unique (style_id, major, minor)
);
create unique index one_active_per_style on style_versions(style_id) where status = 'ACTIVE_APPROVED';

create table field_definitions (                   -- 시드 103행 + 조직 사용자 정의
  id uuid primary key default gen_random_uuid(),
  org_id uuid references organizations(id),        -- null = 표준
  field_key text not null,                         -- 'bom.main_fabric'
  legacy_id text,                                  -- 'F06-01'
  step int not null check (step between 1 and 16),
  label jsonb not null,                            -- {ko,en}
  data_type text not null,                         -- 6장 타입
  required text not null check (required in ('required','conditional','optional')),
  default_status text not null,
  author_role text,
  validation jsonb,                                -- 19장 규칙 참조
  include_in_export boolean not null default true,
  sort_order int not null,
  unique (org_id, field_key)
);

create table field_values (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  field_key text not null,
  value jsonb,
  text_i18n jsonb,                                 -- {ko,en}
  status text not null check (status in ('confirmed','factory_proposal','on_hold','not_applicable')),
  source text not null default 'user' check (source in ('user','ai','template_default','computed','vendor')),
  confidence text check (confidence in ('high','medium','low')),
  owner_id uuid references profiles(id), due_date date, na_reason text,
  updated_by uuid references profiles(id), updated_at timestamptz not null default now(),
  unique (version_id, field_key),
  check (status not in ('on_hold','factory_proposal') or (owner_id is not null and due_date is not null) or source = 'ai'),
  check (status <> 'not_applicable' or na_reason is not null)
);

create table custom_sections (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  step int not null, title jsonb not null, rows jsonb not null default '[]', sort_order int not null default 0
);

create table assets (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  style_id uuid not null references styles(id) on delete cascade,
  kind text not null check (kind in ('design_upload','reference','sample_photo','swatch','artwork','export')),
  input_type text check (input_type in ('illustration','worn_photo','flat_lay','existing_flat')),
  storage_path text not null,                      -- bucket 'assets/{org}/{style}/{uuid}.{ext}'
  mime text not null, bytes int not null, width_px int, height_px int,
  created_by uuid references profiles(id), created_at timestamptz not null default now()
);

-- 0002_flats.sql
create table garment_templates (
  id text primary key,                             -- 'shirt_basic'
  org_id uuid references organizations(id),        -- null = 시스템
  version text not null,
  category text not null,
  definition jsonb not null,                       -- GarmentTemplate (13-2)
  is_active boolean not null default true
);

create table flats (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  template_id text not null references garment_templates(id),
  template_version text not null,
  params jsonb not null,                           -- ParamValues (실제 cm)
  param_meta jsonb not null default '{}',          -- 키별 {status, source, confidence, locked}
  geometry jsonb,                                  -- Geometry 캐시
  svg_front text, svg_back text,                   -- 캐시 (cm 좌표 SVG)
  annotation_pins jsonb not null default '[]',     -- 콜아웃 [{id, x, y, target, text_i18n, star}]
  colorway_mappings jsonb not null default '[]',
  artwork_specs jsonb not null default '[]',
  rule_results jsonb not null default '[]',        -- DR 검사 결과
  illustrator_sync_at timestamptz,                 -- 3차
  updated_at timestamptz not null default now(),
  unique (version_id)
);

-- 0003_measure.sql
create table poms (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  code text not null, label jsonb not null, how_to_measure jsonb,
  base_value_cm numeric(7,2), tol_plus_cm numeric(4,2), tol_minus_cm numeric(4,2),
  grade_rules jsonb not null default '{}',         -- {"S":-2,"L":2}
  linked_param text,                               -- flats.params 키
  status text not null default 'factory_proposal', source text not null default 'computed',
  sort_order int not null default 0,
  unique (version_id, code)
);
create table size_charts (
  id uuid primary key default gen_random_uuid(),
  org_id uuid references organizations(id),
  system text not null,                            -- 'KR_KS_K0051','US_ASTM_D5585','JP_JIS_L4005','EU_EN13402','BRAND'
  label jsonb not null, base_size text not null, sizes text[] not null,
  source_url text, verified boolean not null default false
);
create table size_chart_rows (
  chart_id uuid not null references size_charts(id) on delete cascade,
  size text not null, body jsonb not null,         -- {"height":160,"bust":84,...} cm
  primary key (chart_id, size)
);

-- 0004_bom_seam.sql
create table bom_items (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  kind text not null check (kind in ('fabric','trim','label','packaging')),
  name jsonb not null, supplier text, supplier_ref text, color text,
  placement text[] not null default '{}',
  composition jsonb,                               -- FiberComponent[]
  gsm numeric(6,1), cuttable_width_cm numeric(6,1), yarn_count text, construction text,
  consumption_net numeric(10,3), consumption_gross numeric(10,3), consumption_unit text check (consumption_unit in ('m','yd','ea','kg')),
  loss_pct numeric(5,2), lead_time_days int, unit_price numeric(12,4), currency text,
  status text not null default 'factory_proposal', sort_order int not null default 0
);
create table stitch_types (                        -- ISO 4915 참조 (시드)
  code int primary key,                            -- 101 … 607
  class int not null check (class in (100,200,300,400,500,600)),
  label jsonb not null
);
create table seam_type_presets (                   -- 통합 보고서 7종 → 관리자 편집
  id text primary key,                             -- 'plain','french','flat_felled','bound','lapped','flatlock','bonded'
  org_id uuid references organizations(id),
  label jsonb not null, iso_seam_class int check (iso_seam_class between 1 and 8),
  default_stitch_type int references stitch_types(code),
  notes jsonb, verified boolean not null default false
);
create table seam_specs (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  location_callout text not null, location_label jsonb,
  preset_id text references seam_type_presets(id),
  iso_seam_class int check (iso_seam_class between 1 and 8),
  iso_seam_code text check (iso_seam_code ~ '^[1-8]\.[0-9]{2}\.[0-9]{2}$'),
  stitch_type int references stitch_types(code),
  spi numeric(4,1), stitches_per_cm numeric(4,1),
  seam_allowance_cm numeric(4,2), topstitch_width_cm numeric(4,2), topstitch_rows int,
  thread text, needle text, machine_example text, notes jsonb,
  sop jsonb,                                       -- 자동 생성 {ko,en}
  status text not null default 'factory_proposal', sort_order int not null default 0
);

-- 0005_compliance_workflow.sql
create table org_settings (                        -- [설정값] 모음: SPI 범위, RN 정규식, 용지 순서, AI 상한 …
  org_id uuid primary key references organizations(id) on delete cascade,
  settings jsonb not null default '{}',
  updated_at timestamptz not null default now()
);
create table label_specs (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  market text not null,                            -- 'KR','US'
  fiber_content jsonb not null default '[]',       -- FiberComponent[]
  country_of_origin text,                          -- ISO alpha-2
  origin_qualifier text,                           -- 'made_in','made_in_usa_of_imported', ...
  responsible_type text check (responsible_type in ('rn','company_name')),
  rn text, company_name text,
  label_position text,                             -- 'inside_center_neck','near_center_neck_label','side_seam', ...
  origin_on_front boolean,
  care_codes text[] not null default '{}',
  hts_code text,                                   -- 양말 등
  extra jsonb not null default '{}'
);
create table compliance_rules (
  id text primary key,                             -- 'US-303-16-ORDER'
  org_id uuid references organizations(id),
  market text not null, pack_version text not null,
  severity text not null check (severity in ('error','warning','info')),
  expr jsonb not null,                             -- 19-3 규칙 DSL
  message jsonb not null,                          -- {ko,en}
  source_url text, checked_at date, verified boolean not null default false,
  is_active boolean not null default true
);
create table compliance_results (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  run_at timestamptz not null default now(),
  violations jsonb not null default '[]', pack_versions jsonb not null
);
create table colorways (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  code text not null, name jsonb, standard text, lab_dip jsonb, approval text, sort_order int default 0
);
create table comments (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  target text not null,                            -- 'pom:A', 'callout:F03', 'field:bom.main_fabric'
  body text not null, author_id uuid references profiles(id), resolved_at timestamptz,
  created_at timestamptz not null default now()
);
create table sample_requests (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  stage text not null, round int not null default 1, decisions jsonb, dates jsonb, cost numeric(12,2), currency text,
  measurements jsonb,                              -- {pom_code: actual_cm}
  verdict text check (verdict in ('approved','approved_with_changes','rejected'))
);
create table checklist_items (                     -- K01~K22 시드
  id text primary key, label jsonb not null, owner_role text, mode text not null check (mode in ('auto','manual')),
  rule jsonb                                       -- auto 판정식 (JSONLogic)
);
create table checks (                              -- STEP 16 신호등 스냅샷
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  run_at timestamptz not null default now(), per_step jsonb not null, checklist jsonb not null default '{}', -- {K01:'green',…}
  red_count int not null, amber_count int not null
);
create table exports (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id),
  format text not null check (format in ('pdf','png')),
  page_set text not null, doc_locale text not null check (doc_locale in ('ko','en','ko+en')),
  paper text not null, watermark text,             -- 'DRAFT' 또는 null
  status text not null default 'queued' check (status in ('queued','running','done','failed','blocked')),
  storage_path text, error jsonb, created_by uuid references profiles(id), created_at timestamptz not null default now()
);
create table analysis_jobs (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  style_id uuid not null references styles(id),
  asset_ids uuid[] not null, template_id text, base_size text,
  status text not null default 'queued' check (status in ('queued','running','done','failed')),
  result jsonb, error jsonb, cost_usd numeric(8,4),
  created_at timestamptz not null default now(), finished_at timestamptz
);
create table tech_pack_audit_logs (                -- 통합 보고서 요구
  id bigint generated always as identity primary key,
  org_id uuid not null references organizations(id),
  style_id uuid not null references styles(id),
  version_id uuid references style_versions(id),
  actor_id uuid references profiles(id),
  action text not null,                            -- 'update','create','delete','approve','export','status_change'
  field_path text,                                 -- 'flats.params.sleeve_length', 'bom_items[<id>].gsm'
  old_value jsonb, new_value jsonb,
  change_reason text,
  created_at timestamptz not null default now()
);
create index on tech_pack_audit_logs (style_id, created_at desc);
create table glossary_terms (                      -- KR↔EN 용어 매트릭스
  key text primary key,                            -- 'construction.topstitch'
  ko text not null, ko_field text,                 -- 현장 용어 (예: 스티치)
  en text not null, ja text, iso_ref text, definition jsonb, data_type text
);
```

### 14-3. RLS 규칙

```sql
-- 모든 org 소유 표에 같은 패턴 적용 (마이그레이션에서 반복 생성)
alter table styles enable row level security;
create policy sel on styles for select using (is_member(org_id));
create policy ins on styles for insert with check (has_role(org_id, array['owner','editor','approver']::member_role[]));
create policy upd on styles for update using (has_role(org_id, array['owner','editor','approver']::member_role[]));
-- 버전 하위 표(field_values, flats, poms, bom_items, seam_specs, label_specs, colorways …):
-- update/insert/delete 는 부모 버전 status = 'DRAFT' 일 때만 허용
create or replace function version_editable(v uuid) returns boolean language sql stable as $$
  select status = 'DRAFT' from style_versions where id = v;
$$;
create policy upd on field_values for update
  using (has_role(org_id, array['owner','editor','approver']::member_role[]) and version_editable(version_id));
-- 승인: approver/owner 만. API(서버)에서 상태 전이 함수 approve_version(v) 를 호출 (security definer)
-- 감사 로그: insert 는 트리거만 (사용자 직접 insert 금지), select 는 is_member
-- vendor(2차): status = 'ACTIVE_APPROVED' 이고 memberships.vendor_id 가 styles 의 배정 공장과 같을 때만 select
-- storage: bucket 'assets' 경로 첫 세그먼트 = org_id, 정책 is_member((storage.foldername(name))[1]::uuid)
```

- 트리거 `audit_row_change()`를 버전 하위 표에 걸어 변경 열마다 `tech_pack_audit_logs`에 한 줄씩 남긴다. `change_reason`은 요청 헤더 `x-change-reason`을 `set_config('app.change_reason', …, true)`로 넘겨 받는다.
- 트리거 `block_approved_edit()`: 부모 버전이 DRAFT가 아니면 예외 `VERSION_LOCKED`.
- 함수 `approve_version(v)`: ① 빨강 0 확인(`checks` 최신), ② 규칙 엔진 error 0 확인, ③ 같은 스타일의 기존 ACTIVE_APPROVED → SUPERSEDED, ④ 대상 → ACTIVE_APPROVED, minor +1 확정, ⑤ 감사 로그. 한 트랜잭션.
