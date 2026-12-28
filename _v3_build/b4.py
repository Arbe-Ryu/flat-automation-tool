from b_common import *
def apply(d):
    d.rep("- **보조선(guide).** `layer: \"guide\"`는 화면 편집용·오프셋 기준이며 출력하지 않는다.",
          "- **보조선(guide).** `layer: \"guide\"`는 화면 편집용·오프셋·크롭 기준이며 출력하지 않는다. `annotation`(v3)은 주름 방향 화살표·치수 보조선으로 출력한다.\n- **한 Geometry, 여러 축척.** MAIN(1:20), P1(1:10), 디테일 확대 뷰(1:2·1:5), 화면은 모두 같은 Geometry(cm)를 다른 배율로 그린다 (2-2 원칙 7).")
    d.rep("| 디테일 뷰 | 디테일 확대 뷰는 1:2 또는 1:1 등 뷰마다 자기 축척을 따로 적는다 |",
          "| 디테일 뷰 | **필수**(AD-05, DR-25). 기본 1:2, 아트워크 1:5, 후보 {1, 2, 5} [설정값]. 뷰마다 자기 축척을 적는다. 1:2에도 짧은 간격 하한 0.6 mm 적용 (15-8) |")
    d.rep("**용지 배치 엔진 (22-3과 공용).** 뷰별 경계 상자(cm) × 10 / D = 지면 mm. 셔츠 기본값(Techpackz Oxford M, 소매 45°) 한 뷰 137.5 × 79.0 cm, 티셔츠 88.1 × 72.0 cm (v2.0 값 87 × 75 cm는 소매가 거꾸로 넓어지는 잘못된 형상의 값. `PRD_v2.1_수정안_A4_1to10.md`의 87.04 × 75.22 cm 계산과 다르면 **이 PRD 본문이 기준**).",
          "**용지 배치 엔진 (22-3과 공용).** 뷰별 경계 상자(cm) × 10 / D = 지면 mm. 셔츠 기본값(Techpackz Oxford M, 소매 45°) 한 뷰 137.5 × 79.0 cm (v2.1 템플릿 1.1.0), 템플릿 1.2.0은 137.9 × 79.0 cm. 티셔츠 1.2.0(AD-11 새 기본값) 한 뷰 70.3 × 58.5 cm (v2.1의 88.1 × 72.0 cm는 옛 기본값). v2.0 값 87 × 75 cm는 소매가 거꾸로 넓어지는 잘못된 형상의 값이다. `PRD_v2.1_수정안_A4_1to10.md`의 87.04 × 75.22 cm 계산(C-2·C-3·D-1)과 다르면 **이 PRD 본문이 기준** (0-2).")
    d.rep("셔츠 143.5 mm, 티셔츠 94.1 mm → 둘 다 들어감.",
          "셔츠 143.5 mm(1.2.0: 2 × 68.95 + 6 = 143.9 mm, 높이 39.5 mm), 티셔츠 1.2.0 76.3 mm(높이 29.3 mm) → 둘 다 들어감.")
    d.rep("| guide | 오프셋·측정 기준 | — | 0.5 파랑 | 화면 전용 | — |",
          "| guide | 오프셋·측정·크롭 기준 | — | 0.5 파랑 | 화면 전용 | — |\n"
          "| annotation (v3) | 주름 방향 화살표·치수 보조선(아트워크 위치 등) | 0.15 mm | 0.5 | 실선 + 화살촉 | DR-20, DR-30 |\n"
          "| (closure) 단추 (v3) | 단추 | 0.21 mm | 0.8 | 원 + 4구멍 점. 숨은 단추는 점선 원(0.4/0.6) | DR-30 |\n"
          "| (closure) 단추구멍 (v3) | 단추구멍 | 0.32 mm | 1.2 | 실선, 끝 각짐 | DR-12, DR-30 |\n"
          "| (closure) 바택 (v3) | 바택(통크) | 0.21 mm | 0.8 | 지그재그 6구간 | DR-30, ISO 4915 304 |\n"
          "| (detail) 크롭 틀·D 표시 (v3) | 디테일 크롭 경계, 본 도식 D 표시 | 0.15 mm | 0.5 | 파선 | DR-29 |")
    d.rep("FUNC     := sin cos tan (인자 도) | atan2(y,x) (결과 도) | sqrt abs min max clamp round | if(cond,a,b)\n          | P(점) V(x,y) dist(점,점) xAtY('경로id', y) yAtX('경로id', x) len('경로id')",
          "FUNC     := sin cos tan (인자 도) | atan2(y,x) (결과 도) | sqrt abs min max clamp round | if(cond,a,b)\n          | P(점) V(x,y) dist(점,점) xAtY('경로id', y) yAtX('경로id', x) len('경로id')\n          | has(list,'v') count(list) norm(A,B) lerp(A,B,t)      // v3 (템플릿 1.2.0)")
    d.rep("- choice 파라미터는 문자열 비교(`hem_shape == 'curved'`), toggle은 1/0.",
          "- choice 파라미터는 문자열 비교(`hem_shape == 'curved'`), toggle은 1/0, multichoice는 `has(bartack_points, 'pocket')`·`count(bartack_points)`. `!`는 not(단 `!=`는 비교).\n- 템플릿 `settings`(예: `bh_extra_cm`)는 식에서 이름으로 읽는다. 조직 `org_settings`가 우선.")
    d.rep("값은 모두 **예시 기본값**이다. 제품 요구 치수가 아니며 사용자가 고친다. v2.1 셔츠 기본값은 공개 테크팩 예시(Techpackz Classic Oxford Shirt, size M)의 POM 값을 옮겼다 (출처 부록 C S59~S68). 출처가 없는 값(어깨 처짐 4.5, 칼라 각도, 단추 위치 등)은 형상 확인용 가상값이다.",
          "값은 모두 **예시 기본값**이다. 제품 요구 치수가 아니며 사용자가 고친다(화면 \"추정\"). v2.1 셔츠 기본값은 공개 테크팩 예시(Techpackz Classic Oxford Shirt, size M)의 POM 값을 옮겼다 (출처 부록 C S59~S68). 출처가 없는 값(어깨 처짐 4.5, 칼라 각도, 단추 위치 등)은 형상 확인용 가상값이다 (D10). 티셔츠 기본값 6개는 v3에서 여성 시장 중앙값으로 바꿨다 (AD-11, 부록 D-2). 이미지가 있으면 형태는 이미지가 정하고 이 값은 못 읽은 부분만 채운다 (17장).\n\n"
          "**v3 템플릿 기준 = 1.2.0** (`_v2_1_details/shirt_basic_v21.json`, `tshirt_basic_v21.json`) + 부록 D-0 필수 코드 변경(`edge_stitch*2` → `edge_stitch`, 개발자 `CUFF_BTN` 삭제). 아래 v2.1 표는 1.1.0 골격 설명이고 1.2.0에서도 그대로 유효하다.")
    d.rep("- 단추: CF(x = 0) 위에 `first`부터 `last`까지 `count`개 등간격. 밴드 단추는 밴드 높이 가운데. 뒤 뷰 소매에 커프스 주름(`cuff_pleat_count`)과 커프스 단추(`at: CUFF_BTN`, 커프스 바깥 끝과 트임 사이 가운데·커프스 높이 가운데, 양쪽) 표시.",
          "- 단추: CF(x = 0) 위에 `first`부터 `last`까지 `count`개 등간격. 밴드 단추는 밴드 높이 가운데. 뒤 뷰 소매에 커프스 주름(`cuff_pleat_count`)과 커프스 단추를 표시한다. 커프스 단추는 1.2.0 closure `cuff_buttons` 하나로만 그린다: `items` 1~2개(`cuff_button_count`), 지름 `button_diameter`(×1.0, AD-10), 구멍 `orientation`·`dir`·`towardEdge`, 양쪽 소매 `mirror`. v2.1 개발자 수정본의 점 `CUFF_BTN`과 `at: CUFF_BTN` closure(지름 ×0.9)는 **삭제**한다 (부록 D-0).")
    d.rep("티셔츠: 같은 골격(armhole_straight, a_min = atan2(arm_dx, arm_dy) + asin(sleeve_opening_half/arm_len))에 소매 각도 기본 60°, 넥 립 = 앞목 곡선을 `neck_rib`만큼 몸판 쪽으로 오프셋, 밑단·소매단 = 접어박기 폭과 커버스티치 간격 두 줄. 기본값은 Techpackz T-shirt 측정 가이드 M 값 (부록 C S59~S68).",
          "티셔츠: 같은 골격(armhole_straight, a_min = atan2(arm_dx, arm_dy) + asin(sleeve_opening_half/arm_len))에 소매 각도 기본 60°, 넥 립 = 앞목 곡선을 `neck_rib`만큼 몸판 쪽으로 오프셋, 밑단·소매단 = 접어박기 폭과 커버스티치 간격 두 줄. 1.2.0은 넥 트림 종류·뒷목 테이프·아트워크 파라미터 9개를 더했다. v2.1 기본값은 Techpackz T-shirt 측정 가이드 M 값이었고, v3에서 6개를 여성 시장 중앙값으로 바꿨다 (총장 58.5, 가슴 단면 44.0, 밑단 단면 48.5, 어깨 38.6, 소매 18.3, 소매부리 16.0; AD-11). **밑단 단면·목너비·진동(armhole_straight)·소매통(bicep) 4개 값은 「시장 실측 분석 반영 예정」** (패션 전문가가 실제 여성 티셔츠 사이즈표를 실측 중, D11). 지금 JSON 값(밑단 48.5, 목너비 19, 진동 24, 소매통 22)은 그때까지의 자리값이다.")
    d.rep("경계 상자(기본값): 셔츠 137.5 × 79.0 cm, 티셔츠 88.1 × 72.0 cm (15-2 배치 문제 참조).",
          "경계 상자(기본값): 셔츠 137.5 × 79.0 cm(1.1.0) / 137.9 × 79.0 cm(1.2.0), 티셔츠 1.2.0 70.3 × 58.5 cm (15-2 배치 문제 참조. 티셔츠는 D11 반영 후 다시 계산).")
    d.rep("![참조 구현 출력 v2.1: 셔츠 기본값, 셔츠 값 수정, 티셔츠 기본값 (예시값)](PRD_v2.1_flat_proof.png)\n",
          "![참조 구현 출력 v2.1: 셔츠 기본값, 셔츠 값 수정, 티셔츠 기본값 (예시값)](PRD_v2.1_flat_proof.png)\n\n"
          "위 그림은 v2.1(템플릿 1.1.0, 티셔츠 옛 기본값) 출력이다. 1.2.0 출력은 `_v2_1_details/render/`(셔츠 A~D 변형·디테일 뷰, 티셔츠)에 있고, 1.2.0 퍼즈(무작위 100세트 + 유효 100세트) 예외 0·NaN 0, `validate_refs` 0 error, 티셔츠 새 기본값에서 규칙 위반 0·범위 경고 0 (`_v2_1_details/fuzz/`). 단 이 렌더는 `edge_stitch*2` 상태이므로 수정 후 다시 만든다 (T13).\n\n" + frag('15_8.md'))
    # 16
    d.rep("## 16. 도식 규칙 DR-01~DR-27 (도식화 팁 PDF 분석 → 개발 규칙. DR-25는 `PRD_v2.1_수정안_A4_1to10.md`에서 예약)",
          "## 16. 도식 규칙 DR-01~DR-30 (도식화 팁 PDF 분석 → 개발 규칙 + 디테일 패치)")
    d.rep("| 2. Multiple views | p.1 | 앞·뒤는 항상, 필요하면 옆·안·디테일 뷰 추가 | DR-05 |",
          "| 2. Multiple views | p.1 | 앞·뒤는 항상, 필요하면 옆·안·디테일 뷰 추가 | DR-05, DR-25, DR-29 |")
    d.rep("| DR-05 | 앞·뒤 필수 | 템플릿 로드 시 `front`, `back` 뷰가 없으면 오류. 두 뷰는 같은 축척, HPS 높이(y = 0)를 수평으로 맞춰 배치. 뒤판 뷰에서 비대칭 요소는 x 부호 반전(뒤에서 본 모습) | 뷰 누락 템플릿 → `TEMPLATE_INVALID`. 출력에서 두 뷰의 HPS y 좌표 차 ≤ 0.1 mm. 앞 왼가슴 포켓이 뒤 뷰에 비치지 않음 | [TIP p.1] 2 |",
          "| DR-05 | 앞·뒤 필수 | 템플릿 로드 시 `front`, `back` 뷰가 없으면 오류. 두 뷰는 같은 축척(P1 1:10, MAIN 1:20)으로 같은 쪽에 놓고, HPS 높이(y = 0)를 수평으로 맞춘다(위아래 배치일 때는 CF x를 맞춘다). 하의는 기준점 = 템플릿 앵커 `TOP_REF`(허리선 CF/CB 높이). 뒤판 뷰에서 비대칭 요소는 x 부호 반전(뒤에서 본 모습) | 뷰 누락 템플릿 → `TEMPLATE_INVALID`. 나란히 배치에서 두 뷰의 HPS y 좌표 차 ≤ 0.1 mm, 위아래 배치에서 CF x 차 ≤ 0.1 mm. 앞 왼가슴 포켓이 뒤 뷰에 비치지 않음 | [TIP p.1] 2 |")
    d.rep("| DR-10 | 여밈 겹침 방향 | 파라미터 `overlap` = `right_over_left` / `left_over_right`. 기본값은 F01-06 성별 구분에서 [내부 기준] (남성 착용자 오른쪽이 위, 여성 반대), 사용자 변경 가능 | 값을 바꾸면 밴드 끝·단추구멍 쪽이 반대로 이동 | [TIP p.2] 5·6 |",
          "| DR-10 | 여밈 겹침 방향 | 파라미터 `overlap` = `right_over_left`(착용자 오른쪽 앞판이 위, **여성복** 관행) / `left_over_right`(착용자 왼쪽 앞판이 위, **남성복** 관행). 템플릿 기본값은 `right_over_left`이고 F01-06 성별로 초기값을 정한다. 사용자가 바꿀 수 있다. 앞 뷰에서 x > 0이 착용자 왼쪽이므로 `right_over_left`이면 겉 앞단 끝선이 x = +placket_width/2에 온다. 단추구멍은 위 앞판에 낸다. `towardEdge` = 겉단 끝 방향(`ov_s`). 뒤 뷰는 DR-05에 따라 x 반전. (v2 본문 \"남성 착용자 오른쪽이 위, 여성 반대\"는 방향이 거꾸로였다 — v3에서 교체) | 값을 바꾸면 앞단 끝선·앞단 봉제선·끝상침·밴드 단추구멍·커프스 단추구멍이 모두 반대쪽으로 간다. 단추 중심은 CF에 그대로(DR-09). 렌더 `_v2_1_details/render/shirt_C_*`로 확인 | [TIP p.2] 5·6, sewing.org 6_105 https://www.sewing.org/files/guidelines/6_105_button_button.pdf · NMSU C232 https://pubs.nmsu.edu/_c/C232/index.html |")
    d.rep("| DR-22 | 상침 간격 표현 | 상침은 기준 봉제선 오프셋(15-5). 지면 간격 = max(실제 cm × 10 / D, 0.6 mm), D = 해당 쪽 축척 분모(MAIN 20, P1 10). 두 줄 상침은 게이지 간격으로 평행 2줄 | 0.15 cm 상침 → 지면 0.6 mm로 그리고 콜아웃에 \"0.15 cm\". 오프셋 끝이 외곽선을 넘지 않음 | [TIP p.1] 1 |",
          "| DR-22 | 상침 간격 표현 | 상침은 기준 봉제선 오프셋(15-5). 템플릿 식의 오프셋 거리는 **실제값 그대로** `edge_stitch`(v3: `edge_stitch*2` 금지 — 하한은 렌더러가 적용하므로 식에서 키우면 이중 계산). 지면 간격 = max(실제 cm × 10 / D, 0.6 mm), D = 해당 뷰 축척 분모(MAIN 20, P1 10, **디테일 1:2·1:5 포함**). 하한으로 넓힌 간격은 콜아웃에 실제값 글자. 본 도식에서 넓힌 간격은 디테일 뷰에서 실제 비율로 다시 보여 준다. 두 줄 상침은 게이지 간격으로 평행 2줄 | 0.15 cm 상침 → 1:10 본 도식 0.6 mm + \"0.15 cm\", 1:2 디테일 0.75 mm(실제 비율). 0.1 cm 상침 → 1:2 디테일 0.6 mm + \"0.1 cm\". 템플릿 린트: `distanceCm`에 `edge_stitch*2` 패턴이 있으면 `TEMPLATE_INVALID`. 오프셋 끝이 외곽선을 넘지 않음 | [TIP p.1] 1, 기획 수정안 B-14, 디테일 패치 충돌 5 |")
    d.rep("| DR-23 | 콜아웃 정돈 | 콜아웃 번호 F/B/D + 2자리,", "| DR-23 | 콜아웃 정돈 | 콜아웃 번호 F/B/S/D/I + 2자리 (FR-12와 같음, D는 디테일 뷰 전용), 콜아웃 글은 `{param}` 자리표시(DR-28),")
    d.after("| DR-24 | 배색 설명 뷰 분리 | 색·번호 채움은 별도 \"배색/패널\" 뷰에서만 (P5 시트). 기본 도식 시트에는 넣지 않는다 | 기본 뷰 SVG에 컬러 채움 없음, 배색 뷰에만 패널 번호 + 컬러 칩 | [TIP p.2] 4 |\n",
          "| DR-25 | 필수 디테일 뷰 | 템플릿 `details` 중 `required: true`이고 `visibleIf`가 참인 것은 모두 생성한다. 본 도식에 같은 ID 표시를 넣는다. 디테일 뷰는 본 도식과 같은 geometry를 잘라 쓴다(따로 그리지 않음) (15-8) | 필수 디테일 누락 템플릿(details 비어 있음) → `TEMPLATE_INVALID`. `pocket_enabled` 0이면 포켓 디테일 없음. 값 변경 후 본 도식과 디테일 경로 좌표가 cm 기준으로 같음 | Arbe 결정 2026-10-28 (AD-05), [TIP p.1] 2 |\n")
    d.after("| DR-27 | 요크·뒷목·칼라 위치 |", "")  # sanity
    i = d.t.find("| DR-27 | 요크·뒷목·칼라 위치 |"); j = d.t.find("\n", i)
    d.t = d.t[:j+1] + frag('16_new.md') + d.t[j+1:]
    d.rep("4. 골든 SVG(기본값) + 무작위 값 100세트 퍼즈 테스트(풀이 예외 0, NaN 0. DR error와 교점 실패 `GEOM_NO_INTERSECTION`은 violations로만 보고).\n5. 모든 `pomCode`에 `PomDef.measure`가 있고, 교점 함수(xAtY/yAtX)를 쓰는 점마다 교점 존재를 보장하는 제약이 있다.\n",
          "4. 골든 SVG(기본값)와 퍼즈 테스트 2종: (a) 균일 무작위 100세트: 예외 0, NaN 0, `GEOM_NO_INTERSECTION`이 나온 실행에는 반드시 error 제약이나 입력 범위 위반(`IN_*`)이 함께 나옴(uncovered 0). (b) error 규칙을 모두 통과한 유효 100세트: GEOM 0, 예외 0, NaN 0.\n"
          "5. 모든 `pomCode`에 `PomDef.measure`가 있고, 교점 함수(xAtY/yAtX)를 쓰는 점마다 교점 존재를 보장하는 제약이 있다.\n"
          "6. 참조 검사(`validate_refs` S01~S11 정적, D01~D03 동적) 0 error: 콜아웃 target 존재, DetailSpec ↔ 콜아웃 짝, 옵션 변형마다 표시된 콜아웃의 target이 실제로 그려짐, 콜아웃 글 하드코딩 숫자 경고.\n"
          "7. 새 파라미터에 `basis.status`(`sourced`(URL 필수)/`template_existing`/`convention`/`seed_unverified`). 출처 없는 범위는 `rangeStatus: 'unverified'` [확인 필요].\n"
          "8. 필수 디테일(`details`, DR-25)과 디테일 사양(`detailSpecs`, DR-28)이 있고, 오프셋 거리 식에 `*2` 같은 간격 확대가 없다(DR-22). 같은 단추를 두 closure가 그리지 않는다(13-2 로드 검사).\n"
          "9. 이미지 우선용 메타: 길이 파라미터마다 `imageReadable`, 기준 치수 후보(`ratio` + POM 코드) 최소 1개(총장).\n"
          "10. 핏 프리셋 연결: `fit_presets`에 해당 품목·성별 행이 있으면 `param_key`가 템플릿 파라미터와 짝이 맞는다.\n")
    # 17
    d.sect("## 17. 이미지 업로드와 AI 치수 추정 (선택 기능)\n", "## 18. API (Next.js Route Handlers)", frag('17.md'))
