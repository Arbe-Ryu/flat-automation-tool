## 부록 D. 템플릿 (v3 기준 1.2.0 + 필수 코드 변경, 아래 JSON 전문은 1.1.0 골격)

### D-0. v3 기준과 필수 코드 변경 (MUST, T08·T14 착수 전)

**기준 파일.** v3 엔진이 읽는 템플릿은 1.2.0이다: `_v2_1_details/shirt_basic_v21.json`, `_v2_1_details/tshirt_basic_v21.json` (생성기 `_v2_1_details/build_templates_v21_details.py`, 입력 `_v2_1_details/base/*_v1.1.0.json`). 이 파일들을 `packages/flat-engine/templates/shirt_basic.json`·`tshirt_basic.json`으로 옮기기 전에 아래 수정을 **생성 스크립트에 먼저** 하고 JSON을 다시 만든다 (JSON만 고치면 다음 생성 때 되돌아간다). D-1·D-2의 1.1.0 JSON 전문은 골격 설명용이고, 아래 ①②를 이미 반영해 두었다.

| # | 변경 | 근거 | 고칠 파일 (개수) |
|---|---|---|---|
| ① | 상침 오프셋 거리 `"distanceCm":"edge_stitch*2"` → `"edge_stitch"` (전부) | DR-22: 지면 간격 하한 0.6 mm는 렌더러가 적용한다. 식에서 ×2를 하면 실제 2배(0.3 cm) 위치에 그려지는 이중 계산 (디테일 패치 충돌 5) | `_v2/templates/build_templates.py`(6), `_v2/templates/build_shirt_v21.py`(1), `_v2/templates/shirt_basic.json`(7), `_v2_1_details/base/shirt_basic_v1.1.0.json`(7), `_v2_1_details/build_templates_v21_details.py`(7), `_v2_1_details/shirt_basic_v21.json`(14 = 1.1.0에서 온 7 + 1.2.0 신규 7). 티셔츠는 0 |
| ② | 개발자 v2.1의 커프스 단추 삭제: 점 `CUFF_BTN`과 뒤 뷰 closure `{type:'button', at:'CUFF_BTN', mirror:true, diameterCm:'button_diameter*0.9', …}` | AD-10: 커프스 단추는 1.2.0 `cuff_buttons` 하나로만 그린다(1~2개, 구멍 방향, 지름 ×1.0). 둘 다 두면 단추가 두 번 그려짐 (디테일 패치 충돌 1·2) | `_v2/templates/build_shirt_v21.py`(93행 점, 95행 closure), `_v2/templates/shirt_basic.json`(점 1, closure 1). 1.2.0 JSON에는 원래 없음 |
| ③ | 13-2 ClosureDef 확장(`items`, `count`, `orientation`/`dir`/`towardEdge`, `hidden`, `bartack`), zod 스키마 동기화 | `cuff_buttons`·`band_button`·바택을 받기 위해. `.strict()`라 빠지면 `TEMPLATE_INVALID` | `packages/flat-engine/src/schema.ts` (T08) |
| ④ | 템플릿 린트 추가: `distanceCm` 식에 `*2` 등 간격 확대, 같은 뷰 단추 중심 0.05 cm 이내 중복 | ①② 재발 방지 | `packages/flat-engine/src/lint.ts` (T08) |
| ⑤ | 티셔츠 기본값 6개 (AD-11) — 1.2.0 JSON에 이미 반영됨. 밑단·목너비·진동·소매통 4개는 「시장 실측 분석 반영 예정」(D11) | `_v2/pom_defaults_women_v1.csv` | 패션 전문가 갱신 후 `build_templates_v21_details.py`의 `TEE_MEDIAN`·`SOFT`와 `tshirt_basic_v21.json` 함께 |

- 확인 방법: 수정 후 `python3 _v2_1_details/validate_refs.py`(0 error), `python3 _v2_1_details/fuzz_v21.py`(예외 0), `grep -c "edge_stitch\*2"` = 0, `grep -c CUFF_BTN` = 0. 참조 구현으로 다시 잰 1.2.0 경계 상자: 셔츠 137.9 × 79.0 cm, 티셔츠 70.3 × 58.5 cm (15-8 크롭 표와 같은 실행).
- 남은 출처 없는 계수 [확인 필요]: 밴드 단추구멍 길이 `button_diameter*0.9`(1.2.0 `band_button`)와 칼라 둘레 제약 C11의 같은 항. 커프스 결정(AD-10)과는 별개이며 D10에 포함.
- `_v2_1_details/render/`의 PNG·SVG는 ① 수정 전 결과다. 골든으로 쓰지 말고 T14에서 다시 만든다.

### D-0b. 1.2.0에서 추가·변경된 정의 (패션 전문가 디테일 패치, `gen_patch_tables.py`로 JSON에서 생성)

- 셔츠 `softRange`와 티셔츠 `softRange`는 `_v2/pom_defaults_women_v1.md` S7(무신사 여성 M/66 P5~P95)의 경고 범위다 (셔츠: body_length, chest_half, hem_half, shoulder_width, sleeve_length, cuff_width / 티셔츠: body_length, chest_half, hem_half, shoulder_width, sleeve_length, sleeve_opening_half).
- 티셔츠 기본값 변경(AD-11):

| key (POM) | 1.1.0 | 1.2.0 (v3) | 근거 | 상태 |
|---|---|---|---|---|
| body_length (A) | 72 | 58.5 | TS-A 중앙값, n=53 | 확정 (AD-11) |
| chest_half (B) | 56 | 44.0 | TS-B 중앙값, n=53. 2 × 44 − 88 = 여유 0 (니트라 허용) | 확정 (AD-11) |
| hem_half (C) | 56 | 48.5 (자리값) | TS-C 중앙값, n=15 | **시장 실측 분석 반영 예정** (D11) |
| shoulder_width (E) | 50 | 38.6 | TS-E 중앙값, n=53 | 확정 (AD-11) |
| sleeve_length (G) | 22 | 18.3 | TS-G 중앙값, n=53 | 확정 (AD-11) |
| sleeve_opening_half (H) | 19 | 16.0 | TS-H 중앙값, n=14 | 확정 (AD-11) |
| neck_width (I) | 19 | 19 (자리값) | 출처 없음 | **시장 실측 분석 반영 예정** (D11) |
| armhole_straight (F) | 24 | 24 (자리값) | 출처 없음 (CSV TS-F는 측정법이 달라 쓰지 않음) | **시장 실측 분석 반영 예정** (D11) |
| bicep_width (M) | 22 | 22 (자리값) | 출처 없음 | **시장 실측 분석 반영 예정** (D11) |

- 새 기본값 검사(2026-10-28, 디테일 패치 ★-2): 규칙 위반 0, 입력 범위 위반 0, `RANGE_*` 경고 0. 진동 밑점 y 27.85 < 총장 58.5, 목너비 19 < 어깨 38.6, 아트워크 18~48 cm는 밑단 상침선 56 위. 제약 C8 아래 한계를 `body_length − hem_height`로 강화.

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

