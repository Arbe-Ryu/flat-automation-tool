## 26. MVP 작업 카드 (코딩 에이전트 실행 순서)

카드 하나 = PR 하나. "완료 조건"의 테스트가 CI에서 통과해야 다음 카드로 간다. 예상 크기 S(반나절) / M(1일) / L(2~3일).

| 카드 | 제목 | 할 일 | 완료 조건 | 선행 | 크기 |
|---|---|---|---|---|---|
| T01 | 저장소 골격 | Next.js App Router + TS strict, Tailwind, ESLint/Prettier, Vitest, Playwright, pnpm workspace(`packages/flat-engine`), GitHub Actions CI | `pnpm build`, `pnpm test`, `pnpm e2e`(빈 스모크) 통과 | — | S |
| T02 | Supabase 연결·인증 | 로컬 Supabase, 이메일 매직링크 로그인, profiles 생성 트리거, 조직 1개 자동 생성 | 로그인 → 스타일 보드 진입 e2e | T01 | M |
| T03 | DDL 0001~0005 | 14장 DDL 그대로 마이그레이션, 헬퍼 함수 | `supabase db reset` 성공, 표 목록 테스트 | T02 | M |
| T04 | RLS·트리거 | 14-3 정책, `block_approved_edit`, `audit_row_change`, `approve_version` | RLS 테스트: 다른 조직 읽기 0행, 승인 버전 수정 예외, 감사 로그 행 생성 | T03 | L |
| T05 | 시드 | field_definitions 103행(6장), stitch_types, seam_type_presets, glossary_terms, US·KR 규칙 팩, 템플릿 2종, 사이즈표(예시, verified=false) | 시드 후 개수 검증 테스트 | T03 | M |
| T06 | i18n 기반 | next-intl, ko/en 메시지, LocaleToggle, 키 동일성 CI 검사 | 토글 시 공통 문구 전환 e2e, 키 불일치 시 CI 실패 | T01 | S |
| T07 | 스타일 보드·생성 | A1~A5, 보드 화면, 새 스타일 대화상자 | 스타일 생성 → v1.0 DRAFT e2e | T04, T06 | M |
| T08 | 식 파서 | 15-4 문법, 토크나이저·파서·평가기, 오류 위치 표시 | 단위 테스트 60건+ (우선순위, 벡터, if, 오류), `eval` 사용 0 (lint 규칙) | T01 | M |
| T09 | 의존 그래프·풀이 | 위상 정렬, 순환 검출, dirty 전파, 점 풀이 | 셔츠 기본값 점 좌표 스냅숏, 순환 템플릿 로드 실패 | T08 | M |
| T10 | 경로·대칭·오프셋 | M/L/C/Z, joinMirror, mirror, offsetOf + trimTo, 경로 길이, xAtY | 15-5 규칙 테스트, CF 접선 수평, 오프셋 끝 교점 오차 < 0.02 cm | T09 | L |
| T11 | SVG 렌더러 | Geometry → SVG(cm viewBox), 레이어 클래스·굵기·대시, 여밈 기호, 결정적 출력 | 셔츠·티셔츠 골든 SVG 일치, DR-02·03·04 검사 통과 | T10 | M |
| T12 | DR 규칙 검사기 | DR-01~24 중 MVP 해당분(01~06, 08, 09, 12, 13, 15~18, 22, 23) | 규칙별 통과·실패 픽스처 | T11 | L |
| T13 | 템플릿 2종 확정 | 부록 D JSON을 TS 엔진으로 로드, 모양 검토, 퍼즈 100세트 | 퍼즈 예외 0, 기본값 골든 SVG 사람 검토 승인 | T12 | M |
| T14 | 편집 화면 골격 | 24장 레이아웃(TopBar, LeftNav, CenterPane, RightPanel), 상태 기계 | 상태별 스토리북 또는 화면 테스트 | T07 | M |
| T15 | 오른쪽 입력 목록 | ParamGroupList, ParamRow, 검증(zod), 상태·잠금, 단축키 | US-04 e2e | T14, T13 | L |
| T16 | 캔버스·생성 | FlatCanvas, 생성 버튼, 실시간 재렌더, 줌·팬, 축척 배지 | US-01, US-02 e2e, 성능 테스트 p95 ≤ 100 ms | T15 | L |
| T17 | 되돌리기·양방향 연결 | undo/redo 스택, 행 포커스 ↔ 측정선 강조 ↔ 클릭 스크롤 | US-03, US-06 e2e | T16 | M |
| T18 | 도식 저장 API | A8, A9, flats 캐시, POM 자동 갱신 | 새로고침 후 같은 도식, 감사 로그 기록 | T16, T04 | M |
| T19 | 업로드 | A11 서명 URL, 드롭존, 진행률, 파일 검사(형식·20 MB) | 업로드 e2e, 잘못된 형식 오류 문구 KO/EN | T14 | M |
| T20 | AI 추정 | A12, A13, provider 인터페이스, mock, 실제 공급자 1종(Q4) | mock으로 US-05 e2e, 범위 밖 값 버림 테스트 | T19, T15 | L |
| T21 | 작업지시서 STEP 패널 | StepDrawer, FieldRow(상태 4종), A6, A7, 사용자 정의 필드·행·섹션 | 103필드 렌더 스냅숏, 상태 규칙(담당·마감·사유) 테스트 | T15, T05 | L |
| T22 | POM·BOM·봉제 표 | A14~A16, 섬유 합계 100.00, SOP 빌더 | US-13, SOP 단위 테스트 20건 | T21 | L |
| T23 | 규칙 엔진·라벨 | A17, A18, JSONLogic + 커스텀 연산자, US·KR 팩, 신호등 계산 | US-10, US-14, 규칙별 픽스처 | T22 | L |
| T24 | 내보내기 스파이크 | pdfkit + svg-to-pdfkit로 P1 1쪽: 파선, 베지어, Noto Sans KR, 1:5 | 축척 테스트 통과, 시각 검토. 실패 시 대안 결정 기록 | T11 | M |
| T25 | 용지 배치 엔진 | 22-3 규칙, 뷰 배치, 콜아웃 영역 | 셔츠 → A3 가로, 티셔츠 → A3 가로, 아동 소형 → A4 테스트 | T24 | M |
| T26 | 페이지 템플릿 | P0~P10, 표제부·결재란, 워터마크, ko/en/ko+en | 쪽별 골든 PNG(허용 차 1 %) | T25, T22 | L |
| T27 | 내보내기 API | A21, A22, 422 차단, 파일명 규칙, 저장 | US-07, US-09, 422 페이로드 스키마 테스트 | T26, T23 | M |
| T28 | 버전·승인 | A19, A20, 결재 서명, 단일 활성, 버전 비교 | US-11, US-15 | T23 | M |
| T29 | 감사 로그 화면 | A23, 필드 이력, 합치기 규칙(60 s) | US-12 | T28 | S |
| T30 | 코멘트·실측 | A26, 샘플 실측 → 차이·OK/NG | 실측 입력 → 차이 계산 테스트 | T21 | M |
| T31 | 관리자 설정 | A24, 규칙·설정 표 편집(owner), verified 배지 | 규칙 수정 → 다음 검사에 반영 | T23 | M |
| T32 | 마감 품질 | 접근성(키보드·대비), 오류 경계, 빈 상태 문구, 성능 측정, 배포(Vercel + Supabase) | Lighthouse 접근성 ≥ 90, 27장 전체 통과, 프로덕션 스모크 | 전체 | M |
