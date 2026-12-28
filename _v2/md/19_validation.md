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
