# Antigravity 명령문 v3.1 — 도식화·작업지시서 자동화 웹서비스

- 작성: 2026-10-31 (KST) · 대상 저장소: `C:\Users\ryuhs\Projects\flat-tool` (Next.js App Router + TypeScript + Supabase + Vercel)
- 근거: `_v3_dev/analysis_engine_spec_v1.md`(v1.1), `_v3_worksheet/*`(템플릿·분류표·봉제 규칙·연결표·예시), 배경 `PRD_도식화자동화툴_v3_가최종.md`, `_review/PRD_v3_재검토_20261029.md`
- 사용법: 아래 코드 블록 전체를 복사해 Antigravity에 붙여 넣는다. 붙여 넣기 전에 2번 항목의 파일을 `docs\v3_1\`에 복사한다.

```text
[도식화툴 v3.1 수정 지시 — 이 지시가 PRD v3 가최종보다 우선한다]

너는 이 저장소(C:\Users\ryuhs\Projects\flat-tool)의 개발자야. 지금 빌드에서 4가지 문제가 확인됐어.
 (가) 이미지 분석이 안 되거나, 분석 결과가 도식·작업지시서에 반영되지 않는다.
 (나) 뒤로 가기가 없다.
 (다) 작업지시서에 정해진 구조·템플릿이 없다.
 (라) 1단계(카테고리·성별·연령 선택)가 쓸모없다.
아래 v3.1 규칙대로 고쳐줘. 여기에 없는 기능은 추가하지 마.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. 변경 요약
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- 1단계(카테고리·성별·연령 선택)를 없앤다. 흐름은 4단계다: ① 업로드 → ② 분석 → ③ 도식 확인·수정 → ④ 작업지시서 + PDF. 품목·성별은 분석이 추정한다.
- 분석이 '완료'되기 전에는 ③·④로 갈 수 없다. 분석 응답은 zod로 검사하고, 틀리면 1번 다시 요청한다. 그래도 틀리면 '실패'로 보여준다. (가)의 직접 원인을 구조로 막는다.
- 뒤로 가기: [이전] 버튼 = 브라우저 뒤로 가기. 단계는 URL에 둔다. 단계마다 IndexedDB에 자동 저장한다.
- 작업지시서는 docs\v3_1\worksheet_template_v1.json 하나로 정한다 (섹션 11 · 필드 122 · A4 쪽 9종). 분석 결과는 analysis_to_worksheet_mapping.md 표대로 칸에 들어간다.
- 도식 전용 AI는 모델 학습 없이 '검색 + 규칙'으로 만든다. 확인된 사례 상위 5건, 도식·봉제 규칙, 자주 틀리는 수정 diff를 매 분석에 같이 보낸다. 파인튜닝은 나중에 한다.
- 이미지는 아무것도 저장하지 않는다. 원본도 미리보기도 저장하지 않는다. 저장하는 것은 구조 JSON, 엔진 SVG, 구조에서 만든 특징 벡터, 수정 diff뿐이다.
- 로그인·조직·서버 버전·승인 절차는 없다. 승인 = 로컬 개정 이력 + 인쇄 후 수기 서명 칸.
- '추정' 표시 = 회색(#6b6b6b) 기울임 + '추정' 글자를 항상 같이 찍는다. 점선·파선은 쓰지 않는다.
- 분석 형식은 ft.analysis/2 하나로 통일한다 (ft.analysis/1은 폐기). AI는 cm를 만들지 않고 비율만 낸다. 엔진이 기준 치수 1개로 cm를 계산한다.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2. docs\ 에 복사된 기준 파일 (Arbe가 복사함. 먼저 전부 읽어)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
docs\v3_1\
  analysis_engine_spec_v1.md          ← 분석 형식·API·파이프라인·엔진·DB·보안·테스트·카드 A1~A12 (v1.1)
  worksheet_template_v1.json / .md    ← 작업지시서 템플릿 (필드·PDF 칸·표시 규칙 display·디테일 확대도 규칙)
  detail_taxonomy_v1.json / .md       ← 부위 12 · 유형 174 · 기준점 29 · 기본 재봉선 14 · 끝점 문법 · seam_record
  sewing_inference_rules_v1.json / .md← 봉제 추론 규칙 65개 (A/B/C 등급, 추론 금지 4개, 적용 순서 apply)
  analysis_to_worksheet_mapping.md    ← ft.analysis/2 → 작업지시서 칸 연결표, 빈칸 규칙 E1~E8, 추정 표시
  examples\ex_shirt_analysis.json, ex_shirt_worksheet.json,
           ex_dress_analysis.json, ex_dress_worksheet.json, examples_filled_v1.md  ← 예시 값 (실측 아님)
docs\PRD_v3.md (기존 PRD v3 가최종, 배경용. 이 지시와 다르면 이 지시를 따른다)

- JSON 3개(template·taxonomy·rules)는 앱 정적 데이터로 쓴다. lib/data/ 로 복사하고 서버·클라이언트가 같은 파일을 import한다. 코드에 같은 내용을 다시 적지 마.
- 예시 2벌은 테스트 픽스처로만 쓴다. 예시 값을 기본값으로 쓰지 마.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. 흐름과 상태 규칙
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
URL: /w/[id]?step=upload|analysis|review|worksheet   (id = 브라우저에서 만든 작업 uuid)

① 업로드 (step=upload)
 - 가운데 업로드 영역. 이미지 최대 3장, 1장당 8MB 이하, jpg/png/webp (명세 3장).
 - [분석] 버튼은 이미지가 1장 이상일 때만 켠다.
 - 파일명만 IndexedDB에 남긴다. 이미지 바이트는 분석 요청에만 쓰고 저장하지 않는다 (IndexedDB에도 저장 안 함).

② 분석 (step=analysis) — 상태 3개
 - 분석 중: 진행 표시 + 경과 시간. 다음 버튼 꺼짐.
 - 완료: 품목(category), 부위(components), 재봉선(seams), 디테일을 목록으로 보여준다. 추정 항목에는 '추정' 태그, needs_check 항목에는 '[확인 필요]'를 붙인다. 다음 버튼 켜짐.
 - 실패: 오류 이유(오류 코드의 KO/EN 문구) + [다시 분석]. 다음 버튼 꺼짐, step bar에서 ③·④ 잠김.
 - 응답 검사: zod(ft.analysis/2) → 실패 시 오류 내용을 붙여 1회 재요청 → 또 실패면 실패 상태 + ANALYSIS_SCHEMA_INVALID.
 - 분석이 '완료'가 아니면 ③·④에 들어갈 수 없다. URL로 직접 들어와도 ②로 돌려보낸다.

③ 도식 확인·수정 (step=review)
 - 가운데 = 엔진이 그린 벡터 도식(SVG). 오른쪽 = 세로 입력 목록 [길이 : OO cm]. 맨 위 = 기준 치수 1개 입력.
 - 값을 바꾸면 도식을 바로 다시 그린다 (재계산 ≤ 100ms).
 - 사용자가 입력·수정·확인한 값 = 확정(source='user', status='confirmed'). 나머지 = 추정.
 - 추정 항목이 남아 있으면 다음으로 갈 때 경고만 띄운다 ("추정 n건이 남아 있어요"). 막지 않는다.
 - 행마다 [확인] 버튼을 둔다. 부위별 "보이는 항목 모두 확인"은 visibility=confirmed·confidence=high만 대상이고, 추론 재봉선(inferred)은 빼는 권장안으로 만든다. // DECISION(일괄확인범위)

④ 작업지시서 + PDF (step=worksheet)
 - worksheet_template_v1.json 순서대로 채운 작업지시서를 보여준다.
 - 빈 필수 칸 = "미입력" 글자 (0이나 N/A로 채우지 않음) + 화면 빨간 테두리 + 1쪽 상단 '미완성 n건' 띠. 조건 불성립 칸 = '—'. 선택 칸 = 빈칸.
 - PDF는 화면에 보이는 그대로 출력한다 (같은 데이터·같은 표시 규칙). 추정·미입력이 있어도 출력은 막지 않는다. 기존 UNCONFIRMED_ESTIMATES(422) 차단은 없앤다.
 - PDF 출력이 끝나면 사례 저장(/api/cases)을 호출한다 (5장).

공통 이동 규칙
 - [이전] 버튼과 브라우저 뒤로 가기는 똑같이 동작한다 (둘 다 URL step 변경).
 - 단계마다 IndexedDB에 자동 저장한다 (localStorage 쓰지 마). 이전 단계로 가도 값은 그대로 남는다. 새로고침해도 복원된다.
 - 단계 표시줄: 지나간 단계 = 클릭하면 이동, 현재 = 강조, 아직 안 간 단계 = 잠금(aria-disabled). maxReachedStep을 IndexedDB에 저장. 분석 실패면 ③ 이후 잠금.
 - 재분석(이미지 교체 포함)은 사용자가 누를 때만 한다. 이미 분석 결과가 있으면 모달로 묻는다:
   [유지] = 사용자가 고친 값(status='confirmed' && source='user')과 사용자가 고친 재봉선은 그대로 두고, 새 결과는 나머지 칸에만 반영. mergeAnalysis(prev, next, keepUser=true). "n개 항목이 바뀌었어요" 토스트.
   [새로 시작] = 이전 분석·수정을 버림. 직전 상태는 IndexedDB 스냅숏으로 1단계 남겨 바로 되돌릴 수 있게 한다.
 - 되돌리기(Ctrl+Z / Ctrl+Shift+Z)는 ③ 안에서만 동작한다. 단계 이동과는 별개다 (Ctrl+Z로 단계가 바뀌면 안 됨). 스택 = zustand + immer patches, 50단계. 대상 = reference·ratios·components params·seams 수정.
   [새로 시작] 복구는 Ctrl+Z 스택이 아니라 모달 직후 토스트의 [실행 취소] 1회로 한다.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
4. 분석 파이프라인 (서버, POST /api/analyze)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
요청: multipart images[](≤3) + hint?{group, known_pom?}. 응답: 200 ft.analysis/2 / 422 {code, detail} / 429 RATE_LIMITED. Node runtime, maxDuration 60.
 1) 전처리: sharp로 EXIF·GPS 제거 + 회전 보정 + 긴 변 1536px → base64. 메모리에서만 쓰고 Storage·디스크·로그에 남기지 않는다 (로그에는 크기·해시만).
 2) 1차 소형 호출: garment_group / category / block만 받는다.
 3) 사례 검색(서버만): 2)의 결과로 만든 구조 요약 텍스트를 임베딩 → match_cases(pgvector) 상위 5건. 사진에서 임베딩을 만들지 않는다.
 4) 자주 틀리는 항목: correction_diffs에서 같은 garment_group·block의 path별 빈도 상위 항목을 뽑아 "이 항목을 자주 틀림: AI 값 → 사용자 값" 형태로 넣는다. 개수는 env(COMMON_ERRORS_K)로 둔다.
 5) 본 분석 호출: system = taxonomy·rules 요약(정적, 프롬프트 캐시) + 해당 품목군 부위만 + 상위 5 사례 구조 JSON(few-shot) + 4)의 오류 목록 + 사용자 이미지 → ft.analysis/2 JSON.
 6) zod 검증 + superRefine(끝점 문법 해석, inferred면 rule_id 필수·rules에 존재, type='other'면 note_i18n 필수, components 깊이 ≤ 3, ratios[].ratio 0~3) → 실패 시 repair 1회 → 실패면 422 ANALYSIS_SCHEMA_INVALID.
 7) 규칙 추론(코드, AI 아님): sewing_inference_rules.apply 순서대로 IR 규칙 적용 → inferred 재봉선 추가. C 등급은 needs_confirmation에 질문으로. 추론 금지 규칙에 걸리면 선을 만들지 않음. sa_cm는 항상 null (수치를 만들지 않음).
 8) 응답.
 - 치수: AI는 ratios[](기준 치수 대비 비율)만 낸다. components.params에 cm 숫자가 오면 버린다 (IR-CM-12). 엔진이 reference(cm) × ratio로 cm를 계산한다 (source='computed', status='estimate').
 - 비전 공급자는 provider 인터페이스 뒤에 둔다 (mock 1개 + 실제 1개). 모델 이름·키는 env (VISION_MODEL, VISION_API_KEY, EMBED_API_KEY).
 - 오류 코드: IMAGE_TOO_LARGE, IMAGE_TYPE, NOT_GARMENT, ANALYSIS_TIMEOUT, ANALYSIS_SCHEMA_INVALID, GEOM_NO_INTERSECTION, RATE_LIMITED, DUPLICATE. 화면에는 코드 대신 KO/EN 문구를 보여준다.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
5. 저장 스키마와 규칙 (Supabase Postgres + pgvector)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- DDL은 docs\v3_1\analysis_engine_spec_v1.md 6장을 그대로 마이그레이션으로 만든다: flat_cases, correction_diffs, knowledge_docs, hnsw 인덱스, match_cases 함수.
- 이미지는 어디에도 저장하지 않는다 (원본·미리보기·썸네일 모두 없음). Supabase Storage 버킷을 쓰지 않는다. 미리보기 = 저장된 엔진 SVG. 파일명만 작업지시서 P10.SRC에 남긴다.
- 작업 중 데이터 = 브라우저 IndexedDB. 서버에는 PDF 출력 후에만 쓴다.
- POST /api/cases {analysis, svg_front, svg_back?, diff, consent:true} → 201 {case_id} / 409 DUPLICATE / 400.
  · 사례 편입 = PDF까지 출력한 작업만, 자동으로.
  · structure에는 status='confirmed' 값만 넣는다. 추정(estimate)·needs_check 값은 뺀다. input.files 파일명도 뺀다.
  · 자유 텍스트(브랜드·품번·품명·메모·공장·담당자 이름·서명 이름)는 저장 전에 지운다. 개인정보는 저장하지 않는다.
  · embedding = 구조 JSON 요약 텍스트에서 만든다 (사진 아님).
  · 중복: 1 - (embedding <=> q) ≥ 0.97 이면 저장하지 않고 409.
  · diff = AI 값 vs 사용자 값 차이 (path, ai_value, user_value)를 correction_diffs에 저장한다.
- correction_diffs.path는 ft.analysis/2 경로로 쓴다 (예: ratios.chest_half, seams.S04.to). 명세 6장 주석의 measurements.chest_half는 옛 형식이다.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
6. 보안 규칙
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- VISION_API_KEY, EMBED_API_KEY, SUPABASE_SERVICE_ROLE_KEY는 서버 env 전용. NEXT_PUBLIC_ 접두어 금지. lib/server/* 파일 첫 줄에 import 'server-only'.
- 분석·사례 저장은 Next.js API Route로만 호출한다. 브라우저에서 비전 API·Supabase를 직접 부르지 않는다. 브라우저 번들에 supabase-js 클라이언트와 NEXT_PUBLIC_SUPABASE_ANON_KEY를 쓰지 않는다.
- RLS: 세 테이블 모두 enable, 정책 없음 = anon·authenticated 전부 거부. match_cases execute는 anon·authenticated에서 revoke. 서버(service role)만 접근.
- CSP: connect-src 'self'.
- 레이트리밋(로그인 없음 → IP 기준): /api/analyze는 명세 3장 값(IP당 10회/시간, 50회/일)을 env 기본값으로. /api/cases에도 같은 방식으로 건다. 초과 = 429 RATE_LIMITED. 구현은 Upstash 무료 또는 Supabase 카운터 테이블.
- 로그: 요청 id·소요시간·오류 코드만. 이미지·프롬프트 본문·응답 본문은 로그에 남기지 않는다.
- /api/cases: consent:true 없으면 400.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
7. 작업지시서 템플릿과 연결
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- 기준: worksheet_template_v1.json (섹션 S01~S11, 필드 122개, 모두 PRD 6장 103필드 field_key 또는 하위 경로). 새 필드 id를 만들지 마.
- 쪽 순서: P0 MAIN(A4 가로) → P1 도식 1:10 (+ 디테일 사양표, 넘치면 P1-T) → P1-D 디테일 확대도 1:2 (아트워크 1:5) → P2 원단·부자재 → P3 봉제 → P4 치수 → P5 장식(조건부) → P6 라벨·포장 → P10 이력·서명. 칸 id·좌표(mm)는 JSON pages 그대로.
- 축척: P0 MAIN DETAIL 1:20, P1 1:10, P1-D 1:2, 아트워크 1:5. 저장·입력은 항상 실제 cm. 지면 mm = cm × 10 / D. 짧은 간격 하한 0.6 mm + 실제값 글자 (DR-22). MAIN이 1:20 칸에 안 들어가면 MAIN_DETAIL_OVERFLOW (화면에도 같은 오류 표시).
- 디테일 확대도: JSON detail_views 규칙(DV-01~06 조건, 우선순위 1~7, 동순위 규칙, 칸 L/W/Wh 고르기, 흐름)을 그대로 구현한다. MAIN에는 확대도를 넣지 않고 D 번호만.
- 분석 → 칸: analysis_to_worksheet_mapping.md 2장 표 그대로. 빈칸은 3장 E1~E8 (단 E1의 PDF 표시는 '빈칸' 대신 "미입력" 글자, 3장 ④ 참고).
- 콜아웃 번호 = 뷰별 F/B + 2자리, 디테일 사양표 1행 = 콜아웃 1개 (DR-28), 수치는 파라미터 참조만.
- 시접·땀수·공차·실처럼 근거 없는 수치는 만들지 않는다: "[공장 기준]" 또는 "[확인 필요]" 글자 (E6).
- 뒤 사진이 없으면 뒤 뷰 표제 옆 "뒤: 사진 없음 — 구조선 추정". 뒤 장식·뒤 포켓은 앞에서 추정하지 않는다 (IR-CM-10).
- 업로드 이미지는 어느 쪽에도 넣지 않는다. P10.SRC = 파일명·입력 종류 + 저장된 SVG 미리보기.
- 승인: 서버 승인 상태 전이 없음. ws.h.state = 초안/발행 2값(로컬), 초안이면 'DRAFT / 초안' 워터마크. 결재 3칸(담당/검토/승인) = 이름·날짜 입력 + 인쇄 후 수기 서명. 감사 로그 대신 로컬 개정 이력(ws.r.log, IndexedDB). ws.h.version은 서버 버전이 아니라 로컬 개정 번호로 만든다.
- 글꼴: 정적 Noto Sans KR Regular·Bold 파일을 저장소에 두고 PDF에 내장한다.
- KO/EN 전환: 화면·PDF 문구 모두 i18n 키. 현장 용어는 국내 출력에서 괄호 병기.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
8. 표시 규칙 (화면·PDF 같은 규칙)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- 기준은 worksheet_template_v1.json의 display 하나다. 코드에 스타일을 하드코딩하지 말고 import해서 쓴다.
- 추정 값: 회색 #6b6b6b 기울임 + '추정' 글자를 항상 같이 찍는다 (색·기울임만으로 구분 금지, 흑백 인쇄에서 사라짐).
  화면 = 값 옆 '추정' 배지 (툴팁에 출처·신뢰도 상/중/하, 신뢰도 하는 배지에 '하'). PDF = 값 뒤 '(추정)' + 범례 1줄.
  명세 5장 7단계(원래 82행)의 "회색·기울임" 문장은 그대로 두고, 위의 "'추정' 글자를 항상 함께 찍는다"를 구현 기준으로 삼는다.
- 추론 재봉선(visibility='inferred'): 선 모양은 DR-02 그대로 + △ + '추정' 글자.
  화면 = 주황 guide 덧그림 + 선 옆 '△추정'. PDF = 선 중간 △(annotation 0.15 mm) + '추정', P3 판독 열에 '추정 · 규칙 id'.
  MAIN 1:20에는 △를 생략하고 주의사항에 '추정 재봉선 n개 → P1·P3'.
- 확인 필요(needs_check): 화면 = 노랑 점 + 질문 문장, PDF = '[확인 필요]' 글자.
- 점선·파선은 추정 표시에 절대 쓰지 않는다. DR-02에서 점선 = 안 보이는 선(hidden), 파선 = 상침(topstitch)이라 공장이 잘못 읽는다.
- visibility(사진에 보였나)와 status(사람이 확인했나)는 다른 축이다. 사진에서 보여도 사용자가 확인하기 전까지는 추정이다.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
9. 작업 카드 (순서대로, 카드 하나 = 커밋 하나)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
순서: V00 → V01 → V02 → (V03, V04, V05 병렬 가능) → V06 → V07 → V08 → V09 → V10 → V11 → V12 → V13 → V14 → V15 → V16 → V17
(크기 S 반나절 / M 1일 / L 2~3일. 괄호 = 명세 카드 번호)

V00 정리·삭제 [M] (신규)
 - 할 일: 1단계(카테고리·성별·연령 선택) 화면·상태 삭제. 로그인·인증(매직링크·콜백·미들웨어)·조직·멤버십·서버 버전·승인/반려·감사 로그 코드와 라우트 삭제. Supabase Storage 업로드(서명 URL) 삭제. 기존 마이그레이션 중 위 테이블은 새 마이그레이션으로 drop (기존 파일 수정 금지).
 - 완료 조건: pnpm build·pnpm test 통과. 코드에 supabase.auth·organizations·versions·approve 참조 0건(grep 테스트). / 에서 바로 새 작업(/w/[id]?step=upload)이 열림.

V01 기준 데이터·enum 생성 [S] (A1)
 - 할 일: docs\v3_1의 JSON 3개 → lib/data/. scripts/gen-enums.ts로 AnchorId·PartId·type·rule_id enum을 빌드 시 생성.
 - 완료 조건: 생성 결과에 기준점 29·부위 12·규칙 65. JSON이 바뀌면 build가 다시 생성. 없는 id를 쓰면 타입 오류.

V02 ft.analysis/2 zod·repair [M] (A2)
 - 할 일: lib/analysis/schema.ts (mapping.md 1장 키 그대로) + superRefine + repair 프롬프트 1회.
 - 완료 조건: examples 2벌(셔츠·원피스) 통과. 키 누락·없는 기준점·inferred에 rule_id 없음·other에 note_i18n 없음·깊이 4·ratio 3 초과 → 각각 실패. repair 후 성공/실패 두 경우 단위 테스트.

V03 /api/analyze [M] (A3)
 - 할 일: 4장 1)~2), 5)~8). sharp 전처리, provider(mock + 실제 1개), 1차 분류 + 본 분석, 타임아웃 → ANALYSIS_TIMEOUT, 레이트리밋.
 - 완료 조건: mock으로 200 ft.analysis/2. 9MB·gif → 422. 11번째 요청/시간 → 429. 이미지 바이트가 디스크·Storage·로그에 없음(테스트에서 fs·로그 감시). EXIF GPS 제거 확인.

V04 단계 상태기계·URL·IndexedDB·뒤로 가기 [M] (A4)
 - 할 일: 3장 공통 이동 규칙 전부. step URL, IndexedDB 자동 저장(idb), maxReachedStep, 단계 표시줄 잠금, [이전] = 브라우저 back, 재분석 모달 [유지]/[새로 시작] + mergeAnalysis + [실행 취소] 1회.
 - 완료 조건: 단위 = mergeAnalysis(keepUser) 사용자 값 보존. e2e = ④에서 뒤로 2번 → ② 값 그대로, 새로고침 후 복원, 안 간 단계 클릭 불가, 분석 실패 시 ③ URL 직접 접근 → ②로 이동.

V05 규칙 추론 엔진 [M] (A5)
 - 할 일: sewing_inference_rules.apply 6단계를 코드로. 범위 필터, confirmed 우선, 추론 금지, 등급 → confidence, C → needs_confirmation, sa_cm null.
 - 완료 조건: 셔츠 예시에서 예시 worksheet의 inferred 재봉선·질문 목록과 같은 결과. IR-CM-09/10/11/12 금지 규칙 각 1건 테스트.

V06 ② 분석 화면 [S] (신규)
 - 할 일: 3장 ②의 상태 3개 UI. 품목·부위·재봉선·디테일 목록 + 추정 태그 + [확인 필요]. 실패 이유 KO/EN + [다시 분석].
 - 완료 조건: mock 성공 → 완료 목록·다음 버튼 켜짐. mock 실패 → 이유 + [다시 분석], 다음 꺼짐. 오류 코드 8종 KO/EN 문구 존재.

V07 buildGeometry [L] (A6)
 - 할 일: 명세 5장 1~6. reference × ratios → cm, 블록 골격(nearest_template 공식 또는 블록 기본), mirror 대칭화, Catmull-Rom → 3차 베지어, 끝점 문법 해석, 검증 warnings.
 - 완료 조건: 예시 2벌 골든 SVG 스냅숏. 셔츠 예시 cm = shirt_basic 1.2.0 기본값과 일치(예시 설계상). 교점 실패 → GEOM_NO_INTERSECTION. 값 1개 변경 재계산 ≤ 100ms(perf 테스트).

V08 원피스·하의 신규 기준점 12개 [M] (A6b)
 - 할 일: taxonomy에서 tpl=new인 12개(RG_N, BP, WAIST_C, WAIST_S, HIP_S, SL_CAP, ELB, WB_S, CROTCH, KNEE_S, HEM_IN, HEM_OUT)를 엔진 점으로 추가. 해석·대칭화 규칙, 기본 재봉선 waist·outseam·inseam·front_rise·back_rise 연결.
 - 완료 조건: 원피스 예시가 새 기준점으로 그려짐(골든). 12개 각각 끝점 해석 단위 테스트. 하의 픽스처 1건(예시 값 표시)으로 outseam·inseam 경로 생성.

V09 부위 라이브러리 연결 + 상침 재사용 [M] (A7)
 - 할 일: 칼라·포켓·커프스 등 파라메트릭 조각을 confidence=high일 때 연결, other는 outline 체인. topstitch = 기존 offsetOf 재사용.
 - 완료 조건: 셔츠 예시 칼라·포켓·커프스가 조각으로 그려짐. other 유형이 outline 체인으로 그려짐. DR-02(봉제선 실선·상침 파선) 검사 통과.

V10 ③ 도식 확인·수정 화면 [L] (신규)
 - 할 일: 3장 ③. 가운데 SVG, 오른쪽 [길이 : OO cm] 세로 목록, 기준 치수 입력, 즉시 다시 그리기, 행별 [확인], 추정 남으면 경고만, Ctrl+Z/Shift+Z(③ 안에서만, 50단계). 입력 시 쉼표 → 점, 공백·단위 제거.
 - 완료 조건: e2e = 값 5 → 4 cm 변경 시 도식 갱신, Ctrl+Z 복구, Ctrl+Z가 단계를 바꾸지 않음, 추정 남은 상태로 다음 → 경고 후 ④ 진입. 기준 치수 변경 시 computed 값만 다시 계산되고 user 값 유지.

V11 표시 규칙 [S] (A8)
 - 할 일: 8장 전부를 display JSON import로. 화면·PDF 공용 함수.
 - 완료 조건: 스냅숏에서 추정 값마다 '추정' 글자 존재. 추론 재봉선에 △+추정, stroke-dasharray는 DR-02 레이어 값과 같음(추정 때문에 바뀌지 않음). 코드에 #6b6b6b 하드코딩 0건(grep, display JSON만).

V12 작업지시서 템플릿 바인딩 [M] (A9)
 - 할 일: 7장. fields[].fk → 칸, mapping 2장 연결, E1~E8 + "미입력", 콜아웃·DS 번호, 디테일 확대도 배치(DV 규칙), 로컬 개정 이력·결재 칸.
 - 완료 조건: 예시 2벌 → 예시 worksheet JSON과 같은 결과(스냅숏). 빈 필수 칸 = "미입력" + 미완성 n건. 결재 칸에 이름·날짜 입력, 서명은 빈 칸.

V13 PDF 출력 [L] (신규, 기존 T32~T35 재사용 가능)
 - 할 일: 7장 쪽 순서·좌표·축척대로 화면과 같은 데이터로 PDF. Noto Sans KR 내장. 추정·미입력이 있어도 출력. UNCONFIRMED_ESTIMATES 차단 삭제.
 - 완료 조건: MAIN 막대 28.346 pt ± 0.1, P1 막대 28.346 pt ± 0.1 (PRD 15-2 축척 증명). PDF에 '추정'·'(추정)'·'△'·'미입력' 글자가 화면과 같은 개수. 이미지 객체 0개(PDF 검사). 한글 깨짐 없음.

V14 사례 DB·/api/cases [M] (A10)
 - 할 일: 5장. 마이그레이션, RLS, match_cases, /api/cases(confirmed만, 자유 텍스트 제거, 중복 409, diff 저장, 레이트리밋). PDF 출력 성공 후 클라이언트가 호출.
 - 완료 조건: anon 키로 세 테이블 select/insert 거부, match_cases 실행 거부. estimate 값이 structure에 없음. 같은 사례 두 번 → 409. consent 없으면 400.

V15 검색·오류 diff 연결 [S] (A11 + 결정 3)
 - 할 일: 4장 3)·4)를 /api/analyze에 연결 (상위 5 사례 + 자주 틀리는 항목 + 규칙 요약).
 - 완료 조건: 사례 0건이어도 분석 동작. 시드 사례 6건 중 같은 group 상위 5건만 프롬프트에 들어감(mock provider로 프롬프트 검사). 사진 데이터가 임베딩 입력에 없음.

V16 보안 점검 [S] (명세 7장)
 - 할 일: 6장 전부 확인·보강. CSP, server-only, env 이름 점검.
 - 완료 조건: .next/static에 키 문자열·SUPABASE_SERVICE_ROLE·VISION_API 0건(grep 테스트). 브라우저에서 외부 AI 도메인 fetch가 CSP로 막힘. 로그에 이미지·프롬프트 본문 없음.

V17 테스트 세트 정리 [M] (A12)
 - 할 일: 명세 8장 전부를 CI에 묶기.
 - 완료 조건: 단위(zod, 끝점, 대칭화, IR 순서) + 골든(예시 2벌) + e2e(업로드 → 분석 → 확인 → PDF, 분석 실패 시 ④ 진입 불가, 뒤로 가기 후 값 유지, 재분석 [유지] 시 사용자 값 보존, [새로 시작] 시 초기화 + [실행 취소] 1회 복구, 안 간 단계 클릭 불가) + 보안 grep 전부 통과.

기존 PRD v3 카드와의 관계: T02·T03 일부·T04 일부·T06·T31·T37 = 삭제(V00). T16 → V04, T23 → V03(Storage 없음), T24·T25 → V03·V07·V10, T36의 UNCONFIRMED_ESTIMATES → 삭제(V13). T07~T14(엔진)·T32~T35(내보내기)는 이미 만든 코드를 재사용한다.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
10. 진행 방식
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1) 먼저 코드를 고치지 말고 보고만 해줘:
   - 지금 저장소에서 끝난 기존 카드(T01~T44)와 남은 것
   - V00~V17 카드 목록과, 카드마다 바꾸거나 지울 파일 목록
   - docs\v3_1 파일과 지금 코드가 다른 곳
   내가 확인하면 시작해.
2) 카드는 한 번에 하나씩 한다. 카드마다: 구현 → 완료 조건 테스트 통과(pnpm test, 해당 e2e) → 커밋(메시지 "V0n: 제목") → 결과 보고(바꾼 파일, 테스트 결과, 남은 문제) → 내 확인 후 다음 카드.
3) 모르거나 문서끼리 다르면 멈추고 물어봐. 근거 없는 수치(공차·시접·땀수·실·칸 크기)를 만들지 마. 기본값이 필요하면 권장안으로 하고 // DECISION(이름) 주석을 남긴 뒤 보고해.
4) docs\ 파일은 고치지 마. 다른 점은 보고만 해.
5) Windows 경로(C:\Users\ryuhs\Projects\flat-tool)에서 돌아가게 하고, 비밀 키는 .env.local에만 두고 커밋하지 마.
```

## [확인 필요] 목록

**패션 실무 전문가가 남긴 항목**
1. 공차 값 (D08). `ws.m.tol`은 "[확인 필요]"로 남겨 둔다.
2. 땀수 단위 (D09). 땀/cm로 할지, SPI를 함께 적을지 정해야 한다.
3. 시접 값. 지금은 "[공장 기준]"으로 비워 두고, `sa_cm`은 항상 null이다.
4. 실 사양 (`ws.c.thread`).
5. 현장 용어: 복종, 미까시, 간도메, 콘솔 지퍼, 접은단, 개키기, 마도메, 공그르기·스쿠이, 똑딱이, 하도메, 나염, 체인, 5사 오바, 플랫심.
6. ISO 4916 클래스. french·flatlock 프리셋과 v1에 추가한 프리셋 5종(edge_turned, band_attach, gather_attach, set_on, attach_item)이 해당한다.
7. 디테일 확대도 칸 크기(L 92×108, W 190×108, Wh 190×51)와 표제 높이, 스와치 칸 크기 (D22, [내부 기준]). 크롭이 102 mm보다 높을 때 크롭을 나누는 방법도 정해야 한다.
8. 비즈·스팽글·레이스를 장식 기법(artwork technique) 목록에 넣을지 정해야 한다. 지금은 `other` + 메모로 받는다.
9. 원피스·하의 POM 코드 체계. 지금 예시는 셔츠 코드에 임시 R1을 붙인 것이다.
10. 로그인이 없어 승인을 로컬 이력과 수기 서명으로 바꿨는데, PRD 14장(DB·RLS)과 21장(버전·승인·감사 로그)과 다르다. PRD 해당 장을 "v3.1에서 삭제"로 표시할지 정해야 한다.
11. (연결표) "보이는 항목 모두 확인" 일괄 확인 버튼의 범위. 명령문에는 권장안(inferred 제외)을 넣었다.

**자료끼리 다른 점 (명령문에서 정한 처리)**
- **디테일 확대도 축척:** 실제로 부딪히지는 않는다. P0 MAIN DETAIL 1:20과 P1 1:10은 전체 도식 축척이다(AD-02·AD-03). 디테일 확대도(P1-D) 1:2와 아트워크 1:5는 PRD 15-2·15-8에도 같게 적혀 있다. 템플릿의 1:2는 PRD와 같다. 다른 점은 두 가지다.
  - PRD 15-8은 축척 후보를 {1, 2, 5}로 두고 자동으로 고른다. 템플릿은 1:2를 기본으로 하고, 칸을 넘거나 아트워크면 1:5로 바꾼다(1:1 없음). 명령문은 템플릿을 따랐다.
  - Arbe님의 첫 요구였던 1:5(R15)는 AD-12에서 이 축척 체계로 바뀌었다.
- **빈 필수 칸:** 템플릿과 연결표 E1은 빈칸으로 두고 '미완성 n건' 띠를 붙인다. Arbe님은 오늘 "미입력" 표기로 정했다. 명령문은 "미입력" 글자에 띠를 함께 쓰게 했다.
- **추정 값 PDF 출력:** PRD 18장·T36·US-20은 공장용 PDF를 `UNCONFIRMED_ESTIMATES`(422)로 막는다. 오늘 결정은 경고만 띄우는 것이라 이 차단은 지웠다(V13).
- **특징 벡터:** Arbe님 결정은 "구조 JSON과 SVG에서 만든다"이다. 개발 명세 4·6장은 구조 요약 텍스트 임베딩만 쓰고 SVG는 쓰지 않는다. SVG를 어떻게 넣을지 정해야 한다. 명령문은 명세대로 구조 요약 텍스트만 쓰게 했다.
- **자주 틀리는 수정 diff를 분석에 보내는 부분:** 결정 3에는 있지만 명세 4장 파이프라인에는 없다. 명령문 4장 4)와 V15에 넣었다. 몇 개를 보낼지는 근거가 없어서 env 값(COMMON_ERRORS_K)으로 두었다.
- **[새로 시작] 되돌리기:** 명세는 "되돌리기 스택에 1단계로 남김"이다. 그런데 오늘 결정은 Ctrl+Z가 3단계 안에서만 동작하는 것이다. 명령문은 모달 직후 [실행 취소] 토스트 1회로 따로 두었다.
- **레이트리밋 수치:** 명세는 IP당 10회/시간, 50회/일이다. PRD 17-2·D30은 스타일당 하루 20회였다. 로그인이 없어 명세 값을 env 기본값으로 썼다. 최종 값은 정해야 한다.
- **업로드 형식·크기:** 명세는 최대 3장, 8MB, jpg/png/webp다. PRD FR-01·T23은 20MB에 PDF·SVG도 받았고, 재검토 B11은 HEIC 지원도 제안했다. v3.1은 명세대로 좁혔다.
- **`consent:true`:** 명세는 `/api/cases`에 동의 값을 요구한다. 그런데 사례 편입은 자동이다. PDF 출력 화면에 안내 문구나 체크를 둘지 정해야 한다.
- **버전·문서 상태:** 템플릿에는 `ws.h.version`(v1.0)과 초안/발행 값이 남아 있다. 버전 기능은 없앴으므로, 명령문은 이것을 로컬 개정 번호와 로컬 상태로 쓰게 했다.
- **기준 치수를 입력하지 않았을 때:** 연결표 0장은 "기준 치수 1개 입력"을 흐름에 넣는다. 입력 전에도 ③으로 넘어갈 수 있는지, 그때 기본값을 추정으로 쓰는지(E4)는 정해야 한다.
- **명세에 남은 옛 문구:** 명세 0장의 ⚠ `scope.storage` 충돌 메모는 이미 해결됐다(템플릿이 수정됨). 6장 `correction_diffs.path` 예시(`measurements.chest_half`)는 ft.analysis/1의 키다. 명령문은 ft.analysis/2 경로로 적게 했다.
- **엔진이 아직 그리지 못하는 유형:** 넥 V·스쿱, 래글런, 다트·턱·러플·레이스·비즈는 디테일 사양표와 콜아웃으로만 기록된다. 어디까지 그리게 할지 정해야 한다.
