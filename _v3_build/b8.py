from b_common import *
SRC = "`_v2/research/tee_fit_sources.csv`, 디테일 패치 ★-3"
def apply(d):
    # front matter
    d.rep("총장 58.5, 가슴 단면 44.0, 밑단 단면 48.5, 어깨 38.6, 소매 18.3, 소매부리 16.0. 배치·축척 수치 재계산(티셔츠 한 뷰 70.3 × 58.5 cm) | 15-2, 22-3, 22-5, 부록 D-2 |",
          "총장 58.5, 가슴 단면 44.0, 어깨 38.6, 소매 18.3, 소매부리 16.0. 실측 표본 4개(★-3, 정핏 여성 반팔 138개): 밑단 단면 42.0, 목너비 18.9, 진동 직선 19.8, 소매통 16.4 → 밑단 > 가슴 A라인 해소, 수직 진동 깊이 23.62(식). 소매 각도 기본 60 → 62°(a_min 61.7°). 새 경고 C11(소매통 > 진동 직선). 배치·축척 수치 재계산(티셔츠 한 뷰 70.9 × 58.5 cm) | 15-2, 15-7, 15-8, 19-1, 22-3, 22-6, 부록 D-0·D-2·E |")
    d.rep("| AD-11 | 티셔츠 기본값 6개를 여성 시장 중앙값(`_v2/pom_defaults_women_v1.csv`)으로 교체 | 부록 D-2 |",
          "| AD-11 | 티셔츠 기본값 6개를 여성 시장 중앙값(`_v2/pom_defaults_women_v1.csv`)으로 교체. 밑단·목너비·진동·소매통 4개는 패션 전문가 실측 표본값(★-3)으로 확정, 소매 각도 기본 62°(개발자) | 15-7, 부록 D-0b·D-2 |")
    # 15-7
    d.rep("에 소매 각도 기본 60°, 넥 립", "에 소매 각도 기본 62°(새 기본값의 a_min 61.7°보다 크게 두어 첫 렌더에서 C6 안내가 뜨지 않게 함), 넥 립")
    d.rep("v3에서 6개를 여성 시장 중앙값으로 바꿨다 (총장 58.5, 가슴 단면 44.0, 밑단 단면 48.5, 어깨 38.6, 소매 18.3, 소매부리 16.0; AD-11). **밑단 단면·목너비·진동(armhole_straight)·소매통(bicep) 4개 값은 「시장 실측 분석 반영 예정」** (패션 전문가가 실제 여성 티셔츠 사이즈표를 실측 중, D11). 지금 JSON 값(밑단 48.5, 목너비 19, 진동 24, 소매통 22)은 그때까지의 자리값이다.",
          "v3에서 6개를 여성 시장 중앙값으로 바꿨다 (총장 58.5, 가슴 단면 44.0, 어깨 38.6, 소매 18.3, 소매부리 16.0; AD-11). **밑단 단면 42.0, 목너비 18.9, 진동 직선(armhole_straight) 19.8, 소매통(bicep_width) 16.4는 확정** — 정핏 여성 반팔 티셔츠 138개(가슴 단면 41~47, 무신사 실측 100 + 삼성물산 에잇세컨즈·빈폴레이디스 사이즈표 38) 실측 표본 중앙값이고, `softRange` = P10~P90이다 (" + SRC + "). 밑단 42.0 < 가슴 44.0이라 옆선 A라인 퍼짐이 해소됐다(거의 일자). 수직 진동 깊이는 입력값이 아니라 계산값이다: `진동 깊이(HPS 수평선→겨드랑점) = shoulder_drop + √(armhole_straight² − ((chest_half − shoulder_width)/2)²)` = 4 + √(19.8² − 2.7²) = **23.62 cm** (이전 27.85). 측정 기준 확인은 D11.")
    d.rep("티셔츠 1.2.0 70.3 × 58.5 cm (15-2 배치 문제 참조. 티셔츠는 D11 반영 후 다시 계산).",
          "티셔츠 1.2.0 70.9 × 58.5 cm (★-3 값 + 소매 각도 62°, 15-2 배치 문제 참조).")
    # 15-8 crops
    d.rep("| 티셔츠 | D01 | 넥 단처리 (앞·뒤목) | 16.5 × 15.0 | 1:2 | 82.5 × 75.0 |", "| 티셔츠 | D01 | 넥 단처리 (앞·뒤목) | 16.4 × 15.0 | 1:2 | 82.2 × 75.0 |")
    d.rep("| 티셔츠 | D02 | 소매단 커버스티치 | 16.0 × 21.9 | 1:2 | 80.0 × 109.3 |", "| 티셔츠 | D02 | 소매단 커버스티치 | 15.5 × 22.1 | 1:2 | 77.6 × 110.6 |")
    d.rep("- 티셔츠 크롭은 목너비·밑단·진동·소매통 값이 바뀌면(D-2 「시장 실측 분석 반영 예정」) 다시 계산한다. 위 표는 현재 JSON 값 기준이다.",
          "- 티셔츠 크롭은 ★-3 확정값(밑단 42.0, 목너비 18.9, 진동 직선 19.8, 소매통 16.4)과 소매 각도 62°로 참조 구현에서 다시 잰 값이다 (2026-10-28). 지면 mm는 반올림 전 cm × 10 / D.")
    # 19-1
    d.rep("**정합성 경고(교차 필드)**: 밑단 < 가슴 − 10 cm, 소매부리 > 진동,",
          "**정합성 경고(교차 필드)**: 밑단 < 가슴 − 10 cm, 소매부리 > 진동, 소매통 > 진동 직선(티셔츠 C11),")
    d.rep("| 디테일 | 필수 디테일이 생성되지 않음 | `DR-25` | error |",
          "| 디테일 | 필수 디테일이 생성되지 않음 | `DR-25` | error |\n"
          "| 티셔츠 소매통 | `bicep_width <= armhole_straight` 위반 (소매통이 진동 직선보다 넓음). 원리: 소매통은 진동 봉제선(SP→겨드랑점)에 걸친 소매 폭이라 그 직선 길이를 넘을 수 없음 (★-3, 표본 비 0.81~0.90) | 템플릿 constraint `C11` (tshirt_basic 1.2.0. 셔츠의 C11과는 다른 템플릿 규칙) | warning (그림은 입력값대로) |")
    # 22-3
    d.rep("티셔츠 = 1.2.0 새 기본값(AD-11, 70.3 × 58.5 cm):", "티셔츠 = 1.2.0 새 기본값(AD-11 + ★-3, 소매 각도 62°, 70.9 × 58.5 cm):")
    d.rep("| 티셔츠 70.3 × 58.5 cm → 70.3 × 58.5 mm |", "| 티셔츠 70.9 × 58.5 cm → 70.9 × 58.5 mm |")
    d.rep("폭 25+70.3+25+70.3+25 = 215.6 ≤ 277", "폭 25+70.9+25+70.9+25 = 216.8 ≤ 277")
    d.rep("티셔츠는 D11 값 반영 후 다시 확인한다.", "티셔츠는 ★-3 확정값으로 다시 확인했다(①로 들어감).")
    # 22-6
    d.rep("v3 새 기본값(70.3 cm) 2 × 35.15 + 6 = 76.3 mm (좌우 여유 37.85 mm)", "v3 새 기본값(70.9 cm) 2 × 35.46 + 6 = 76.9 mm (좌우 여유 37.5 mm)")
    # D-0
    d.rep("| ⑤ | 티셔츠 기본값 6개 (AD-11) — 1.2.0 JSON에 이미 반영됨. 밑단·목너비·진동·소매통 4개는 「시장 실측 분석 반영 예정」(D11) | `_v2/pom_defaults_women_v1.csv` | 패션 전문가 갱신 후 `build_templates_v21_details.py`의 `TEE_MEDIAN`·`SOFT`와 `tshirt_basic_v21.json` 함께 |",
          "| ⑤ | 티셔츠 기본값 6개(AD-11) + 실측 4개(★-3: 밑단 42.0, 목너비 18.9, 진동 직선 19.8, 소매통 16.4, softRange P10~P90) + 제약 C11 — 1.2.0 JSON에 이미 반영됨. **소매 각도 `sleeve_angle` 기본 60 → 62** (개발자: 새 진동·소매부리에서 a_min 61.7°라 60이면 첫 렌더에 C6 안내가 뜸) — JSON에 아직 60이면 함께 수정 | `_v2/pom_defaults_women_v1.csv`, `_v2/research/tee_fit_sources.csv` | `build_templates_v21_details.py`의 `TEE_MEDIAN`·`SOFT`와 `tshirt_basic_v21.json`의 `sleeve_angle.default` |")
    d.rep("티셔츠 70.3 × 58.5 cm (15-8 크롭 표와 같은 실행).", "티셔츠 70.9 × 58.5 cm (★-3 값 + 소매 각도 62°, 15-8 크롭 표와 같은 실행). 패션 전문가 재검증(★-3): 참조 검사 0 error, 무작위 100세트 예외 0·형태 깨짐 0.")
    d.rep("(셔츠: body_length, chest_half, hem_half, shoulder_width, sleeve_length, cuff_width / 티셔츠: body_length, chest_half, hem_half, shoulder_width, sleeve_length, sleeve_opening_half).",
          "(셔츠: body_length, chest_half, hem_half, shoulder_width, sleeve_length, cuff_width / 티셔츠: body_length, chest_half, shoulder_width, sleeve_length, sleeve_opening_half). 티셔츠 hem_half·neck_width·armhole_straight·bicep_width의 `softRange`는 ★-3 실측 표본 P10~P90이다 (" + SRC + ").")
    d.rep("| hem_half (C) | 56 | 48.5 (자리값) | TS-C 중앙값, n=15 | **시장 실측 분석 반영 예정** (D11) |",
          "| hem_half (C) | 56 | 42.0 | ★-3 실측 표본 중앙값, n=62, P10~P90 38.1~45.7 (SSF 밑단둘레÷2 37 + 무신사 밑단 단면 25) | 확정 |")
    d.rep("| neck_width (I) | 19 | 19 (자리값) | 출처 없음 | **시장 실측 분석 반영 예정** (D11) |",
          "| neck_width (I) | 19 | 18.9 | ★-3 기본 크루넥 n=5 (넥라인 전체 n=14, P10~P90 18.8~25.8), SSF 목너비. 측정 기준 미표기 → D11 | 확정 (D11 확인) |")
    d.rep("| armhole_straight (F) | 24 | 24 (자리값) | 출처 없음 (CSV TS-F는 측정법이 달라 쓰지 않음) | **시장 실측 분석 반영 예정** (D11) |",
          "| armhole_straight (F) | 24 | 19.8 | ★-3 무신사 '암홀'(SP→진동 밑점 직선, POM F와 같은 정의) n=25, P10~P90 18.3~21.0. 수직 진동 깊이 = 계산값 23.62 (15-7 식) | 확정 (D11 확인) |")
    d.rep("| bicep_width (M) | 22 | 22 (자리값) | 출처 없음 | **시장 실측 분석 반영 예정** (D11) |",
          "| bicep_width (M) | 22 | 16.4 | ★-3 SSF 소매통너비(단면) n=33, P10~P90 15.1~17.4. 측정 위치 미표기 → D11 | 확정 (D11 확인) |\n"
          "| sleeve_angle (도식용, °) | 60 | 62 | 개발자: 새 기본값 a_min 61.7° | 확정 |")
    d.rep("진동 밑점 y 27.85 < 총장 58.5, 목너비 19 < 어깨 38.6,",
          "★-3 반영 후: 진동 밑점 y 23.62 < 총장 58.5, 목너비 18.9 < 어깨 38.6, 밑단 42.0 < 가슴 44.0(옆선이 아래로 조금 좁아짐, A라인 해소), 소매통 16.4 ≤ 진동 직선 19.8(C11 통과), 소매 각도 62° ≥ a_min 61.7°(C6 안내 없음),")
    # D-2 JSON
    i = d.t.find("### D-2. tshirt_basic.json"); j = d.t.find("## 부록 E.", i)
    seg = d.t[i:j]
    R = [('"key":"hem_half","kind":"length","label":{"ko":"밑단 단면","en":"Hem width (1/2)"},"unit":"cm","default":48.5', '"default":48.5', '"default":42.0'),
         ('"unit":"cm","default":24,"min":15,"max":35', '"default":24', '"default":19.8'),
         ('"unit":"deg","default":60,"min":30,"max":85', '"default":60', '"default":62'),
         ('"en":"Bicep width (2.5 cm below underarm)"},"unit":"cm","default":22', '"default":22', '"default":16.4'),
         ('"en":"Neck width (HPS to HPS)"},"unit":"cm","default":19,', '"default":19,', '"default":18.9,')]
    for full, a, b in R:
        assert seg.count(full) == 1, full
        seg = seg.replace(full, full.replace(a, b))
    c6 = '"en":"Sleeve angle raised automatically to avoid reverse taper"}}\n ]'
    assert seg.count(c6) == 1
    seg = seg.replace(c6, '"en":"Sleeve angle raised automatically to avoid reverse taper"}},\n  {"id":"C11","expr":"bicep_width <= armhole_straight","severity":"warning","message":{"ko":"소매통이 진동 직선보다 넓습니다 (소매통은 진동선 길이를 넘을 수 없음)","en":"Bicep wider than armhole straight"}}\n ]')
    seg = seg.replace("### D-2. tshirt_basic.json (기본값 6개 = AD-11. hem_half·neck_width·armhole_straight·bicep_width는 「시장 실측 분석 반영 예정」, D11)",
                      "### D-2. tshirt_basic.json (기본값 6개 = AD-11, hem_half 42.0·neck_width 18.9·armhole_straight 19.8·bicep_width 16.4 = ★-3 실측 확정, sleeve_angle 62, C11 추가. 1.2.0의 C7~C10은 1.2.0 파일 참조)")
    d.t = d.t[:i] + seg + d.t[j:]
    # appendix E TS-F
    d.rep("| 티셔츠 | TS-F | 진동 깊이 | 0° | 17 | 16.5~19 | — |",
          "| 티셔츠 | TS-F | 진동 깊이 | 0° | 17 | 16.5~19 | 23.62 (계산값, 15-7 식. v1 CSV의 21 대체) |")
    d.after("- 사이즈 간 편차(그레이딩)는 같은 문서의 6절(여성)·5절(남성) IT 인체 치수 차를 시드 예시로 쓴다 (`grading.grade_rules`, verified=false).",
          "\n- **TS-F 진동 깊이 (티셔츠)**: 템플릿 입력이 아니라 계산값이다. `shoulder_drop + √(armhole_straight² − ((chest_half − shoulder_width)/2)²)` = 4 + √(19.8² − 2.7²) = 23.62 cm (★-3). `pom_defaults_women_v1.csv`의 TS-F 21(범위 출처 없음)은 쓰지 않고, 오버핏 시드도 23.62(식)로 둔다. 정핏 17(IT 겨드랑 깊이 기준)은 측정 시작점이 달라 템플릿 값과 바로 비교하지 않는다 → `param_key` 연결 없음(경고 범위 미적용), D33 [확인 필요].")
    # decisions D11
    d.sect("| D11 | 티셔츠 밑단 단면·목너비·진동(armhole_straight)·소매통(bicep)", "| D12 |",
          "| D11 | 티셔츠 실측값의 측정 기준 [확인 필요]: ① 목너비 18.9 — 기본 크루 n=5(2개 브랜드), 봉제선 기준인지 립 안쪽 기준인지 미표기(립 안쪽이면 봉제선 기준은 약 립 폭 × 2 넓음) ② 소매통 16.4 — 측정 위치(겨드랑 바로 아래 / 2.5 cm 아래) 미표기 ③ 진동 직선 19.8 — 표본 25개 중 17개가 한 브랜드(무신사 스탠다드 우먼) | 현행 값 유지 / 측정 기준 확인 후 변환 / 표본 추가 | 현행 값 유지(변환 안 함), `basis` 노트·`softRange` 경고만, 확인되면 관리자 수정 | 실무 확인 |\n")
    d.rep("티셔츠 1.2.0(AD-11 새 기본값) 한 뷰 70.3 × 58.5 cm", "티셔츠 1.2.0(AD-11 + ★-3 새 기본값, 소매 각도 62°) 한 뷰 70.9 × 58.5 cm")
    d.rep("티셔츠 1.2.0 76.3 mm(높이 29.3 mm)", "티셔츠 1.2.0 76.9 mm(높이 29.3 mm)")
