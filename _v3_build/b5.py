from b_common import *
def apply(d):
    # 18 API
    d.rep("| A8 | POST /api/versions/:vid/flat/generate | 도식 생성 (서버 검증·캐시) | `{template_id, params:{…}, param_meta:{…}}` | `{flat:{id, geometry, svg_front, svg_back, rule_results}, poms_updated:[…]}` |",
          "| A8 | POST /api/versions/:vid/flat/generate | 도식 생성 (서버 검증·캐시) | `{template_id, fit, params:{…}, param_meta:{…}, reference_measure?:{paramKey, valueCm}, needs_review?}` | `{flat:{id, geometry, svg_front, svg_back, detail_views, rule_results}, poms_updated:[…]}`. `param_meta`의 비user 값을 `confirmed`로 보내면 400 `INVALID_META` |")
    d.rep("| A9 | PATCH /api/versions/:vid/flat/params | 실시간 편집 저장 (800 ms 디바운스) | `{params:{sleeve_length:58}, if_match}` | `{updated_at, rule_results}` |",
          "| A9 | PATCH /api/versions/:vid/flat/params | 실시간 편집 저장 (800 ms 디바운스) | `{params:{sleeve_length:58}, param_meta?:{sleeve_length:{source:'user',status:'confirmed'}}, reference_measure?, if_match}` | `{updated_at, rule_results}` |")
    d.rep("| A12 | POST /api/analyze | AI 추정 작업 | `{style_id, asset_ids:[…], template_id?, base_size, known_measure?:{key, value_cm}}` | 202 `{job_id}` |",
          "| A12 | POST /api/analyze | 이미지 판독 작업 (17장) | `{style_id, asset_ids:[…], template_id?, base_size, fit, input_type, reference_measure?:{paramKey, valueCm}}` (paramKey는 완성 치수 POM만, 인체 치수면 400 `REFERENCE_NOT_GARMENT`) | 202 `{job_id}` |")
    d.rep("| A13 | GET /api/jobs/:id | 작업 상태 | — | `{status, result?, error?}` |",
          "| A13 | GET /api/jobs/:id | 작업 상태 | — | `{status, result?: 17-2 스키마, error?}` |")
    d.rep("| A21 | POST /api/versions/:vid/exports | 내보내기 | `{format:\"pdf\"|\"png\", page_set:\"domestic4\"|\"full\"|[\"P1\",\"P4\"], doc_locale:\"ko\"|\"en\"|\"ko+en\", paper:\"auto\"|\"A4\", purpose:\"factory\"|\"internal\"}` | 202 `{export_id}` / 422 (아래) |",
          "| A21 | POST /api/versions/:vid/exports | 내보내기 | `{format:\"pdf\"|\"png\", page_set:\"full\"|\"domestic\"|[\"P0\",\"P1\",\"P1-D\",\"P4\"], doc_locale:\"ko\"|\"en\"|\"ko+en\", paper:\"A4\" (생략 가능, 방향은 배치 엔진), purpose:\"factory\"|\"internal\"}` (기본 `full`, `domestic` 존치는 D21) | 202 `{export_id}` / 422 (아래) |")
    d.rep("| A22 | GET /api/exports/:id | 결과 | — | `{status, download_url (서명, 10분)}` |",
          "| A22 | GET /api/exports/:id | 결과 | — | `{status, files:[{page, download_url (서명, 10분)}], zip_url?}` (PDF = 파일 1개, PNG = 쪽마다 1개 + zip, D25) |")
    d.rep("| A26 | GET/POST /api/versions/:vid/comments | 코멘트 | `{target, body}` | `Comment` |",
          "| A26 | GET/POST /api/versions/:vid/comments | 코멘트 | `{target, body}` | `Comment` |\n"
          "| A27 | POST /api/versions/:vid/reject | 반려 (IN_REVIEW → DRAFT) | `{reason}` (필수, 1자 이상) | `{status:\"DRAFT\"}`. 감사 로그 `status_change` + 사유 |\n"
          "| A28 | GET /api/fit-presets?gender=&category=&base_size= | 핏 프리셋 (4-7) | — | `{items:[FitPreset]}` (조직 행 우선, 없으면 시스템 시드) |\n"
          "| A29 | POST /api/versions/:vid/flat/refill | 핏 변경·기본값 다시 채움 | `{fit, scope:\"non_user\"}` | `{params, param_meta, changed_keys:[…]}` — `source='user'`·잠금 키는 절대 바꾸지 않음 |\n"
          "| A30 | POST /api/template-requests | 지원 밖 품목 기록 (NEAREST_MATCH) | `{style_id, asset_id, detected_group, detected_label, nearest_template, score, note}` | 201 |")
    d.rep("- `purpose = internal`: DRAFT도 내보낼 수 있으나 모든 쪽에 \"DRAFT / 초안 — 생산 사용 금지\" 워터마크.",
          "- `purpose = internal`: DRAFT도 내보낼 수 있으나 모든 쪽에 \"DRAFT / 초안 — 생산 사용 금지\" 워터마크.\n"
          "- P0 MAIN DETAIL에 1:20으로 들어가지 않으면 422 `MAIN_DETAIL_OVERFLOW` `{required_width_mm, max_width_mm:152, view_bbox_cm}` (MAIN이 포함된 세트 전부). P1은 넘쳐도 오류가 아니라 쪽 분할 + 경고.\n"
          "- 확정되지 않은 필수 POM(`source ≠ user`)이 있으면 `purpose = factory`는 422 `UNCONFIRMED_ESTIMATES` (`{keys:[…]}`, D05). internal은 통과하고 추정 값은 기울임 회색.")
    # 19-1
    d.rep("| 길이 파라미터 (공통) | numeric(7,2) | cm | 템플릿 min~max, 소수 1자리 | `^\\d{1,3}(\\.\\d{1,2})?$` |",
          "| 길이 파라미터 (공통) | numeric(7,2) | cm | 템플릿 min~max(+`minExpr`/`maxExpr`), 소수 자릿수 = 템플릿 `step`(0.1 → 1자리, 0.05 → 2자리), 표시는 step 자릿수 | `^\\d{1,3}(\\.\\d{1,2})?$` |")
    d.rep("| 상태 보류·공장제안 | — | — | 담당자 + 마감일 필수 (AI 값 제외) |",
          "| 상태 보류·공장제안 | — | — | 담당자 + 마감일 필수 (`source` ai·computed·template_default 추정 값은 제외, D05) |")
    d.rep("**정합성 경고(교차 필드)**: 밑단 < 가슴 − 10 cm, 소매부리 > 진동, 단추 간격 < 지름 × 3, 앞·뒤 옆선 길이 차 > 0.3 cm [설정값], 진동–소매산 차(이세) 범위 밖 [설정값]. 모두 warning.",
          "**정합성 경고(교차 필드)**: 밑단 < 가슴 − 10 cm, 소매부리 > 진동, 단추 간격 < 지름 × 3, 앞·뒤 옆선 길이 차 > 0.3 cm [설정값], 진동–소매산 차(이세) 범위 밖 [설정값]. 모두 warning.\n\n"
          "**v3 추가 검증**\n\n"
          "| 대상 | 규칙 | 코드 | 등급 |\n|---|---|---|---|\n"
          "| 기준 치수 | 완성 치수 POM 키만, 값 > 0, 템플릿 하드 범위 안 | `REFERENCE_NOT_GARMENT`, `IN_<key>` | error |\n"
          "| 참고 범위 | 핏 프리셋 min~max·템플릿 `softRange` 밖 | `RANGE_<key>` | warning (그림은 입력값대로) |\n"
          "| 의존 범위 | `minExpr`/`maxExpr` 위반 (예: `pocket_from_cf ≥ placket_width/2 + 0.5`) | `IN_<key>` | error |\n"
          "| 출처 표시 | `param_meta.source ≠ user`인데 `status = confirmed` | `INVALID_META` | error (API 400) |\n"
          "| MAIN | 1:20으로 DETAIL 칸 152 × 117 mm 초과 | `MAIN_DETAIL_OVERFLOW` | error (MAIN 내보내기 차단) |\n"
          "| 디테일 | 필수 디테일이 생성되지 않음 | `DR-25` | error |\n"
          "| SPI | DB `seam_specs.spi`는 numeric(4,1)로 저장하되 입력은 정수(19-1). 국내 땀수 단위는 D09 | — | — |")
    # 19-2 glossary: add patch rows
    s = open('/workspace/flat-tool/_v2_1_details/PRD_patch_details.md').read()
    a = s.index('| construction.twin_needle |'); b = s.index('\n', s.index('| bom.shrinkage | 수축률 |'))
    d.rep("| label.care | 취급 표시 | 케어 라벨 | Care label | care_code[] | KS K 0021, ISO 3758, 16 CFR 423 |\n",
          "| label.care | 취급 표시 | 케어 라벨 | Care label | care_code[] | KS K 0021, ISO 3758, 16 CFR 423 |\n" + s[a:b+1] +
          "| size.fit_fitted | 정핏 | 정핏 | Fitted (true to size) | enum fit | 4-7 |\n| size.fit_regular | 레귤러 | 레귤러 | Regular fit | enum fit | 4-7 |\n| size.fit_oversized | 오버핏 | 오버핏 | Oversized fit | enum fit | 4-7 |\n"
          "| flat.estimate | 추정 | — | Estimated (unconfirmed) | param_meta.source | 4-6 |\n| flat.reference_measure | 기준 치수 | — | Reference measurement | ReferenceMeasure | 17장 |\n")
    # 19-3 US-300 wool: ensure
    d.rep("| US-300-WOOL | 섬유에 울 포함 → 16 CFR Part 300(울 제품 규칙) 안내 | info | 16 CFR 300 |",
          "| US-300-WOOL | 섬유에 울 포함 → 16 CFR Part 300(울 제품 규칙, Wool Products Labeling Act 시행 규칙) 안내 | info | 16 CFR 300 |")
    # 21-1
    d.rep("| IN_REVIEW | 반려 | DRAFT | approver | 사유 필수 |", "| IN_REVIEW | 반려 (A27) | DRAFT | approver | 사유 필수 |")
    d.rep("v1 규칙과 보고서의 자동 증가를 합친다 (Q5에서 확정):", "v1 규칙과 보고서의 자동 증가를 합친다 (권장 기본값, 최종은 D14):")
    # 22
    d.rep("| 쪽 | 이름 KO / EN | 내용 | 국내 4장 | 전체 |\n|---|---|---|---|---|\n| P0 |",
          "| 쪽 | 이름 KO / EN | 내용 | 국내 세트 (D21) | 전체 (기본) |\n|---|---|---|---|---|\n| P0 |")
    d.rep("| P1 | 도식 / Flats (1:10, A4) | 앞·뒤 1:10 한 장, 콜아웃, 디테일 위치 표시(D01…), 축척 막대(실제 0~10 cm = 지면 10 mm), \"SCALE 1:10\". 배치는 22-3 순서 (셔츠 기본값 = A4 세로 위아래) | ● | ● |",
          "| P1 | 도식 / Flats (1:10, A4) | 앞·뒤 1:10 한 장, 콜아웃(F/B + 2자리, 글은 파라미터 값), 디테일 위치 표시(D01… 파선 사각), 축척 막대(실제 0~10 cm = 지면 10 mm), \"SCALE 1:10\". 배치는 22-3 순서 (셔츠 기본값 = A4 세로 위아래, 티셔츠 = A4 가로 나란히). **아래 칸 또는 다음 쪽에 디테일 사양표** (DR-28: DS id · 콜아웃 · 종류 · 선택값 · 크기·위치(실제 cm) · 봉제/BOM 연결 · 식서). 추정 값은 기울임 회색 + 범례 | ● | ● |\n"
          "| P1-D | 디테일 확대 / Detail views (A4) | DR-25 필수 디테일 전부. 기본 1:2 (칼라·앞단·포켓·커프스·소매 트임·뒤 요크·뒤 칼라·넥 단처리·소매단·밑단), 아트워크 1:5. 표제 \"Dnn 이름 · 1:D · (앞/뒤)\", 실제값 글자, 1:2에도 0.6 mm 하한(15-8). 본 도식 geometry를 잘라 씀. 넘치면 P1-D(2) | ● | ● |")
    d.rep("| P5 | 컬러웨이·아트워크 / Colourways & artwork | 배색 뷰(DR-24), 아트워크 | — | ● |",
          "| P5 | 컬러웨이·아트워크 / Colourways & artwork | 배색 뷰(DR-24, MVP 여부 D27), 아트워크(F07-05) | — | ● |")
    d.rep("1:5 전체 도식 쪽은 없다: 셔츠 기본값 한 뷰가 1:5에서 275 mm라 A4 도식 폭 277 mm에 콜아웃 칸(25 mm × 2)을 둘 수 없다. 실측 확인은 P1 축척 막대·POM A 보조선(22-5)과 디테일 확대 뷰(1:2 등, 수정안 D장)로 한다.",
          "1:5 전체 도식 쪽은 없다 (AD-12): 셔츠 기본값 한 뷰가 1:5에서 275 mm라 A4 도식 폭 277 mm에 콜아웃 칸(25 mm × 2)을 둘 수 없다. 실측 확인은 P1 축척 막대·POM A 보조선(22-5)과 디테일 확대 뷰(P1-D, 1:2·1:5)로 한다. P4 측정 그림은 1:10 앞 도식 위 POM 선이고, A4 한 쪽에 표와 함께 안 들어가면 측정 그림을 P4 다음 쪽으로 넘긴다.")
    d.sect("- 셔츠·티셔츠 기본값 결과 (뷰 경계 상자 = refsolver, 콜아웃 칸 포함):\n", "- 소매 각도를 최소(a_min 40.8°)로 내려도",
        "- 셔츠·티셔츠 기본값 결과 (뷰 경계 상자 = refsolver, 콜아웃 칸 포함). 셔츠 = 템플릿 1.2.0(137.9 × 79.0 cm, 1.1.0은 137.5), 티셔츠 = 1.2.0 새 기본값(AD-11, 70.3 × 58.5 cm):\n\n"
        "| 배치 | 셔츠 137.9 × 79.0 cm → 137.9 × 79.0 mm | 티셔츠 70.3 × 58.5 cm → 70.3 × 58.5 mm |\n|---|---|---|\n"
        "| ① A4 가로 나란히 (277 × 154) | 폭 25+137.9+25+137.9+25 = 350.8 > 277 → 안 됨 | 폭 25+70.3+25+70.3+25 = 215.6 ≤ 277, 높이 58.5 ≤ 154 → **됨** |\n"
        "| ② A4 세로 나란히 (190 × 241) | 350.8 > 190 → 안 됨 | — |\n"
        "| ③ A4 세로 위아래 (190 × 241) | 폭 25+137.9+25 = 187.9 ≤ 190, 높이 79.0+20+79.0 = 178.0 ≤ 241 → **됨** | — |\n\n"
        "- 결과는 AD-04(셔츠 = A4 세로 앞 위·뒤 아래, 티셔츠 = A4 가로 앞·뒤 나란히)와 같다. 엔진이 계산으로 고르며 하드코딩하지 않는다. 티셔츠는 D11 값 반영 후 다시 확인한다.\n"
        "- 긴 품목(4군 확장) 조건 (기획 수정안 F-6): ① 2W + 75 ≤ 277, H ≤ 154 − r ② 2W + 75 ≤ 190, H ≤ 241 − r ③ W + 50 ≤ 190, 2H + 20 ≤ 241 − r ④ 1뷰/쪽 ⑤ 쪽 분할 + 경고 (r = P1 하단 띠 높이, D22). 하의는 앞·뒤 정렬 기준 = 허리선(`TOP_REF`, DR-05).\n")
    d.rep("- 생성한 PDF를 pdfjs로 열어 P1의 축척 막대 경로 길이 = 28.346 pt ± 0.1 (실제 10 cm = 지면 10 mm), POM A 측정 보조선(출력 전용 숨은 마커 경로)의 길이 = A × 10 / 10 × 72 / 25.4 pt ± 0.5 (셔츠 기본 A = 76 → 215.433 pt). P0 MAIN DETAIL(1:20)의 막대 = 실제 0~20 cm = 지면 10 mm = 28.346 pt ± 0.1.",
          "- 생성한 PDF를 pdfjs로 열어 P1의 축척 막대 경로 길이 = 28.346 pt ± 0.1 (실제 10 cm = 지면 10 mm), POM A 측정 보조선(출력 전용 숨은 마커 경로)의 길이 = A × 10 / 10 × 72 / 25.4 pt ± 0.5 (셔츠 기본 A = 76 → 215.433 pt, 티셔츠 1.2.0 A = 58.5 → 165.827 pt). P0 MAIN DETAIL(1:20)의 막대 = 실제 0~20 cm = 지면 10 mm = 28.346 pt ± 0.1, MAIN POM A 보조선 = A × 0.5 mm × 72 / 25.4 pt ± 0.5. P1-D 디테일 뷰(1:D)에는 숨은 마커 = `realValueParams` 첫 길이 × 10 / D mm ± 0.5 pt. 모든 쪽 MediaBox = A4(595.276 × 841.890 pt, 가로는 반대) ± 0.5. 허용오차는 이 문장 하나로 통일한다 (PM #21).")
    d.rep("티셔츠 P0 막대 28.343 pt, P1(A4 가로 나란히) 막대 28.343 pt, POM A 보조선 204.094 pt(A = 72) — 모두 허용 범위 안.",
          "티셔츠 P0 막대 28.343 pt, P1(A4 가로 나란히) 막대 28.343 pt, POM A 보조선 204.094 pt(A = 72, 옛 기본값) — 모두 허용 범위 안. 티셔츠 새 기본값(A = 58.5)과 템플릿 1.2.0 디테일 뷰로는 아직 다시 돌리지 않았다 (T25·T26에서 확인).")
    d.rep("- 티셔츠 1:20 → 2 × 44.1 + 6 = 94.1 mm (좌우 여유 28.95 mm) → 들어감. 샘플 `_review/P1_main_sheet_sample_tshirt.pdf`.",
          "- 티셔츠 1:20 → v2.1 옛 기본값 2 × 44.1 + 6 = 94.1 mm, v3 새 기본값(70.3 cm) 2 × 35.15 + 6 = 76.3 mm (좌우 여유 37.85 mm) → 들어감. 샘플 `_review/P1_main_sheet_sample_tshirt.pdf`는 옛 기본값.")
    d.rep("**field_definitions에 없는 칸 (추가 필요 — 이번에 만들지 않음)**",
          "**field_definitions에 없는 칸 (D20 — 103필드 결정(AD-09) 안에서 처리, 새 필드 ID 만들지 않음)**")
    # 23
    d.rep("- `ui_locale` (profiles): 화면 언어. 상단 바 토글로 즉시 전환, 새로고침 없음.",
          "- `ui_locale` (profiles): 화면 언어. 상단 바 토글로 즉시 전환, 새로고침 없음. 원본은 `profiles.ui_locale`, 쿠키는 로그인 전·첫 렌더용 캐시 (12장).")
    d.rep("- EN이 빈 필드: 선택 필드면 amber, 필수 필드면 공장 국가 ≠ KR일 때 red (발행 차단).",
          "- EN이 빈 필드: 선택 필드면 amber, 필수 필드면 공장 국가 ≠ KR일 때 red (발행 차단). 출력(`doc_locale = en`)에서 빈 EN 칸은 권장 기본값으로 KO 원문 + \"[KO]\" 표시 (최종 D24).\n"
          "- 추정·확정 배지, 핏 이름, 디테일 뷰 표제, `MAIN_DETAIL_OVERFLOW` 등 v3 문구도 모두 ko/en 메시지 키(`editor.source.*`, `fit.*`, `detail.*`, `error.MAIN_DETAIL_OVERFLOW`)로 둔다.")
    # 24
    d.rep("   ├─ CenterPane  (상태 기계: EMPTY → UPLOADING → ANALYSING → READY → GENERATED / ERROR_* / INVALID)",
          "   ├─ CenterPane  (상태 기계 4-3: EMPTY → UPLOADING → ANALYSING → NEED_REFERENCE → READY → GENERATED / NEAREST_MATCH → GENERATED_NEEDS_REVIEW / ERROR_* / INVALID)")
    d.rep("   │  ├─ ViewTabs (앞 / 뒤 / 디테일 / 배색)",
          "   │  ├─ ReviewBanner (GENERATED_NEEDS_REVIEW: \"가장 가까운 형태 — 검토 필요\" + 검토 완료)\n   │  ├─ ViewTabs (앞 / 뒤 / 디테일 D01… / 배색(D27))")
    d.rep("   │  │  ├─ CalloutLayer (번호·지시선)",
          "   │  │  ├─ CalloutLayer (번호·지시선)\n   │  │  ├─ DetailMarkerLayer (D01… 파선 사각, 클릭 → 디테일 탭)")
    d.rep("   │  ├─ ScaleBar (\"인쇄 시 1:10\", 실제 0~10 cm)",
          "   │  ├─ DetailView (디테일 탭: 크롭 Geometry, \"인쇄 시 1:2\" 배지, 실제값 글자)\n   │  ├─ ScaleBar (\"인쇄 시 1:10\", 실제 0~10 cm)")
    d.rep("   │  ├─ BaseSizeSelect (사이즈 체계 · 기준 사이즈)",
          "   │  ├─ BaseSizeSelect (사이즈 체계 · 기준 사이즈)\n   │  ├─ FitSelect (정핏 기본 / 레귤러 / 오버핏, 4-7)\n   │  ├─ ReferenceMeasureInput (기준 치수 1개: 완성 치수 POM + cm, 17장)\n   │  ├─ UnmatchedDetailsGroup (NEAREST_MATCH: 미반영 디테일 글자 행 + 메모)")
    d.rep("   │  │     └─ ParamRow  \"[A] 총장 : [ 72.0 ] cm\"", "   │  │     └─ ParamRow  \"[A] 총장 : [ 76.0 ] cm  추정\"")
    d.rep("   │  │        ├─ ConfidenceBadge (AI 상/중/하)",
          "   │  │        ├─ SourceBadge (추정·이미지 / 추정·환산 / 추정·기본값 / 없음 = 확정)\n   │  │        ├─ ConfidenceBadge (이미지 값 상/중/하)")
    d.rep("**상태 저장소 (zustand)** `editorStore`: `{template, params, paramMeta, geometry, ruleResults, selection, focusParam, undoStack, redoStack, uiState, dirtyKeys}`. 액션: `setParam`, `setMeta`, `generate`, `undo`, `redo`, `focusParam`, `selectPath`.",
          "**상태 저장소 (zustand)** `editorStore`: `{template, fit, referenceMeasure, params, paramMeta, geometry, ruleResults, selection, focusParam, undoStack, redoStack, uiState, dirtyKeys}`. 액션: `setParam`(→ source user, confirmed), `setMeta`, `setReference`(computed 행 재계산), `setFit`(비user 행 다시 채움, 되돌리기 1단계), `applyAnalysis`(17-3 병합), `generate`, `undo`, `redo`, `focusParam`, `selectPath`.")
