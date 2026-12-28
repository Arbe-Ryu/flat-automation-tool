# PRD 패치: 도식·작업지시서 디테일 기록 (심각도 높음 16건 해결)

- 작성: 2026-10-28 (KST)
- 대상: `PRD_도식화자동화툴_v2.md`. 원본은 수정하지 않았습니다. 아래 문안을 해당 절에 붙여 넣습니다.
- 근거 리뷰: `_v2/review_fashion_expert_v2_details.md`. 높음 16건은 D01, D05, D10, D11, D13, D17, D22, D28, D29, D40, D43, D44, D46, S06, M01, M03입니다.
- 작업 사본은 모두 `_v2_1_details/`에 있습니다.
  - 템플릿 `shirt_basic_v21.json`, `tshirt_basic_v21.json` (둘 다 version 1.2.0)
  - 엔진 `refsolver_v21.py`, 생성기 `build_templates_v21_details.py`
  - 검사 `validate_refs.py`, `fuzz_v21.py`
  - 렌더 `render_v21.py`, `render/`
  - 필드 `field_definitions_v21.json` (109행)
- 원칙은 Arbe 기준을 따릅니다.
  - 도식은 사용자 입력값으로 그립니다. 기본값은 시작값일 뿐입니다.
  - 출처가 없는 수치에는 [확인 필요]를 붙였습니다.
  - 관행에는 이유를 한 줄 붙였습니다.
  - 범위를 벗어난 입력값은 막지 않습니다. 예외는 기하가 성립하지 않는 경우(error)뿐입니다.

## ★ 기준 버전과 개발자 수정본과의 충돌 (먼저 읽기)

**기준**: 개발자 **1차 수정 후** v1.1.0 템플릿입니다. 확인 시각은 2026-10-28 15:20경 (KST)이고, 사본은 `base/`에 있습니다.
- 셔츠 md5 71f614d4…, 티 cb508fd6…, refsolver 30e8ad5e…, field_definitions 79b19529…, PRD d7474187…
- 그 뒤 개발자 2·3차 수정이 들어왔습니다 (CHANGELOG 6장·10장). 현재 파일과 다시 비교했습니다 (15:59 KST).

| 현재 원본 파일 | 사본과 차이 | 이 패치와의 관계 |
|---|---|---|
| `_v2/templates/shirt_basic.json` (md5 1a5ae8a6…) | ① 점 `CUFF_BTN` 추가 + 뒤 뷰 closure `{type:'button', at:'CUFF_BTN', mirror:true, diameterCm:'button_diameter*0.9', buttonhole{horizontal, side:'right'}}` ② F03 target `cuff` → `cuff_seam`, 글 "6.5 cm" | **충돌 1**: 1.2.0은 같은 커프스 단추를 `cuff_buttons` closure로 그립니다 (`items` 1~2개, `cuff_button_count`, 구멍 `dir`·`towardEdge`, 지름 `button_diameter` 그대로). 병합할 때 둘 중 하나만 남겨야 단추가 두 번 그려지지 않습니다 → 1.2.0 쪽을 권장합니다. 개발자의 `at`·`mirror`는 2장 ClosureDef에 그대로 남겼습니다.<br>**충돌 2 → 확정: ×1.0 (Arbe 결정, 개발자 동의)**. 1.2.0 `cuff_buttons.diameterCm = button_diameter` 그대로입니다. 병합 때 개발자 closure의 `button_diameter*0.9`는 버립니다.<br>F03: 같은 수정이지만, 1.2.0은 글을 `{cuff_height}` 자리표시로 바꿨습니다. 개발자 "6.5 cm" 하드코딩은 `validate_refs` S11 경고로 남습니다. |
| `_v2/templates/tshirt_basic.json` | 없음 (md5 같음) | 1.2.0에서 기본값 6개를 시장 중앙값으로(★-2), 4개(밑단·목너비·진동 직선·소매통)를 실측 표본 중앙값으로(★-3) 바꾸고, 규칙 C11을 더했습니다. 병합하면 부록 D-2 기본값이 바뀝니다 |
| `_v2/field_definitions.json` | 없음 (md5 같음, 103행) | `field_definitions_v21.json`(109행)은 이 파일 위에 행을 더한 것이라 그대로 적용됩니다 |
| `PRD_도식화자동화툴_v2.md` (md5 d06f2333…) | DR-26 소매 테이퍼·DR-27 요크/뒷목/칼라 신설, DR-22 "지면 간격 = max(실제 cm × 10 / D, 0.6 mm)", 13-2에 `joinMirror`·`trimTo`·`guide`·`side`·ClosureDef `at`/`mirror` 반영, 축척 MAIN 1:20 / P1 1:10 | **충돌 3**: 새 DR 번호를 DR-28~30으로 옮겼습니다 (0장).<br>**충돌 4**: 13-2는 개발자 문안 위에 **추가만** 합니다 (2장). `side`·`trimTo`는 개발자 정의와 같은 뜻입니다. 끝 처리 규칙(끝 근처 교점·CF 절단·`trimMode`)만 덧붙였습니다.<br>**충돌 5 (상침 간격)**: 개발자 템플릿과 1.2.0 모두 오프셋 거리 식이 `edge_stitch*2`입니다 (옛 "간격 ×2" 규칙의 흔적). 새 DR-22는 렌더러가 max(…, 0.6 mm)로 키우므로, 식은 `edge_stitch`로 바꾸는 것이 맞습니다. 지금 그대로 두면 실제값 2배(0.3 cm) 위치에 그려집니다. 1.2.0에서도 고치지 않았습니다 [병합 시 일괄 수정 필요]. |

### ★-2. 티셔츠 기본값 교체 (Arbe 결정 2026-10-28: 정핏 기본, 시장 중앙값)

근거는 `_v2/pom_defaults_women_v1.csv`(S7 무신사 여성 M/66 반소매, P5~P95 범위)뿐입니다. CSV에 없는 수치는 쓰지 않았습니다.

| key (POM) | 이전 | 새 값 | 근거 (CSV) | 비고 |
|---|---|---|---|---|
| body_length (A) | 72 | 58.5 | TS-A 중앙값, n=53 | 72는 범위 49.5~70.5 밖이었음 |
| chest_half (B) | 56 | 44.0 | TS-B 중앙값, n=53 | 56은 범위 상한. 2×44 − 88 = 여유 0 cm. 니트(신축)라 여유 0을 허용하고, 우븐 여유 규칙은 적용하지 않음 |
| hem_half (C) | 56 | 48.5 | TS-C 중앙값, **n=15 (표본 적음)** | 56은 범위 37~54 밖이었음 |
| shoulder_width (E) | 50 | 38.6 | TS-E 중앙값, n=53 | 50은 P95(드롭숄더) |
| sleeve_length (G) | 22 | 18.3 | TS-G 중앙값, n=53 | 범위 안이었지만 정핏 비율에 맞춤 |
| sleeve_opening_half (H) | 19 | 16.0 | TS-H 중앙값, n=14 | 19는 범위 상한 |

관계 규칙 재확인 (새 기본값 + 아트워크 앞/뒤 + 바인딩·테이프 조합):
- 검사 위반 0, 입력 범위 위반 0, `RANGE_*` 경고 0.
- 진동 밑점 y 27.85 < 총장 58.5. 어깨선 HPS→SP 10.6 cm. 목너비 19 < 어깨 38.6.
- 아트워크 18~48 cm는 밑단 상침선 56(= 58.5 − 2.5)보다 위입니다. 반폭 12.5 < 22. 넥 트림(8 + 2 = 10)보다 아래입니다.
- 그래서 **추가로 조정한 값은 없습니다.**
- 규칙 하나를 강화했습니다. 티셔츠 C8 아트워크 아래 한계를 `body_length` → `body_length − hem_height`로 바꿔, 밑단 상침과 겹치는 경우도 잡습니다.
- 출처가 없어 그대로 둔 값 [확인 필요]: 목너비 19, armhole_straight 24 (CSV TS-F는 측정법이 달라 범위로 쓰지 않음), 아트워크 25 × 30, bicep 22. → ★-3에서 아트워크를 뺀 나머지를 실측 표본으로 교체했습니다.
- 새 기본값에서는 밑단 단면(48.5)이 가슴 단면(44.0)보다 넓어서, 옆선이 아래로 약간 퍼집니다(A라인). TS-C 표본이 15개뿐이라 재확인을 권장합니다. → ★-3에서 42.0(n=62)으로 바꿔 해소했습니다.

### ★-3. 티셔츠 실측 표본 분석 → 밑단·목너비·진동·소매통 기본값 (2026-10-28)

**표본**은 여성 반소매 티셔츠 M/66입니다. 모든 행은 `_v2/research/tee_fit_sources.csv`에 있고, 각 행에 링크·브랜드·사이즈·값·측정법이 들어 있습니다.
- 모은 행: 732. 쓴 표본: 138 (색상만 다르고 치수가 같은 상품은 하나로 셌습니다).
- 출처는 두 가지입니다.
  - **무신사 실측 API** (`goods-detail.musinsa.com/api2/goods/{no}/actual-size`): 100개, 단면 값.
  - **삼성물산 사이즈표** (에잇세컨즈·빈폴레이디스): 38개. 무신사 상세 HTML 36개와 W컨셉 상품 페이지 2개에서 가져왔습니다. 가슴둘레·밑단둘레는 **÷2로 단면 환산**했습니다.
- 거른 조건:
  - 가슴 단면이 41~47 밖인 표본 302개.
  - 이름에 오버/루즈/박스/와이드, 민소매, 셔츠·니트·폴로·후드 등이 있는 표본 218개.
  - 소매 길이 30 초과 10개, 에잇세컨즈 남성 품번(4xxxxx).
- 통계는 중앙값과 P10~P90입니다. 스크립트는 `_v2_1_details/research/tee_fit_analyze.py`, 결과는 `tee_fit_stats.json`입니다.
- 유니클로·탑텐·스파오·COS·H&M·자라는 공개 표에 목너비·소매통·암홀이 없거나(인체 치수표), 무신사 표본에서 가슴 단면 41~47 범위에 거의 들지 않아 별도 행이 없습니다.

| key (POM) | 이전 | 새 값 | n | P10~P90 (새 softRange) | 출처·측정법 |
|---|---|---|---|---|---|
| hem_half (C) | 48.5 | **42.0** | 62 | 38.1~45.7 | SSF 밑단둘레÷2 37 + 무신사 밑단단면 25 |
| neck_width (I) | 19 | **18.9** | 5 (기본 크루) / 14 (넥라인 전체) | 18.8~25.8 (넥라인 전체) | SSF 목너비. **[확인 필요]** n<20, 2개 브랜드, 봉제선 기준인지 립 안쪽 기준인지 표기 없음 |
| armhole_straight (F) | 24 | **19.8** | 25 | 18.3~21.0 | 무신사 '암홀' = SP→진동 밑점 **직선** (S7). 템플릿 POM F와 정의가 같아 변환하지 않음. 무신사 스탠다드 우먼이 17/25 [확인 필요] |
| bicep_width (M) | 22 | **16.4** | 33 | 15.1~17.4 | SSF 소매통너비(단면). **[확인 필요]** 측정 위치(겨드랑점 바로 아래인지 2.5 cm 아래인지) 표기 없음 |

비율 (같은 표본 안에서 두 값이 다 있는 경우, 중앙값과 P10~P90):

| 비율 | n | 중앙 | P10~P90 | 새 기본값의 비율 |
|---|---|---|---|---|
| 밑단 / 가슴 | 62 | 0.97 | 0.91~1.03 | 42.0 / 44.0 = 0.95 |
| 목너비 / 어깨 (기본 크루) | 4 | 0.49 | 0.48~0.51 | 18.9 / 38.6 = 0.49 |
| 목너비 / 어깨 (전체) | 13 | 0.53 | 0.48~0.69 | |
| 소매통 / 가슴 | 33 | 0.37 | 0.35~0.39 | 16.4 / 44.0 = 0.37 |
| 암홀 / 가슴 | 30 | 0.46 | 0.44~0.49 | 19.8 / 44.0 = 0.45 |
| 소매부리 / 소매통 | 32 | 0.94 | 0.87~0.99 | 16.0 / 16.4 = 0.98 |
| 소매통 / 암홀 | 3 | 0.83 | 0.81~0.89 | 16.4 / 19.8 = 0.83 |

측정법 구분과 변환:
- **진동**: 무신사 '암홀'은 직선이라 변환하지 않았습니다. SSF '암홀길이' 5개(중앙 19.0)는 직선인지 곡선인지 표기가 없어 통계에서 뺐습니다(CSV에는 남김).
  - 수직 진동 깊이는 템플릿 기하로 계산합니다(새로 만든 수치가 아니라 식입니다): `진동 깊이(HPS 수평선→겨드랑점) = shoulder_drop + √(armhole_straight² − ((chest_half − shoulder_width)/2)²)`.
  - 새 기본값에서는 4 + √(19.8² − 2.7²) = **23.62 cm**입니다. 이전에는 27.85였습니다. PRD TS-F 진동 깊이 21(범위 출처 없음)과 2.6 cm 차이 [확인 필요].
- **목너비**: 템플릿 HPS는 봉제선 점입니다. SSF 표에서 '목너비(RIB제외)'라고 쓴 행은 1개(스웨트셔츠, 표본에서 제외)뿐입니다.
  - 나머지는 기준이 적혀 있지 않습니다. 립 안쪽 기준이라면 봉제선 기준은 약 립 폭 × 2만큼 더 넓습니다(립 2 cm면 +4 cm).
  - 확인되지 않아 **변환하지 않았습니다** [확인 필요].
- **소매통**: 템플릿 정의는 "겨드랑 2.5 cm 아래 단면"이고, SSF는 위치를 적지 않았습니다. 변환하지 않았습니다 [확인 필요].

기하 확인 (기본값, `refsolver_v21`):
- **A라인 해소**: HEM_S.x 21.0 < UA.x 22.0. 옆선이 아래로 0.5 cm씩 좁아집니다. 시장 표본 17/62가 밑단 > 가슴이라, 사용자가 A라인을 입력하면 그대로 그립니다.
- **진동**: SP (19.30, 4.00) → UA (22.00, 23.62), 직선 19.80 = POM F. C4는 19.8 > arm_dx 2.7 + 1이라 통과합니다.
- **소매**: a_min 61.7°로 자동 상향(C6 info, 이전과 같은 동작). SL_I.x 27.85 > UA.x 22 (C1 통과).
  - 도식에서 진동 쪽 소매 폭(소매선에 수직)은 `armhole_straight·sin(a − arm_theta)` = 16.0입니다. 소매통 16.4와 0.4 cm 차이로, POM M 허용차 0.5 안입니다.
  - 소매부리 16.0 ≤ 소매통 16.4 (C5 통과). 소매부리 16.0 ≤ 진동 19.8 + 3 (C3 통과).
- **규칙 1개 추가**: 티셔츠 **C11** `bicep_width <= armhole_straight` (경고). 근거는 원리입니다. 소매통은 진동 봉제선에 걸친 소매 폭이라 그 직선 길이를 넘을 수 없습니다. 표본 비 0.81~0.90.
- 아트워크(18~48 cm, 반폭 12.5)는 밑단 상침선 56보다 위, 넥 트림 10보다 아래이고 반폭 22 안이라 그대로 둡니다(크기 25×30은 여전히 [확인 필요]).

다시 실행한 검증:
- `validate_refs --engine v21`: 셔츠 0 error / 31 variants, 티셔츠 0 error / 9 variants.
- `fuzz_v21` 100세트: 티셔츠 uniform·valid 모두 예외 0, NaN 0, GEOM 오류 0. C11 경고는 uniform 47, valid 49로 경고만 나옵니다. 셔츠는 이전과 같습니다.
- 기본값 검사: C6 info만 있고, 입력 위반 0, `RANGE_*` 0입니다.
- 렌더: `render/tee_A_default.png`, `render/tee_B_binding_tape_art.png` (+ `_details.png`). 눈으로 확인한 결과, 몸판이 일자에 가깝게 좁아지고 소매는 평행이며 넥·밑단 상세는 이상이 없습니다.

그대로 둔 값과 참고: sleeve_opening_half 16.0은 이번 필터 표본 중앙값이 15.1입니다(n=61, P10~P90 14.0~16.9). 기존 범위 15.25~19 안이고 C5도 성립해 바꾸지 않았습니다. chest_half 44.0은 이번 표본 중앙값 43.0(n=138)과 1 cm 차이입니다.

**축척 정합**: 확대도 1:2는 개발자 규칙과 맞습니다 (MAIN 1:20, P1 1:10, DR-22 지면 간격 = 실제 × 10 / D, 하한 0.6 mm). 끝상침 0.15 cm를 1:2로 그리면 0.75 mm라 하한을 그대로 넘습니다. 확대도 D는 {1, 2, 5}이고 P1-D 쪽에 둡니다 (v2.1 수정안 D-2).
- 참고: `render/`의 P1 샘플은 1:10이고 0.6 mm 하한 보정을 하지 않았습니다. 보정은 렌더러 몫입니다 (DR-22).

## 0. 번호 조정 (붙여 넣기 전에 확인)

| 요청 번호 | 실제 번호 | 이유 |
|---|---|---|
| DR-25 | **DR-28** 디테일 사양 기록 | 현재 PRD에서 DR-25는 v2.1 수정안의 "필수 디테일 뷰"로 예약돼 있습니다 (16장 제목) |
| DR-26 | **DR-29** 디테일 확대 뷰 축척·내용 | 현재 PRD DR-26 = 소매 테이퍼 |
| DR-27 | **DR-30** 여밈·부자재 기호 | 현재 PRD DR-27 = 요크·뒷목·칼라 위치 |
| 16장 제목 "DR-01~DR-27" | "DR-01~DR-30" | — |

부록 D 기준선: 이 패치는 개발자 v1.1.0 템플릿(`_v2/templates/*.json`)을 바탕으로 만들었습니다.
- 사본을 만든 뒤 원본 셔츠에서는 두 가지가 바뀌었습니다: `CUFF_BTN` 점 추가, F03 target `cuff` → `cuff_seam` 수정.
- 두 변경 모두 1.2.0에 같은 뜻으로 들어 있습니다: 커프스 단추는 `cuff_buttons` closure, F03은 `cuff_seam` + 자리표시 글.

## 1. 16-2 규칙표

### 1-1. DR-10 교체 (기존 행 전체를 아래로 바꿉니다)

기존 문장 "남성 착용자 오른쪽이 위, 여성 반대"는 방향이 거꾸로입니다.
- 여성복: 착용자 오른쪽 앞판이 위 (right over left)
- 남성복: 착용자 왼쪽 앞판이 위 (left over right)
- 출처: sewing.org 6_105, NMSU C232

| ID | 규칙 | 구현·파라미터 | 수용 테스트 | 근거 |
|---|---|---|---|---|
| DR-10 | 여밈 겹침 방향 | 파라미터 `overlap` = `right_over_left`(착용자 오른쪽이 위, 여성 관행) / `left_over_right`(착용자 왼쪽이 위, 남성 관행).<br>템플릿 기본값은 `right_over_left`입니다. 파르코 페르 떼 여성복 기준이고, F01-06 성별로 초기값을 정합니다. 사용자가 바꿀 수 있습니다.<br>앞 뷰에서 x > 0이 착용자 왼쪽입니다. 그래서 `right_over_left`이면 겉 앞단 끝선이 x = +placket_width/2에 옵니다.<br>단추구멍은 위 앞판에 냅니다. `towardEdge` = 겉단 끝 방향입니다.<br>뒤 뷰는 DR-05에 따라 x를 반전합니다. | 값을 바꾸면 앞단 끝선·앞단 봉제선·끝상침·밴드 단추구멍·커프스 단추구멍이 모두 반대쪽으로 갑니다. 단추 중심은 CF에 그대로 있습니다(DR-09).<br>렌더 `render/shirt_C_*`로 확인합니다. | sewing.org 6_105 https://www.sewing.org/files/guidelines/6_105_button_button.pdf · NMSU C232 https://pubs.nmsu.edu/_c/C232/index.html |

### 1-2. 신규 행 (DR-27 다음에 추가)

| ID | 규칙 | 구현·파라미터 | 수용 테스트 | 근거 |
|---|---|---|---|---|
| DR-28 | 디테일 사양 기록 (DetailSpec) | 디자인 디테일(칼라·앞단·포켓·플랩·커프스·턱·요크·다트·트임·루프·바택·라벨·아트워크·넥 트림·여유 단추)마다 템플릿 `detailSpecs`에 1행을 둡니다.<br>DetailSpec은 콜아웃과 1:1입니다. `calloutId`를 쓰고, 표시 조건도 같습니다.<br>수치는 `params`(파라미터 키)를 **참조**만 하고 복사하지 않습니다. 그래서 도식과 사양표가 어긋날 수 없습니다.<br>`seamRequired`이면 봉제 사양(P3) 행이, `bomRequired`이면 BOM 행이 있어야 합니다. 없으면 K 점검에서 노랑입니다.<br>콜아웃 글은 숫자를 직접 쓰지 않고 `{param}`·`{opt:param}` 자리표시를 씁니다. | `validate_refs.py`:<br>① 콜아웃 target이 그 뷰의 경로·closure·`spec:DSxx` 중 하나입니다 (S01)<br>② DetailSpec ↔ 콜아웃 짝 (S09)<br>③ 단일 옵션 변형 31종(셔츠)·9종(티)에서, 표시된 콜아웃의 target이 실제로 그려집니다 (D01)<br>④ 콜아웃 글에 하드코딩 숫자가 있으면 경고합니다 (S11) | 리뷰 D46 (F03 `cuff` 오류, 콜아웃 글 6 cm vs 값 6.5 cm 어긋남) |
| DR-29 | 디테일 확대 뷰 축척·내용 | DR-25 필수 디테일의 기본 축척: 칼라·앞단·포켓·커프스·소매 트임·뒤 요크·뒤 칼라는 **1:2**입니다.<br>이유: 셔츠 끝상침 0.15 cm가 1:2에서 0.75 mm로, 0.6 mm 가독 하한을 넘습니다 (v2.1 수정안 D-2). 1:5에서는 0.3 mm라 하한보다 작습니다.<br>아트워크 위치(티)는 1:5입니다. 25 × 30 cm라 1:2이면 A4에 들어가지 않습니다.<br>뷰 내용:<br>• 본 도식과 같은 geometry를 `crop`으로 잘라 씁니다<br>• 표제 "D01 칼라·밴드·단추 · 1:2 · (앞)"<br>• `realValueParams` 실제 cm 글자<br>• 본 도식에 같은 ID의 파선 사각 표시 | 셔츠 7개(D01~D07)·티 4개(D01~D04)가 생성되고, 값을 바꾸면 디테일도 같이 바뀝니다.<br>`pocket_enabled` 0 → D03이 없습니다.<br>크롭 경계에서 선을 자르고, 틀은 0.15 mm 파선입니다. | v2.1 수정안 D장, 리뷰 D44 |
| DR-30 | 여밈·부자재 기호 | **단추**: 원(0.21 mm) + 4구멍 점. 히든 앞단이면 0.21 mm 점선 원(구멍 점 없음).<br>**단추구멍**: 0.32 mm 실선.<br>• 길이 = 단추 지름 + `bh_extra_cm`(0.3 [설정값])<br>• 단추 중심은 구멍의 단추 쪽 끝에서 `bh_inner_cm`(0.2 [내부 기준]) 안쪽<br>• 방향 `vertical`·`horizontal`·`along`(`dir` 벡터, 예: 버튼다운 칼라 끝 방향)<br>**바택(통크)**: 지그재그 6구간, 진폭 0.12 cm, 길이 `bartack_length`(기본 0.64 cm = 1/4 in [출처]), 방향 `dir`. 위치는 `bartack_points` 다중 선택입니다.<br>**주름 방향**: annotation 레이어 화살표.<br>**치수 보조선**: annotation 레이어 0.15 mm 양쪽 화살표 + "n cm" 글자. 예: 아트워크 HPS·CF 기준. | 바택 기호의 길이가 `bartack_length`와 같습니다 (±0.01 cm).<br>구멍 길이 = 지름 + 0.3 입니다.<br>`placket_type = hidden`이면 앞단 단추가 점선이고 구멍이 없습니다. 밴드 단추는 보입니다. | 바택 ISO 4915 304 지그재그, 1/4 in: Knit Construction Standards https://assets.ctfassets.net/6ufjjlh0gzjl/381eT50BzJdGvx3Acta54L/d1c8aba6d3118325ed1ea5eb2b77b654/KNIT_CONSTRUCTION_STANDARDS_NEW.pdf · A&E Stitch Matrix https://www.amefird.com/wp-content/uploads/2009/10/3Stitch-Matrix-10-8-10.pdf · 리뷰 S06·D28 |

### 1-3. 16-3 템플릿 작성 체크 (4번 교체, 5·6번 추가)

4. 골든 SVG(기본값)와 퍼즈 테스트 2종을 둡니다.
   - (a) 균일 무작위 100세트: 예외 0, NaN 0. `GEOM_NO_INTERSECTION`이 나온 실행에는 반드시 error 제약이나 입력 범위 위반(`IN_*`)이 함께 나와야 합니다 (uncovered 0).
   - (b) error 규칙을 모두 통과한 유효 100세트: GEOM 0, 예외 0, NaN 0.
5. `validate_refs.py` 정적 S01~S11과 동적 D01~D03을 모두 통과해야 합니다 (0 error).
6. 새 파라미터에는 `basis.status`를 붙입니다. 값은 `sourced`(URL 필수), `template_existing`, `convention`(이유 한 줄), `seed_unverified`([확인 필요]) 중 하나입니다. 출처 없는 범위는 `rangeStatus: 'unverified'`로 둡니다.

## 2. 13-2 타입 확장 (기존 코드 블록의 해당 정의를 아래로 교체·추가)

zod 스키마(`schema.ts`)도 같은 필드를 받도록 함께 고칩니다. `.strict()` 때문에 새 필드가 없으면 1.2.0 템플릿은 `TEMPLATE_INVALID`가 됩니다.

```ts
// 교체: ParamKind — multichoice 추가 (바택 위치처럼 여러 개를 고르는 값)
export type ParamKind = 'length' | 'count' | 'angle' | 'choice' | 'multichoice' | 'toggle' | 'ratio';
// multichoice: default string[], 식에서는 has(key, 'value') 또는 count(key)

// ParamDef에 추가
export interface ParamDef {
  // ...기존 필드 유지...
  minExpr?: Expr; maxExpr?: Expr;   // 다른 값에 따라 바뀌는 범위. 예: pocket_from_cf ≥ placket_width/2 + 0.5. 위반 = IN_<key> error
  softRange?: { min: number; max: number; severity: 'warning'; source: string };  // 출처 있는 참고 범위. 벗어나도 그림, 경고만 (RANGE_<key>)
  rangeStatus?: 'sourced' | 'unverified';   // min/max의 출처 여부. unverified = [확인 필요]
  basis?: { status: 'sourced' | 'template_existing' | 'convention' | 'seed_unverified'; note: { ko: string; en?: string }; url?: string };
}

// GarmentTemplate에 추가
export interface GarmentTemplate {
  // ...기존 필드 유지...
  settings?: Record<string, number>;          // [설정값] 시드: bh_extra_cm 0.3, bh_inner_cm 0.2, collar_neck_tol_cm 1.0. 식에서 이름으로 읽음. org_settings가 우선
  detailSpecs?: DetailSpecDef[];               // DR-28
  details?: DetailDef[];                       // DR-25, DR-29 (v2.1 수정안 B-12)
}

// 교체: LineType — annotation 추가
export type LineType = 'outline' | 'seam' | 'topstitch' | 'fold' | 'hidden' | 'center' | 'gather' | 'dart' | 'pleat'
                     | 'guide'        // 출력 안 함. offsetOf 기준·크롭·측정 기준 전용. 같은 선을 두 번 그리지 않으려고 둔다 (DR-15)
                     | 'annotation';  // 출력함. 0.15 mm 실선. 주름 방향 화살표·치수 보조선. 봉제 정보가 아니라 지시 기호

// PathDef 필드 의미 보충 + 추가
export interface PathDef {
  // ...기존 필드 유지...
  joinMirror?: boolean;   // 오른쪽 반쪽(x ≥ 0) + x 반전한 왼쪽을 거꾸로 이어서 닫힌 경로 하나로 만든다. 시작·끝점 |x| < 0.01 (DR-08). 닫힌 부품(칼라·밴드·루프) 외곽에 쓴다
  mirror?: boolean;       // false = 한쪽만 (오른쪽 반쪽 좌표 그대로)
  mirrorIf?: Expr;        // 추가. 식이 참이면 x 반전 복사본도 그린다. 예: pocket_side == 'both'. mirror보다 우선
  offsetOf?: {
    pathId: string;
    distanceCm: Expr;
    side: 'left' | 'right';   // 기준 경로의 진행 방향 기준 (y가 아래인 좌표계). left = 법선 (dy, −dx)/L, right = (−dy, dx)/L.
                              // 꼭짓점은 마이터 이음(마이터 길이 ≤ 4×거리), 겹치는 샘플점은 먼저 합친다
    trimTo?: string[];        // 자를 대상 경로 id (기본 ['silhouette']). 양 끝을 2 cm 연장한 뒤, 각 끝에서 가장 가까운 교점에서 자른다.
                              // 끝 근처(1 샘플 이내)에 교점이 없으면 원래 끝점을 쓴다. 끝이 CF/CB(|x| < 0.35)이면 x = 0 선도 자르는 대상에 넣는다
    trimMode?: 'ends' | 'fromStart';   // 추가. fromStart = 시작점부터 첫 교점까지만 쓴다. 앞 뷰에서 목 트임 사이로 보이는 뒷목 안쪽 요소(립·테이프)에 쓴다
  };
  dimLabel?: Expr;          // 추가 (annotation 전용). 경로 중간에 "값 cm" 글자
  arrows?: 'both' | 'end';  // 추가 (annotation 전용)
}

// 교체: ClosureDef
export interface ClosureDef {
  id?: string;                    // 콜아웃 target·크롭 closureIds가 참조. 1.2.0 템플릿에서는 필수
  type: 'button' | 'snap' | 'zipper' | 'hook' | 'bartack';
  visibleIf?: Expr;
  mirror?: boolean | Expr;        // 양쪽 소매·양쪽 포켓
  hidden?: Expr;                  // 참이면 점선 단추, 구멍 없음 (히든 앞단)
  on?: 'CF' | 'CB' | string; count?: Expr; first?: Expr; last?: Expr; x?: Expr;   // 일렬 배치 (기존)
  at?: Expr | { p: Expr; dir?: Expr; visibleIf?: Expr }[];   // button: 점 하나 (v2.1 기존, items: [at]과 같음). bartack: 위치 배열
  items?: (Expr | { p: Expr; visibleIf?: Expr })[];   // 추가: 여러 점 (커프스 2단추·버튼다운 칼라 양쪽)
  diameterCm?: Expr;
  buttonhole?: {
    orientation: 'vertical' | 'horizontal' | 'along' | Expr;   // along = dir 방향
    dir?: Expr;                   // V(x,y) 방향 벡터 (along 또는 회전된 부품: 커프스·칼라 끝)
    towardEdge?: Expr;            // +1/−1: 구멍이 단추에서 뻗는 쪽. 앞단은 ov_s(DR-10)
    lengthCm?: Expr;              // 기본 diameterCm + bh_extra_cm (DR-12)
    startOffsetCm?: Expr;         // 기본 −bh_inner_cm: 단추 중심이 구멍 끝에서 0.2 cm 안쪽
    side?: 'right' | 'left';      // v2.1 기존 필드. 1.2.0에서는 towardEdge가 우선
    visibleIf?: Expr;
  };
  // bartack 전용
  lengthCm?: Expr;                                          // 기본 bartack_length
  atSeries?: { count: Expr; first: Expr; step: Expr; x: Expr; dir: Expr };   // 일정 간격 (히든 앞단 단추 사이)
  zipper?: { start: Expr; end: Expr; sliderAt: 'top' | 'bottom'; pull: 'down' | 'up' };
}
export interface SolvedClosure {
  id?: string; type: ClosureDef['type'];
  items: { kind: 'button' | 'bartack'; x: Cm; y: Cm; r?: Cm; hidden?: boolean;
           hole?: [Pt, Pt];                 // 단추구멍 선분
           dir?: Pt; lenCm?: Cm }[];        // 바택
}

// 교체: CalloutDef
export interface CalloutDef {
  id: string;
  target: string;      // 같은 뷰의 PathDef.id | ClosureDef.id | 'spec:DSxx' (경로 없는 사양: 라벨·여유 단추)
  text: { ko: string; en: string };   // 자리표시 {param} = 값(cm 숫자), {opt:param} = 선택지 라벨. 숫자 직접 쓰기 금지 (DR-28)
  star?: boolean;
  visibleIf?: Expr;    // 추가
}
// PomDef 추가: measure에 { type: 'expr'; expr: Expr } (예: 목둘레 봉제선 = 2*(len('neck_seam')+len('back_neck_ref'))), visibleIf?: Expr
// ConstraintDef 추가: visibleIf?: Expr (해당 옵션일 때만 검사)

// 추가: DetailSpecDef (DR-28)
export interface DetailSpecDef {
  id: string;                 // 'DS01'
  calloutId: string;          // 'F01' (1:1)
  type: 'collar' | 'band' | 'placket' | 'buttonhole' | 'button' | 'pocket' | 'flap' | 'cuff' | 'sleeve_placket' | 'pleat' | 'yoke'
      | 'dart' | 'vent' | 'loop' | 'bartack' | 'label' | 'artwork' | 'neck_trim' | 'hem' | 'topstitch' | 'spare_button';
  view: 'front' | 'back';
  variant?: Expr;             // 표에 보일 선택값. 예: 'collar_type'
  params: string[];           // 참조 파라미터 키 (값 복사 금지)
  size?: { lengthCm?: Expr; widthCm?: Expr; heightCm?: Expr };
  position?: { ref: 'HPS' | 'CF' | 'CB' | 'SP' | string; dxCm?: Expr; dyCm?: Expr };
  anchor?: Expr;              // spec: 콜아웃 지시선 끝점 (경로가 없을 때)
  seamRequired: boolean; bomRequired: boolean;
  grain: null | 'straight' | 'cross' | 'bias';   // F08-09와 같은 값
  status: 'template_default' | 'user_set' | 'factory_proposal' | 'confirmed';
  source: 'template_default' | 'user' | 'factory';
  visibleIf?: Expr;
}
// DetailDef: v2.1 수정안 B-12와 같고 두 가지만 추가합니다. crop.closureIds?: string[], crop.half?: 'right' | 'both' (기본 'right'. 비대칭·CF 걸침 요소는 'both')
// 식 함수 추가 (15-4 화이트리스트): has(list, 'v'), count(list), norm(V), lerp(A, B, t). 문자 '!'는 not (단 '!=' 유지)
```

## 3. 15-3 선 위계 (표에 행 추가)

| layer / 기호 | 의미 | 인쇄 굵기 | 화면 px | 선 모양 | 근거 |
|---|---|---|---|---|---|
| annotation | 주름 방향 화살표·치수 보조선(아트워크 위치 등) | 0.15 mm | 0.5 | 실선 + 화살촉 | DR-20, DR-30 |
| (closure) 단추 | 단추 | 0.21 mm | 0.8 | 원 + 4구멍 점. 숨은 단추는 점선 원(0.4/0.6) | DR-30 |
| (closure) 단추구멍 | 단추구멍 | 0.32 mm | 1.2 | 실선, 끝 각짐 | DR-12, DR-30 |
| (closure) 바택 | 바택(통크) | 0.21 mm | 0.8 | 지그재그 6구간 | DR-30, ISO 4915 304 |
| dart | 다트 (피시아이) | 0.32 mm | 1.2 | 실선, 끝점 뾰족 (기존 행) | DR-19 |

## 4. 6장 필드 인벤토리 (행 교체·추가, 제목 "103필드" → "109필드")

교체 (기존 행 → 아래 행):
| 04 | F04-05 | 여밈 방향 / Closure direction | `flat.closure_direction` | enum `right_over_left` \| `left_over_right` (= 도식 `overlap`, DR-10) | 조건부 | 확정 | D |
| 07 | F07-05 | 아트워크 사양 / Artwork | `colour.artwork` | jsonb {detail_spec_id, technique(embroidery/screen_print/dtf/heat_transfer/applique/other), asset, width_cm, height_cm, position{ref,dx_cm,dy_cm}, colours[]} | 조건부 | 해당없음 | D |
| 08 | F08-05 | 상침 폭·줄 수 / Topstitch | `construction.topstitch` | topstitch_spec[] {area_callout_id, rows(외침/쌍침/3줄), width_cm, gauge_cm, needle} | 조건부 | 확정 | D |
| 08 | F08-06 | 실 종류·번수·색 / Thread | `construction.thread` | thread_spec[] {use_area[], type, tex, ticket, colour_mode, colour_code} | 필수 | 공장제안 | F |
| 09 | F09-01 | 라벨 종류·위치·부착법 / Labels | `label.labels` | label_spec[] {type, position, offset_cm, attach, size_cm, callout_id, asset} | 필수 | 보류 | TS |

추가 (해당 ID 바로 아래):
| 04 | F04-08 | 디테일 사양표 / Detail spec table | `flat.detail_specs` | detail_spec[] (DR-28) | 필수 | 공장제안 | D/TS |
| 04 | F04-09 | 디테일 확대 뷰 / Detail close-up views | `flat.detail_views` | detail_view[] (DetailDef, DR-25·29) | 필수 | 확정 | 자동 |
| 06 | F06-15 | 수축률 (경사·위사) / Shrinkage (warp / weft) | `bom.shrinkage` | jsonb {warp_pct, weft_pct, method, wash_procedure, tested_at, report_asset} (음수 = 수축, ISO 5077) | 조건부 | 보류 | A/F |
| 06 | F06-16 | 단추 사양 / Button spec | `bom.button_spec` | button_spec[] {use, ligne, diameter_mm(=L×0.635), holes, material, finish_colour, qty_per_garment(도식에서 계산), attach, callout_ids} | 조건부 | 확정 | D |
| 08 | F08-09 | 식서 방향 (부위별) / Grain line by piece | `construction.grain_map` | jsonb[] {piece, grain(straight/cross/bias), note} | 조건부 | 공장제안 | TS/F |
| 08 | F08-10 | 바택(통크) 위치·길이 / Bartacks | `construction.bartack` | jsonb {positions[](= bartack_points), length_cm, stitch_type, stitches} | 조건부 | 공장제안 | D/F |

- 시드 JSON은 `field_definitions_v21.json`입니다. 109행, 형식은 기존과 같고 키 4개를 더했습니다.
  - `mvp`: 새·바뀐 행만 true, 나머지는 null (이 패치에서 정하지 않음)
  - `options`: {value, label{ko,en}}[]
  - `item_schema`
  - `change`: new / retyped / note
- sort_order는 1~109로 다시 매겼습니다.
- F04-07 note: "비율 도식, 실척 아님"을 축척 결정(MAIN 1:20, P1 1:10)에 맞게 바꿔야 합니다 [개발자 범위].

## 5. 14-2 DDL 조각 (0002 이후 마이그레이션 `0008_details.sql`로 추가)

```sql
alter table field_definitions
  add column mvp boolean,                 -- null = 미정
  add column options jsonb,               -- [{value, label{ko,en}}]
  add column item_schema jsonb;
alter table flats
  add column detail_specs jsonb not null default '[]',   -- DetailSpec[] 사용자 수정본 (DR-28). 값은 params 참조
  add column detail_views jsonb not null default '[]',   -- 생성된 DetailDef + 배치 결과 (DR-25·29)
  add column grain_map jsonb not null default '[]';      -- F08-09
alter table bom_items
  add column shrinkage_warp_pct numeric(5,2),            -- 음수 = 수축 (ISO 5077)
  add column shrinkage_weft_pct numeric(5,2),
  add column shrinkage_method text check (shrinkage_method in ('iso5077_iso6330','aatcc135','aatcc150','other')),
  add column button_spec jsonb;                          -- kind='trim' 단추 행: {ligne, holes, material, use[]}
alter table label_specs
  add column labels jsonb not null default '[]';         -- label_spec[] (F09-01). 기존 label_position은 메인 라벨 호환용
alter table seam_specs
  add column thread_spec jsonb,                          -- F08-06 구조화 (기존 thread text 유지)
  add column topstitch_kind text check (topstitch_kind in ('single','double','edge_plus_quarter','triple')),
  add column bartack jsonb;                              -- F08-10 {positions[], length_cm, stitch_type}
-- RLS: 새 열은 기존 표 정책을 그대로 따름 (14-3). 표를 새로 만들지 않음
```

## 6. 19-2 용어 매트릭스 (행 추가)

| key | KO 표준 | 현장 용어 | EN | 데이터 타입 | 표준 참조 |
|---|---|---|---|---|---|
| construction.twin_needle | 두 줄 상침 | 쌍침 | Twin-needle topstitch | topstitch_spec(rows=2) | ISO 4915 301 ×2 [확인 필요] |
| construction.bartack | 바택 | 통크, 바택 | Bartack | jsonb | ISO 4915 304 지그재그 |
| flat.placket_front | 겉단 앞단 | 덧단 | Front placket | choice | — |
| flat.placket_french | 프렌치 앞단 | 접은단 [확인 필요] | French front | choice | — |
| flat.placket_hidden | 숨은 단추 앞단 | 히든 | Hidden (fly-front) placket | choice | — |
| flat.collar_button_down | 버튼다운 칼라 | BD 칼라 | Button-down collar | choice | — |
| flat.collar_band | 밴드 칼라 | 차이나 칼라 [확인 필요] | Band collar | choice | — |
| flat.sleeve_pleat | 소매 주름 | 턱 | Sleeve pleat (cuff pleat) | count + choice | — |
| flat.locker_loop | 걸이 고리 | 루프 | Locker loop | toggle + length | Kohl's POM A129 |
| bom.button_ligne | 단추 크기 | 리뉴(L) | Ligne | integer (1 L = 0.635 mm) | buttoncare 환산표 |
| construction.grain | 식서·푸서·바이어스 | 식서, 바이어스 | Straight / cross grain, bias | enum | — |
| bom.shrinkage | 수축률 | 수축 | Shrinkage (warp/weft) | decimal % | ISO 5077, AATCC TM135 |

## 7. 22-2 P1 행 교체 + P1-D 행 추가

| P1 | 도식 / Flats (1:10, A4) | 앞·뒤 1:10 한 장, 콜아웃(F/B + 2자리, 글은 파라미터 값), 디테일 위치 표시(D01… 파선 사각), 축척 막대, "SCALE 1:10". **아래 칸 또는 다음 쪽에 디테일 사양표 (DR-28: DS id · 콜아웃 · 종류 · 선택값 · 크기·위치(실제 cm) · 봉제/BOM 연결 · 식서)** | ● | ● |
| P1-D | 디테일 확대 / Detail views (A4) | DR-25 필수 디테일 전부. 기본 1:2 (칼라·앞단·포켓·커프스·소매 트임·뒤 요크·뒤 칼라), 아트워크 1:5. 표제 "Dnn 이름 · 1:D · (앞/뒤)", 실제값 글자. 본 도식 geometry를 잘라 씀 | ● | ● |

## 8. 부록 D 파라미터 표 (1.2.0 신규분. 전문 JSON은 `_v2_1_details/*_v21.json`)

- 아래 표는 `gen_patch_tables.py`로 JSON에서 생성했습니다.
- 셔츠 `softRange`와 티셔츠 `softRange`는 `_v2/pom_defaults_women_v1.md` S7(무신사 여성 M/66 P5~P95)의 경고 범위입니다.
  - 셔츠: body_length, chest_half, hem_half, shoulder_width, sleeve_length, cuff_width
  - 티셔츠: body_length, chest_half, shoulder_width, sleeve_length, sleeve_opening_half
  - 티셔츠 hem_half, neck_width, armhole_straight, bicep_width는 ★-3 실측 표본(`_v2/research/tee_fit_sources.csv`)의 P10~P90입니다.
- 티셔츠 기본값은 시장 중앙값으로 바꿨습니다 (★-2). 이제 모든 기본값이 범위 안이고 `RANGE_*` 경고는 0입니다.

#### D-1 셔츠 shirt_basic 1.2.0 — 새 파라미터 (38개)

| key | 종류 | 라벨 KO / EN | 기본값 | 단위·범위 | 선택지 (value: KO / EN) | POM | 기본값 근거 | 표시 조건 |
|---|---|---|---|---|---|---|---|---|
| `back_length_extra` | length | 뒤 총장 추가 (뒤가 앞보다 긴 길이) / Back length extra (back longer than front) | 0 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 0 = 앞뒤 같음 (v1.1.0과 동일) |  |
| `side_vent_length` | length | 옆트임 길이 / Side vent length | 0 | cm min 0 ≤ `dist(UA, HEM_S)` [확인 필요] |  | Y | 시작값 [확인 필요]: 0 = 없음 |  |
| `waist_dart` | choice | 허리 다트 / Waist darts | `none` |  | `none`: 없음 / None<br>`back`: 뒤판만 / Back only<br>`front_back`: 앞·뒤판 / Front and back |  | 기존 템플릿: v1.1.0 = 다트 없음 |  |
| `waist_from_hps` | length | 허리선 위치 (HPS에서, 다트 중심) / Waist level from HPS (dart centre) | 40 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요]. 여성 기준 사이즈 실측으로 교체 | `waist_dart != 'none'` |
| `dart_length` | length | 다트 길이 (피시아이 전체) / Dart length (fisheye, total) | 24 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] | `waist_dart != 'none'` |
| `dart_intake` | length | 다트 분량 (허리선 폭) / Dart intake at waist | 2 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] | `waist_dart != 'none'` |
| `front_dart_from_cf` | length | 앞 다트 위치 (CF에서) / Front dart from CF | 10 | cm min 0 ≥ `placket_width/2 + 1 + dart_intake/2` [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] | `waist_dart == 'front_back'` |
| `back_dart_from_cb` | length | 뒤 다트 위치 (CB에서) / Back dart from CB | 10 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] | `waist_dart != 'none'` |
| `cuff_shape` | choice | 커프스 모서리 모양 / Cuff corner shape | `square` |  | `square`: 각진 / Square<br>`round`: 둥근 / Rounded<br>`angled`: 사선 (컷) / Angled (mitred) |  | 기존 템플릿: v1.1.0 형상 = 각진 |  |
| `cuff_corner_size` | length | 커프스 모서리 크기 / Cuff corner size | 1.5 | cm min 0 ≤ `min(cuff_height, cuff_width)/2` [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] | `cuff_shape != 'square'` |
| `cuff_button_count` | count | 커프스 단추 수 / Cuff buttons | 1 | ea min 1 max 2 |  |  | 관행: 1 = 일반 배럴 커프스, 2 = 세로 2단. 위치는 커프스 끝에서 단추 지름만큼 안쪽(겹침분 = 단추 지름 관행) [확인 필요] |  |
| `cuff_pleat_direction` | choice | 소매 턱 방향 / Sleeve pleat direction | `toward_placket` |  | `toward_placket`: 트임 쪽으로 접음 / Folded toward placket<br>`away_from_placket`: 트임 반대쪽으로 접음 / Folded away from placket |  | 시작값 [확인 필요]: 기본 방향 [확인 필요] | `cuff_pleat_count >= 1` |
| `collar_type` | choice | 칼라 종류 / Collar type | `point` |  | `point`: 포인트 칼라 (레귤러) / Point collar (regular)<br>`button_down`: 버튼다운 칼라 / Button-down collar<br>`band`: 밴드 칼라 (깃 없음) / Band collar (stand only) |  | 기존 템플릿: v1.1.0 형상 = 포인트 칼라 |  |
| `collar_length` | length | 칼라 둘레 (밴드 단추 중심~단추구멍 끝) / Collar length (button centre to far end of buttonhole) | 44.5 | cm min 0 [확인 필요] |  | U | 기존 템플릿: 기본값 = 템플릿 기본값의 목둘레 봉제선 계산값 + 밴드 단추구멍(지름×0.9 + 0.3) − 0.2, 0.5 단위 반올림 (예시값, 실측으로 교체) |  |
| `button_down_inset` | length | 버튼다운 단추구멍 위치 (칼라 끝에서) / Button-down hole from collar point | 1.3 | cm min 0.3 ≤ `collar_point` [확인 필요] |  |  | 출처: Threads: 칼라 끝에서 약 1/2 in 안쪽 | `collar_type == 'button_down'` |
| `collar_button_diameter` | length | 칼라·소형 단추 지름 / Collar (small) button diameter | 0.8 | cm min 0.5 [확인 필요] |  |  | 출처: Threads: 12–13L(약 8 mm). 1L = 0.635 mm | `collar_type == 'button_down'` |
| `overlap` | choice | 여밈 겹침 방향 / Closure overlap | `right_over_left` |  | `right_over_left`: 착용자 오른쪽이 위 (여성 관행) / Right over left (womenswear convention)<br>`left_over_right`: 착용자 왼쪽이 위 (남성 관행) / Left over right (menswear convention) |  | 관행: 여성복은 오른쪽 앞판이 위(단추는 착용자 왼쪽), 남성복은 반대. 파르코 페르 떼 여성 워크웨어 기준. v1.1.0 도식(밴드 끝 x>0)도 이 방향 |  |
| `placket_type` | choice | 앞단 종류 / Front placket type | `front_placket` |  | `front_placket`: 겉단 (덧단, 상침 2줄) / Front placket (2 rows topstitch)<br>`french_front`: 안단 (프렌치 프런트, 겉 상침 없음) / French front (no placket)<br>`hidden`: 히든 (단추 숨김, 플라이 프런트) / Hidden placket (fly front) |  | 기존 템플릿: v1.1.0 형상 = 겉단 |  |
| `spare_button_count` | count | 여분 단추 수 / Spare buttons | 0 | ea min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 0 = 없음. 부착 위치는 디테일 사양(글) [확인 필요] |  |
| `pocket_type` | choice | 포켓 종류 / Pocket type | `patch` |  | `patch`: 패치 포켓 / Patch pocket<br>`patch_flap`: 패치 + 플랩 / Patch with flap |  | 기존 템플릿: v1.1.0 형상 = 패치 | `pocket_enabled == 1` |
| `pocket_corner` | choice | 포켓 밑 모양 / Pocket bottom shape | `pointed` |  | `pointed`: 뾰족 (오각) / Pointed<br>`round`: 둥근 모서리 / Rounded corners<br>`square`: 각진 모서리 / Square<br>`angled`: 모서리 사선 / Angled corners |  | 기존 템플릿: v1.1.0 형상 = 뾰족 | `pocket_enabled == 1` |
| `pocket_side` | choice | 포켓 위치 (좌우) / Pocket side | `wearer_left` |  | `wearer_left`: 착용자 왼쪽 가슴 / Wearer's left chest<br>`both`: 양쪽 가슴 / Both chests |  | 기존 템플릿: v1.1.0 = 한쪽(x>0 = 착용자 왼쪽) | `pocket_enabled == 1` |
| `pocket_point_depth` | length | 포켓 밑 뾰족·모서리 크기 / Pocket point / corner size | 1.5 | cm min 0 ≤ `min(pocket_height/2, pocket_width/2)` [확인 필요] |  |  | 기존 템플릿: v1.1.0에 1.5 cm로 하드코딩돼 있던 값 | `pocket_enabled == 1 && pocket_corner != 'square'` |
| `pocket_hem_height` | length | 포켓 입구 접어박기 폭 / Pocket hem (facing) depth | 2 | cm min 0 ≤ `pocket_height/2` [확인 필요] |  |  | 기존 템플릿: v1.1.0에 2 cm로 하드코딩돼 있던 값 | `pocket_enabled == 1` |
| `pocket_flap_height` | length | 플랩 높이 / Flap height | 5 | cm min 0 ≤ `pocket_height` [확인 필요] |  | X | 시작값 [확인 필요]: 도식 시작값 [확인 필요] | `pocket_enabled == 1 && pocket_type == 'patch_flap'` |
| `pocket_flap_above` | length | 플랩 봉제선~포켓 입구 거리 / Flap seam above pocket mouth | 1 | cm min 0 ≤ `min(pocket_flap_height, pocket_from_hps - front_yoke_depth)` [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] | `pocket_enabled == 1 && pocket_type == 'patch_flap'` |
| `pocket_flap_button` | toggle | 플랩 단추 / Flap button | true |  |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] | `pocket_enabled == 1 && pocket_type == 'patch_flap'` |
| `locker_loop` | toggle | 로커 루프 (뒤 요크 CB) / Locker loop (back yoke CB) | false |  |  |  | 기존 템플릿: v1.1.0 = 없음 |  |
| `locker_loop_length` | length | 로커 루프 길이 / Locker loop length | 5 | cm min 0 [확인 필요] |  | Z | 시작값 [확인 필요]: 측정법 = Kohl's POM A129(끝~끝, 중심선). 값은 [확인 필요] | `locker_loop == 1` |
| `locker_loop_width` | length | 로커 루프 폭 / Locker loop width | 1 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 측정법 = Kohl's POM A129A. 값은 [확인 필요] | `locker_loop == 1` |
| `bartack_points` | multichoice | 바택(통크) 위치 / Bartack locations | [] |  | `pocket_corners`: 포켓 입구 양끝 / Pocket mouth corners<br>`sleeve_placket_top`: 소매 트임 끝 / Sleeve placket top<br>`side_vent_top`: 옆트임 끝 / Side vent top<br>`hidden_placket_tacks`: 히든 앞단 단추 사이 / Between buttons on hidden placket |  | 시작값 [확인 필요]: 기본 = 없음 (기본 셔츠). 워크웨어는 보통 켬 [확인 필요] |  |
| `bartack_length` | length | 바택 길이 / Bartack length | 0.64 | cm min 0.2 [확인 필요] |  |  | 출처: 바택 1/4 in(0.64 cm), ISO 4915 #304 지그재그 본봉 |  |
| `artwork_enabled` | toggle | 아트워크 (자수·프린트) / Artwork (embroidery / print) | false |  |  |  | 기존 템플릿: 기본 = 없음 |  |
| `artwork_view` | choice | 아트워크 면 / Artwork side | `front` |  | `front`: 앞판 / Front<br>`back`: 뒤판 / Back |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (왼가슴 로고 자수 예시 위치) | `artwork_enabled == 1` |
| `artwork_width` | length | 아트워크 가로 / Artwork width | 7 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (왼가슴 로고 자수 예시 위치) | `artwork_enabled == 1` |
| `artwork_height` | length | 아트워크 세로 / Artwork height | 4 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (왼가슴 로고 자수 예시 위치) | `artwork_enabled == 1` |
| `artwork_from_hps` | length | 아트워크 위치: HPS 선에서 상자 윗변까지 / Artwork top below HPS line | 22 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (왼가슴 로고 자수 예시 위치) | `artwork_enabled == 1` |
| `artwork_from_center` | length | 아트워크 위치: CF/CB에서 상자 중심까지 (+ = 착용자 왼쪽) / Artwork centre from CF/CB (+ = wearer's left) | 10 | cm [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (왼가슴 로고 자수 예시 위치) | `artwork_enabled == 1` |

#### D-1 셔츠 shirt_basic 1.2.0 — 새·바뀐 POM
| code | KO / EN | 측정 방법 | measure |
|---|---|---|---|
| N (변경) | 앞단 폭 / Placket width | 완성 앞단 폭 (겉단 끝~봉제선) | `{"type": "straight", "from": "PE_A", "to": "PS_A", "axis": "x"}` |
| U | 칼라 둘레 / Collar length | 칼라를 펴서 밴드 단추 중심에서 단추구멍 끝까지 | `{"type": "param", "param": "collar_length"}` |
| V | 목둘레 봉제선 (참고, 계산값) / Neck seam length (reference) | 밴드 봉제선 따라 CF~CF 전체 | `{"type": "expr", "expr": "2*(len('neck_seam') + len('back_neck_ref'))"}` |
| W | 뒤 총장 (CB) / CB length | CB 목 봉제선에서 밑단까지 수직 | `{"type": "straight", "from": "CBN", "to": "HEM_CB", "axis": "y"}` |
| X | 플랩 높이 / Flap height | 플랩 봉제선에서 플랩 끝(가장 낮은 점)까지 | `{"type": "param", "param": "pocket_flap_height"}` |
| Y | 옆트임 길이 / Side vent length | 밑단에서 트임 끝(바택)까지 옆선 따라 | `{"type": "straight", "from": "HEM_S", "to": "VT"}` |
| Z | 로커 루프 길이 / Locker loop length | 루프 끝에서 끝까지 중심선 따라 (Kohl's A129) | `{"type": "param", "param": "locker_loop_length"}` |

#### D-1 셔츠 shirt_basic 1.2.0 — 새 제약
| id | 식 | 심각도 | 메시지 KO | 표시 조건 |
|---|---|---|---|---|
| C11 | `abs(collar_length - (2*(len('neck_seam') + len('back_neck_ref')) + button_diameter*0.9 + bh_extra_cm - bh_inner_cm)) <= collar_neck_tol_cm` | warning | 칼라 둘레가 목둘레 봉제선 길이(+밴드 단추구멍)와 맞지 않습니다 |  |
| C12 | `pocket_from_cf > placket_width/2` | error | 포켓이 앞단과 겹칩니다 | `pocket_enabled == 1` |
| C13 | `pocket_from_cf + pocket_width < SP.x` | warning | 포켓이 어깨점 바깥까지 나갑니다 | `pocket_enabled == 1` |
| C14 | `pocket_flap_height < pocket_height && pocket_flap_above < pocket_flap_height` | error | 플랩이 포켓보다 길거나 포켓 입구를 덮지 못합니다 | `pocket_enabled == 1 && pocket_type == 'patch_flap'` |
| C15 | `button_down_inset < collar_point` | error | 버튼다운 위치가 칼라 길이보다 깁니다 | `collar_type == 'button_down'` |
| C16 | `cuff_corner_size*2 < min(cuff_height, cuff_width)` | error | 커프스 모서리가 커프스보다 큽니다 | `cuff_shape != 'square'` |
| C17 | `cuff_height > cuff_button_count*button_diameter` | error | 커프스 높이에 단추가 들어가지 않습니다 |  |
| C18 | `side_vent_length < dist(UA, HEM_S)` | error | 옆트임이 겨드랑점보다 위로 올라갑니다 | `side_vent_length > 0` |
| C19 | `FD_T.y > SP.y + 1 && FD_B.y < side_hem_y - 1 && FD_L.x > placket_width/2 + 1 && FD_R.x < UA.x + (HEM_S.x - UA.x)*(waist_from_hps - UA.y)/(HEM_S.y - UA.y) - 1` | error | 앞 다트 끝이 외곽선·앞단에 1 cm 이내로 붙습니다 (DR-19) | `waist_dart == 'front_back'` |
| C20 | `BD_T.y > yoke_y + 1 && BD_B.y < side_hem_y - 1 && BD_L.x > 0 && BD_R.x < UA.x + (HEM_S.x - UA.x)*(waist_from_hps - UA.y)/(HEM_S.y - UA.y) - 1` | error | 뒤 다트 끝이 요크·외곽선에 1 cm 이내로 붙습니다 (DR-19) | `waist_dart != 'none'` |
| C21 | `artwork_from_hps > 0 && artwork_from_hps + artwork_height < body_length && abs(artwork_from_center) + artwork_width/2 < chest_half/2` | warning | 아트워크 상자가 몸판 밖으로 나갑니다 | `artwork_enabled == 1` |
| C22 | `pocket_flap_above < pocket_from_hps - front_yoke_depth` | error | 플랩이 앞 요크선 위로 올라갑니다 | `pocket_enabled == 1 && pocket_type == 'patch_flap'` |
| C25 | `FD_T.y > poc_bot + 1 \|\| FD_R.x < poc_xl - 1 \|\| FD_L.x > poc_xr + 1` | error | 앞 다트가 가슴 포켓과 겹칩니다 (렌더 검토에서 발견, DR-19 준용 1 cm) | `waist_dart == 'front_back' && pocket_enabled == 1` |
| C23 | `artwork_from_hps >= if(artwork_view == 'front', front_neck_drop, back_neck_drop) + 0` | error | 아트워크 상자가 목둘레선 위로 올라갑니다 | `artwork_enabled == 1` |
| C24 | `abs(artwork_from_center) - artwork_width/2 >= placket_width/2 + 0.5` | warning | 앞 아트워크가 앞단(플라켓)과 겹칩니다 (단추·단추구멍 위 자수 불가) | `artwork_enabled == 1 && artwork_view == 'front'` |

#### D-1 셔츠 shirt_basic 1.2.0 — 콜아웃 (전체, 글은 파라미터 자리표시)
| view | id | target | 글 KO | 표시 조건 |
|---|---|---|---|---|
| front | ★F01 | `collar_leaf` | {opt:collar_type}, 칼라 끝 상침 {edge_stitch} cm | `collar_type != 'band'` |
| front | ★F06 | `band_collar_front` | 밴드 칼라 높이 {stand_height} cm | `collar_type == 'band'` |
| front | F07 | `bd_buttons` | 버튼다운 단추 Ø{collar_button_diameter} cm, 칼라 끝에서 {button_down_inset} cm | `collar_type == 'button_down'` |
| front | F02 | `placket_edge` | {opt:placket_type} {placket_width} cm · {opt:overlap} |  |
| front | F03 | `cuff_seam` | 커프스 높이 {cuff_height} cm, {opt:cuff_shape} |  |
| front | F04 | `pocket` | {opt:pocket_type} {pocket_width}×{pocket_height} cm, {opt:pocket_corner} | `pocket_enabled == 1` |
| front | F08 | `pocket_flap` | 플랩 높이 {pocket_flap_height} cm | `pocket_enabled == 1 && pocket_type == 'patch_flap'` |
| front | F05 | `front_yoke_seam` | 앞 요크 {front_yoke_depth} cm, 상침 {edge_stitch} cm | `front_yoke_depth > 0` |
| front | F09 | `front_dart` | 앞 다트 {dart_length}×{dart_intake} cm | `waist_dart == 'front_back'` |
| front | F10 | `artwork_box_f` | 아트워크 {artwork_width}×{artwork_height} cm | `artwork_enabled == 1 && artwork_view == 'front'` |
| front | F11 | `hem_topstitch` | 밑단 {opt:hem_shape}, 상침 {edge_stitch} cm |  |
| front | F12 | `side_vent_stitch` | 옆트임 {side_vent_length} cm | `side_vent_length > 0` |
| front | F13 | `bartacks_pocket` | 바택 {bartack_length} cm (ISO 304) | `has(bartack_points, 'pocket_corners') && pocket_enabled == 1` |
| back | B01 | `yoke_seam` | 뒤 요크 CB {yoke_depth} cm |  |
| back | B02 | `box_pleat` | 박스 주름 {pleat_depth} cm | `box_pleat == 1` |
| back | B03 | `sleeve_placket` | 소매 트임 {sleeve_placket_length} cm |  |
| back | B04 | `cuff_buttons` | 커프스 단추 {cuff_button_count}개 Ø{button_diameter} cm |  |
| back | B05 | `cuff_pleat_1` | 소매 턱 {cuff_pleat_count}개, {opt:cuff_pleat_direction} | `cuff_pleat_count >= 1` |
| back | B06 | `locker_loop` | 로커 루프 {locker_loop_length}×{locker_loop_width} cm | `locker_loop == 1` |
| back | B07 | `back_dart` | 뒤 다트 {dart_length}×{dart_intake} cm | `waist_dart != 'none'` |
| back | B08 | `artwork_box_b` | 아트워크 {artwork_width}×{artwork_height} cm | `artwork_enabled == 1 && artwork_view == 'back'` |
| back | B09 | `back_collar` | 뒤 칼라 {collar_back_width} cm / 밴드 {stand_height} cm | `collar_type != 'band'` |
| back | B12 | `back_band` | 밴드 칼라 뒤 {stand_height} cm | `collar_type == 'band'` |
| back | B10 | `spec:DS22` | 메인·사이즈·케어 라벨 → 라벨 사양 |  |
| back | B11 | `spec:DS21` | 여분 단추 {spare_button_count}개 → 디테일 사양 | `spare_button_count > 0` |

#### D-1 셔츠 shirt_basic 1.2.0 — 디테일 사양표 DetailSpec (P1 표)
| id | 콜아웃 | type | view | 파라미터 | 봉제 행 | BOM 행 | 표시 조건 |
|---|---|---|---|---|---|---|---|
| DS01 | F01 | collar | front | `collar_type`, `collar_point`, `collar_angle`, `collar_back_width`, `edge_stitch` | ● | ● | `collar_type != 'band'` |
| DS02 | F06 | collar_stand | front | `stand_height` | ● | ● | `collar_type == 'band'` |
| DS03 | F07 | button | front | `button_down_inset`, `collar_button_diameter` |  | ● | `collar_type == 'button_down'` |
| DS04 | F02 | placket | front | `placket_type`, `placket_width`, `overlap`, `button_count`, `button_diameter`, `buttonhole_orientation`, `first_button_from_neck`, `last_button_from_hem` | ● | ● |  |
| DS05 | F03 | cuff | front | `cuff_shape`, `cuff_corner_size`, `cuff_height`, `cuff_width`, `cuff_button_count` | ● | ● |  |
| DS06 | F04 | pocket | front | `pocket_enabled`, `pocket_type`, `pocket_corner`, `pocket_side`, `pocket_width`, `pocket_height`, `pocket_from_hps`, `pocket_from_cf`, `pocket_point_depth`, `pocket_hem_height` | ● |  | `pocket_enabled == 1` |
| DS07 | F08 | pocket_flap | front | `pocket_flap_height`, `pocket_flap_above`, `pocket_flap_button` | ● | ● | `pocket_enabled == 1 && pocket_type == 'patch_flap'` |
| DS08 | F05 | yoke | front | `front_yoke_depth` | ● |  | `front_yoke_depth > 0` |
| DS09 | B01 | yoke | back | `yoke_depth` | ● |  |  |
| DS10 | B02 | pleat | back | `box_pleat`, `pleat_depth` | ● |  | `box_pleat == 1` |
| DS11 | B03 | sleeve_placket | back | `sleeve_placket_length` | ● |  |  |
| DS12 | B05 | tuck | back | `cuff_pleat_count`, `cuff_pleat_direction` | ● |  | `cuff_pleat_count >= 1` |
| DS13 | B06 | loop | back | `locker_loop`, `locker_loop_length`, `locker_loop_width` | ● | ● | `locker_loop == 1` |
| DS14 | F09 | dart | front | `waist_dart`, `waist_from_hps`, `dart_length`, `dart_intake`, `front_dart_from_cf` | ● |  | `waist_dart == 'front_back'` |
| DS15 | B07 | dart | back | `back_dart_from_cb` | ● |  | `waist_dart != 'none'` |
| DS16 | F10 | artwork | front | `artwork_enabled`, `artwork_view`, `artwork_width`, `artwork_height`, `artwork_from_hps`, `artwork_from_center` |  | ● | `artwork_enabled == 1 && artwork_view == 'front'` |
| DS17 | B08 | artwork | back |  |  | ● | `artwork_enabled == 1 && artwork_view == 'back'` |
| DS18 | F11 | hem | front | `hem_shape`, `hem_curve_rise`, `back_length_extra` | ● |  |  |
| DS19 | F12 | vent | front | `side_vent_length` | ● |  | `side_vent_length > 0` |
| DS20 | F13 | bartack | front | `bartack_points`, `bartack_length` | ● |  | `count(bartack_points) > 0` |
| DS21 | B11 | spare_button | back | `spare_button_count` |  | ● | `spare_button_count > 0` |
| DS22 | B10 | label | back |  |  | ● |  |
| DS23 | B09 | collar | back |  | ● |  | `collar_type != 'band'` |
| DS24 | B12 | collar_stand | back |  | ● |  | `collar_type == 'band'` |
| DS25 | B04 | button | back |  |  | ● |  |

#### D-1 셔츠 shirt_basic 1.2.0 — 디테일 확대 뷰 (P1-D)
| id | 디테일 KO / EN | 원본 뷰 | 축척 | 필수 | 크롭 | 실제값 표기 | 표시 조건 |
|---|---|---|---|---|---|---|---|
| D01 | 칼라·밴드·단추 / Collar, band, buttons | front | 1:2 | ● | collar_leaf, band_collar_front, stand_end, neck_seam, band_button, bd_buttons (+1 cm) | edge_stitch, stand_height, collar_point, button_diameter |  |
| D02 | 앞단·단추·단추구멍 (1피치) / Placket, button, buttonhole (1 pitch) | front | 1:2 | ● | rect x -placket_width*1.5 - 1~placket_width*1.5 + 1, y front_neck_drop + first_button_from_neck - button_diameter*2~front_neck_drop + first_button_from_neck + button_pitch + button_diameter*2 | placket_width, edge_stitch, button_diameter |  |
| D03 | 가슴 포켓 / Chest pocket | front | 1:2 | ● | pocket, pocket_flap, flap_button, bartacks_pocket (+1 cm) | pocket_width, pocket_height, pocket_hem_height, edge_stitch | `pocket_enabled == 1` |
| D04 | 커프스·소매 턱·단추 / Cuff, pleats, buttons | back | 1:2 | ● | cuff_ref, cuff_seam, cuff_pleat_1, cuff_pleat_2, cuff_buttons (+1 cm) | cuff_height, cuff_width, button_diameter, edge_stitch |  |
| D05 | 소매 트임 / Sleeve placket | back | 1:2 | ● | sleeve_placket, cuff_opening, bartacks_sleeve_placket (+1.5 cm) | sleeve_placket_length, edge_stitch |  |
| D06 | 뒤 요크 CB·박스 주름·루프 / Back yoke CB, box pleat, loop | back | 1:2 |  | rect x -max(pleat_depth, locker_loop_width) - 3~max(pleat_depth, locker_loop_width) + 3, y yoke_y - 3~yoke_y + max(6, locker_loop_length) + 2 | pleat_depth, edge_stitch | `box_pleat == 1 \|\| locker_loop == 1` |
| D07 | 뒤 칼라·밴드 / Back collar & band | back | 1:2 | ● | back_collar, back_band (+1 cm) | collar_back_width, stand_height, edge_stitch |  |

#### D-2 티셔츠 tshirt_basic 1.2.0 — 새 파라미터 (9개)

| key | 종류 | 라벨 KO / EN | 기본값 | 단위·범위 | 선택지 (value: KO / EN) | POM | 기본값 근거 | 표시 조건 |
|---|---|---|---|---|---|---|---|---|
| `neck_trim_type` | choice | 넥 단처리 / Neck finish | `rib` |  | `rib`: 립 (넥밴드) / Rib neckband<br>`binding`: 바인딩 (바이어스) / Binding (bias)<br>`self_fabric_facing`: 안단 처리 (겉 상침 1줄) / Self-fabric facing (1 row topstitch) |  | 기존 템플릿: v1.1.0 형상 = 립 |  |
| `back_neck_tape` | toggle | 뒷목 테이프 (어깨~어깨) / Back neck tape (shoulder to shoulder) | false |  |  |  | 기존 템플릿: v1.1.0 = 없음 |  |
| `back_neck_tape_width` | length | 뒷목 테이프 폭 / Back neck tape width | 1.0 | cm min 0 [확인 필요] |  |  | 출처: 3/8 in(약 1 cm) 테이프가 일반적 | `back_neck_tape == 1` |
| `artwork_enabled` | toggle | 아트워크 (자수·프린트) / Artwork (embroidery / print) | false |  |  |  | 기존 템플릿: 기본 = 없음 |  |
| `artwork_view` | choice | 아트워크 면 / Artwork side | `front` |  | `front`: 앞판 / Front<br>`back`: 뒤판 / Back |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (앞판 중앙 프린트 예시: 기본 앞목 8 + 립 2 아래 여유 약 8 cm, 렌더 검토로 정함) | `artwork_enabled == 1` |
| `artwork_width` | length | 아트워크 가로 / Artwork width | 25 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (앞판 중앙 프린트 예시: 기본 앞목 8 + 립 2 아래 여유 약 8 cm, 렌더 검토로 정함) | `artwork_enabled == 1` |
| `artwork_height` | length | 아트워크 세로 / Artwork height | 30 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (앞판 중앙 프린트 예시: 기본 앞목 8 + 립 2 아래 여유 약 8 cm, 렌더 검토로 정함) | `artwork_enabled == 1` |
| `artwork_from_hps` | length | 아트워크 위치: HPS 선에서 상자 윗변까지 / Artwork top below HPS line | 18 | cm min 0 [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (앞판 중앙 프린트 예시: 기본 앞목 8 + 립 2 아래 여유 약 8 cm, 렌더 검토로 정함) | `artwork_enabled == 1` |
| `artwork_from_center` | length | 아트워크 위치: CF/CB에서 상자 중심까지 (+ = 착용자 왼쪽) / Artwork centre from CF/CB (+ = wearer's left) | 0 | cm [확인 필요] |  |  | 시작값 [확인 필요]: 도식 시작값 [확인 필요] (앞판 중앙 프린트 예시: 기본 앞목 8 + 립 2 아래 여유 약 8 cm, 렌더 검토로 정함) | `artwork_enabled == 1` |

#### D-2 티셔츠 tshirt_basic 1.2.0 — 새·바뀐 POM
| code | KO / EN | 측정 방법 | measure |
|---|---|---|---|

#### D-2 티셔츠 tshirt_basic 1.2.0 — 새 제약
| id | 식 | 심각도 | 메시지 KO | 표시 조건 |
|---|---|---|---|---|
| C7 | `neck_rib > coverstitch_gauge` | error | 바인딩 폭이 커버스티치 간격보다 좁습니다 | `neck_trim_type == 'binding'` |
| C8 | `artwork_from_hps > 0 && artwork_from_hps + artwork_height < body_length && abs(artwork_from_center) + artwork_width/2 < chest_half/2` | warning | 아트워크 상자가 몸판 밖으로 나갑니다 | `artwork_enabled == 1` |
| C9 | `neck_rib + back_neck_tape_width < front_neck_drop - back_neck_drop` | warning | 뒷목 테이프가 앞목 아래로 내려옵니다 | `back_neck_tape == 1` |
| C10 | `artwork_from_hps >= if(artwork_view == 'front', front_neck_drop, back_neck_drop) + neck_rib` | error | 아트워크 상자가 목둘레 트림과 겹칩니다 (렌더 검토에서 발견) | `artwork_enabled == 1` |

#### D-2 티셔츠 tshirt_basic 1.2.0 — 콜아웃 (전체, 글은 파라미터 자리표시)
| view | id | target | 글 KO | 표시 조건 |
|---|---|---|---|---|
| front | ★F01 | `front_rib_seam` | {opt:neck_trim_type} {neck_rib} cm | `neck_trim_type != 'self_fabric_facing'` |
| front | ★F06 | `neck_facing_stitch_f` | 안단 처리, 상침 {neck_rib} cm | `neck_trim_type == 'self_fabric_facing'` |
| front | F02 | `hem_stitch_1` | 밑단 {hem_height} cm, 커버스티치 {coverstitch_gauge} cm |  |
| front | F03 | `sleeve_stitch_1` | 소매단 {sleeve_hem_height} cm |  |
| front | F04 | `back_neck_tape` | 뒷목 테이프 {back_neck_tape_width} cm | `back_neck_tape == 1` |
| front | F05 | `artwork_box_f` | 아트워크 {artwork_width}×{artwork_height} cm | `artwork_enabled == 1 && artwork_view == 'front'` |
| back | B01 | `back_rib_seam` | 뒷목 {opt:neck_trim_type} {neck_rib} cm | `neck_trim_type != 'self_fabric_facing'` |
| back | B04 | `neck_facing_stitch_b` | 뒷목 안단 상침 {neck_rib} cm | `neck_trim_type == 'self_fabric_facing'` |
| back | B02 | `artwork_box_b` | 아트워크 {artwork_width}×{artwork_height} cm | `artwork_enabled == 1 && artwork_view == 'back'` |
| back | B03 | `spec:DS08` | 라벨 → 라벨 사양 |  |

#### D-2 티셔츠 tshirt_basic 1.2.0 — 디테일 사양표 DetailSpec (P1 표)
| id | 콜아웃 | type | view | 파라미터 | 봉제 행 | BOM 행 | 표시 조건 |
|---|---|---|---|---|---|---|---|
| DS01 | F01 | neck_trim | front | `neck_trim_type`, `neck_rib`, `coverstitch_gauge` | ● | ● | `neck_trim_type != 'self_fabric_facing'` |
| DS02 | F06 | neck_trim | front |  | ● |  | `neck_trim_type == 'self_fabric_facing'` |
| DS03 | F02 | hem | front | `hem_height` | ● |  |  |
| DS04 | F03 | sleeve | front | `sleeve_hem_height` | ● |  |  |
| DS05 | F04 | neck_trim | front | `back_neck_tape`, `back_neck_tape_width` | ● | ● | `back_neck_tape == 1` |
| DS06 | F05 | artwork | front | `artwork_enabled`, `artwork_view`, `artwork_width`, `artwork_height`, `artwork_from_hps`, `artwork_from_center` |  | ● | `artwork_enabled == 1 && artwork_view == 'front'` |
| DS07 | B02 | artwork | back |  |  | ● | `artwork_enabled == 1 && artwork_view == 'back'` |
| DS08 | B03 | label | back |  |  | ● |  |
| DS09 | B01 | neck_trim | back |  | ● |  | `neck_trim_type != 'self_fabric_facing'` |
| DS10 | B04 | neck_trim | back |  | ● |  | `neck_trim_type == 'self_fabric_facing'` |

#### D-2 티셔츠 tshirt_basic 1.2.0 — 디테일 확대 뷰 (P1-D)
| id | 디테일 KO / EN | 원본 뷰 | 축척 | 필수 | 크롭 | 실제값 표기 | 표시 조건 |
|---|---|---|---|---|---|---|---|
| D01 | 넥 단처리 (앞·뒤목) / Neck finish | front | 1:2 | ● | front_neck_ref, back_neck_inside (+neck_rib + 1.5 cm) | neck_rib, coverstitch_gauge |  |
| D02 | 소매단 커버스티치 / Sleeve hem coverstitch | front | 1:2 | ● | sleeve_hem_ref (+sleeve_hem_height + 1.5 cm) | sleeve_hem_height, coverstitch_gauge |  |
| D03 | 밑단 커버스티치 (CF에서 12 cm 구간) / Hem coverstitch (12 cm from CF) | front | 1:2 | ● | rect x -1~12, y body_length - hem_height - 1.5~body_length + 1 | hem_height, coverstitch_gauge |  |
| D04 | 아트워크 위치 / Artwork placement | front | 1:5 |  | artwork_box_f, artwork_dim_v_f (+2 cm) | artwork_width, artwork_height, artwork_from_hps | `artwork_enabled == 1 && artwork_view == 'front'` |

## 9. 검증 방법 (27장 테스트 계획에 행 추가)

| 종류 | 도구 | 범위 | 기준 |
|---|---|---|---|
| 참조 검사 | `python3 validate_refs.py T.json [--engine v21\|path]` | 정적 S01~S11, 동적 D01~D03 (단일 옵션 변형 전부) | error 0 |
| 퍼즈 2종 | `python3 fuzz_v21.py` | (a) 균일 100, (b) 유효 100 (seed 1) | (a) 예외 0·NaN 0·GEOM uncovered 0, (b) GEOM 0 |
| 렌더 | `render_combos.py` | 셔츠 5조합·티 3조합 × (P1 1:10 + P1-D 1:2) | 눈 확인 + 위 두 검사 |

## 10. 남은 것 (2차)
- 밴드 칼라 앞 끝 모양 (둥근/각진), 조절형 2단 커프스, 소매 트임 겹침분·트임 단추(DR-21 완전 충족)
- 안쪽 뷰, 개더·셔링
- 라벨 위치 기호 도식 (지금은 `spec:` 콜아웃 + 필드만)
- 식서·수축·단추·실은 필드로만 기록 (도식 기호 없음)
