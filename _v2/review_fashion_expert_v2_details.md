# 디자인·디테일 기록 전수 점검 (패션 실무 관점) v2

대상: PRD_도식화자동화툴_v2.md(DR-01~24, 13-2, 15장, 19·20장, 22-2), _v2/field_definitions.json(103필드), _v2/templates/shirt_basic.json·tshirt_basic.json, 렌더 _review/shirt_default_svg.png
작성 2026-10-28 (KST). PRD·템플릿은 수정하지 않음. 판정: ① 도식에 그려짐(파라미터 있음) ② 필드·콜아웃 글로만 기록 ③ 기록 불가(구조화된 칸이 없거나 그릴 수 없음)

## 1. 판정 요약
1. 셔츠 기본형의 치수 골격(총장·가슴·어깨·소매·커프스·칼라 밴드·포인트·앞단·단추·포켓·뒤 요크·박스 주름)은 ①로 그려진다. 그러나 **칼라·앞단·포켓·커프스의 "종류·형태"를 고르는 파라미터가 없어** 기본형과 다른 디자인은 콜아웃 글(②)에만 의존한다.
2. 현장에서 반드시 질문이 오는 **앞 요크(어깨) 봉제선, 커프스 단추·단추구멍, 소매 턱, 바택, 원단 결(식서), 수축률, 라벨 종류별 위치, 디테일 확대도**는 ③ 또는 사실상 ③이다. 다트·턱·개더·셔링은 DR 규칙(DR-18~20)만 있고 템플릿 파라미터가 없어 여성 워크웨어 확장에 바로 걸린다.
3. 수정 핵심은 "더 많이 그리기"보다 **모든 디테일을 구조화된 디테일 사양(F04-08 신규)으로 콜아웃 ID에 묶고, DR-25로 누락을 막는 것**이다. 그 위에 셔츠·티셔츠에서 질문 빈도가 높은 항목만 MVP 파라미터·경로로 추가한다.

## 2. 디테일 커버리지 표

### 2-1. 디자인 요소
| # | 항목 | 상태 | 근거 (PRD 섹션 / 필드·키) | 심각도 |
|---|---|---|---|---|
| D01 | 칼라 종류 (포인트/버튼다운/와이드/밴드칼라 등) | ② | 템플릿은 포인트 칼라 1종 고정, `collar_type` 없음. F02-04·콜아웃 글만 | 높음 |
| D02 | 칼라 밴드 높이·밴드 단추 | ① | `stand_height`, closures[1] (밴드 가로 단추구멍) | 낮음 |
| D03 | 밴드 앞끝 형태 (라운드/각) | ③ | `STAND_END` 직선 고정 | 중간 |
| D04 | 칼라 포인트 길이·각도·뒤 칼라 폭 | ① | `collar_point`, `collar_angle`, `collar_back_width` | 낮음 |
| D05 | 칼라(목) 둘레 / 버튼다운 단추 | ③ | POM 없음, 버튼다운 단추 closure 없음 | 높음 |
| D06 | 넥라인 형태 (크루/V/스쿱/헨리) | ② | 티셔츠는 크루 곡선 1종. `neckline_type` 없음 | 중간 |
| D07 | 넥라인 깊이 (앞·뒤) | ① | `front_neck_drop`, `back_neck_drop` | 낮음 |
| D08 | 립 폭 / 립 조직·백넥 테이프 / 바이어스 단처리 | ①/②/③ | `neck_rib` ① · 조직·테이프는 BOM 글 ② · 바이어스 넥 처리는 형태 선택 없음 ③ | 중간 |
| D09 | 앞단(플래킷) 폭 | ① | `placket_width` | 낮음 |
| D10 | 앞단 종류 (겉단/안단(프렌치 프런트)/히든) | ③ | 선택 파라미터·경로 분기 없음 | 높음 |
| D11 | 여밈 겹침 방향 (남/여) | ③ | DR-10에 `overlap`이 있으나 템플릿 params에 없음. F04-05는 글 칸 | 높음 |
| D12 | 포켓 유무·크기·위치 | ① | `pocket_enabled/width/height/from_hps/from_cf` | 낮음 |
| D13 | 포켓 종류 (패치/플랩/웰트)·플랩 | ③ | 패치 1종 고정 | 높음 |
| D14 | 포켓 모서리 형태 | ③ | `POC_BM` 뾰족 하단 고정(1.5 cm 하드코딩) | 중간 |
| D15 | 포켓 개수 (좌/우/양쪽) | ③ | `mirror:false` 한쪽 고정 | 중간 |
| D16 | 뒤 요크 깊이 | ① | `yoke_depth` (직선만) | 낮음 |
| D17 | 앞 요크(어깨 앞으로 넘어온 봉제선) | ③ | 앞 뷰에 경로 없음. 렌더 확인 결과 어깨 봉제선 미표시 (DR-13 위반 소지) | 높음 |
| D18 | 더블 요크 (겉·안 요크) | ② | BOM·봉제 글만 | 중간 |
| D19 | 요크 형태 (곡선/포인트) | ③ | 직선 고정 | 낮음 |
| D20 | 뒤 박스 주름 | ① | `box_pleat`, `pleat_depth` | 낮음 |
| D21 | 사이드 주름(쌍)·센터 주름 선택 | ③ | 박스 1종 | 중간 |
| D22 | 다트 (여성 셔츠 앞·뒤) | ③ | DR-19 규칙만, 템플릿 파라미터 없음 | 높음 (여성 확장) |
| D23 | 턱·개더·셔링 | ③ | DR-18·20 규칙만, 파라미터 없음 | 중간 (여성 확장 시 높음) |
| D24 | 소매 형태 (셋인/래글런/드롭) | ③ | 셋인 1종. DR-13의 `shoulder_drop_extension`은 템플릿에 없음 | 중간 |
| D25 | 반소매 셔츠 (커프 없는 소매단) | ③ | 셔츠 템플릿은 커프스 필수 구조 | 중간 |
| D26 | 커프스 높이·폭 | ① | `cuff_height`, `cuff_width` | 낮음 |
| D27 | 커프스 모서리 형태 (각/라운드/컷) / 프렌치 커프 | ③ | 직사각형 고정 | 중간 |
| D28 | 커프스 단추 수·단추구멍 | ③ | 커프스 closure 없음. 렌더에 커프 단추 없음 | 높음 |
| D29 | 소매 턱(커프스 쪽 주름) 수·방향 | ③ | 경로·파라미터 없음 | 높음 |
| D30 | 소매 트임 길이 / 종류(검렛·바인딩) / 검렛 단추 | ①/③/③ | `sleeve_placket_length` ① (뒤 뷰만) · 종류·단추 없음 | 중간 |
| D31 | 밑단 형태 (라운드 테일/일자) | ① | `hem_shape`, `hem_curve_rise` | 낮음 |
| D32 | 사이드 트임 | ③ | DR-21 규칙만 | 중간 |
| D33 | 앞뒤 길이 차 | ③ | 앞·뒤 뷰가 같은 `body_length` | 중간 |
| D34 | 루프·탭 (로커 루프, 롤업 탭, 행거 루프) | ③ | 없음 | 중간 (워크웨어 높음) |
| D35 | 단추 개수·첫/끝 위치·간격 | ① | `button_count`, `first_button_from_neck`, `last_button_from_hem`, `button_pitch`(파생) | 낮음 |
| D36 | 단추 크기 (cm / 리뉴 L) | ①/② | `button_diameter` cm ① · 리뉴 표기는 BOM 글 ② | 중간 |
| D37 | 단추구멍 방향 | ① | `buttonhole_orientation` (DR-12) | 낮음 |
| D38 | 여분 단추 (수·부착 위치) | ② | BOM 수량 글만 | 중간 |
| D39 | 지퍼·스냅 | ② | 13-2 ClosureDef·DR-11은 있으나 셔츠·티셔츠 템플릿에 없음 | 낮음 (워크웨어 중간) |
| D40 | 자수·프린트·아플리케 위치·크기·기법 | ② | F07-05 `colour.artwork` {placement, technique, dimension} 글. 도식 위 위치 상자 없음, 기준점(HPS/CF) 구조 없음 | 높음 |
| D41 | 배색 패널 | ② | DR-24, P5 배색 뷰, `colorway_mappings` | 낮음 |
| D42 | 파이핑·트리밍 | ③ | 경로 레이어·파라미터 없음 | 중간 |
| D43 | 라벨(메인/사이즈/케어) 종류별 위치·부착법 | ② | F09-01 `label.labels` string 1칸, `label_specs.label_position` 시장별 1개 | 높음 |
| D44 | 디테일 확대도 (칼라·커프스·포켓) | ③ | 13-2에 `view:'detail'` 타입만 있음. 템플릿에 detail 뷰 0개, F04-02 조건부·보류 | 높음 |
| D45 | 안쪽면·심지 위치·안감 | ② | F08-07 `construction.interlining` 글, `hidden` 레이어는 있으나 안쪽 뷰 없음 | 중간 |
| D46 | 콜아웃 연결 | ② | 셔츠 콜아웃 3개뿐. `F03.target:"cuff"`는 존재하지 않는 경로 id (DR-01/K07 검사 시 실패 예상) | 높음 |

### 2-2. 봉제 디테일
| # | 항목 | 상태 | 근거 | 심각도 |
|---|---|---|---|---|
| S01 | 스티치 종류 (본봉/오버록/삼봉·커버) | ② | `seam_specs.stitch_type` (ISO 4915), 20-1 프리셋 | 낮음 |
| S02 | 쌍침 | ② | 301 + `topstitch_rows=2`로만 가능. 19-2 용어집에 "쌍침" 없음 | 중간 |
| S03 | 상침 폭·끝 상침 거리 | ①/② | `edge_stitch`, `topstitch_width`는 옷 전체 공통 1값 ① · 부위별 값은 seam_specs ② (도식과 연동 안 됨) | 중간 |
| S04 | 시접 처리 (통솔/쌈솔/가름솔/오버록/바이어스) | ② | 20-1 프리셋, F08-02 | 낮음 |
| S05 | 실 색·호수 | ② | `thread` string 1칸 (색·호수 분리 없음) | 중간 |
| S06 | 바택(통크)·보강 위치 | ③ | closure·레이어·필드 없음 | 높음 |
| S07 | 땀수 단위 | ② | F08-03 SPI + 땀/cm. "3 cm당 n땀" 표기 [확인 필요] | 중간 |
| S08 | 단추 다는 법·단추구멍 종류 (일자/아일릿) | ③ | 구멍 길이 규칙(DR-12)만 | 낮음 |
| S09 | 티셔츠 커버스티치 간격·밑단 접기 폭 | ① | `coverstitch_gauge`, `hem_height`, `sleeve_hem_height` | 낮음 |

### 2-3. 원단·부자재
| # | 항목 | 상태 | 근거 | 심각도 |
|---|---|---|---|---|
| M01 | 원단 결(식서)·바이어스 재단 부위 | ③ | 부위별 결 방향 칸 없음 | 높음 |
| M02 | 무늬 맞춤 (체크·스트라이프) | ② | F07-06 `colour.pattern_matching` 글, K14 수동 | 중간 |
| M03 | 수축률 (경·위) | ② (사실상 ③) | F06-13 `bom.fabric_tests` jsonb 조건부·보류에 묻힘 | 높음 |
| M04 | 심지 종류·부위 | ② | F08-07, BOM `bom.interlining` | 중간 |
| M05 | 단추 사양 (소재·리뉴·구멍 수·색) | ② | F06-07 `bom.size_and_spec` string | 중간 |
| M06 | 원단 방향성 (기모·광택 한 방향 재단) | ③ | 없음 | 낮음 |

**집계**
- ③ 기록 불가: 26건 (D03, D05, D10, D11, D13, D14, D15, D17, D19, D21, D22, D23, D24, D25, D27, D28, D29, D32, D33, D34, D42, D44, S06, S08, M01, M06)
- 일부가 ③인 혼합 판정: 2건 (D08 바이어스 단처리, D30 트임 종류·검렛 단추)
- 사실상 ③: 1건 (M03 수축률)
- 높음 16건: D01, D05, D10, D11, D13, D17, D22, D28, D29, D40, D43, D44, D46, S06, M01, M03. 이 중 ③(사실상 포함)이 12건이고, D01·D40·D43은 ②, D46은 연결 오류입니다.

## 3. 수정안 (PRD는 직접 고치지 않음 — 구현자가 옮길 문구)

범위값 표기 원칙: 아래에 숫자 범위를 새로 박지 않는다. 신규 길이 파라미터의 min/max/default는 `[설정값][확인 필요]`로 시드하고 의류 기술 담당(29장)이 확정한다. 0 = "없음"을 뜻하는 하한만 고정한다.

### 3-1. MVP 필수

**MVP-1. 신규 필드 F04-08 디테일 사양 (6장, field_definitions.json, 13-3, 14-2)**
- 행 추가: `| 04 | F04-08 | 디테일 사양 / Detail specs | flat.detail_specs | detail_spec[] | 필수 | 공장제안 | D |` → 103 → 104필드 (6장 합계·T05 시드 개수 테스트 수정).
- 타입(13-3에 추가):
```ts
export type DetailType = 'collar'|'collar_stand'|'neckline'|'neck_trim'|'placket'|'pocket'|'pocket_flap'|'yoke'|'pleat'|'tuck'|'dart'|'gather'|'shirring'
  |'sleeve'|'cuff'|'sleeve_placket'|'hem'|'vent'|'loop'|'tab'|'button'|'buttonhole'|'spare_button'|'zipper'|'snap'|'bartack'
  |'artwork'|'piping'|'contrast_panel'|'label'|'interlining'|'lining'|'other';
export interface DetailSpec {
  calloutId: string;                 // 'F05' — 반드시 annotation_pins에 존재
  type: DetailType; view: 'front'|'back'|'detail'|'inside';
  variant?: string;                  // 템플릿 choice 값 또는 자유 (예 'button_down')
  position?: { ref: 'HPS'|'CF'|'CB'|'SP'|'side_seam'|'hem'|'neck_seam'|'cuff_seam'; dxCm?: number; dyCm?: number };
  size?: { widthCm?: number; heightCm?: number; lengthCm?: number; depthCm?: number };
  count?: number; direction?: 'toward_cf'|'toward_side'|'up'|'down'|'left'|'right';
  side?: 'wearer_left'|'wearer_right'|'both'|'center';
  grain?: 'straight'|'cross'|'bias';  // 부위 결 방향 (M01)
  technique?: I18nText;              // 자수·프린트 기법, 단처리 등
  bomItemIds?: string[]; seamSpecIds?: string[]; pomCodes?: string[];
  note?: I18nText; status: FieldStatus;
}
```
- DB: `flats.detail_specs jsonb not null default '[]'` 컬럼 추가 (또는 별도 표 `detail_specs`, version_id FK, RLS·감사 트리거 동일 적용).
- 템플릿 파라미터와의 관계: 템플릿이 그린 디테일(포켓·요크 등)은 `generate` 시 DetailSpec 행을 자동 생성(`source='template_default'`)하고 파라미터 값과 동기화. 템플릿이 그리지 못하는 디테일은 사용자가 행을 추가하고 콜아웃 핀을 찍는다 → 모든 디테일이 최소 ②가 된다.

**MVP-2. 신규 도식 규칙 DR-25~DR-27 (16-2 표에 추가, T12 범위에 포함)**
| ID | 규칙 | 구현·파라미터 | 수용 테스트 | 근거 |
|---|---|---|---|---|
| DR-25 | 디테일 기록 완전성 | 켜진 디테일(toggle·choice ≠ none, DetailSpec 행)마다 콜아웃 1개 + DetailSpec 1행. 콜아웃 `target`은 존재하는 경로 id 또는 DetailSpec. 봉제가 있는 디테일은 `seamSpecIds` ≥ 1, 부자재가 있는 디테일(단추·라벨·지퍼·심지)은 `bomItemIds` ≥ 1. 위반 error | 셔츠 기본값에서 콜아웃 없는 디테일 0. `target:"cuff"`처럼 없는 id → 실패 픽스처 | 현장 RFI 방지, K07 |
| DR-26 | 앞·뒤에서 보이는 봉제선은 양쪽 뷰에 | 뒤 요크가 어깨를 넘어오는 템플릿은 앞 뷰에 `front_yoke_seam`을 그린다. 소매 트임·커프스 단추처럼 한 뷰에만 보이는 요소는 `visibleIn` 명시 | 셔츠 앞 뷰에 어깨(요크) 봉제선 경로 존재 | [TIP p.2] 7 |
| DR-27 | 작은 디테일은 확대도 | 디테일 크기(최대 변)가 지면 1:5에서 판독 한계 미만이거나 상침 2줄 이상이 겹치는 부위(칼라·커프스·포켓·앞단 끝)는 `detail` 뷰를 자동 생성(축척 1:2, 15-2의 MAY를 MUST로). 판독 한계 값은 [설정값][확인 필요] | 셔츠 기본값 → 칼라·커프스 확대도 2개 생성, 각 뷰에 "SCALE 1:2" | 15-2 디테일 뷰 |

**MVP-3. 셔츠 템플릿 파라미터 추가 (부록 D-1, shirt_basic.json)** — 질문 빈도 높은 순
| key | kind | 선택지 / 범위 | 그리기 영향 |
|---|---|---|---|
| `overlap` | choice | `right_over_left` / `left_over_right` (DR-10 기본값 규칙 그대로) | 단추구멍 쪽·밴드 끝 반전 |
| `collar_type` | choice | `point` / `button_down` / `band`(밴드칼라, 깃 없음) | `button_down`이면 깃 끝 단추 closure 추가, `band`면 `collar_leaf` 숨김 |
| `stand_front_shape` | choice | `square` / `round` | `STAND_END` 모서리 곡선 |
| `placket_type` | choice | `front_placket`(겉단) / `french_front`(안단, 겉 상침 없음) / `hidden`(히든, 단추 숨김) | `placket_seam`·단추 표시 분기 |
| `front_yoke_drop` | length | 0 = 앞 요크 없음, max [설정값] | 앞 뷰 `front_yoke_seam` (HPS–SP 평행선) |
| `pocket_type` | choice | `patch` / `patch_flap` | 플랩 경로 + 플랩 단추 |
| `pocket_corner` | choice | `pointed` / `round` / `square` / `angled` | 하단 형태 (하드코딩 1.5 cm → 파라미터 `pocket_point_depth`) |
| `pocket_side` | choice | `wearer_left` / `both` | 반대쪽 포켓 미러 |
| `cuff_shape` | choice | `square` / `round` / `angled` | 커프스 바깥 모서리 |
| `cuff_button_count` | count | 1 / 2 | 커프스 closure(가로 단추구멍) |
| `sleeve_pleat_count` | count | 0 = 없음, max [설정값] | 커프스 봉제선 위 `pleat` 레이어 짧은 접힘선 + 방향 |
| `sleeve_pleat_direction` | choice | `toward_placket` / `away_from_placket` | 화살표 방향 (DR-20) |
| `back_length_extra` | length | 0 = 앞뒤 같음 | 뒤 뷰 `HEM_C.y` = body_length + 값 |
| `side_vent_length` | length | 0 = 없음 | DR-21 트임 표시 |
| `locker_loop` | toggle | — | 뒤 요크 CB 아래 루프 경로 |
| `bartack_points` | choice[] | `pocket_corners` / `placket_bottom` / `sleeve_placket_top` / `side_vent_top` | closure `type:'bartack'` 기호 |
| `spare_button_count` | count | 0 이상 | BOM 수량 자동 + DetailSpec(`spare_button`, 위치는 글) |
- 13-2 `ClosureDef.type`에 `'bartack'` 추가, 렌더 기호 = 짧은 지그재그 막대(굵기 0.15 mm, DR-03 기존 세트 안).
- 경로 추가: 앞 뷰 `front_yoke_seam`(+상침), 커프스 closures, `sleeve_pleats`, 커프스 위 단추 표시를 앞·뒤 뷰에 (DR-26).
- 콜아웃 수정: `F03.target` → `cuff_seam`(현재 없는 id 'cuff'). 기본 콜아웃에 칼라·앞단·포켓·요크·박스 주름·소매 트임·커프스·밑단·라벨 9종 이상.
- POM 추가: `collar_length`(칼라 둘레, 밴드 단추 중심–단추구멍 끝, `measure.type:'param'`), 소매통·소매부리·커프스 둘레. 허용오차 값은 [확인 필요].

**MVP-4. 티셔츠 템플릿 (부록 D-2)**
- `neck_trim_type` choice: `rib` / `binding`(바이어스·바인딩) / `self_fabric_facing`. 선택에 따라 오프셋 경로 1줄/2줄과 콜아웃 문구가 바뀐다.
- `back_neck_tape` toggle (안쪽 뷰·콜아웃, BOM 연결 필수 → DR-25).
- `artwork_enabled` toggle + DetailSpec(`artwork`): 도식 위에 위치 상자(레이어 `hidden` 점선 재사용, 출력함)와 기준점 거리(HPS 아래 dy, CF 기준 dx) 치수선. 기법·원본 파일은 F07-05와 같은 행으로 연결(중복 입력 금지: F07-05가 DetailSpec을 참조).
- `neckline_type`은 MVP에서 `crew`만 그리고, 다른 값은 DetailSpec 글(②)로 받는다 (그리기는 2차).

**MVP-5. 라벨·원단·부자재 칸 구조화 (6장, 14-2 label_specs·bom_items, 19-1)**
- `label_specs`에 `labels jsonb` = `[{kind:'main'|'size'|'care'|'brand_tab'|'hang_tag', position:'inside_cb_neck'|'below_main'|'left_side_seam'|'hem'|'other', offsetCm?, attach:'four_sides'|'two_ends'|'top_only'|'loop_fold'|'other', calloutId}]` 추가. F09-01은 이 배열로 타입 변경. P6 라벨 위치 도식에 kind별 표시. 부착법 현장 용어(4면·2면 봉제 등) [확인 필요].
- `bom_items`(fabric)에 `shrinkage_warp_pct numeric(4,1)`, `shrinkage_weft_pct numeric(4,1)`, `shrinkage_method text`, `nap_direction boolean` 추가. 새 필드 `F06-15 bom.shrinkage` (decimal % ×2 + method, 원단 행마다 필수, 기본 상태 보류). 허용 범위 [설정값][확인 필요].
- 부위별 결 방향은 DetailSpec.`grain`으로 기록하고, P4(또는 P2) 재단 메모 표에 "부위 / 결 / 무늬 맞춤" 3열 자동 출력.
- `bom_items`(trim, 단추)에 `button_ligne int`(리뉴), `button_holes int`(2/4), `button_material text` 추가. cm 지름과 리뉴 환산 표시는 [확인 필요] 환산식을 설정 표로.
- `seam_specs.thread`를 `thread_type`, `thread_size`, `thread_color`로 분리.
- 19-2 용어집 추가: `construction.twin_needle` (KO 쌍침 / EN Twin-needle topstitch / 301×2), `construction.bartack` (KO 바택 / 현장 [확인 필요] / EN Bartack / ISO 4915 번호 [확인 필요]).

**MVP-6. 출력 P0~P4 (22-2)**
- P1: 앞·뒤 + DR-27 확대도 영역(같은 쪽 하단 또는 P1-2 쪽). 확대도마다 축척 표기.
- P1 하단 또는 P3 앞에 **디테일 사양표**(DetailSpec 전부: 콜아웃 ID / 종류 / 위치 / 크기 / 수 / 방향 / 결 / 기법 / 연결 BOM·봉제) 자동 출력 — 국내 4장 세트에도 포함.
- P0 정의적 특징 ★은 DetailSpec 콜아웃 ID를 그대로 참조 (K04 연결 유지).

### 3-2. 2차
- 여성 워크웨어(블라우스) 템플릿: `bust_dart`(위치 ref, 길이, 분량), `waist_dart`, `tuck_count/width/direction`, `gather_zone`(구간·분량, DR-18 표시), `shirring_rows/gauge`.
- 소매 형태 `sleeve_type`: `set_in` / `drop`(`shoulder_drop_extension`, DR-13과 키 일치) / `raglan`(별도 경로 세트), 반소매 셔츠 `sleeve_end_type: cuff|hem`.
- 앞단 `hidden`·`french_front`의 안쪽 뷰(`inside`) 도식, 심지 부위 `hidden` 레이어 표시, 안감 뷰.
- 파이핑 레이어(`piping`, 0.32 mm 실선 + 0.15 mm 평행선) — DR-03 굵기 세트 안에서.
- 넥라인 V/스쿱/헨리 경로, 요크 형태 곡선/포인트, 더블 요크 표시, 사이드 주름, 소매 트임 검렛 형태·단추, 롤업 탭.
- 지퍼·스냅을 셔츠형 워크웨어 템플릿에 적용 (ClosureDef 기존 구조).
- 단추 다는 법(평행/십자)·단추구멍 종류(일자/아일릿) 선택지.
- 원단 방향성(기모·광택)을 마카 지시로 연결.

## 4. [확인 필요]
- 신규 길이 파라미터(`front_yoke_drop`, `pocket_point_depth`, `back_length_extra`, `side_vent_length`, `sleeve_pleat_count` 상한) min/max/default
- DR-27 확대도 자동 생성 기준(지면 판독 한계 크기)
- 칼라 둘레·소매통·커프스 둘레 POM 측정법 문구와 허용오차
- 수축률 입력 범위와 시험법 표기(KS/ISO/AATCC 중 기본값)
- 단추 cm ↔ 리뉴(L) 환산식
- 라벨 부착법 현장 용어(4면·2면 봉제 등), 바택 현장 용어와 ISO 4915 번호
- 국내 땀수 표기 단위(3 cm당 / 1 cm당)
- 여밈 방향 기본값(DR-10 [내부 기준]) — 여성 워크웨어·유니섹스의 실제 관행
