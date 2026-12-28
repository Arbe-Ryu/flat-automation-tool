# 분석 JSON 형식 · 엔진 구조 명세 v1 (v3.1용)

작성: 도식화툴 · 전문 개발자 / 2026-10-31 (v1.1: 기획자 3건·실무 전문가 표시 규칙 반영)
참조(그대로 재사용, 중복 정의 금지): `_v3_worksheet/detail_taxonomy_v1.json`(기준점·끝점 문법·seam_record·parts), `sewing_inference_rules_v1.json`(IR 규칙·등급), `worksheet_template_v1.json`(필드 id·PDF 셀·표시 규칙).

## 0. 오늘 확정 사항 (Arbe님 승인)
| # | 결정 |
|---|---|
| D1 | 업로드 이미지는 **원본·미리보기 모두 저장 안 함**. 서버 메모리에서 분석 후 즉시 폐기. 미리보기 = 저장된 SVG |
| D2 | 저장 = 구조 JSON + 엔진 SVG + 수정 diff만. **임베딩은 사진이 아니라 구조 JSON·SVG에서 생성** (사람 정보 잔존 방지) |
| D3 | 학습 사례 = PDF까지 출력한 작업 자동 편입. `status=confirmed` 값만 사용, `estimate` 값 제외. 코사인 유사도 ≥ 0.97 이면 중복으로 건너뜀 |
| D4 | 검색은 서버에서만, 상위 5건 few-shot |
| D5 | '추정'은 경고만(차단 없음). 화면·PDF 모두 표기 (`worksheet_template.display` 그대로) |
| D6 | API 키·DB service key는 서버 env 전용. 브라우저는 Next.js API Route만 호출 |
| D7 | 작업 중 상태는 브라우저 IndexedDB 자동 저장 + 단계는 URL(`/w/[id]?step=`)에 |

> ⚠ **충돌 1건 (높음)**: `worksheet_template_v1.json` `scope.storage` = "로그인·서버 저장 없음". D2·D3(서버 사례 저장)과 다름. 수정안: `"storage": "작업 중 데이터 = 브라우저 IndexedDB. PDF 출력 시 확인된 구조 JSON·SVG만 서버 사례 DB에 익명 저장(이미지·개인정보 없음)"`.

## 1. 흐름 (step 1 삭제 후)
`upload → analyzing → (done | failed) → review(확인·수정) → worksheet(PDF)`
- `failed`면 다음 단계 버튼 비활성 + 오류 코드 + [다시 분석]. 분석 미완료 상태로 작업지시서 진입 불가 (기존 버그의 직접 원인 차단).
- 뒤로가기: 브라우저 back = 이전 step (URL 기반). 이전 단계로 가도 IndexedDB 값 유지, 재분석은 사용자가 누를 때만.
- 재분석(이미지 교체 포함) 시 모달: **[유지]** = `status='confirmed' && source='user'` 값과 사용자가 고친 seam은 그대로 두고, 새 결과는 나머지 칸에만 병합(`mergeAnalysis(prev, next, keepUser=true)`, 변경 항목 수 토스트) / **[새로 시작]** = 이전 분석·수정 폐기(되돌리기 스택에 1단계로 남김).
- 단계 표시줄: 지나간 단계 = 클릭 이동, 현재 = 강조, 아직 안 간 단계 = 잠금(`aria-disabled`). `maxReachedStep`을 IndexedDB에 저장. 분석 `failed`면 review 이후 잠금.

## 2. 분석 결과 형식 — `ft.analysis/2` 하나로 통일
- **기준 스키마 = `_v3_worksheet/analysis_to_worksheet_mapping.md` 1장 `ft.analysis/2`** (PRD 17-2 확장, 17-2 키 유지). 예시: `_v3_worksheet/examples/ex_*_analysis.json`. 이 명세의 이전 초안 `ft.analysis/1`은 폐기.
- 최상위 키: `schema, input, garment_group, in_scope, category_candidates, nearest_template_id, garment, reference, shape, ratios, unreadable, components, seams, materials, needs_confirmation, warnings`.
- 치수는 AI가 cm를 만들지 않음: `ratios[]`(기준 치수 대비 비율)만 냄 → 사용자가 `reference` 1개(cm) 입력 → 엔진이 cm 계산(`source='computed'`, `status='estimate'`). 읽을 수 없는 항목은 `unreadable[]`.
- 타입·검증: `lib/analysis/schema.ts`(zod)를 위 문서에서 손으로 옮기고, enum(`AnchorId`, `PartId`, `type`, `rule_id`)은 taxonomy·rules JSON에서 **빌드 시 생성**(`scripts/gen-enums.ts`) → 없는 id면 즉시 실패.
- 추가 검증(`superRefine`): seam `from/to` 끝점 문법 해석 가능, `visibility='inferred'`면 `rule_id` 필수, `type='other'`면 `note_i18n` 필수, components 깊이 ≤ 3, `ratios[].ratio` 0~3 범위.
- 실패 시 오류 내용을 붙여 **1회 재요청**(repair prompt) → 또 실패면 `failed` + `ANALYSIS_SCHEMA_INVALID`.
- 작업지시서 칸 채우기·빈칸·추정 표시는 `analysis_to_worksheet_mapping.md` 그대로 (A9).

## 3. API
| Route | 요청 | 응답 | 비고 |
|---|---|---|---|
| `POST /api/analyze` | `multipart`: `images[]`(≤3장, ≤8MB, jpg/png/webp), `hint?`{group, known_pom?} | `200 ft.analysis/2` / `422 {code, detail}` | Node runtime, `maxDuration 60` |
| `POST /api/cases` | `{analysis, svg_front, svg_back?, diff, consent:true}` | `201 {case_id}` / `409 DUPLICATE` | PDF 출력 직후 클라이언트가 호출 |
| `GET /api/health` | — | `{ok}` | |
- 이미지 처리(`/api/analyze` 내부): `sharp`로 EXIF·GPS 제거 + 긴 변 1536px 리사이즈 → base64로 비전 모델에 전달 → **어디에도 쓰지 않음**(Storage·로그 금지, 로그에는 크기·해시만).
- 레이트리밋: IP당 분석 10회/시간, 50회/일 (Upstash 무료 or Supabase 테이블 카운터). 초과 `429 RATE_LIMITED`.
- 오류 코드: `IMAGE_TOO_LARGE`, `IMAGE_TYPE`, `NOT_GARMENT`, `ANALYSIS_TIMEOUT`, `ANALYSIS_SCHEMA_INVALID`, `GEOM_NO_INTERSECTION`, `RATE_LIMITED`, `DUPLICATE`.

## 4. 분석 파이프라인 (서버)
1. 전처리(sharp) → 2. **사례 검색**: 1차 저가 호출로 `garment.group/category/block`만 받음 → 구조 임베딩 대신 텍스트 임베딩(`"top_set_in tshirt crew_neck ..."`)으로 pgvector top-5 → 3. **본 분석 호출**: system = taxonomy·rules 요약(정적, 프롬프트 캐시) + top-5 사례 구조 JSON(few-shot) + 사용자 이미지 → `ft.analysis/2` JSON → 4. zod 검증·repair → 5. **규칙 추론**(코드, AI 아님): `sewing_inference_rules.apply` 순서대로 IR 규칙 적용, `inferred` 재봉선 추가 → 6. 응답.
- 비전 모델 1회 + 소형 분류 1회 = 요청당 약 2회 호출. 모델 이름·키는 env (`VISION_MODEL`, `VISION_API_KEY`).

## 5. 벡터 엔진 (클라이언트, 템플릿 없이도 동작)
`ft.analysis/2` + reference → `buildGeometry()` → SVG.
1. `reference`(cm) × `ratios` → POM cm 값 → 블록 골격(nearest_template 공식 또는 블록 기본 공식)에 대입.
2. 대칭화: `side='mirror'` 부위는 CF 기준 반쪽만 계산 후 미러(`X'`), 밑단 수평·CF 수직 스냅.
3. 윤곽: 블록 골격(nearest_template 있으면 템플릿 공식, 없으면 landmark 체인) → 곡선 구간 Catmull-Rom → 3차 베지어 변환.
4. components: 부위 라이브러리(칼라·포켓·커프스 등 파라메트릭 조각, `confidence=high`일 때 교체) / `other`는 outline 체인 그대로.
5. seams: 끝점 문법(`anchor / A~B@r / seam:id / A+param:k`) 해석 → 경로. topstitch = `offsetOf` 기존 구현 재사용.
6. 검증: 윤곽 닫힘, 재봉선이 패널 안, 대칭 오차, 교점 실패 → warnings.
7. 표시: `worksheet_template_v1.json`의 `display` 규칙을 **유일한 기준**으로 import (코드에 스타일 하드코딩 금지). 추정 값 = 회색 #6b6b6b 기울임 + '추정' 글자, 추론 재봉선 = DR-02 선 모양 그대로 + △ + '추정', needs_check = '[확인 필요]'. **점선·파선은 추정 표시에 쓰지 않음** (DR-02에서 점선=안 보이는 선, 파선=상침).
- 성능: 값 수정 → 재계산 ≤ 100ms (Web Worker 불필요 수준, 점 < 2,000개). 되돌리기 = `measurements/params` 패치 스택(zustand + immer patches, 50단계).

## 6. 사례 DB (Supabase Postgres + pgvector)
```sql
create extension if not exists vector;

create table flat_cases (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  schema_ver text not null default 'ft.analysis/2',
  garment_group text not null, category text not null, block text not null,
  tags text[] not null default '{}',
  structure jsonb not null,          -- ft.analysis/2 중 확인된 값만 (input.files 파일명 제외)
  svg_front text not null, svg_back text,
  embedding vector(1536) not null,   -- 구조 요약 텍스트 임베딩 (사진 아님)
  quality smallint not null default 0  -- 재사용·수정 적음 등 가점
);
create index on flat_cases using hnsw (embedding vector_cosine_ops);
create index on flat_cases (garment_group, block);

create table correction_diffs (
  id bigint generated always as identity primary key,
  case_id uuid references flat_cases(id) on delete cascade,
  path text not null,               -- 예: seams.S04.to, measurements.chest_half
  ai_value jsonb, user_value jsonb, created_at timestamptz default now()
);

create table knowledge_docs (       -- 도식·봉제 규칙 (taxonomy/rules 요약), 관리자만 추가
  id bigint generated always as identity primary key,
  kind text check (kind in ('drafting','sewing','format')),
  body text not null, embedding vector(1536) not null
);

-- RLS: 브라우저(anon) 접근 전면 차단. 서버 service role만.
alter table flat_cases enable row level security;
alter table correction_diffs enable row level security;
alter table knowledge_docs enable row level security;
-- 정책을 만들지 않음 = anon/authenticated 모두 거부. NEXT_PUBLIC_SUPABASE_ANON_KEY는 앱에서 쓰지 않음.

create or replace function match_cases(q vector(1536), grp text, k int default 5)
returns setof flat_cases language sql stable as $$
  select * from flat_cases where garment_group = grp
  order by embedding <=> q limit k $$;
revoke execute on function match_cases from anon, authenticated;
```
- 중복 판정: `/api/cases`에서 `1 - (embedding <=> q) >= 0.97`이면 409.
- 용량: 사례 1건 ≈ 구조 10KB + SVG 2×15KB + 벡터 6KB ≈ 50KB → 무료 500MB에 약 1만 건.

## 7. 보안 체크리스트
- `VISION_API_KEY`, `EMBED_API_KEY`, `SUPABASE_SERVICE_ROLE_KEY`: Vercel env, `NEXT_PUBLIC_` 접두어 금지. `lib/server/*`에 `import 'server-only'`.
- 이미지·프롬프트 본문 로그 금지. Vercel 로그에는 요청 id·소요시간·오류 코드만.
- `/api/cases`는 `consent:true` 없으면 400. 저장 전 `structure`에서 자유 텍스트 필드(브랜드·스타일번호·메모) 제거.
- CSP: `connect-src 'self'` (브라우저에서 외부 AI 도메인 직접 호출 불가).

## 8. 테스트
- 단위: zod 스키마(examples 2벌 통과, 누락·없는 id 실패), 끝점 해석, 대칭화, IR 규칙 적용 순서.
- 골든: `_v3_worksheet/examples/`(셔츠·원피스 2벌) 각 건 → `buildGeometry` SVG 스냅샷.
- E2E(Playwright): 업로드 → analyzing → done → review → PDF. 분석 실패 목(mock) 시 작업지시서 진입 불가 확인. 뒤로가기 후 값 유지 확인.
- 재분석: [유지] 선택 시 사용자 수정값 보존, [새로 시작] 시 초기화 + 되돌리기 1회로 복구. 단계 표시줄: 안 간 단계 클릭 불가.
- 보안: 빌드 산출물 `.next/static`에 키 문자열 없음(grep) 테스트.

## 9. 작업 카드 (v3.1 추가분, 의존 순)
| 카드 | 내용 | 크기 |
|---|---|---|
| A1 | taxonomy·rules → enum/zod 생성 스크립트 | S |
| A2 | `ft.analysis/2` zod·repair | M |
| A3 | `/api/analyze` (sharp, 비전 호출, 레이트리밋) | M |
| A4 | 단계 상태기계 + URL step + IndexedDB 자동저장 + 뒤로가기 + 단계 표시줄 잠금 + 재분석 [유지]/[새로 시작] 병합 | M |
| A5 | 규칙 추론 엔진(IR 적용) | M |
| A6 | `buildGeometry` (대칭화·스케일·베지어·끝점 해석) | L |
| A7 | 부위 라이브러리 연결 + topstitch 재사용 | M |
| A6b | 원피스·하의 신규 기준점(taxonomy 추가분) 해석·대칭화 규칙 | M |
| A8 | 표시 규칙(추정·inferred·needs_check) 화면·PDF | S |
| A9 | 작업지시서 템플릿 바인딩 (`worksheet_template.fields[].fk` → 셀) | M |
| A10 | Supabase DDL·RLS·`match_cases` + `/api/cases` + 중복 판정 | M |
| A11 | few-shot 검색 연결 (A3에 top-5 삽입) | S |
| A12 | 테스트 세트 (8장) | M |
순서: A1 → A2 → (A3, A4, A5 병렬) → A6 → A6b → A7 → A8 → A9 → A10 → A11 → A12
