### 4-6. 값 출처와 추정·확정 표시 (MUST)

도식 파라미터마다 `flats.param_meta[key] = {source, status, confidence?, locked, ratio?}`를 둔다 (13-3 `ParamMeta`).

| source | 뜻 | 화면 배지 | 기본 status |
|---|---|---|---|
| `ai` | 이미지에서 직접 읽은 값 (각도, 개수, 선택지, 있음/없음) | **추정 · 이미지** + 신뢰도 | factory_proposal |
| `computed` | 이미지 비율 × 기준 치수로 환산한 cm (17-2) | **추정 · 환산** + 신뢰도 | factory_proposal |
| `template_default` | 이미지로 못 읽은 부분, 이미지 없는 시작값: 핏 프리셋 → 템플릿 기본값 순 | **추정 · 기본값** | factory_proposal (D05) |
| `user` | 사용자가 입력·수정했거나 "확정"을 누른 값 | 배지 없음 (확정) | confirmed |

- 사용자가 값을 바꾸거나 확정을 누르면 `source = 'user'`, `status = 'confirmed'`가 된다.
- `source = 'user'` 값과 잠금(`locked`) 행은 재분석, 기준 치수 변경, 핏 변경, 템플릿 기본값 다시 채우기 어느 것으로도 바뀌지 않는다.
- 기준 치수를 바꾸면 `source = 'computed'` 행만 즉시 다시 계산한다 (`ratio × 새 기준값`, 클라이언트, p95 ≤ 100 ms).
- 추정 값은 PDF·PNG에도 표시한다: 값 칸 회색 기울임 + 쪽 하단 범례 "기울임 = 추정값(미확정)". 확정되지 않은 필수 POM이 있으면 STEP 05가 주황(담당·마감 지정 시) 또는 빨강(미지정)이다 (5장 신호등, D05).
- 기본값의 세 번째 역할은 **경고 범위**다: 핏 프리셋 min~max와 템플릿 `softRange` 밖이면 주황 경고 `RANGE_<key>`만 내고 그림은 입력값대로 그린다.

### 4-7. 핏 선택 (정핏 / 레귤러 / 오버핏)

- 오른쪽 패널 위쪽 `FitSelect`. 값은 필드 F03-05 `size.fit_and_ease`(enum `fitted` | `regular` | `oversized` + 적용한 여유 jsonb)에 저장한다. 기본 **정핏(fitted)** (AD-07).
- 정핏 = 이탈리아 사이즈표 인체 치수(여성 기준 IT 42 ≒ 한국 66, 남성 기준 IT 50 ≒ 한국 100, D12) + 품목별 여유 등급 대표값 (`_v2/pom_defaults_women_v2.csv`, `_v2/pom_defaults_men_v1.csv`). 오버핏 = 무신사 실측 중앙값 (`_v2/pom_defaults_women_v1.csv`, 남성 `pom_defaults_men_v1.csv`의 무신사 열). 레귤러 = D02 권장 기본값.
- 프리셋은 DB 표 `fit_presets`(14-2 0009)에 시드한다. 행 = (성별, 품목, POM 코드, 핏) → 기본값·min·max·출처·verified. 앱 코드에 숫자를 넣지 않는다.
- 핏을 바꾸면: 프리셋이 있는 POM 중 `source ≠ 'user'`이고 잠금이 아닌 행만 새 프리셋 값으로 다시 채우고 `source = 'template_default'`로 둔다. 이미지가 있는 스타일에서는 이미지 판독값(`ai`·`computed`)을 덮지 않고 프리셋은 경고 범위로만 쓴다 (D03).
- 이미지 없이 템플릿에서 시작할 때 가슴 등 몸판 기본값은 핏 프리셋이 정한다. 프리셋 행이 없는 파라미터만 템플릿 `default`를 쓴다.
- 바뀐 행 수를 토스트로 알리고 한 번에 되돌릴 수 있게 되돌리기 1단계로 묶는다.

