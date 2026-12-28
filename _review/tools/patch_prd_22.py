F='/workspace/flat-tool/PRD_도식화자동화툴_v2.md'
md=open(F).read()
assert '### 22-6.' not in md, 'already patched'
def rep(old,new):
    global md
    assert md.count(old)==1,('anchor',old[:70],md.count(old)); md=md.replace(old,new)
def repline(prefix,new):
    global md
    i=md.index(prefix); j=md.index('\n',i); md=md[:i]+new+md[j:]

# header patch table row
rep("| 6 | 셔츠 도식 형태 재작성: 소매 테이퍼(역테이퍼 금지), 뒷목·칼라 높이, 뒤 요크 기준점(CB 목 봉제선), 앞 요크선. 티셔츠 같은 기준 점검 | 15-7, 16-2 DR-13·DR-26·DR-27, 부록 D |",
"| 6 | 셔츠 도식 형태 재작성: 소매 테이퍼(역테이퍼 금지), 뒷목·칼라 높이, 뒤 요크 기준점(CB 목 봉제선), 앞 요크선, 커프스 단추. 티셔츠 같은 기준 점검 | 15-7, 16-2 DR-13·DR-26·DR-27, 부록 D |\n| 7 | 참고 작업지시서 구조(영역 배치·비율·표 구조만)를 따른 MAIN 시트 mm 그리드, 칸↔field_key 매핑, SIZE SPEC 열, 넘침, KO/EN 전환. P1 1:10 배치 확정(셔츠 = A4 세로 앞·뒤 위아래), 22장을 Arbe 결정(A4·P1 1:10)에 맞춤 | 4-1, 4-5, 15-2, 22-2, 22-3, 22-5, 22-6 |")

# 4-1 scale label
rep('하단에 축척 막대 "1:5 (인쇄 기준)"과 확대 도구','하단에 축척 막대 "1:10 (P1 인쇄 기준)"과 확대 도구')

# 4-5 new screen section, before 4-4? append after 4-4 block: insert before "## 5." heading
i=md.index('\n## 5.')
md=md[:i]+"""

### 4-5. 작업지시서 MAIN 미리보기 (v2.1)
- 상단 바 "미리보기" = 22-6 MAIN 시트(A4 가로)를 실제 그리드 그대로 보여 준다. 칸마다 매핑된 `field_key`가 있고, 칸을 누르면 왼쪽 내비가 해당 STEP으로, 오른쪽 목록이 해당 행으로 이동한다.
- 필수 필드가 빈 칸은 빨간 테두리, 기본 상태가 공장제안/보류인 값은 회색 기울임(22-6 표시 규칙). 칸이 넘치면 "외 n건 → Pn" 표시가 미리보기에도 그대로 보인다.
- 문서 언어(ko / en / ko+en) 토글을 바꾸면 라벨만 바뀌고 그리드 좌표는 그대로다.
"""+md[i:]

# 15-2 layout note (written in v2.1 patch 1)
i=md.index("**[결정 필요: Q1 — 축척·용지"); j=md.index("]**",i)+3
md=md[:i]+"**Q1 결정(2026-10-28, A4 전용, P1 1:10)에 따른 배치는 22-3·22-6이 기준이다**: 셔츠 기본값 P1은 1:10에서 뷰 하나가 137.5 mm라 A4 가로 앞·뒤 나란히(필요 폭 ≥ 137.5 × 2 + 6 = 281 mm > 277 mm)는 안 되고 **A4 세로 앞·뒤 위아래**로 들어간다. 참고 구조의 MAIN 시트 DETAIL 칸(152 mm)에는 1:10 두 뷰가 들어가지 않아 MAIN DETAIL은 1:20 개요로 그린다 [결정 필요: Q1-b]."+md[j:]

# 22-2 rows
repline("| P0 | 표지·요약 / Cover & summary |","| P0 | 작업지시서 MAIN / Work sheet main (A4 가로) | 22-6 그리드: 제목·결재, 헤더 정보 4행, DETAIL(앞·뒤 개요 1:20 [결정 필요: Q1-b] + 콜아웃), SIZE SPEC, 작업 시 주의사항, 수정 내용, 원단·부자재 표. 정의적 특징 ★는 주의사항 칸 | ● | ● |")
repline("| P1 | 도식 / Flats (1:5) |","| P1 | 도식 / Flats (1:10, A4) | 앞·뒤 1:10 한 장, 콜아웃, 디테일 위치 표시(D01…), 축척 막대(실제 0~10 cm = 지면 10 mm), \"SCALE 1:10\". 배치는 22-3 순서 (셔츠 기본값 = A4 세로 위아래) | ● | ● |")
repline("| P4 | 치수·그레이딩 / Measurements & grading |","| P4 | 치수·그레이딩 / Measurements & grading | POM 표(전체 사이즈·편차·측정 방법), 측정 그림(1:10 앞 도식 위 POM 선), 그레이딩. MAIN SIZE SPEC에서 넘친 행·열을 모두 싣는다 | ● | ● |")
rep("모든 쪽 공통: 상단 표제부(브랜드, 품번, 품명, 시즌, 버전, 상태, 날짜, 쪽 번호 n/N)와 결재란(담당/검토/승인). DRAFT면 대각선 워터마크.",
"모든 쪽 공통: 상단 표제부(브랜드, 품번, 품명, 시즌, 버전, 상태, 날짜, 쪽 번호 n/N)와 결재란(담당/검토/승인). DRAFT면 대각선 워터마크. P0 MAIN은 표제부 대신 22-6 헤더 그리드를 쓴다. 1:5 전체 도식 쪽은 없다: 셔츠 기본값 한 뷰가 1:5에서 275 mm라 A4 도식 폭 277 mm에 콜아웃 칸(25 mm × 2)을 둘 수 없다. 실측 확인은 P1 축척 막대·POM A 보조선(22-5)과 디테일 확대 뷰(1:2 등, 수정안 D장)로 한다.")

# 22-3
repline("- P1 기본 순서는 15-2","- P1 기본 순서 (1:10 고정, A4 전용, `PRD_v2.1_수정안_A4_1to10.md` B-13과 같음): ① A4 가로 앞·뒤 나란히 → ② A4 세로 앞·뒤 나란히 → ③ A4 세로 앞·뒤 위아래 → ④ 한 장에 한 뷰 → ⑤ 쪽 분할 + 경고. 표 쪽(P2~P10)은 A4.")
repline("- 여백 10 mm, 표제부 28 mm,","- 여백 10 mm, 표제부 28 mm, 바닥 8 mm, 뷰 사이 간격 20 mm, 콜아웃 칸 25 mm(나란히: 왼쪽·가운데 공유·오른쪽 3칸, 위아래: 좌우 2칸)을 빼고 계산.\n- 셔츠·티셔츠 기본값 결과 (뷰 경계 상자 = refsolver, 콜아웃 칸 포함):\n\n| 배치 | 셔츠 137.5 × 79.0 cm → 137.5 × 79.0 mm | 티셔츠 88.1 × 72.0 cm → 88.1 × 72.0 mm |\n|---|---|---|\n| ① A4 가로 나란히 (277 × 154) | 폭 25+137.5+25+137.5+25 = 350.0 > 277 → 안 됨 | 폭 25+88.1+25+88.1+25 = 251.2 ≤ 277, 높이 72.0 ≤ 154 → **됨** |\n| ② A4 세로 나란히 (190 × 241) | 350.0 > 190 → 안 됨 | — |\n| ③ A4 세로 위아래 (190 × 241) | 폭 25+137.5+25 = 187.5 ≤ 190, 높이 79.0+20+79.0 = 178.0 ≤ 241 → **됨** | — |\n\n- 소매 각도를 최소(a_min 40.8°)로 내려도 셔츠 한 뷰 130.65 cm → ① 필요 폭 336.3 mm라 결과가 같다. 즉 각도 조정으로는 A4 가로 1:10 나란히가 불가능하다.")
repline("- 축척은 바꾸지 않는다.","- P1 축척은 바꾸지 않는다(1:10 고정). 맞지 않으면 쪽을 나눈다. P0 MAIN의 DETAIL 칸만 개요 축척 1:20을 쓴다 [결정 필요: Q1-b] (22-6).")

# 22-5
repline("- 생성한 PDF를 pdfjs로 열어 P1의","- 생성한 PDF를 pdfjs로 열어 P1의 축척 막대 경로 길이 = 28.346 pt ± 0.1 (실제 10 cm = 지면 10 mm), POM A 측정 보조선(출력 전용 숨은 마커 경로)의 길이 = A × 10 / 10 × 72 / 25.4 pt ± 0.5 (셔츠 기본 A = 76 → 215.433 pt). P0 MAIN DETAIL(1:20)의 막대 = 실제 0~20 cm = 지면 10 mm = 28.346 pt ± 0.1.")
repline("- 사람용 확인: P1 하단","- 사람용 확인: P1 하단 \"축척 확인: 이 막대가 자로 10 mm면 정상 (프린터 '실제 크기' 인쇄)\". PDF 인쇄 대화상자에서 \"맞춤\" 인쇄 시 축척이 깨진다는 안내를 내보내기 화면에 표시.\n- 참조 구현 확인(2026-10-28, `_review/tools/sheet.py` → cairosvg PDF → PyMuPDF 경로 좌표): P0 막대 28.343 pt, P1 막대 28.343 pt, P1 POM A 보조선 215.434 pt(앞·뒤) — 모두 허용 범위 안.")

# 22-6 new section, before "## 23."
i=md.index('\n## 23.')
md=md[:i]+"""

### 22-6. P0 작업지시서 MAIN 시트 그리드 (A4 가로, v2.1)
참고 작업지시서 4장(Arbe 제공, `_ref_layout/`)에서 **영역 배치·비율·표 구조만** 따왔다. 문구·도식·로고는 쓰지 않고, 칸은 모두 6장 `field_key`와 엔진 도식으로 채운다. 구조 측정값은 `_review/layout_analysis/LAYOUT_ANALYSIS.md`(DETAIL 폭: 참고 3장 50~51 %, 1장 67.5 %). 참조 구현 `_review/tools/sheet.py`, 샘플 `_review/P1_main_sheet_sample.pdf`(1쪽 MAIN, 2쪽 P1 1:10).

**영역 좌표 (mm, 원점 왼쪽 위, 용지 297 × 210, 틀 x 10–287 · y 10–194)**

| # | 영역 | x | y | 크기 | 내용 |
|---|---|---|---|---|---|
| 1 | 제목 | 10–215 | 10–28 | 205 × 18 | "작업지시서 MAIN / WORK SHEET MAIN" + DRAFT·예시 표시 |
| 2 | 결재 | 215–287 | 10–28 | 3칸 × 24, 이름 행 5 + 서명 행 13 | `issue.sign_off` (담당/검토/승인 ↔ Prepared/Reviewed/Approved) |
| 3 | 헤더 정보 | 10–287 | 28–48 | 4행 × 5 mm, 한 행 6쌍(라벨 16 + 값 30.17) | 아래 매핑표 |
| 4 | 영역 제목 띠 | 10–162 / 162–287 | 48–53 | 높이 5 | "DETAIL", "SIZE SPEC" |
| 5 | DETAIL | 10–162 | 53–170 | 152 × 117 | `flat.front_and_back_flat` 앞·뒤 나란히(HPS 높이 맞춤, 간격 6), 1:20 [결정 필요: Q1-b], `flat.callouts` 지시선, 축척 막대(실제 0~20 cm = 10 mm) 왼쪽 아래 |
| 6 | SIZE SPEC | 162–287 | 53–(58 + 4 × 행 수) | 125 폭, 머리 5 + 행 4 | 아래 열 구성 |
| 7 | 작업 시 주의사항 | 162–287 | SPEC 끝 + 4 ~ 170 | 제목 띠 4 + 줄 3.6 | `design.defining_features`(★ 먼저), `construction.finishing_and_pressing`, `sample.precedence`, `pom.measuring_condition` 순 |
| 8 | 원단·부자재 | 10–162 | 170–194 | 제목 띠 4 + 머리 4 + 4행 × 4 | 열: `bom.item_id_and_type` 16 · `bom.description_and_ref` 30 · `bom.supplier` 22 · `bom.composition_weight` 22 · `bom.size_and_spec` 18 · `bom.colour` 16 · `bom.placement` 28 |
| 9 | 수정 내용 | 162–287 | 170–194 | 제목 띠 4 + 줄 3.6 | 미해결 `review.comments`(ID 지칭) + 최신 `issue.revision_log` 요약 |
| 10 | 바닥 | 10–287 | 194–200 | 6 | 품번·버전·상태 왼쪽, 쪽 번호 n/N 오른쪽 |

**헤더 정보 4행 × 6칸 ↔ field_key**

| 행 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 1 | `brief.brand` | `brief.season` | `brief.style_no` | `brief.style_name` | `brief.category` | `brief.version` |
| 2 | `sample.sample_request_no` | `sample.stage_and_round` | `brief.gender_and_age_group` | `size.base_size` | `size.size_range` | `size.fit_and_ease` |
| 3 | `bom.description_and_ref` (겉감 행) | `bom.composition_weight` (겉감 행) | `colour.colourway` | `sample.factory_contact` | `brief.target_market` | `sample.dates` (납기) |
| 4 | `grading.pattern_maker` | `pom.measuring_condition` | `size.stretch_class` | `label.origin_and_responsible_party` | `flat.scale_note` | 상태 = `style_versions.status` (DB 열) |

**SIZE SPEC 열 (폭 mm)**: 코드 7 (`pom.pom_list` 문자) | 측정 부위 36 (POM 라벨 KO/EN) | 허용 ± 10 (`pom.tolerance`) | 사이즈 열 × 9 (`size.size_range` 순서, 기준 사이즈 = `pom.base_size_value`, 나머지 = 기준값 + `grading.grade_rules` 계산) | 편차 9 (`grading.grade_rules`, 사이즈 간 Δ) | 측정 방법 = 나머지 폭 (`pom.how_to_measure`).
- 사이즈 열 ≤ 5: 측정 방법 열 ≥ 18 mm 유지. 6~7: 측정 방법 열을 빼고(→ P4) 사이즈 열 7개까지(7 + 36 + 10 + 63 + 9 = 125). 8개 이상: 기준 사이즈 ±3 범위만 싣고 "전체 사이즈 → P4".
- 값 없음 = 빈 칸(0으로 채우지 않음). `pom.fixed_poms` 행은 편차 칸에 "고정".

**넘침 규칙 (MAIN은 한 장 고정, 칸 크기를 늘리지 않는다)**

| 칸 | 최대 | 넘치면 |
|---|---|---|
| SIZE SPEC 행 | 19 (셔츠 기본 19개 = 꼭 맞음) | 18행 + 마지막 행 "외 n개 POM → P4" |
| 주의사항 | 7줄 | 6줄 + "외 n건 → P3" |
| 원단·부자재 | 4행 | 3행 + "외 n건 → P2" |
| 수정 내용 | 5줄 | 4줄 + "외 n건 → P10" |
| DETAIL 콜아웃 | 8개 | ★ 먼저, 나머지는 번호 점만 찍고 글자는 P1 |
| 헤더 값 | 1줄 | 글자 크기 1.9 → 1.4 mm까지 줄이고, 그래도 넘치면 말줄임 "…" + 전체 값은 해당 쪽 |

**표시 규칙**: 라벨 칸 회색(#f2f2f2) 배경, 값 칸 흰색. 라벨은 칸 폭에 맞춰 1.2 mm까지 줄인다(넘침 금지). 필수 필드가 비면 빨간 테두리(미리보기만, PDF에는 빈 칸), 기본 상태가 공장제안/보류인 값은 회색. DETAIL 지시선은 대상 x마다 수직선(서로 교차 없음, DR-23), 글자는 도식 위쪽 바깥.

**KO/EN 전환 (22-4)**: 라벨은 `field_definitions.label`의 `{ko,en}`, 고정 문자열(영역 제목·SPEC 머리·결재칸)은 i18n 키 `sheet.main.*`. `ko` = 국문 1줄, `en` = 영문 1줄, `ko+en` = 국문(1.55 mm) 위 + 영문(1.1 mm, 회색) 아래 2줄. 값은 22-4 규칙(자유 텍스트 KO/EN 두 줄). 그리드 좌표는 언어와 무관하게 같다.

**DETAIL 축척 계산 (셔츠 기본값, 1:10이 안 되는 근거)**
- 한 뷰 137.5 cm → 1:10 = 137.5 mm. 앞·뒤 + 간격 6 = 281.0 mm > DETAIL 152 mm(그리고 > 틀 277 mm). a_min 40.8°로 내려도 130.65 cm → 267.3 mm. 소매 없는 몸판만 2 × 56 = 112 mm.
- 1:15 → 2 × 91.7 + 6 = 189.4 mm > 152 → 안 됨. **1:20 → 2 × 68.8 + 6 = 143.5 mm ≤ 152 → 됨** (좌우 4.25 mm, 콜아웃은 위쪽 63 mm 공간).
- 티셔츠 1:20 → 2 × 44.1 + 6 = 94.1 mm.
- 그래서 MAIN DETAIL = 1:20 개요, 실제 비율 도식은 P1(1:10, 22-3)과 디테일 확대 뷰가 맡는다 [결정 필요: Q1-b — Arbe 결정은 "P1 1:10"이며 MAIN 개요 축척은 아직 결정되지 않음].

**field_definitions에 없는 칸 (추가 필요 — 이번에 만들지 않음)**
1. 작업 시 주의사항 전용 자유 텍스트(공장용 작업 메모). 지금은 위 4개 필드를 모아서 채움 — 추가 필요 여부 결정 필요.
2. BOM 행의 겉감/안감/부자재 구분 코드: `bom.item_id_and_type`이 string이라 헤더 "겉감 행"을 고를 규칙이 없음 → enum 값 정의 추가 필요.
3. 문서 작성일: `issue.sign_off`(signature[3])에 날짜가 들어가는지 6장에 정의 없음 → 확인 필요.
"""+md[i:]
open(F,'w').write(md); print('ok')
