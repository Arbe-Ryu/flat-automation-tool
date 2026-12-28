# 남성 품목 POM 기본값·허용 범위 v1 (이탈리아 사이즈 차트 + 무신사 비교)

- 작성일: 2026-10-28 (KST). PRD와 템플릿은 수정하지 않았습니다. 같은 내용의 CSV: `_v2/pom_defaults_men_v1.csv`
- 입력: 이탈리아 사이즈 차트 PDF p.2 (번역 `_v2/size_chart_it_ko.md`)
- 비교 1: 무신사 남성·유니섹스 상품 중 사이즈 L 또는 100 표본 (`_v2/research/msm_sources.csv`)
- 비교 2: 공공 정장 치수표 100호. 울산 중구 표를 아이핏이 인용한 것입니다 (https://ifit.ai.kr/magazine/mens-clothing-size-guide/).
- 둘레는 단면(½), 어깨·길이는 전체 값입니다.

## 1. 기준 사이즈 매핑: 한국 남성 100 → **IT 50**

- 한국 남성 상의 호칭 95·100·105는 **인체 가슴둘레(cm)**입니다(https://ifit.ai.kr/magazine/mens-clothing-size-guide/).
  - 유통에서는 95 = M, 100 = L로 붙이는 관습이 있습니다(같은 출처).
  - 요청서의 "M/100"은 이 관습과 다릅니다. 여기서는 **숫자 100(가슴 100)**을 기준으로 삼았습니다.

| 인체 항목 | 한국 100호 / 한국 남성 평균 | IT 48 | IT 50 | IT 52 |
|---|---|---|---|---|
| 가슴둘레 | 100 (호칭) / Size Korea 6차 20대 95,95, 30대 99,16 | 96 | **100 (0)** | 104 |
| 허리둘레 | — / 20대 78,79, 30대 83,64 | 86 | 90 (+6,4 vs 30대) | 94 |
| 엉덩이둘레 | — / 20대 94,69, 30대 95,73 | 98 | 102 (+6,3 vs 30대) | 106 |
| 목둘레 | 공공 셔츠 100호 40,5 / 20대 36,64, 30대 37,71 | 42 | 43 | 44 |

Size Korea 남성 6차 출처: https://sizekorea.kr/human-info/body-shape-class/std-body-shape?gender=M&measDegree=6

**판단**
- 가슴이 정확히 일치하므로 상의 기준은 **IT 50**입니다.
- 단, IT 남성 표는 한국 남성보다 허리·엉덩이가 6 cm 이상 큽니다.
  - 하의(팬츠)는 IT 계산값을 쓰지 않고 무신사 값을 유지했습니다.
  - 허리 기준으로는 IT 44(79)~46(82)이 한국 20~30대에 가깝습니다.
- 한국 95호(유통 M)는 IT 48(96, +1)에 대응합니다.
- 기타 대응: 90 → IT 44(88, −2) 또는 46(92, +2), 105 → IT 52(104, −1), 110 → IT 54(108, −2)
- 한국 호칭 간격은 5 cm, IT는 4 cm이므로 단계가 점점 어긋납니다.

## 2. 품목별 여유 (PDF p.2의 남성 품목 칸 우선)

| 품목 | 사용한 PDF 칸 | 가슴 여유 | 근거 |
|---|---|---|---|
| 셔츠 | Camicia e Gilet (셔츠·조끼) | 10~14 | PDF 지정 |
| 재킷 | Giacca modellata (피티드 재킷) | 인쇄 2~18 **[판독 확인 필요: 12~18 오타 가능성]** | 재킷 칸이 두 개 있습니다. 무신사 L/100 재킷 가슴 여유 +14와 가장 가까운 칸을 골랐습니다(중앙 15, 12~18일 때). Giacca lenta(16~22)는 중앙 19 |
| 코트 | Cappotto e Giaccone (코트·두꺼운 재킷) | 20~26 | PDF 지정. 무신사 코트 여유는 +30으로 레인코트 칸(24~30)에 더 가까움 |
| 티셔츠 | 해당 칸 없음 | — | 무신사 L/100 값 유지. 가슴 여유 +12는 셔츠 칸 수준 |
| 팬츠 | 해당 칸 없음 | — | 무신사 값 유지. 인체 엉덩이 길이·밑위 깊이·무릎 길이는 PDF 값을 씀 |

- 범위: 남성 칸은 정렬된 등급이 아니라 품목 분류입니다. 그래서 인접 칸 대신 **해당 칸 자체의 범위**를 썼습니다.
- 무신사 P5~P95는 비교 열에 두었습니다.

## 3. IT 계산값 vs 무신사 L/100 vs 공공 정장 100호 (단면)

| 품목 | POM | IT 계산값 | 무신사 중앙값 | 차이 | 공공 정장 100호 |
|---|---|---|---|---|---|
| 셔츠 | MSH-B 가슴 단면 | 56 | 63 | -7 | 54 |
| 셔츠 | MSH-C 밑단 단면 (엉덩이 여유 적용) | 57 | 61 | -4 |  |
| 셔츠 | MSH-D 어깨너비 | 47,25 | 54 | -6,75 | 46 |
| 재킷 | MJK-02 가슴 단면 | 55 | 57 | -2 | 52 |
| 재킷 | MJK-03 허리 단면 | 50,5 |  |  | 46 |
| 재킷 | MJK-X1 엉덩이(밑단) 단면 | 57,5 | 57 | +0,5 |  |
| 재킷 | MJK-05 어깨너비 | 47,75 | 49,5 | -1,75 | 46 |
| 코트 | MCT-02 가슴 단면 | 61,5 | 65 | -3,5 |  |
| 코트 | MCT-X2 엉덩이 단면 | 61,5 | 65 | -3,5 |  |
| 코트 | MCT-03 어깨너비 | 49 | 53,8 | -4,8 |  |

- 가장 큰 차이는 **셔츠 가슴 −7과 어깨 −6,75**입니다.
  - 무신사 셔츠 L 어깨 중앙값 54는 오버핏·드롭숄더 경향입니다.
  - 공공 정장표(54 / 46)는 IT 계산값(56 / 47,25)에 더 가깝습니다.
- 코트: 가슴 −3,5, 어깨 −4,8
- 재킷: IT 값(55 / 47,75)이 무신사(57 / 49,5)와 정장표(52 / 46) 사이에 있습니다.

## 4. 품목별 표

### 셔츠

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 구분 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 | 공공 정장 100호 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MSH-A | 총장 | Body length | HPS~밑단 | 76.5 | 69.0 | 82.0 | 총장 > 진동 깊이 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=155).  | — | 무신사 P5~P95 |  | 76.5 |  | 69.0~82.0 | 76 |
| MSH-B | 가슴 단면 | Chest width (1/2) | 진동 밑점 아래 평면 | 56 | 55 | 57 | 소매부리 ≤ 암홀 [관행] | IT size chart PDF p.2; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | IT 50 인체 가슴둘레 100 + "Camicia e Gilet" 여유 10~14(중앙 12) → ÷2. 무신사 L/100 n=155 | 셔츠·조끼 | "Camicia e Gilet" 칸 자체 범위 | 56 | 63.0 | -7 | 57.0~71.0 | 54 |
| MSH-X1 | 허리 단면 | Waist width (1/2) | 허리선 평면 | 51.5 | 50 | 53 | 허리 ≤ 가슴 (피티드) | IT size chart PDF p.2 | IT 50 인체 허리둘레 90 + "Camicia e Gilet" 여유 10~16(중앙 13) → ÷2. 한국 남성 허리(Size Korea 6차 30대 83,6 / 20대 78,8)는 IT 50 허리 90보다 작음 → 한국 체형 보정 시 IT 46(82)~44(79) 허리 사용 권장 | 셔츠·조끼 | "Camicia e Gilet" 칸 자체 범위 | 51.5 |  |  |  |  |
| MSH-C | 밑단 단면 (엉덩이 여유 적용) | Hem width (1/2) | 밑단 평면 | 57 | 56 | 58 | 셔츠 밑단이 엉덩이 높이에 걸리면 밑단 ≥ 엉덩이 완성치 [원리] | IT size chart PDF p.2; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | IT 50 인체 엉덩이둘레 102 + "Camicia e Gilet" 여유 10~14(중앙 12) → ÷2. 무신사 L/100 n=34 | 셔츠·조끼 | "Camicia e Gilet" 칸 자체 범위 | 57 | 61.0 | -4 | 56.0~68.5 |  |
| MSH-D | 어깨너비 | Shoulder width | SP~SP 직선 | 47.25 | 47 | 47.5 | 목너비 < 어깨너비 [원리] | IT size chart PDF p.2; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | 인체 ½어깨 23×2=46 + 어깨 여유 1~1,5. 전체 어깨에 더하는 것으로 해석. ½어깨에 더하면 48.5 → 확인 필요. 무신사 값이 큰 것은 드롭숄더 경향 | 셔츠·조끼 | 칸 자체 범위 | 47.25 | 54.0 | -6.75 | 48.0~62.0 | 46 |
| MSH-E | 진동 깊이 (겨드랑 깊이 + 진동 내림) | Armhole depth | PDF 겨드랑 깊이 기준점 → 진동 밑점 [기준점 확인 필요] | 29 | 27.5 | 30.5 | 진동 깊이 < 총장 [원리] | IT size chart PDF p.2 | 겨드랑 깊이 25,5 + 진동 내림 2~5. 무신사 "암홀"(직선)과 측정법이 달라 비교하지 않음 | 셔츠·조끼 | 칸 자체 범위 | 29 |  |  |  |  |
| MSH-F | 소매 길이 | Sleeve length | SP~커프스 끝 | 61.0 | 30.0 | 64.5 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=153). P5 30은 반소매 혼입. 참고: IT 50 인체 팔길이 66(p.2). 공공 정장 셔츠 100호 소매 86은 화장(CB 기준)으로 보임 | — | 무신사 P5~P95 |  | 61.0 |  | 30.0~64.5 |  |
| MSH-G | 커프스 폭 (단면) | Cuff width | 커프스 단면 | 12.0 | 11.0 | 23.0 | 커프스 둘레 ≥ 인체 손목둘레 23 (IT 50) [원리: 손이 빠져야 하는 것은 아니지만 손목 통과] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=28).  | — | 무신사 P5~P95 |  | 12.0 |  | 11.0~23.0 |  |
| MSH-H | 목둘레 (인체 기준) | Neck circumference (body) | 인체 목둘레 | 43 |  |  | 칼라 둘레 ≥ 인체 목둘레 [원리] | IT size chart PDF p.2 | 셔츠 칸은 값 없음. 칼라 둘레 = 목둘레 + [확인 필요] | 셔츠·조끼 | — | 43 |  |  |  |  |
| MSH-I | 허리선 위치 (뒤 허리길이) | Back waist length | 뒷목점~허리선 | 49 |  |  |  | IT size chart PDF p.2 | 셔츠 칸은 "------------"(값 없음) → 인체값 49 그대로 | 셔츠·조끼 | PDF 값 없음 | 49 |  |  |  |  |
| MSH-X2 | 소매통 단면 | Bicep (1/2) | 진동 밑점 수직 |  |  |  | 소매통 단면 ≥ 인체 위팔둘레/2 = 17 (IT 50 위팔 34) [원리] | — | 확인 필요. PDF에 위팔 여유 없음 | — | — |  |  |  |  |  |

### 티셔츠

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 구분 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 | 공공 정장 100호 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MTS-A | 총장 | Body length | HPS~밑단 | 69.0 | 63.0 | 74.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=72).  | — | 무신사 P5~P95 |  | 69.0 |  | 63.0~74.0 |  |
| MTS-B | 가슴 단면 | Chest (1/2) | 진동 밑점 아래 평면 | 56.0 | 51.5 | 61.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=72). PDF에 티셔츠 칸 없음. 인체 가슴 100 대비 여유 +12 = 셔츠 칸(10~14)과 같은 수준 | — | 무신사 P5~P95 |  | 56.0 |  | 51.5~61.0 |  |
| MTS-C | 밑단 단면 | Hem (1/2) | 밑단 평면 | 55.8 | 52.0 | 62.5 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=18).  | — | 무신사 P5~P95 |  | 55.8 |  | 52.0~62.5 |  |
| MTS-D | 어깨너비 | Shoulder | SP~SP | 51.2 | 44.0 | 56.0 | 목너비 < 어깨너비 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=72). 인체 어깨 46보다 +5 → 드롭숄더 경향. 레귤러 핏이면 46~47(인체+셔츠 여유 1~1,5) | — | 무신사 P5~P95 |  | 51.2 |  | 44.0~56.0 |  |
| MTS-E | 소매 길이 | Sleeve | SP~소매단 | 22.0 | 19.0 | 26.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=72).  | — | 무신사 P5~P95 |  | 22.0 |  | 19.0~26.0 |  |
| MTS-F | 소매부리 단면 | Sleeve opening | 소매단 평면 | 19.6 | 17.5 | 21.5 | 소매부리 ≤ 소매통 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=18).  | — | 무신사 P5~P95 |  | 19.6 |  | 17.5~21.5 |  |
| MTS-G | 암홀 (직선) | Armhole straight | SP~진동 밑점 | 25.6 | 23.0 | 29.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=18).  | — | 무신사 P5~P95 |  | 25.6 |  | 23.0~29.0 |  |

### 팬츠

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 구분 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 | 공공 정장 100호 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MPT-01 | 허리 단면 | Waist (1/2) | 허리밴드 위끝 평면 | 41.5 | 36.0 | 43.5 | 허리 ≤ 엉덩이 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=106). IT 50 인체 허리 90(½=45)보다 작음 → 한국 남성 100호의 하의는 허리 기준 IT 44~46 체형(79~82)에 해당 (Size Korea 6차 20대 78,8, 30대 83,6). PDF에 바지 여유 없음 | — | 무신사 P5~P95 |  | 41.5 |  | 36.0~43.5 |  |
| MPT-04 | 엉덩이 단면 | Hip (1/2) | 엉덩이 위치 평면 | 57.0 | 52.0 | 63.0 | 2×허벅지 ≥ 엉덩이 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=95). IT 50 인체 엉덩이 102(½=51) → 여유 +12 | — | 무신사 P5~P95 |  | 57.0 |  | 52.0~63.0 |  |
| MPT-05 | 엉덩이 위치 (허리부터) | Hip depth | 허리선~엉덩이선 수직 | 19.4 | 18.2 | 20.2 | 엉덩이 위치 < 앞밑위 [원리] | IT size chart PDF p.2 | 인체값(엉덩이 길이). 범위는 IT 44~54 사이즈 폭 | — | PDF 44~54 값 | 19.4 |  |  |  |  |
| MPT-06 | 앞 밑위 | Front rise | 샅점~앞 허리 위끝 | 34.0 | 29.5 | 37.0 | 앞밑위 > 인체 밑위 깊이 26 (IT 50) [원리: 샅 여유] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=106).  | — | 무신사 P5~P95 |  | 34.0 |  | 29.5~37.0 |  |
| MPT-08 | 허벅지 단면 | Thigh (1/2) | 샅 아래 평면 | 36.5 | 32.5 | 41.0 | 밑단 ≤ 허벅지 | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=106).  | — | 무신사 P5~P95 |  | 36.5 |  | 32.5~41.0 |  |
| MPT-10 | 무릎 위치 (샅에서) | Knee position from crotch | 샅점~무릎선 | 35 |  |  | 무릎 위치 < 인심 [원리] | IT size chart PDF p.2 | 종합: 인체 무릎 길이 61 − 밑위 깊이 26 = 35. 두 값의 시작점이 모두 허리선이라고 가정 → 확인 필요. 허리부터 무릎까지는 61 | — | — | 35 |  |  |  |  |
| MPT-11 | 밑단 단면 | Leg opening (1/2) | 밑단 평면 | 27.0 | 23.0 | 30.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=106).  | — | 무신사 P5~P95 |  | 27.0 |  | 23.0~30.0 |  |
| MPT-13 | 아웃심 (총장) | Outseam | 허리 위끝~밑단 | 107.0 | 103.5 | 111.0 | 아웃심 > 인심 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=106). 참고: IT 50 인체 바지 길이 110(p.2) | — | 무신사 P5~P95 |  | 107.0 |  | 103.5~111.0 |  |
| MPT-12 | 인심 | Inseam | 샅~밑단 |  |  |  | 인심 ≈ 아웃심 − 앞밑위 [원리 근사] | — | 확인 필요. 원리 근사값: 무신사 중앙값 107 − 34 = 73 (참고) | — | — |  |  |  |  |  |

### 재킷

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 구분 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 | 공공 정장 100호 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MJK-01 | 총장 | Body length | HPS(또는 뒷목)~밑단 | 74.0 | 69.0 | 78.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=85).  | — | 무신사 P5~P95 |  | 74.0 |  | 69.0~78.0 | 72 |
| MJK-02 | 가슴 단면 | Chest (1/2) | 진동 밑점 아래 평면 | 55 | 51 | 59 | 재킷 가슴 ≥ 셔츠 가슴 [관행: 겹쳐 입음] | IT size chart PDF p.2; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | IT 50 인체 가슴둘레 100 + "Giacca modellata" 여유 2~18(중앙 10) → ÷2. [판독 확인 필요] 인쇄값 2~18로 계산함. 12~18이 맞다면 기본값 57.5, 최솟값 56. 무신사 L/100 n=85 | 몸에 맞춘(피티드) 재킷 | "Giacca modellata" 칸 자체 범위 | 55 | 57.0 | -2 | 53.0~63.0 | 52 |
| MJK-03 | 허리 단면 | Waist (1/2) | 허리선 평면 | 50.5 | 49 | 52 | 허리 ≤ 가슴 | IT size chart PDF p.2 | IT 50 인체 허리둘레 90 + "Giacca modellata" 여유 8~14(중앙 11) → ÷2. 한국 남성 허리(Size Korea 6차 30대 83,6 / 20대 78,8)는 IT 50 허리 90보다 작음 → 한국 체형 보정 시 IT 46(82)~44(79) 허리 사용 권장 | 몸에 맞춘(피티드) 재킷 | "Giacca modellata" 칸 자체 범위 | 50.5 |  |  |  | 46 |
| MJK-X1 | 엉덩이(밑단) 단면 | Hip (1/2) | 엉덩이 위치 평면 | 57.5 | 56 | 59 |  | IT size chart PDF p.2; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | IT 50 인체 엉덩이둘레 102 + "Giacca modellata" 여유 10~16(중앙 13) → ÷2. 무신사 L/100 n=18 | 몸에 맞춘(피티드) 재킷 | "Giacca modellata" 칸 자체 범위 | 57.5 | 57.0 | 0.5 | 54.0~62.0 |  |
| MJK-05 | 어깨너비 | Shoulder width | SP~SP 직선 | 47.75 | 47.5 | 48 | 목너비 < 어깨너비 [원리] | IT size chart PDF p.2; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | 인체 ½어깨 23×2=46 + 어깨 여유 1,5~2. 전체 어깨에 더하는 것으로 해석. ½어깨에 더하면 49.5 → 확인 필요. 무신사 값이 큰 것은 드롭숄더 경향 | 몸에 맞춘(피티드) 재킷 | 칸 자체 범위 | 47.75 | 49.5 | -1.75 | 45.5~54.0 | 46 |
| MJK-X2 | 진동 깊이 (겨드랑 깊이 + 진동 내림) | Armhole depth | PDF 겨드랑 깊이 기준점 → 진동 밑점 [기준점 확인 필요] | 27.5 | 26.5 | 28.5 | 진동 깊이 < 총장 [원리] | IT size chart PDF p.2 | 겨드랑 깊이 25,5 + 진동 내림 1~3. 무신사 "암홀"(직선)과 측정법이 달라 비교하지 않음 | 몸에 맞춘(피티드) 재킷 | 칸 자체 범위 | 27.5 |  |  |  |  |
| MJK-X3 | 허리선 위치 (뒤 허리길이) | Back waist length | 뒷목점~허리선 [기준점 확인 필요] | 50.25 | 50 | 50.5 | 허리선 위치 < 총장 [원리] | IT size chart PDF p.2 | 인체 49 + 허리길이 여유 1~1,5 | 몸에 맞춘(피티드) 재킷 | 칸 자체 범위 | 50.25 |  |  |  |  |
| MJK-X4 | 목둘레 (인체 기준) | Neck circumference (body) | 인체 목둘레 | 43 |  |  | 칼라 둘레 ≥ 인체 목둘레 [원리] | IT size chart PDF p.2 | 목둘레선 여유 0,25~0,75(목너비/파임을 넓히는 분량으로 해석, 확인 필요) | 몸에 맞춘(피티드) 재킷 | — | 43 |  |  |  |  |
| MJK-07 | 소매 길이 | Sleeve | SP~소매단 | 63.0 | 61.0 | 66.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=85). 참고: IT 50 인체 팔길이 66 | — | 무신사 P5~P95 |  | 63.0 |  | 61.0~66.0 | 63 |
| MJK-08 | 소매부리 단면 | Sleeve opening | 소매단 평면 | 15.2 | 15.0 | 24.0 | 소매부리 ≤ 소매통 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=16).  | — | 무신사 P5~P95 |  | 15.2 |  | 15.0~24.0 |  |
| MJK-09 | 소매통 단면 | Bicep (1/2) | 진동 밑점 수직 |  |  |  | 소매통 단면 ≥ 인체 위팔/2 = 17 [원리] | — | 확인 필요.  | — | — |  |  |  |  |  |

### 코트

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 구분 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 | 공공 정장 100호 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MCT-01 | 총장 | Body length | HPS~밑단 | 115.0 | 72.0 | 121.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=86). 하프~롱 혼합(P5 72) | — | 무신사 P5~P95 |  | 115.0 |  | 72.0~121.0 |  |
| MCT-02 | 가슴 단면 | Chest (1/2) | 진동 밑점 아래 평면 | 61.5 | 60 | 63 | 코트 가슴 ≥ 재킷 가슴 [관행] | IT size chart PDF p.2; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | IT 50 인체 가슴둘레 100 + "Cappotto e Giaccone" 여유 20~26(중앙 23) → ÷2. 무신사 L/100 n=86 | 코트·두꺼운 재킷(하프코트) | "Cappotto e Giaccone" 칸 자체 범위 | 61.5 | 65.0 | -3.5 | 60.0~69.0 |  |
| MCT-X1 | 허리 단면 | Waist (1/2) | 허리선 평면 | 54.5 | 53 | 56 |  | IT size chart PDF p.2 | IT 50 인체 허리둘레 90 + "Cappotto e Giaccone" 여유 16~22(중앙 19) → ÷2. 한국 남성 허리(Size Korea 6차 30대 83,6 / 20대 78,8)는 IT 50 허리 90보다 작음 → 한국 체형 보정 시 IT 46(82)~44(79) 허리 사용 권장 | 코트·두꺼운 재킷(하프코트) | "Cappotto e Giaccone" 칸 자체 범위 | 54.5 |  |  |  |  |
| MCT-X2 | 엉덩이 단면 | Hip (1/2) | 엉덩이 위치 평면 | 61.5 | 60 | 63 |  | IT size chart PDF p.2; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | IT 50 인체 엉덩이둘레 102 + "Cappotto e Giaccone" 여유 18~24(중앙 21) → ÷2. 무신사 L/100 n=21 | 코트·두꺼운 재킷(하프코트) | "Cappotto e Giaccone" 칸 자체 범위 | 61.5 | 65.0 | -3.5 | 59.0~73.0 |  |
| MCT-03 | 어깨너비 | Shoulder width | SP~SP 직선 | 49 | 48.5 | 49.5 | 목너비 < 어깨너비 [원리] | IT size chart PDF p.2; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | 인체 ½어깨 23×2=46 + 어깨 여유 2,5~3,5. 전체 어깨에 더하는 것으로 해석. ½어깨에 더하면 52 → 확인 필요. 무신사 값이 큰 것은 드롭숄더 경향 | 코트·두꺼운 재킷(하프코트) | 칸 자체 범위 | 49 | 53.8 | -4.8 | 50.5~60.0 |  |
| MCT-X3 | 진동 깊이 (겨드랑 깊이 + 진동 내림) | Armhole depth | PDF 겨드랑 깊이 기준점 → 진동 밑점 [기준점 확인 필요] | 30 | 28.5 | 31.5 | 진동 깊이 < 총장 [원리] | IT size chart PDF p.2 | 겨드랑 깊이 25,5 + 진동 내림 3~6. 무신사 "암홀"(직선)과 측정법이 달라 비교하지 않음 | 코트·두꺼운 재킷(하프코트) | 칸 자체 범위 | 30 |  |  |  |  |
| MCT-X4 | 허리선 위치 (뒤 허리길이) | Back waist length | 뒷목점~허리선 [기준점 확인 필요] | 51.5 | 51 | 52 | 허리선 위치 < 총장 [원리] | IT size chart PDF p.2 | 인체 49 + 허리길이 여유 2~3 | 코트·두꺼운 재킷(하프코트) | 칸 자체 범위 | 51.5 |  |  |  |  |
| MCT-X5 | 목둘레 (인체 기준) | Neck circumference (body) | 인체 목둘레 | 43 |  |  | 칼라 둘레 ≥ 인체 목둘레 [원리] | IT size chart PDF p.2 | 목둘레선 여유 2~3(목너비/파임을 넓히는 분량으로 해석, 확인 필요) | 코트·두꺼운 재킷(하프코트) | — | 43 |  |  |  |  |
| MCT-04 | 소매 길이 | Sleeve | SP~소매단 | 62.5 | 60.0 | 90.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=86). P95 90은 화장(CB 기준)이 섞인 값 → 측정 기준 통일 필요 | — | 무신사 P5~P95 |  | 62.5 |  | 60.0~90.0 |  |
| MCT-05 | 소매부리 단면 | Sleeve opening | 소매단 평면 | 17.0 | 16.0 | 18.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹) | PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n=16).  | — | 무신사 P5~P95 |  | 17.0 |  | 16.0~18.0 |  |

## 5. 사이즈 간 편차 (IT 남성 인체 치수 p.2, 44~54)

| 항목 (한/이) | 사이즈 단계(2호)당 증분 — 구간별 | 단계별 원값 |
|---|---|---|
| 가슴둘레 / Circonferenza torace | 44→54: +4 | 4, 4, 4, 4, 4 |
| 허리둘레 / Circonferenza vita | 44→46: +3; 46→54: +4 | 3, 4, 4, 4, 4 |
| 엉덩이둘레 / Circonferenza fianchi | 44→46: +3; 46→54: +4 | 3, 4, 4, 4, 4 |
| 목둘레 / Circonferenza collo | 44→54: +1 | 1, 1, 1, 1, 1 |
| 어깨너비의 1/2 / Metà larghezza spalle | 44→54: +0,5 | 0,5, 0,5, 0,5, 0,5, 0,5 |
| 등길이(허리길이) / Lunghezza vita | 44→52: +1; 52→54: +0,7 | 1, 1, 1, 1, 0,7 |
| 소매길이(팔길이) / Lunghezza manica | 44→54: +1 | 1, 1, 1, 1, 1 |
| 무릎 길이 / Lunghezza ginocchio | 44→52: +1; 52→54: +0,5 | 1, 1, 1, 1, 0,5 |
| 바지 길이 / Lunghezza pantalone | 44→54: +2 | 2, 2, 2, 2, 2 |
| 엉덩이 길이(허리~엉덩이) / Altezza fianchi | 44→46: +0,3; 46→48: +0,5; 48→54: +0,4 | 0,3, 0,5, 0,4, 0,4, 0,4 |
| 밑위 길이(샅 깊이) / Altezza cavallo | 44→54: +0,5 | 0,5, 0,5, 0,5, 0,5, 0,5 |
| 겨드랑 깊이(진동 깊이) / Livello ascellare | 44→52: +0,5; 52→54: +0,3 | 0,5, 0,5, 0,5, 0,5, 0,3 |
| 위팔둘레 / Circonferenza braccio | 44→54: +2 | 2, 2, 2, 2, 2 |
| 손목둘레 / Circonferenza polso | 44→50: +1; 50→52: +0,7; 52→54: +0,8 | 1, 1, 1, 0,7, 0,8 |
| 키 / Altezza | 44→48: +2; 48→50: +3; 50→54: +2 | 2, 2, 3, 2, 2 |

**요약**
- 가슴: 단계당 +4 (단면 +2)
- 허리·엉덩이: 44→46은 +3, 이후 +4
- 목둘레: +1
- ½어깨: +0,5 (전체 +1)
- 팔길이·등길이: +1
- 바지 길이: +2
- 밑위 깊이: +0,5

**한국 호칭 대응 (추정)**: 한국은 단계당 가슴 +5입니다(https://ifit.ai.kr/magazine/mens-clothing-size-guide/). 같은 여유라면 완성 가슴 단면은 한국 한 단계당 **+2,5**입니다. 공공 정장표 셔츠도 95→100→105에서 완성 가슴 +5입니다(같은 출처).

## 6. 티셔츠 추천값 (남성 100)

| POM | 추천값 | 근거 |
|---|---|---|
| 총장 | **69** | PDF에 없음 → 무신사 L/100 중앙값 (63~74). PRD 부록 D 68과 1 차이 |
| 가슴 단면 | **56** | 무신사 중앙값 (51,5~61). 인체 100 대비 여유 +12 = PDF 셔츠 칸(10~14) 중앙. PRD 50은 여유 0이라 남성 레귤러로는 작음 |
| 어깨너비 | **레귤러 47 / 시장 51,2** | 레귤러: 인체 46 + 셔츠 칸 어깨 여유 1~1,5 → 47~47,5. 무신사 중앙값 51,2는 드롭숄더 경향. 기본 실루엣 결정 필요 |

## 7. 출처

- IT size chart PDF p.2: `_v2/research/size_chart_italian_donna_uomo.pdf`
- 무신사 남성 실측: https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size
  - 표본 목록: `_v2/research/msm_sources.csv`
  - 표본 수: L/100 그룹 티셔츠 72, 셔츠 155, 블레이져 85, 바지 106, 코트 86. M 그룹 통계는 `research/statsm.json`
  - 정제 규칙: typeName 필터, 5 이하 값 제외
- 한국 남성 호칭·공공 정장 치수표: https://ifit.ai.kr/magazine/mens-clothing-size-guide/
- Size Korea 6차 남성: https://sizekorea.kr/human-info/body-shape-class/std-body-shape?gender=M&measDegree=6

## 8. 확인 필요

- PDF 남성 여유표 판독: 피티드 재킷 가슴 "2~18"과 루즈 재킷 허리 "2~18"(둘 다 12~18의 오타 가능성)
- 어깨 여유를 전체/½ 중 어디에 적용하는지
- 겨드랑 깊이·등길이·바지 길이·무릎 길이·밑위 깊이의 측정 시작점
- "M/100" 정의: 숫자 100(L 관습)을 기준으로 삼음. 브랜드가 M = 95로 쓰면 IT 48 기준으로 다시 계산해야 함
- 남성 하의 여유(PDF에 없음), 셔츠 칼라 둘레 여유(셔츠 칸 값 없음)
- 티셔츠·셔츠·코트의 기본 실루엣(정핏 vs 시장 오버핏)
