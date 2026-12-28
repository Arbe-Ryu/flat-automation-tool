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
