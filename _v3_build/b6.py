from b_common import *
def apply(d):
    d.sect("## 25. 사용자 스토리 (Given / When / Then)\n", "## 26. MVP 작업 카드", frag('25.md'))
    d.sect("## 26. MVP 작업 카드 (코딩 에이전트 실행 순서)\n", "## 27. 테스트 계획", frag('26.md'))
    d.sect("## 27. 테스트 계획\n", "## 28. 비기능 요구사항", frag('27.md'))
    d.rep("| 정확도 | 기하 계산 오차 ≤ 0.01 cm, 출력 축척 오차 ≤ 0.1 pt(축척 막대), 표시 반올림 0.1 cm |",
          "| 정확도 | 기하 계산 오차 ≤ 0.01 cm, 출력 축척 오차 ≤ 0.1 pt(축척 막대)·± 0.5 pt(POM 마커), 표시 반올림 = 템플릿 step. 이미지 환산 정확도는 측정 대상(목표 없음, 기준 치수 1개 방식의 오차를 실제 샘플로 기록) |")
    d.rep("| 비용 | Vercel·Supabase 무료~기본 유료 단계로 시작. AI 호출은 스타일당 일 상한, 월 예산 상한 (Q4) |",
          "| 비용 | Vercel·Supabase 무료~기본 유료 단계로 시작. AI 호출은 스타일당 일 상한, 월 예산 상한 (D30) |")
    d.rep("| 템플릿 2종으로는 실제 디자인 다양성을 못 담음 | 2차 템플릿 확장 + 사용자 정의 필드 + 원본 이미지 겹쳐 보기, 템플릿 JSON 작성 가이드(16-3) |",
          "| 4군 대표 품목만으로는 실제 디자인 다양성을 못 담음 | 범위 밖 처리 흐름(NEAREST_MATCH), `template_requests`로 확장 우선순위 결정, 조각 합성(D16)으로 추가 비용 축소, 원본 이미지 겹쳐 보기, 템플릿 작성 가이드(16-3) |\n"
          "| 품목이 늘어 템플릿 검증(DR·골든·퍼즈) 비용 급증 | 품목군 공통 DR 픽스처, 조각 단위 테스트(T40) |\n"
          "| 이미지 비율 판독 오차 (원근·착용 주름) | 기준 치수는 완성 치수 1개만, 모든 환산값 추정 표시, 신뢰도 상한, 사용자 확정 전 공장용 출력 차단(D05) |\n"
          "| 핏 프리셋 출처 해석 오류 (IT 사이즈표 단위·여유 적용 방식) | `verified=false` 시드, 경고만(차단 없음), D33 실무 확인 |\n"
          "| 패치 간 정의 충돌 재발 (단추 이중 정의, 간격 이중 계산) | 템플릿 린트(D-0 ④), 0-2 우선순위 |")
    d.rep("| AI 추정 오차 | 참고값 원칙, 신뢰도 상한, AI 없이도 전 기능 |", "| AI 판독 실패·비용 | mock·이미지 없이 전 기능, 비용 상한(D30) |")
    d.rep("| PDF 라이브러리 충실도 | T24 스파이크, 대안 경로 준비 |", "| PDF 라이브러리 충실도 | T32 스파이크, 대안 경로 준비 |")
    d.rep("코딩 에이전트를 쓸 때는 26장 카드를 그대로 작업 단위로 준다.", "코딩 에이전트를 쓸 때는 26장 카드를 그대로 작업 단위로 준다. 패션 실무 전문가 — 핏 프리셋·디테일 범위·D07~D11·D32·D33 확인.")
    d.sect("## 부록 B. Arbe에게 묻는 질문 (기본값으로 진행 가능)\n", "## 부록 C. 참고 자료", frag('appB.md'))
    # D-1 json patch
    d.rep(',\n  "CUFF_BTN":{"x":"CUFF_O.x + (CUFF_I.x-CUFF_O.x)*0.175 + ux*cuff_height/2","y":"CUFF_O.y + (CUFF_I.y-CUFF_O.y)*0.175 + uy*cuff_height/2"}\n', '\n')
    d.rep('   "closures":[{"type":"button","at":"CUFF_BTN","mirror":true,"diameterCm":"button_diameter*0.9","buttonhole":{"orientation":"horizontal","side":"right"}}],\n', '')
    d.rep('"distanceCm":"edge_stitch*2"', '"distanceCm":"edge_stitch"', count=7)
    d.sect("## 부록 D. 템플릿 JSON 전문 (v1.1.0, 예시 기본값)\n", "### D-1. shirt_basic.json",
        frag('appD0.md') + "\n### D-1~D-2 공통\n\n아래 JSON은 v2.1 개발자 1.1.0 골격이다 (D-0 ①② 반영, 티셔츠 기본값은 AD-11 값으로 바꿈). **v3 엔진은 1.2.0 파일을 쓴다** (D-0). 이 JSON의 형식(13-2 zod 스키마)이 기준이다. 생성 스크립트 `_v2/templates/build_shirt_v21.py`, `build_tshirt_v21.py`. 기본값 출처: 셔츠 = Techpackz Oxford size M(S60), 티셔츠 = 여성 시장 중앙값(AD-11) + Techpackz 측정 가이드 M(S65, 나머지). 공차(`toleranceCm`)도 예시 자료 값이며 제품 기준이 아니다 [확인 필요: 공장 기준, D08]. 출처 없는 값은 형상 확인용 가상값이다.\n\n")
    T = [('"key":"body_length","kind":"length","label":{"ko":"총장","en":"Body length"},"unit":"cm","default":72,"min":40,"max":110', '"default":72', '"default":58.5'),
         ('"key":"chest_half","kind":"length","label":{"ko":"가슴 단면","en":"Chest width (1/2)"},"unit":"cm","default":56,"min":30,"max":90', '"default":56', '"default":44.0'),
         ('"key":"shoulder_width","kind":"length","label":{"ko":"어깨너비","en":"Shoulder width"},"unit":"cm","default":50,"min":30,"max":70', '"default":50', '"default":38.6'),
         ('"key":"sleeve_length","kind":"length","label":{"ko":"소매 길이","en":"Sleeve length"},"unit":"cm","default":22,"min":5,"max":40', '"default":22', '"default":18.3'),
         ('"key":"sleeve_opening_half","kind":"length","label":{"ko":"소매부리 단면","en":"Sleeve opening (1/2)"},"unit":"cm","default":19,"min":10,"max":30', '"default":19', '"default":16.0'),
         ('"key":"hem_half","kind":"length","label":{"ko":"밑단 단면","en":"Hem width (1/2)"},"unit":"cm","default":56,"min":30,"max":95', '"default":56', '"default":48.5')]
    i = d.t.find("### D-2. tshirt_basic.json")
    head, tail = d.t[:i], d.t[i:]
    for full, a, b in T:
        assert tail.count(full) == 1, full[:40]
        tail = tail.replace(full, full.replace(a, b))
    d.t = head + tail
    d.rep("### D-2. tshirt_basic.json", "### D-2. tshirt_basic.json (기본값 6개 = AD-11. hem_half·neck_width·armhole_straight·bicep_width는 「시장 실측 분석 반영 예정」, D11)")
    d.t = d.t.rstrip("\n") + "\n\n" + frag('appE.md') + "\n" + frag('appF.md') + "\n" + frag('decisions.md')
    # T ref fixups
    F = [("작업 카드 T01~T41로 재편(의존 순서)", "작업 카드 T01~T44로 재편(의존 순서)"),
         ("카드 순서(T28 → T27 등), 카드 분할(T21a/b, T26a/b)", "카드 순서(승인 T31 → 내보내기 T36 등), 카드 분할(STEP 패널 T27/T28, 페이지 템플릿 T34/T35)"),
         ("| 1-2 R25, 2-3, FR-03, 4-3, T33~T37 |", "| 1-2 R25, 2-3, FR-03, 4-3, T26, T40~T43 |"),
         ("| 2-3, 4-3, 17-6, T33~T37 |", "| 2-3, 4-3, 17장, T26, T40~T43 |"),
         ("하의·원피스·아우터 = T33~T36", "하의·원피스·아우터 = T41~T43"),
         ("(T12 목록: DR-01~06", "(T13 목록: DR-01~06"), ("4군 템플릿 카드(T12b)에서", "T40에서"),
         ("(26장 T01→T41, 선행 열 기준)", "(26장 T01→T44, 선행 열 기준)"),
         ("이 규칙의 단위 테스트를 T16b·T20b에 둔다.", "이 규칙의 단위 테스트를 T18·T19·T25에 둔다."),
         ("충실도는 T24 스파이크로 확인", "충실도는 T32 스파이크로 확인"),
         ("조각, T13b)", "조각, T40)"), ("… (T33~T36)", "… (T41~T43)"),
         ("(T07 수용 조건)", "(T08 수용 조건)"), ("(T20a)", "(T24)"),
         ("- T24 스파이크에서 svg-to-pdfkit", "- T32 스파이크에서 svg-to-pdfkit"),
         ("(T25·T26에서 확인)", "(T33·T34에서 확인)"),
         ("다시 만든다 (T13).", "다시 만든다 (T14)."),
         ("최종 엔진은 TypeScript로 새로 쓴다 (T08~T12).", "최종 엔진은 TypeScript로 새로 쓴다 (T07~T14)."),
         ("실제 Supabase 프로젝트에서는 T03/T04에서 다시 돌린다.", "실제 Supabase 프로젝트에서는 T04에서 다시 돌린다 (D23). v3의 0008·0009는 아직 어디서도 실행하지 않았다."),
         ("합계 103개. 시드 데이터는 `supabase/seed/field_definitions.json`으로 그대로 생성한다 (T05).", "합계 103개. 시드 데이터는 `supabase/seed/field_definitions.json`으로 그대로 생성한다 (T15)."),
    ]
    for a, b in F: d.rep(a, b)
