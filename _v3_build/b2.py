from b_common import *
def apply(d):
    # ch6 intro
    d.rep("## 6. 작업지시서 필드 인벤토리 (103필드, v1 유지 + 키·타입 추가)\n",
          "## 6. 작업지시서 필드 인벤토리 (103필드, v1 유지 + 키·타입 추가, v3 타입 구조화)\n")
    d.rep("기본 상태는 새 스타일 생성 시 초기값이며, AI가 채운 값은 항상 공장제안으로 시작한다.",
          "기본 상태는 새 스타일 생성 시 초기값이며, 이미지 판독·환산·템플릿/핏 기본값으로 채운 값은 항상 공장제안(화면 \"추정\")으로 시작한다 (4-6).")
    R = [
     ("| 03 | F03-05 | 핏 여유 / Fit & ease | `size.fit_and_ease` | enum + jsonb ease cm | 필수 | 공장제안 | D |",
      "| 03 | F03-05 | 핏 여유 / Fit & ease | `size.fit_and_ease` | enum `fitted`\\|`regular`\\|`oversized` (기본 `fitted` = 정핏, AD-07) + jsonb {preset_source, ease_cm{chest,waist,hip,shoulder}} | 필수 | 공장제안 | D |"),
     ("| 04 | F04-01 | 앞·뒤 도식 / Front & back flat | `flat.front_and_back_flat` | flat (SVG + geometry jsonb) | 필수 | 공장제안 | AI→FS |",
      "| 04 | F04-01 | 앞·뒤 도식 / Front & back flat | `flat.front_and_back_flat` | flat (SVG + geometry jsonb + param_meta + reference_measure + grain_map[] {piece, grain(straight/cross/bias), note}) | 필수 | 공장제안 | AI→FS |"),
     ("| 04 | F04-02 | 옆·디테일·안쪽 도식 / Side, detail, inside | `flat.side_detail_inside` | flat[] | 조건부 | 보류 | FS |",
      "| 04 | F04-02 | 디테일 확대 뷰 (필수) · 옆·안쪽 도식 (조건부) / Detail views, side, inside | `flat.side_detail_inside` | flat[] = detail_view[] (DetailDef 결과, DR-25·29) + 옆·안쪽 뷰 | 필수 | 공장제안 | 자동→FS |"),
     ("| 04 | F04-03 | 콜아웃 ID·지시 / Callouts | `flat.callouts` | callout[] (annotation_pins) | 필수 | 확정 | D |",
      "| 04 | F04-03 | 콜아웃 ID·지시·디테일 사양 / Callouts & detail specs | `flat.callouts` | callout[] (annotation_pins) + detail_spec[] (DR-28, 콜아웃과 1:1) | 필수 | 확정 | D |"),
     ("| 04 | F04-05 | 여밈 방향 / Closure direction | `flat.closure_direction` | enum | 조건부 | 확정 | D |",
      "| 04 | F04-05 | 여밈 방향 / Closure direction | `flat.closure_direction` | enum `right_over_left` \\| `left_over_right` (= 도식 `overlap`, DR-10) | 조건부 | 확정 | D |"),
     ("| 04 | F04-07 | 축척 표기 / Scale note | `flat.scale_note` | computed | 필수 | 확정 | 자동 |",
      "| 04 | F04-07 | 축척 표기 / Scale note | `flat.scale_note` | computed {main:\"1:20\", p1:\"1:10\", details:{D01:\"1:2\", …}} | 필수 | 확정 | 자동 |"),
     ("| 06 | F06-07 | 규격 / Size & spec | `bom.size_and_spec` | string + decimal | 필수 | 확정 | D |",
      "| 06 | F06-07 | 규격 / Size & spec | `bom.size_and_spec` | string + decimal; 단추 행은 button_spec {use, ligne, diameter_mm, holes, material, finish_colour, qty_per_garment(도식 계산), attach, callout_ids} | 필수 | 확정 | D |"),
     ("| 06 | F06-13 | 원단 시험 / Fabric tests | `bom.fabric_tests` | jsonb[] | 조건부 | 보류 | A |",
      "| 06 | F06-13 | 원단 시험·수축률 / Fabric tests & shrinkage | `bom.fabric_tests` | jsonb[]; 수축률 {warp_pct, weft_pct, method(iso5077_iso6330/aatcc135/aatcc150/other), wash_procedure, tested_at, report_asset} (음수 = 수축) | 조건부 | 보류 | A |"),
     ("| 07 | F07-05 | 아트워크 사양 / Artwork | `colour.artwork` | jsonb {placement, technique, dimension} | 조건부 | 해당없음 | D |",
      "| 07 | F07-05 | 아트워크 사양 / Artwork | `colour.artwork` | jsonb {detail_spec_id, technique(embroidery/screen_print/dtf/heat_transfer/applique/other), asset, width_cm, height_cm, position{ref, dx_cm, dy_cm}, colours[]} | 조건부 | 해당없음 | D |"),
     ("| 08 | F08-02 | 봉제법 (현장 용어·표준어·ISO) / Method | `construction.method` | seam_spec (ISO 4916/4915) | 필수 | 공장제안 | F |",
      "| 08 | F08-02 | 봉제법 (현장 용어·표준어·ISO) / Method | `construction.method` | seam_spec (ISO 4916/4915, needle 포함) + bartack {positions[] (= bartack_points), length_cm, stitch_type, stitches} | 필수 | 공장제안 | F |"),
     ("| 08 | F08-05 | 상침 폭·줄 수 / Topstitch | `construction.topstitch` | decimal cm + integer rows | 조건부 | 확정 | D |",
      "| 08 | F08-05 | 상침 폭·줄 수 / Topstitch | `construction.topstitch` | topstitch_spec[] {area_callout_id, rows(외침/쌍침/3줄), width_cm, gauge_cm, needle} | 조건부 | 확정 | D |"),
     ("| 08 | F08-06 | 실 종류·번수·색 / Thread | `construction.thread` | string (Tex/번수) | 필수 | 공장제안 | F |",
      "| 08 | F08-06 | 실 종류·번수·색 / Thread | `construction.thread` | thread_spec[] {use_area[], type, tex, ticket, colour_mode, colour_code} | 필수 | 공장제안 | F |"),
     ("| 09 | F09-01 | 라벨 종류·위치·부착법 / Labels | `label.labels` | string | 필수 | 보류 | TS |",
      "| 09 | F09-01 | 라벨 종류·위치·부착법 / Labels | `label.labels` | label_spec[] {type, position, offset_cm, attach, size_cm, callout_id, asset} | 필수 | 보류 | TS |"),
    ]
    for a,b in R: d.rep(a,b)
    d.after("표의 한국어 값(필수/조건부/선택, 확정/공장제안/보류/해당없음)은 화면 라벨이며 DB에는 영문 코드로 저장한다.\n", frag('06_merge.md'))
    # ch8 FR
    FR = [
     ("| FR-03 | 카테고리 인식 | AI가 템플릿 후보 3개 제시, 사용자 확정 | M |",
      "| FR-03 | 품목 인식 | 이미지에서 품목군(상의/하의/원피스/아우터/범위 밖)과 템플릿 후보 3개를 점수와 함께 제시, 사용자 확정. 지원 템플릿이 없으면 가장 가까운 템플릿 + 검토 필요(4-3 NEAREST_MATCH), `template_requests` 기록 | M |"),
     ("| FR-04 | 기준 인체 | 사이즈 체계(KR/US/JP/EU/브랜드) → 기준 사이즈 → 기준 신체치수 | M |",
      "| FR-04 | 기준 인체·핏 | 사이즈 체계(KR/US/JP/EU/IT/브랜드) → 기준 사이즈 → 기준 신체치수 → 핏(정핏 기본/레귤러/오버핏) → 핏 프리셋 (4-7) | M |"),
     ("| FR-05 | AI 치수 추정 | 파라미터별 추정값 + 신뢰도. 상태 공장제안, 노란 배경 | M |",
      "| FR-05 | 이미지 판독 | 이미지에서 형태(선택지·개수·각도·있음/없음)와 비율(기준 치수 대비 길이비)을 판독, 파라미터별 신뢰도, 읽지 못한 항목 표시 (17장). 상태 공장제안, 추정 배지 | M |"),
     ("| FR-06 | 파라메트릭 도식 생성 | 생성 버튼 → 템플릿 + 파라미터로 앞·뒤 벡터 SVG | M |",
      "| FR-06 | 파라메트릭 도식 생성 | 생성 버튼 → 템플릿(4군 대표 품목) + 파라미터로 앞·뒤 벡터 SVG와 필수 디테일 확대 뷰. 이미지 없이도 품목·핏 선택만으로 생성 | M |"),
     ("| FR-08 | 출력 축척 (A4) | P0 MAIN DETAIL 1:20 + P1 앞·뒤 1:10 정축척, 쪽마다 축척 막대(지면 10 mm), PDF 축척 검증 | M |",
      "| FR-08 | 출력 축척 (A4) | P0 MAIN DETAIL 1:20(넘치면 `MAIN_DETAIL_OVERFLOW`) + P1 앞·뒤 1:10 정축척 + P1-D 디테일 1:2(아트워크 1:5), 쪽마다 축척 표기·막대, PDF 축척 검증 | M |"),
     ("| FR-11 | 도식 규칙 검사 | DR-01~24 자동 검사, 위반은 STEP 04 신호등에 반영 | M |",
      "| FR-11 | 도식 규칙 검사 | MVP 대상 규칙(T12 목록: DR-01~06, 08~10, 12, 13, 15~18, 22, 23, 25~30) 자동 검사, 위반은 STEP 04 신호등에 반영. 나머지(DR-07, 11, 14, 19~21, 24)는 4군 템플릿 카드(T12b)에서 | M |"),
     ("| FR-14 | 표준 103필드 | 6장. 삭제 불가, 해당없음 처리만 | M |",
      "| FR-14 | 표준 103필드 | 6장(AD-09). 삭제 불가, 해당없음 처리만. 디테일 구조는 하위 구조로 (6-1) | M |"),
     ("| FR-21 | 내보내기 | 벡터 PDF, PNG, 세트(국내 4장/전체/사용자), 용지 A4, 언어 ko/en/ko+en | M |",
      "| FR-21 | 내보내기 | 벡터 PDF, PNG(쪽마다 1파일, 300 dpi pHYs), 세트(전체 / 국내(D21) / 사용자), 용지 A4만, 언어 ko/en/ko+en | M |"),
    ]
    for a,b in FR: d.rep(a,b)
    d.rep("| FR-28 | PLM/ERP 연동 | 웹훅·API로 스타일·BOM 전송 | 3 |",
          "| FR-28 | PLM/ERP 연동 | 웹훅·API로 스타일·BOM 전송 | 3 |\n"
          "| FR-29 | 디테일 확대 뷰 | 템플릿 필수 디테일을 본 도식 geometry에서 잘라 확대(기본 1:2), 본 도식에 D 번호 표시, 뷰별 축척·실제값 표기, 값 변경 시 같이 갱신 (15-8) | M |\n"
          "| FR-30 | 이미지 우선 생성 | 이미지 비율 × 기준 치수 1개(완성 치수 POM) = cm. 인체 치수는 기준으로 받지 않음. 기준값 변경 시 환산값 즉시 재계산 (17장) | M |\n"
          "| FR-31 | 추정·확정 표시 | 값 출처 배지(이미지/환산/기본값), 사용자 수정 = 확정, 확정값 보존, 출력에도 추정 표시 (4-6) | M |\n"
          "| FR-32 | 핏 선택 | 정핏(기본)/레귤러/오버핏, `fit_presets`로 기본값·경고 범위, 핏 변경 시 비확정 값만 다시 채움 (4-7) | M |\n"
          "| FR-33 | 기본값 경고 범위 | 핏 프리셋 min~max·템플릿 softRange 밖이면 `RANGE_<key>` 주황 경고(그림은 입력값대로) | M |\n"
          "| FR-34 | 디테일 사양표 | DetailSpec(DR-28)을 콜아웃과 1:1로 기록, P1 아래 칸·다음 쪽에 표 출력, 봉제·BOM 행 연결 점검 | M |")
    d.rep("| FR-15 | 사용자 정의 필드·행·섹션 | 형식 8종, 출력 포함 여부, 브랜드 템플릿 저장 | M |",
          "| FR-15 | 사용자 정의 필드·행·섹션 | 형식 8종(목록 D29, 권장: 텍스트, 숫자+단위, 선택, 다중 선택, 날짜, 체크, 이미지, 표), 출력 포함 여부, 브랜드 템플릿 저장 | M |")
    # ch9
    d.rep("규칙 (MUST): AI가 채운 값은 `source = 'ai'`, `status = 'factory_proposal'`, `confidence ∈ {high, medium, low}`로 저장한다. 사용자가 값을 수정하거나 \"확정\"을 누르면 `source = 'user'`가 된다. AI 값은 절대 `confirmed`로 저장하지 않는다.",
          "규칙 (MUST): 이미지에서 읽은 값은 `source = 'ai'`, 기준 치수로 환산한 값은 `source = 'computed'`, 기본값은 `source = 'template_default'`로 저장하고 셋 다 `status = 'factory_proposal'`, 화면 \"추정\"이다. 이미지 값에는 `confidence ∈ {high, medium, low}`를 붙인다. 사용자가 값을 수정하거나 \"확정\"을 누르면 `source = 'user'`, `status = 'confirmed'`가 된다. 사용자가 아닌 출처의 값은 절대 `confirmed`로 저장하지 않는다.\n\n"
          "**기준 치수 규칙 (MUST, 17-2).** cm 환산 기준은 **완성 의류 치수 POM 하나**(기본 총장 A, 대안 가슴 단면 B)다. 인체 치수(키·가슴둘레 등)는 핏마다 다른 여유를 거쳐야 해서 환산 오차가 커지므로 기준으로 받지 않는다. 플랫레이 사진의 기준 물체(A4 용지, 자)는 2차.")
    # ch10
    d.rep("- 문구 원칙: AI 값에는 항상 \"추정\"을 붙이고, 남은 일만 짧게 안내한다 (\"빈칸 3개를 채우면 발행할 수 있어요\").",
          "- 문구 원칙: 확정되지 않은 값(이미지·환산·기본값)에는 항상 \"추정\"을 붙이고, 남은 일만 짧게 안내한다 (\"추정 값 5개를 확인하면 발행할 수 있어요\").\n- 화면 영역 배치·번호 단계·KO/EN 토글·PDF/IMG 내보내기는 AD-08 그대로다.")
    # ch11
    d.rep("1. **작업 카드 순서대로 만든다 (26장 T01→T32).**", "1. **작업 카드 순서대로 만든다 (26장 T01→T41, 선행 열 기준).**")
    d.rep("코드 상수는 축척(MAIN 1:20, P1 1:10, 디테일 축척 후보)과 선 굵기 세트만 허용한다.",
          "코드 상수는 축척(MAIN 1:20, P1 1:10, 디테일 축척 후보 {1, 2, 5})과 선 굵기 세트만 허용한다. 핏 프리셋·여유 등급·기본값 범위는 `fit_presets` 표에 둔다.")
    d.rep("10. **모르면 멈추고 묻는다.** 부록 B의 질문에 걸리는 결정은 기본값(각 질문에 적힘)으로 진행하고 코드에 `// DECISION(Qn)` 주석을 남긴다.",
          "10. **모르면 멈추고 묻는다.** 마지막 장 「결정 필요 목록」(D01~)에 걸리는 결정은 표의 권장 기본값으로 진행하고 코드에 `// DECISION(Dnn)` 주석을 남긴다 (부록 B의 Qn은 기록용).\n"
          "11. **자료가 다르면 0-2 우선순위를 따른다.** 특히 셔츠 배치 수치는 15-2·22장이 기준이고, 템플릿 1.2.0을 쓰기 전에 부록 D-0 필수 코드 변경을 먼저 적용한다.\n"
          "12. **확정값은 건드리지 않는다.** `param_meta.source = 'user'`이거나 잠금인 값은 어떤 자동 채움(재분석, 기준 치수 변경, 핏 변경, 템플릿 기본값)도 덮어쓰지 않는다. 이 규칙의 단위 테스트를 T16b·T20b에 둔다.")
    # 12
    d.rep("| 폼 검증 | zod (스키마를 클라이언트·서버 공용) | 15장 규칙표를 zod로 생성 |", "| 폼 검증 | zod (스키마를 클라이언트·서버 공용) | 19-1 규칙표를 zod로 생성 |")
    d.rep("| i18n | next-intl | `[locale]` 세그먼트 대신 쿠키 기반 UI 언어 (URL 고정) |",
          "| i18n | next-intl | `[locale]` 세그먼트 대신 쿠키 기반 UI 언어 (URL 고정). 원본은 `profiles.ui_locale`, 쿠키는 로그인 전·첫 렌더 캐시 (23-1) |")
    d.rep("│     ├─ analyze/route.ts, jobs/[jobId]/route.ts\n│     └─ templates/route.ts, rules/route.ts, glossary/route.ts",
          "│     ├─ versions/[vid]/reject/route.ts       # A27 반려\n│     ├─ versions/[vid]/flat/refill/route.ts  # A29 핏 변경 다시 채움\n│     ├─ analyze/route.ts, jobs/[jobId]/route.ts\n│     ├─ fit-presets/route.ts                 # A28\n│     └─ templates/route.ts, rules/route.ts, glossary/route.ts")
    d.rep("│  ├─ editor/ (TopBar, LeftNav, CenterPane, RightPanel, ParamRow …)",
          "│  ├─ editor/ (TopBar, LeftNav, CenterPane, RightPanel, ParamRow, FitSelect, ReferenceMeasureInput, SourceBadge …)")
    d.rep("│  ├─ flat/ (FlatCanvas, FlatLayer, PomOverlay, CalloutLayer, ScaleBar)",
          "│  ├─ flat/ (FlatCanvas, FlatLayer, PomOverlay, CalloutLayer, DetailMarkerLayer, DetailView, ScaleBar)")
    d.rep("│  ├─ src/rules/ (DR-01 … DR-27 검사기)\n│  ├─ templates/shirt_basic.json, tshirt_basic.json",
          "│  ├─ src/detail/ (crop.ts, detail-layout.ts)   # DR-25·29, 15-8\n│  ├─ src/rules/ (DR-01 … DR-30 검사기)\n│  ├─ templates/shirt_basic.json, tshirt_basic.json   # 1.2.0 + 부록 D-0 수정\n│  ├─ fragments/ (빌드 시 합성할 칼라·소매·포켓 조각, T13b)")
    d.rep("│  ├─ ai/ (provider.ts, mock.ts, vision.ts)",
          "│  ├─ ai/ (provider.ts, mock.ts, vision.ts)\n│  ├─ imagefirst/ (convert.ts: ratio × 기준값, merge.ts: 출처 우선순위·확정 보존)\n│  ├─ fit/ (presets.ts, apply-fit.ts)")
    d.rep("└─ docs/PRD_v2.md", "└─ docs/PRD_v3.md")
