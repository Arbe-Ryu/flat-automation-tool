# 도식화·작업지시서 자동화 웹 서비스 PRD v2 (개발용)

| 항목 | 내용 |
|---|---|
| 문서번호 / 버전 | FT-PRD-002 / v2.0 (개발 착수용 초안) |
| 작성일 | 2026-10-28 (KST) |
| 상태 | Arbe 검토 후 코딩 에이전트(Claude Code, Antigravity 등)에 전달 |
| 이전 버전 | PRD_도식화자동화툴_v1.docx (수정하지 않고 보존) |
| 입력 자료 | PRD v1, 도식화 팁 PDF 3쪽(TIPS: The Correct Flat Drawing), 「작업지시서 자동화 툴 개발을 위한 요구사항 정의 및 국내외 규격 통합 보고서」(이하 "통합 보고서"), 글로벌테크팩표준 v1, flats-v2 기술 검증 |
| 표기 | [S번호] 참고 자료(부록 C) · [TIP p.N] 도식화 팁 PDF 쪽 번호 · [확인 필요] 근거 미확인 · [설정값] 관리자가 바꾸는 값(하드코딩 금지) · [내부 기준] 업계 근거 없는 출발값 · MUST/SHOULD/MAY 요구 강도 |

> 이 문서 하나로 MVP를 만들 수 있게 썼다. 1부는 무엇을 왜 만드는지, 2부는 어떻게 만드는지다. 코딩 에이전트는 2부 첫 장(11장) "개발자에게 주는 지침"부터 읽고, 의문이 생기면 1부의 요구사항 ID(R, FR)로 돌아간다.

## v1 대비 변경 요약

| # | 변경 | 위치 |
|---|---|---|
| 1 | 화면 구조 확정: 가운데 업로드·캔버스, 오른쪽 세로 스크롤 치수 입력 목록 `[길이 : OO cm]`, 생성(Generate) 버튼 | 4장, 15장, 24장 |
| 2 | 도식은 코드로 그리는 벡터(파라메트릭 SVG). 값을 5 cm → 4 cm로 바꾸면 즉시 다시 그림 (목표 100 ms 이내) | 15장 |
| 3 | 도식 축척: P0 MAIN DETAIL 1:20(축척 막대 표기) + P1 1:10 정축척, 인쇄물 A4 전용. 입력값은 항상 실제 cm. 시트마다 축척 막대와 "SCALE 1:n" 표기, PDF 축척 검증 테스트 (Arbe 원 요구 1:5는 2026-10-28 결정 Q1·Q1-b로 대체) | 15-2, 22장 |
| 4 | 화면과 산출 문서 모두 한국어/영어 전환 (i18n 키, 이중 언어 출력) | 23장 |
| 5 | 통합 보고서 반영: 4대 모듈 데이터 구조, 감사 로그, ACTIVE_APPROVED 단일 버전, 용어·타입 매핑, 미국 라벨 검증과 422 차단, 봉제 사양·SOP 문자열 자동 조합 | 14·19·20·21장 |
| 6 | 통합 보고서의 의심 수치는 사실로 옮기지 않음: 1차 출처로 정정하거나 [확인 필요] 또는 관리자 설정 표로 전환 | 부록 A |
| 7 | 도식화 팁 PDF 8개 항목을 구현 규칙(DR-01~DR-24)과 수용 테스트로 변환 | 16장 |
| 8 | 코딩용 산출물 추가: 폴더 구조, SQL DDL·RLS, TypeScript 타입, API 목록, 검증 규칙표, 템플릿 JSON(셔츠·티셔츠), 컴포넌트 트리, 사용자 스토리, 작업 카드 T01~T32, 테스트 계획, 비기능 요구 | 2부 |
| 9 | 일러스트레이터 플러그인, 공장 포털, ERP/PLM 연동은 2·3차. 스키마는 미리 대비 | 2장, 14장 |

### v2.1 패치 (2026-10-28, 검증 리포트 반영)
| # | 변경 | 위치 |
|---|---|---|
| 1 | 템플릿 JSON 스키마를 기준으로 13-2 타입 확장 (`joinMirror`, `trimTo`, `guide`, `side: left/right`, 여밈 식) + zod 조각 | 13-2 |
| 2 | 모든 POM 문자에 측정 정의, 대칭점 표기 `X'` 문법 추가 | 13-2, 15-4, 부록 D |
| 3 | 교점 없음(xAtY/yAtX) = 예외가 아닌 제약 오류 `GEOM_NO_INTERSECTION`, 요크·앞 요크 위치 제약 | 15-5, 부록 D |
| 4 | field_definitions 시드를 DDL 형식(영문 코드값, `{ko,en}` 라벨)으로, 예시 키 `bom.main_fabric` → 실제 키 | 6, 13-3, 14-2, 21-3 |
| 5 | 14-3에 전 표 RLS 정책 SQL과 `block_approved_edit`·`audit_row_change`·`approve_version` 본문 (로컬 PostgreSQL 17에서 30/30 검증) | 14-3 |
| 6 | 셔츠 도식 형태 재작성: 소매 테이퍼(역테이퍼 금지), 뒷목·칼라 높이, 뒤 요크 기준점(CB 목 봉제선), 앞 요크선, 커프스 단추. 티셔츠 같은 기준 점검 | 15-7, 16-2 DR-13·DR-26·DR-27, 부록 D |
| 8 | Q1-b 결정 반영: MAIN 1:20 + P1 1:10 정축척을 v1 대비 변경 요약 3번·1-2·1-3·2-1·2-3·8장·11장·15-2·16-2·20장·22장·24·25·26·27·29장·부록 B에 일관 적용. **Arbe 원 요구 1:5(R15)는 이 결정으로 대체** | 전체 |
| 7 | 참고 작업지시서 구조(영역 배치·비율·표 구조만)를 따른 MAIN 시트 mm 그리드, 칸↔field_key 매핑, SIZE SPEC 열, 넘침, KO/EN 전환. P1 1:10 배치 확정(셔츠 = A4 세로 앞·뒤 위아래), 22장을 Arbe 결정(A4·P1 1:10)에 맞춤 | 4-1, 4-5, 15-2, 22-2, 22-3, 22-5, 22-6 |

# 1부. 제품 정의

## 1. 요구사항

### 1-1. v1 요구사항 (유지)

| ID | 요구 | v2 처리 |
|---|---|---|
| R1 | 팀을 꾸려 도식화 자동화 툴을 만든다 | 29장 팀 역할 유지 |
| R2 | 일러스트·사진 업로드 | 가운데 업로드 영역 (R16) |
| R3 | 실제 사람 사이즈 기준으로 분석·측정 | 지역 사이즈표의 기준 인체 + AI 추정 (17장) |
| R4 | 재봉선 길이 예시값 자동 기입 | 도식 상 길이 + 추정 봉제 길이 2종 |
| R5 | 사용자가 직접 수정 | 오른쪽 목록 숫자 수정 ↔ 도식 즉시 갱신 |
| R6 | 테크팩 요소 칸 + 유연한 사용자 정의 | 표준 103필드 + 사용자 정의 필드·행·섹션 |
| R7 | 심플하지만 따뜻한 종이 작업지시서 UI | 10장 유지 |
| R8 | 단계별 디테일 입력 | STEP 01~16 위저드 |
| R9 | PDF/IMG 추출 | 22장 |
| R10 | 넘버링으로 챙길 단계 가시화 | STEP 번호, 필드 ID, 콜아웃 번호, 신호등 |
| R11 | 4개 지역 제로→완성 과정 분석 | 3장 (v1 리서치 요약) |
| R12 | 작업지시서 필수 요소 전부 | 6장 103필드 |
| R13 | 분석 후 PRD, Arbe 확인 | 본 문서 |
| R14 | 기존 도식 샘플은 기술 검증용 | 유지 (치수는 요구사항 아님) |

### 1-2. v2 신규 요구사항 (Arbe 지시, 문자 그대로 반영)

| ID | Arbe 지시 | 구현 요구 (요약) | 상세 |
|---|---|---|---|
| R15 | 도식화가 들어가는 부분은 1/5로 축약한 사이즈로, 필요 항목에는 실제 사이즈를 적게 (원 요구, 2026-10-28 결정으로 축척 대체) | 모든 입력·저장값은 실제 cm. 인쇄 도식은 P0 MAIN DETAIL 1:20(축척 막대 표기) + P1 1:10 정축척 (1:20 = 실제 1 cm → 지면 0.5 mm, 1:10 = 실제 1 cm → 지면 1 mm). 화면 확대·축소와 무관. 축척 막대 + "SCALE 1:n" 표기 | 15-2 |
| R16 | 웹서비스에 들어가면 중앙부에 이미지·일러스트 업로드 | 가운데 = 업로드 영역이자 도식 캔버스 | 4장, 24장 |
| R17 | 우측에 도식화에 필요한 요소를 세로로 리스트, 스크롤하며 `[길이 : OOcm]`처럼 적는 칸 | 오른쪽 = 그룹·번호가 붙은 치수 입력 행 목록 | 4-2 |
| R18 | 이미지 업로드 후 원하는 사항을 다 적고 생성(Generate) 버튼을 누르면 생성 | 생성 버튼 → 벡터 도식 생성. 이미지가 없어도 템플릿 + 입력값으로 생성 | 4-3 |
| R19 | 이미지가 아닌 벡터 선으로 자동으로 그려지도록 코딩 | 파라메트릭 SVG 엔진. 래스터 이미지 도식 금지 | 15장 |
| R20 | 5 cm를 4 cm로 수정하면 바로 수정 | 값 변경 즉시 재계산·재렌더 (p95 100 ms 이내), 되돌리기·다시 실행 | 15-6 |
| R21 | 해외 버전도 언어를 변경하면 제작, 영어 버전도 같이 | UI와 산출 문서 모두 KO/EN 전환, 이중 언어 출력 | 23장 |
| R22 | 업로드한 팁을 분석해 도식을 더 완성도 있게, 개발 전용 내용으로 | 도식 규칙 DR-01~24 + 수용 테스트 | 16장 |
| R23 | 통합 보고서를 분석해 PRD에 적용 | 데이터 모듈·감사 로그·검증·SOP 반영, 의심 수치 정정 | 2부, 부록 A |
| R24 | 이 PRD로 코딩을 진행, 기능적으로 디테일하게 | 2부 전체 (DDL, 타입, API, 작업 카드, 테스트) | 2부 |

### 1-3. 해석과 가정

- "1/5 축약"은 **출력 시트(종이·PDF) 위 축척**으로 해석했다. 2026-10-28 Arbe 결정(Q1, Q1-b)으로 축척은 P0 MAIN DETAIL 1:20(축척 막대 표기) + P1 1:10 정축척로 바뀌었다. 화면에서는 사용자가 자유롭게 확대하고, "인쇄 시 1:10" 배지와 축척 막대를 보여 준다.
- 품이 넓은 옷은 1:10에서도 앞·뒤를 A4 가로에 나란히 넣기 어렵다 (셔츠 기본값 한 뷰 137.5 mm). 그래서 배치 엔진이 A4 안에서 방향·배치를 고른다 (22-3).
- 오른쪽 목록의 "요소"는 선택한 카테고리 템플릿의 **파라미터(치수·개수·각도·선택지)**다. 각 행은 POM 문자 또는 콜아웃 번호와 연결된다.
- 영어 버전은 화면 언어(ui_locale)와 문서 언어(doc_locale: ko / en / ko+en)를 따로 둔다. 사용자가 입력한 자유 텍스트는 언어별 칸에 저장한다. 통제 어휘(선택지, 상태, 용어집)는 자동으로 전환된다.
## 2. 제품 개요와 범위

### 2-1. 한 줄 정의
일러스트나 사진을 올리고(선택) 오른쪽 목록에 실제 치수를 적은 뒤 생성을 누르면, 코드가 벡터 도식(앞·뒤)을 그린다. 그 도식이 작업지시서의 척추가 되어 16단계를 빠짐없이 채우게 하고, 한국어·영어 작업지시서를 A4(MAIN 1:20 + P1 1:10 정축척) PDF/PNG로 내보내는 웹 서비스다.

### 2-2. 제품 원칙
1. **단일 진실 공급원(SSOT).** 스타일의 모든 값은 DB 한 곳에 있고 화면·PDF·API는 그 값을 읽기만 한다. 파일명으로 버전을 관리하지 않는다 ("FINAL_v4_use_this.xlsx" 금지) [통합 보고서].
2. **실제 치수가 원본, 그림은 결과.** 사용자는 숫자를 고치고, 도식은 숫자에서 계산된다. 도식에서 점을 끄는 편집도 결국 숫자를 바꾼다.
3. **AI 값은 출발점.** AI 추정값은 항상 상태 "공장제안(참고값)"과 신뢰도 배지를 달고 시작한다 (v1 원칙 유지).
4. **빈칸 금지, 빨강 0개 발행.** 모든 필드는 값 또는 상태 4종(확정/공장제안/보류/해당없음)을 가진다.
5. **규정 수치는 설정 표에.** 법규·시험 기준처럼 바뀌거나 출처 확인이 필요한 값은 관리자 표(rule tables)에 두고 출처 URL과 확인일을 함께 저장한다.

### 2-3. 범위

| 영역 | MVP (1차) | 2차 | 3차 |
|---|---|---|---|
| 도식 엔진 | 파라메트릭 SVG, 셔츠·티셔츠 템플릿 2종(예시 기본값), 앞·뒤 뷰, A4 출력(MAIN 1:20 + P1 1:10), 실시간 재렌더, 되돌리기 | 템플릿 6~8종(블라우스, 원피스, 스커트, 팬츠 등), 디테일 뷰 자동, 점 드래그 편집 | 3D 미리보기, 패턴(DXF) 연동 |
| 입력 | 이미지 업로드(PNG/JPG/PDF/SVG), AI 치수 추정(참고값), 이미지 없이 생성 | 착용 사진 인체 측정 보조, 플랫레이 원근 보정 | 다중 사진 결합 |
| 작업지시서 | STEP 01~16, 103 표준 필드, 사용자 정의 필드·행·섹션, 신호등 점검, 코멘트, 버전·감사 로그, ACTIVE_APPROVED | 그레이딩 자동 제안, 원가(Landed cost) 계산 | PLM/ERP 연동, PO·재고 연계 |
| 규정 | 규칙 엔진 + KR·US 규칙 팩(섬유 조성·원산지·책임자·목 라벨·양말), 422 차단 | JP·EU 규칙 팩, 울(16 CFR 300)·모피(301) 세부 | 국가 추가, 개정 알림 |
| 봉제 | 봉제 사양 표(ISO 4916 클래스, ISO 4915 스티치, SPI·땀/cm), SOP 문자열 자동 조합 | 원단 중량별 봉제 강도 목표 경고 (관리자 설정 시) | 시험 결과 연동 |
| 출력 | PDF(벡터)·PNG, 국내 4장 / 전체 세트, KO/EN/KO+EN | 공유 링크, 워터마크 정책 확장 | — |
| 협업 | 조직, 역할 4종, 결재란 | 공장 포털(공장 전용 접근, 변경 알림·확인 서명) | 일러스트레이터 양방향 플러그인 |

### 2-4. 범위 밖 (전 단계)
법률 자문(규칙 팩은 점검 보조이며 최종 확인은 사용자), 결제·발주, 패턴 CAD 자동 생성.
## 3. 리서치 요약 (v1 3장 유지)

v1의 4개 지역 리서치를 그대로 유효로 둔다. 개발에 필요한 결론만 다시 적는다. 원문 표와 출처는 v1 3장과 부록 C.

### 3-1. 공통 개발 흐름 (P01~P16)
기획 → 디자인 → 도식화 → 작업지시서 → 패턴 → 소재 소싱·랩딥 → 프로토 → 핏 → 그레이딩 → 사이즈 세트 → PP(양산 전) → 원가·발주 → 마카·재단 → 봉제(TOP) → 마무리·검품(AQL) → 표시·포장·출고 [S1][S3][S5][S12][S13]

### 3-2. 지역 차이가 기능에 주는 영향

| 지역 | 문서 관행 | 사이즈 | 라벨·규정 | 툴 반영 |
|---|---|---|---|---|
| 한국 | 작업지시서 1~2장 압축, 스와치 부착, 현장 용어 [S6][S9][S15] | KS K 0051, 관용 44/55/66 [S18][S19] | 가정용 섬유제품 안전기준 표시사항, KS K 0021 취급 기호 [S16][S17] | 국내 4장 출력, 현장 용어 + 표준어 + ISO 3열 |
| 미국 | 페이지별 테크팩 PDF + BOM [S2] | ASTM D5585-21 등 자율 표준 [S23] | 16 CFR 303(섬유 조성·원산지·책임자), 423(취급), 300(울), 301(모피), 아동용 CPSIA [S20][S21][S22][S41][S42] | US 규칙 팩, 422 차단 |
| 일본 | 縫製仕様書: 표제, 絵型, 生地·副資材明細, 縫製指示, 糸番手·運針数, 芯貼り, サイズ表 [S13] | JIS L 4005:2023 [S25] | 섬유제품품질표시규정, JIS L 0001:2024 [S24] | JP 규칙 팩(2차), 점검표에 糸番手·運針数 |
| 유럽 | 영문 테크팩 [확인 필요] | EN 13402 [S29] | 1007/2011, GPSR 2023/988, REACH 부속서 XVII [S26][S27][S28] | EU 규칙 팩(2차) |
## 4. 사용자 흐름과 화면 구조 (R16~R18)

### 4-1. 메인 편집 화면 배치

| 영역 | 폭 (1440 px 기준) | 내용 |
|---|---|---|
| 상단 바 | 전체, 높이 56 | 스타일명·품번, 버전 배지(DRAFT/ACTIVE_APPROVED), 저장 상태, **UI 언어 KO/EN 토글**, 문서 언어 선택(ko/en/ko+en), 미리보기, 내보내기, 발행 |
| 왼쪽 내비 | 220 | STEP 01~16 인덱스 탭(번호, 이름, 상태 점), 그 아래 작업지시서 섹션 바로가기(P0~P10) |
| 가운데 | 가변 (최소 640) | 상태에 따라 업로드 영역 → 분석 오버레이 → 벡터 도식 캔버스. 캔버스 상단에 뷰 탭(앞/뒤/디테일), 하단에 축척 막대 "1:10 (P1 인쇄 기준)"과 확대 도구 |
| 오른쪽 패널 | 380, 세로 스크롤 | 템플릿 선택, 기준 사이즈 선택, **도식 요소 입력 목록**, 생성 버튼(하단 고정), 검사 요약 |

### 4-2. 오른쪽 입력 목록 (R17)
- 그룹 순서(셔츠 예): ① 몸판 → ② 어깨·진동 → ③ 소매·커프스 → ④ 칼라·네크라인 → ⑤ 여밈(앞단·단추) → ⑥ 포켓 → ⑦ 요크·주름·트임 → ⑧ 밑단 → ⑨ 상침·봉제 표시.
- 행 형식: `[번호] 라벨 (POM) : [ 값 ] cm` 예) `A  총장 / Body length : [ 72.0 ] cm`
- 행 구성: 번호 배지(POM 문자 또는 콜아웃 ID), 라벨(KO 또는 EN, 마우스를 올리면 다른 언어 라벨과 정의 툴팁), 숫자 입력(스텝 0.1, 단위 표시), 신뢰도 배지(AI 값일 때 상/중/하), 상태 선택(확정/공장제안/보류/해당없음), 잠금 핀.
- 숫자 외 행: 개수(단추 수), 각도(소매 내림 각도), 선택(칼라 종류, 단추구멍 방향, 지퍼 슬라이더 위치), 켜기/끄기(포켓 유무).
- 행에 포커스하면 캔버스에서 해당 치수의 측정선이 강조된다. 반대로 캔버스의 측정선이나 요소를 누르면 목록이 그 행으로 스크롤된다.
- 범위를 벗어난 값은 빨간 테두리 + 메시지(KO/EN), 정합성 경고(예: 소매부리 > 소매통)는 주황.

### 4-3. 화면 상태

| 상태 | 가운데 | 오른쪽 | 생성 버튼 |
|---|---|---|---|
| EMPTY | 업로드 영역: "이미지·일러스트를 끌어다 놓거나 클릭" + "이미지 없이 시작" 링크 | 템플릿 선택만 활성 | 비활성 |
| UPLOADING | 진행률 막대, 취소 | 템플릿·사이즈 선택 가능 | 비활성 |
| ANALYSING | 원본 이미지 위 스캔 표시, "치수 추정 중 (참고값)" | 행에 스켈레톤, 도착하는 순서대로 값 채움 (노란 배경 = AI 추정) | 비활성 (분석 건너뛰기 버튼 제공) |
| READY | 원본 이미지 미리보기 (작게 왼쪽 위로 접힘) | 모든 필수 행 유효 | **활성** |
| GENERATED | 벡터 도식 캔버스 (원본은 반투명 겹쳐 보기 토글) | 값 수정 시 즉시 재렌더 | "다시 생성"으로 바뀜 (템플릿 변경 시만 필요) |
| ERROR_UPLOAD | 오류 메시지 + 다시 시도 | 유지 | 상태에 따름 |
| ERROR_ANALYSIS | "자동 추정 실패, 직접 입력해 주세요" | 기본값(기준 사이즈) 채움 | 활성 |
| INVALID | 마지막 정상 도식 유지 + 빨간 띠 "입력값 오류 3건" | 오류 행 강조 | 비활성 |

- 이미지가 없으면 템플릿 기본값(선택한 기준 사이즈 기준 예시값)과 사용자 입력으로 생성한다 (R18).
- 생성 후에는 버튼을 다시 누를 필요가 없다. 값을 바꾸면 바로 다시 그린다 (R20). 템플릿을 바꿀 때만 확인 대화상자 후 다시 생성한다.

### 4-4. 기본 흐름
1. 로그인 → 스타일 보드 → "새 스타일"(품번, 카테고리, 판매국, 공장 위치).
2. 편집 화면 EMPTY → 이미지 업로드(선택) → AI 추정(선택) → 오른쪽 목록 확인·수정 → **생성**.
3. 도식 확인 → 값 미세 조정(실시간) → STEP 05~15 채우기 → STEP 16 점검(빨강 0) → 결재 → 발행(ACTIVE_APPROVED) → 내보내기(KO/EN/KO+EN, 국내 4장/전체).

### 4-5. 작업지시서 MAIN 미리보기 (v2.1)
- 상단 바 "미리보기" = 22-6 MAIN 시트(A4 가로)를 실제 그리드 그대로 보여 준다. 칸마다 매핑된 `field_key`가 있고, 칸을 누르면 왼쪽 내비가 해당 STEP으로, 오른쪽 목록이 해당 행으로 이동한다.
- 필수 필드가 빈 칸은 빨간 테두리, 기본 상태가 공장제안/보류인 값은 회색 기울임(22-6 표시 규칙). 칸이 넘치면 "외 n건 → Pn" 표시가 미리보기에도 그대로 보인다.
- 문서 언어(ko / en / ko+en) 토글을 바꾸면 라벨만 바뀌고 그리드 좌표는 그대로다.

## 5. 마스터 단계 STEP 01~16 (v1 유지)

| STEP | 이름 KO / EN | 정하는 것 | 초록 조건 | 출력 페이지 |
|---|---|---|---|---|
| 01 | 기획 브리프 / Brief | 품번, 시즌, 카테고리, 판매국, 공장 위치, 목표 원가·수량 | 필수 필드 확정 | P0 |
| 02 | 디자인 입력 / Design input | 업로드, 레퍼런스 지시, 정의적 특징 ★ | 입력 1개 이상 + ★ 1개 이상 | P0 |
| 03 | 기준 사이즈·인체 / Base size | 사이즈 체계, 기준 사이즈, 핏 여유, 신축성 | 기준 사이즈 확정 | P4 |
| 04 | 도식화 / Flats | 파라미터 입력 → 생성, 앞·뒤(+디테일), 콜아웃 | 도식 규칙 검사 통과 (16장) | P1 |
| 05 | 치수·POM / Measurements | POM, 측정법, 허용오차, 재봉선 길이 | 필수 POM 값 + 허용오차 | P4 |
| 06 | 원단·부자재 / BOM | 원단·트림·라벨·포장, 유효폭, GSM, 소요량 | 전 품목 규격·수량·조달 | P2 |
| 07 | 컬러웨이·아트워크 / Colour & artwork | 컬러 기준, 랩딥, 아트워크 사양 | 컬러 기준 + 조명 조건 | P5 |
| 08 | 봉제 사양 / Construction | ISO 4916 클래스, ISO 4915 스티치, SPI, 시접, 실, 바늘, SOP | 전 부위 SOP 생성 가능 | P3 |
| 09 | 라벨·표시 / Labels & compliance | 판매국별 표시, 섬유 조성, 원산지, 책임자, 취급 | 규칙 엔진 오류 0 | P6 |
| 10 | 패턴·그레이딩 / Pattern & grading | 사이즈 범위, 편차 Δ | 핏 승인 후 Δ 입력 | P4 |
| 11 | 샘플 의뢰 / Sample request | 단계·회차, 결정할 것, 일정 4종, 비용 | 일정·공장·결정사항 | P0 |
| 12 | 샘플 검토 / Review | 실측, 판정, 코멘트 | 결과 기록 | P8 |
| 13 | 양산 준비 / Pre-production | PP 승인, 컬러×사이즈 수량, 요척·로스 | PP 승인 + 수량 합계 | P7 |
| 14 | 품질·검품 / QC | AQL 수준, 결점 분류, 시험 항목 | 기준 기재 | P8 |
| 15 | 포장·출고 / Packing | 접기, 폴리백, 바코드, 카톤 | 포장 사양 기재 | P6 |
| 16 | 점검·결재·발행 / Check & issue | 신호등 점검, 결재, 버전 발행, 출력 세트 | 빨강 0 + 결재 | P9, P10 |

**신호등 판정 (MUST).** 초록 = 단계의 필수 필드가 모두 확정. 주황 = 공장제안·보류가 남았지만 담당자·마감일 지정. 빨강 = 필수 공백, 담당·마감 없는 미결, 규칙 엔진 오류(error 등급). 회색 = 현재 샘플 단계에서 해당 없음. 빨강이 1개라도 있으면 발행과 공장용 내보내기가 막힌다.

**발송 전 점검 K01~K22 (글로벌테크팩표준 v1, 시드 `checklist_items`로 넣고 STEP 16에서 자동·수동 판정).** 자동 = 시스템이 데이터로 판정, 수동 = 담당자 체크.

| ID | 점검 | 담당 | 판정 |
|---|---|---|---|
| K01 | 품번, 버전, 의뢰번호, 파일명 규칙 일치 | TS | 자동 |
| K02 | 샘플 단계와 결정할 것 / 결정하지 않을 것 | D, TS | 자동 (필드 존재) |
| K03 | 결재란 담당·검토 서명 | D, TS | 자동 |
| K04 | 정의적 특징 ★이 P0, P1, P2, P10에 모두 있음 | D | 자동 |
| K05 | 앞·뒤 도식 + 필요한 옆·디테일·안쪽 뷰 | FS | 자동 (DR-05) |
| K06 | 도식 검수 통과 | FS | 자동 (DR error 0) |
| K07 | 콜아웃 ID가 BOM·봉제·POM과 연결 | D | 자동 |
| K08 | BOM 모든 품목에 규격·수량·조달 방식 | D | 자동 |
| K09 | 원단 유효폭 기재 | D | 자동 |
| K10 | 봉제 사양: 현장 용어 + 표준 용어 + ISO + 땀수 + 시접 | F, TS | 자동 |
| K11 | POM: 측정법, 측정 상태, 허용오차, 기준 사이즈 값 | TS | 자동 |
| K12 | 그레이딩 (사이즈 세트 이후 필수) | TS | 자동 (단계 조건) |
| K13 | 컬러 기준 + 조명 조건 | D | 자동 |
| K14 | 체크·스트라이프 매칭 규칙 (해당 시) | D | 수동 |
| K15 | 아트워크 원본·크기·위치·기법 (해당 시) | D | 자동 (해당 시) |
| K16 | 라벨 종류·위치, 판매국 표시 문안 | TS | 자동 (규칙 엔진) |
| K17 | 수량 배분 합계 = 총수량, 로스율 (양산) | A, F | 자동 |
| K18 | 일정 4종, 샘플비 범위, 배송 정보 | A | 자동 |
| K19 | 공장명·담당자 확정 | A | 자동 |
| K20 | 공장제안·보류 항목마다 담당자와 마감일 | TS | 자동 |
| K21 | 실물 스와치 부착(국내) 또는 발송(해외) | D | 수동 |
| K22 | 이전 버전 폐기 표시 | TS | 자동 (SUPERSEDED) |
## 6. 작업지시서 필드 인벤토리 (103필드, v1 유지 + 키·타입 추가)

필드 ID는 v1과 같다. `키`는 DB `field_values.field_key`와 i18n 라벨 키(`field.<key>.label`)로 그대로 쓴다. 필수 = 필수 / 조건부 / 선택. 기본 상태는 새 스타일 생성 시 초기값이며, AI가 채운 값은 항상 공장제안으로 시작한다. 작성: D 디자이너, TS 작업지시서 담당, F 공장, A 승인자, FS 도식 담당, AI 자동, 자동 = 시스템 계산.

| STEP | ID | 필드 KO / EN | 키 (key) | 타입 | 필수 | 기본 상태 | 작성 |
|---|---|---|---|---|---|---|---|
| 01 | F01-01 | 브랜드 / Brand | `brief.brand` | string | 필수 | 확정 | TS |
| 01 | F01-02 | 시즌·드롭 / Season | `brief.season` | string | 필수 | 확정 | A |
| 01 | F01-03 | 품번 / Style No. | `brief.style_no` | string(regex) | 필수 | 확정 | TS |
| 01 | F01-04 | 품명 / Style name | `brief.style_name` | string | 필수 | 확정 | D |
| 01 | F01-05 | 카테고리·아이템 / Category | `brief.category` | string | 필수 | 확정 | D |
| 01 | F01-06 | 성별·연령 구분 / Gender & age group | `brief.gender_and_age_group` | enum | 필수 | 확정 | D |
| 01 | F01-07 | 판매 국가 / Target market(s) | `brief.target_market` | string[] (ISO 3166-1 alpha-2) | 필수 | 확정 | A |
| 01 | F01-08 | 공장 위치·언어 / Factory country & language | `brief.factory_country_and_language` | enum + string | 필수 | 보류 | A |
| 01 | F01-09 | 목표 원가·판매가 / Target cost & price | `brief.target_cost_and_price` | decimal(12,2)+currency | 선택 | 보류 | A |
| 01 | F01-10 | 계획 수량 / Planned qty | `brief.planned_qty` | integer | 선택 | 보류 | A |
| 01 | F01-11 | 문서 버전·대체 버전 / Version | `brief.version` | version | 필수 | 확정 | 자동 |
| 02 | F02-01 | 디자인 원본 / Design source file | `design.design_source_file` | asset[] | 필수 | 확정 | D |
| 02 | F02-02 | 입력 종류 / Input type | `design.input_type` | enum | 필수 | 확정 | D |
| 02 | F02-03 | 레퍼런스와 지시 / Reference & instruction | `design.reference_and_instruction` | jsonb[] {asset_id, instruction: copy\|change\|factory_proposal, note} | 조건부 | 확정 | D |
| 02 | F02-04 | 정의적 특징 ★ / Defining features | `design.defining_features` | jsonb[] {text_i18n, callout_ids[]} | 필수 | 확정 | D |
| 02 | F02-05 | 디자인 의도 메모 / Design intent | `design.design_intent` | text_i18n | 선택 | 확정 | D |
| 03 | F03-01 | 사이즈 기준 지역 / Size system | `size.size_system` | enum | 필수 | 확정 | D |
| 03 | F03-02 | 기준 사이즈 / Base size | `size.base_size` | string | 필수 | 확정 | D |
| 03 | F03-03 | 사이즈 범위 / Size range | `size.size_range` | string[] | 필수 | 보류 | D |
| 03 | F03-04 | 기준 인체 치수 / Reference body | `size.reference_body` | jsonb {bust,waist,hip,height,...} cm | 필수 | 확정 | AI |
| 03 | F03-05 | 핏 여유 / Fit & ease | `size.fit_and_ease` | enum + jsonb ease cm | 필수 | 공장제안 | D |
| 03 | F03-06 | 입력 보정값 / Calibration | `size.calibration` | decimal cm | 조건부 | 확정 | D |
| 03 | F03-07 | 원단 신축성 / Stretch class | `size.stretch_class` | enum | 필수 | 확정 | D |
| 04 | F04-01 | 앞·뒤 도식 / Front & back flat | `flat.front_and_back_flat` | flat (SVG + geometry jsonb) | 필수 | 공장제안 | AI→FS |
| 04 | F04-02 | 옆·디테일·안쪽 도식 / Side, detail, inside | `flat.side_detail_inside` | flat[] | 조건부 | 보류 | FS |
| 04 | F04-03 | 콜아웃 ID·지시 / Callouts | `flat.callouts` | callout[] (annotation_pins) | 필수 | 확정 | D |
| 04 | F04-04 | 연결 ID / Linked IDs | `flat.linked_ids` | string[] | 필수 | 확정 | D |
| 04 | F04-05 | 여밈 방향 / Closure direction | `flat.closure_direction` | enum | 조건부 | 확정 | D |
| 04 | F04-06 | 의도된 비대칭 / Intentional asymmetry | `flat.intentional_asymmetry` | boolean + text | 조건부 | 해당없음 | D |
| 04 | F04-07 | 축척 표기 / Scale note | `flat.scale_note` | computed | 필수 | 확정 | 자동 |
| 05 | F05-01 | POM 목록·문자 / POM list | `pom.pom_list` | pom[] | 필수 | 공장제안 | AI |
| 05 | F05-02 | 측정법 HTM / How to measure | `pom.how_to_measure` | text_i18n | 필수 | 확정 | TS |
| 05 | F05-03 | 측정 상태 / Measuring condition | `pom.measuring_condition` | enum[] | 필수 | 확정 | TS |
| 05 | F05-04 | 기준 사이즈 값 / Base size value | `pom.base_size_value` | decimal(6,2) cm | 필수 | 공장제안 | AI→D |
| 05 | F05-05 | 허용오차 / Tolerance | `pom.tolerance` | decimal(4,2) cm ± | 필수 | 공장제안 | TS |
| 05 | F05-06 | 재봉선 길이 / Seam length | `pom.seam_length` | decimal(6,2) cm ×2 | 선택 | 공장제안 | AI |
| 05 | F05-07 | 맞붙는 봉제선 일치 / Seam pairing check | `pom.seam_pairing_check` | computed | 필수 | 확정 | 자동 |
| 05 | F05-08 | inch 환산 / Inch conversion | `pom.inch_conversion` | computed | 조건부 | 확정 | 자동 |
| 06 | F06-01 | 품목 ID·구분 / Item ID & type | `bom.item_id_and_type` | string | 필수 | 확정 | D |
| 06 | F06-02 | 품명·공급처 품번 / Description & ref | `bom.description_and_ref` | string | 필수 | 확정 | D |
| 06 | F06-03 | 공급처 / Supplier | `bom.supplier` | string | 필수 | 공장제안 | D/F |
| 06 | F06-04 | 혼용률·조직·중량 / Composition, weight | `bom.composition_weight` | jsonb fiber[] + decimal GSM | 필수 | 확정 | D |
| 06 | F06-05 | 유효폭 / Cuttable width | `bom.cuttable_width` | decimal(6,1) cm | 필수 | 확정 | D |
| 06 | F06-06 | 컬러·컬러 기준 / Colour | `bom.colour` | string | 필수 | 확정 | D |
| 06 | F06-07 | 규격 / Size & spec | `bom.size_and_spec` | string + decimal | 필수 | 확정 | D |
| 06 | F06-08 | 사용 위치 / Placement | `bom.placement` | string[] callout_ids | 필수 | 확정 | D |
| 06 | F06-09 | 장당 소요량·요척 / Consumption | `bom.consumption` | decimal(8,3) net/gross + unit | 필수 | 공장제안 | F |
| 06 | F06-10 | 로스율 / Wastage | `bom.wastage` | decimal(5,2) % | 조건부 | 공장제안 | F |
| 06 | F06-11 | 조달 / Buyer- or factory-sourced | `bom.buyer_or_factory_sourced` | enum | 필수 | 확정 | A |
| 06 | F06-12 | 대체 허용 / Substitution | `bom.substitution` | boolean + text | 필수 | 확정 | D |
| 06 | F06-13 | 원단 시험 / Fabric tests | `bom.fabric_tests` | jsonb[] | 조건부 | 보류 | A |
| 06 | F06-14 | 실물 스와치 / Physical swatch | `bom.physical_swatch` | asset | 필수 | 보류 | D |
| 07 | F07-01 | 컬러웨이 ID·이름 / Colourway | `colour.colourway` | string | 필수 | 확정 | D |
| 07 | F07-02 | 컬러 기준 / Colour standard | `colour.colour_standard` | string(regex TCX) \| asset | 필수 | 확정 | D |
| 07 | F07-03 | 색차 허용·조명 / Tolerance & light | `colour.tolerance_and_light` | jsonb {formula, delta_e, illuminant} | 조건부 | 공장제안 | D |
| 07 | F07-04 | 랩딥 상태 / Lab dip status | `colour.lab_dip_status` | enum | 조건부 | 보류 | F |
| 07 | F07-05 | 아트워크 사양 / Artwork | `colour.artwork` | jsonb {placement, technique, dimension} | 조건부 | 해당없음 | D |
| 07 | F07-06 | 패턴 매칭 규칙 / Pattern matching | `colour.pattern_matching` | text_i18n | 조건부 | 해당없음 | D |
| 08 | F08-01 | 부위·공정 / Area & operation | `construction.area_and_operation` | string | 필수 | 확정 | TS |
| 08 | F08-02 | 봉제법 (현장 용어·표준어·ISO) / Method | `construction.method` | seam_spec (ISO 4916/4915) | 필수 | 공장제안 | F |
| 08 | F08-03 | 땀수 (땀/cm + SPI) / Stitch density | `construction.stitch_density` | integer SPI + decimal 땀/cm | 필수 | 공장제안 | F |
| 08 | F08-04 | 시접 / Seam allowance | `construction.seam_allowance` | decimal cm | 필수 | 공장제안 | F |
| 08 | F08-05 | 상침 폭·줄 수 / Topstitch | `construction.topstitch` | decimal cm + integer rows | 조건부 | 확정 | D |
| 08 | F08-06 | 실 종류·번수·색 / Thread | `construction.thread` | string (Tex/번수) | 필수 | 공장제안 | F |
| 08 | F08-07 | 심지 위치·종류 / Interlining | `construction.interlining` | string | 조건부 | 공장제안 | F |
| 08 | F08-08 | 마무리·프레스 주의 / Finishing & pressing | `construction.finishing_and_pressing` | string | 선택 | 공장제안 | F |
| 09 | F09-01 | 라벨 종류·위치·부착법 / Labels | `label.labels` | string | 필수 | 보류 | TS |
| 09 | F09-02 | 섬유 조성 문안 / Fibre content text | `label.fibre_content_text` | fiber[] (decimal(5,2)) | 필수 | 확정 | TS |
| 09 | F09-03 | 취급 표시 / Care symbols | `label.care_symbols` | care_code[] | 필수 | 확정 | TS |
| 09 | F09-04 | 제조국·표시자·연락처 / Origin & responsible party | `label.origin_and_responsible_party` | ISO country + responsible_party | 필수 | 확정 | A |
| 09 | F09-05 | 사이즈 표기 / Size labelling | `label.size_labelling` | string | 필수 | 확정 | D |
| 09 | F09-06 | 추적 정보 / Traceability | `label.traceability` | jsonb | 조건부 | 확정 | A |
| 09 | F09-07 | 아동용 안전 요건 / Children's requirements | `label.childrens_requirements` | boolean + jsonb | 조건부 | 해당없음 | A |
| 09 | F09-08 | 화학물질 확인 / Chemical compliance | `label.chemical_compliance` | jsonb[] | 조건부 | 보류 | A |
| 10 | F10-01 | 패턴 담당 / Pattern maker | `grading.pattern_maker` | string | 필수 | 보류 | A |
| 10 | F10-02 | 그레이드 편차 Δ / Grade rules | `grading.grade_rules` | jsonb grade_rules | 조건부 | 보류 | TS |
| 10 | F10-03 | 고정 치수 / Fixed POMs | `grading.fixed_poms` | boolean per POM | 조건부 | 확정 | TS |
| 11 | F11-01 | 의뢰번호 / Sample request No. | `sample.sample_request_no` | string(auto) | 필수 | 확정 | 자동 |
| 11 | F11-02 | 샘플 단계·회차 / Stage & round | `sample.stage_and_round` | enum + integer | 필수 | 확정 | TS |
| 11 | F11-03 | 결정할 것 / 안 할 것 / Purpose | `sample.purpose` | string | 필수 | 확정 | D, TS |
| 11 | F11-04 | 일정 4종 / Dates | `sample.dates` | date ×4 | 필수 | 공장제안 | A, F |
| 11 | F11-05 | 샘플비·통화·포함 범위 / Sample cost | `sample.sample_cost` | decimal + currency | 필수 | 공장제안 | F |
| 11 | F11-06 | 배송·통관 / Shipping | `sample.shipping` | string | 필수 | 확정 | A |
| 11 | F11-07 | 공장명·담당자 / Factory contact | `sample.factory_contact` | string | 필수 | 확정 | A |
| 11 | F11-08 | 문서 우선순위 / Precedence | `sample.precedence` | string | 필수 | 확정 | TS |
| 12 | F12-01 | 실측값 / Measured values | `review.measured_values` | decimal cm per POM | 필수 | 확정 | F 또는 D |
| 12 | F12-02 | 코멘트 (ID 지칭) / Comments | `review.comments` | comment[] | 필수 | 확정 | A, D, TS |
| 12 | F12-03 | 샘플 사진 / Sample photos | `review.sample_photos` | asset[] | 필수 | 확정 | D |
| 12 | F12-04 | 결과 / Result | `review.result` | enum | 필수 | 확정 | A |
| 13 | F13-01 | PP 승인·봉인 샘플 / PP approval | `preprod.pp_approval` | enum + date | 조건부 | 보류 | A |
| 13 | F13-02 | 컬러×사이즈 수량 / Breakdown | `preprod.breakdown` | jsonb matrix integer | 조건부 | 보류 | A |
| 13 | F13-03 | 원단 소요량 / Fabric requirement | `preprod.fabric_requirement` | computed decimal | 조건부 | 공장제안 | 자동 |
| 13 | F13-04 | 견적·MOQ·납기 / Quote, MOQ, lead time | `preprod.quote_moq_lead_time` | jsonb | 조건부 | 공장제안 | F |
| 14 | F14-01 | 검품 기준 / Inspection standard | `qc.inspection_standard` | jsonb {level, aql_major, aql_minor} | 조건부 | 보류 | A |
| 14 | F14-02 | 측정 검사 사이즈 / Measurement check | `qc.measurement_check` | text_i18n | 조건부 | 보류 | TS |
| 14 | F14-03 | 시험 항목 / Test requirements | `qc.test_requirements` | jsonb[] | 조건부 | 보류 | A |
| 15 | F15-01 | 접기·폴리백 / Folding & polybag | `packing.folding_and_polybag` | string | 필수 | 공장제안 | TS |
| 15 | F15-02 | 경고 문구·바코드 / Warnings & barcode | `packing.warnings_and_barcode` | text_i18n + string | 조건부 | 보류 | TS |
| 15 | F15-03 | 아소트·카톤 규격·마킹 / Assortment & carton | `packing.assortment_and_carton` | jsonb | 조건부 | 공장제안 | F |
| 16 | F16-01 | 점검표 결과 / Checklist | `issue.checklist` | computed | 필수 | 확정 | 자동 |
| 16 | F16-02 | 결재 (담당/검토/승인) / Sign-off | `issue.sign_off` | signature[3] | 필수 | 보류 | D, TS, A |
| 16 | F16-03 | 개정 이력 / Revision log | `issue.revision_log` | computed | 필수 | 확정 | 자동 |
| 16 | F16-04 | 출력 세트 / Export set | `issue.export_set` | enum | 필수 | 확정 | TS |

합계 103개. 시드 데이터는 `supabase/seed/field_definitions.json`으로 그대로 생성한다 (T05). 시드 행 형식은 14-2 DDL과 같다: `{org_id:null, field_key, legacy_id:'F01-01', step:1, label:{ko,en}, data_type, required:'required'|'conditional'|'optional', default_status:'confirmed'|'factory_proposal'|'on_hold'|'not_applicable', author_role, validation, include_in_export, sort_order, note}`. 표의 한국어 값(필수/조건부/선택, 확정/공장제안/보류/해당없음)은 화면 라벨이며 DB에는 영문 코드로 저장한다.
## 7. 사용자와 역할

| 역할 키 | 이름 | 권한 (MVP) |
|---|---|---|
| owner | 조직 소유자 | 모든 권한, 구성원·규칙 팩 관리 |
| editor | 편집자 (디자이너, 작업지시서 담당) | 스타일 생성·수정, 내보내기(초안), 승인 요청 |
| approver | 승인자 (Arbe) | editor 권한 + 승인(ACTIVE_APPROVED), 결재란 서명 |
| viewer | 열람자 | 읽기, 코멘트 |
| vendor (2차) | 공장 | 공장 포털에서 승인 버전만 열람, 공장제안 칸 회신, 변경 확인 서명 |

페르소나: U1 소규모 브랜드 대표(Arbe), U2 디자이너, U3 작업지시서 담당·MD, U4 국내 봉제 실장(종이·PDF로 받음), U5 해외 공장 머천다이저(영문, inch 사용 가능).
## 8. 기능 요구사항 목록 (FR)

v1 FR-01~36을 유지하고 v2 항목을 추가했다. 우선순위: M = MVP, 2 = 2차, 3 = 3차.

| ID | 기능 | 요구 | 우선 |
|---|---|---|---|
| FR-01 | 업로드 | PNG/JPG/WEBP/PDF/SVG, 최대 20 MB [설정값], 여러 장(앞·뒤·디테일) | M |
| FR-02 | 입력 종류 | 일러스트 / 착용 사진 / 플랫레이 / 기존 도식. 신뢰도 기준이 다름 | M |
| FR-03 | 카테고리 인식 | AI가 템플릿 후보 3개 제시, 사용자 확정 | M |
| FR-04 | 기준 인체 | 사이즈 체계(KR/US/JP/EU/브랜드) → 기준 사이즈 → 기준 신체치수 | M |
| FR-05 | AI 치수 추정 | 파라미터별 추정값 + 신뢰도. 상태 공장제안, 노란 배경 | M |
| FR-06 | 파라메트릭 도식 생성 | 생성 버튼 → 템플릿 + 파라미터로 앞·뒤 벡터 SVG | M |
| FR-07 | 실시간 재렌더 | 값 변경 → p95 100 ms 이내 재그림, 되돌리기/다시 실행 50단계 | M |
| FR-08 | 출력 축척 (A4) | P0 MAIN DETAIL 1:20 + P1 앞·뒤 1:10 정축척, 쪽마다 축척 막대(지면 10 mm), PDF 축척 검증 | M |
| FR-09 | POM·재봉선 길이 | 템플릿에서 POM 자동 계산(직선·경로), 도식 상 길이와 추정 봉제 길이 | M |
| FR-10 | 맞붙는 선 검사 | 앞·뒤 옆선·어깨선 길이 일치, 진동↔소매산 차이(이세) 표시 | M |
| FR-11 | 도식 규칙 검사 | DR-01~24 자동 검사, 위반은 STEP 04 신호등에 반영 | M |
| FR-12 | 콜아웃 | 번호 자동(F/B/S/D/I + 2자리), 지시선 교차 금지, ★ 표시 | M |
| FR-13 | 점 드래그 편집 | 캔버스의 핸들을 끌면 연결된 파라미터 값이 바뀜 | 2 |
| FR-14 | 표준 103필드 | 6장. 삭제 불가, 해당없음 처리만 | M |
| FR-15 | 사용자 정의 필드·행·섹션 | 형식 8종, 출력 포함 여부, 브랜드 템플릿 저장 | M |
| FR-16 | 위저드·신호등 | STEP 탭, 단계별 체크리스트, 발송 전 점검 K01~K22 | M |
| FR-17 | 규칙 엔진 | 판매국 규칙 팩 평가, error/warning, 422 차단 | M |
| FR-18 | 봉제 사양·SOP | 부위별 봉제 사양 표, SOP 문자열 자동 생성(KO/EN) | M |
| FR-19 | 버전·승인 | DRAFT → IN_REVIEW → ACTIVE_APPROVED → SUPERSEDED, 스타일당 승인 버전 1개 | M |
| FR-20 | 감사 로그 | 필드 단위 변경 기록 (경로, 이전 값, 새 값, 이유) | M |
| FR-21 | 내보내기 | 벡터 PDF, PNG, 세트(국내 4장/전체/사용자), 용지 A4, 언어 ko/en/ko+en | M |
| FR-22 | i18n | UI 전체 KO/EN, 문서 언어 별도, 누락 번역 점검 | M |
| FR-23 | 코멘트·실측 | ID 기반 코멘트, 실측값 → 차이·OK/NG | M |
| FR-24 | 공유 링크 | 승인 버전 읽기 전용 링크 (만료) | 2 |
| FR-25 | 공장 포털 | vendor 역할, 변경 알림, 확인 서명, 구버전 출력 차단 | 2 |
| FR-26 | 원가 | 자재·공임·운임·Landed cost 계산 | 2 |
| FR-27 | 일러스트레이터 플러그인 | SVG 레이어·ID 규칙 기반 양방향 동기화 | 3 |
| FR-28 | PLM/ERP 연동 | 웹훅·API로 스타일·BOM 전송 | 3 |
## 9. 치수 추정의 정확도 한계 (v1 유지)

> 사진 한 장으로 잰 치수는 근사값이다. 통제된 조건(정해진 자세·촬영·키 입력)의 스마트폰 신체 측정도 허리·엉덩이 둘레 정밀도 오차가 0.5~1.9 cm였다 [S34]. 통제되지 않은 일반 사진으로 키를 추정한 모델은 평균 절대오차 6~7 cm 수준이 보고된다 [S35]. 이 연구들은 사람 몸을 잰 것이고 옷을 잰 것이 아니다. 일러스트(크로키)는 의도적으로 왜곡되어 실제 축척이 없다 [S10].

| 입력 | 축척 근거 | 기대 신뢰도 | UI |
|---|---|---|---|
| 기존 도식 (SVG/PDF) | 아는 치수 1개 | 상 | 값 그대로, 검산 경고 |
| 플랫레이 사진 | 기준 물체(A4 용지, 자, 인쇄 마커) | 상~중 (목표 오차는 프로토타입에서 측정 후 확정) [확인 필요] | 중 이하 노란 칸 |
| 착용 사진 | 인물 키 입력 | 중~하 | 폭·둘레는 하 |
| 일러스트 | 없음, 몸 기준점 대비 상대 위치만 | 하 (비율 제안) | "비율 기반 제안" 배지 |

규칙 (MUST): AI가 채운 값은 `source = 'ai'`, `status = 'factory_proposal'`, `confidence ∈ {high, medium, low}`로 저장한다. 사용자가 값을 수정하거나 "확정"을 누르면 `source = 'user'`가 된다. AI 값은 절대 `confirmed`로 저장하지 않는다.
## 10. UI 콘셉트 (v1 유지 + v2 배치)

- 종이 작업지시서: 미색 바탕, 시트 영역의 옅은 모눈(5 mm), 남색 잉크 선, 상태색은 초록·주황·빨강 세 가지만.
- 표제부와 결재란(담당/검토/승인, 승인 시 원형 도장)은 모든 시트 상단에 같은 위치로 둔다.
- 왼쪽 STEP 탭은 바인더 인덱스 탭 모양으로, 번호를 크게 쓴다.
- 도식 캔버스는 흰 종이 위 검은 선(도식 규칙 DR-04: 색·그림자 금지). 선택·강조는 화면에서만 파란색으로 표시하고 출력에는 나오지 않는다.
- 상태는 색과 글자로 함께 표시한다 (흑백 출력 대비). 손글씨체는 메모 스티커에만, 한 화면 서체 2종 이하.
- 문구 원칙: AI 값에는 항상 "추정"을 붙이고, 남은 일만 짧게 안내한다 ("빈칸 3개를 채우면 발행할 수 있어요").
# 2부. 개발 명세

## 11. 개발자에게 주는 지침 (먼저 읽기)

1. **작업 카드 순서대로 만든다 (26장 T01→T32).** 카드마다 "완료 조건"이 테스트로 적혀 있다. 테스트가 통과하기 전에 다음 카드로 가지 않는다.
2. **단위는 cm 하나.** DB, 상태, 템플릿, 도식 좌표 모두 실제 cm다. mm·px·pt 변환은 렌더러(화면)와 내보내기(지면)의 마지막 단계에서만 한다. 변수 이름에 단위를 붙인다 (`lengthCm`, `paperMm`).
3. **도식은 순수 함수다.** `solve(template, params) → Geometry`, `render(geometry, options) → SVG`. 둘 다 부수효과가 없어야 하고 같은 입력이면 같은 SVG 문자열(골든 테스트)을 낸다. React 컴포넌트 안에서 기하를 계산하지 않는다.
4. **`eval`, `new Function` 금지.** 템플릿 식은 15-4의 화이트리스트 파서로만 계산한다.
5. **하드코딩 금지 목록.** 법규 수치, 허용오차, SPI 범위, GSM 기준, 국가 목록, 용어 번역은 DB 표나 JSON 설정에 둔다. 코드 상수는 축척(MAIN 1:20, P1 1:10, 디테일 축척 후보)과 선 굵기 세트만 허용한다.
6. **문구는 전부 i18n 키.** 컴포넌트에 한국어·영어 문장을 직접 쓰지 않는다. `ko.json`과 `en.json`의 키 집합이 다르면 CI가 실패한다.
7. **[확인 필요] 표시가 붙은 값은 기능으로 굳히지 않는다.** 설정 표의 초기값으로만 넣고 `verified=false`로 시드한다. 사용자 화면에서 "출처 확인 전" 배지를 단다.
8. **AI는 교체 가능하게.** `lib/ai/provider.ts` 인터페이스 뒤에 숨기고, 키가 없으면 목(mock) 공급자가 기본값을 낸다. AI 없이도 MVP 전 기능이 동작해야 한다.
9. **권한은 DB에서.** 모든 표에 `org_id`가 있고 RLS를 켠다. 서버 라우트에서 service role 키는 내보내기·작업 큐에만 쓴다.
10. **모르면 멈추고 묻는다.** 부록 B의 질문에 걸리는 결정은 기본값(각 질문에 적힘)으로 진행하고 코드에 `// DECISION(Qn)` 주석을 남긴다.
## 12. 기술 스택과 폴더 구조

### 12-1. 스택 (저비용)

| 층 | 선택 | 이유 / 비고 |
|---|---|---|
| 프레임워크 | Next.js (App Router) + TypeScript strict | 화면과 API 라우트를 한 저장소에서. Vercel 배포 |
| UI | React, Tailwind CSS, Radix UI 프리미티브 (또는 shadcn/ui) | 접근성 기본 제공 |
| 상태 | zustand + immer (편집기), TanStack Query (서버 데이터) | 되돌리기 스택을 직접 제어 |
| 폼 검증 | zod (스키마를 클라이언트·서버 공용) | 15장 규칙표를 zod로 생성 |
| DB·인증·파일 | Supabase (Postgres, Auth, Storage, RLS) | 무료 단계로 시작 |
| i18n | next-intl | `[locale]` 세그먼트 대신 쿠키 기반 UI 언어 (URL 고정) |
| 도식 | 자체 엔진 `packages/flat-engine` (의존성 없음, TS) | 화면·서버 공용 |
| PDF | pdfkit + svg-to-pdfkit (순수 JS) | Vercel 함수에서 실행. 충실도는 T24 스파이크로 확인 [확인 필요]. 대안: 클라이언트 jsPDF + svg2pdf.js |
| PNG | @resvg/resvg-js | 서버에서 SVG → PNG, 300 dpi |
| 글꼴 | Noto Sans KR (SIL OFL), 출력에 내장 | 화면은 시스템 글꼴 → Pretendard 선택 |
| AI | 비전 LLM API 1종 (공급자 Q4) | 응답은 JSON 스키마 강제 |
| 테스트 | Vitest, Playwright, pgTAP 또는 SQL 테스트 스크립트 | 27장 |
| 배포 | Vercel (Hobby → Pro), Supabase (Free → Pro) | 월 비용 목표는 Q4와 함께 확정 |

### 12-2. 폴더 구조

```text
flat-tool/
├─ app/
│  ├─ (auth)/login/page.tsx
│  ├─ (app)/styles/page.tsx                 # 스타일 보드
│  ├─ (app)/styles/[styleId]/edit/page.tsx  # 메인 편집 화면 (24장)
│  ├─ (app)/styles/[styleId]/preview/page.tsx
│  ├─ (app)/admin/rules/page.tsx            # 규칙 팩·설정 표
│  └─ api/
│     ├─ styles/route.ts                    # GET 목록, POST 생성
│     ├─ styles/[id]/route.ts               # GET, PATCH, DELETE(보관)
│     ├─ styles/[id]/versions/route.ts
│     ├─ versions/[vid]/fields/route.ts     # PUT 일괄 저장
│     ├─ versions/[vid]/flat/route.ts       # POST generate, PATCH params
│     ├─ versions/[vid]/validate/route.ts
│     ├─ versions/[vid]/submit|approve/route.ts
│     ├─ versions/[vid]/exports/route.ts
│     ├─ uploads/sign/route.ts
│     ├─ analyze/route.ts, jobs/[jobId]/route.ts
│     └─ templates/route.ts, rules/route.ts, glossary/route.ts
├─ components/
│  ├─ editor/ (TopBar, LeftNav, CenterPane, RightPanel, ParamRow …)
│  ├─ flat/ (FlatCanvas, FlatLayer, PomOverlay, CalloutLayer, ScaleBar)
│  ├─ techpack/ (StepPanel, FieldRow, BomTable, PomTable, SeamSpecTable …)
│  └─ ui/ (Button, Badge, StatusSelect, NumberInput …)
├─ packages/flat-engine/
│  ├─ src/expr/ (tokenizer.ts, parser.ts, evaluate.ts)
│  ├─ src/solve.ts          # params → points → paths
│  ├─ src/graph.ts          # 의존 그래프, 위상 정렬, dirty 전파
│  ├─ src/mirror.ts, bezier.ts, measure.ts (경로 길이)
│  ├─ src/render-svg.ts     # Geometry → SVG 문자열
│  ├─ src/rules/ (DR-01 … DR-27 검사기)
│  ├─ templates/shirt_basic.json, tshirt_basic.json
│  └─ test/ (golden/*.svg, rules.test.ts, perf.test.ts)
├─ lib/
│  ├─ supabase/ (client.ts, server.ts, admin.ts)
│  ├─ validation/ (schemas.ts, rules-table.ts)
│  ├─ compliance/ (engine.ts, packs/us.json, packs/kr.json)
│  ├─ sop/ (build-sop.ts, templates.ko.json, templates.en.json)
│  ├─ export/ (layout.ts, page-templates/*.ts, pdf.ts, png.ts, fonts/)
│  ├─ ai/ (provider.ts, mock.ts, vision.ts)
│  └─ i18n/ (config.ts, glossary.ts)
├─ messages/ko.json, messages/en.json
├─ supabase/migrations/*.sql, supabase/seed/*.json|sql
├─ e2e/*.spec.ts
└─ docs/PRD_v2.md
```
## 13. TypeScript 타입

### 13-1. 공통

```ts
export type Locale = 'ko' | 'en';
export type DocLocale = 'ko' | 'en' | 'ko+en';
export type I18nText = { ko?: string; en?: string };          // 자유 텍스트는 언어별 저장
export type FieldStatus = 'confirmed' | 'factory_proposal' | 'on_hold' | 'not_applicable';
// UI 라벨: 확정 / 공장제안 / 보류 / 해당없음  ·  Confirmed / Factory proposal / On hold / N/A
export type ValueSource = 'user' | 'ai' | 'template_default' | 'computed' | 'vendor';
export type Confidence = 'high' | 'medium' | 'low';
export type VersionStatus = 'DRAFT' | 'IN_REVIEW' | 'ACTIVE_APPROVED' | 'SUPERSEDED' | 'ARCHIVED';
export type Rag = 'green' | 'amber' | 'red' | 'grey';
export type Severity = 'error' | 'warning' | 'info';
export type Cm = number;   // 실제 치수 cm. 지면 mm는 PaperMm
export type PaperMm = number;
```

### 13-2. 의류 파라미터 모델 (도식 엔진 입력)

```ts
export type ParamKind = 'length' | 'count' | 'angle' | 'choice' | 'toggle' | 'ratio';
// count: 정수(step 1, unit 'ea'; 예 button_count, cuff_pleat_count). toggle: default true/false, 식에서는 1/0. angle: unit 'deg'

export interface ParamDef {
  key: string;                    // 'body_length'
  kind: ParamKind;
  label: { ko: string; en: string };
  help?: { ko: string; en: string };
  unit?: 'cm' | 'deg' | 'ea' | '%';
  default: number | string | boolean;   // 예시 기본값 (기준 사이즈)
  min?: number; max?: number; step?: number;   // 입력 허용 범위 (실제 cm)
  options?: { value: string; label: { ko: string; en: string } }[];  // choice
  group: string;                  // 'body' | 'shoulder' | 'sleeve' | ...
  order: number;                  // 그룹 내 순서 → 행 번호
  pomCode?: string;               // 'A' (POM 문자), 측정선 연결
  calloutId?: string;             // 'F03'
  required: boolean;
  visibleIf?: string;             // 식: 'pocket_enabled == 1'
}

export interface GarmentTemplate {
  id: string;                     // 'shirt_basic'
  version: string;                // '1.0.0' (템플릿 자체 버전)
  category: 'shirt' | 'tshirt' | string;
  label: { ko: string; en: string };
  units: 'cm';
  params: ParamDef[];
  derived: Record<string, string>;            // 'half_chest': 'chest_half / 2'
  points: Record<string, { x: string; y: string }>;  // 식 (오른쪽 반쪽, x ≥ 0)
  views: TemplateView[];
  poms: PomDef[];
  constraints: ConstraintDef[];               // 정합성 경고
}

export interface TemplateView {
  view: 'front' | 'back' | 'detail';
  mirror: 'x' | 'none';                       // x: 오른쪽 반쪽을 CF/CB 기준으로 대칭
  paths: PathDef[];
  closures?: ClosureDef[];
  callouts?: CalloutDef[];
}

// v2.1: 기준(Source of truth) = 템플릿 JSON 스키마 `packages/flat-engine/src/schema.ts`(zod, 아래 조각).
// 이 TS 타입은 z.infer 로 만든다. 부록 D JSON과 타입이 어긋나면 스키마 테스트가 실패해야 한다.
export type LineType = 'outline' | 'seam' | 'topstitch' | 'fold' | 'hidden' | 'center' | 'gather' | 'dart' | 'pleat'
                     | 'guide';                // guide: 화면 편집·오프셋 기준, 출력 안 함 (15-1)
export type Expr = string;                      // 15-4 식. 점 이름, 대칭점 'X\'', 'P(A)+V(1,2)' 허용
export type Seg =
  | ['M', Expr]                 // 점 이름 또는 vec2 식
  | ['L', Expr]
  | ['C', Expr, Expr, Expr]     // cp1, cp2, 끝점 (점 이름 또는 식 'P(HPS)+V(0,drop*0.55)')
  | ['Z'];
export interface PathDef {
  id: string;                     // 'front_body_outline' (뷰 안에서 유일, 뷰 간 같은 id 허용)
  layer: LineType;
  segs?: Seg[];                   // offsetOf 가 없으면 필수
  closed?: boolean;
  fill?: 'white' | 'none';        // DR-04: 흰색 또는 없음만
  mirror?: boolean;               // 뷰 설정(mirror:'x') 덮어쓰기. false = 한쪽만 (포켓 등)
  joinMirror?: boolean;           // 오른쪽 반쪽 + 반전 왼쪽을 이어 닫힌 외곽선 하나로 (시작·끝 |x|<0.01, DR-08)
  offsetOf?: {                    // 상침·립 봉제선 (15-5 ④)
    pathId: string;
    distanceCm: Expr;
    side: 'left' | 'right';       // 기준 경로 진행 방향 기준 왼쪽/오른쪽 (y 아래 좌표계)
    trimTo?: string[];            // 자를 대상 경로 id 목록, 기본 ['silhouette']
  };
  seamId?: string;
  pairWith?: string;              // 맞붙는 봉제선 'back.armhole_seam' (FR-10)
  visibleIf?: Expr;
  opening?: boolean;              // 열린 끝 태그 (DR-06 직선 검사)
}
export interface ClosureDef {
  type: 'button' | 'snap' | 'zipper' | 'hook';
  on?: 'CF' | 'CB' | string;      // 경로 id (on 또는 at 중 하나)
  at?: Expr;                      // v2.1: 점 하나에 단추 1개 (예: 커프스 'CUFF_BTN')
  mirror?: boolean;               // at 단추를 x 반전 위치에도 (양쪽 소매)
  count?: Expr; first?: Expr; last?: Expr;
  diameterCm?: Expr;
  buttonhole?: { orientation: Expr /* 'vertical'|'horizontal' 로 평가되는 식. 예: 'buttonhole_orientation' 파라미터 키 */;
                 side: 'right' | 'left' };
  zipper?: { start: Expr; end: Expr; sliderAt: 'top' | 'bottom'; pull: 'down' | 'up' };
}
export interface CalloutDef { id: string; target: string; text: { ko: string; en: string }; star?: boolean }
export interface PomDef {
  code: string;                   // 'A'
  label: { ko: string; en: string };
  howToMeasure: { ko: string; en: string };
  measure: { type: 'straight'; from: string; to: string; axis?: 'x' | 'y' }
         | { type: 'path'; pathId: string; from?: string; to?: string }
         | { type: 'param'; param: string; factor?: number };   // 예: 가슴 ½ → 'chest_half'
  // from/to 는 점 이름, 대칭점 "UA'"(= (-UA.x, UA.y)), 또는 vec2 식. 템플릿의 모든 ParamDef.pomCode 는 PomDef 1개와 짝이 맞아야 한다 (로드 검사)
  view: 'front' | 'back';
  toleranceCm?: number;           // 기본 허용오차 (설정 표가 우선)
}
export interface ConstraintDef { id: string; expr: string; severity: Severity; message: { ko: string; en: string } }

export type ParamValues = Record<string, number | string | boolean>;

// zod 스키마 조각 (packages/flat-engine/src/schema.ts) — 부록 D JSON 로드 시 parse, 실패 = TEMPLATE_INVALID
// import { z } from 'zod';
// const Expr = z.string().min(1);
// const Seg = z.union([z.tuple([z.literal('M'), Expr]), z.tuple([z.literal('L'), Expr]),
//                      z.tuple([z.literal('C'), Expr, Expr, Expr]), z.tuple([z.literal('Z')])]);
// const LineType = z.enum(['outline','seam','topstitch','fold','hidden','center','gather','dart','pleat','guide']);
// export const PathDefZ = z.object({ id: z.string(), layer: LineType, segs: z.array(Seg).optional(), closed: z.boolean().optional(),
//   fill: z.enum(['white','none']).optional(), mirror: z.boolean().optional(), joinMirror: z.boolean().optional(),
//   offsetOf: z.object({ pathId: z.string(), distanceCm: Expr, side: z.enum(['left','right']), trimTo: z.array(z.string()).optional() }).optional(),
//   seamId: z.string().optional(), pairWith: z.string().optional(), visibleIf: Expr.optional(), opening: z.boolean().optional() })
//   .strict().refine(p => p.segs || p.offsetOf, 'segs or offsetOf required');
// export const PomDefZ = z.object({ code: z.string().regex(/^[A-Z]{1,2}$/), label: I18nZ, howToMeasure: I18nZ, view: z.enum(['front','back']),
//   toleranceCm: z.number().min(0).max(5).optional(), measure: z.discriminatedUnion('type', [
//     z.object({ type: z.literal('straight'), from: Expr, to: Expr, axis: z.enum(['x','y']).optional() }),
//     z.object({ type: z.literal('path'), pathId: z.string(), from: Expr.optional(), to: Expr.optional() }),
//     z.object({ type: z.literal('param'), param: z.string(), factor: z.number().optional() }) ]) }).strict();
// export const TemplateZ = z.object({ id, version, category, label, units: z.literal('cm'), params: z.array(ParamDefZ),
//   derived: z.record(Expr), points: z.record(z.object({ x: Expr, y: Expr })), views: z.array(TemplateViewZ),
//   poms: z.array(PomDefZ), constraints: z.array(ConstraintDefZ) }).strict()
//   .superRefine((t, ctx) => { /* ① front·back 뷰 존재(DR-05) ② pomCode ↔ poms.code 1:1 ③ 모든 식 이름 해석 가능 ④ 순환 없음 */ });

export interface Geometry {                    // solve() 출력, 전부 cm
  points: Record<string, { x: Cm; y: Cm }>;
  views: { view: 'front' | 'back' | 'detail'; paths: SolvedPath[]; bbox: BBox; closures: SolvedClosure[] }[];
  poms: { code: string; valueCm: Cm; line: [Pt, Pt] | Pt[] }[];
  violations: { id: string; severity: Severity; message: { ko: string; en: string } }[];  // 제약 + GEOM_NO_INTERSECTION (15-5)
}
export type Pt = { x: Cm; y: Cm };
export interface BBox { minX: Cm; minY: Cm; maxX: Cm; maxY: Cm }
export interface SolvedPath { id: string; layer: LineType; d: string /* cm 단위 SVG path */; lengthCm: Cm; fill: 'white' | 'none' }
export interface SolvedClosure { type: ClosureDef['type']; items: { x: Cm; y: Cm; r?: Cm; angleDeg?: number }[] }
```

### 13-3. 작업지시서 도메인 (요약)

```ts
export interface FieldValue {
  versionId: string; fieldKey: string;          // 'bom.description_and_ref' (6장 키)
  value: unknown;                               // 필드 타입별 (6장)
  text?: I18nText;
  status: FieldStatus; source: ValueSource; confidence?: Confidence;
  ownerId?: string; dueDate?: string;           // 보류·공장제안이면 필수
  naReason?: string;                            // 해당없음이면 필수
}
export interface Pom { id: string; code: string; label: I18nText; baseValueCm: Cm; tolPlusCm: Cm; tolMinusCm: Cm;
  gradeRules: Record<string, Cm>;               // 사이즈 → Δ
  linkedParam?: string; status: FieldStatus; source: ValueSource }
export interface FiberComponent { genericName: string /* glossary 키: 'cotton' */; percent: number /* 소수 2자리 */;
  trademark?: string; functionalSignificance?: { flag: boolean; reason?: string } }
export interface BomItem { id: string; kind: 'fabric' | 'trim' | 'label' | 'packaging'; name: I18nText; supplier?: string;
  color?: string; placement: string[]; // 콜아웃 ID
  fabric?: { composition: FiberComponent[]; gsm?: number; cuttableWidthCm?: number; yarnCount?: string; construction?: string };
  consumption?: { net: number; gross: number; unit: 'm' | 'yd' | 'ea' | 'kg' }; status: FieldStatus }
export interface SeamSpec { id: string; location: string /* 콜아웃 ID */; isoSeamClass?: number /* 1–8 */;
  isoSeamCode?: string /* 5자리: 클래스 1 + 재료 배치 2 + 바늘 위치 2, 예 '1.01.01' */; isoStitchType?: number /* 301, 401, 504 … */;
  spi?: number; stitchesPerCm?: number; seamAllowanceCm?: number; topstitch?: { widthCm: number; rows: number };
  thread?: string; needle?: string; machineExample?: string; notes?: I18nText; sop?: I18nText /* 자동 */ }
export interface Violation { ruleId: string; fieldPath: string; severity: Severity;
  messageKo: string; messageEn: string; sourceUrl?: string }
```
## 14. 데이터베이스 (Supabase Postgres DDL + RLS)

### 14-1. 설계 원칙
- 통합 보고서의 4대 모듈을 표로 나눈다: ① 스타일 기본·버전, ② 치수·그레이딩(poms, size_charts), ③ 자재(bom_items), ④ 봉제(seam_specs). 도식은 ⑤ flats 모듈로 추가.
- **버전 단위 복제.** 편집은 항상 DRAFT 버전에서 한다. 승인된 버전은 읽기 전용(트리거로 차단). 새 수정은 승인 버전을 복제한 새 DRAFT에서 시작한다.
- 모든 표에 `org_id uuid not null`과 RLS. 헬퍼 `is_member(org_id)`, `has_role(org_id, roles[])`.
- 숫자 치수는 `numeric(7,2)` cm. 섬유 비율은 `numeric(5,2)`.
- 2·3차 대비 컬럼은 미리 만든다: `vendor_ack_*`, `external_ref`(PLM/ERP), `illustrator_sync_*`.

### 14-2. DDL

```sql
-- 0001_core.sql
create extension if not exists pgcrypto;

create table organizations (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  default_ui_locale text not null default 'ko' check (default_ui_locale in ('ko','en')),
  created_at timestamptz not null default now()
);

create table profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  display_name text,
  ui_locale text not null default 'ko' check (ui_locale in ('ko','en')),
  created_at timestamptz not null default now()
);

create type member_role as enum ('owner','editor','approver','viewer','vendor');
create table memberships (
  org_id uuid not null references organizations(id) on delete cascade,
  user_id uuid not null references profiles(id) on delete cascade,
  role member_role not null,
  vendor_id uuid,                                  -- 2차: 공장 포털
  primary key (org_id, user_id)
);

create or replace function is_member(o uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from memberships m where m.org_id = o and m.user_id = auth.uid());
$$;
create or replace function has_role(o uuid, r member_role[]) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from memberships m where m.org_id = o and m.user_id = auth.uid() and m.role = any(r));
$$;

create table styles (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  style_no text not null,
  name jsonb not null default '{}',                -- {ko,en}
  category text not null,                          -- 템플릿 category
  season text,
  target_markets text[] not null default '{}',     -- ISO 3166-1 alpha-2 ('KR','US')
  factory_country text,                            -- ISO alpha-2
  factory_locale text check (factory_locale in ('ko','en')),
  external_ref jsonb,                              -- 3차 PLM/ERP
  archived_at timestamptz,
  created_by uuid references profiles(id),
  created_at timestamptz not null default now(),
  unique (org_id, style_no)
);

create type version_status as enum ('DRAFT','IN_REVIEW','ACTIVE_APPROVED','SUPERSEDED','ARCHIVED');
create table style_versions (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  style_id uuid not null references styles(id) on delete cascade,
  major int not null default 1,                    -- 샘플 단계 변경 시 +1 (21장)
  minor int not null default 0,                    -- 체크포인트·발행 시 +1
  label text generated always as ('v' || major || '.' || minor) stored,
  sample_stage text,                               -- proto, fit, size_set, pp, top
  status version_status not null default 'DRAFT',
  parent_version_id uuid references style_versions(id),
  change_summary jsonb,                            -- {ko,en}
  submitted_at timestamptz, approved_at timestamptz, approved_by uuid references profiles(id),
  vendor_ack_required boolean not null default false,   -- 2차
  created_by uuid references profiles(id),
  created_at timestamptz not null default now(),
  unique (style_id, major, minor)
);
create unique index one_active_per_style on style_versions(style_id) where status = 'ACTIVE_APPROVED';

create table field_definitions (                   -- 시드 103행 + 조직 사용자 정의
  id uuid primary key default gen_random_uuid(),
  org_id uuid references organizations(id),        -- null = 표준
  field_key text not null,                         -- 'brief.brand' (6장 키)
  legacy_id text,                                  -- 'F06-01'
  step int not null check (step between 1 and 16),
  label jsonb not null,                            -- {ko,en}
  data_type text not null,                         -- 6장 타입
  required text not null check (required in ('required','conditional','optional')),
  default_status text not null,
  author_role text,
  validation jsonb,                                -- 19장 규칙 참조
  include_in_export boolean not null default true,
  sort_order int not null,
  note jsonb,                                      -- 작성 메모 {ko, en?} (시드 note, 없으면 null)
  unique nulls not distinct (org_id, field_key)    -- 표준(org_id null) 키도 중복 금지 (PG15+, Supabase 기본)
);

create table field_values (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  field_key text not null,
  value jsonb,
  text_i18n jsonb,                                 -- {ko,en}
  status text not null check (status in ('confirmed','factory_proposal','on_hold','not_applicable')),
  source text not null default 'user' check (source in ('user','ai','template_default','computed','vendor')),
  confidence text check (confidence in ('high','medium','low')),
  owner_id uuid references profiles(id), due_date date, na_reason text,
  updated_by uuid references profiles(id), updated_at timestamptz not null default now(),
  unique (version_id, field_key),
  check (status not in ('on_hold','factory_proposal') or (owner_id is not null and due_date is not null) or source = 'ai'),
  check (status <> 'not_applicable' or na_reason is not null)
);

create table custom_sections (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  step int not null, title jsonb not null, rows jsonb not null default '[]', sort_order int not null default 0
);

create table assets (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  style_id uuid not null references styles(id) on delete cascade,
  kind text not null check (kind in ('design_upload','reference','sample_photo','swatch','artwork','export')),
  input_type text check (input_type in ('illustration','worn_photo','flat_lay','existing_flat')),
  storage_path text not null,                      -- bucket 'assets/{org}/{style}/{uuid}.{ext}'
  mime text not null, bytes int not null, width_px int, height_px int,
  created_by uuid references profiles(id), created_at timestamptz not null default now()
);

-- 0002_flats.sql
create table garment_templates (
  id text primary key,                             -- 'shirt_basic'
  org_id uuid references organizations(id),        -- null = 시스템
  version text not null,
  category text not null,
  definition jsonb not null,                       -- GarmentTemplate (13-2)
  is_active boolean not null default true
);

create table flats (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  template_id text not null references garment_templates(id),
  template_version text not null,
  params jsonb not null,                           -- ParamValues (실제 cm)
  param_meta jsonb not null default '{}',          -- 키별 {status, source, confidence, locked}
  geometry jsonb,                                  -- Geometry 캐시
  svg_front text, svg_back text,                   -- 캐시 (cm 좌표 SVG)
  annotation_pins jsonb not null default '[]',     -- 콜아웃 [{id, x, y, target, text_i18n, star}]
  colorway_mappings jsonb not null default '[]',
  artwork_specs jsonb not null default '[]',
  rule_results jsonb not null default '[]',        -- DR 검사 결과
  illustrator_sync_at timestamptz,                 -- 3차
  updated_at timestamptz not null default now(),
  unique (version_id)
);

-- 0003_measure.sql
create table poms (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  code text not null, label jsonb not null, how_to_measure jsonb,
  base_value_cm numeric(7,2), tol_plus_cm numeric(4,2), tol_minus_cm numeric(4,2),
  grade_rules jsonb not null default '{}',         -- {"S":-2,"L":2}
  linked_param text,                               -- flats.params 키
  status text not null default 'factory_proposal', source text not null default 'computed',
  sort_order int not null default 0,
  unique (version_id, code)
);
create table size_charts (
  id uuid primary key default gen_random_uuid(),
  org_id uuid references organizations(id),
  system text not null,                            -- 'KR_KS_K0051','US_ASTM_D5585','JP_JIS_L4005','EU_EN13402','BRAND'
  label jsonb not null, base_size text not null, sizes text[] not null,
  source_url text, verified boolean not null default false
);
create table size_chart_rows (
  chart_id uuid not null references size_charts(id) on delete cascade,
  size text not null, body jsonb not null,         -- {"height":160,"bust":84,...} cm
  primary key (chart_id, size)
);

-- 0004_bom_seam.sql
create table bom_items (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  kind text not null check (kind in ('fabric','trim','label','packaging')),
  name jsonb not null, supplier text, supplier_ref text, color text,
  placement text[] not null default '{}',
  composition jsonb,                               -- FiberComponent[]
  gsm numeric(6,1), cuttable_width_cm numeric(6,1), yarn_count text, construction text,
  consumption_net numeric(10,3), consumption_gross numeric(10,3), consumption_unit text check (consumption_unit in ('m','yd','ea','kg')),
  loss_pct numeric(5,2), lead_time_days int, unit_price numeric(12,4), currency text,
  status text not null default 'factory_proposal', sort_order int not null default 0
);
create table stitch_types (                        -- ISO 4915 참조 (시드)
  code int primary key,                            -- 101 … 607
  class int not null check (class in (100,200,300,400,500,600)),
  label jsonb not null
);
create table seam_type_presets (                   -- 통합 보고서 7종 → 관리자 편집
  id text primary key,                             -- 'plain','french','flat_felled','bound','lapped','flatlock','bonded'
  org_id uuid references organizations(id),
  label jsonb not null, iso_seam_class int check (iso_seam_class between 1 and 8),
  default_stitch_type int references stitch_types(code),
  notes jsonb, verified boolean not null default false
);
create table seam_specs (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  location_callout text not null, location_label jsonb,
  preset_id text references seam_type_presets(id),
  iso_seam_class int check (iso_seam_class between 1 and 8),
  iso_seam_code text check (iso_seam_code ~ '^[1-8]\.[0-9]{2}\.[0-9]{2}$'),
  stitch_type int references stitch_types(code),
  spi numeric(4,1), stitches_per_cm numeric(4,1),
  seam_allowance_cm numeric(4,2), topstitch_width_cm numeric(4,2), topstitch_rows int,
  thread text, needle text, machine_example text, notes jsonb,
  sop jsonb,                                       -- 자동 생성 {ko,en}
  status text not null default 'factory_proposal', sort_order int not null default 0
);

-- 0005_compliance_workflow.sql
create table org_settings (                        -- [설정값] 모음: SPI 범위, RN 정규식, 용지 순서, AI 상한 …
  org_id uuid primary key references organizations(id) on delete cascade,
  settings jsonb not null default '{}',
  updated_at timestamptz not null default now()
);
create table label_specs (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  market text not null,                            -- 'KR','US'
  fiber_content jsonb not null default '[]',       -- FiberComponent[]
  country_of_origin text,                          -- ISO alpha-2
  origin_qualifier text,                           -- 'made_in','made_in_usa_of_imported', ...
  responsible_type text check (responsible_type in ('rn','company_name')),
  rn text, company_name text,
  label_position text,                             -- 'inside_center_neck','near_center_neck_label','side_seam', ...
  origin_on_front boolean,
  care_codes text[] not null default '{}',
  hts_code text,                                   -- 양말 등
  extra jsonb not null default '{}'
);
create table compliance_rules (
  id text primary key,                             -- 'US-303-16-ORDER'
  org_id uuid references organizations(id),
  market text not null, pack_version text not null,
  severity text not null check (severity in ('error','warning','info')),
  expr jsonb not null,                             -- 19-3 규칙 DSL
  message jsonb not null,                          -- {ko,en}
  source_url text, checked_at date, verified boolean not null default false,
  is_active boolean not null default true
);
create table compliance_results (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  run_at timestamptz not null default now(),
  violations jsonb not null default '[]', pack_versions jsonb not null
);
create table colorways (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  code text not null, name jsonb, standard text, lab_dip jsonb, approval text, sort_order int default 0
);
create table comments (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  target text not null,                            -- 'pom:A', 'callout:F03', 'field:bom.description_and_ref'
  body text not null, author_id uuid references profiles(id), resolved_at timestamptz,
  created_at timestamptz not null default now()
);
create table sample_requests (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  stage text not null, round int not null default 1, decisions jsonb, dates jsonb, cost numeric(12,2), currency text,
  measurements jsonb,                              -- {pom_code: actual_cm}
  verdict text check (verdict in ('approved','approved_with_changes','rejected'))
);
create table checklist_items (                     -- K01~K22 시드
  id text primary key, label jsonb not null, owner_role text, mode text not null check (mode in ('auto','manual')),
  rule jsonb                                       -- auto 판정식 (JSONLogic)
);
create table checks (                              -- STEP 16 신호등 스냅샷
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id) on delete cascade,
  run_at timestamptz not null default now(), per_step jsonb not null, checklist jsonb not null default '{}', -- {K01:'green',…}
  red_count int not null, amber_count int not null
);
create table exports (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  version_id uuid not null references style_versions(id),
  format text not null check (format in ('pdf','png')),
  page_set text not null, doc_locale text not null check (doc_locale in ('ko','en','ko+en')),
  paper text not null, watermark text,             -- 'DRAFT' 또는 null
  status text not null default 'queued' check (status in ('queued','running','done','failed','blocked')),
  storage_path text, error jsonb, created_by uuid references profiles(id), created_at timestamptz not null default now()
);
create table analysis_jobs (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references organizations(id),
  style_id uuid not null references styles(id),
  asset_ids uuid[] not null, template_id text, base_size text,
  status text not null default 'queued' check (status in ('queued','running','done','failed')),
  result jsonb, error jsonb, cost_usd numeric(8,4),
  created_at timestamptz not null default now(), finished_at timestamptz
);
create table tech_pack_audit_logs (                -- 통합 보고서 요구
  id bigint generated always as identity primary key,
  org_id uuid not null references organizations(id),
  style_id uuid not null references styles(id),
  version_id uuid references style_versions(id),
  actor_id uuid references profiles(id),
  action text not null,                            -- 'update','create','delete','approve','export','status_change'
  field_path text,                                 -- 'flats.params.sleeve_length', 'bom_items[<id>].gsm'
  old_value jsonb, new_value jsonb,
  change_reason text,
  created_at timestamptz not null default now()
);
create index on tech_pack_audit_logs (style_id, created_at desc);
create table glossary_terms (                      -- KR↔EN 용어 매트릭스
  key text primary key,                            -- 'construction.topstitch'
  ko text not null, ko_field text,                 -- 현장 용어 (예: 스티치)
  en text not null, ja text, iso_ref text, definition jsonb, data_type text
);
```

### 14-3. RLS 규칙

아래 SQL은 `supabase/migrations/0006_rls_policies.sql`, `0007_functions_triggers.sql`에 그대로 넣는다 (작업 사본: `_v2/sql/`). 14-2 DDL 뒤에 실행한다. 요약:

- 헬퍼 `is_member(org)`, `has_role(org, roles[])`, `version_editable(v)` (security definer, search_path 고정).
- org 소유 표: select = 멤버, insert/update = owner·editor·approver, delete = owner (표별 예외는 SQL 주석).
- 버전 하위 표 9개: 쓰기 = 편집 권한 **그리고** 부모 버전 DRAFT. 트리거 `block_approved_edit()`가 service_role 쓰기까지 막는다.
- `style_versions`: DRAFT가 아닌 행은 상태 전이 함수만 바꾼다 (`block_version_edit`).
- 감사 로그: 사용자는 select만, 쓰기는 트리거 `audit_row_change()` → `audit_put()` (같은 사용자·같은 경로 60초 안 연속 변경은 한 줄로 합침).
- 표준/조직 혼합 표(org_id null = 표준): 표준 행은 모두 읽기, 쓰기는 자기 조직 행만. 전역 표(glossary 등)는 authenticated 읽기 전용.
- Storage: bucket `assets` 경로 첫 세그먼트 = org_id.
- `approve_version()`의 minor 번호 규칙(같은 major 안 최대 minor + 1)은 **DECISION(Q5)** 표시.

```sql
-- 0006_rls_policies.sql  (PRD 14-3) — 모든 표에 RLS. service_role(서버 전용 키)은 RLS를 우회한다.
create extension if not exists pgcrypto;

-- 헬퍼: 부모 버전이 DRAFT 인가 (security definer: style_versions RLS와 무관하게 판정)
create or replace function version_editable(v uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((select status = 'DRAFT' from style_versions where id = v), false);
$$;

-- 1) 조직·사람
alter table organizations enable row level security;
create policy org_sel on organizations for select using (is_member(id));
create policy org_upd on organizations for update using (has_role(id, array['owner']::member_role[]));
-- insert 는 가입 트리거 handle_new_user() (security definer) 만

alter table profiles enable row level security;
create policy prof_sel on profiles for select using (
  id = auth.uid() or exists (select 1 from memberships a join memberships b on a.org_id = b.org_id
                             where a.user_id = auth.uid() and b.user_id = profiles.id));
create policy prof_upd on profiles for update using (id = auth.uid()) with check (id = auth.uid());

alter table memberships enable row level security;
create policy mem_sel on memberships for select using (is_member(org_id));
create policy mem_ins on memberships for insert with check (has_role(org_id, array['owner']::member_role[]));
create policy mem_upd on memberships for update using (has_role(org_id, array['owner']::member_role[]));
create policy mem_del on memberships for delete using (has_role(org_id, array['owner']::member_role[]) and user_id <> auth.uid());

alter table org_settings enable row level security;
create policy set_sel on org_settings for select using (is_member(org_id));
create policy set_ins on org_settings for insert with check (has_role(org_id, array['owner']::member_role[]));
create policy set_upd on org_settings for update using (has_role(org_id, array['owner']::member_role[]));

-- 2) 스타일·버전
alter table styles enable row level security;
create policy sty_sel on styles for select using (is_member(org_id));
create policy sty_ins on styles for insert with check (has_role(org_id, array['owner','editor','approver']::member_role[]));
create policy sty_upd on styles for update using (has_role(org_id, array['owner','editor','approver']::member_role[]));
-- delete 없음: 보관은 archived_at update

alter table style_versions enable row level security;
create policy ver_sel on style_versions for select using (is_member(org_id));
create policy ver_ins on style_versions for insert with check (
  has_role(org_id, array['owner','editor','approver']::member_role[]) and status = 'DRAFT');
create policy ver_upd on style_versions for update
  using (has_role(org_id, array['owner','editor','approver']::member_role[]) and status = 'DRAFT')
  with check (status = 'DRAFT');           -- 상태 전이는 submit_version / approve_version 함수만

-- 3) 버전 하위 표: 읽기 = 구성원, 쓰기 = editor+ 이고 부모 버전이 DRAFT
do $$ declare t text; begin
  foreach t in array array['field_values','custom_sections','flats','poms','bom_items','seam_specs',
                           'label_specs','colorways','sample_requests'] loop
    execute format('alter table %I enable row level security', t);
    execute format('create policy %I on %I for select using (is_member(org_id))', t||'_sel', t);
    execute format('create policy %I on %I for insert with check (has_role(org_id, array[''owner'',''editor'',''approver'']::member_role[]) and version_editable(version_id))', t||'_ins', t);
    execute format('create policy %I on %I for update using (has_role(org_id, array[''owner'',''editor'',''approver'']::member_role[]) and version_editable(version_id))', t||'_upd', t);
    execute format('create policy %I on %I for delete using (has_role(org_id, array[''owner'',''editor'',''approver'']::member_role[]) and version_editable(version_id))', t||'_del', t);
  end loop; end $$;

-- 코멘트: 모든 구성원(viewer 포함)이 어느 상태의 버전에도 작성, 본인 것만 수정·삭제
alter table comments enable row level security;
create policy com_sel on comments for select using (is_member(org_id));
create policy com_ins on comments for insert with check (is_member(org_id) and author_id = auth.uid());
create policy com_upd on comments for update using (author_id = auth.uid());
create policy com_del on comments for delete using (author_id = auth.uid());

-- 검사 결과·내보내기·분석 작업·업로드: 읽기 = 구성원, 생성 = editor+, 상태 갱신은 서버(service_role)
do $$ declare t text; begin
  foreach t in array array['checks','compliance_results','exports','analysis_jobs','assets'] loop
    execute format('alter table %I enable row level security', t);
    execute format('create policy %I on %I for select using (is_member(org_id))', t||'_sel', t);
    execute format('create policy %I on %I for insert with check (has_role(org_id, array[''owner'',''editor'',''approver'']::member_role[]))', t||'_ins', t);
  end loop; end $$;
create policy assets_del on assets for delete using (has_role(org_id, array['owner','editor','approver']::member_role[]));

-- 감사 로그: 읽기만. 쓰기는 audit_row_change() 트리거(security definer)
alter table tech_pack_audit_logs enable row level security;
create policy audit_sel on tech_pack_audit_logs for select using (is_member(org_id));

-- 4) 표준(org_id null) + 조직 사용자 정의가 섞인 표: 읽기 = 표준 또는 내 조직, 쓰기 = 내 조직 owner
do $$ declare t text; begin
  foreach t in array array['field_definitions','garment_templates','size_charts','seam_type_presets','compliance_rules'] loop
    execute format('alter table %I enable row level security', t);
    execute format('create policy %I on %I for select using (org_id is null or is_member(org_id))', t||'_sel', t);
    execute format('create policy %I on %I for insert with check (org_id is not null and has_role(org_id, array[''owner'']::member_role[]))', t||'_ins', t);
    execute format('create policy %I on %I for update using (org_id is not null and has_role(org_id, array[''owner'']::member_role[]))', t||'_upd', t);
    execute format('create policy %I on %I for delete using (org_id is not null and has_role(org_id, array[''owner'']::member_role[]))', t||'_del', t);
  end loop; end $$;

-- 5) org_id 가 없는 전역 참조 표: 로그인 사용자 읽기 전용, 쓰기는 service_role(시드·관리 스크립트)
do $$ declare t text; begin
  foreach t in array array['glossary_terms','stitch_types','checklist_items'] loop
    execute format('alter table %I enable row level security', t);
    execute format('create policy %I on %I for select to authenticated using (true)', t||'_sel', t);
  end loop; end $$;
alter table size_chart_rows enable row level security;
create policy scr_sel on size_chart_rows for select using (
  exists (select 1 from size_charts c where c.id = chart_id and (c.org_id is null or is_member(c.org_id))));

-- 6) Storage: bucket 'assets', 경로 첫 세그먼트 = org_id
create policy assets_obj_sel on storage.objects for select
  using (bucket_id = 'assets' and is_member(((storage.foldername(name))[1])::uuid));
create policy assets_obj_ins on storage.objects for insert
  with check (bucket_id = 'assets' and has_role(((storage.foldername(name))[1])::uuid, array['owner','editor','approver']::member_role[]));
create policy assets_obj_del on storage.objects for delete
  using (bucket_id = 'assets' and has_role(((storage.foldername(name))[1])::uuid, array['owner','editor','approver']::member_role[]));
```

```sql
-- 0007_functions_triggers.sql  (PRD 14-3, 21장)

-- (1) 승인 버전 잠금: 부모 버전이 DRAFT 가 아니면 하위 표 쓰기 거부 (service_role 포함)
create or replace function block_approved_edit() returns trigger
language plpgsql set search_path = public as $$
declare v uuid := coalesce(new.version_id, old.version_id); s version_status;
begin
  if tg_op = 'DELETE' and current_setting('app.cascade_delete', true) = 'on' then return old; end if;
  select status into s from style_versions where id = v;
  if s is distinct from 'DRAFT' then
    raise exception 'VERSION_LOCKED' using errcode = 'P0001', detail = format('version %s is %s', v, s);
  end if;
  return coalesce(new, old);
end $$;

-- style_versions 자체: DRAFT 가 아닌 행은 상태 전이 함수(app.allow_status_change=on)만 바꿀 수 있다
create or replace function block_version_edit() returns trigger
language plpgsql set search_path = public as $$
begin
  if old.status <> 'DRAFT' and current_setting('app.allow_status_change', true) is distinct from 'on' then
    raise exception 'VERSION_LOCKED' using errcode = 'P0001', detail = format('version %s is %s', old.id, old.status);
  end if;
  if new.status <> old.status and current_setting('app.allow_status_change', true) is distinct from 'on' then
    raise exception 'STATUS_CHANGE_VIA_FUNCTION_ONLY' using errcode = 'P0001';
  end if;
  return new;
end $$;
create trigger trg_block_version_edit before update on style_versions for each row execute function block_version_edit();

-- (2) 감사 로그: 바뀐 열마다 한 줄. 같은 사용자·같은 경로 60초 안 연속 변경은 한 줄로 합침(처음 old, 마지막 new)
create or replace function audit_row_change() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  o jsonb := case when tg_op <> 'INSERT' then to_jsonb(old) end;
  n jsonb := case when tg_op <> 'DELETE' then to_jsonb(new) end;
  r jsonb := coalesce(n, o);
  v uuid := (r->>'version_id')::uuid;
  sid uuid; base text; k text; pk text; path text; ov jsonb; nv jsonb;
  actor uuid := auth.uid(); reason text := nullif(current_setting('app.change_reason', true), '');
  act text := lower(tg_op); hit bigint;
begin
  select style_id into sid from style_versions where id = v;
  base := case tg_table_name
            when 'field_values' then 'fields.' || (r->>'field_key')
            when 'flats' then 'flats'
            when 'poms' then 'poms[' || (r->>'code') || ']'
            else tg_table_name || '[' || (r->>'id') || ']' end;
  for k in select jsonb_object_keys(coalesce(n, o)) loop
    continue when k in ('id','org_id','version_id','updated_at','updated_by','geometry','svg_front','svg_back','rule_results');
    ov := o->k; nv := n->k;
    continue when tg_op = 'UPDATE' and ov is not distinct from nv;
    if k = 'params' and tg_table_name = 'flats' then          -- 파라미터는 키 단위
      for pk in select jsonb_object_keys(coalesce(nv,'{}'::jsonb) || coalesce(ov,'{}'::jsonb)) loop
        continue when (ov->pk) is not distinct from (nv->pk);
        perform audit_put(r, sid, v, actor, act, 'flats.params.' || pk, ov->pk, nv->pk, reason);
      end loop;
      continue;
    end if;
    path := case when tg_table_name = 'field_values' and k = 'value' then base else base || '.' || k end;
    perform audit_put(r, sid, v, actor, act, path, ov, nv, reason);
  end loop;
  return null;
end $$;

create or replace function audit_put(r jsonb, sid uuid, v uuid, actor uuid, act text, path text, ov jsonb, nv jsonb, reason text)
returns void language plpgsql security definer set search_path = public as $$
declare hit bigint;
begin
  if act = 'update' then
    select id into hit from tech_pack_audit_logs
     where version_id = v and field_path = path and actor_id is not distinct from actor and action = 'update'
       and created_at > now() - interval '60 seconds' order by id desc limit 1;
    if hit is not null then
      update tech_pack_audit_logs set new_value = nv, change_reason = coalesce(reason, change_reason) where id = hit;
      return;
    end if;
  end if;
  insert into tech_pack_audit_logs (org_id, style_id, version_id, actor_id, action, field_path, old_value, new_value, change_reason)
  values ((r->>'org_id')::uuid, sid, v, actor, act, path, ov, nv, reason);
end $$;

do $$ declare t text; begin
  foreach t in array array['field_values','custom_sections','flats','poms','bom_items','seam_specs','label_specs','colorways','sample_requests'] loop
    execute format('create trigger trg_block before insert or update or delete on %I for each row execute function block_approved_edit()', t);
    execute format('create trigger trg_audit after insert or update or delete on %I for each row execute function audit_row_change()', t);
  end loop; end $$;

-- (3) 상태 전이: 검토 요청 / 승인 (한 트랜잭션, 실패 시 예외 → API 422/403/409)
create or replace function submit_version(v uuid) returns version_status
language plpgsql security definer set search_path = public as $$
declare sv style_versions; red int;
begin
  select * into sv from style_versions where id = v for update;
  if sv.id is null or not has_role(sv.org_id, array['owner','editor','approver']::member_role[]) then raise exception 'FORBIDDEN' using errcode='42501'; end if;
  if sv.status <> 'DRAFT' then raise exception 'INVALID_STATE' using errcode='P0001'; end if;
  select red_count into red from checks where version_id = v order by run_at desc limit 1;
  if red is null or red > 0 then raise exception 'RED_NOT_ZERO' using errcode='P0001', detail = coalesce(red::text,'no check run'); end if;
  perform set_config('app.allow_status_change','on', true);
  update style_versions set status = 'IN_REVIEW', submitted_at = now() where id = v;
  perform set_config('app.allow_status_change','off', true);
  insert into tech_pack_audit_logs (org_id, style_id, version_id, actor_id, action, field_path, old_value, new_value)
  values (sv.org_id, sv.style_id, v, auth.uid(), 'status_change', 'style_versions.status', to_jsonb('DRAFT'::text), to_jsonb('IN_REVIEW'::text));
  return 'IN_REVIEW';
end $$;

create or replace function approve_version(v uuid, signature_name text) returns text
language plpgsql security definer set search_path = public as $$
declare sv style_versions; red int; errs int; prev uuid; new_minor int;
begin
  select * into sv from style_versions where id = v for update;
  if sv.id is null or not has_role(sv.org_id, array['owner','approver']::member_role[]) then raise exception 'FORBIDDEN' using errcode='42501'; end if;
  if sv.status <> 'IN_REVIEW' then raise exception 'INVALID_STATE' using errcode='P0001'; end if;
  if coalesce(trim(signature_name),'') = '' then raise exception 'SIGNATURE_REQUIRED' using errcode='P0001'; end if;
  -- ① 빨강 0 (최신 checks)
  select red_count into red from checks where version_id = v order by run_at desc limit 1;
  if red is null or red > 0 then raise exception 'RED_NOT_ZERO' using errcode='P0001'; end if;
  -- ② 규칙 엔진 error 0 (최신 compliance_results)
  select count(*) into errs from (select violations from compliance_results where version_id = v order by run_at desc limit 1) c,
         jsonb_array_elements(c.violations) x where x->>'severity' = 'error';
  if not exists (select 1 from compliance_results where version_id = v) then raise exception 'COMPLIANCE_NOT_RUN' using errcode='P0001'; end if;
  if errs > 0 then raise exception 'COMPLIANCE_VIOLATION' using errcode='P0001', detail = errs::text; end if;
  perform set_config('app.allow_status_change','on', true);
  -- ③ 기존 ACTIVE_APPROVED → SUPERSEDED
  update style_versions set status = 'SUPERSEDED' where style_id = sv.style_id and status = 'ACTIVE_APPROVED' returning id into prev;
  -- ④ 대상 → ACTIVE_APPROVED, minor 확정: 같은 major 의 다른 버전 최대 minor + 1 (v1.0 초안 → v1.1)  // DECISION(Q5)
  select coalesce(max(minor), 0) + 1 into new_minor from style_versions where style_id = sv.style_id and major = sv.major and id <> v;
  update style_versions set status = 'ACTIVE_APPROVED', minor = greatest(new_minor, sv.minor), approved_at = now(), approved_by = auth.uid() where id = v;
  perform set_config('app.allow_status_change','off', true);
  -- ⑤ 감사 로그
  insert into tech_pack_audit_logs (org_id, style_id, version_id, actor_id, action, field_path, old_value, new_value, change_reason)
  values (sv.org_id, sv.style_id, v, auth.uid(), 'approve', 'style_versions.status', to_jsonb('IN_REVIEW'::text), to_jsonb('ACTIVE_APPROVED'::text), 'signed: ' || signature_name);
  if prev is not null then
    insert into tech_pack_audit_logs (org_id, style_id, version_id, actor_id, action, field_path, old_value, new_value)
    values (sv.org_id, sv.style_id, prev, auth.uid(), 'status_change', 'style_versions.status', to_jsonb('ACTIVE_APPROVED'::text), to_jsonb('SUPERSEDED'::text));
  end if;
  return (select label from style_versions where id = v);
end $$;

-- (4) 가입 시 프로필·조직·owner 멤버십 생성 (T02)
create or replace function handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
declare o uuid;
begin
  insert into profiles (id, display_name) values (new.id, split_part(coalesce(new.email,''),'@',1));
  insert into organizations (name) values (coalesce(new.email,'org')) returning id into o;
  insert into memberships (org_id, user_id, role) values (o, new.id, 'owner');
  return new;
end $$;
create trigger on_auth_user_created after insert on auth.users for each row execute function handle_new_user();

-- 권한: 함수는 로그인 사용자만, 표는 Supabase 기본 grant + RLS
revoke all on function submit_version(uuid), approve_version(uuid, text), audit_put(jsonb,uuid,uuid,uuid,text,text,jsonb,jsonb,text) from public;
grant execute on function submit_version(uuid), approve_version(uuid, text) to authenticated;
grant usage on schema public to anon, authenticated, service_role;
grant select, insert, update, delete on all tables in schema public to authenticated, service_role;
grant usage, select on all sequences in schema public to authenticated, service_role;
grant select, insert, delete on storage.objects to authenticated;
```

- 트리거 `audit_row_change()`를 버전 하위 표에 걸어 변경 열마다 `tech_pack_audit_logs`에 한 줄씩 남긴다. `change_reason`은 요청 헤더 `x-change-reason`을 `set_config('app.change_reason', …, true)`로 넘겨 받는다.
- 트리거 `block_approved_edit()`: 부모 버전이 DRAFT가 아니면 예외 `VERSION_LOCKED`.
- 함수 `approve_version(v)`: ① 빨강 0 확인(`checks` 최신), ② 규칙 엔진 error 0 확인, ③ 같은 스타일의 기존 ACTIVE_APPROVED → SUPERSEDED, ④ 대상 → ACTIVE_APPROVED, minor +1 확정, ⑤ 감사 로그. 한 트랜잭션.

**검증.** 로컬 PostgreSQL 17.5에 Supabase 흉내 스키마(`_v2/sql/0000_supabase_shim_TEST_ONLY.sql`: `auth.uid()`, anon/authenticated/service_role, `storage.objects`)를 깔고 0001~0007을 실행, `_v2/sql/test_rls.py` 30건(타 조직 읽기 차단, 역할별 쓰기, 승인 후 잠금, 감사 로그 합침, 승인 전이 등) 30/30 통과. 실제 Supabase 프로젝트에서는 T03/T04에서 다시 돌린다.

## 15. 도식 엔진과 축척 (R15, R19, R20)

### 15-1. 개념
- **템플릿 = 파라미터 집합 + 제약 기하.** 템플릿 JSON(13-2 `GarmentTemplate`)은 ① 오른쪽 목록에 뜰 파라미터, ② 파라미터에서 계산되는 파생값, ③ 점 좌표식, ④ 점을 잇는 경로(직선·3차 베지어), ⑤ 여밈·콜아웃·POM 정의, ⑥ 정합성 제약을 담는다.
- **좌표계.** 단위 cm. 원점 = CF(앞 중심선)과 HPS 높이의 교점. x는 착용자 왼쪽(화면 오른쪽)으로 +, y는 아래로 +. 점은 **오른쪽 반쪽(x ≥ 0)만 정의**하고 대칭(x → −x)으로 왼쪽을 만든다.
- **대칭 결합.** `joinMirror: true` 경로는 오른쪽 반쪽 + 반전된 왼쪽 반쪽을 이어 닫힌 외곽선 하나로 만든다. 그래서 시작·끝점이 x = 0 위에 있어야 한다 (DR-08 검사). `mirror: false`는 한쪽에만 있는 요소(가슴 포켓, 앞단 겹침 쪽 밴드 끝)다.
- **채움과 겹침.** 흰색 채움 + 그리기 순서로 가려진 선을 숨긴다 (칼라가 목 봉제선 위에 온다). 그리기 순서 = `paths` 배열 순서.
- **보조선(guide).** `layer: "guide"`는 화면 편집용·오프셋 기준이며 출력하지 않는다.

### 15-2. 축척 처리 (R15, 2026-10-28 결정: MAIN 1:20 + P1 1:10, A4 전용)

| 구분 | 규칙 |
|---|---|
| 저장·입력 | 모든 값은 실제 cm. 축척을 곱한 값은 저장하지 않는다 |
| 지면 변환 | `paperMm = realCm × 10 / D`, D = 축척 분모. P0 MAIN DETAIL D = 20 (실제 1 cm = 지면 0.5 mm), P1 D = 10 (실제 1 cm = 지면 1 mm). PDF pt = mm × 72 / 25.4 |
| 화면 | 화면 확대·축소는 지면과 무관. "100 %" = P1(1:10) 인쇄 지면 크기 (96 dpi 기준 1 mm = 3.7795 px). 맞춤 보기, 25~800 % |
| 선 굵기 | 축척을 곱하지 않는 고정 인쇄 굵기 (15-3). 화면은 `vector-effect: non-scaling-stroke` |
| 짧은 간격 | 상침 간격 같은 작은 거리는 지면에서 `max(realCm × 10 / D, 0.6 mm)`로 그린다. 그려진 간격이 실제와 다르면 해당 콜아웃에 실제값을 글자로 적는다 (예: "끝 상침 0.15 cm") |
| 표기 | MAIN DETAIL: "SCALE 1:20" + 막대(실제 0~20 cm, 지면 10 mm). P1: "SCALE 1:10" + 막대(실제 0~10 cm, 1 cm 눈금, 지면 10 mm). 화면에는 "인쇄 시 1:10" 배지와 막대 |
| 디테일 뷰 | 디테일 확대 뷰는 1:2 또는 1:1 등 뷰마다 자기 축척을 따로 적는다 |
| 축척 증명 | 내보낸 PDF에서 MAIN 막대 = 28.346 pt ± 0.1 (실제 20 cm × 10 / 20 = 10 mm), P1 막대 = 28.346 pt ± 0.1 (실제 10 cm = 10 mm), P1 POM A 측정선 = A × 1 mm × 72 / 25.4 pt ± 0.5 (22-5, 27장 자동 테스트) |

**용지 배치 엔진 (22-3과 공용).** 뷰별 경계 상자(cm) × 10 / D = 지면 mm. 셔츠 기본값(Techpackz Oxford M, 소매 45°) 한 뷰 137.5 × 79.0 cm, 티셔츠 88.1 × 72.0 cm (v2.0 값 87 × 75 cm는 소매가 거꾸로 넓어지는 잘못된 형상의 값. `PRD_v2.1_수정안_A4_1to10.md`의 87.04 × 75.22 cm 계산과 다르면 **이 PRD 본문이 기준**).
- **P0 MAIN DETAIL (1:20, 품목 공통)**: DETAIL 칸 152 × 117 mm에 앞·뒤를 나란히(간격 6 mm) 넣는다. 필요 폭 = 2 × W × 0.5 + 6 ≤ 152, 높이 H × 0.5 + 콜아웃·라벨 ≤ 117. 셔츠 143.5 mm, 티셔츠 94.1 mm → 둘 다 들어감. **들어가지 않으면 축척을 바꾸지 않고 오류 `MAIN_DETAIL_OVERFLOW`(error)**를 내고 MAIN 내보내기를 막는다 (가장 큰 뷰 폭·필요 폭을 메시지에 표시).
- **P1 (1:10 정축척)**: 22-3 순서 ①~⑤로 A4 안에서 배치를 고른다 (셔츠 = A4 세로 위아래, 티셔츠 = A4 가로 나란히). 축척은 바꾸지 않고 마지막은 쪽 분할.

### 15-3. 선 위계 (모든 선은 의미 있는 레이어를 가진다)

| layer | 의미 | 인쇄 굵기 | 화면 px (100 %) | 선 모양 | 근거 |
|---|---|---|---|---|---|
| outline | 외곽(실루엣)·부품 외곽 | 0.53 mm | 2.0 | 실선 | [TIP p.1] 1, [TIP p.3] 8 |
| seam | 봉제선(어깨·진동·요크·커프스 이음) | 0.32 mm | 1.2 | 실선 | [TIP p.1] 1 "seam line = solid" |
| topstitch | 상침·스티치 | 0.21 mm | 0.8 | 파선 1.2 mm / 간격 0.8 mm | [TIP p.1] 1 "stitch = dashed" |
| fold / pleat | 접힘·주름 | 0.21 mm | 0.8 | 일점쇄선 3 / 1 / 0.5 / 1 mm | [TIP p.1] 1 |
| hidden | 안쪽·가려진 구조 (선택 표시) | 0.21 mm | 0.8 | 점선 0.4 / 0.6 mm | [내부 기준] |
| dart | 다트 | 0.32 mm | 1.2 | 실선, 끝점 뾰족 | [TIP p.1] 1 |
| gather | 개더 표시 | 0.15 mm | 0.5 | 짧은 실선 | [TIP p.3] 8 |
| center | CF/CB 기준선 (편집용) | 0.15 mm | 0.5 | 장일점쇄선, 기본 출력 안 함 | [TIP p.2] 5 |
| guide | 오프셋·측정 기준 | — | 0.5 파랑 | 화면 전용 | — |

outline : seam 굵기 비율은 1.5~2.0 (기본 1.66). 허용 굵기 외의 값은 렌더러가 거부한다 (DR-03).

### 15-4. 식(Expression) 문법 — 화이트리스트 파서

```text
expr     := or
or       := and ('||' and)*
and      := cmp ('&&' cmp)*
cmp      := add (('=='|'!='|'<'|'<='|'>'|'>=') add)?
add      := mul (('+'|'-') mul)*
mul      := unary (('*'|'/') unary)*
unary    := '-' unary | pow
pow      := atom ('^' unary)?
atom     := NUMBER | STRING('...') | IDENT | PT_MIRROR | (IDENT|PT_MIRROR) '.' ('x'|'y') | call | '(' expr ')'
PT_MIRROR:= 점이름 "'"          // 대칭점: UA' = (−UA.x, UA.y). 점 이름에만 허용, 파라미터·파생값에는 오류
call     := FUNC '(' args ')'
FUNC     := sin cos tan (인자 도) | atan2(y,x) (결과 도) | sqrt abs min max clamp round | if(cond,a,b)
          | P(점) V(x,y) dist(점,점) xAtY('경로id', y) yAtX('경로id', x) len('경로id')
IDENT    := 파라미터 키 | 파생값 키 | 점 이름
```
- 값 타입: number, string, vec2. `P(A)+V(1,2)`처럼 벡터 덧셈·뺄셈, 스칼라 곱 허용.
- 템플릿을 불러올 때 모든 식을 AST로 한 번만 컴파일하고, 모르는 이름·순환 참조는 로드 오류로 막는다 (오류 코드 `TEMPLATE_INVALID`, 경로와 식 표시).
- choice 파라미터는 문자열 비교(`hem_shape == 'curved'`), toggle은 1/0.
- 대칭점 `X'`는 POM `from/to`, 경로 세그먼트, 식 어디서나 쓸 수 있다. 토크나이저는 `'`가 대문자로 시작하는 점 이름 바로 뒤에 붙으면 PT_MIRROR, 그 밖의 `'`는 문자열 시작으로 읽는다.

### 15-5. 풀이 순서와 의존 그래프
1. 노드 = 파라미터, 파생값, 점, 경로, 여밈, POM, 제약. 간선 = 식에서 참조한 이름 (xAtY 같은 경로 참조 포함).
2. 위상 정렬 후 순서대로 계산. 순환이 있으면 템플릿 로드 실패.
3. 값 하나가 바뀌면 그 노드의 하류만 dirty로 표시해 다시 계산한다 (예: `cuff_height` → CUFF_O, CUFF_O2, CUFF_I2 → silhouette, cuff_seam → POM H). 바뀐 경로만 React에서 다시 그린다 (경로 id를 key로, d 문자열로 memo).
4. **오프셋 경로**(상침, 립 봉제선): 기준 경로를 샘플링(곡선 길이 0.2 cm 간격)해 법선 방향으로 `distanceCm`만큼 민다. `side`는 경로 진행 방향 기준 왼쪽/오른쪽(y 아래 좌표계). 양 끝을 접선 방향으로 2 cm 늘린 뒤 `trimTo`(기본: silhouette) 경로와의 교점에서 자른다. 단, 대칭축(x = 0) 위의 끝은 늘리지 않는다.
5. **경로 길이**: 3차 베지어는 적응형 분할(허용오차 0.01 cm)로 잰다. POM `type: path`와 맞붙는 선 길이 비교(FR-10)에 쓴다.
6. 유효하지 않은 입력(빈칸, 범위 밖, 숫자 아님)은 상태에 저장하되 풀이에는 마지막 유효값을 쓴다. 캔버스는 마지막 정상 도식을 유지하고 빨간 띠로 알린다.
7. **교점 실패는 예외가 아니다.** `xAtY`/`yAtX`가 교점을 못 찾으면 풀이를 멈추지 않고 경로의 가까운 끝점 좌표로 대체한 뒤 `Geometry.violations`에 `{id:'GEOM_NO_INTERSECTION', severity:'error', message:{ko:"xAtY('armhole_seam', 3.20): 교점 없음", en:…}}`를 넣는다. error이므로 STEP 04는 빨강, 생성 버튼은 INVALID와 같게 처리한다. 교점이 생길 범위는 템플릿 제약으로 미리 알린다 (예: 셔츠 C6 `yoke_y > SP.y + 1 && yoke_y < UA.y`, C9 앞 요크). 퍼즈 기준 "예외 0"은 이 규칙을 전제로 한다.

### 15-6. 실시간 갱신·되돌리기 (R20)
- 입력 → zustand `setParam(key, value)` → 동기 풀이 → 렌더. 디바운스 없음(숫자 입력 키 입력마다). 서버 저장만 800 ms 디바운스 PATCH.
- 성능 목표: 입력 이벤트부터 화면 반영까지 **p95 ≤ 100 ms**, 템플릿 점 300개·경로 80개 기준, 일반 노트북(4코어) Chrome. 풀이 자체는 p95 ≤ 10 ms 목표. 측정: `performance.mark('param-input')` → `requestAnimationFrame` 이후 `performance.measure`.
- 되돌리기: 명령 스택 `{key, before, after, at}` 50단계. 같은 키를 500 ms 안에 연속 수정하면 한 단계로 합친다. Ctrl/Cmd+Z, Ctrl/Cmd+Shift+Z, 버튼. 템플릿 변경도 한 단계(파라미터 전체 스냅숏).
- 양방향 연결: 행 포커스 → 캔버스 측정선 강조(파랑, 화면 전용). 캔버스 요소 클릭 → 해당 행으로 스크롤·포커스. 2차: 핸들 드래그 → 연결 파라미터 역산(직선 POM만, 0.1 cm 단위로 반올림).

### 15-7. 템플릿 예시 (발췌, 전문은 부록 D)
값은 모두 **예시 기본값**이다. 제품 요구 치수가 아니며 사용자가 고친다. v2.1 셔츠 기본값은 공개 테크팩 예시(Techpackz Classic Oxford Shirt, size M)의 POM 값을 옮겼다 (출처 부록 C S59~S68). 출처가 없는 값(어깨 처짐 4.5, 칼라 각도, 단추 위치 등)은 형상 확인용 가상값이다.

v2.0 도식의 형태 오류와 고친 방법:

| 문제 (v2.0) | 원인 | v2.1 수정 | 근거 |
|---|---|---|---|
| 소매가 커프스 쪽으로 넓어짐 | 소매 각도 20°에서 겨드랑 쪽 도식 폭이 커프스 폭보다 좁음 (소매 안쪽선이 UA가 아닌 커프스 안쪽점으로만 결정) | 최소 각도 `a_min = arm_theta + asin(cuff_width / arm_len)`을 계산하고 `a = max(sleeve_angle, a_min)`. 소매 폭이 겨드랑→커프스로 줄어든다 (DR-26) | 표준 플랫·테크팩 예시 모두 소매가 커프스 쪽으로 좁아짐 (부록 C S59~S68) |
| 뒷목선 위치 | 뒤 칼라 윗선이 HPS선 위 `−stand_height`에 고정, 뒷목 파임(back_neck_drop)과 무관 | 뒤 칼라 CB 윗점 `TOP_C.y = back_neck_drop − stand_height`, 뒤 칼라 아랫선 `back_top_y + collar_back_width`. 칼라 폭이 밴드를 덮어야 함(C3) | ATDC 셔츠 스펙: 뒤 칼라 높이 @CB 1¾", 밴드 1⅛" (부록 C S59~S68) |
| 요크가 너무 짧음 | `yoke_depth`를 HPS선 기준 6 cm로 둬 진동선과 SP 아래 약 4.5 cm에서 만남. 앞 요크선 없음 | `yoke_depth` 기준을 **CB 목 봉제선**으로 바꾸고 기본 8.9 cm(3½"), `yoke_y = back_neck_drop + yoke_depth`. 앞판에 앞 요크선(어깨선에서 `front_yoke_depth` 3.2 cm 평행) 추가 | ATDC 3½" @CB, 앞 요크 1¼"; Orvis 측정법 #37·#38; Cesario 3~4.5" (부록 C S59~S68) |
| 진동 깊이를 y값으로 직접 입력 | 측정 불가능한 내부값 | POM "진동 직선(Armhole straight)" `armhole_straight`(SP→UA 직선 거리)를 입력, `UA.y = SP.y + sqrt(armhole_straight² − arm_dx²)` | Techpackz 예시 POM "Armhole straight" |

셔츠 핵심 식 (v2.1):

| 점 | x | y | 의미 |
|---|---|---|---|
| HPS | neck_width/2 | 0 | 옆목점 |
| CFN | 0 | front_neck_drop | 앞목점 (CF 위) |
| SP | shoulder_width/2 | shoulder_drop | 어깨점 |
| UA | chest_half/2 | SP.y + arm_dy, `arm_dy = sqrt(armhole_straight² − arm_dx²)`, `arm_dx = chest_half/2 − shoulder_width/2` | 진동 밑점 |
| HEM_S | hem_half/2 | body_length − hem_curve_rise (라운드일 때) | 옆선 밑단 |
| CUFF_O | SP.x + sin(a)·(sleeve_length − cuff_height) | SP.y + cos(a)·(…) | 소매 바깥선 끝. `a = max(sleeve_angle, a_min)`, `a_min = atan2(arm_dx, arm_dy) + asin(cuff_width/arm_len)` (식에서는 atan2로 표현) |
| CUFF_I | CUFF_O.x − cos(a)·cuff_width | CUFF_O.y + sin(a)·cuff_width | 소매 안쪽선 끝 |
| CUFF_O2 / I2 | CUFF_O / I + (sin a, cos a)·cuff_height | | 커프스 끝 (직선, DR-06) |
| STAND_CF | 0 | front_neck_drop − stand_height | 칼라가 만나는 점 = CF (DR-09) |
| COL_PT | sin(collar_angle)·collar_point | STAND_CF.y + cos(collar_angle)·collar_point | 칼라 포인트 |
| TOP_C | 0 | back_neck_drop − stand_height | 뒤 칼라 CB 윗점 (뒷목 기준) |
| BCOL_BOT_C | 0 | TOP_C.y + collar_back_width | 뒤 칼라 CB 아랫점 |
| YOKE_C / YOKE_S | 0 / xAtY('armhole_seam', yoke_y) | yoke_y = back_neck_drop + yoke_depth | 뒤 요크선 (CB 목 봉제선 기준) |
| FY_N / FY_A | xAtY('neck_seam', front_yoke_depth) / xAtY('armhole_seam', SP.y + front_yoke_depth) | front_yoke_depth / SP.y + front_yoke_depth | 앞 요크선 (어깨선과 평행) |

- 앞목 곡선: `C cp1 = CFN + (neck_width/2 × 0.55, 0)`, `cp2 = HPS + (0, front_neck_drop × 0.55)` → CF에서 접선이 수평이라 대칭 결합 시 꺾임이 없다 (DR-08).
- 진동 곡선: `cp1 = SP + (−arm_scoop × 0.5, (UA.y − SP.y) × 0.5)`, `cp2 = UA + (−(UA.x − SP.x + arm_scoop) × 0.6, 0)`, `arm_scoop = clamp((chest_half/2 − shoulder_width/2) × 0.4, 0.5, 3)`.
- 단추: CF(x = 0) 위에 `first`부터 `last`까지 `count`개 등간격. 밴드 단추는 밴드 높이 가운데. 뒤 뷰 소매에 커프스 주름(`cuff_pleat_count`)과 커프스 단추(`at: CUFF_BTN`, 커프스 바깥 끝과 트임 사이 가운데·커프스 높이 가운데, 양쪽) 표시.
- 제약: C2 `CUFF_I.x > UA.x` (error), C3 `collar_back_width > stand_height` (warning), C6 `yoke_y > SP.y + 1 && yoke_y < UA.y` (error), C7 `armhole_straight > arm_dx + 1` (error), C8 `bicep_width > cuff_width` (warning), C9 앞 요크가 목둘레·진동선과 만남 (error), C10 `sleeve_angle >= a_min` (info: 각도 자동 상향 알림).
- 모든 POM 문자(A~T)에 `measure`가 있고, 엔진은 같은 식으로 도식에서 값을 다시 재서 입력값과 비교할 수 있다 (refsolver `poms()`).

티셔츠: 같은 골격(armhole_straight, a_min = atan2(arm_dx, arm_dy) + asin(sleeve_opening_half/arm_len))에 소매 각도 기본 60°, 넥 립 = 앞목 곡선을 `neck_rib`만큼 몸판 쪽으로 오프셋, 밑단·소매단 = 접어박기 폭과 커버스티치 간격 두 줄. 기본값은 Techpackz T-shirt 측정 가이드 M 값 (부록 C S59~S68).

경계 상자(기본값): 셔츠 137.5 × 79.0 cm, 티셔츠 88.1 × 72.0 cm (15-2 배치 문제 참조).

**참조 구현으로 검증.** 위 템플릿 JSON을 파이썬 참조 풀이기(`_v2/refsolver.py`)로 그려 형상이 맞는지 확인했다 (아래 그림, 축소 표시). 두 번째 줄은 커프스 높이 6.5 → 4 cm, 칼라 포인트 7.5 → 5.5 cm, 포켓 끔으로 값만 바꾼 결과다. 템플릿별 무작위 값 100세트 퍼즈: 예외 0, NaN 0 (교점 실패는 15-5 ⑦대로 제약 오류로 보고). 최종 엔진은 TypeScript로 새로 쓴다 (T08~T12).

![참조 구현 출력 v2.1: 셔츠 기본값, 셔츠 값 수정, 티셔츠 기본값 (예시값)](PRD_v2.1_flat_proof.png)
## 16. 도식 규칙 DR-01~DR-27 (도식화 팁 PDF 분석 → 개발 규칙. DR-25는 `PRD_v2.1_수정안_A4_1to10.md`에서 예약)

### 16-1. 팁 PDF 분석 요약
첨부 PDF "TIPS: The Correct Flat Drawing"(A4 가로 3쪽, 영문, 옳은 예·틀린 예 비교 그림)은 읽을 수 있었다. 8개 팁을 모두 뽑아 아래 규칙으로 바꿨다.

| 팁 | 쪽 | 내용 (요약) | 규칙 |
|---|---|---|---|
| 1. Include all details | p.1 | 다트·봉제선·스티치·트임·개더를 모두 그린다. 봉제선은 실선, 스티치는 파선 | DR-01, 02, 19~22 |
| 2. Multiple views | p.1 | 앞·뒤는 항상, 필요하면 옆·안·디테일 뷰 추가 | DR-05 |
| 3. Make it flat | p.1 | 입체·몸 굴곡 표현 금지. 소매부리를 원근 타원으로 그리지 않는다. 레깅스처럼 늘어나는 옷도 책상에 펼친 모양으로. 허리 윗선은 직선 | DR-06, 07 |
| 4. Shading/colour | p.2 | 기본 도식에 색·그림자 금지. 원단 표현은 가능. 배색·원단 변경 설명에는 색+번호 허용 | DR-04, 24 |
| 5. Center front | p.2 | 셔츠 단추와 칼라가 만나는 점은 CF 위. 바지 허리 단추·지퍼 앞단도 CF에 맞춘다 | DR-08, 09, 10 |
| 6. Trims | p.2 | 지퍼 방향·슬라이더, 단추구멍 방향·위치를 디자인대로 | DR-11, 12 |
| 7. Seams and stitches | p.2 | 어깨·진동 봉제선 위치를 정확히. 바지 옆선은 끊기지 않게. 셔츠 칼라 밴드를 바르게, 밴드 선을 두 번 그리지 않는다 | DR-13, 14, 15 |
| 8. No extra lines | p.3 | 굵은 테두리를 두르지 않는다. 불필요한 장식선 금지. 개더 표시는 짧고 적게 | DR-03, 16, 17, 18 |

### 16-2. 규칙표
검사는 `packages/flat-engine/src/rules/`에 규칙당 한 파일. 입력 = Geometry + 템플릿, 출력 = `{ruleId, severity, pathIds[], message{ko,en}}`. error가 하나라도 있으면 STEP 04는 빨강.

| ID | 규칙 | 구현·파라미터 | 수용 테스트 | 근거 |
|---|---|---|---|---|
| DR-01 | 디테일 누락 금지 | 켜진 toggle·choice 파라미터마다 경로가 1개 이상 생긴다. 쓰이지 않는 파라미터(고아)는 템플릿 린트 오류 | `pocket_enabled` 1→0이면 `pocket*` 경로가 사라지고 0→1이면 생긴다. 모든 파라미터가 경로·POM·여밈 중 하나에 쓰인다 | [TIP p.1] 1 |
| DR-02 | 봉제선 실선, 스티치 파선 | 레이어→선 모양 매핑은 렌더러 상수 (15-3). 템플릿이 선 모양을 직접 정하지 못함 | 출력 SVG에서 class `seam`에 `stroke-dasharray` 없음, `topstitch`는 `1.2 0.8`(mm) | [TIP p.1] 1 |
| DR-03 | 선 위계·허용 굵기 | 굵기 세트 {0.53, 0.32, 0.21, 0.15} mm 외 금지, outline/seam 비 1.5~2.0 | 렌더러에 다른 굵기를 넘기면 예외. 골든 SVG의 굵기 집합 비교 | [TIP p.1] 1, [TIP p.3] 8 |
| DR-04 | 기본 도식 무채색 | 채움은 `white` 또는 `none`만. 그라데이션·필터·그림자·투명도 금지 | 기본 뷰 SVG에 `linearGradient`, `filter`, `opacity<1`, 흰색 외 `fill`이 없음 | [TIP p.2] 4 |
| DR-05 | 앞·뒤 필수 | 템플릿 로드 시 `front`, `back` 뷰가 없으면 오류. 두 뷰는 같은 축척, HPS 높이(y = 0)를 수평으로 맞춰 배치. 뒤판 뷰에서 비대칭 요소는 x 부호 반전(뒤에서 본 모습) | 뷰 누락 템플릿 → `TEMPLATE_INVALID`. 출력에서 두 뷰의 HPS y 좌표 차 ≤ 0.1 mm. 앞 왼가슴 포켓이 뒤 뷰에 비치지 않음 | [TIP p.1] 2 |
| DR-06 | 원근 금지: 열린 끝은 직선 | 소매부리·커프스 끝·밑단(일자)·허리 윗선은 `L` 세그먼트. 템플릿이 해당 경로에 곡선을 쓰면 린트 오류 (태그 `opening: true`) | 해당 세그먼트의 현(chord) 대비 최대 편차 ≤ 0.01 cm. 타원 경로 없음 | [TIP p.1] 3 |
| DR-07 | 착용 모습 금지, 펼친 치수 | 입력 라벨은 "펼친 단면" 기준. 신축 소재(스판 비율 입력 시)도 이완 상태 치수로 그린다. 몸 굴곡·주름(drape)선 레이어 없음 | 레깅스 템플릿(2차): 다리 외곽이 직선 2개 + 밑단 직선. 레이어 목록에 `drape` 없음 | [TIP p.1] 3 |
| DR-08 | 대칭·CF 연속 | `joinMirror` 경로의 시작·끝점 \|x\| < 0.01 cm. CF에서 곡선 접선이 수평(각도 ≤ 1°) → 꺾임 없음 | 앞목·밑단 곡선 CF 접선 각도 테스트. 좌우 경로 점 대칭 오차 ≤ 0.01 cm | [TIP p.2] 5 |
| DR-09 | 여밈은 CF 위 | CF 여밈 단추 중심 \|x\| < 0.01 cm. 칼라가 만나는 점(STAND_CF) x = 0. 바지 허리 단추 x = 0, 지퍼 앞단 스티치(J 스티치)는 CF에서 `fly_width`만큼 | 셔츠 기본값·무작위 값 100세트에서 위 조건 성립 | [TIP p.2] 5 |
| DR-10 | 여밈 겹침 방향 | 파라미터 `overlap` = `right_over_left` / `left_over_right`. 기본값은 F01-06 성별 구분에서 [내부 기준] (남성 착용자 오른쪽이 위, 여성 반대), 사용자 변경 가능 | 값을 바꾸면 밴드 끝·단추구멍 쪽이 반대로 이동 | [TIP p.2] 5·6 |
| DR-11 | 지퍼 방향 | 지퍼 = 이빨 띠(폭 `zip_tape_width`) + 슬라이더 기호. 파라미터: 종류(일반/콘실/오픈), 시작·끝, 슬라이더 위치(top/bottom), 손잡이 방향(up/down), 투웨이 여부 | 슬라이더 위치 값을 바꾸면 기호가 반대쪽 끝으로 이동. 콘실 지퍼는 이빨 대신 봉제선 1줄 | [TIP p.2] 6 |
| DR-12 | 단추구멍 방향·위치 | `buttonhole_orientation` 세로/가로. 기본: 앞단 세로, 밴드·커프스·허리 가로. 구멍은 겹침 쪽 앞판에, 단추 중심은 구멍 안쪽 끝에서 0.2 cm [내부 기준] | 방향 값 변경 시 구멍 기호 90° 회전. 구멍 길이 = 단추 지름 + 0.3 cm [설정값] | [TIP p.2] 6 |
| DR-13 | 어깨·진동·요크 봉제선 위치 | 진동 봉제선은 정확히 SP에서 시작해 UA에서 끝난다. 드롭 숄더는 `shoulder_drop_extension`으로 SP를 바깥으로 옮기고 그 점에서 시작. 요크선(뒤·앞)은 양 끝이 진동 봉제선·목 봉제선 위에 있어야 한다 | 시작점–SP 거리 < 0.01 cm. 앞·뒤 진동 경로 길이 차 표시(FR-10) | [TIP p.2] 7 |
| DR-14 | 옆선 연속 | 옆선(바지는 허리→밑단)은 끊기지 않는 한 경로. 주머니 입구 같은 설계된 개구부만 예외(`break_at`) | 옆선 경로 세그먼트 사이 간격 0. 허리 밴드 아래에서 시작 | [TIP p.2] 7 |
| DR-15 | 칼라 밴드 1회 | 밴드 선은 한 번만. 모든 경로 쌍의 중복 검사: 샘플점 기준 하우스도르프 거리 < 0.05 cm인 구간이 1 cm 이상이면 오류 | 셔츠 골든 SVG에 중복선 0. 일부러 중복을 넣은 픽스처는 실패 | [TIP p.2] 7, [TIP p.3] 8 |
| DR-16 | 굵은 테두리 금지 | 실루엣 바깥에 추가 외곽선·배경 테두리 없음. outline은 한 겹 | 외곽 경로 수 = 닫힌 부품 수. 실루엣 오프셋 중복 없음 (DR-15 재사용) | [TIP p.3] 8 |
| DR-17 | 의미 없는 선 금지 | 모든 경로에 `id`와 의미 레이어 필수. 자유곡선·장식 주름선 레이어 금지 | 레이어 없는 경로 → 린트 오류. 출력 SVG 모든 `path`에 `data-id`, `class` | [TIP p.3] 8 |
| DR-18 | 개더 표시는 짧고 적게 | 개더 구간 길이 Lcm일 때 개수 = clamp(round(L/2.5), 4, 30), 표시 길이 지면 2.5~5 mm, 봉제선에 수직, 구간 안에만 | L = 20 → 8개. 표시가 구간 밖에 없음. 굵기 0.15 mm | [TIP p.3] 8 |
| DR-19 | 다트 | 다트 = 다리 2개 + 꼭짓점. 파라미터: 위치(시작점), 길이, 분량. 꼭짓점이 외곽선에 닿지 않음(≥ 1 cm) | 분량 0이면 다리 1줄로 표시하지 않고 다트 생략 | [TIP p.1] 1 |
| DR-20 | 주름 | 주름 = 접힘선(pleat 레이어) + 방향 화살표(나이프) 또는 대칭 접힘(박스). 박스 주름은 CB 기준 대칭 | 박스 주름 접힘선 x = ±pleat_depth. 방향 값 변경 시 화살표 반전 | [TIP p.1] 1 |
| DR-21 | 트임·벤트 | 트임 = 외곽선 갈라짐 + 겹침분 표시 + 상침. 파라미터: 길이, 겹침 폭 | 길이 0이면 생략. 셔츠 소매 트임 선은 커프스 봉제선에서 시작 | [TIP p.1] 1 |
| DR-22 | 상침 간격 표현 | 상침은 기준 봉제선 오프셋(15-5). 지면 간격 = max(실제 cm × 10 / D, 0.6 mm), D = 해당 쪽 축척 분모(MAIN 20, P1 10). 두 줄 상침은 게이지 간격으로 평행 2줄 | 0.15 cm 상침 → 지면 0.6 mm로 그리고 콜아웃에 "0.15 cm". 오프셋 끝이 외곽선을 넘지 않음 | [TIP p.1] 1 |
| DR-23 | 콜아웃 정돈 | 콜아웃 번호 F/B/D + 2자리, 글자는 도식 밖, 지시선끼리 교차 금지, 지시선은 수평·수직·45° 중 하나 [내부 기준] | 자동 배치 후 지시선 교차 0, 글자 상자와 도식 경계 상자 겹침 0 | [TIP p.3] 8 |
| DR-24 | 배색 설명 뷰 분리 | 색·번호 채움은 별도 "배색/패널" 뷰에서만 (P5 시트). 기본 도식 시트에는 넣지 않는다 | 기본 뷰 SVG에 컬러 채움 없음, 배색 뷰에만 패널 번호 + 컬러 칩 | [TIP p.2] 4 |
| DR-26 | 소매 테이퍼 (역테이퍼 금지) | 소매 폭은 겨드랑(UA)에서 소매부리로 줄거나 같아야 한다. 도식 각도 `a = max(sleeve_angle, a_min)`, `a_min = atan2(arm_dx, arm_dy) + asin(소매부리 폭/arm_len)`. 자동 상향 시 info 알림 | 기본값·퍼즈 100세트에서 소매 안쪽선 UA→CUFF_I 구간의 소매 폭(바깥선까지 수직 거리)이 단조 비증가. 셔츠 bicep_width > cuff_width | 표준 셔츠·티셔츠 플랫 예시 (부록 C S59~S68) |
| DR-27 | 요크·뒷목·칼라 위치 | 뒤 요크선은 CB 목 봉제선에서 `yoke_depth` 아래(`yoke_y = back_neck_drop + yoke_depth`), SP+1 cm ~ UA 사이에서 진동선과 만남. 뒤 칼라 CB 윗점 = `back_neck_drop − stand_height`, 칼라 폭이 밴드를 덮음 | C3·C6·C9 위반 시 각각 warning/error. 기본값에서 뒤 칼라 CB 윗점 y = −1.4, 요크 y = 10.4 cm | ATDC 셔츠 스펙, Orvis 측정법, Cesario (부록 C S59~S68) |

### 16-3. 템플릿 작성 체크 (새 템플릿을 추가할 때)
1. 앞·뒤 뷰, CF/CB 대칭 결합, 열린 끝 직선 태그.
2. 모든 파라미터에 min·max·step·그룹·순서·KO/EN 라벨, 측정 가능한 파라미터는 POM 코드.
3. 제약(정합성 경고) 최소 3개.
4. 골든 SVG(기본값) + 무작위 값 100세트 퍼즈 테스트(풀이 예외 0, NaN 0. DR error와 교점 실패 `GEOM_NO_INTERSECTION`은 violations로만 보고).
5. 모든 `pomCode`에 `PomDef.measure`가 있고, 교점 함수(xAtY/yAtX)를 쓰는 점마다 교점 존재를 보장하는 제약이 있다.
## 17. 이미지 업로드와 AI 치수 추정 (선택 기능)

### 17-1. 흐름
1. 클라이언트가 `POST /api/uploads/sign`으로 서명 URL을 받아 Supabase Storage에 직접 올린다 (서버 함수 용량 제한 회피).
2. `POST /api/analyze` → `analysis_jobs` 행 생성(queued) → 서버에서 비전 모델 호출 → `result` 저장 → 클라이언트는 `GET /api/jobs/:id`를 1초 간격으로 최대 60초 조회 (Supabase Realtime 구독으로 바꿔도 됨).
3. 결과를 오른쪽 목록에 채운다. 사용자가 이미 고친 값(`source = user`)이나 잠금 행은 덮어쓰지 않는다.

### 17-2. 모델 입출력 (공급자 무관)
- 입력: 이미지(긴 변 1600 px로 축소), 입력 종류, 선택 템플릿의 파라미터 목록(key, 라벨, 단위, 범위), 기준 사이즈의 신체치수, 축척 단서(사용자가 입력한 아는 치수 1개 또는 기준 물체).
- 출력 JSON 스키마 (강제):

```json
{
  "category_candidates": [{"template_id": "shirt_basic", "score": 0.82}],
  "params": [
    {"key": "body_length", "value": 73.5, "confidence": "medium", "basis": "ratio_to_known", "note": "HPS-밑단 비율"},
    {"key": "pocket_enabled", "value": true, "confidence": "high", "basis": "visible"}
  ],
  "details_detected": ["chest_pocket", "box_pleat", "yoke"],
  "warnings": ["착용 사진: 폭 치수 신뢰도 낮음"]
}
```
- 서버 검증: 범위 밖 값은 범위로 자르지 않고 버린다(행은 기본값 + "추정 실패" 표시). `confidence`는 입력 종류의 상한을 넘을 수 없다 (일러스트 = low 상한, 9장).
- 비용 상한: 스타일당 하루 분석 20회 [설정값], 조직 월 예산 초과 시 분석 버튼 비활성 (Q4).
- 키가 없거나 실패하면 `ERROR_ANALYSIS` 상태 → 기본값으로 진행 (AI 없이 전 기능 동작, 11장 지침 8).

### 17-3. 원본 이미지 겹쳐 보기
생성 후 캔버스에서 원본 이미지를 반투명(30 %)으로 도식 뒤에 깔아 비교할 수 있다. 두 점(HPS, 밑단 CF)을 찍어 이미지 축척·위치를 맞춘다. 출력에는 나오지 않는다. 래스터 이미지는 도식으로 쓰지 않는다 (R19).
## 18. API (Next.js Route Handlers)

공통: 인증은 Supabase 세션 쿠키. 응답은 JSON. 오류 형식 `{ "error": "CODE", "message": {"ko": "...", "en": "..."}, "details": {...} }`. 쓰기 요청은 헤더 `x-change-reason`(선택)을 감사 로그에 남긴다. 낙관적 잠금: 쓰기 요청에 `if_match` = 마지막 `updated_at`, 다르면 409 `CONFLICT`.

| # | 메서드·경로 | 용도 | 요청 | 응답 |
|---|---|---|---|---|
| A1 | GET /api/styles?q=&status= | 스타일 보드 | — | `{items:[{id, style_no, name, category, active_version, draft_version, rag}]}` |
| A2 | POST /api/styles | 새 스타일 + v1.0 DRAFT | `{style_no, name:{ko,en}, category, season, target_markets:["KR","US"], factory_country, factory_locale}` | 201 `{style, version}` |
| A3 | GET /api/styles/:id | 상세 | — | `{style, versions:[…]}` |
| A4 | PATCH /api/styles/:id | 기본 정보 수정 | 부분 객체 | `{style}` |
| A5 | POST /api/styles/:id/versions | 새 DRAFT (승인 버전 복제) | `{from_version_id, bump:"minor"|"major", sample_stage?}` | 201 `{version}` |
| A6 | GET /api/versions/:vid | 버전 전체 (필드·도식·표) | `?locale=ko` | `{version, fields:[…], flat, poms, bom, seams, labels, colorways, checks}` |
| A7 | PUT /api/versions/:vid/fields | 필드 일괄 저장 | `{changes:[{field_key, value, text_i18n, status, owner_id, due_date, na_reason}], change_reason?}` | `{saved:n, rag}` 또는 422 `VALIDATION_FAILED` `{errors:[{field_key, code, message}]}` |
| A8 | POST /api/versions/:vid/flat/generate | 도식 생성 (서버 검증·캐시) | `{template_id, params:{…}, param_meta:{…}}` | `{flat:{id, geometry, svg_front, svg_back, rule_results}, poms_updated:[…]}` |
| A9 | PATCH /api/versions/:vid/flat/params | 실시간 편집 저장 (800 ms 디바운스) | `{params:{sleeve_length:58}, if_match}` | `{updated_at, rule_results}` |
| A10 | GET /api/templates | 템플릿 목록·정의 | `?category=` | `{items:[GarmentTemplate]}` |
| A11 | POST /api/uploads/sign | 업로드 서명 URL | `{style_id, filename, mime, bytes, kind, input_type}` | `{asset_id, upload_url, storage_path}` |
| A12 | POST /api/analyze | AI 추정 작업 | `{style_id, asset_ids:[…], template_id?, base_size, known_measure?:{key, value_cm}}` | 202 `{job_id}` |
| A13 | GET /api/jobs/:id | 작업 상태 | — | `{status, result?, error?}` |
| A14 | GET·POST·PATCH·DELETE /api/versions/:vid/poms[/:id] | POM | `Pom` | `Pom` |
| A15 | …/bom-items[/:id] | BOM | `BomItem` | `BomItem` (섬유 합계 ≠ 100.00이면 422) |
| A16 | …/seam-specs[/:id] | 봉제 사양 | `SeamSpec` | `SeamSpec` + `sop:{ko,en}` 자동 |
| A17 | …/label-specs[/:market] | 라벨 표시 | `LabelSpec` | `LabelSpec` |
| A18 | POST /api/versions/:vid/validate | 신호등 + 규칙 엔진 실행 | `{markets?:["US"]}` | `{rag:{"01":"green",…}, red_count, violations:[Violation]}` |
| A19 | POST /api/versions/:vid/submit | 검토 요청 | — | `{status:"IN_REVIEW"}` |
| A20 | POST /api/versions/:vid/approve | 승인·발행 | `{signature_name}` | `{status:"ACTIVE_APPROVED", label:"v1.1"}` 또는 422 |
| A21 | POST /api/versions/:vid/exports | 내보내기 | `{format:"pdf"|"png", page_set:"domestic4"|"full"|["P1","P4"], doc_locale:"ko"|"en"|"ko+en", paper:"auto"|"A4", purpose:"factory"|"internal"}` | 202 `{export_id}` / 422 (아래) |
| A22 | GET /api/exports/:id | 결과 | — | `{status, download_url (서명, 10분)}` |
| A23 | GET /api/styles/:id/audit?field_path=&cursor= | 감사 로그 | — | `{items:[{at, actor, action, field_path, old_value, new_value, change_reason}], next_cursor}` |
| A24 | GET/PUT /api/admin/rules | 규칙 팩·설정 표 (owner) | `ComplianceRule[]` | 저장된 규칙 |
| A25 | GET /api/glossary?q= | 용어집 | — | `{items:[{key, ko, ko_field, en, ja, iso_ref}]}` |
| A26 | GET/POST /api/versions/:vid/comments | 코멘트 | `{target, body}` | `Comment` |

**내보내기 차단 규칙 (A21).**
- `purpose = factory`: 버전이 ACTIVE_APPROVED가 아니면 422 `NOT_APPROVED`.
- 규칙 엔진 error가 1개 이상이면 422 `COMPLIANCE_VIOLATION`:

```json
{
  "error": "COMPLIANCE_VIOLATION",
  "message": {"ko": "판매국 표시 규정 위반 2건", "en": "2 labeling violations"},
  "violations": [
    {"rule_id": "US-303-16-ORDER", "field_path": "label_specs[US].fiber_content", "severity": "error",
     "message_ko": "섬유는 함량이 큰 순서로 적어야 합니다", "message_en": "Fibers must be listed in order of predominance by weight",
     "source_url": "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-303/section-303.16"},
    {"rule_id": "US-303-33-ORIGIN", "field_path": "label_specs[US].country_of_origin", "severity": "error",
     "message_ko": "원산지는 국가명이어야 합니다 (Imported, Made in Asia 불가)", "message_en": "Country of origin must name a country",
     "source_url": "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-303/section-303.33"}
  ]
}
```
- `purpose = internal`: DRAFT도 내보낼 수 있으나 모든 쪽에 "DRAFT / 초안 — 생산 사용 금지" 워터마크.
## 19. 검증 규칙, 용어 매트릭스, 규정 규칙 엔진

### 19-1. 입력 검증 규칙표
zod 스키마로 구현해 클라이언트와 서버에서 같이 쓴다. [설정값]은 `org_settings` 또는 `compliance_rules`에서 읽고 아래 값은 시드 기본값이다.

| 필드 | 타입 | 단위 | 범위·형식 | 정규식 | 오류 KO | 오류 EN |
|---|---|---|---|---|---|---|
| 품번 style_no | string | — | 3~30자, 조직 내 유일 [설정값] | `^[A-Z0-9][A-Z0-9-]{2,29}$` | 품번은 영문 대문자·숫자·하이픈 3~30자입니다 | Style No. must be 3–30 chars: A–Z, 0–9, hyphen |
| 길이 파라미터 (공통) | numeric(7,2) | cm | 템플릿 min~max, 소수 1자리 | `^\d{1,3}(\.\d{1,2})?$` | {label}은(는) {min}~{max} cm 사이여야 합니다 | {label} must be {min}–{max} cm |
| 개수 파라미터 | integer | ea | 템플릿 min~max | `^\d{1,2}$` | {label}은(는) {min}~{max}개입니다 | {label} must be {min}–{max} |
| 각도 파라미터 | integer | ° | 템플릿 min~max | `^\d{1,2}$` | 각도는 {min}~{max}°입니다 | Angle must be {min}–{max}° |
| POM 허용오차 ± | numeric(4,2) | cm | 0~5.00 | — | 허용오차는 0~5 cm입니다 | Tolerance must be 0–5 cm |
| 그레이딩 Δ | numeric(5,2) | cm | −20~20 | — | 편차가 너무 큽니다 | Grade increment out of range |
| SPI | integer | stitches/inch | 4~20 [설정값] (업계 근거 미확인, 부록 A-13) | `^([4-9]\|1[0-9]\|20)$` | SPI는 4~20 사이 정수입니다 | SPI must be an integer 4–20 |
| 땀수/cm | numeric(4,1) | stitches/cm | SPI ÷ 2.54 자동 환산, 1.5~8.0 [설정값] | — | 땀수는 1.5~8.0 /cm입니다 | Stitches per cm must be 1.5–8.0 |
| 섬유 비율 | numeric(5,2) | % | 0.01~100.00, 합계 = 100.00 | `^\d{1,3}(\.\d{1,2})?$` | 섬유 혼용률 합계가 100%가 아닙니다 (현재 {sum}%) | Fiber content must total 100% (now {sum}%) |
| 섬유명 | glossary key | — | 용어집의 일반명(generic name)만 | — | 등록된 섬유 일반명을 선택하세요 | Select a registered generic fiber name |
| 국가 코드 | string | — | ISO 3166-1 alpha-2 목록에 있음 | `^[A-Z]{2}$` | 국가 코드를 선택하세요 | Select a valid country code |
| RN | string | — | 형식 [설정값] [확인 필요] | 기본 `^[0-9]{5,6}$` | RN 형식이 올바르지 않습니다 | Invalid RN format |
| HTS 코드 | string | — | 4~10자리 | `^\d{4}(\.\d{2}){0,3}$` | HTS 코드 형식이 올바르지 않습니다 | Invalid HTS code |
| GSM | numeric(6,1) | g/m² | 10~1500 | — | 원단 중량은 10~1500 g/m²입니다 | GSM must be 10–1500 |
| 원단 유효폭 | numeric(6,1) | cm | 50~330 | — | 유효폭은 50~330 cm입니다 | Cuttable width must be 50–330 cm |
| 소요량 net/gross | numeric(10,3) | m·yd·ea·kg | > 0, gross ≥ net | — | 총 소요량은 순 소요량 이상이어야 합니다 | Gross must be ≥ net consumption |
| 로스율 | numeric(5,2) | % | 0~50 | — | 로스율은 0~50%입니다 | Wastage must be 0–50% |
| Pantone 코드 | string | — | TCX/TPG | `^\d{2}-\d{4} (TCX\|TPG)$` | 팬톤 코드 형식(예: 19-4052 TCX) | Pantone format e.g. 19-4052 TCX |
| ISO 4916 봉제 표기 | string | — | 클래스 1~8 + 2자리 + 2자리 | `^[1-8]\.[0-9]{2}\.[0-9]{2}$` | 봉제 형태 표기는 예) 1.01.01 | Seam notation e.g. 1.01.01 |
| ISO 4915 스티치 | integer | — | `stitch_types` 표에 있음 | `^[1-6]\d{2}$` | 등록된 스티치 번호가 아닙니다 | Unknown stitch type |
| 통화 | string | — | ISO 4217 | `^[A-Z]{3}$` | 통화 코드를 선택하세요 | Select a currency |
| 날짜 | date | — | 샘플 일정: 요청 ≤ 예정 ≤ 도착 | — | 일정 순서가 맞지 않습니다 | Dates are out of order |
| 상태 보류·공장제안 | — | — | 담당자 + 마감일 필수 (AI 값 제외) | — | 담당자와 마감일을 지정하세요 | Assign an owner and due date |
| 상태 해당없음 | — | — | 근거 1줄 필수 | — | 해당없음 이유를 적어 주세요 | Give a reason for N/A |

**정합성 경고(교차 필드)**: 밑단 < 가슴 − 10 cm, 소매부리 > 진동, 단추 간격 < 지름 × 3, 앞·뒤 옆선 길이 차 > 0.3 cm [설정값], 진동–소매산 차(이세) 범위 밖 [설정값]. 모두 warning.

### 19-2. KR↔EN 용어·데이터 타입 매트릭스 (glossary_terms 시드 발췌)
화면 라벨은 UI 언어로, 마우스를 올리면 다른 언어 + 현장 용어 + 표준 참조가 툴팁으로 뜬다 (이중 라벨). 현장 용어는 툴팁과 국내 출력의 괄호에만 쓴다.

| key | KO 표준 | 현장 용어 | EN | 데이터 타입 | 표준 참조 |
|---|---|---|---|---|---|
| style.style_no | 품번 | — | Style No. | string(regex) | — |
| bom.shell | 겉감 | 원단 | Shell fabric | BomItem(fabric) | — |
| bom.lining | 안감 | 우라 | Lining | BomItem(fabric) | — |
| bom.interlining | 심지 | — | Interlining / Fusing | BomItem(trim) | — |
| bom.trims | 부자재 | 부속 | Trims | BomItem[] | — |
| construction.seam_allowance | 시접 | 누이 | Seam allowance | numeric cm | — |
| construction.topstitch | 상침 | 스티치 | Topstitch | numeric cm + rows | — |
| construction.spi | 땀수 | 땀 | Stitches per inch (SPI) | integer | ISO 4915 (스티치 형태) |
| construction.overlock | 오버로크 | 오바로크 | Overlock / Serging | stitch_type 504·514 | ISO 4915 500 class |
| construction.coverstitch | 커버스티치 | 삼봉 | Coverstitch | stitch_type 406·602·605 | ISO 4915 400·600 class |
| construction.lockstitch | 본봉 | 본봉 | Lockstitch | stitch_type 301 | ISO 4915 300 class |
| measure.pom | 치수 측정 위치 | — | Point of measure (POM) | Pom | — |
| measure.tolerance | 허용오차 | 공차 | Tolerance (±) | numeric cm | — |
| measure.grading | 그레이딩 | 편차 | Grading / grade rule | jsonb | — |
| bom.consumption | 요척 | 요척 | Consumption / yield | numeric + unit | — |
| bom.wastage | 로스율 | 로스 | Wastage | numeric % | — |
| colour.lab_dip | 랩딥 | 비이커 | Lab dip | jsonb | — |
| label.fiber_content | 섬유 조성(혼용률) | 혼용률 | Fiber content | FiberComponent[] | 16 CFR 303 |
| label.origin | 원산지 | — | Country of origin | ISO alpha-2 | 16 CFR 303.33 |
| label.rn | RN | — | RN (Registered Identification Number) | string | 16 CFR 303.20 [확인 필요] |
| label.care | 취급 표시 | 케어 라벨 | Care label | care_code[] | KS K 0021, ISO 3758, 16 CFR 423 |

현장 용어 열은 v1 리서치 [S15]와 업계 관행 기반이며 [확인 필요]. 관리자가 수정할 수 있다.

### 19-3. 규정 규칙 엔진
- 규칙 = `compliance_rules` 행. `expr`은 JSON DSL(JSONLogic 호환)로 쓰고 코드 배포 없이 고친다. 커스텀 연산자: `sum`, `sorted_desc`, `in_glossary`, `iso_country`, `regex`, `has_neck`.
- 실행 시점: 라벨 필드 저장 시(해당 규칙만), `validate` 호출 시, 승인·공장용 내보내기 직전(전부). 결과는 `compliance_results`에 버전과 규칙 팩 버전을 함께 저장한다.
- 판매국 `target_markets`에 따라 규칙 팩을 고른다. 모든 규칙은 출처 URL과 확인일을 가진다. `verified = false` 규칙은 error가 아니라 warning으로만 보고한다.

**US 규칙 팩 v1 (MVP, 출처는 eCFR 현행본, 2026-10-28 확인)**

| rule_id | 검사 | 등급 | 출처 |
|---|---|---|---|
| US-303-16-ORDER | 섬유는 무게 비율 큰 순서. 5 % 미만은 "other fiber(s)"로 묶을 수 있음 | error | 16 CFR 303.16, 303.3 |
| US-303-7-GENERIC | 섬유명은 303.7의 일반명. 상표명(예: LYCRA)은 같은 크기의 일반명과 바로 붙여 쓸 때만 허용 → 상표명만 있으면 error, 일반명 병기 시 통과 (차단 아님) | error | 303.7, 303.17 |
| US-303-3-FUNC | 5 % 미만 섬유를 이름으로 표시하려면 "기능적 의미" 플래그 + 이유 필수 (스판덱스는 예시일 뿐 자동 예외 아님) | warning | 303.3 |
| US-303-33-COUNTRY | 원산지는 국가명(영문). "Imported"만, "Made in Asia", "Made in EU" 금지 | error | 303.33(a)(1), (c), (e) |
| US-303-33-USA | "Made in USA"는 미국산 원료로 미국에서 전부 생산일 때만. 아니면 "Made in USA of imported fabric" 같은 한정 표현 | error | 303.33(a)(2)~(4) |
| US-303-16-RN | 제조·판매 책임자 이름 또는 RN 필수 | error | 303.16, 303.19~303.20 [확인 필요: 조항 번호] |
| US-303-15-NECK | 목둘레가 있는 의류: 원산지는 목 안쪽 중앙 라벨(어깨 봉제선 중간) 앞면, 또는 그 라벨 가까이 붙은 다른 라벨에. 섬유·RN은 다른 라벨 가능 | error | 303.15(b) |
| US-303-15-HOSIERY | 양말류(303.15(d) HTS 목록, 2003-09-01 기준 HTS): 원산지를 포장 앞면에 표시 가능. 여러 종류를 넣은 포장은 예외 | warning | 303.15(d) |
| US-303-43-TOL | 표시 비율과 실제 차이 허용 3 %p — 정보 표시만 | info | 303.43 |
| US-423-CARE | 취급 표시 필수 | error | 16 CFR 423 |
| US-300-WOOL | 섬유에 울 포함 → 16 CFR Part 300(울 제품 규칙) 안내 | info | 16 CFR 300 |
| US-301-FUR | 모피 포함 → 16 CFR Part 301 안내 | info | 16 CFR 301 |

**KR 규칙 팩 v1 (MVP)**: 섬유 조성(정수 %), 제조자·수입자 표시, 원산지, 취급 표시 기호(KS K 0021), 아동용이면 아동 안전 표시 항목. 세부 조항 번호와 허용차는 [확인 필요]로 시드하고 `verified=false` [S16][S17]. JP·EU 팩은 2차.
## 20. 봉제 사양과 SOP 문자열

### 20-1. 봉제 형태 프리셋 (seam_type_presets 시드, 관리자 편집)
통합 보고서의 7종을 받아들이되, ISO 분류는 확인된 것만 넣고 나머지는 `verified=false`로 둔다 (부록 A-19).

| preset id | KO / EN | ISO 4916 클래스 | 기본 스티치 (ISO 4915) | verified | 비고 |
|---|---|---|---|---|---|
| plain | 일반 봉제(가름솔·오버로크) / Plain (superimposed) seam | 1 | 301 + 504 | true | 가장 흔한 형태 |
| french | 통솔 / French seam | 1의 변형으로 추정 [확인 필요] | 301 | false | 보고서의 "Enclosed" 클래스는 ISO 4916에 없음 |
| flat_felled | 쌈솔 / Flat-felled seam | 2 (lapped) | 401 또는 301 2줄 | true | 셔츠 옆선·진동 |
| bound | 바이어스 감싸기 / Bound seam | 3 (bound) | 301·401·406 | true | — |
| lapped | 겹쳐박기 / Lapped seam | 2 | 301 | true | 요크 |
| flatlock | 플랫록 / Flatlock | 600 클래스 스티치 (예: 607) [확인 필요] | 607 | false | 봉제 형태 클래스는 [확인 필요] |
| bonded | 접착·실링 / Bonded·sealed | 해당 없음 (ISO 4916은 바느질 봉제 대상) | — | true | 테이프·접착 사양 칸 별도 |

ISO 4916 표기는 5자리(클래스 1자리 + 재료 배치 2자리 + 바늘 위치 2자리, 예 `1.01.01`), ISO 4915 스티치는 100~600 클래스의 3자리 번호(301 본봉, 401 이중환봉, 406 커버, 504·514 오버로크, 602·605·607 커버·플랫시머 계열)로 저장한다 [S43][S44].

### 20-2. 원단 중량과 봉제 강도 경고 (선택, 2차)
통합 보고서의 GSM별 봉제 강도 기준(150/250/400 g/m² 구간, N 값)은 출처를 확인하지 못했고 구간 사이 빈틈도 있다. 그래서 **관리자가 채우는 빈 설정 표**로만 둔다: `{gsm_min, gsm_max, min_seam_strength_n, test_method, source_url}`. 표가 비어 있으면 검사하지 않고, 채워져 있으면 warning만 낸다. 시험 조건은 메타데이터로 저장한다 (예: 표준 대기 ASTM D1776 21 ± 2 °C / 65 ± 5 % RH, ISO 139 20 ± 2 °C / 65 ± 4 % RH, 봉제 강도 시험 ISO 13935-2 그랩법(2026년판이 2014년판 대체) / ASTM D1683) [S45][S46][S47][S48].

### 20-3. SOP 문자열 자동 조합
봉제 사양 행 하나에서 공장 작업 지시 한 줄을 만든다. 빈 필드는 건너뛰고 문장 조각을 언어별 템플릿으로 잇는다 (보고서의 10개 필드 연결 방식 채택).

순서(10개): ① 위치(콜아웃 ID + 이름) ② 봉제 형태 프리셋 ③ ISO 4916 표기 ④ 스티치 번호 ⑤ 땀수(SPI 또는 땀/cm, 문서 언어 기본 단위) ⑥ 시접 ⑦ 상침(간격 × 줄 수) ⑧ 실 ⑨ 바늘 ⑩ 비고

```text
templates.ko.json
{ "sop": "{location}: {preset}{iso_seam? ' (ISO 4916 ' + iso_seam + ')'}, {stitch? stitch + ' 스티치'}, {spc? '땀수 ' + spc + '땀/cm'}, {sa? '시접 ' + sa + ' cm'}, {ts? '상침 ' + ts_w + ' cm × ' + ts_rows + '줄'}, {thread? '실 ' + thread}, {needle? '바늘 ' + needle}{notes? ' — ' + notes}" }
templates.en.json
{ "sop": "{location}: {preset}{iso_seam? ' (ISO 4916 ' + iso_seam + ')'}, {stitch? 'stitch ' + stitch}, {spi? spi + ' SPI'}, {sa? 'SA ' + sa + ' cm'}, {ts? 'topstitch ' + ts_w + ' cm × ' + ts_rows}, {thread? 'thread ' + thread}, {needle? 'needle ' + needle}{notes? ' — ' + notes}" }
```
예 (KO): `F05 옆선: 쌈솔 (ISO 4916 2.04.06), 401 스티치, 땀수 4.5땀/cm, 시접 1 cm, 상침 0.6 cm × 2줄, 실 Tex 27` — 숫자와 ISO 표기는 형식 예시다.

구현: `buildSop(spec, locale): string`은 순수 함수. 빈 조각과 그 앞 쉼표를 지운다. 단위 환산: 땀/cm = SPI ÷ 2.54 (소수 1자리). 단위 테스트 표 20건 (27장).
## 21. 버전, 승인, 감사 로그

### 21-1. 상태 전이

| 현재 | 동작 | 다음 | 권한 | 조건 |
|---|---|---|---|---|
| DRAFT | 검토 요청 | IN_REVIEW | editor+ | 빨강 0 (경고만 허용) |
| IN_REVIEW | 반려 | DRAFT | approver | 사유 필수 |
| IN_REVIEW | 승인 | ACTIVE_APPROVED | approver | 빨강 0, 규칙 엔진 error 0, 결재란 서명 |
| ACTIVE_APPROVED | 새 승인 버전 발행 | SUPERSEDED | 시스템 | 같은 스타일 승인 시 자동 |
| 모든 상태 | 보관 | ARCHIVED | owner | — |

- 스타일당 ACTIVE_APPROVED는 하나 (부분 유일 인덱스). 공장용 화면·출력은 ACTIVE_APPROVED만 보여 준다 (통합 보고서 채택). 다른 버전은 "구버전" 띠와 함께 열람만.
- 승인 버전은 수정 불가(트리거). 고치려면 "수정 시작" → 복제 DRAFT.

### 21-2. 버전 번호
v1 규칙과 보고서의 자동 증가를 합친다 (Q5에서 확정):
- **major** = 샘플 단계가 바뀔 때 +1, minor는 0으로 (예: 프로토 v1.x → 핏 v2.0).
- **minor** = 같은 단계에서 승인할 때마다 +1 (v1.0 초안 → 첫 승인 v1.1 → 수정 승인 v1.2). DRAFT는 다음 번호를 미리 보여 주되 "초안" 표시.
- 파일명: `{style_no}_{label}_{doc_locale}_{yyyymmdd}.pdf` (예: `ST001_v1.1_en_20261028.pdf`).

### 21-3. 감사 로그 (tech_pack_audit_logs)
- 필드 단위로 남긴다: `field_path`는 `fields.bom.description_and_ref`, `flats.params.sleeve_length`, `poms[A].base_value_cm`, `bom_items[<uuid>].gsm` 형식.
- 실시간 편집은 저장 단위(800 ms 디바운스)마다 기록하되, 같은 사용자·같은 경로의 60초 안 연속 변경은 한 줄로 합친다 (처음 old, 마지막 new).
- 화면: 필드 옆 시계 아이콘 → 해당 경로 이력, 버전 비교 화면(두 버전 diff: 바뀐 필드 목록 + 도식 겹쳐 보기, 바뀐 경로는 빨강).
- 2차 공장 포털: 새 승인 버전 발행 시 배정 공장에 알림(메일·푸시), 공장은 "확인" 서명 → `vendor_ack` 기록. 확인 전에는 공장 화면에 "새 버전 확인 필요" 배너. 구버전 출력 차단.
## 22. 내보내기 (PDF·PNG)

### 22-1. 방식
- 서버(Vercel 함수, Node 런타임)에서 페이지마다 **mm 단위 SVG**를 만든 뒤 PDF는 pdfkit + svg-to-pdfkit, PNG는 @resvg/resvg-js(300 dpi)로 바꾼다. 도식은 벡터 그대로 PDF에 들어간다 (래스터화 금지).
- 글꼴: Noto Sans KR(Regular·Bold)을 PDF에 내장(부분 집합). 영문도 같은 글꼴.
- 오래 걸리면(> 10 s) `exports` 행을 queued로 두고 클라이언트가 조회. MVP는 동기 처리 후 저장, 함수 제한 시간 내 목표 (전체 세트 10쪽 ≤ 8 s).
- T24 스파이크에서 svg-to-pdfkit의 파선·베지어·한글 충실도를 확인하고, 문제가 있으면 클라이언트 jsPDF + svg2pdf.js로 바꾼다 [확인 필요].

### 22-2. 페이지 템플릿 (v1·표준 v1 유지)

| 쪽 | 이름 KO / EN | 내용 | 국내 4장 | 전체 |
|---|---|---|---|---|
| P0 | 작업지시서 MAIN / Work sheet main (A4 가로) | 22-6 그리드: 제목·결재, 헤더 정보 4행, DETAIL(앞·뒤 개요 1:20 (Q1-b 결정됨) + 콜아웃), SIZE SPEC, 작업 시 주의사항, 수정 내용, 원단·부자재 표. 정의적 특징 ★는 주의사항 칸 | ● | ● |
| P1 | 도식 / Flats (1:10, A4) | 앞·뒤 1:10 한 장, 콜아웃, 디테일 위치 표시(D01…), 축척 막대(실제 0~10 cm = 지면 10 mm), "SCALE 1:10". 배치는 22-3 순서 (셔츠 기본값 = A4 세로 위아래) | ● | ● |
| P2 | 원단·부자재 / BOM | BOM 표, 스와치 칸 | ● | ● |
| P3 | 봉제 사양 / Construction | 봉제 사양 표 + SOP 문장 | (P1 하단 요약) | ● |
| P4 | 치수·그레이딩 / Measurements & grading | POM 표(전체 사이즈·편차·측정 방법), 측정 그림(1:10 앞 도식 위 POM 선), 그레이딩. MAIN SIZE SPEC에서 넘친 행·열을 모두 싣는다 | ● | ● |
| P5 | 컬러웨이·아트워크 / Colourways & artwork | 배색 뷰(DR-24), 아트워크 | — | ● |
| P6 | 라벨·포장 / Labels & packing | 판매국 표시, 라벨 위치 도식 | — | ● |
| P7 | 수량 / Quantities | 컬러 × 사이즈 표 | — | ● |
| P8 | 품질·검품 / QC | AQL, 결점, 시험 | — | ● |
| P9 | 점검표 / Checklist | K01~K22 신호등 | — | ● |
| P10 | 변경 이력 / Revision history | 버전, 변경 요약, 감사 로그 요약 | — | ● |

모든 쪽 공통: 상단 표제부(브랜드, 품번, 품명, 시즌, 버전, 상태, 날짜, 쪽 번호 n/N)와 결재란(담당/검토/승인). DRAFT면 대각선 워터마크. P0 MAIN은 표제부 대신 22-6 헤더 그리드를 쓴다. 1:5 전체 도식 쪽은 없다: 셔츠 기본값 한 뷰가 1:5에서 275 mm라 A4 도식 폭 277 mm에 콜아웃 칸(25 mm × 2)을 둘 수 없다. 실측 확인은 P1 축척 막대·POM A 보조선(22-5)과 디테일 확대 뷰(1:2 등, 수정안 D장)로 한다.

### 22-3. 용지·배치 엔진
- 입력: 쪽 종류, 뷰별 경계 상자(지면 mm), 용지 후보 목록 [설정값]. 출력: 용지, 방향, 뷰 위치.
- P1 기본 순서 (1:10 고정, A4 전용, `PRD_v2.1_수정안_A4_1to10.md` B-13과 같음): ① A4 가로 앞·뒤 나란히 → ② A4 세로 앞·뒤 나란히 → ③ A4 세로 앞·뒤 위아래 → ④ 한 장에 한 뷰 → ⑤ 쪽 분할 + 경고. 표 쪽(P2~P10)은 A4.
- 여백 10 mm, 표제부 28 mm, 바닥 8 mm, 뷰 사이 간격 20 mm, 콜아웃 칸 25 mm(나란히: 왼쪽·가운데 공유·오른쪽 3칸, 위아래: 좌우 2칸)을 빼고 계산.
- 셔츠·티셔츠 기본값 결과 (뷰 경계 상자 = refsolver, 콜아웃 칸 포함):

| 배치 | 셔츠 137.5 × 79.0 cm → 137.5 × 79.0 mm | 티셔츠 88.1 × 72.0 cm → 88.1 × 72.0 mm |
|---|---|---|
| ① A4 가로 나란히 (277 × 154) | 폭 25+137.5+25+137.5+25 = 350.0 > 277 → 안 됨 | 폭 25+88.1+25+88.1+25 = 251.2 ≤ 277, 높이 72.0 ≤ 154 → **됨** |
| ② A4 세로 나란히 (190 × 241) | 350.0 > 190 → 안 됨 | — |
| ③ A4 세로 위아래 (190 × 241) | 폭 25+137.5+25 = 187.5 ≤ 190, 높이 79.0+20+79.0 = 178.0 ≤ 241 → **됨** | — |

- 소매 각도를 최소(a_min 40.8°)로 내려도 셔츠 한 뷰 130.65 cm → ① 필요 폭 336.3 mm라 결과가 같다. 즉 각도 조정으로는 A4 가로 1:10 나란히가 불가능하다.
- P1 축척은 바꾸지 않는다(1:10 고정). 맞지 않으면 쪽을 나눈다. P0 MAIN의 DETAIL 칸은 품목 공통 1:20 (Q1-b 결정됨, 22-6). 안 들어가면 `MAIN_DETAIL_OVERFLOW`.

### 22-4. 이중 언어 출력
- `doc_locale = ko`: 한국어 라벨, 현장 용어는 괄호 병기 (국내 공장용).
- `doc_locale = en`: 영어 라벨과 영어 자유 텍스트. 영어 텍스트가 빈 필드는 23-3 규칙에 따른다.
- `doc_locale = ko+en`: 라벨 "한국어 / English", 자유 텍스트는 두 줄 (위 KO, 아래 EN, EN은 회색).
- 공장 국가가 KR이 아니면 기본 `en`으로 자동 전환하고 사용자가 바꿀 수 있다 (보고서의 NON_KR 자동 전환 채택).

### 22-5. 축척 검증 (자동)
- 생성한 PDF를 pdfjs로 열어 P1의 축척 막대 경로 길이 = 28.346 pt ± 0.1 (실제 10 cm = 지면 10 mm), POM A 측정 보조선(출력 전용 숨은 마커 경로)의 길이 = A × 10 / 10 × 72 / 25.4 pt ± 0.5 (셔츠 기본 A = 76 → 215.433 pt). P0 MAIN DETAIL(1:20)의 막대 = 실제 0~20 cm = 지면 10 mm = 28.346 pt ± 0.1.
- 사람용 확인: P1 하단 "축척 확인: 이 막대가 자로 10 mm면 정상 (프린터 '실제 크기' 인쇄)". PDF 인쇄 대화상자에서 "맞춤" 인쇄 시 축척이 깨진다는 안내를 내보내기 화면에 표시.
- 참조 구현 확인(2026-10-28, `_review/tools/sheet.py` → cairosvg PDF → PyMuPDF 경로 좌표): 셔츠 P0 막대 28.343 pt, P1 막대 28.343 pt, P1 POM A 보조선 215.434 pt(앞·뒤, A = 76). 티셔츠 P0 막대 28.343 pt, P1(A4 가로 나란히) 막대 28.343 pt, POM A 보조선 204.094 pt(A = 72) — 모두 허용 범위 안.

### 22-6. P0 작업지시서 MAIN 시트 그리드 (A4 가로, v2.1)
참고 작업지시서 4장(Arbe 제공, `_ref_layout/`)에서 **영역 배치·비율·표 구조만** 따왔다. 문구·도식·로고는 쓰지 않고, 칸은 모두 6장 `field_key`와 엔진 도식으로 채운다. 구조 측정값은 `_review/layout_analysis/LAYOUT_ANALYSIS.md`(DETAIL 폭: 참고 3장 50~51 %, 1장 67.5 %). 참조 구현 `_review/tools/sheet.py`, 샘플 `_review/P1_main_sheet_sample.pdf`(1쪽 MAIN, 2쪽 P1 1:10).

**영역 좌표 (mm, 원점 왼쪽 위, 용지 297 × 210, 틀 x 10–287 · y 10–194)**

| # | 영역 | x | y | 크기 | 내용 |
|---|---|---|---|---|---|
| 1 | 제목 | 10–215 | 10–28 | 205 × 18 | "작업지시서 MAIN / WORK SHEET MAIN" + DRAFT·예시 표시 |
| 2 | 결재 | 215–287 | 10–28 | 3칸 × 24, 이름 행 5 + 서명 행 13 | `issue.sign_off` (담당/검토/승인 ↔ Prepared/Reviewed/Approved) |
| 3 | 헤더 정보 | 10–287 | 28–48 | 4행 × 5 mm, 한 행 6쌍(라벨 16 + 값 30.17) | 아래 매핑표 |
| 4 | 영역 제목 띠 | 10–162 / 162–287 | 48–53 | 높이 5 | "DETAIL", "SIZE SPEC" |
| 5 | DETAIL | 10–162 | 53–170 | 152 × 117 | `flat.front_and_back_flat` 앞·뒤 나란히(HPS 높이 맞춤, 간격 6), 1:20 (Q1-b 결정됨), `flat.callouts` 지시선, 축척 막대(실제 0~20 cm = 10 mm) 왼쪽 아래 |
| 6 | SIZE SPEC | 162–287 | 53–(58 + 4 × 행 수) | 125 폭, 머리 5 + 행 4 | 아래 열 구성 |
| 7 | 작업 시 주의사항 | 162–287 | SPEC 끝 + 4 ~ 170 | 제목 띠 4 + 줄 3.6 | `design.defining_features`(★ 먼저), `construction.finishing_and_pressing`, `sample.precedence`, `pom.measuring_condition` 순 |
| 8 | 원단·부자재 | 10–162 | 170–194 | 제목 띠 4 + 머리 4 + 4행 × 4 | 열: `bom.item_id_and_type` 16 · `bom.description_and_ref` 30 · `bom.supplier` 22 · `bom.composition_weight` 22 · `bom.size_and_spec` 18 · `bom.colour` 16 · `bom.placement` 28 |
| 9 | 수정 내용 | 162–287 | 170–194 | 제목 띠 4 + 줄 3.6 | 미해결 `review.comments`(ID 지칭) + 최신 `issue.revision_log` 요약 |
| 10 | 바닥 | 10–287 | 194–200 | 6 | 품번·버전·상태 왼쪽, 쪽 번호 n/N 오른쪽 |

**헤더 정보 4행 × 6칸 ↔ field_key**

| 행 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 1 | `brief.brand` | `brief.season` | `brief.style_no` | `brief.style_name` | `brief.category` | `brief.version` |
| 2 | `sample.sample_request_no` | `sample.stage_and_round` | `brief.gender_and_age_group` | `size.base_size` | `size.size_range` | `size.fit_and_ease` |
| 3 | `bom.description_and_ref` (겉감 행) | `bom.composition_weight` (겉감 행) | `colour.colourway` | `sample.factory_contact` | `brief.target_market` | `sample.dates` (납기) |
| 4 | `grading.pattern_maker` | `pom.measuring_condition` | `size.stretch_class` | `label.origin_and_responsible_party` | `flat.scale_note` | 상태 = `style_versions.status` (DB 열) |

**SIZE SPEC 열 (폭 mm)**: 코드 7 (`pom.pom_list` 문자) | 측정 부위 36 (POM 라벨 KO/EN) | 허용 ± 10 (`pom.tolerance`) | 사이즈 열 × 9 (`size.size_range` 순서, 기준 사이즈 = `pom.base_size_value`, 나머지 = 기준값 + `grading.grade_rules` 계산) | 편차 9 (`grading.grade_rules`, 사이즈 간 Δ) | 측정 방법 = 나머지 폭 (`pom.how_to_measure`).
- 사이즈 열 ≤ 5: 측정 방법 열 ≥ 18 mm 유지. 6~7: 측정 방법 열을 빼고(→ P4) 사이즈 열 7개까지(7 + 36 + 10 + 63 + 9 = 125). 8개 이상: 기준 사이즈 ±3 범위만 싣고 "전체 사이즈 → P4".
- 값 없음 = 빈 칸(0으로 채우지 않음). `pom.fixed_poms` 행은 편차 칸에 "고정".

**넘침 규칙 (MAIN은 한 장 고정, 칸 크기를 늘리지 않는다)**

| 칸 | 최대 | 넘치면 |
|---|---|---|
| SIZE SPEC 행 | 19 (셔츠 기본 19개 = 꼭 맞음) | 18행 + 마지막 행 "외 n개 POM → P4" |
| 주의사항 | 7줄 | 6줄 + "외 n건 → P3" |
| 원단·부자재 | 4행 | 3행 + "외 n건 → P2" |
| 수정 내용 | 5줄 | 4줄 + "외 n건 → P10" |
| DETAIL 콜아웃 | 8개 | ★ 먼저, 나머지는 번호 점만 찍고 글자는 P1 |
| 헤더 값 | 1줄 | 글자 크기 1.9 → 1.4 mm까지 줄이고, 그래도 넘치면 말줄임 "…" + 전체 값은 해당 쪽 |

**표시 규칙**: 라벨 칸 회색(#f2f2f2) 배경, 값 칸 흰색. 라벨은 칸 폭에 맞춰 1.2 mm까지 줄인다(넘침 금지). 필수 필드가 비면 빨간 테두리(미리보기만, PDF에는 빈 칸), 기본 상태가 공장제안/보류인 값은 회색. DETAIL 지시선은 대상 x마다 수직선(서로 교차 없음, DR-23), 글자는 도식 위쪽 바깥.

**KO/EN 전환 (22-4)**: 라벨은 `field_definitions.label`의 `{ko,en}`, 고정 문자열(영역 제목·SPEC 머리·결재칸)은 i18n 키 `sheet.main.*`. `ko` = 국문 1줄, `en` = 영문 1줄, `ko+en` = 국문(1.55 mm) 위 + 영문(1.1 mm, 회색) 아래 2줄. 값은 22-4 규칙(자유 텍스트 KO/EN 두 줄). 그리드 좌표는 언어와 무관하게 같다.

**DETAIL 축척 계산 (셔츠 기본값, 1:10이 안 되는 근거)**
- 한 뷰 137.5 cm → 1:10 = 137.5 mm. 앞·뒤 + 간격 6 = 281.0 mm > DETAIL 152 mm(그리고 > 틀 277 mm). a_min 40.8°로 내려도 130.65 cm → 267.3 mm. 소매 없는 몸판만 2 × 56 = 112 mm.
- 1:15 → 2 × 91.7 + 6 = 189.4 mm > 152 → 안 됨. **1:20 → 2 × 68.8 + 6 = 143.5 mm ≤ 152 → 됨** (좌우 4.25 mm. 도식 세로 39.5 mm라 콜아웃 공간은 도식 위 약 27 mm, 아래 약 36 mm).
- 티셔츠 1:20 → 2 × 44.1 + 6 = 94.1 mm (좌우 여유 28.95 mm) → 들어감. 샘플 `_review/P1_main_sheet_sample_tshirt.pdf`.
- **품목 공통 규칙 (Q1-b 결정)**: MAIN DETAIL은 품목과 무관하게 항상 1:20. 필요 폭 2 × W × 0.5 + 6 > 152 mm 또는 높이가 칸을 넘으면 축척을 바꾸지 않고 `MAIN_DETAIL_OVERFLOW`(error, MAIN 내보내기 차단, 필요 폭 표시). 예: 셔츠 템플릿 최대값(가슴 단면 90, 밑단 100, 어깨 70, 소매 90 cm, 각도 80°) → 한 뷰 247.3 cm, 필요 253.3 mm → 오류. P1은 품목 공통 1:10, 배치는 22-3.
- 그래서 MAIN DETAIL = 1:20 개요, 실제 비율 도식은 P1(1:10, 22-3)과 디테일 확대 뷰가 맡는다 (Q1-b 결정됨 2026-10-28: MAIN 1:20 + P1 1:10. 품목 공통으로 MAIN은 항상 1:20, 안 들어가면 `MAIN_DETAIL_OVERFLOW` error).

**field_definitions에 없는 칸 (추가 필요 — 이번에 만들지 않음)**
1. 작업 시 주의사항 전용 자유 텍스트(공장용 작업 메모). 지금은 위 4개 필드를 모아서 채움 — 추가 필요 여부 결정 필요.
2. BOM 행의 겉감/안감/부자재 구분 코드: `bom.item_id_and_type`이 string이라 헤더 "겉감 행"을 고를 규칙이 없음 → enum 값 정의 추가 필요.
3. 문서 작성일: `issue.sign_off`(signature[3])에 날짜가 들어가는지 6장에 정의 없음 → 확인 필요.

## 23. 다국어 (KO/EN) (R21)

### 23-1. 두 가지 언어 설정
- `ui_locale` (profiles): 화면 언어. 상단 바 토글로 즉시 전환, 새로고침 없음.
- `doc_locale` (내보내기 요청마다): 산출 문서 언어 ko / en / ko+en. 스타일별 기본값 = 공장 언어.

### 23-2. 키 규칙
- 파일: `messages/ko.json`, `messages/en.json`. 네임스페이스: `common`, `editor`, `steps`, `field.<field_key>.label|help`, `param.<template>.<key>`, `status`, `rag`, `rule.<rule_id>`, `error.<CODE>`, `export.<page>`.
- 템플릿·규칙·용어집의 라벨은 DB `{ko,en}` jsonb에서 읽는다 (메시지 파일에 복제하지 않음).
- 숫자·날짜: `Intl.NumberFormat`, 단위는 항상 cm (inch 표시는 Q9 결정 후 보기 전용 환산).
- CI: 두 메시지 파일의 키 집합 같음, 빈 문자열 없음, ICU 자리표시자 일치. 실패 시 빌드 실패.

### 23-3. 자유 텍스트 번역
- 입력 칸은 문서 언어 설정에 따라 KO, EN 두 칸을 보여 준다 (스타일 판매국·공장이 모두 KR이면 KO만).
- EN이 빈 필드: 선택 필드면 amber, 필수 필드면 공장 국가 ≠ KR일 때 red (발행 차단).
- 기계 번역 버튼(MAY, Q3): 번역문은 `source = 'ai'`로 저장하고 "기계 번역" 배지. 확인 전에는 amber.
- 통제 어휘(상태, 선택지, 섬유명, 국가, 취급 기호)는 번역 입력 없이 자동 전환.
## 24. 메인 화면 컴포넌트 트리 (R16~R18)

```text
app/(app)/styles/[styleId]/edit/page.tsx  (서버: 버전 로드 → EditorProvider)
└─ EditorPage
   ├─ TopBar
   │  ├─ StyleTitle (품번·품명, 인라인 수정)
   │  ├─ VersionBadge (v1.1 · DRAFT/ACTIVE_APPROVED)
   │  ├─ SaveIndicator (저장됨 / 저장 중 / 오류)
   │  ├─ UndoRedoButtons
   │  ├─ LocaleToggle (KO | EN)                 ← ui_locale
   │  ├─ DocLocaleSelect (ko / en / ko+en)       ← 내보내기 기본값
   │  ├─ PreviewButton, ExportMenu, SubmitApproveButton
   ├─ LeftNav
   │  ├─ StepTabs (01~16: 번호, 이름, RagDot)
   │  └─ SectionLinks (P0~P10)
   ├─ CenterPane  (상태 기계: EMPTY → UPLOADING → ANALYSING → READY → GENERATED / ERROR_* / INVALID)
   │  ├─ UploadDropzone (EMPTY) ── "이미지 없이 시작" 링크
   │  ├─ UploadProgress (UPLOADING)
   │  ├─ AnalysisOverlay (ANALYSING: 원본 + 스캔 표시 + 건너뛰기)
   │  ├─ SourceImageThumb (READY/GENERATED: 접힌 원본, 겹쳐 보기 토글)
   │  ├─ ViewTabs (앞 / 뒤 / 디테일 / 배색)
   │  ├─ FlatCanvas  (SVG, viewBox = cm, pan/zoom)
   │  │  ├─ FlatLayer × layer (outline, seam, topstitch, …)  ← memo(pathId, d)
   │  │  ├─ ClosureLayer (단추·지퍼·단추구멍)
   │  │  ├─ PomOverlay (측정선, 포커스 행 강조)
   │  │  ├─ CalloutLayer (번호·지시선)
   │  │  ├─ SourceImageUnderlay (선택, 30 %)
   │  │  └─ InvalidBanner (INVALID: "입력값 오류 n건")
   │  ├─ ScaleBar ("인쇄 시 1:10", 실제 0~10 cm)
   │  └─ ZoomControls (맞춤, 100 % = 인쇄 크기, ±)
   ├─ RightPanel  (세로 스크롤, 폭 380)
   │  ├─ TemplatePicker (카테고리 → 템플릿, AI 후보 표시)
   │  ├─ BaseSizeSelect (사이즈 체계 · 기준 사이즈)
   │  ├─ ParamGroupList
   │  │  └─ ParamGroup (① 몸판 …, 접기/펼치기, 그룹 완료 수)
   │  │     └─ ParamRow  "[A] 총장 : [ 72.0 ] cm"
   │  │        ├─ NumberBadge (POM 문자 / 콜아웃 ID)
   │  │        ├─ DualLabel (UI 언어 라벨 + 툴팁: 다른 언어·현장 용어·정의)
   │  │        ├─ ValueInput (number | count | angle | select | toggle; 단위 접미사)
   │  │        ├─ ConfidenceBadge (AI 상/중/하)
   │  │        ├─ StatusSelect (확정/공장제안/보류/해당없음)
   │  │        ├─ LockPin (AI 재분석 시 덮어쓰기 방지)
   │  │        └─ FieldError (KO/EN 메시지)
   │  ├─ ConstraintSummary (정합성 경고 n, 도식 규칙 위반 n)
   │  └─ GenerateButton (하단 고정: 생성 / 다시 생성, 비활성 사유 툴팁)
   └─ StepDrawer  (STEP 05~16 패널: PomTable, BomTable, SeamSpecTable, LabelSpecForm, … 오른쪽 패널 자리를 탭으로 전환)
```

**상태 저장소 (zustand)** `editorStore`: `{template, params, paramMeta, geometry, ruleResults, selection, focusParam, undoStack, redoStack, uiState, dirtyKeys}`. 액션: `setParam`, `setMeta`, `generate`, `undo`, `redo`, `focusParam`, `selectPath`. 기하 계산은 `flat-engine`을 부르는 셀렉터 밖 액션에서만 한다.

**단축키**: Tab/Shift+Tab 다음·이전 행, ↑/↓ 값 ± step (Shift = ×10), Enter 다음 행, Ctrl/Cmd+Z·Shift+Z, Ctrl/Cmd+Enter 생성, F 맞춤 보기.
## 25. 사용자 스토리 (Given / When / Then)

| ID | 스토리 | 수용 조건 |
|---|---|---|
| US-01 | 이미지 없이 셔츠 도식 만들기 | **Given** 새 스타일(셔츠)의 EMPTY 화면 **When** "이미지 없이 시작" → 템플릿 "기본 셔츠" → 생성 **Then** 2초 안에 앞·뒤 벡터 도식이 캔버스에 뜨고 오른쪽 모든 행에 예시 기본값과 상태 "공장제안"이 보인다 |
| US-02 | 5 cm → 4 cm 즉시 반영 | **Given** 생성된 셔츠, 커프스 높이 6.5 cm **When** 값을 4로 바꾼다 **Then** 100 ms 안에 앞·뒤 커프스가 짧아지고 소매 길이 총합(F)은 유지되며 POM H 표가 4.0으로 바뀐다 |
| US-03 | 되돌리기 | **Given** US-02 직후 **When** Ctrl+Z **Then** 커프스 6 cm로 돌아가고 도식도 돌아간다. Ctrl+Shift+Z로 다시 4 cm |
| US-04 | 범위 밖 입력 | **Given** 총장 행 **When** 300 입력 **Then** 행이 빨간 테두리 + "총장은 40~120 cm 사이여야 합니다", 캔버스는 마지막 정상 도식 유지 + 빨간 띠, 생성 버튼 비활성 |
| US-05 | 이미지 업로드와 AI 추정 | **Given** 셔츠 일러스트 PNG **When** 가운데에 끌어다 놓는다 **Then** 업로드 → 분석 오버레이 → 행이 노란 배경 추정값과 신뢰도 "하"로 채워지고, 이미 직접 고친 행은 바뀌지 않는다 |
| US-06 | 행 ↔ 도식 연결 | **Given** 생성된 도식 **When** "소매 길이" 행에 포커스 **Then** 캔버스에서 소매 길이 측정선이 파랗게 강조. 캔버스의 포켓 클릭 → 포켓 그룹으로 스크롤 |
| US-07 | A4 축척 출력 | **Given** 승인된 셔츠·티셔츠(기본값) **When** PDF(국내 4장) 내보내기 **Then** P0 MAIN은 A4 가로, DETAIL에 "SCALE 1:20"과 10 mm 막대, P1은 A4(셔츠 세로 위아래, 티셔츠 가로 나란히)에 "SCALE 1:10"과 10 mm 막대가 있고, 자동 검사에서 두 막대 모두 28.346 pt ± 0.1, P1 POM A 보조선 = A × 72 / 25.4 pt ± 0.5. DETAIL에 안 들어가는 템플릿 값이면 `MAIN_DETAIL_OVERFLOW` |
| US-08 | 영어 화면 | **Given** 한국어 화면 **When** EN 토글 **Then** 모든 라벨·버튼·오류 문구가 영어로, 입력값은 그대로. 라벨 툴팁에 한국어 표시 |
| US-09 | 영어 작업지시서 | **Given** 공장 국가 VN **When** 내보내기 창을 연다 **Then** 문서 언어 기본값이 EN이고, EN 텍스트가 비어 있는 필수 필드 목록이 보이며 빨강이 있으면 공장용 내보내기가 막힌다 |
| US-10 | 미국 표시 규정 차단 | **Given** 판매국 US, 섬유 "LYCRA 5% / Cotton 95%" 순서 **When** 공장용 내보내기 **Then** 422, 위반 2건(순서, 상표명 단독)이 해당 필드 링크와 함께 표시. "Cotton 95%, Spandex (LYCRA) 5%"로 고치면 통과 |
| US-11 | 승인과 단일 활성 버전 | **Given** v1.1 ACTIVE_APPROVED, 수정 DRAFT **When** 승인 **Then** 새 버전 v1.2가 ACTIVE_APPROVED, v1.1은 SUPERSEDED, 공장용 화면에는 v1.2만 |
| US-12 | 감사 로그 | **Given** DRAFT에서 소매 길이 60→58 **When** 이력 아이콘 **Then** `flats.params.sleeve_length 60 → 58, 사용자, 시각, 사유`가 보인다 |
| US-13 | SOP 자동 문장 | **Given** 옆선 봉제 사양(쌈솔, 401, SPI 12, 시접 1, 상침 0.6×2) **When** 저장 **Then** KO/EN SOP 문장이 자동 생성되고 빈 칸(바늘)은 문장에서 빠진다 |
| US-14 | 신호등과 발행 | **Given** 보류 필드에 담당·마감이 없음 **When** STEP 16 점검 **Then** 해당 STEP 빨강, 발행 버튼 비활성 + "빨강 1건" 링크 |
| US-15 | 승인 버전 잠금 | **Given** ACTIVE_APPROVED 버전 **When** API로 필드 수정 시도 **Then** 409 `VERSION_LOCKED`, DB 트리거도 거부 |
| US-16 | DR 규칙 | **Given** 셔츠 생성 **When** 버튼 수 7→12, 단추 지름 3 cm **Then** 정합성 경고 "단추 간격이 너무 좁습니다"(warning), 단추는 모두 CF 위(\|x\| < 0.01) |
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
| T24 | 내보내기 스파이크 | pdfkit + svg-to-pdfkit로 P0 MAIN 1쪽(1:20) + P1 1쪽(1:10): 파선, 베지어, Noto Sans KR | 두 막대 28.346 pt ± 0.1 통과, 시각 검토. 실패 시 대안 결정 기록 | T11 | M |
| T25 | 용지 배치 엔진 | 22-3 규칙(P1 1:10, A4 ①~⑤), 22-6 MAIN 그리드(DETAIL 1:20), 뷰 배치, 콜아웃 영역 | 셔츠 P1 → A4 세로 위아래, 티셔츠 P1 → A4 가로 나란히, 셔츠·티셔츠 MAIN DETAIL 1:20 들어감, 넘치는 픽스처 → `MAIN_DETAIL_OVERFLOW` | T24 | M |
| T26 | 페이지 템플릿 | P0~P10, 표제부·결재란, 워터마크, ko/en/ko+en | 쪽별 골든 PNG(허용 차 1 %) | T25, T22 | L |
| T27 | 내보내기 API | A21, A22, 422 차단, 파일명 규칙, 저장 | US-07, US-09, 422 페이로드 스키마 테스트 | T26, T23 | M |
| T28 | 버전·승인 | A19, A20, 결재 서명, 단일 활성, 버전 비교 | US-11, US-15 | T23 | M |
| T29 | 감사 로그 화면 | A23, 필드 이력, 합치기 규칙(60 s) | US-12 | T28 | S |
| T30 | 코멘트·실측 | A26, 샘플 실측 → 차이·OK/NG | 실측 입력 → 차이 계산 테스트 | T21 | M |
| T31 | 관리자 설정 | A24, 규칙·설정 표 편집(owner), verified 배지 | 규칙 수정 → 다음 검사에 반영 | T23 | M |
| T32 | 마감 품질 | 접근성(키보드·대비), 오류 경계, 빈 상태 문구, 성능 측정, 배포(Vercel + Supabase) | Lighthouse 접근성 ≥ 90, 27장 전체 통과, 프로덕션 스모크 | 전체 | M |
## 27. 테스트 계획

| 종류 | 도구 | 범위 | 기준 |
|---|---|---|---|
| 단위 | Vitest | 식 파서, 그래프, 기하(대칭·오프셋·길이), SOP 빌더, 단위 환산, zod 스키마, 규칙 연산자 | 엔진 패키지 커버리지 ≥ 90 % |
| 골든 SVG | Vitest 스냅숏 | 템플릿 × 기본값 + 고정 시드 값 5세트 | 문자열 일치 (좌표 소수 3자리 고정) |
| 퍼즈 | Vitest + 시드 난수 | 템플릿별 범위 안 무작위 값 100세트 | 예외 0, NaN 0, 교점 실패는 `GEOM_NO_INTERSECTION` violation, DR error는 제약 위반으로만 |
| 도식 규칙 | Vitest | DR-01~24 통과·실패 픽스처 | 규칙마다 최소 1 통과 + 1 실패 |
| PDF 축척 | Vitest + pdfjs-dist | MAIN(1:20) 막대 28.346 pt ± 0.1, P1(1:10) 막대 28.346 pt ± 0.1, P1 POM A 마커 = A × 72 / 25.4 pt ± 0.5, 글꼴 내장 여부, MAIN 넘침 픽스처 → `MAIN_DETAIL_OVERFLOW` | 전부 통과 |
| 페이지 시각 | Playwright 스크린숏 / resvg PNG 비교 | P0~P10 ko, en, ko+en | 픽셀 차 ≤ 1 % |
| E2E | Playwright | US-01~16 | 전부 통과 (Chrome, Safari WebKit) |
| 성능 | Playwright + performance API | 파라미터 입력 → 그림 반영 200회 | p95 ≤ 100 ms, 풀이 p95 ≤ 10 ms |
| i18n | 스크립트 | 키 집합, 빈 값, 자리표시자, 하드코딩 한글 검출(컴포넌트 내 한글 리터럴 lint) | 0건 |
| RLS·DB | SQL 테스트(pgTAP 또는 supabase test) | 조직 격리, 역할별 쓰기, 승인 잠금, 단일 활성, 감사 트리거 | 전부 통과 |
| API 계약 | Vitest + zod | 18장 요청·응답 스키마, 422 페이로드 | 스키마 일치 |
| 보안 | 수동 + 자동 | 업로드 MIME 검사, 서명 URL 만료, 서비스 키 노출 없음 | 체크리스트 통과 |
## 28. 비기능 요구사항

| 영역 | 요구 |
|---|---|
| 성능 | 편집 화면 첫 로드 LCP ≤ 2.5 s (4G 기준 [설정값]), 실시간 재렌더 p95 ≤ 100 ms, 도식 생성 ≤ 2 s(AI 제외), PDF 전체 세트 ≤ 8 s |
| 정확도 | 기하 계산 오차 ≤ 0.01 cm, 출력 축척 오차 ≤ 0.1 pt(축척 막대), 표시 반올림 0.1 cm |
| 신뢰성 | 자동 저장 실패 시 로컬 저장(IndexedDB) 후 재시도, 데이터 손실 0. 낙관적 잠금 충돌 시 비교 화면 |
| 보안 | RLS 전 표, 서비스 키는 서버 전용, 업로드 형식·크기 검사, 서명 URL 10분, 감사 로그 수정 불가 |
| 개인정보 | 착용 사진의 얼굴은 분석 후 원본만 보관하고 외부 AI 전송 전 동의 문구 표시, 삭제 요청 시 30일 내 삭제 [설정값] |
| 접근성 | 키보드만으로 입력 목록 전체 조작, 대비 WCAG AA, 상태를 색 + 글자로 |
| 브라우저 | 최신 Chrome, Edge, Safari, Firefox. 데스크톱 1280 px 이상 우선, 태블릿은 보기 전용 (MVP) |
| 비용 | Vercel·Supabase 무료~기본 유료 단계로 시작. AI 호출은 스타일당 일 상한, 월 예산 상한 (Q4) |
| 운영 | 오류 추적(Sentry 무료 단계 또는 Vercel 로그), 일 1회 DB 백업(Supabase), 규칙 팩 변경 이력 |
| 확장 | 템플릿은 JSON 추가만으로 늘릴 수 있어야 함(코드 변경 없이). 공장 포털·플러그인·PLM용 컬럼과 API 버전(`/api/v1`) 대비 |
## 29. 지표, 위험, 팀 역할 (v1 유지·보완)

**성공 지표 (MVP 출시 후 3개월에 측정, 목표치는 기준선 측정 후 확정)**
- 새 스타일 → 첫 도식 생성까지 걸린 시간 (목표 10분 이내 [내부 기준])
- 공장 질문(RFI) 건수 / 스타일, 샘플 회차 수 (v1 지표 유지)
- 발행 시 빨강 0 비율, 승인 후 수정 횟수
- 통합 보고서의 "샘플링 비용 30~50 % 절감"은 근거가 없어 목표가 아닌 측정 대상 [확인 필요]

**주요 위험**

| 위험 | 대응 |
|---|---|
| 템플릿 2종으로는 실제 디자인 다양성을 못 담음 | 2차 템플릿 확장 + 사용자 정의 필드 + 원본 이미지 겹쳐 보기, 템플릿 JSON 작성 가이드(16-3) |
| AI 추정 오차 | 참고값 원칙, 신뢰도 상한, AI 없이도 전 기능 |
| 1:10이라도 품이 넓거나 긴 옷이 A4를 넘침 / MAIN DETAIL 1:20에도 안 들어감 | P1은 22-3 순서(세로 전환 → 위아래 → 1뷰/쪽 → 분할), MAIN은 `MAIN_DETAIL_OVERFLOW` 오류로 알림 (축척 유지) |
| 규정 변경·오해석 | 규칙 팩 버전·출처·확인일, verified 플래그, 법률 자문 아님 고지 |
| PDF 라이브러리 충실도 | T24 스파이크, 대안 경로 준비 |

**팀 역할 (v1 유지)**: PO(Arbe) — 우선순위·승인 / 의류 기술 담당 — 템플릿 치수 체계·DR 검토·용어집 / 프론트엔드 — 편집기·캔버스 / 엔진 — flat-engine / 백엔드 — DB·API·규칙 엔진·내보내기 / 디자이너 — 종이 UI. 코딩 에이전트를 쓸 때는 26장 카드를 그대로 작업 단위로 준다.
# 부록

## 부록 A. 통합 보고서 주장 검증 결과
원칙: 1차 출처(eCFR, ISO·ASTM 공식 소개)로 확인한 것만 사실로 썼다. 확인 못한 수치는 제품 기능에 박지 않고 [확인 필요] 또는 관리자 설정 표로 옮겼다.

| # | 보고서 주장 | 판정 | PRD 처리 |
|---|---|---|---|
| A-1 | 자동화로 샘플링 비용 30~50 % 절감 | 근거 없음 | 목표가 아닌 측정 지표 [확인 필요] (29장) |
| A-2 | ISO 4916 "Class 18" | 정정: ISO 4916은 클래스 1~8, 표기는 5자리(클래스 + 재료 배치 01~99 + 바늘 위치 01~99) [S43] | 정규식 `^[1-8]\.[0-9]{2}\.[0-9]{2}$` |
| A-3 | ISO 4915 "100600" | 정정: 100~600 클래스, 3자리 스티치 번호(301, 401, 504 …) [S44] | 정수 + 참조 표 |
| A-4 | 울 "Part 315", 모피 "Part 300" | 정정: 울 = 16 CFR Part 300, 모피 = Part 301 [S41][S42] | 섬유 조성으로 판별, info 규칙 |
| A-5 | 위반 벌금 "$43,792 (2024)" | 정정: 16 CFR 1.98 FTC Act 5(m)(1)(A) 민사 벌금은 2024년 $51,744, 2025-01-17부터 $53,088. TFPIA 위반에 그대로 적용되는지는 [확인 필요] [S50] | 제품에 금액 표시 안 함 |
| A-6 | 상표명 "Lycra"는 교체·차단 | 정정: 303.17은 일반명과 같은 크기로 바로 붙여 쓰면 상표 사용 허용 [S49] | 차단 대신 일반명 병기 요구 |
| A-7 | 5 % 미만 스판덱스 예외 | 정정: 303.3 예외는 기능적 의미가 분명한 섬유에 한함(스판덱스는 예시) | 플래그 + 이유 입력 (warning) |
| A-8 | "Made in USA는 all or virtually all" | 정정: 섬유 규칙 303.33(a)(2)는 미국산 원료로 미국에서 완전히 생산된 경우. 그 밖은 (a)(3)·(a)(4) 한정 표현 | US-303-33-USA |
| A-9 | "Imported", "Made in Asia" 차단 | 확인: 303.33(a)(1), (c), (e) — 국가명 필수, 영문. "Made in EU"도 미국 표시로는 불가 | 채택 |
| A-10 | 목 라벨 "NECK_INSIDE_CENTER_FRONT"만 허용 | 부분 정정: 303.15(b)는 목 안쪽 중앙 라벨 또는 그 가까이 붙은 다른 라벨도 허용, 원산지는 앞면, 섬유·RN은 다른 라벨 가능 | 위치 열거형 확장 |
| A-11 | 양말 303.15(d) HTS 목록 | 확인: 2003-09-01 시행 HTS 기준 목록, 여러 종류 혼합 포장은 예외 | warning 규칙 |
| A-12 | 섬유 합계 100.00 | 데이터 규칙으로 타당. 표시 허용 오차는 미국 3 %p(303.43), 한국은 정수 표시, 일본은 별도 허용차 [확인 필요] | 합계 검사 + 시장별 정보 |
| A-13 | SPI 4~20 정규식 | 표준 근거 확인 못함 | [설정값] 기본값으로만 |
| A-14 | 시험 수치(45/30/58 lbs, 450 vs 175 cycles, 신율 35 %, 10,000 mm, 22 mm 테이프, 공임 +30/+40 %, 리드타임 +3일) | 출처 확인 못함 | 제외 |
| A-15 | GSM → 봉제 강도(150/250/400 g/m² 구간 N 값) | 출처 미확인, 구간 빈틈(120~150, 250~300) | 빈 설정 표, warning만 (20-2) |
| A-16 | 시험 조건 21 °C / 65 % RH, 시료 5개 | 정정·보완: ASTM D1776 21 ± 2 °C / 65 ± 5 % RH, ISO 139 20 ± 2 °C / 65 ± 4 % RH. 시료 수는 시험법별(D1683 방향별 5개) [S45][S46][S48] | 메타데이터 |
| A-17 | 표준 역할 | 보완: ASTM D6193은 봉제 실무(practice) 표준, ISO 13935-2는 그랩법 봉제 강도, AATCC TM127은 원단 내수압 시험 [S51][S47][S52] | 참고 표기 |
| A-18 | 기계 모델(Juki DDL-8700, Pegasus M900, Yamato FD-62, Brother T-8422, Juki DNU-1541 등) | 예시일 뿐 요구사항 아님 | `machine_example` 자유 텍스트 |
| A-19 | 봉제 7종의 ISO 클래스 | 부분 정정: 쌈솔 = 2, 감싸기 = 3, 통솔 "Enclosed" 클래스는 없음(1의 변형 추정) [확인 필요], 접착·실링은 ISO 4916 범위 밖, 플랫록은 600 클래스 스티치(607) [확인 필요] | 20-1 프리셋 verified 플래그 |
| A-20 | SOP 문자열 10개 필드 연결 | 채택 (언어별 템플릿, 빈 필드 건너뜀) | 20-3 |
| A-21 | ACTIVE_APPROVED만 표시·출력 | 채택 (공장용) | 21장 |
| A-22 | RN "6자리" | [확인 필요] | 정규식 설정값 `^[0-9]{5,6}$` |
## 부록 B. Arbe에게 묻는 질문 (기본값으로 진행 가능)
각 질문의 "기본값"은 답이 오기 전 코딩 에이전트가 쓰는 임시 결정이다 (11장 지침 10).

| Q | 질문 | 기본값 (임시) | 영향 |
|---|---|---|---|
| Q1 | (결정됨 2026-10-28) 원 질문: 1:5 도식 시트의 기본 용지·넘침 처리. 결정: 인쇄물 A4 전용, P1 앞·뒤 1:10 정축척, 디테일 확대 뷰 필수. 1:5는 이 결정으로 대체 | — | 15-2, 22장 |
| Q1-b | (결정됨 2026-10-28, Arbe) P0 MAIN 시트 DETAIL은 1:20 유지(축척 막대 표기), 정축척은 2쪽 P1 1:10. 품목 공통: MAIN은 항상 1:20, 안 들어가면 `MAIN_DETAIL_OVERFLOW` 오류 | — | 15-2, 22-3, 22-6 |
| Q2 | 셔츠·티셔츠 다음 템플릿 순서 (블라우스, 원피스, 스커트, 팬츠, 재킷 …) | 블라우스 → 스커트 → 팬츠 | 2차 범위 |
| Q3 | 영어 자유 텍스트는 직접 입력만? 기계 번역 버튼을 둘까? | 직접 입력 + 기계 번역은 2차 | 23-3 |
| Q4 | AI 공급자와 월 예산 상한 | 공급자 미정, mock으로 개발, 예산 상한 설정값 | 17장, T20 |
| Q5 | 버전 번호 규칙: major = 샘플 단계, minor = 승인마다 +1로 확정? | 21-2 규칙 | 21장 |
| Q6 | 미국 표시 규정 검사를 MVP에 넣을까? (판매국 US가 당장 필요한가) | 넣음 (US·KR 팩) | T23 |
| Q7 | 공장 포털(공장 계정·알림·확인 서명) 시점 | 2차 | 범위 |
| Q8 | 땀수 기본 단위: 국내 문서는 땀/cm, 영문은 SPI로 표시해도 되나? SPI 기본 범위 4~20 유지? | 예 | 19장, 20-3 |
| Q9 | inch 입력·표시가 필요한가? (해외 공장용) | 저장은 cm, inch는 2차 보기 전용 | 23-2 |
| Q10 | 첫 사용자는 Arbe 브랜드 내부인가, 처음부터 외부 판매인가? (v1 Q1) | 내부 우선, 조직 구조는 다중 조직 | 권한·요금 |
| Q11 | 입력 우선순위: 일러스트, 플랫레이, 착용 사진 (v1 Q3) | 일러스트 + 이미지 없이 생성 | 17장 |
| Q12 | 기준 인체 기본값과 유료 표준 사이즈표 구매 의향 (v1 Q4) | 예시 사이즈표 verified=false | size_charts |
| Q13 | "재봉선 길이"는 도식 상 길이로 충분한가 (v1 Q5) | 도식 상 길이 + 맞붙는 선 비교 | FR-09, 10 |
| Q14 | 출력 언어 추가(일·중·베트남어) 시점 (v1 Q7) | 2차 이후 | i18n 구조는 대비됨 |
| Q15 | 예산·일정·팀 구성 (v1 Q10) | 26장 카드 기준 1인 + 코딩 에이전트 | 일정 |
| Q16 | 업로드 디자인을 모델 개선에 쓰는 것 (v1 Q11) | 사용 안 함 (옵트인 2차) | 개인정보 |
| Q17 | 판매국 우선순위 KR, US 다음 JP와 EU 중 어디? (v1 Q13) | JP | 규칙 팩 |
| Q18 | 결재 흐름 3칸 고정 vs 브랜드별 (v1 Q14) | 3칸 고정 | 권한 |

v1 질문 중 v2에서 정리된 것: v1 Q8 출력 기본값(→ 표 쪽 A4, 도식 쪽 Q1), Q9 표준 v1 스키마 채택(→ 채택해 6장에 반영), Q12 선 굵기 단위(→ 인쇄 mm로 통일, 15-3), Q6 공장 회신(→ Q7로 이어짐).
## 부록 C. 참고 자료

| ID | 자료 | URL |
|---|---|---|
| TIP | 첨부 PDF "TIPS: The Correct Flat Drawing" 3쪽 (Arbe 제공) | 파일 첨부 |
| 통합 보고서 | 「작업지시서 자동화 툴 개발을 위한 요구사항 정의 및 국내외 규격 통합 보고서」 (Arbe 제공) | 대화 첨부 |
| S1 | Cynida, Garment Sample Request Form: What to Send Before Sample Making Starts | https://www.cynida.com/blog/clothing-sample-order-form |
| S2 | Cynida, Menswear Tech Pack Checklist: What to Include | https://www.cynida.com/blog/what-to-include-in-a-tech-pack |
| S3 | Cynida, Garment Pattern Making & Grading: Buyer Guide | https://www.cynida.com/blog/production-pattern-making-and-grading |
| S4 | Cynida, Sample-to-Bulk Quality Control: 6 Release Gates | https://www.cynida.com/blog/sample-to-bulk-control |
| S5 | Techpacker, 12 Types of Garment Samples You Should Know About | https://techpacker.com/blog/manufacturing/12-types-of-garment-samples-you-should-know-about-for-apparel-production/ |
| S6 | 세경실업, 의류 작업지시서 작성법 5가지 | https://www.sekyungapparel.com/journal/apparel-work-order-sheet-guide |
| S7 | 세경실업, 의류 원가 계산, 판매가 정하기 전 넣어야 할 5가지 항목 | https://www.sekyungapparel.com/journal/apparel-cost-calculation-guide |
| S8 | Faddit, Tech Pack 모드: 작업지시서 완성하기 (국내 유사 서비스) [검색] | https://faddit.co.kr/content/service-guide/tech-pack-%EB%AA%A8%EB%93%9C-%EC%9E%91%EC%97%85%EC%A7%80%EC%8B%9C%EC%84%9C-%EC%99%84%EC%84%B1%ED%95%98%EA%B8%B0 |
| S9 | 클린폼 / 공폼 의류 작업지시서 양식, 네이버 블로그 denim_23 작업지시서 쓰는 방법 [검색] | https://cleankr.com/business/clothing-work-order ; https://m.blog.naver.com/denim_23/223317249691 |
| S10 | GarmentSpec, Fashion Flat Sketch: Rules, Conventions & Examples | https://www.garmentspec.com/blog/fashion-flat-sketch-rules/ |
| S11 | Points of Measure, Introduction to Technical Flats [검색] | https://www.pointsofmeasure.com/tutorials-education/2019/4/3/introduction-to-technical-flats-part-3-of-10 |
| S12 | Techpacker, Ultimate Guide to Product Development in Fashion; Arcus Apparel, Clothing Industry 101 [검색] | https://techpacker.com/blog/design/the-ultimate-guide-to-product-development-in-fashion/ ; https://www.arcusag.com/clothing-industry-101-from-design-to-production/ |
| S13 | クロップオザキ &CROP, 縫製仕様書とは (2024-07-26 更新) | https://media.cropozaki.com/solution/sewinginstruction/ |
| S14 | アパレルODM HUB, 縫製仕様書(指図書)の作り方 [검색] | https://apparel-odm-hub.com/blog/apparel-spec-sheet-howto-2026 |
| S15 | HYDNSTUDIO 작업지시서·현장용어 가이드; 한국의류산업협회 봉제용어 순화집 [검색] | https://hydnstudio.co.kr/Archive1 ; https://www.ksct.or.kr |
| S16 | 국가기술표준원, 안전기준준수 제도 안내 [검색] | https://kats.go.kr/content.do?cmsid=553 |
| S17 | 안전기준준수대상 생활용품 안전기준 부속서 1 가정용 섬유제품 (법제처 첨부) [검색] | https://www.law.go.kr/LSW/flDownload.do?flSeq=155688045 |
| S18 | e나라 표준인증, KS K 0051 (성인 여성복 치수), KS K 0021 (취급 표시 기호) [검색] | https://standard.go.kr/KSCI/standardIntro/getStandardSearchView.do?ksNo=KSK0051 ; https://standard.go.kr/KSCI/standardIntro/getStandardSearchView.do?ksNo=KSK0021 |
| S19 | 중앙일보, 키 155㎝ 가슴둘레 85㎝ 끝 숫자 조합이 55 | https://www.joongang.co.kr/article/21831165 |
| S20 | eCFR, 16 CFR 303.16 (Textile Fiber Products Identification Act 규칙) | https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-303/section-303.16 |
| S21 | FTC, Care Labeling Rule 16 CFR 423; eCFR 423.1 [검색] | https://www.ftc.gov/legal-library/browse/rules/care-labeling-textile-wearing-apparel-certain-piece-goods ; https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-423 |
| S22 | CPSC, Clothing FAQ; Tracking Label Business Guidance [검색] | https://www.cpsc.gov/FAQ/Clothing ; https://www.cpsc.gov/Business--Manufacturing/Business-Education/tracking-label |
| S23 | ASTM D5585-21 (Misses 00–20); ASTM D13.55 표준 목록 [검색] | https://store.astm.org/d5585-21.html ; https://www.astm.org/membership-participation/technical-committees/committee-d13/subcommittee-d13/jurisdiction-d1355 |
| S24 | 消費者庁, 繊維製品品質表示規程 (令和6年12月25日改正); 繊維製品の表示について; FAQ [검색] | https://www.caa.go.jp/policies/policy/representation/household_goods/law/law_04.html ; https://www.caa.go.jp/policies/policy/representation/household_goods/guide/fiber/fiber_show.html ; https://www.caa.go.jp/policies/policy/representation/household_goods/faq/faq_02.html |
| S25 | カケンテストセンター, 衣料サイズのJIS改正 (2023-03-20) 및 JIS L 4005:2023 抜粋; 全日本婦人子供服工業組合連合会 [검색] | https://www.kaken.or.jp/topics/detail/435 ; https://www.kaken.or.jp/learn/detail/63 ; https://www.jwca.or.jp/qa/size/ |
| S26 | Regulation (EU) No 1007/2011, Art. 14·16 | https://www.legislation.gov.uk/eur/2011/1007/article/14 ; https://eur-lex.europa.eu/eli/reg/2011/1007/oj |
| S27 | Regulation (EU) 2023/988 General Product Safety Regulation, Art. 9 [검색] | https://eur-lex.europa.eu/eli/reg/2023/988/oj/eng |
| S28 | ECHA, REACH Annex XVII Entry 43 (azo dyes); Miljøstyrelsen 섬유 규제 물질 [검색] | https://echa.europa.eu/documents/10162/bd51087b-9917-b018-69ac-d7594315e2a9 ; https://mst.dk/erhverv/sikker-kemi/kemikalier/fokus-paa-saerlige-produkter/tekstiler/kemiske-stoffer-hvilke-regler-gaelder-for-tekstiler/regulerede-kemiske-stoffer-i-tekstiler |
| S29 | EN 13402-3:2017 (iTeh 소개), BSI EN 13402 시리즈 [검색] | https://standards.iteh.ai/catalog/standards/cen/6f32b946-60fb-4e0f-b355-1d999706a661/en-13402-3-2017 ; https://landingpage.bsigroup.com/LandingPage/Series?UPI=BS+EN+13402 |
| S30 | SGS, Release of Revised Textile Care Labeling Symbols: ISO 3758:2023 | https://www.sgs.com/en/news/2024/01/safeguards-17023-release-of-revised-textile-care-labeling-symbols-iso-3758-2023 |
| S31 | AQI Service, AQL Garment Inspection (ISO 2859-1 해설, 검사업체 자료) [검색] | https://aqiservice.com/acceptable-quality-level-aql-in-garment-inspection/ |
| S32 | Yarnstick, Colour Approval: Pantone, Lab Dips and Delta E | https://yarnstick.com/knowledge-base/sourcing/pantone-lab-dips-delta-e/ |
| S34 | Evaluation of automated anthropometrics produced by smartphone-based machine learning (PMC10442791) | https://pmc.ncbi.nlm.nih.gov/articles/PMC10442791/ |
| S35 | Inferring Body Measurements from 2D Images: A Comprehensive Review, Journal of Imaging (PMC12193998) | https://pmc.ncbi.nlm.nih.gov/articles/PMC12193998/ |
| S37 | Google AI Edge, MediaPipe Pose Landmarker guide [검색] | https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker |
| S41 | eCFR, 16 CFR Part 300 — Rules and Regulations under the Wool Products Labeling Act | https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-300 |
| S42 | eCFR, 16 CFR Part 301 — Rules and Regulations under the Fur Products Labeling Act | https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-301 |
| S43 | ISO 4916:1991 Textiles — Seam types — Classification and terminology (2022 확인) | https://www.iso.org/standard/10934.html |
| S44 | ISO 4915:1991 Textiles — Stitch types — Classification and terminology (2021 확인) | https://www.iso.org/standard/10932.html |
| S45 | ASTM D1776/D1776M-20(2024) Standard Practice for Conditioning and Testing Textiles | https://store.astm.org/d1776_d1776m-20r24.html |
| S46 | ISO 139:2005 (+Amd 1:2011) Textiles — Standard atmospheres for conditioning and testing | https://www.iso.org/standard/35179.html |
| S47 | ISO 13935-2 Seam tensile properties — Part 2: grab method (2014판, 2026판으로 대체) | https://www.iso.org/standard/88344.html |
| S48 | ASTM D1683/D1683M-22 Failure in Sewn Seams of Woven Fabrics | https://store.astm.org/d1683_d1683m-22.html |
| S49 | eCFR, 16 CFR Part 303 — TFPIA 규칙 (303.3, 303.7, 303.15, 303.16, 303.17, 303.33, 303.43) | https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-303 |
| S50 | eCFR, 16 CFR 1.98 Adjustment of civil monetary penalty amounts | https://www.ecfr.gov/current/title-16/chapter-I/subchapter-A/part-1/subpart-L/section-1.98 |
| S51 | ASTM D6193-16(2025) Standard Practice for Stitches and Seams | https://store.astm.org/d6193-16r25.html |
| S52 | AATCC TM127 Water Resistance: Hydrostatic Pressure Test [검색] | https://www.aatcc.org/ |
| S53 | Next.js 문서 (App Router, Route Handlers) | https://nextjs.org/docs/app |
| S54 | Supabase 문서 (Row Level Security, Storage signed URLs) | https://supabase.com/docs/guides/database/postgres/row-level-security |
| S55 | next-intl 문서 | https://next-intl.dev/docs |
| S56 | PDFKit / svg-to-pdfkit | https://pdfkit.org/ |
| S57 | resvg-js (@resvg/resvg-js) | https://github.com/thx/resvg-js |
| S58 | JSONLogic | https://jsonlogic.com/ |
| S59 | Techpackz, Shirt Tech Pack example (도식 앞·뒤, POM 표) | https://techpackz.com/examples/shirt-tech-pack |
| S60 | Techpackz, Classic Oxford Shirt Tech Pack PDF (size M POM·공차: 셔츠 기본값 출처) | https://techpackz.com/samples/classic-oxford-shirt-tech-pack.pdf |
| S61 | Orvis, Methods of Measuring (Nov 2010) — #37 CB 요크(목 봉제선 기준), #38 앞 요크(HPS 기준) | https://cdn.orvis.com/files/OrvisMethodsOfMeasuringNov10.pdf |
| S62 | White Cotton, Shirt tech pack 자료 | https://www.whitecotton.pt/resources/tech-packs/shirt |
| S63 | ATDC Men's Shirt spec sheet (Scribd 게시본) — 뒤 요크 @CB 3½", 어깨 경사 2¼", 앞 어깨(forward shoulder) 1¼", 뒤 칼라 높이 @CB 1¾", 밴드 1⅛" | https://www.scribd.com/document/330627066/Mens-Shirt-spec-sheet |
| S64 | Cesario Shirts, Codex — 요크 깊이 어깨선 아래 3~4.5", 표준 3.5" | https://www.cesarioshirts.com/codex |
| S65 | Techpackz, T-shirt measurement spec guide (티셔츠 기본값 출처) | https://techpackz.com/guides/t-shirt-measurement-spec |
| S66 | Clothix3D, T-shirt tech pack | https://clothix3d.com/tech-pack/t-shirt/ |
| S67 | Collective Studio, T-shirt tech pack template | https://collectivestudioltd.com/resources/t-shirt-tech-pack-template |
| S68 | 플랫 도식 작도 튜토리얼 영상 (YouTube) | https://www.youtube.com/watch?v=9KwvS9HLg7w |

S1~S37은 v1에서 확인한 자료다 (S33, S36 결번은 v1과 같음). S41~S58은 v2에서, S59~S68은 v2.1 도식 형태 수정(2026-10-28)에서 추가했다. eCFR 조문은 2026-10-28 현행본 기준. [검색]은 검색 요약만 확인한 자료.
## 부록 D. 템플릿 JSON 전문 (v1.1.0, 예시 기본값)

아래 JSON은 `packages/flat-engine/templates/`에 그대로 넣는다. **이 JSON의 형식(13-2 zod 스키마)이 기준이다.** 작업 사본은 `_v2/templates/*.json`이고, 생성 스크립트 `_v2/templates/build_shirt_v21.py`, `build_tshirt_v21.py`로 다시 만든다. 기본값 출처: 셔츠 = Techpackz Oxford size M(S60), 티셔츠 = Techpackz 측정 가이드 M(S65). 공차(`toleranceCm`)도 같은 예시 자료 값이며 제품 기준이 아니다 [확인 필요: 공장 기준]. 출처 없는 값은 형상 확인용 가상값이다. 15-7 그림은 이 JSON을 파이썬 참조 풀이기로 그린 것이다.

### D-1. shirt_basic.json

```json
{
 "id":"shirt_basic",
 "version":"1.1.0",
 "category":"shirt",
 "units":"cm",
 "label":{"ko":"기본 셔츠 (예시)","en":"Basic shirt (example)"},
 "params":[
  {"key":"body_length","kind":"length","label":{"ko":"총장","en":"Body length"},"unit":"cm","default":76,"min":40,"max":120,"step":0.1,"group":"body","order":1,"pomCode":"A","required":true},
  {"key":"chest_half","kind":"length","label":{"ko":"가슴 단면","en":"Chest width (1/2)"},"unit":"cm","default":56,"min":30,"max":90,"step":0.1,"group":"body","order":2,"pomCode":"B","required":true},
  {"key":"hem_half","kind":"length","label":{"ko":"밑단 단면","en":"Hem width (1/2)"},"unit":"cm","default":54,"min":30,"max":100,"step":0.1,"group":"body","order":3,"pomCode":"C","required":true},
  {"key":"hem_shape","kind":"choice","label":{"ko":"밑단 형태","en":"Hem shape"},"default":"curved","options":[{"value":"straight","label":{"ko":"일자","en":"Straight"}},{"value":"curved","label":{"ko":"라운드(셔츠테일)","en":"Curved (shirt tail)"}}],"group":"body","order":4,"required":true},
  {"key":"hem_curve_rise","kind":"length","label":{"ko":"옆선 밑단 올림","en":"Side hem rise"},"unit":"cm","default":6,"min":0,"max":15,"step":0.1,"group":"body","order":5,"required":false,"visibleIf":"hem_shape == 'curved'"},
  {"key":"shoulder_width","kind":"length","label":{"ko":"어깨너비","en":"Shoulder width"},"unit":"cm","default":47,"min":30,"max":70,"step":0.1,"group":"shoulder","order":1,"pomCode":"D","required":true},
  {"key":"shoulder_drop","kind":"length","label":{"ko":"어깨 처짐","en":"Shoulder drop"},"unit":"cm","default":4.5,"min":0,"max":10,"step":0.1,"group":"shoulder","order":2,"required":true},
  {"key":"armhole_straight","kind":"length","label":{"ko":"진동 직선 (어깨점-겨드랑점)","en":"Armhole straight (SP to underarm)"},"unit":"cm","default":24,"min":15,"max":40,"step":0.1,"group":"shoulder","order":3,"pomCode":"E","required":true},
  {"key":"sleeve_length","kind":"length","label":{"ko":"소매 길이 (커프스 포함)","en":"Sleeve length (incl. cuff)"},"unit":"cm","default":64,"min":10,"max":90,"step":0.1,"group":"sleeve","order":1,"pomCode":"F","required":true},
  {"key":"sleeve_angle","kind":"angle","label":{"ko":"소매 각도 (도식 표현용, 최소값 자동)","en":"Sleeve angle (drawing only, auto minimum)"},"unit":"deg","default":45,"min":20,"max":80,"step":1,"group":"sleeve","order":2,"required":true},
  {"key":"cuff_width","kind":"length","label":{"ko":"커프스 폭 (펼친 단면)","en":"Cuff width (flat)"},"unit":"cm","default":12,"min":6,"max":20,"step":0.1,"group":"sleeve","order":3,"pomCode":"G","required":true},
  {"key":"bicep_width","kind":"length","label":{"ko":"소매통 (겨드랑 2.5 cm 아래 단면)","en":"Bicep width (2.5 cm below underarm)"},"unit":"cm","default":21,"min":12,"max":35,"step":0.1,"group":"sleeve","order":3,"pomCode":"R","required":true},
  {"key":"cuff_height","kind":"length","label":{"ko":"커프스 높이","en":"Cuff height"},"unit":"cm","default":6.5,"min":2,"max":12,"step":0.1,"group":"sleeve","order":4,"pomCode":"H","required":true},
  {"key":"sleeve_placket_length","kind":"length","label":{"ko":"소매 트임 길이","en":"Sleeve placket length"},"unit":"cm","default":12,"min":5,"max":20,"step":0.1,"group":"sleeve","order":5,"required":true},
  {"key":"cuff_pleat_count","kind":"count","label":{"ko":"커프스 턱 수","en":"Cuff pleats"},"unit":"ea","default":2,"min":0,"max":2,"step":1,"group":"sleeve","order":7,"required":true},
  {"key":"neck_width","kind":"length","label":{"ko":"목너비 (HPS-HPS)","en":"Neck width (HPS to HPS)"},"unit":"cm","default":17,"min":10,"max":30,"step":0.1,"group":"collar","order":1,"pomCode":"I","required":true},
  {"key":"front_neck_drop","kind":"length","label":{"ko":"앞목 깊이","en":"Front neck drop"},"unit":"cm","default":8,"min":2,"max":20,"step":0.1,"group":"collar","order":2,"pomCode":"J","required":true},
  {"key":"back_neck_drop","kind":"length","label":{"ko":"뒷목 깊이","en":"Back neck drop"},"unit":"cm","default":1.5,"min":0,"max":8,"step":0.1,"group":"collar","order":3,"pomCode":"K","required":true},
  {"key":"stand_height","kind":"length","label":{"ko":"칼라 밴드 높이","en":"Collar stand height"},"unit":"cm","default":2.9,"min":1.5,"max":6,"step":0.1,"group":"collar","order":4,"pomCode":"L","required":true},
  {"key":"collar_point","kind":"length","label":{"ko":"칼라 포인트 길이","en":"Collar point length"},"unit":"cm","default":7.5,"min":3,"max":14,"step":0.1,"group":"collar","order":5,"pomCode":"M","required":true},
  {"key":"collar_angle","kind":"angle","label":{"ko":"칼라 포인트 각도","en":"Collar point angle"},"unit":"deg","default":35,"min":5,"max":75,"step":1,"group":"collar","order":6,"required":true},
  {"key":"collar_back_width","kind":"length","label":{"ko":"뒤 칼라 높이 (CB, 접힘선~칼라 끝)","en":"Collar height at CB (fold to edge)"},"unit":"cm","default":4.4,"min":2.5,"max":12,"step":0.1,"group":"collar","order":7,"required":true,"pomCode":"T"},
  {"key":"placket_width","kind":"length","label":{"ko":"앞단 폭","en":"Placket width"},"unit":"cm","default":3.5,"min":0,"max":6,"step":0.1,"group":"closure","order":1,"pomCode":"N","required":true},
  {"key":"button_count","kind":"count","label":{"ko":"앞단 단추 수 (밴드 제외)","en":"Front buttons (excl. stand)"},"unit":"ea","default":7,"min":2,"max":12,"step":1,"group":"closure","order":2,"required":true},
  {"key":"first_button_from_neck","kind":"length","label":{"ko":"첫 단추 위치 (앞목점부터)","en":"First button from CF neck"},"unit":"cm","default":6.5,"min":2,"max":15,"step":0.1,"group":"closure","order":3,"required":true},
  {"key":"last_button_from_hem","kind":"length","label":{"ko":"마지막 단추 위치 (밑단부터)","en":"Last button from hem"},"unit":"cm","default":12,"min":3,"max":30,"step":0.1,"group":"closure","order":4,"required":true},
  {"key":"button_diameter","kind":"length","label":{"ko":"단추 지름","en":"Button diameter"},"unit":"cm","default":1.1,"min":0.6,"max":3,"step":0.05,"group":"closure","order":5,"required":true},
  {"key":"buttonhole_orientation","kind":"choice","label":{"ko":"단추구멍 방향","en":"Buttonhole orientation"},"default":"vertical","options":[{"value":"vertical","label":{"ko":"세로","en":"Vertical"}},{"value":"horizontal","label":{"ko":"가로","en":"Horizontal"}}],"group":"closure","order":6,"required":true},
  {"key":"pocket_enabled","kind":"toggle","label":{"ko":"가슴 포켓","en":"Chest pocket"},"default":true,"group":"pocket","order":1,"required":true},
  {"key":"pocket_width","kind":"length","label":{"ko":"포켓 너비","en":"Pocket width"},"unit":"cm","default":12,"min":6,"max":18,"step":0.1,"group":"pocket","order":2,"pomCode":"P","required":false,"visibleIf":"pocket_enabled == 1"},
  {"key":"pocket_height","kind":"length","label":{"ko":"포켓 높이","en":"Pocket height"},"unit":"cm","default":13.5,"min":6,"max":20,"step":0.1,"group":"pocket","order":3,"required":false,"visibleIf":"pocket_enabled == 1"},
  {"key":"pocket_from_hps","kind":"length","label":{"ko":"포켓 위치 (HPS 아래)","en":"Pocket from HPS"},"unit":"cm","default":20,"min":10,"max":35,"step":0.1,"group":"pocket","order":4,"required":false,"visibleIf":"pocket_enabled == 1"},
  {"key":"pocket_from_cf","kind":"length","label":{"ko":"포켓 위치 (CF에서)","en":"Pocket from CF"},"unit":"cm","default":6,"min":3,"max":15,"step":0.1,"group":"pocket","order":5,"required":false,"visibleIf":"pocket_enabled == 1"},
  {"key":"yoke_depth","kind":"length","label":{"ko":"뒤 요크 깊이 (CB 목 봉제선에서)","en":"Back yoke depth (from CB neck seam)"},"unit":"cm","default":8.9,"min":4,"max":16,"step":0.1,"group":"back","order":1,"pomCode":"Q","required":true},
  {"key":"front_yoke_depth","kind":"length","label":{"ko":"앞 요크 깊이 (HPS에서, 어깨 앞으로 넘어온 폭)","en":"Front yoke depth (from HPS)"},"unit":"cm","default":3.2,"min":0,"max":8,"step":0.1,"group":"back","order":2,"pomCode":"S","required":true},
  {"key":"box_pleat","kind":"toggle","label":{"ko":"뒤 중심 박스 주름","en":"CB box pleat"},"default":true,"group":"back","order":3,"required":true},
  {"key":"pleat_depth","kind":"length","label":{"ko":"주름 깊이 (한쪽)","en":"Pleat depth (each side)"},"unit":"cm","default":2,"min":0.5,"max":5,"step":0.1,"group":"back","order":4,"required":false,"visibleIf":"box_pleat == 1"},
  {"key":"edge_stitch","kind":"length","label":{"ko":"끝 상침 간격","en":"Edge stitch distance"},"unit":"cm","default":0.15,"min":0.1,"max":1.5,"step":0.05,"group":"stitch","order":1,"required":true},
  {"key":"topstitch_width","kind":"length","label":{"ko":"상침 간격","en":"Topstitch distance"},"unit":"cm","default":0.6,"min":0.2,"max":2.5,"step":0.05,"group":"stitch","order":2,"required":true}
 ],
 "derived":{
  "arm_dx":"chest_half/2 - shoulder_width/2",
  "arm_dy":"sqrt(max(armhole_straight*armhole_straight - arm_dx*arm_dx, 1))",
  "arm_len":"sqrt(arm_dx*arm_dx + arm_dy*arm_dy)",
  "arm_theta":"atan2(arm_dx, arm_dy)",
  "cuff_ratio":"min(cuff_width/arm_len, 0.99)",
  "a_min":"arm_theta + atan2(cuff_ratio, sqrt(1 - cuff_ratio*cuff_ratio))",
  "a":"max(sleeve_angle, a_min)",
  "ux":"sin(a)",
  "uy":"cos(a)",
  "nx":"-cos(a)",
  "ny":"sin(a)",
  "sleeve_body":"sleeve_length - cuff_height",
  "side_hem_y":"if(hem_shape == 'curved', body_length - hem_curve_rise, body_length)",
  "arm_scoop":"clamp((chest_half/2 - shoulder_width/2) * 0.4, 0.5, 3)",
  "stand_top_y":"front_neck_drop - stand_height",
  "back_top_y":"back_neck_drop - stand_height",
  "yoke_y":"back_neck_drop + yoke_depth",
  "button_pitch":"(body_length - last_button_from_hem - front_neck_drop - first_button_from_neck) / max(button_count - 1, 1)"
 },
 "points":{
  "HPS":{"x":"neck_width/2","y":"0"},
  "CFN":{"x":"0","y":"front_neck_drop"},
  "CBN":{"x":"0","y":"back_neck_drop"},
  "SP":{"x":"shoulder_width/2","y":"shoulder_drop"},
  "UA":{"x":"chest_half/2","y":"shoulder_drop + arm_dy"},
  "HEM_S":{"x":"hem_half/2","y":"side_hem_y"},
  "HEM_C":{"x":"0","y":"body_length"},
  "CUFF_O":{"x":"SP.x + ux*sleeve_body","y":"SP.y + uy*sleeve_body"},
  "CUFF_I":{"x":"CUFF_O.x + nx*cuff_width","y":"CUFF_O.y + ny*cuff_width"},
  "CUFF_O2":{"x":"CUFF_O.x + ux*cuff_height","y":"CUFF_O.y + uy*cuff_height"},
  "CUFF_I2":{"x":"CUFF_I.x + ux*cuff_height","y":"CUFF_I.y + uy*cuff_height"},
  "STAND_CF":{"x":"0","y":"stand_top_y"},
  "COL_BACK":{"x":"HPS.x + 0.6","y":"-stand_height"},
  "COL_PT":{"x":"sin(collar_angle)*collar_point","y":"stand_top_y + cos(collar_angle)*collar_point"},
  "PLK_T":{"x":"placket_width/2","y":"front_neck_drop"},
  "PLK_B":{"x":"placket_width/2","y":"body_length"},
  "POC_TL":{"x":"pocket_from_cf","y":"pocket_from_hps"},
  "POC_TR":{"x":"pocket_from_cf + pocket_width","y":"pocket_from_hps"},
  "POC_BR":{"x":"pocket_from_cf + pocket_width","y":"pocket_from_hps + pocket_height - 1.5"},
  "POC_BM":{"x":"pocket_from_cf + pocket_width/2","y":"pocket_from_hps + pocket_height"},
  "POC_BL":{"x":"pocket_from_cf","y":"pocket_from_hps + pocket_height - 1.5"},
  "YOKE_C":{"x":"0","y":"yoke_y"},
  "BCOL_BOT_C":{"x":"0","y":"back_top_y + collar_back_width"},
  "BCOL_BOT_S":{"x":"HPS.x + 1.6","y":"SP.y*1.6/(SP.x - HPS.x)"},
  "STAND_END":{"x":"placket_width/2","y":"stand_top_y"},
  "STAND_END_B":{"x":"placket_width/2","y":"front_neck_drop"},
  "TOP_C":{"x":"0","y":"back_top_y"},
  "ROLL_S":{"x":"HPS.x - 0.4","y":"-stand_height*0.5"},
  "YOKE_S":{"x":"xAtY('armhole_seam', yoke_y)","y":"yoke_y"},
  "PLT_T":{"x":"pleat_depth","y":"yoke_y"},
  "PLT_B":{"x":"pleat_depth","y":"yoke_y + 6"},
  "SPLK_B":{"x":"CUFF_O.x + (CUFF_I.x-CUFF_O.x)*0.35","y":"CUFF_O.y + (CUFF_I.y-CUFF_O.y)*0.35"},
  "SPLK_T":{"x":"SPLK_B.x - ux*sleeve_placket_length","y":"SPLK_B.y - uy*sleeve_placket_length"},
  "BCOL_TOP":{"x":"HPS.x + 0.8","y":"-stand_height"},
  "COL_SIDE":{"x":"HPS.x + 1.6","y":"1.0"},
  "FY_N":{"x":"xAtY('neck_seam', front_yoke_depth)","y":"front_yoke_depth"},
  "FY_A":{"x":"xAtY('armhole_seam', SP.y + front_yoke_depth)","y":"SP.y + front_yoke_depth"},
  "CPL_CP1_B":{"x":"CUFF_O.x + (CUFF_I.x-CUFF_O.x)*0.55","y":"CUFF_O.y + (CUFF_I.y-CUFF_O.y)*0.55"},
  "CPL_CP1_T":{"x":"CPL_CP1_B.x - ux*3","y":"CPL_CP1_B.y - uy*3"},
  "CPL_CP2_B":{"x":"CUFF_O.x + (CUFF_I.x-CUFF_O.x)*0.65","y":"CUFF_O.y + (CUFF_I.y-CUFF_O.y)*0.65"},
  "CPL_CP2_T":{"x":"CPL_CP2_B.x - ux*3","y":"CPL_CP2_B.y - uy*3"},
  "CUFF_BTN":{"x":"CUFF_O.x + (CUFF_I.x-CUFF_O.x)*0.175 + ux*cuff_height/2","y":"CUFF_O.y + (CUFF_I.y-CUFF_O.y)*0.175 + uy*cuff_height/2"}
 },
 "views":[
  {"view":"front","mirror":"x",
   "closures":[{"type":"button","on":"CF","count":"button_count","first":"front_neck_drop + first_button_from_neck","last":"body_length - last_button_from_hem","diameterCm":"button_diameter","buttonhole":{"orientation":"buttonhole_orientation","side":"right"}},{"type":"button","on":"CF","count":"1","first":"front_neck_drop - stand_height/2","last":"front_neck_drop - stand_height/2","diameterCm":"button_diameter*0.9","buttonhole":{"orientation":"horizontal","side":"right"}}],
   "callouts":[{"id":"F01","target":"collar_leaf","text":{"ko":"칼라 끝 상침 0.15 cm","en":"Collar edge stitch 0.15 cm"},"star":true},{"id":"F02","target":"placket_seam","text":{"ko":"앞단 3.5 cm, 끝 상침","en":"Placket 3.5 cm, edge stitch"}},{"id":"F03","target":"cuff_seam","text":{"ko":"커프스 높이 6.5 cm","en":"Cuff height 6.5 cm"}}],
   "paths":[
    {"id":"silhouette","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","CFN"],["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"],["L","SP"],["L","CUFF_O"],["L","CUFF_O2"],["L","CUFF_I2"],["L","CUFF_I"],["L","UA"],["L","HEM_S"],["C","P(HEM_S)+V(-HEM_S.x*0.35,(body_length-side_hem_y)*0.9)","P(HEM_C)+V(HEM_S.x*0.45,0)","HEM_C"]]},
    {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],["C","P(SP)+V(-arm_scoop*0.5,(UA.y-SP.y)*0.5)","P(UA)+V(-(UA.x-SP.x+arm_scoop)*0.6,0)","UA"]],"pairWith":"back.armhole_seam"},
    {"id":"armhole_topstitch","layer":"topstitch","offsetOf":{"pathId":"armhole_seam","distanceCm":"topstitch_width","side":"right"}},
    {"id":"cuff_seam","layer":"seam","segs":[["M","CUFF_O"],["L","CUFF_I"]]},
    {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],["C","P(HEM_S)+V(-HEM_S.x*0.35,(body_length-side_hem_y)*0.9)","P(HEM_C)+V(HEM_S.x*0.45,0)","HEM_C"]]},
    {"id":"hem_topstitch","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"edge_stitch*2","side":"right"}},
    {"id":"placket_seam","layer":"seam","segs":[["M","STAND_END_B"],["L","PLK_B"]]},
    {"id":"placket_topstitch","layer":"topstitch","offsetOf":{"pathId":"placket_seam","distanceCm":"edge_stitch*2","side":"right","trimTo":["silhouette","neck_seam"]}},
    {"id":"neck_seam","layer":"seam","segs":[["M","CFN"],["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"]]},
    {"id":"front_yoke_seam","layer":"seam","segs":[["M","FY_N"],["L","FY_A"]],"visibleIf":"front_yoke_depth > 0"},
    {"id":"front_yoke_topstitch","layer":"topstitch","visibleIf":"front_yoke_depth > 0","offsetOf":{"pathId":"front_yoke_seam","distanceCm":"edge_stitch*2","side":"right","trimTo":["silhouette","armhole_seam","neck_seam"]}},
    {"id":"stand_end","layer":"outline","mirror":false,"segs":[["M","STAND_END_B"],["L","STAND_END"]]},
    {"id":"collar_leaf","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","STAND_CF"],["L","COL_PT"],["C","P(COL_PT)+V(1.5,-2.0)","P(COL_SIDE)+V(-0.3,2.0)","COL_SIDE"],["L","COL_BACK"],["C","P(COL_BACK)+V(-1.2,-0.5)","P(TOP_C)+V(HPS.x*0.6,0)","TOP_C"]]},
    {"id":"collar_roll","layer":"seam","segs":[["M","STAND_CF"],["C","P(STAND_CF)+V(1.2,-2.0)","P(ROLL_S)+V(-1.5,0.6)","ROLL_S"]]},
    {"id":"collar_outer_ref","layer":"guide","segs":[["M","STAND_CF"],["L","COL_PT"],["C","P(COL_PT)+V(1.5,-2.0)","P(COL_SIDE)+V(-0.3,2.0)","COL_SIDE"]]},
    {"id":"collar_topstitch","layer":"topstitch","offsetOf":{"pathId":"collar_outer_ref","distanceCm":"edge_stitch*2","side":"left","trimTo":["collar_leaf"]}},
    {"id":"pocket","layer":"outline","fill":"white","visibleIf":"pocket_enabled == 1","mirror":false,"segs":[["M","POC_TL"],["L","POC_TR"],["L","POC_BR"],["L","POC_BM"],["L","POC_BL"],["Z"]]},
    {"id":"pocket_hem","layer":"topstitch","visibleIf":"pocket_enabled == 1","mirror":false,"segs":[["M","P(POC_TL)+V(0,2)"],["L","P(POC_TR)+V(0,2)"]]}
   ]},
  {"view":"back","mirror":"x",
   "closures":[{"type":"button","at":"CUFF_BTN","mirror":true,"diameterCm":"button_diameter*0.9","buttonhole":{"orientation":"horizontal","side":"right"}}],
   "paths":[
    {"id":"silhouette","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"],["L","SP"],["L","CUFF_O"],["L","CUFF_O2"],["L","CUFF_I2"],["L","CUFF_I"],["L","UA"],["L","HEM_S"],["C","P(HEM_S)+V(-HEM_S.x*0.35,(body_length-side_hem_y)*0.9)","P(HEM_C)+V(HEM_S.x*0.45,0)","HEM_C"]]},
    {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],["C","P(SP)+V(-arm_scoop*0.5,(UA.y-SP.y)*0.5)","P(UA)+V(-(UA.x-SP.x+arm_scoop)*0.6,0)","UA"]]},
    {"id":"cuff_seam","layer":"seam","segs":[["M","CUFF_O"],["L","CUFF_I"]]},
    {"id":"sleeve_placket","layer":"seam","segs":[["M","SPLK_B"],["L","SPLK_T"]]},
    {"id":"cuff_pleat_1","layer":"pleat","visibleIf":"cuff_pleat_count >= 1","segs":[["M","CPL_CP1_B"],["L","CPL_CP1_T"]]},
    {"id":"cuff_pleat_2","layer":"pleat","visibleIf":"cuff_pleat_count >= 2","segs":[["M","CPL_CP2_B"],["L","CPL_CP2_T"]]},
    {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],["C","P(HEM_S)+V(-HEM_S.x*0.35,(body_length-side_hem_y)*0.9)","P(HEM_C)+V(HEM_S.x*0.45,0)","HEM_C"]]},
    {"id":"hem_topstitch","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"edge_stitch*2","side":"right"}},
    {"id":"yoke_seam","layer":"seam","segs":[["M","YOKE_C"],["L","YOKE_S"]]},
    {"id":"yoke_topstitch","layer":"topstitch","offsetOf":{"pathId":"yoke_seam","distanceCm":"edge_stitch*2","side":"left","trimTo":["silhouette","armhole_seam"]}},
    {"id":"box_pleat","layer":"pleat","visibleIf":"box_pleat == 1","segs":[["M","PLT_T"],["L","PLT_B"]]},
    {"id":"back_collar","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","BCOL_BOT_C"],["C","P(BCOL_BOT_C)+V(HPS.x*0.6,0)","P(BCOL_BOT_S)+V(-1.5,0.6)","BCOL_BOT_S"],["L","BCOL_TOP"],["C","P(BCOL_TOP)+V(-1.2,0)","P(TOP_C)+V(HPS.x*0.6,0)","TOP_C"]]},
    {"id":"back_collar_ref","layer":"guide","segs":[["M","BCOL_BOT_C"],["C","P(BCOL_BOT_C)+V(HPS.x*0.6,0)","P(BCOL_BOT_S)+V(-1.5,0.6)","BCOL_BOT_S"]]},
    {"id":"back_collar_topstitch","layer":"topstitch","offsetOf":{"pathId":"back_collar_ref","distanceCm":"edge_stitch*2","side":"left","trimTo":["back_collar"]}}
   ]}
 ],
 "poms":[
  {"code":"A","label":{"ko":"총장 (HPS에서)","en":"Body length from HPS"},"howToMeasure":{"ko":"HPS에서 밑단까지 수직","en":"From HPS straight down to hem"},"measure":{"type":"param","param":"body_length"},"view":"front","toleranceCm":1},
  {"code":"B","label":{"ko":"가슴 단면","en":"Chest width"},"howToMeasure":{"ko":"겨드랑점 높이에서 좌우 끝까지","en":"Across at underarm, edge to edge"},"measure":{"type":"straight","from":"UA","to":"UA'","axis":"x"},"view":"front","toleranceCm":1},
  {"code":"C","label":{"ko":"밑단 단면","en":"Hem width"},"howToMeasure":{"ko":"옆선 밑단 끝에서 끝까지","en":"Across the hem at the side seams"},"measure":{"type":"straight","from":"HEM_S","to":"HEM_S'","axis":"x"},"view":"front","toleranceCm":1},
  {"code":"D","label":{"ko":"어깨너비","en":"Shoulder width"},"howToMeasure":{"ko":"어깨점에서 어깨점까지","en":"Shoulder point to shoulder point"},"measure":{"type":"straight","from":"SP","to":"SP'","axis":"x"},"view":"back","toleranceCm":1},
  {"code":"E","label":{"ko":"진동 직선","en":"Armhole straight"},"howToMeasure":{"ko":"어깨점에서 겨드랑점까지 직선","en":"Shoulder point to underarm, straight"},"measure":{"type":"straight","from":"SP","to":"UA"},"view":"front","toleranceCm":0.5},
  {"code":"F","label":{"ko":"소매 길이","en":"Sleeve length"},"howToMeasure":{"ko":"어깨점에서 커프스 끝까지 (커프스 포함)","en":"Shoulder point to cuff edge, cuff included"},"measure":{"type":"straight","from":"SP","to":"CUFF_O2"},"view":"front","toleranceCm":1},
  {"code":"G","label":{"ko":"커프스 폭","en":"Cuff width"},"howToMeasure":{"ko":"커프스를 채우고 끝에서 끝까지","en":"Buttoned, edge to edge"},"measure":{"type":"straight","from":"CUFF_O2","to":"CUFF_I2"},"view":"front","toleranceCm":0.5},
  {"code":"H","label":{"ko":"커프스 높이","en":"Cuff height"},"howToMeasure":{"ko":"완성 커프스 높이","en":"Finished cuff height"},"measure":{"type":"straight","from":"CUFF_O","to":"CUFF_O2"},"view":"front","toleranceCm":0.3},
  {"code":"I","label":{"ko":"목너비","en":"Neck width"},"howToMeasure":{"ko":"HPS에서 HPS까지","en":"HPS to HPS"},"measure":{"type":"straight","from":"HPS","to":"HPS'","axis":"x"},"view":"front","toleranceCm":0.5},
  {"code":"J","label":{"ko":"앞목 깊이","en":"Front neck drop"},"howToMeasure":{"ko":"HPS 선에서 CF 밴드 봉제선까지","en":"HPS line to CF band seam"},"measure":{"type":"straight","from":"HPS","to":"CFN","axis":"y"},"view":"front","toleranceCm":0.5},
  {"code":"K","label":{"ko":"뒷목 깊이","en":"Back neck drop"},"howToMeasure":{"ko":"HPS 선에서 CB 밴드 봉제선까지","en":"HPS line to CB band seam"},"measure":{"type":"straight","from":"HPS","to":"CBN","axis":"y"},"view":"back","toleranceCm":0.3},
  {"code":"L","label":{"ko":"칼라 밴드 높이 (CB)","en":"Collar band height at CB"},"howToMeasure":{"ko":"CB 목 봉제선에서 칼라 접힘선까지","en":"Neck seam to collar fold at CB"},"measure":{"type":"param","param":"stand_height"},"view":"back"},
  {"code":"M","label":{"ko":"칼라 포인트 길이","en":"Collar point length"},"howToMeasure":{"ko":"밴드 봉제선에서 칼라 끝까지","en":"Band seam to collar point"},"measure":{"type":"straight","from":"STAND_CF","to":"COL_PT"},"view":"front","toleranceCm":0.3},
  {"code":"N","label":{"ko":"앞단 폭","en":"Placket width"},"howToMeasure":{"ko":"완성 앞단 폭","en":"Finished placket width"},"measure":{"type":"straight","from":"PLK_B","to":"PLK_B'","axis":"x"},"view":"front"},
  {"code":"P","label":{"ko":"포켓 너비","en":"Chest pocket width"},"howToMeasure":{"ko":"포켓 윗단 끝에서 끝까지","en":"Across the pocket top edge"},"measure":{"type":"straight","from":"POC_TL","to":"POC_TR","axis":"x"},"view":"front","toleranceCm":0.3},
  {"code":"Q","label":{"ko":"뒤 요크 깊이 (CB)","en":"Back yoke depth at CB"},"howToMeasure":{"ko":"CB 목 봉제선에서 요크 봉제선까지 수직","en":"Neck seam to yoke seam at CB"},"measure":{"type":"straight","from":"CBN","to":"YOKE_C","axis":"y"},"view":"back","toleranceCm":0.3},
  {"code":"R","label":{"ko":"소매통","en":"Bicep width"},"howToMeasure":{"ko":"겨드랑 2.5 cm 아래 단면 (도식은 표현용 각도라 길이 표시만)","en":"2.5 cm below underarm, across (value only; drawing angle is schematic)"},"measure":{"type":"param","param":"bicep_width"},"view":"front","toleranceCm":0.5},
  {"code":"S","label":{"ko":"앞 요크 깊이","en":"Front yoke depth"},"howToMeasure":{"ko":"HPS에서 앞 요크 봉제선까지 수직","en":"From HPS straight down to front yoke seam"},"measure":{"type":"straight","from":"HPS","to":"FY_N","axis":"y"},"view":"front"},
  {"code":"T","label":{"ko":"뒤 칼라 높이 (CB)","en":"Collar height at CB"},"howToMeasure":{"ko":"칼라 접힘선에서 칼라 끝까지 (CB)","en":"Collar fold to collar edge at CB"},"measure":{"type":"straight","from":"TOP_C","to":"BCOL_BOT_C","axis":"y"},"view":"back"}
 ],
 "constraints":[
  {"id":"C1","expr":"hem_half >= chest_half - 10","severity":"warning","message":{"ko":"밑단이 가슴보다 10 cm 이상 좁습니다","en":"Hem is more than 10 cm narrower than chest"}},
  {"id":"C2","expr":"CUFF_I.x > UA.x","severity":"error","message":{"ko":"소매가 몸판과 겹칩니다. 소매 각도를 키우세요","en":"Sleeve overlaps body; increase sleeve angle"}},
  {"id":"C4","expr":"button_pitch >= button_diameter * 3","severity":"warning","message":{"ko":"단추 간격이 너무 좁습니다","en":"Button spacing too tight"}},
  {"id":"C5","expr":"shoulder_width/2 < chest_half/2 + 6","severity":"warning","message":{"ko":"어깨너비가 가슴에 비해 비정상적으로 넓습니다","en":"Shoulder unusually wide vs chest"}},
  {"id":"C3","expr":"collar_back_width > stand_height","severity":"warning","message":{"ko":"뒤 칼라가 밴드를 덮지 못합니다","en":"Collar fall does not cover the band"}},
  {"id":"C6","expr":"yoke_y > SP.y + 1 && yoke_y < UA.y","severity":"error","message":{"ko":"요크선이 진동선과 만나지 않습니다 (어깨점 아래~겨드랑점 위)","en":"Yoke seam must meet the armhole between shoulder point and underarm"}},
  {"id":"C7","expr":"armhole_straight > arm_dx + 1","severity":"error","message":{"ko":"진동 직선이 가슴-어깨 차이보다 짧습니다","en":"Armhole straight is shorter than chest-shoulder offset"}},
  {"id":"C8","expr":"bicep_width > cuff_width","severity":"warning","message":{"ko":"소매통이 커프스보다 좁습니다","en":"Bicep narrower than cuff"}},
  {"id":"C9","expr":"front_yoke_depth < front_neck_drop && SP.y + front_yoke_depth < UA.y","severity":"error","message":{"ko":"앞 요크선이 목둘레·진동선과 만나지 않습니다","en":"Front yoke seam must meet neckline and armhole"}},
  {"id":"C10","expr":"sleeve_angle >= a_min","severity":"info","message":{"ko":"소매가 거꾸로 넓어지지 않도록 도식 각도를 자동으로 키웠습니다","en":"Sleeve angle raised automatically to avoid reverse taper"}}
 ]
}
```

### D-2. tshirt_basic.json

```json
{
 "id":"tshirt_basic",
 "version":"1.1.0",
 "category":"tshirt",
 "units":"cm",
 "label":{"ko":"기본 반팔 티셔츠 (예시)","en":"Basic short-sleeve T-shirt (example)"},
 "params":[
  {"key":"body_length","kind":"length","label":{"ko":"총장","en":"Body length"},"unit":"cm","default":72,"min":40,"max":110,"step":0.1,"group":"body","order":1,"required":true,"pomCode":"A"},
  {"key":"chest_half","kind":"length","label":{"ko":"가슴 단면","en":"Chest width (1/2)"},"unit":"cm","default":56,"min":30,"max":90,"step":0.1,"group":"body","order":2,"required":true,"pomCode":"B"},
  {"key":"hem_half","kind":"length","label":{"ko":"밑단 단면","en":"Hem width (1/2)"},"unit":"cm","default":56,"min":30,"max":95,"step":0.1,"group":"body","order":3,"required":true,"pomCode":"C"},
  {"key":"hem_height","kind":"length","label":{"ko":"밑단 접어박기 폭","en":"Hem height"},"unit":"cm","default":2.5,"min":1,"max":5,"step":0.1,"group":"body","order":4,"required":true,"pomCode":"D"},
  {"key":"shoulder_width","kind":"length","label":{"ko":"어깨너비","en":"Shoulder width"},"unit":"cm","default":50,"min":30,"max":70,"step":0.1,"group":"shoulder","order":1,"required":true,"pomCode":"E"},
  {"key":"shoulder_drop","kind":"length","label":{"ko":"어깨 처짐","en":"Shoulder drop"},"unit":"cm","default":4,"min":0,"max":10,"step":0.1,"group":"shoulder","order":2,"required":true},
  {"key":"armhole_straight","kind":"length","label":{"ko":"진동 직선 (어깨점-겨드랑점)","en":"Armhole straight (SP to underarm)"},"unit":"cm","default":24,"min":15,"max":35,"step":0.1,"group":"shoulder","order":3,"pomCode":"F","required":true},
  {"key":"sleeve_length","kind":"length","label":{"ko":"소매 길이","en":"Sleeve length"},"unit":"cm","default":22,"min":5,"max":40,"step":0.1,"group":"sleeve","order":1,"required":true,"pomCode":"G"},
  {"key":"sleeve_angle","kind":"angle","label":{"ko":"소매 각도 (도식 표현용, 최소값 자동)","en":"Sleeve angle (drawing only, auto minimum)"},"unit":"deg","default":60,"min":30,"max":85,"step":1,"group":"sleeve","order":2,"required":true},
  {"key":"sleeve_opening_half","kind":"length","label":{"ko":"소매부리 단면","en":"Sleeve opening (1/2)"},"unit":"cm","default":19,"min":10,"max":30,"step":0.1,"group":"sleeve","order":3,"required":true,"pomCode":"H"},
  {"key":"bicep_width","kind":"length","label":{"ko":"소매통 (겨드랑 2.5 cm 아래 단면)","en":"Bicep width (2.5 cm below underarm)"},"unit":"cm","default":22,"min":12,"max":35,"step":0.1,"group":"sleeve","order":4,"pomCode":"M","required":true},
  {"key":"sleeve_hem_height","kind":"length","label":{"ko":"소매단 접어박기 폭","en":"Sleeve hem height"},"unit":"cm","default":2.5,"min":1,"max":5,"step":0.1,"group":"sleeve","order":5,"required":true},
  {"key":"neck_width","kind":"length","label":{"ko":"목너비 (HPS-HPS)","en":"Neck width (HPS to HPS)"},"unit":"cm","default":19,"min":12,"max":30,"step":0.1,"group":"neck","order":1,"required":true,"pomCode":"I"},
  {"key":"front_neck_drop","kind":"length","label":{"ko":"앞목 깊이","en":"Front neck drop"},"unit":"cm","default":8,"min":4,"max":20,"step":0.1,"group":"neck","order":2,"required":true,"pomCode":"J"},
  {"key":"back_neck_drop","kind":"length","label":{"ko":"뒷목 깊이","en":"Back neck drop"},"unit":"cm","default":2.5,"min":0.5,"max":8,"step":0.1,"group":"neck","order":3,"required":true,"pomCode":"K"},
  {"key":"neck_rib","kind":"length","label":{"ko":"넥 립 폭","en":"Neck rib width"},"unit":"cm","default":2,"min":1,"max":4,"step":0.1,"group":"neck","order":4,"required":true,"pomCode":"L"},
  {"key":"coverstitch_gauge","kind":"length","label":{"ko":"커버스티치 간격","en":"Coverstitch gauge"},"unit":"cm","default":0.64,"min":0.3,"max":1.0,"step":0.01,"group":"stitch","order":1,"required":true}
 ],
 "derived":{
  "arm_dx":"chest_half/2 - shoulder_width/2",
  "arm_dy":"sqrt(max(armhole_straight*armhole_straight - arm_dx*arm_dx, 1))",
  "arm_len":"sqrt(arm_dx*arm_dx + arm_dy*arm_dy)",
  "arm_theta":"atan2(arm_dx, arm_dy)",
  "open_ratio":"min(sleeve_opening_half/arm_len, 0.99)",
  "a_min":"arm_theta + atan2(open_ratio, sqrt(1 - open_ratio*open_ratio))",
  "a":"max(sleeve_angle, a_min)",
  "ux":"sin(a)",
  "uy":"cos(a)",
  "nx":"-cos(a)",
  "ny":"sin(a)",
  "arm_scoop":"clamp((chest_half/2 - shoulder_width/2)*0.4, 0.5, 3)"
 },
 "points":{
  "HPS":{"x":"neck_width/2","y":"0"},
  "CFN":{"x":"0","y":"front_neck_drop"},
  "CBN":{"x":"0","y":"back_neck_drop"},
  "SP":{"x":"shoulder_width/2","y":"shoulder_drop"},
  "UA":{"x":"chest_half/2","y":"shoulder_drop + arm_dy"},
  "HEM_S":{"x":"hem_half/2","y":"body_length"},
  "HEM_C":{"x":"0","y":"body_length"},
  "SL_O":{"x":"SP.x + ux*sleeve_length","y":"SP.y + uy*sleeve_length"},
  "SL_I":{"x":"SL_O.x + nx*sleeve_opening_half","y":"SL_O.y + ny*sleeve_opening_half"}
 },
 "views":[
  {"view":"front","mirror":"x",
   "paths":[
    {"id":"silhouette","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","CFN"],["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"],["L","SP"],["L","SL_O"],["L","SL_I"],["L","UA"],["L","HEM_S"],["L","HEM_C"]]},
    {"id":"back_neck_inside","layer":"outline","segs":[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"]]},
    {"id":"back_rib_inside","layer":"seam","offsetOf":{"pathId":"back_neck_inside","distanceCm":"neck_rib","side":"right","trimTo":["silhouette"]}},
    {"id":"front_neck_ref","layer":"guide","segs":[["M","CFN"],["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"]]},
    {"id":"front_rib_seam","layer":"seam","offsetOf":{"pathId":"front_neck_ref","distanceCm":"neck_rib","side":"right"}},
    {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],["C","P(SP)+V(-arm_scoop*0.5,(UA.y-SP.y)*0.5)","P(UA)+V(-(UA.x-SP.x+arm_scoop)*0.6,0)","UA"]]},
    {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],["L","HEM_C"]]},
    {"id":"hem_stitch_1","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height","side":"right"}},
    {"id":"hem_stitch_2","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height - coverstitch_gauge","side":"right"}},
    {"id":"sleeve_hem_ref","layer":"guide","segs":[["M","SL_O"],["L","SL_I"]]},
    {"id":"sleeve_stitch_1","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height","side":"right"}},
    {"id":"sleeve_stitch_2","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height - coverstitch_gauge","side":"right"}}
   ]},
  {"view":"back","mirror":"x",
   "paths":[
    {"id":"silhouette","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"],["L","SP"],["L","SL_O"],["L","SL_I"],["L","UA"],["L","HEM_S"],["L","HEM_C"]]},
    {"id":"back_neck_ref","layer":"guide","segs":[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"]]},
    {"id":"back_rib_seam","layer":"seam","offsetOf":{"pathId":"back_neck_ref","distanceCm":"neck_rib","side":"right"}},
    {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],["C","P(SP)+V(-arm_scoop*0.5,(UA.y-SP.y)*0.5)","P(UA)+V(-(UA.x-SP.x+arm_scoop)*0.6,0)","UA"]]},
    {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],["L","HEM_C"]]},
    {"id":"hem_stitch_1","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height","side":"right"}},
    {"id":"hem_stitch_2","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height - coverstitch_gauge","side":"right"}},
    {"id":"sleeve_hem_ref","layer":"guide","segs":[["M","SL_O"],["L","SL_I"]]},
    {"id":"sleeve_stitch_1","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height","side":"right"}},
    {"id":"sleeve_stitch_2","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height - coverstitch_gauge","side":"right"}}
   ]}
 ],
 "poms":[
  {"code":"A","label":{"ko":"총장 (HPS에서)","en":"Body length from HPS"},"howToMeasure":{"ko":"HPS에서 밑단까지 수직","en":"From HPS straight down to hem"},"measure":{"type":"param","param":"body_length"},"view":"front","toleranceCm":1},
  {"code":"B","label":{"ko":"가슴 단면","en":"Chest width"},"howToMeasure":{"ko":"겨드랑점 높이에서 좌우 끝까지","en":"Across at underarm"},"measure":{"type":"straight","from":"UA","to":"UA'","axis":"x"},"view":"front","toleranceCm":1},
  {"code":"C","label":{"ko":"밑단 단면","en":"Bottom opening"},"howToMeasure":{"ko":"밑단 끝에서 끝까지","en":"Across the hem"},"measure":{"type":"straight","from":"HEM_S","to":"HEM_S'","axis":"x"},"view":"front","toleranceCm":1},
  {"code":"D","label":{"ko":"밑단 접어박기 폭","en":"Hem height"},"howToMeasure":{"ko":"완성 밑단 폭","en":"Finished hem depth"},"measure":{"type":"param","param":"hem_height"},"view":"front"},
  {"code":"E","label":{"ko":"어깨너비","en":"Shoulder width"},"howToMeasure":{"ko":"어깨점에서 어깨점까지","en":"Shoulder point to shoulder point"},"measure":{"type":"straight","from":"SP","to":"SP'","axis":"x"},"view":"back","toleranceCm":1},
  {"code":"F","label":{"ko":"진동 직선","en":"Armhole straight"},"howToMeasure":{"ko":"어깨점에서 겨드랑점까지 직선","en":"Shoulder point to underarm, straight"},"measure":{"type":"straight","from":"SP","to":"UA"},"view":"front","toleranceCm":0.5},
  {"code":"G","label":{"ko":"소매 길이","en":"Sleeve length"},"howToMeasure":{"ko":"어깨점에서 소매단까지","en":"Shoulder point to sleeve hem"},"measure":{"type":"straight","from":"SP","to":"SL_O"},"view":"front","toleranceCm":0.5},
  {"code":"H","label":{"ko":"소매부리 단면","en":"Sleeve opening"},"howToMeasure":{"ko":"소매단 끝에서 끝까지","en":"Across the sleeve hem"},"measure":{"type":"straight","from":"SL_O","to":"SL_I"},"view":"front","toleranceCm":0.5},
  {"code":"I","label":{"ko":"목너비","en":"Neck width"},"howToMeasure":{"ko":"HPS에서 HPS까지","en":"HPS to HPS"},"measure":{"type":"straight","from":"HPS","to":"HPS'","axis":"x"},"view":"front","toleranceCm":0.5},
  {"code":"J","label":{"ko":"앞목 깊이","en":"Front neck drop"},"howToMeasure":{"ko":"HPS 선에서 앞목 봉제선까지","en":"HPS line to front neck seam"},"measure":{"type":"straight","from":"HPS","to":"CFN","axis":"y"},"view":"front","toleranceCm":0.5},
  {"code":"K","label":{"ko":"뒷목 깊이","en":"Back neck drop"},"howToMeasure":{"ko":"HPS 선에서 뒷목 봉제선까지","en":"HPS line to back neck seam"},"measure":{"type":"straight","from":"HPS","to":"CBN","axis":"y"},"view":"back","toleranceCm":0.3},
  {"code":"L","label":{"ko":"넥 립 폭","en":"Neck rib width"},"howToMeasure":{"ko":"완성 립 폭","en":"Finished rib width"},"measure":{"type":"param","param":"neck_rib"},"view":"front"},
  {"code":"M","label":{"ko":"소매통","en":"Bicep width"},"howToMeasure":{"ko":"겨드랑 2.5 cm 아래 단면 (도식 각도는 표현용)","en":"2.5 cm below underarm (drawing angle is schematic)"},"measure":{"type":"param","param":"bicep_width"},"view":"front","toleranceCm":0.5}
 ],
 "constraints":[
  {"id":"C1","expr":"SL_I.x > UA.x","severity":"error","message":{"ko":"소매가 몸판과 겹칩니다. 소매 각도를 키우세요","en":"Sleeve overlaps body; increase sleeve angle"}},
  {"id":"C2","expr":"neck_rib < front_neck_drop - 1","severity":"warning","message":{"ko":"넥 립이 앞목 깊이에 비해 너무 넓습니다","en":"Neck rib too wide for front neck drop"}},
  {"id":"C3","expr":"sleeve_opening_half <= dist(SP, UA) + 3","severity":"warning","message":{"ko":"소매부리가 진동보다 넓습니다","en":"Sleeve opening wider than armhole"}},
  {"id":"C4","expr":"armhole_straight > arm_dx + 1","severity":"error","message":{"ko":"진동 직선이 가슴-어깨 차이보다 짧습니다","en":"Armhole straight is shorter than chest-shoulder offset"}},
  {"id":"C5","expr":"bicep_width >= sleeve_opening_half","severity":"warning","message":{"ko":"소매통이 소매부리보다 좁습니다","en":"Bicep narrower than sleeve opening"}},
  {"id":"C6","expr":"sleeve_angle >= a_min","severity":"info","message":{"ko":"소매가 거꾸로 넓어지지 않도록 도식 각도를 자동으로 키웠습니다","en":"Sleeve angle raised automatically to avoid reverse taper"}}
 ]
}
```
