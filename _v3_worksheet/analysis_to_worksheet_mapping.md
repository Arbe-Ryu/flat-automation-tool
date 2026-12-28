# 분석 결과 → 작업지시서 연결표 (analysis_to_worksheet_mapping v1)

| 항목 | 내용 |
|---|---|
| 작성 | 패션 실무 전문가 · 2026-10-31 (KST) |
| 입력 | 분석 결과 `ft.analysis/2` (PRD 17-2 스키마를 확장한 것. 17-2 키는 그대로 유지) |
| 출력 | 채워진 작업지시서 `ft.worksheet_filled/1` → `worksheet_template_v1` 필드·PDF 칸 |
| 참조 구현 | `_build/map_analysis.py` (이 문서 규칙대로 예시 2건을 실제로 변환함, `examples/`) |
| 저장 범위 | 작업 중 데이터 = 브라우저 IndexedDB. PDF 출력 시 확인된(confirmed) 구조 JSON·SVG만 서버 사례 DB에 익명 저장(이미지·개인정보 없음, 추정 값 제외) — `_v3_dev/analysis_engine_spec_v1.md` D1~D3 |

## 0. 흐름 (1스텝 템플릿 고르기 삭제 후)

업로드 → 분석(품목군 판정 → 해당 부위만 taxonomy·rules와 함께 AI 호출) → `ft.analysis/2` → 기준 치수 1개 입력 → 이 표대로 작업지시서 채움 → 사용자가 추정 확인·수정 → PDF. 뒤로 가기는 단계 URL(`/w/[id]?step=`, D7)로 하고, 앞 단계로 돌아가도 `source='user'` 값과 확정 값은 덮지 않는다 (PRD 17-3 병합 규칙).

## 1. 분석 결과 스키마 `ft.analysis/2`

| 키 | 타입 | 뜻 | 17-2와 관계 |
|---|---|---|---|
| `schema`, `example` | string | 스키마 이름, 예시 표시 | 신규 |
| `input.files[]` | string[] | 파일명만 (이미지는 저장 안 함, D1) | 신규 |
| `input.input_type` | flat \| flatlay \| worn | 입력 종류 (신뢰도 상한, PRD 9장) | 17-2 입력 |
| `input.views_seen[]` | front \| back \| side \| detail | 사진에 실제로 보인 뷰 | 신규 |
| `garment_group`, `in_scope`, `category_candidates`, `nearest_template_id` | — | 그대로 | 17-2 |
| `garment.{category, block, template_id, material_class, stretch_class, gender, fit}` | — | 블록(taxonomy `composition.blocks`)과 소재 판정 | 신규 |
| `reference` / `reference_suggestion` | {key, pom, value_cm, source} | 기준 치수 (사용자 입력 = user) / AI 제안 | 17-2 |
| `shape[]` | {key, value, confidence, basis} | 템플릿 파라미터의 선택·개수·유무 | 17-2 |
| `ratios[]` | {key, pom, ratio_to, ratio, confidence} | 길이 = 기준 치수 대비 비율 | 17-2 + `pom` |
| `unreadable[]` | string[] | 못 읽은 키 | 17-2 |
| `components[]` | {id, part, type, view, side, params, count, visibility, confidence, basis, rule_id?, children[], crop_cm?} | taxonomy 부위·유형 조합. `crop_cm`은 엔진이 계산해 넣는 자리 | 신규 |
| `seams[]` | taxonomy `seam_record` | 재봉선 = 기준점 → 기준점, confirmed/inferred | 신규 |
| `materials[]` | {role, hint, confidence, visibility, rule_id?} | 겉감·안감·심지·부자재 추정 | 신규 |
| `needs_confirmation[]` | {q, rule_id, target} | C 등급 규칙 질문, 추론 금지로 남긴 질문 | 신규 |
| `warnings[]` | string[] | 그대로 | 17-2 |

서버 검증(17-2에 추가): `part`·`type`은 taxonomy에 있어야 함, 끝점은 기준점 id·문법에 맞아야 함, `visibility='inferred'`면 `rule_id` 필수이고 rules에 있어야 함, 수치 키(`*_cm`)는 `ratios`로만 받음(`components.params`에 cm 숫자가 오면 버림, IR-CM-12).

## 2. 연결표

### 2-1. 헤더·기본 정보 (S01)

| 분석 키 | 작업지시서 필드 | field_key | PDF 칸 | 변환 | 상태 |
|---|---|---|---|---|---|
| `garment_group` + `garment.category` | `ws.h.category` | `brief.category` | P0.HDR.r1c5 | 한국어 라벨 "상의 / 셔츠" | 추정 |
| `garment.gender` | `ws.h.gender` | `brief.gender_and_age_group` | P0.HDR.r2c3 | — | 추정 |
| `garment.fit` (없으면 `fitted`) | `ws.h.fit` | `size.fit_and_ease` | P0.HDR.r2c6 | 기본 정핏 (AD-07) | 추정 |
| `garment.stretch_class` | `ws.h.stretch` | `size.stretch_class` | P0.HDR.r4c3 | — | 추정 |
| `materials[role=shell][0].hint` | `ws.h.shell` | `bom.description_and_ref[class=shell][0]` | P0.HDR.r3c1 | — | 추정 |
| (없음) | `ws.h.shell_comp` | `bom.composition_weight[shell]` | P0.HDR.r3c2 | 사진으로 혼용률 못 읽음 | [확인 필요] |
| `input.files[]` | `ws.h.source` | `design.design_source_file.filename` | P10.SRC | 파일명만 | 확정 |
| `input.input_type` | `ws.h.input_type` | `design.input_type` | P10.SRC | — | 확정 |
| (엔진 앞 뷰 SVG) | `ws.h.preview` | `flat.front_and_back_flat.front.svg` | P10.SRC | 저장된 SVG 축소 | 추정 |
| — | 브랜드·시즌·품번·품명·단계·기준 사이즈·범위·컬러·공장·판매국·납기·패턴 담당·측정 상태·제조국 | 6장 해당 키 | P0.HDR | 사용자 입력만 | 빈칸 |

### 2-2. 도식·재봉선·디테일 (S02·S03)

| 분석 키 | 작업지시서 필드 | field_key | PDF 칸 | 변환 |
|---|---|---|---|---|
| `shape[]`, `ratios[]` × `reference` | 엔진 파라미터 → `ws.f.front`·`ws.f.back` | `flat.front_and_back_flat` (+ `param_meta`) | P0.DETAIL(1:20), P1.VIEW(1:10) | 17-1 ⑦ `valueCm = ratio × reference`, 템플릿 step 반올림, `source='computed'` |
| `seams[]` | `ws.f.seams` | `flat.front_and_back_flat.geometry.seams` | P1.VIEW (inferred = △추정), P1.LEG | 끝점 문법 → 엔진 점. 같은 id·같은 뷰 중복이면 confirmed 우선 |
| `components[]` (silhouette·inside 제외) | `ws.d.*` 1행 + `ws.f.callouts` 1개 | `flat.callouts` + `.detail_specs[]` | P1.DS c1~c9, P0.DETAIL 지시선(≤ 8, ★ 먼저) | 콜아웃 번호 = 뷰별 F/B + 2자리, 순서 = 확대도 우선순위 → 앞 뷰 → id |
| `components[].children[]` | 같은 DS 표의 하위 행 (부모 DS 참조) | 같음 | P1.DS | 깊이 ≤ 3 |
| `components[view=inside]` | `ws.f.inside` + BOM·봉제 행 | `flat.side_detail_inside.inside` | P1-D (조건부) | 앞·뒤 도식에 그리지 않음 |
| `components[].crop_cm` + DV 규칙 | `ws.f.details` | `flat.side_detail_inside.detail_views` | P1-D(n).ROWr.{L,W,Wh}i | worksheet_template 3장 규칙. 지면 mm = cm × 10 / 2 |
| `garment` + 겹침 판독 | `ws.f.closure_dir` | `flat.closure_direction` | P1.DS | 보이면 그 값, 아니면 DR-10 성별 기본 (IR-CL-02) |
| `side` = wearer_left 등 | `ws.f.asym` | `flat.intentional_asymmetry` | P1.DS | 한쪽만 있는 디테일이 있으면 true (IR-CM-09) |
| `input.views_seen` 에 back 없음 | 뒤 뷰 머리 띠 | — | P1.VIEW.B, P0.DETAIL.R | "뒤: 사진 없음 — 구조선 추정" |

### 2-3. 치수 (S04)

| 분석 키 | 작업지시서 필드 | field_key | PDF 칸 | 상태 |
|---|---|---|---|---|
| `reference` | `ws.m.ref` + 해당 POM 행 | `flat…reference_measure`, `pom.base_size_value` | P0.SPEC(굵게), P4.REF | 확정 (user) |
| `ratios[].pom` + 환산 cm | `ws.m.code`·`ws.m.name`·`ws.m.base` | `pom.pom_list`, `pom.base_size_value` | P0.SPEC, P4.POM | 추정 (computed, 신뢰도 표시) |
| `unreadable[]` 중 POM 키 | `ws.m.base` | 같음 | 같음 | 핏 프리셋 → 템플릿 기본값 (template_default, 추정). 템플릿 없으면 빈칸 |
| (없음) | `ws.m.tol`, `ws.m.grade` | `pom.tolerance`, `grading.grade_rules` | P0.SPEC | [확인 필요] (D08) |

### 2-4. BOM·봉제·장식 (S05·S06·S08)

| 분석 키 | 작업지시서 필드 | field_key | PDF 칸 | 변환 |
|---|---|---|---|---|
| `materials[]` | `ws.b.class`·`ws.b.desc` 1행 | `bom.item_id_and_type.class`, `bom.description_and_ref` | P2.BOM, 앞 4행 P0.BOM | role → 겉감/안감/심지/부자재 |
| `components[type=button…]`.count 합 | `ws.b.qty` | `bom.consumption` | P2.BOM.c9 | 도식 계산 (앞단 + 칼라 + 커프스 × 2 + 여분) |
| `seams[].construction` 또는 규칙 `cons` | `ws.c.preset`·`ws.c.stitch`·`ws.c.ts` | `construction.method`, `.topstitch` | P3.SEAM | preset·ISO 4915 사전으로 라벨 |
| (없음) | `ws.c.sa`, `ws.c.spc`, `ws.c.thread` | `construction.seam_allowance` 등 | P3.SEAM | "[공장 기준]" / "[확인 필요]" — 수치 만들지 않음 |
| `seams[].visibility` + `rule_id` | `ws.c.vis` | `construction.method.inference` | P3.SEAM.c11 | "보임" / "추정 · IR-xx-nn" |
| seam 행 전체 | `ws.c.sop` | `buildSop` (20-3) | P3.SOP | 빈 조각 생략 |
| `components[part=decoration]` | `ws.a.deco` (+ 아트워크면 `ws.a.*`) | `flat.callouts.detail_specs`, `colour.artwork` | P5.DECO, P5.ART | 비즈·스팽글·레이스는 artwork 기법 enum에 없음 → `other` + 메모 [결정 필요] |
| `needs_confirmation[]` | `ws.n.estimates` + 질문 목록 | (분석 결과) | P0.NOTE 끝 1줄, P3.Q | 질문 문장 그대로 |

## 3. 빈칸 처리 규칙

| # | 경우 | 처리 | PDF |
|---|---|---|---|
| E1 | 필수 칸, 분석·기본값 모두 없음 (브랜드, 품번 등) | 빈칸 유지. 0이나 "N/A"로 채우지 않음 | 빈칸 + 1쪽 상단 "미완성 n건" 띠, 미리보기 빨간 테두리. 출력은 막지 않음 (D5) |
| E2 | 조건부 칸, 조건 불성립 (포켓 없음 → 포켓 행) | 행을 만들지 않음, 필드는 `na` | "—" |
| E3 | 선택 칸 비어 있음 | 그대로 | 빈칸 |
| E4 | 분석이 못 읽음 + 템플릿·핏 기본값 있음 | 기본값 + `source='template_default'` | 추정 표기 |
| E5 | 분석이 못 읽음 + 기본값 없음 (원피스 뒷목 깊이 등) | 빈칸 + `needs_check` | "[확인 필요]" |
| E6 | 사실은 있는데 수치 근거 없음 (시접, 땀수, 공차) | 수치 대신 문구 | "[공장 기준]" / "[확인 필요]" |
| E7 | 추론 금지 규칙에 걸림 (뒤 장식, 한쪽 포켓 반대쪽) | 선·행을 만들지 않고 질문만 | P3.Q 1줄 |
| E8 | 넘침 (MAIN 칸 최대 행 초과) | PRD 22-6 넘침 규칙 | "외 n건 → Pn" |

## 4. '추정' 표시 방식 (화면·PDF 모두 '추정' 글자 필수, D5 = 경고만·차단 없음)

| 상태 | 정해지는 조건 | 화면 | PDF |
|---|---|---|---|
| 확정 `confirmed` | `source='user'` (입력·수정·확인 버튼), 기준 치수, 자동 계산 고정값(버전·축척) | 일반 글자 | 일반 검정 글자 |
| 추정 `estimate` | `source ∈ {ai, computed, template_default, rule}`. **사진에서 보여도(visibility=confirmed) 사용자가 확인하기 전까지는 추정** | 회색 기울임 + '추정' 배지, 툴팁에 출처·신뢰도 | 회색(#6b6b6b) 기울임 + '(추정)' |
| 추론 재봉선 | `visibility='inferred'` | 주황 guide 덧그림 + '△추정' | DR-02 선 모양 그대로 + △ + '추정' 글자, P3에 규칙 id. 점선으로 바꾸지 않음 (점선 = hidden, 파선 = 상침) |
| 확인 필요 `needs_check` | C 등급 규칙, 신뢰도 low 소재, E5 | 노랑 점 + 질문 | "[확인 필요]" |

- **visibility와 status는 다른 축이다.** visibility = 사진에 보였나(분석 사실), status = 사람이 확인했나(문서 사실). 사례 DB에는 status=confirmed 값만 들어간다 (D3).
- 확인 버튼: 행마다 "확인", 부위마다 "보이는 항목 모두 확인"(visibility=confirmed·confidence=high만) 제공. inferred 선은 일괄 확인 대상에서 뺀다 [권장안].
- 신뢰도 하(low)는 추정 배지에 "하"를 붙인다 (PRD 17-3 테스트 ④).

## 5. [확인 필요]

- 일괄 확인 버튼 범위 (권장안, PM 결정)
- 원피스·하의 블록의 POM 코드 체계 (예시는 셔츠 코드 + 임시 R1)
- artwork 기법 enum 확장 여부 (beading·sequin·lace)
- 크롭 크기 `crop_cm`는 엔진 출력. 원피스 예시 크롭은 손으로 잡은 예시값
