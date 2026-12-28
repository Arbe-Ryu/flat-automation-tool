# 예시: 분석 결과 → 채워진 작업지시서 (셔츠 1벌, 장식 많은 원피스 1벌)

> **예시 값 (EXAMPLE) — 실제 제품·실측 아님.** 분석 결과 JSON은 손으로 만든 예시이고, 채워진 작업지시서는 `_build/map_analysis.py`(매핑 참조 구현)가 그 JSON에서 자동으로 만든 결과다. 셔츠 cm 값은 shirt_basic 1.2.0 기본값(Techpackz Oxford M)과 같아지도록 비율을 잡았다. 원피스는 MVP 템플릿이 없어 블록 + 부위 조합으로 적었고, cm는 예시 기준 치수(총장 120 cm, 사용자 입력 가정) × 예시 비율이다.

PDF 표기: 추정 = *회색 기울임* + '(추정)', 추론 재봉선 = △추정, 확인 필요 = '[확인 필요]', 사용자 입력 칸이 비면 빈칸 + 1쪽 상단 '미완성 n건' 띠.

파일: `examples/ex_shirt_analysis.json` → `examples/ex_shirt_worksheet.json`, `examples/ex_dress_analysis.json` → `examples/ex_dress_worksheet.json`

## 1. 여성 옥스퍼드 버튼다운 셔츠 (앞 플랫레이 사진 1장)

**띠:** 미완성 15건 (사용자 입력 칸) · 예시 값 (EXAMPLE)

### P0 헤더 (분석이 채운 칸 + 빈 칸)

| 필드 | 이름 | PDF에 찍히는 값 | 상태 | 출처 |
|---|---|---|---|---|
| ws.h.brand | 브랜드 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.season | 시즌 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.style_no | 품번 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.style_name | 품명 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.category | 복종·아이템 | *상의 / 셔츠* (추정) | 추정 | ai |
| ws.h.stage | 샘플 단계·회차 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.gender | 성별·연령 | *여성 성인* (추정) | 추정 | ai |
| ws.h.size_system | 사이즈 체계 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.base_size | 기준 사이즈 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.size_range | 사이즈 범위 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.fit | 핏 | *정핏* (추정) | 추정 | template_default |
| ws.h.shell | 겉감 | *면 옥스퍼드* (추정) | 추정 | ai |
| ws.h.shell_comp | 겉감 혼용률·중량 | [확인 필요] | [확인 필요] | — |
| ws.h.colourway | 컬러 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.factory | 공장·담당 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.market | 판매국 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.due | 납기 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.pattern_maker | 패턴 담당 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.measuring | 측정 상태 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.stretch | 신축성 | *없음 (우븐)* (추정) | 추정 | ai |
| ws.h.origin | 제조국 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.source | 디자인 원본 (파일명만) | shirt_front_flatlay.jpg | 확정 | user |
| ws.h.input_type | 입력 종류 | 플랫레이 사진 | 확정 | user |
| ws.h.preview | 미리보기 (저장 SVG) | *flat.front.svg* (추정) | 추정 | engine |
| ws.h.version | 버전 | v1.0 | 확정 | auto |
| ws.h.state | 문서 상태 | 초안 | 확정 | auto |
| ws.h.scale | 축척 | MAIN 1:20 · P1 1:10 · D 1:2 | 확정 | auto |

### SIZE SPEC (P0.SPEC / P4.POM)

| 코드 | 측정 부위 | 기준 사이즈 값 (cm) | 공차 | 출처 |
|---|---|---|---|---|
| A | 총장 (HPS에서) | 76.0 | [확인 필요] | user |
| B | 가슴 단면 | *56.0* (추정) | [확인 필요] | computed · 신뢰도 medium |
| C | 밑단 단면 | *54.0* (추정) | [확인 필요] | computed · 신뢰도 medium |
| D | 어깨너비 | *47.0* (추정) | [확인 필요] | computed · 신뢰도 medium |
| F | 소매 길이 | *64.0* (추정) | [확인 필요] | computed · 신뢰도 low |
| H | 커프스 높이 | *6.5* (추정) | [확인 필요] | computed · 신뢰도 medium |
| P | 포켓 너비 | *12.0* (추정) | [확인 필요] | computed · 신뢰도 medium |

### 디테일 사양표 (P1.DS) · 콜아웃

| DS | 콜아웃 | 부위 / 유형 | 이름 | 수·방향·좌우 | 판독 | 상태 |
|---|---|---|---|---|---|---|
| DS01 | F01 | neck_collar / collar.button_down | 버튼다운 칼라 | {"count": 2} | confirmed | 추정 |
| DS02 | F02 | closure / placket.front | 겉 앞단 | {} | confirmed | 추정 |
| DS03 | F03 | closure / button | 단추 | {"count": 7} | confirmed | 추정 |
| DS04 | F04 | closure / buttonhole | 단추구멍 | {"direction": "vertical"} | confirmed | 추정 |
| DS05 | B01 | neck_collar / collar.button_down | 버튼다운 칼라 | {} | inferred (IR-SH-03) | 추정 |
| DS06 | F05 | sleeve_cuff / cuff.barrel | 배럴 커프스 | {"count": 1, "corner": "square"} | confirmed | 추정 |
| DS07 | B02 | sleeve_cuff / placket.sleeve | 소매 트임(검렛·바인딩) | {} | inferred (IR-SH-06) | 추정 |
| DS08 | B03 | sleeve_cuff / pleat.cuff | 커프스 턱 | {} | inferred (IR-SH-07) | 추정 |
| DS09 | F06 | pocket / patch | 패치 포켓 | {"side": "wearer_left", "corner": "pointed"} | confirmed | 추정 |
| DS10 | F07 | seamline / yoke.front | 앞 요크(어깨 넘어온 선) | {} | confirmed | 추정 |
| DS11 | B04 | seamline / yoke.back | 뒤 요크 | {} | inferred (IR-SH-01) | 추정 |
| DS12 | F08 | hem_vent / hem.curved | 라운드(셔츠테일) 밑단 | {} | confirmed | 추정 |

### 재봉선 (P1.VIEW, 기준점 → 기준점)

| id | 종류 | 부위 | 뷰 | 구간 | 판독·규칙 | PDF |
|---|---|---|---|---|---|---|
| S01 | seam | seamline.yoke.front | front | seam:neck → seam:armhole | confirmed | P1.VIEW |
| S02 | seam | seamline.yoke.back | back | CBN+param:yoke_depth → seam:armhole | inferred · IR-SH-01 | P1.VIEW + △추정 |
| S03 | seam | neck_collar.collar.button_down | front | STAND_CF → HPS | confirmed | P1.VIEW |
| S04 | seam | neck_collar.collar.button_down | back | CBN → HPS | inferred · IR-SH-03 | P1.VIEW + △추정 |
| S05 | seam | silhouette | front | SP → UA | confirmed | P1.VIEW |
| S06 | seam | silhouette | back | SP → UA | inferred · IR-CM-03 | P1.VIEW + △추정 |
| S07 | seam | silhouette | front+back | UA → HEM_S | inferred · IR-SH-08 | P1.VIEW + △추정 |
| S08 | seam | sleeve_cuff.sleeve.set_in | front+back | UA → CUFF_I | inferred · IR-SH-08 | P1.VIEW + △추정 |
| S09 | seam | closure.placket.front | front | STAND_CF → HEM_C | confirmed | P1.VIEW |
| S10 | seam | sleeve_cuff.cuff.barrel | front | CUFF_O → CUFF_I | confirmed | P1.VIEW |
| S10b | seam | sleeve_cuff.cuff.barrel | back | CUFF_O → CUFF_I | inferred · IR-SH-06 | P1.VIEW + △추정 |
| S11 | seam | sleeve_cuff.placket.sleeve | back | CUFF_O~CUFF_I@0.5 → param:sleeve_placket_length | inferred · IR-SH-06 | P1.VIEW + △추정 |
| S12 | edge | hem_vent.hem.curved | front | HEM_C → HEM_S | confirmed | P1.VIEW |
| S12b | edge | hem_vent.hem.curved | back | HEM_C → HEM_S | inferred · IR-SH-10 | P1.VIEW + △추정 |
| S13 | topstitch | pocket.patch | front | POC_TL → POC_TR | confirmed | P1.VIEW |
| S14 | hidden | neck_collar.collar.button_down | front+back | CFN → HPS | inferred · IR-CM-05 | P1.VIEW + △추정 |

### 봉제 사양 (P3.SEAM + SOP)

| 위치 | 봉제 형태 | 스티치 (ISO 4915) | 땀수 | 시접 | 상침 | 판독 |
|---|---|---|---|---|---|---|
| S01 앞 요크(어깨 넘어온 선) seam:neck→seam:armhole (앞) | 겹쳐박기 | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 보임 |
| S02 뒤 요크 CBN+param:yoke_depth→seam:armhole (뒤) | 겹쳐박기 | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 추정 · IR-SH-01 |
| S03 버튼다운 칼라 STAND_CF→HPS (앞) | 일반 봉제 | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 보임 |
| S04 버튼다운 칼라 CBN→HPS (뒤) | 일반 봉제 | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 추정 · IR-SH-03 |
| S05 몸판 실루엣 SP→UA (앞) | 쌈솔 | 이중환봉(401) | [확인 필요] | [공장 기준] | 상침 2줄 | 보임 |
| S06 몸판 실루엣 SP→UA (뒤) | 쌈솔 | 이중환봉(401) | [확인 필요] | [공장 기준] | 상침 2줄 | 추정 · IR-CM-03 |
| S07 몸판 실루엣 UA→HEM_S (앞·뒤) | 쌈솔 | 이중환봉(401) | [확인 필요] | [공장 기준] | 상침 2줄 | 추정 · IR-SH-08 |
| S08 셋인 소매 UA→CUFF_I (앞·뒤) | 쌈솔 | 이중환봉(401) | [확인 필요] | [공장 기준] | 상침 2줄 | 추정 · IR-SH-08 |
| S09 겉 앞단 STAND_CF→HEM_C (앞) | 겹쳐박기 | 본봉(301) | [확인 필요] | [공장 기준] | 상침 2줄 | 보임 |
| S10 배럴 커프스 CUFF_O→CUFF_I (앞) | 일반 봉제 | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 보임 |
| S10b 배럴 커프스 CUFF_O→CUFF_I (뒤) | 일반 봉제 | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 추정 · IR-SH-06 |
| S11 소매 트임(검렛·바인딩) CUFF_O~CUFF_I@0.5→param:sleeve_placket_length (뒤) | 일반 봉제 | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 추정 · IR-SH-06 |
| S12 라운드(셔츠테일) 밑단 HEM_C→HEM_S (앞) | 접어박기(단처리) | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 보임 |
| S12b 라운드(셔츠테일) 밑단 HEM_C→HEM_S (뒤) | 접어박기(단처리) | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 추정 · IR-SH-10 |
| S13 패치 포켓 POC_TL→POC_TR (앞) | 겹쳐박기 | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 보임 |
| S14 버튼다운 칼라 CFN→HPS (앞·뒤) | 일반 봉제 | 본봉(301) | [확인 필요] | [공장 기준] | — | 추정 · IR-CM-05 |

### 원단·부자재 (P2.BOM, 앞 4행은 P0.BOM)

| ID | 구분 | 품명 | 장당 소요량 | 판독 |
|---|---|---|---|---|
| B01 | 겉감 | 면 옥스퍼드 (추정) | — | confirmed |
| B02 | 심지 | 접착 심지 (추정) | — | inferred (IR-SH-04) |
| B03 | 부자재 | 4구멍 단추 (추정) | 11개 (도식 계산, 여분 0) | confirmed |

### 디테일 확대도 배치 (P1-D, 1:2)

| D | 부위 | 콜아웃 | 조건 | 순위 | 크롭 지면 mm | 칸 | 비고 |
|---|---|---|---|---|---|---|---|
| D01 | 버튼다운 칼라 (앞) | F01 | DV-01 | 1 | 60.0 × 81.0 | P1-D(1).ROW1.L1 | — |
| D02 | 겉 앞단 (앞) | F02 | DV-03 | 1 | 62.5 × 63.0 | P1-D(1).ROW1.L2 | — |
| D03 | 버튼다운 칼라 (뒤) | B01 | DV-01 | 1 | 110.0 × 39.5 | P1-D(1).ROW2.Wh1 | 추정 띠 |
| D04 | 배럴 커프스 (앞) | F05 | DV-01 | 2 | 75.5 × 75.5 | P1-D(2).ROW1.L1 | — |
| D05 | 소매 트임(검렛·바인딩) (뒤) | B02 | DV-01 | 2 | 80.5 × 80.5 | P1-D(2).ROW1.L2 | 추정 띠 |
| D06 | 패치 포켓 (앞) | F06 | DV-01 | 3 | 70.0 × 77.5 | P1-D(2).ROW2.L1 | — |
| D07 | 뒤 요크 (뒤) | B04 | DV-04 | 4 | 50.0 × 55.0 | P1-D(2).ROW2.L2 | 추정 띠 |

### 작업 시 주의사항 (P0.NOTE) · 확인 질문 (P3.Q)

- ★ 깃 끝 단추 2개 보임
- 추정 재봉선 9개 → P1 △추정 · P3
- 확인 필요 질문 5건 → P3.Q
- 뒤 사진 없음: 뒤 뷰는 구조선만 추정

| 대상 | 질문 | 규칙 |
|---|---|---|
| C09 | 요크: 2겹 / 1겹? | IR-SH-02 |
| S07 | 쌈솔 / 일반(오버로크)? | IR-SH-08 |
| C10 | 뒤 칼라 CB 단추 있음 / 없음? | IR-SH-05 |
| C07 | 소매 턱 수·방향? | IR-SH-07 |
| back | 뒤 박스 주름 유무 (뒤 사진 없음) | IR-CM-10 |

## 2. 레이스 요크·비즈·퍼프 소매·3단 티어·러플 맥시 원피스 (앞 플랫레이 사진 1장)

**띠:** 미완성 15건 (사용자 입력 칸) · 예시 값 (EXAMPLE)

### P0 헤더 (분석이 채운 칸 + 빈 칸)

| 필드 | 이름 | PDF에 찍히는 값 | 상태 | 출처 |
|---|---|---|---|---|
| ws.h.brand | 브랜드 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.season | 시즌 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.style_no | 품번 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.style_name | 품명 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.category | 복종·아이템 | *원피스 / 원피스* (추정) | 추정 | ai |
| ws.h.stage | 샘플 단계·회차 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.gender | 성별·연령 | *여성 성인* (추정) | 추정 | ai |
| ws.h.size_system | 사이즈 체계 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.base_size | 기준 사이즈 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.size_range | 사이즈 범위 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.fit | 핏 | *정핏* (추정) | 추정 | template_default |
| ws.h.shell | 겉감 | *면 보일 (비침)* (추정) | 추정 | ai |
| ws.h.shell_comp | 겉감 혼용률·중량 | [확인 필요] | [확인 필요] | — |
| ws.h.colourway | 컬러 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.factory | 공장·담당 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.market | 판매국 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.due | 납기 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.pattern_maker | 패턴 담당 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.measuring | 측정 상태 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.stretch | 신축성 | *없음 (우븐)* (추정) | 추정 | ai |
| ws.h.origin | 제조국 | (빈칸 · 미완성) | (빈칸) | user |
| ws.h.source | 디자인 원본 (파일명만) | dress_front_flatlay.jpg | 확정 | user |
| ws.h.input_type | 입력 종류 | 플랫레이 사진 | 확정 | user |
| ws.h.preview | 미리보기 (저장 SVG) | *flat.front.svg* (추정) | 추정 | engine |
| ws.h.version | 버전 | v1.0 | 확정 | auto |
| ws.h.state | 문서 상태 | 초안 | 확정 | auto |
| ws.h.scale | 축척 | MAIN 1:20 · P1 1:10 · D 1:2 | 확정 | auto |

### SIZE SPEC (P0.SPEC / P4.POM)

| 코드 | 측정 부위 | 기준 사이즈 값 (cm) | 공차 | 출처 |
|---|---|---|---|---|
| A | 총장 (HPS에서) | 120.0 | [확인 필요] | user |
| B | 가슴 단면 | *45.0* (추정) | [확인 필요] | computed · 신뢰도 medium |
| C | 밑단 단면 | *96.0* (추정) | [확인 필요] | computed · 신뢰도 low |
| D | 어깨너비 | *36.0* (추정) | [확인 필요] | computed · 신뢰도 low |
| E | 가슴 밑 절개 높이 (HPS에서) | *30.0* (추정) | [확인 필요] | computed · 신뢰도 medium |
| F | 소매 길이 | *24.0* (추정) | [확인 필요] | computed · 신뢰도 medium |
| I | 목너비 | *24.0* (추정) | [확인 필요] | computed · 신뢰도 medium |
| J | 앞목 깊이 | *12.0* (추정) | [확인 필요] | computed · 신뢰도 medium |
| R1 | 러플 높이 | *12.0* (추정) | [확인 필요] | computed · 신뢰도 medium |

### 디테일 사양표 (P1.DS) · 콜아웃

| DS | 콜아웃 | 부위 / 유형 | 이름 | 수·방향·좌우 | 판독 | 상태 |
|---|---|---|---|---|---|---|
| DS01 | F01 | neck_collar / neck.square | 스퀘어넥 | {} | confirmed | 추정 |
| DS02 | B01 | closure / zip.invisible | 콘실 지퍼 | {} | inferred (IR-DR-01) | 추정 |
| DS03 | F02 | sleeve_cuff / sleeve.puff | 퍼프 소매 | {} | confirmed | 추정 |
| DS04 | F03 | sleeve_cuff / cuff.elastic | 고무줄 소매부리 | {} | inferred (IR-DR-10) | [확인 필요] |
| DS05 | F04 | seamline / yoke.lace | 레이스·시스루 요크 | {} | confirmed | 추정 |
| DS06 | F05 | seamline / empire_seam | 가슴 밑 절개 | {} | confirmed | 추정 |
| DS07 | F06 | shaping / gather | 개더 | {} | confirmed | 추정 |
| DS08 | F07 | seamline / tier_seam | 티어 이음선 | {"count": 2} | confirmed | 추정 |
| DS09 | F08 | shaping / gather | 개더 | {} | confirmed | 추정 |
| DS10 | F09 | decoration / bead | 비즈 | {"side": "center"} | confirmed (IR-DR-13) | [확인 필요] |
| DS11 | F10 | decoration / ruffle | 러플 | {} | confirmed | 추정 |

### 재봉선 (P1.VIEW, 기준점 → 기준점)

| id | 종류 | 부위 | 뷰 | 구간 | 판독·규칙 | PDF |
|---|---|---|---|---|---|---|
| S01 | seam | silhouette | front+back | HPS → SP | inferred · IR-CM-02 | P1.VIEW + △추정 |
| S02 | seam | sleeve_cuff.sleeve.puff | front | SP → UA | confirmed | P1.VIEW |
| S03 | seam | sleeve_cuff.sleeve.puff | back | SP → UA | inferred · IR-CM-03 | P1.VIEW + △추정 |
| S04 | seam | silhouette | front+back | UA → HEM_S | inferred · IR-CM-01 | P1.VIEW + △추정 |
| S05 | seam | seamline.yoke.lace | front | CF@0.10 → seam:armhole | confirmed | P1.VIEW |
| S06 | seam | seamline.empire_seam | front | CF@0.25 → seam:side | confirmed | P1.VIEW |
| S07 | seam | seamline.empire_seam | back | CB@0.25 → seam:side | inferred · IR-DR-14 | P1.VIEW + △추정 |
| S08 | seam | seamline.tier_seam | front | CF@0.50 → seam:side | confirmed | P1.VIEW |
| S09 | seam | seamline.tier_seam | front | CF@0.75 → seam:side | confirmed | P1.VIEW |
| S10 | seam | seamline.tier_seam | back | CB@0.50 → seam:side | inferred · IR-DR-03 | P1.VIEW + △추정 |
| S11 | seam | seamline.tier_seam | back | CB@0.75 → seam:side | inferred · IR-DR-03 | P1.VIEW + △추정 |
| S12 | seam | decoration.ruffle | front | HEM_C → HEM_S | confirmed | P1.VIEW |
| S12b | seam | decoration.ruffle | back | HEM_C → HEM_S | inferred · IR-CM-04 | P1.VIEW + △추정 |
| S13 | edge | decoration.ruffle | front+back | HEM_C → HEM_S | inferred · IR-DR-08 | P1.VIEW + △추정 |
| S14 | seam | closure.zip.invisible | back | CBN → CB@0.40 | inferred · IR-DR-01 | P1.VIEW + △추정 |
| S15 | hidden | neck_collar.trim.facing | inside | CFN → HPS | inferred · IR-DR-11 | P1.VIEW + △추정 |

### 봉제 사양 (P3.SEAM + SOP)

| 위치 | 봉제 형태 | 스티치 (ISO 4915) | 땀수 | 시접 | 상침 | 판독 |
|---|---|---|---|---|---|---|
| S01 몸판 실루엣 HPS→SP (앞·뒤) | 통솔 | 본봉(301) | [확인 필요] | [공장 기준] | — | 추정 · IR-CM-02 |
| S02 퍼프 소매 SP→UA (앞) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 보임 |
| S03 퍼프 소매 SP→UA (뒤) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 추정 · IR-CM-03 |
| S04 몸판 실루엣 UA→HEM_S (앞·뒤) | 통솔 | 본봉(301) | [확인 필요] | [공장 기준] | — | 추정 · IR-CM-01 |
| S05 레이스·시스루 요크 CF@0.10→seam:armhole (앞) | 덧대 달기(레이스·아플리케) | 본봉(301) | [확인 필요] | [공장 기준] | 상침 1줄 | 보임 |
| S06 가슴 밑 절개 CF@0.25→seam:side (앞) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 보임 |
| S07 가슴 밑 절개 CB@0.25→seam:side (뒤) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 추정 · IR-DR-14 |
| S08 티어 이음선 CF@0.50→seam:side (앞) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 보임 |
| S09 티어 이음선 CF@0.75→seam:side (앞) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 보임 |
| S10 티어 이음선 CB@0.50→seam:side (뒤) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 추정 · IR-DR-03 |
| S11 티어 이음선 CB@0.75→seam:side (뒤) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 추정 · IR-DR-03 |
| S12 러플 HEM_C→HEM_S (앞) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 보임 |
| S12b 러플 HEM_C→HEM_S (뒤) | 개더 달기 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 추정 · IR-CM-04 |
| S13 러플 HEM_C→HEM_S (앞·뒤) | 접어박기(단처리) | 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 추정 · IR-DR-08 |
| S14 콘실 지퍼 CBN→CB@0.40 (뒤) | 일반 봉제 | 본봉(301) + 3사 오버로크(504) | [확인 필요] | [공장 기준] | — | 추정 · IR-DR-01 |

### 원단·부자재 (P2.BOM, 앞 4행은 P0.BOM)

| ID | 구분 | 품명 | 장당 소요량 | 판독 |
|---|---|---|---|---|
| B01 | 겉감 | 면 보일 (비침) (추정) | — | confirmed |
| B02 | 부자재 | 코튼 레이스 (추정) | — | confirmed |
| B03 | 부자재 | 비즈 (추정) | — | confirmed |
| B04 | 부자재 | 콘실 지퍼 (추정) | — | inferred (IR-DR-01) |
| B05 | 부자재 | 소매부리 고무줄 [확인 필요] | — | inferred (IR-DR-10) |
| B06 | 안감 | 안감 (유무·범위) [확인 필요] | — | inferred (IR-DR-06) |

### 디테일 확대도 배치 (P1-D, 1:2)

| D | 부위 | 콜아웃 | 조건 | 순위 | 크롭 지면 mm | 칸 | 비고 |
|---|---|---|---|---|---|---|---|
| D01 | 스퀘어넥 (앞) | F01 | DV-01 | 1 | 65.0 × 80.0 | P1-D(1).ROW1.L1 | — |
| D02 | 콘실 지퍼 (뒤) | B01 | DV-03 | 1 | 40.0 × 60.0 | P1-D(1).ROW1.L2 | 추정 띠 |
| D03 | 퍼프 소매 (앞) | F02 | DV-01 | 2 | 90.0 × 100.0 | P1-D(1).ROW2.L1 | — |
| D04 | 레이스·시스루 요크 (앞) | F04 | DV-05 | 4 | 65.0 × 90.0 | P1-D(1).ROW2.L2 | — |
| D05 | 가슴 밑 절개 (앞) | F05 | DV-04 | 4 | 55.0 × 50.0 | P1-D(2).ROW1.L1 | — |
| D06 | 티어 이음선 (앞) | F07 | DV-04 | 4 | 55.0 × 50.0 | P1-D(2).ROW1.L2 | — |
| D07 | 러플 (앞) | F10 | DV-05 | 5 | 55.0 × 75.0 | P1-D(2).ROW2.L1 | — |

### 작업 시 주의사항 (P0.NOTE) · 확인 질문 (P3.Q)

- ★ 스퀘어넥
- ★ 요크 가운데 비즈 군집
- 추정 재봉선 10개 → P1 △추정 · P3
- 확인 필요 질문 8건 → P3.Q
- 뒤 사진 없음: 뒤 뷰는 구조선만 추정
- MVP 템플릿 없음: 블록 dress_waist_seam 조합 (D15·T40)

| 대상 | 질문 | 규칙 |
|---|---|---|
| C10 | 여밈: 뒤 콘실 / 옆 콘실 / 뒤 단추? | IR-DR-01 |
| C11 | 안감: 전체 / 몸판만 / 스커트만 / 없음? | IR-DR-06 |
| S13 | 러플 끝: 롤 오바 / 접어박기? | IR-DR-08 |
| C06 | 소매부리: 고무줄 / 바이어스 / 커프? | IR-DR-10 |
| C04 | 레이스 부착: 덧대기 / 이음? | IR-DR-12 |
| C04a | 비즈: 손작업 / 기계 / 외주? 개수? | IR-DR-13 |
| S07 | 뒤: 같은 절개 / 셔링? | IR-DR-14 |
| back | 뒤 장식 유무 (뒤 사진 없음) | IR-CM-10 |
