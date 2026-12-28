# 여성 품목 POM 기본값·허용 범위 v2 (이탈리아 사이즈 차트 + 무신사 비교)

- 작성일: 2026-10-28 (KST). v1(`pom_defaults_women_v1.md`), PRD, 템플릿은 수정하지 않았습니다. 같은 내용의 CSV: `_v2/pom_defaults_women_v2.csv`
- 입력: 이탈리아 사이즈 차트 PDF(번역본 `_v2/size_chart_it_ko.md`)
- 비교 기준: v1의 무신사 여성 M/66 실측 표본(`_v2/research/ms_sources.csv`)
- 원칙은 v1과 같습니다: 사용자가 값을 입력하면 도식이 그려지고, 기본값은 시작값일 뿐입니다. **모든 둘레는 단면(½)**이고, 어깨너비·길이는 전체 값입니다.

## 1. 기준 사이즈 매핑: 한국 66 → **IT 42**

| 인체 항목 | 한국 66 (v1 인체 기준) | IT 40 | 차이 | **IT 42** | 차이 | IT 44 | 차이 |
|---|---|---|---|---|---|---|---|
| 젖가슴둘레 | 88 | 84 | -4 | **89** | +1 | 94 | +6 |
| 허리둘레 | 70 | 64 | -6 | **68** | -2 | 72 | +2 |
| 엉덩이둘레 | 92 | 92 | +0 | **96** | +4 | 100 | +8 |
| 키 | 160 | 162 | +2 | **165** | +5 | 168 | +8 |

**판단: IT 42**
- 차이 절댓값 합계는 IT 40과 IT 42가 같습니다(각 12).
- 그래서 상의 패턴의 기준 축이고 사이즈 호칭의 근거인 **가슴**을 우선했습니다. 가슴 차이는 IT 42가 +1, IT 40이 −4입니다.
- 허리도 IT 42가 더 가깝습니다(−2 대 −6).
- 단, IT 42의 엉덩이(96)는 한국 66(92)보다 4 크고, 키도 5 큽니다.
  - 하의(팬츠·스커트)와 원피스 엉덩이 행의 비고에 "한국 66 엉덩이 92 보정값"을 함께 적었습니다.
  - 엉덩이만 보면 IT 40이 한국 66과 같습니다(92).
- 한국 66 인체 기준의 출처:
  - 가슴 88·키 160: https://digitalchosun.dizzo.com/site/data/html_dir/2017/01/11/2017011112046.html
  - 허리 70·엉덩이 92: Size Korea 6차 20대 67,5 / 91,6, 30대 71,3 / 92,1 (https://sizekorea.kr/human-info/body-shape-class/std-body-shape?gender=F&measDegree=6)

**55 (참고)**: 키 155, 가슴 85 → 가슴 기준 **IT 40**(84, −1)이 가장 가깝습니다. IT 38은 79(−6)입니다.

### 1-1. 한국 44 / 55 / 66 / 77 / 88 ↔ IT 대응 (추정)

출처: 44 = 150/82, 55 = 155/85, 66 = 160/88, 77 = 165/91 (아이핏 매거진이 부산일보를 인용, https://ifit.ai.kr/magazine/mens-clothing-size-guide/; 44·55·66은 https://digitalchosun.dizzo.com/site/data/html_dir/2017/01/11/2017011112046.html에서도 확인)

| 한국 | 키/가슴 | 가슴 기준 가장 가까운 IT | 차이 | 순차 대응안 | 차이 |
|---|---|---|---|---|---|
| 44 | 150/82 | IT 40 (84) | +2 | IT 38 (79) | -3 |
| 55 | 155/85 | IT 40 (84) | -1 | IT 40 (84) | -1 |
| 66 | 160/88 | IT 42 (89) | +1 | IT 42 (89) | +1 |
| 77 | 165/91 | IT 42 (89) | -2 | IT 44 (94) | +3 |
| 88 | 170 (추정)/94 (추정) | IT 44 (94) | +0 | IT 46 (99) | +5 |

- 88호(170/94)는 출처가 없습니다. 3 cm 간격을 연장한 **추정값**입니다.
- 한국 숫자 호칭의 가슴 간격은 3 cm입니다(위 출처). 업계 그레이딩은 4 cm입니다(KS K 0051 관련 논문, https://oak.go.kr/central/journallist/journaldetail.do?article_seq=15192).
- IT 여성 가슴 간격은 4~5 cm입니다. 그래서 66을 넘어가면 IT 한 단계가 한국 한 단계보다 커집니다.
  - 가장 가까운 사이즈로 고르면 66과 77이 모두 IT 42가 됩니다.
  - 순차 대응안으로 고르면 77 = IT 44(+3), 88 = IT 46(+5)입니다.
  - 순차 대응을 쓰려면 한국 단계당 가슴 3~4 cm(단면 1,5~2)로 다시 그레이딩해야 합니다. **[확인 필요: 브랜드 그레이딩 규칙]**

## 2. 계산 방법

- **IT 계산값(단면)** = (IT 42 인체 둘레 + 품목 등급 여유 중앙값) ÷ 2
  - 여유는 전체 둘레에 더합니다. 근거는 `size_chart_it_ko.md` 0절입니다.
  - 가슴은 젖가슴(seno 89)에 적용했습니다. 옷이 가장 큰 둘레를 지나야 하기 때문입니다. torace(84) 기준이면 2,5 작아집니다.
- **어깨너비** = 인체 전체 어깨(½어깨 19,5 × 2 = 39) + 등급 어깨 여유 중앙값
  - 해석 B: 여유를 전체 어깨에 더함 (기본으로 씀)
  - 해석 A: ½어깨에 더함. 이 값은 비고에 적었습니다. **[확인 필요]**
- **진동 깊이** = 인체 겨드랑 깊이 17,5 + 등급 진동 내림 중앙값 (기준점 확인 필요)
- **기본값** = 대표 등급의 IT 계산값
- **최솟값~최댓값** = 인접 등급 범위입니다. 대표 등급 − 1의 하한부터 대표 등급 + 1의 상한까지입니다.
  - 무신사 P5~P95는 교차 비교용 열로만 두었습니다.
- PDF에 없는 항목(총장, 소매 길이, 밑위, 허벅지, 밑단, 디테일)은 v1 값(무신사 또는 PRD)을 유지하거나 '확인 필요'로 두었습니다.

## 3. 품목별 여유 등급

| 품목 | 대표 등급 | 범위 등급 | 근거 | 무신사 중앙값의 가슴(또는 엉덩이) 여유 |
|---|---|---|---|---|
| 티셔츠 | 0° | 0°~1° | PDF 지정 없음 → 무신사 여유와 가장 가까운 등급 | 가슴 88 − 89 = −1 → 0°(−4~0) 범위 안 |
| 셔츠 | 1° | 0°~2° | PDF 1° "camicette" | 가슴 117 − 89 = +28 → 4° 상한(24)도 넘음 (오버핏) |
| 팬츠 | 1° | 0°~2° | PDF 1° "pantaloni" | 엉덩이 104 − 96 = +8 → 2° / 한국 92 기준 +12 → 3° |
| 스커트 | 1° | 0°~2° | PDF 1° "gonne" | 엉덩이 98 − 96 = +2 → 1° (일치) |
| 원피스 | 1° | 0°~2° | PDF 1° "abiti" | 가슴 92 − 89 = +3 → 1° (일치) |
| 재킷 | 2° | 1°~3° | PDF 2° "giacche, tailleur" | 가슴 103 − 89 = +14 → 3° |
| 코트 | 3° | 2°~4° | PDF 3° "cappotti" | 가슴 120 − 89 = +31 → 4° 상한(24)도 넘음 |

### 티셔츠 등급 판단 근거
- PDF의 등급 설명에 티셔츠는 없습니다.
- 무신사 여성 M 반소매 티셔츠 53개의 가슴 단면 중앙값은 44,0입니다. 둘레 88은 IT 42 젖가슴 89 대비 여유 −1로, 0°(−4~0)에 들어갑니다.
- 니트는 신축성 때문에 0° 정의("피부에 닿는 옷")와 맞습니다.
- 편한 워크웨어로 여유를 더 주려면 1°도 쓸 수 있습니다: 가슴 단면 45,5~47,5, 어깨 40~42.

## 4. 이탈리아 계산값 vs 무신사 중앙값 (단면 기준, 큰 차이 순)

| 품목 | POM | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 | 해석 |
|---|---|---|---|---|---|---|
| 셔츠 | SH-B 가슴 단면 | 46,5 | 58,5 | -12 | 47,0~68,5 | 시장 셔츠는 오버핏(여유 +28). IT 1°는 블라우스 기준 |
| 코트 | CT-02 가슴 단면 | 51,5 | 60 | -8,5 | 53,0~63,5 | 시장 코트는 여유 +31(4° 초과) |
| 셔츠 | SH-D 어깨너비 | 41 | 47,1 | -6,1 | 39,0~54,5 | 셔츠도 드롭숄더 경향 |
| 코트 | CT-03 어깨너비 | 44 | 50,1 | -6,1 | 44,0~57,0 | 시장 코트는 드롭숄더 비중이 큼 |
| 재킷 | JK-05 어깨너비 | 41 | 44 | -3 | 40,0~49,3 | 해석 A면 43(−1) |
| 재킷 | JK-02 가슴 단면 | 49 | 51,5 | -2,5 | 46,5~58,0 | 시장 재킷은 3° 수준 |
| 팬츠 | PT-04 엉덩이 단면 | 50 | 52 | -2 | 47,0~58,5 | 한국 엉덩이 92로 보정하면 48 → −4 |
| 원피스 | OP-03 어깨너비 | 41 | 39 | +2 | 31,3~54,0 | 해석 B 기준. A면 43 |
| 원피스 | OP-07 허리 단면 | 36 | 38 | -2 | 35,6~47,5 |  |
| 티셔츠 | TS-E 어깨너비 | 37 | 38,6 | -1,6 | 35,3~50,0 |  |
| 팬츠 | PT-01 허리 단면 (이완) | 36 | 37 | -1 | 34,0~40,0 |  |
| 스커트 | SK-03 엉덩이 단면 | 50 | 49 | +1 | 43,0~54,0 |  |
| 재킷 | JK-03 허리 단면 | 38,5 | 37,5 | +1 | 37,5~41,0 |  |
| 티셔츠 | TS-B 가슴 단면 | 43,5 | 44 | -0,5 | 37,5~56,0 |  |
| 원피스 | OP-02 가슴 단면 | 46,5 | 46 | +0,5 | 39,0~57,5 |  |
| 원피스 | OP-09 엉덩이 단면 | 50 | 49,8 | +0,2 | 41,0~59,0 |  |
| 스커트 | SK-01 허리 단면 | 36 | 36,1 | -0,1 | 33,0~39,25 |  |

- 차이 2 cm 이내(무신사가 고지한 측정 오차 수준): 스커트·원피스·팬츠 허리, 티셔츠 가슴·어깨, 재킷 허리
- 차이가 큰 항목: 셔츠 가슴(−12), 코트 가슴(−8,5), 셔츠 어깨(−6,1), 코트 어깨(−6,1)
  - 세 항목 모두 시장의 오버핏·드롭숄더 경향 때문입니다.
  - 워크웨어의 기본 실루엣을 IT 등급(정핏)으로 둘지 시장 중앙값으로 둘지는 **결정이 필요**합니다.

## 5. 품목별 표

추가 열: 여유 등급 / 범위 근거 / IT 계산값 / 무신사 중앙값 / 차이(IT−무신사) / 무신사 P5~P95. IT로 계산한 행만 값이 있습니다.

### 셔츠

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 등급 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SH-A | 총장 | Body length | HPS에서 밑단(CB 기준선 수직)까지 | 72 | 59.0 | 79.5 | 총장 > 진동 깊이 [원리: 진동 밑점은 몸판 안에 있음] | PRD; 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv)(셔츠 긴소매 n=51) | 리서치 중앙값 73.5 (PRD와 차 +1.5) | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SH-B | 가슴 단면 | Chest width (1/2) | 진동 밑점 아래 1 cm, 좌우 끝까지 평면 | 46.5 | 42.5 | 50.5 | 2×가슴 단면 − 인체 가슴(88) ≥ 0 (우븐) [S6 Close~Loose 0~20.3 cm] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 젖가슴둘레(바스트) 89 + 1° 여유 2~6(중앙 4) = 93 → ÷2. 한국 66 가슴 88 기준이면 46. v1(무신사) 값 58.5 (47.0~68.5) | 1° | 0°~2° (인접 등급) | 46.5 | 58.5 | -12 | 47.0~68.5 |
| SH-C | 밑단 단면 | Hem width (1/2) | 밑단 끝선 좌우 끝까지 평면 | 53 | 50.0 | 63.5 | 밑단 ≥ 가슴 − 10 (PRD C1 경고) | PRD; 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=23 | 리서치 중앙값 58.5 (n 적음) | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SH-D | 어깨너비 | Shoulder width | 좌 SP~우 SP 직선 | 41 | 35 | 42 | 목너비 < 어깨너비 [원리]; 어깨너비 ≤ 2×가슴 단면 [원리] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | 인체 ½어깨 19,5×2=39 + 1° 어깨 여유 1~3(중앙 2). 해석 A(½어깨에 더함)이면 43 → 여유 적용 기준 확인 필요. v1(무신사) 값 47.1 (39.0~54.5) | 1° | 0°~2° (인접 등급) | 41 | 47.1 | -6.1 | 39.0~54.5 |
| SH-S1 | 어깨 처짐 | Shoulder drop | HPS 수평선에서 SP까지 수직 | 4.5 |  |  |  | PRD | 확인 필요 (출처 없음) | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SH-E | 진동 깊이 (HPS 기준 수직) | Armhole depth from HPS | HPS 수평선~진동 밑점 수직 | 18.38 | 16.5 | 20.5 | 진동 깊이 < 총장 [원리] | IT size chart PDF p.1 | 겨드랑 깊이 17,5 + 1° 진동 내림 0,25~1,5(중앙 0.875). PDF에 기준점이 없음(목점/어깨점) → PRD의 "HPS 수직" 진동 깊이와 같은 기준인지 확인 필요 | 1° | 0°~2° (인접 등급) | 18.38 |  |  |  |
| SH-F | 소매 길이 (커프스 포함) | Sleeve length | SP에서 커프스 끝까지 소매 바깥선 | 60 | 54.7 | 64.0 |  | PRD; 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=51 | 리서치 중앙값 59.5. 참고: IT 42 인체 팔길이 58 (p.1). 길이 여유는 PDF에 없음 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SH-G | 커프스 폭 (펼친 단면) | Cuff width (flat) | 커프스 단추 채운 상태 단면 | 11 | 11.0 | 19.5 | 커프스 폭 ≤ 소매통 [원리: 소매는 커프스 쪽으로 좁아지거나 주름으로 줄임] | PRD; 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv)(소매부리단면 n=18) | 리서치 중앙값 11.5. 무신사 소매부리단면을 커프스 폭으로 간주 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SH-H | 커프스 높이 | Cuff height | 커프스 봉제선~끝 | 6 |  |  | 커프스 높이 < 소매 길이 | PRD | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SH-X1 | 소매통 (상완) 단면 | Bicep width (1/2) | 진동 밑점에서 소매 중심선에 수직 |  |  |  | 소매부리·커프스 ≤ 소매통 [원리]; 진동둘레(곡선) ≥ 2×소매통 [원리: 소매산 곡선은 소매통 양끝을 잇는 곡선이라 직선보다 길다]; 소매통 단면 ≥ 인체 위팔둘레/2 = 16 (IT 42 위팔 32) [원리: 팔이 들어가야 함] | — | F-5 항목, 부록 D에 없음. 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SH-X2 | 진동둘레 (곡선) | Armhole circumference | 진동 봉제선 곡선 길이(앞+뒤) |  |  |  | 진동둘레 ≥ 2×소매통 [원리] | — | F-5 항목. 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SH-X3 | 허리 단면 | Waist width (1/2) | HPS 아래 허리선 위치 단면 | 36 | 32 | 40 | 허리 단면 ≤ 가슴 단면 (일자·피트형) | IT size chart PDF p.1 | IT 42 인체 허리둘레 68 + 1° 여유 2~6(중앙 4) = 72 → ÷2. 한국 66 허리 70 기준으로 보정하면 37 | 1° | 0°~2° (인접 등급) | 36 |  |  |  |
| SH-I~Q | 목너비·앞/뒤목 깊이·칼라 밴드·포인트·앞단·단추·포켓·요크·주름 (부록 D 나머지) | Neck/collar/placket/button/pocket/yoke params | 부록 D howToMeasure | 부록 D 값 |  |  | 앞목 깊이 > 뒷목 깊이 [관행]; 단추 간격 ≥ 단추 지름×3 (PRD C4) | PRD | 공개 실측 출처 없음 → 범위 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |

### 티셔츠

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 등급 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TS-A | 총장 | Body length | HPS에서 밑단까지 수직 | 68 | 49.5 | 70.5 | 총장 > 진동 깊이 [원리] | PRD; 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv)(반소매 n=53) | 리서치 중앙값 58.5 (차 −9.5). PRD 기본값은 남성·유니섹스 비율에 가까움 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| TS-B | 가슴 단면 | Chest width (1/2) | 진동 밑점 아래 2.5 cm 단면 | 43.5 | 42.5 | 47.5 | 니트: 2×가슴 − 인체 가슴 은 음수 허용(신축). 우븐 규칙 적용 안 함 | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 젖가슴둘레(바스트) 89 + 0° 여유 -4~0(중앙 -2) = 87 → ÷2. 한국 66 가슴 88 기준이면 43. v1(무신사) 값 44.0 (37.5~56.0) | 0° | 0°~1° (인접 등급) | 43.5 | 44.0 | -0.5 | 37.5~56.0 |
| TS-C | 밑단 단면 | Hem width (1/2) | 밑단 좌우 끝 | 50 | 37.0 | 54.0 |  | PRD; 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=15 | 리서치 중앙값 48.5 (n 적음) | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| TS-D | 밑단 접어박기 폭 | Hem height | 밑단 끝~스티치 | 2.5 |  |  |  | PRD | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| TS-E | 어깨너비 | Shoulder width | SP~SP 직선 | 37 | 35 | 42 | 목너비 < 어깨너비 [원리] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | 인체 ½어깨 19,5×2=39 + 0° 어깨 여유 -4~0(중앙 -2). 해석 A(½어깨에 더함)이면 35 → 여유 적용 기준 확인 필요. v1(무신사) 값 38.6 (35.3~50.0) | 0° | 0°~1° (인접 등급) | 37 | 38.6 | -1.6 | 35.3~50.0 |
| TS-F | 진동 깊이 | Armhole depth | HPS 수평선~진동 밑점 수직 | 17 | 16.5 | 19 | 진동 깊이 < 총장 [원리] | IT size chart PDF p.1 | 겨드랑 깊이 17,5 + 0° 진동 내림 -1~0(중앙 -0.5). PDF에 기준점이 없음(목점/어깨점) → PRD의 "HPS 수직" 진동 깊이와 같은 기준인지 확인 필요 | 0° | 0°~1° (인접 등급) | 17 |  |  |  |
| TS-G | 소매 길이 | Sleeve length | SP~소매단 | 20 | 12.2 | 26.0 |  | PRD; 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=53 | 리서치 중앙값 18.3 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| TS-H | 소매부리 단면 | Sleeve opening (1/2) | 소매단 끝 단면 | 17 | 15.25 | 19.0 | 소매부리 ≤ 소매통 [원리]; 소매부리 ≤ 암홀 (무신사 표본 14/14 성립) | PRD; 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=14 | 리서치 중앙값 16.0 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| TS-I~L | 목너비·앞/뒤목 깊이·넥 립 폭·커버스티치 간격 | Neck params | 부록 D howToMeasure | 부록 D 값 |  |  | 넥 립 < 앞목 깊이 − 1 (PRD C2) | PRD | 공개 실측 출처 없음 → 범위 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |

### 팬츠

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 등급 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PT-01 | 허리 단면 (이완) | Waist relaxed (1/2) | 허리밴드 위끝 평면, 여밈 채운 상태 | 36 | 32 | 40 | 허리 ≤ 엉덩이 [원리, 표본 143/144] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 허리둘레 68 + 1° 여유 2~6(중앙 4) = 72 → ÷2. 한국 66 허리 70 기준으로 보정하면 37. v1(무신사) 값 37.0 (34.0~40.0) | 1° | 0°~2° (인접 등급) | 36 | 37.0 | -1 | 34.0~40.0 |
| PT-02 | 허리 단면 (신장) | Waist extended (1/2) | 밴딩 최대로 늘린 평면 |  |  |  | 신장 ≥ 이완 [원리] | — | 밴딩 품목만. 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-03 | 허리밴드 높이 | Waistband height | 밴드 위끝~밴드 봉제선 |  |  |  | 허리밴드 높이 < 앞밑위 [원리] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-04 | 엉덩이 단면 | Hip width (1/2) | 엉덩이 위치에서 평면 | 50 | 46 | 54 | 2×허벅지 단면 ≥ 엉덩이 단면 [원리: 샅 폭이 더해짐, 표본 139/139] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 엉덩이둘레 96 + 1° 여유 2~6(중앙 4) = 100 → ÷2. 한국 66 엉덩이 92 기준으로 보정하면 48. v1(무신사) 값 52.0 (47.0~58.5) | 1° | 0°~2° (인접 등급) | 50 | 52.0 | -2 | 47.0~58.5 |
| PT-05 | 엉덩이 위치 (허리부터) | Hip depth from waist | 허리선에서 엉덩이 측정선까지 수직 | 20.5 | 18.0 | 23.0 | 엉덩이 위치 < 앞밑위 [원리: 엉덩이선은 샅점 위] | S6 | S6 인체 기준 "허리 아래 7~9인치(18~23 cm)"의 중앙값. 제품 측정 위치로 쓰는 것은 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-06 | 앞 밑위 | Front rise | 샅점~앞 허리 위끝 (봉제선 따라) | 31.2 | 24.0 | 37.0 | 앞밑위 < 뒤밑위 [원리]; 앞밑위 < 인심 (긴바지, 표본 133/134) | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=134 | 무신사 "밑위"를 앞밑위로 간주. 브랜드별 측정법 차 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-07 | 뒤 밑위 | Back rise | 샅점~뒤 허리 위끝 (봉제선 따라) | 40.3 |  |  | 뒤밑위 > 앞밑위 [원리: 엉덩이 돌출분] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv); S8 | 종합: 앞밑위 기본값 31.2 + S8 size 8의 뒤−앞 차 9.1. 범위 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-08 | 허벅지 단면 | Thigh width (1/2) | 샅점 아래 2.5 cm 평면 [측정 위치 확인 필요] | 34.0 | 28.0 | 38.0 | 밑단 ≤ 허벅지 (스트레이트·테이퍼드, 표본 137/144) | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=147 |  | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-09 | 무릎 단면 | Knee width (1/2) | 무릎 위치 평면 |  |  |  | 밑단 ≤ 무릎 ≤ 허벅지 (스트레이트·테이퍼드) [원리], 플레어 예외 | S8 | S8 완성 무릎 둘레 size 8 = 53.6 (와이드형 1종). 한국 표본 없음 → 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-10 | 무릎 위치 (샅에서) | Knee position from crotch | 샅점~무릎선 |  |  |  | 무릎 위치 < 인심 [원리] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-11 | 밑단 단면 | Leg opening (1/2) | 밑단 끝 평면 | 27.0 | 22.5 | 32.5 | 밑단 ≤ 허벅지 (스트레이트·테이퍼드) | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=148 |  | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-12 | 인심 (안다리 길이) | Inseam | 샅점~밑단 안쪽 봉제선 | 73.0 | 65.5 | 80.0 | 인심 ≈ 아웃심 − 앞밑위 [원리 근사: 허리밴드 포함 여부로 ±밴드 높이 차] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=134 (파생) | 표본마다 총장−밑위로 계산한 중앙값. 직접 실측 아님 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-13 | 아웃심 (옆 총장) | Outseam | 허리 위끝~밑단 옆선 | 104.5 | 99.0 | 107.0 | 아웃심 > 인심 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=151 | 무신사 "총장" | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-14 | 앞 지퍼(플라이) 길이·스티치 폭 | Fly length & J-stitch width | 허리밴드 아래~지퍼 끝 / CF~J 스티치 |  |  |  | 플라이 길이 < 앞밑위 − 허리밴드 높이 [원리] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-15 | 벨트 고리 수·위치 | Belt loops | 개수, CF·CB 기준 위치 |  |  |  |  | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-16 | 앞·뒤 포켓 종류·입구 길이·위치 | Pocket type/opening/position | 입구 직선 길이, 허리선·옆선 기준 |  |  |  | 앞 포켓 입구 끝 < 엉덩이 위치 + [확인 필요] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-17 | 뒤 요크 깊이 | Back yoke depth | CB 허리선~요크선 |  |  |  | 뒤 요크 < 뒤밑위 [원리] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-18 | 다트·주름 위치·분량 | Dart/pleat position & intake | 허리선 기준 |  |  |  | 주름 분량 합 = 허리 전 완성−허리 [원리: 줄인 분량] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-19 | 밑단 마감 폭 (접어올림) | Hem finish height | 밑단 끝~스티치 또는 커프 높이 |  |  |  |  | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| PT-+1 | 샅 폭 (가랑이 앞뒤 연장) | Crotch extension | — |  |  |  | 2×허벅지 ≥ 엉덩이의 기하 근거 | — | [추가 제안] 추가 제안: 패턴사가 밑위 곡선을 그리는 데 필요. 확인 필요 | — | v1 유지 |  |  |  |  |

### 스커트

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 등급 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SK-01 | 허리 단면 | Waist (1/2) | 허리밴드 위끝 평면 | 36 | 32 | 40 | 허리 ≤ 엉덩이 [원리, 표본 158/158] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 허리둘레 68 + 1° 여유 2~6(중앙 4) = 72 → ÷2. 한국 66 허리 70 기준으로 보정하면 37. v1(무신사) 값 36.1 (33.0~39.25) | 1° | 0°~2° (인접 등급) | 36 | 36.1 | -0.1 | 33.0~39.25 |
| SK-02 | 허리밴드 높이 | Waistband height | 밴드 위끝~봉제선 |  |  |  | 허리밴드 높이 < 엉덩이 위치 [원리] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SK-03 | 엉덩이 단면 | Hip (1/2) | 엉덩이 위치 평면 | 50 | 46 | 54 |  | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 엉덩이둘레 96 + 1° 여유 2~6(중앙 4) = 100 → ÷2. 한국 66 엉덩이 92 기준으로 보정하면 48. v1(무신사) 값 49.0 (43.0~54.0) | 1° | 0°~2° (인접 등급) | 50 | 49.0 | 1 | 43.0~54.0 |
| SK-04 | 엉덩이 위치 (허리부터) | Hip depth | 허리선~엉덩이선 수직 | 20.5 | 18.0 | 23.0 | 엉덩이 위치 < 총장 [원리] | S6 | PT-05와 같은 근거 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SK-05 | 밑단 단면 (스윕) | Hem sweep (1/2) | 밑단 끝 평면 (펼친 상태) | 55.2 | 48.0 | 121.0 | 트임·벤트 없으면 밑단 ≥ 엉덩이 [관행: 보행. 표본 132/140] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=88 | P95 121은 플레어. 실루엣별로 범위를 나누는 것이 맞음 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SK-06 | 총장 (CF) | Length at CF | 허리 위끝~밑단 CF | 85.0 | 30.5 | 96.0 | 총장 > 엉덩이 위치 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) 미디·롱 n=104 (범위는 전체 n=171) | 무신사 총장의 측정 위치(CF/CB/옆) 확인 필요. 미니 포함 최솟값 30.5 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SK-07 | 총장 (CB·옆) | Length at CB / side | 허리 위끝~밑단 CB·옆 |  |  |  | 앞뒤 차는 디자인값 (언밸런스 헴) | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SK-08 | 실루엣 | Silhouette | 타이트·A라인·플레어 선택 | — | — | — | 타이트: 밑단 ≤ 엉덩이 → 트임 필수 [관행] | — | 선택지, 수치 없음 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SK-09 | 트임·벤트 길이 | Slit/vent length | 밑단~트임 끝 |  |  |  | 트임 길이 ≤ 총장 − 엉덩이 위치 [원리: 트임은 엉덩이선 아래] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SK-10 | 지퍼 종류·길이·위치 | Zipper | 허리 위끝~지퍼 끝 |  |  |  | 비신축 허리: 지퍼 열림으로 엉덩이가 통과해야 함 → 지퍼 끝은 엉덩이선 근처 이하 [원리], 값은 확인 필요 | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SK-11 | 다트·주름 위치·분량 | Dart/pleat | 허리선 기준 |  |  |  | 다트 분량 합 ≈ 엉덩이 완성 − 허리 완성 (주름 없는 타이트) [원리] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| SK-+1 | 안감 총장 | Lining length | 허리~안감 밑단 |  |  |  | 안감 총장 < 겉감 총장 [관행] | — | [추가 제안] 추가 제안. 확인 필요 | — | v1 유지 |  |  |  |  |

### 원피스

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 등급 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OP-01 | 총장 (HPS부터) | Length from HPS | HPS~밑단 수직 | 110.0 | 80.0 | 126.0 | 총장 > 허리선 위치 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=94 |  | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| OP-02 | 가슴 단면 | Chest (1/2) | 진동 밑점 아래 평면 | 46.5 | 42.5 | 50.5 | 2×가슴 − 88 ≥ 0 (우븐, S6 Close Fitting 0~7.3) | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 젖가슴둘레(바스트) 89 + 1° 여유 2~6(중앙 4) = 93 → ÷2. 한국 66 가슴 88 기준이면 46. v1(무신사) 값 46.0 (39.0~57.5) | 1° | 0°~2° (인접 등급) | 46.5 | 46.0 | 0.5 | 39.0~57.5 |
| OP-03 | 어깨너비 | Shoulder width | SP~SP | 41 | 35 | 42 | 어깨너비 ≤ 2×가슴 단면 [원리] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | 인체 ½어깨 19,5×2=39 + 1° 어깨 여유 1~3(중앙 2). 해석 A(½어깨에 더함)이면 43 → 여유 적용 기준 확인 필요. v1(무신사) 값 39.0 (31.3~54.0) | 1° | 0°~2° (인접 등급) | 41 | 39.0 | 2 | 31.3~54.0 |
| OP-04 | 암홀 (직선) | Armhole straight | SP~진동 밑점 직선 | 21.3 | 17.2 | 25.5 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=11 | 표본 적음. 측정법 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| OP-05 | 소매 길이 (긴소매) | Sleeve length | SP~소매단 | 62.0 | 57.0 | 82.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) 긴소매 n=29 | P95 82는 래글런·드롭(화장) 섞임 확인 필요. 참고: IT 42 인체 팔길이 58 (p.1). 길이 여유는 PDF에 없음 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| OP-06 | 소매부리 단면 | Sleeve opening (1/2) | 소매단 평면 |  |  |  | 소매부리 ≤ 소매통 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=3 | 표본 3개뿐 → 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| OP-07 | 허리 단면 | Waist (1/2) | 허리선 평면 | 36 | 32 | 40 | 허리 ≤ 엉덩이 (표본 5/5); 허리 ≤ 가슴 (표본 11/13, 예외 = 박스·드롭 웨이스트) | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 허리둘레 68 + 1° 여유 2~6(중앙 4) = 72 → ÷2. 한국 66 허리 70 기준으로 보정하면 37. v1(무신사) 값 38.0 (35.6~47.5) | 1° | 0°~2° (인접 등급) | 36 | 38.0 | -2 | 35.6~47.5 |
| OP-08 | 허리선 위치 (HPS부터) | Waist position from HPS | HPS~허리 봉제선 수직 | 43 | 41 | 43 | 허리선 위치 < 총장 [원리] | IT size chart PDF p.1 | 여성 PDF에는 허리길이 여유가 없어서 인체값을 그대로 씀. 앞 허리길이는 HPS에서 가슴을 지나 재는 값으로 추정 → 수직 위치는 이보다 짧음, 확인 필요 | — | 인체 뒤 허리길이 41 ~ 앞 허리길이 43 (PDF) | 43 |  |  |  |
| OP-09 | 엉덩이 단면 | Hip (1/2) | 엉덩이 위치 평면 | 50 | 46 | 54 |  | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 엉덩이둘레 96 + 1° 여유 2~6(중앙 4) = 100 → ÷2. 한국 66 엉덩이 92 기준으로 보정하면 48. v1(무신사) 값 49.8 (41.0~59.0) | 1° | 0°~2° (인접 등급) | 50 | 49.8 | 0.2 | 41.0~59.0 |
| OP-10 | 밑단 단면 (스윕) | Hem sweep (1/2) | 밑단 평면 | 81.0 | 58.6 | 114.5 | 트임 없으면 밑단 ≥ 엉덩이 [관행] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=15 | 표본 적음 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| OP-11 | 뒤 지퍼 길이 | Back zipper length | 뒷목~지퍼 끝 |  |  |  | 여밈 없는 비신축 원피스는 머리·어깨 통과 불가 → 지퍼/단추 필수 [원리] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| OP-12 | 허리 절개 형태 | Waist seam type | 절개형/일체형 선택 | — | — | — |  | — | 선택지 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| OP-13 | 목너비·앞/뒤목 깊이 | Neck width & drops | 상의와 같음 |  |  |  | 앞목 깊이 > 뒷목 깊이 [관행] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| OP-+2 | 유두 간격 (BP 간격) | Bust-point distance | 좌우 BP 사이 직선 | 18.5 | 17.5 | 19.5 | 가슴 다트 끝은 BP에서 [확인 필요] cm 떨어뜨림 | IT size chart PDF p.1 | [추가 제안] 인체 ½유두 간격 9×2=18 + 1° 여유 0,25~0,75. 여유가 전체 간격에 더하는 값인지는 확인 필요. 다트 위치를 정할 때 씀 (원피스·셔츠·재킷 공통) | 1° | 0°~2° (인접 등급) | 18.5 |  |  |  |
| OP-+1 | 등길이 (뒷목점~허리선) | Back waist length | CB 목점~허리선 |  |  |  | 허리선 위치와 정합 | — | [추가 제안] 추가 제안: 허리 절개형 원피스 필수. 확인 필요 | — | v1 유지 |  |  |  |  |

### 재킷

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 등급 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JK-01 | 총장 | Body length | HPS(또는 뒷목)~밑단 | 69.0 | 49.0 | 75.5 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) 블레이저 n=71 | 측정 시작점(HPS/CB) 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-02 | 가슴 단면 | Chest (1/2) | 진동 밑점 아래 평면 | 49 | 45.5 | 52.5 | 2×가슴 − 88 ≥ 9.5 (S6 재킷 Fitted 하한 3¾in) [근거] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 젖가슴둘레(바스트) 89 + 2° 여유 6~12(중앙 9) = 98 → ÷2. 한국 66 가슴 88 기준이면 48.5. v1(무신사) 값 51.5 (46.5~58.0) | 2° | 1°~3° (인접 등급) | 49 | 51.5 | -2.5 | 46.5~58.0 |
| JK-03 | 허리 단면 | Waist (1/2) | 허리선 평면 | 38.5 | 35 | 42 | 허리 ≤ 가슴 | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 허리둘레 68 + 2° 여유 6~12(중앙 9) = 77 → ÷2. 한국 66 허리 70 기준으로 보정하면 39.5. v1(무신사) 값 37.5 (37.5~41.0) | 2° | 1°~3° (인접 등급) | 38.5 | 37.5 | 1 | 37.5~41.0 |
| JK-04 | 밑단 단면 | Hem (1/2) | 밑단 평면 | 56.5 | 47.0 | 60.5 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=33 |  | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-05 | 어깨너비 | Shoulder width | SP~SP (어깨 패드 포함) | 41 | 40 | 45 | 어깨너비 ≤ 2×가슴 [원리] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | 인체 ½어깨 19,5×2=39 + 2° 어깨 여유 1~3(중앙 2). 해석 A(½어깨에 더함)이면 43 → 여유 적용 기준 확인 필요. v1(무신사) 값 44.0 (40.0~49.3) | 2° | 1°~3° (인접 등급) | 41 | 44.0 | -3 | 40.0~49.3 |
| JK-06 | 암홀 (직선) | Armhole straight | SP~진동 밑점 | 23.6 | 18.8 | 26.8 | 소매부리 ≤ 암홀 [표본 26/26] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=27 |  | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-07 | 소매 길이 | Sleeve length | SP~소매단 | 61.5 | 57.0 | 64.5 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=70 | 참고: IT 42 인체 팔길이 58 (p.1). 길이 여유는 PDF에 없음 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-08 | 소매부리 단면 | Sleeve opening (1/2) | 소매단 평면 | 14.3 | 13.1 | 20.5 | 소매부리 ≤ 소매통 [원리] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=30 |  | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-09 | 소매통 단면 | Bicep (1/2) | 진동 밑점에서 수직 |  |  |  | 진동둘레 ≥ 2×소매통 [원리]; 소매통 단면 ≥ 인체 위팔둘레/2 = 16 (IT 42 위팔 32) [원리: 팔이 들어가야 함] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-10 | 라펠 폭 | Lapel width | 꺾임선에 수직, 가장 넓은 곳 |  |  |  | 라펠 폭 < 어깨너비/2 − 목너비/2 [원리: 라펠은 앞판 안] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-11 | 꺾임점 위치 | Break point | HPS 또는 앞목점~첫 단추(꺾임점) |  |  |  | 꺾임점 위치 > 앞목 깊이 [원리] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-12 | 칼라 형태 | Collar type | 노치·숄·스탠드 선택 | — | — | — |  | — | 선택지 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-13 | 여밈 형식·겹침 폭 | Closure & overlap | 싱글/더블, CF~앞단 끝 |  |  |  | 더블: 단추 가로 간격/2 ≤ 겹침 폭 [원리: 단추는 CF 대칭] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-14 | 더블 단추 가로 간격 | DB button spacing | 좌우 단추 중심 사이 |  |  |  | JK-13 참조 | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-15 | 포켓 플랩 크기·위치 | Flap size & position | 폭×높이, HPS·CF 기준 |  |  |  | 플랩 폭 > 포켓 입구 [원리: 덮어야 함] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-16 | 뒤 트임(벤트) 종류·길이 | Back vent | 밑단~트임 끝 |  |  |  | 벤트 길이 < 총장 − 허리선 위치 [원리] | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-17 | 소매 트임·단추 | Sleeve vent & buttons | 길이, 단추 수 |  |  |  |  | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-18 | 안감·어깨 패드·두께 여유 | Lining/pad/thickness ease | 유무, 패드 두께 |  |  |  |  | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| JK-X1 | 엉덩이 단면 | Hip width (1/2) | 엉덩이 위치 평면 | 52.5 | 49 | 56 |  | IT size chart PDF p.1 | IT 42 인체 엉덩이둘레 96 + 2° 여유 6~12(중앙 9) = 105 → ÷2 | 2° | 1°~3° (인접 등급) | 52.5 |  |  |  |
| JK-X2 | 진동 깊이 (인체 겨드랑 깊이 + 진동 내림) | Armhole depth | PDF 겨드랑 깊이 기준점에서 진동 밑점까지 [기준점 확인 필요] | 19.75 | 17.75 | 21.5 |  | IT size chart PDF p.1 | 겨드랑 깊이 17,5 + 2° 진동 내림 1,5~3(중앙 2.25). PDF에 기준점이 없음(목점/어깨점) → PRD의 "HPS 수직" 진동 깊이와 같은 기준인지 확인 필요 | 2° | 1°~3° (인접 등급) | 19.75 |  |  |  |
| JK-+1 | 뒤 칼라 높이 (CB) | Collar height at CB | CB 칼라 봉제선~칼라 끝 |  |  |  |  | — | [추가 제안] 추가 제안. 확인 필요 | — | v1 유지 |  |  |  |  |

### 코트

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 등급 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CT-01 | 총장 | Body length | HPS~밑단 | 95.3 | 55.0 | 119.0 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) 코트 n=78 | 하프코트 포함 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| CT-02 | 가슴 단면 | Chest (1/2) | 진동 밑점 아래 평면 | 51.5 | 47.5 | 56.5 | 2×가슴 − 88 ≥ 13.3 (S6 코트 Fitted 하한 5¼in); 코트 가슴 ≥ 재킷 가슴 [관행: 겹쳐 입음] | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | IT 42 인체 젖가슴둘레(바스트) 89 + 3° 여유 12~16(중앙 14) = 103 → ÷2. 한국 66 가슴 88 기준이면 51. v1(무신사) 값 60.0 (53.0~63.5) | 3° | 2°~4° (인접 등급) | 51.5 | 60.0 | -8.5 | 53.0~63.5 |
| CT-03 | 어깨너비 | Shoulder width | SP~SP | 44 | 40 | 45 |  | IT size chart PDF p.1; 비교 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) | 인체 ½어깨 19,5×2=39 + 3° 어깨 여유 4~6(중앙 5). 해석 A(½어깨에 더함)이면 49 → 여유 적용 기준 확인 필요. v1(무신사) 값 50.1 (44.0~57.0) | 3° | 2°~4° (인접 등급) | 44 | 50.1 | -6.1 | 44.0~57.0 |
| CT-04 | 소매 길이 (SP부터) | Sleeve length from SP | SP~소매단 | 60.7 | 52.5 | 63.5 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=33 | 어깨 미표기 표본의 소매길이 중앙 82.7 = 화장(CB부터)으로 추정 → 측정 기준 통일 필요 확인 필요. 참고: IT 42 인체 팔길이 58 (p.1). 길이 여유는 PDF에 없음 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| CT-05 | 소매부리 단면 | Sleeve opening (1/2) | 소매단 평면 | 16.4 | 14.85 | 17.9 | 소매부리 ≤ 암홀 [표본 10/10] | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=22 |  | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| CT-06 | 암홀 (직선) | Armhole straight | SP~진동 밑점 | 26.3 | 24.0 | 33.3 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=11 | 표본 적음 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| CT-07 | 밑단 단면 | Hem (1/2) | 밑단 평면 | 65.5 | 54.0 | 82.5 |  | 무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv) n=30 |  | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| CT-08~ | 라펠·꺾임점·칼라·여밈·플랩·벤트·후드·안감 | Outer details | 재킷 JK-10~18과 같음 |  |  |  | 재킷과 같음 | — | 확인 필요 | — | v1 유지(무신사 P5~P95 또는 PRD) |  |  |  |  |
| CT-X1 | 허리 단면 | Waist width (1/2) | 허리선 평면 | 41 | 37 | 46 |  | IT size chart PDF p.1 | IT 42 인체 허리둘레 68 + 3° 여유 12~16(중앙 14) = 82 → ÷2. 한국 66 허리 70 기준으로 보정하면 42 | 3° | 2°~4° (인접 등급) | 41 |  |  |  |
| CT-X2 | 엉덩이 단면 | Hip width (1/2) | 엉덩이 위치 평면 | 55 | 51 | 60 |  | IT size chart PDF p.1 | IT 42 인체 엉덩이둘레 96 + 3° 여유 12~16(중앙 14) = 110 → ÷2 | 3° | 2°~4° (인접 등급) | 55 |  |  |  |
| CT-X3 | 진동 깊이 | Armhole depth | JK-X2와 같음 | 21 | 19 | 25.5 |  | IT size chart PDF p.1 | 겨드랑 깊이 17,5 + 3° 진동 내림 3~4(중앙 3.5). PDF에 기준점이 없음(목점/어깨점) → PRD의 "HPS 수직" 진동 깊이와 같은 기준인지 확인 필요 | 3° | 2°~4° (인접 등급) | 21 |  |  |  |

### 추가 제안 행

| POM 코드 | POM(한) | POM(영) | 측정 방법 | 기본값(cm) | 최솟값 | 최댓값 | 관계 제약 | 출처 URL | 비고 | 여유 등급 | 범위 근거 | IT 계산값 | 무신사 중앙값 | 차이 | 무신사 P5~P95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALL-+1 | 어깨 경사·진동둘레(곡선)·소매통 | Shoulder slope/armhole/bicep | — |  |  |  | 진동둘레 ≥ 2×소매통 [원리] | — | [추가 제안] 추가 제안: 상의·원피스·아우터 공통 맞춤 검사(FR-10)용. 확인 필요 | — | v1 유지 |  |  |  |  |

## 6. 사이즈 간 편차 (그레이딩, IT 여성 인체 치수 p.1)

- 여유 등급은 사이즈에 따라 바뀌지 않습니다. 따라서 **완성 치수의 증분 = 인체 증분**입니다.
  - 둘레의 **단면 증분은 아래 값의 ½**입니다.
  - 어깨는 ½어깨 증분의 2배입니다.

| 항목 (한/이) | 사이즈 단계(2호)당 증분 — 구간별 | 단계별 원값 |
|---|---|---|
| 젖가슴둘레(바스트) / Circonferenza seno | 38→46: +5; 46→50: +4; 50→52: +5; 52→54: +4; 54→56: +5; 56→58: +4; 58→60: +5; 60→62: +6 | 5, 5, 5, 5, 4, 4, 5, 4, 5, 4, 5, 6 |
| 허리둘레 / Circonferenza vita | 38→50: +4; 50→52: +6; 52→54: +8; 54→60: +6; 60→62: +8 | 4, 4, 4, 4, 4, 4, 6, 8, 6, 6, 6, 8 |
| 엉덩이둘레 / Circonferenza fianchi | 38→58: +4; 58→62: +6 | 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 6, 6 |
| 어깨너비의 1/2 / Metà larghezza spalle | 38→44: +1; 44→50: +0,5; 50→52: +0; 52→54: +0,5; 54→56: +0; 56→60: +0,5; 60→62: +0 | 1, 1, 1, 0,5, 0,5, 0,5, 0, 0,5, 0, 0,5, 0,5, 0 |
| 등너비의 1/2 / Metà larghezza dorso | 38→44: +1; 44→50: +0,5; 50→52: +0; 52→54: +0,5; 54→56: +0; 56→60: +0,5; 60→62: +0 | 1, 1, 1, 0,5, 0,5, 0,5, 0, 0,5, 0, 0,5, 0,5, 0 |
| 앞길이(앞 허리길이) / Lunghezza vita davanti | 38→40: +2; 40→42: +1; 42→44: +2; 44→46: +1; 46→62: +0,5 | 2, 1, 2, 1, 0,5, 0,5, 0,5, 0,5, 0,5, 0,5, 0,5, 0,5 |
| 등길이(뒤 허리길이) / Lunghezza vita dietro | 38→40: +2; 40→42: +1; 42→44: +2; 44→46: +1; 46→50: +0,5; 50→52: +0; 52→56: +0,5; 56→60: +0; 60→62: +1 | 2, 1, 2, 1, 0,5, 0,5, 0, 0,5, 0,5, 0, 0, 1 |
| 소매길이(팔길이) / Lunghezza manica | 38→48: +1; 48→52: +0; 52→54: +1; 54→60: +0; 60→62: +1 | 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1 |
| 위팔둘레 / Circonferenza braccio | 38→62: +2 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 |
| 겨드랑 깊이(진동 깊이) / Livello ascellare | 38→48: +1; 48→50: +0,3; 50→52: +0,2; 52→54: +0,3; 54→56: +0,2; 56→62: +0 | 1, 1, 1, 1, 1, 0,3, 0,2, 0,3, 0,2, 0, 0, 0 |
| 키 / Altezza | 38→40: +4; 40→44: +3; 44→48: +2; 48→50: +1; 50→52: +2; 52→62: +1 | 4, 3, 3, 2, 2, 1, 2, 1, 1, 1, 1, 1 |

**요약**
- 젖가슴둘레: 38~46은 단계당 +5 (단면 +2,5). 46~62는 +4·+5가 번갈아 나오고, 60→62만 +6입니다.
- 허리둘레: 38~50은 +4 (단면 +2). 50 이상은 +6~+8.
- 엉덩이둘레: 38~58은 +4 (단면 +2). 58~62는 +6.
- ½어깨: 38~44는 +1 (전체 +2). 44~48은 +0,5. 48 이상은 0~0,5.
- 팔길이: 38~48은 +1. 이후 0~+1 (48→52, 54→60은 0).
- 겨드랑 깊이: 38~48은 +1. 이후 +0,3~0.

**한국 호칭 대응 증분 (추정)**
- 한국 44→55→66→77은 가슴 +3씩, 키 +5씩입니다(1-1절 출처).
- 완성 가슴 단면은 한국 한 단계당 **+1,5**로 추정됩니다. 업계 4 cm 그레이딩을 따르면 +2입니다(S2).
- IT 한 단계(+2,5)를 그대로 쓰면 77 이상에서 한국 체형보다 커집니다.
- 허리·엉덩이·어깨의 한국 호칭별 공식 증분은 출처가 없습니다 → **확인 필요**

## 7. 티셔츠 추천값 (여성 66)

| POM | 추천값 | 근거 |
|---|---|---|
| 총장 | **58,5** | PDF에 없음 → 무신사 여성 M 중앙값 (49,5~70,5). PRD 부록 D 68은 남성·유니섹스 수준 |
| 가슴 단면 | **44,0** | 무신사 중앙값 44,0과 IT 0° 계산값 43,5(범위 42,5~47,5)가 0,5 이내로 일치 → 시장값 채택 |
| 어깨너비 | **38,6** | 무신사 중앙값. IT 0° 계산값 37(해석 B, 범위 35~42) 안에 있음 |

- 여유 있는 워크웨어 버전은 1°를 쓰면 됩니다: 가슴 단면 46,5, 어깨 41. 총장은 같습니다.

## 8. 출처

- IT size chart PDF p.1·p.2: `_v2/research/size_chart_italian_donna_uomo.pdf` (번역 `_v2/size_chart_it_ko.md`)
- 무신사 여성 M/66 실측: https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size, 표본 목록은 `_v2/research/ms_sources.csv`
- 한국 호칭: https://digitalchosun.dizzo.com/site/data/html_dir/2017/01/11/2017011112046.html, https://ifit.ai.kr/magazine/mens-clothing-size-guide/, https://oak.go.kr/central/journallist/journaldetail.do?article_seq=15192
- Size Korea 6차 여성: https://sizekorea.kr/human-info/body-shape-class/std-body-shape?gender=F&measDegree=6
- 여유 등급 비교(전체 둘레 기준): https://weaverdee.com/pages/fit_vogue-butterick-mccall

## 9. 확인 필요 (v2에서 새로 생긴 것)

- PDF에 단위가 명시되어 있지 않음(cm로 추정). 여유분이 전체 둘레 기준인지, 어깨 여유가 전체/½ 중 어디에 적용되는지도 명시 없음
- 겨드랑 깊이와 앞·뒤 허리길이의 측정 시작점(HPS, 뒷목점, 어깨점). PRD "HPS 수직" 진동 깊이와 같은 기준인지
- 원피스 허리선 위치: 앞 허리길이 43이 HPS에서 가슴을 지나 재는 곡면 길이라면 수직 위치는 더 짧음
- BP 간격의 여유를 전체 간격에 더하는지
- 한국 77·88의 IT 대응과 한국 호칭별 그레이딩 규칙
- 셔츠·코트 기본 실루엣을 IT 정핏 등급으로 둘지 시장 중앙값(오버핏)으로 둘지
