## 15. 도식 엔진과 축척 (R15, R19, R20)

### 15-1. 개념
- **템플릿 = 파라미터 집합 + 제약 기하.** 템플릿 JSON(13-2 `GarmentTemplate`)은 ① 오른쪽 목록에 뜰 파라미터, ② 파라미터에서 계산되는 파생값, ③ 점 좌표식, ④ 점을 잇는 경로(직선·3차 베지어), ⑤ 여밈·콜아웃·POM 정의, ⑥ 정합성 제약을 담는다.
- **좌표계.** 단위 cm. 원점 = CF(앞 중심선)과 HPS 높이의 교점. x는 착용자 왼쪽(화면 오른쪽)으로 +, y는 아래로 +. 점은 **오른쪽 반쪽(x ≥ 0)만 정의**하고 대칭(x → −x)으로 왼쪽을 만든다.
- **대칭 결합.** `joinMirror: true` 경로는 오른쪽 반쪽 + 반전된 왼쪽 반쪽을 이어 닫힌 외곽선 하나로 만든다. 그래서 시작·끝점이 x = 0 위에 있어야 한다 (DR-08 검사). `mirror: false`는 한쪽에만 있는 요소(가슴 포켓, 앞단 겹침 쪽 밴드 끝)다.
- **채움과 겹침.** 흰색 채움 + 그리기 순서로 가려진 선을 숨긴다 (칼라가 목 봉제선 위에 온다). 그리기 순서 = `paths` 배열 순서.
- **보조선(guide).** `layer: "guide"`는 화면 편집용·오프셋 기준이며 출력하지 않는다.

### 15-2. 축척 1:5 처리 (R15)

| 구분 | 규칙 |
|---|---|
| 저장·입력 | 모든 값은 실제 cm. 축척을 곱한 값은 저장하지 않는다 |
| 지면 변환 | `paperMm = realCm × 10 × S`, S = 1/5 → 실제 1 cm = 지면 2 mm. PDF pt = mm × 72 / 25.4 (10 cm 실제 = 20 mm = 56.693 pt) |
| 화면 | 화면 확대·축소는 지면과 무관. "100 %" = 인쇄될 1:5 지면 크기 (96 dpi 기준 1 mm = 3.7795 px). 맞춤 보기, 25~800 % |
| 선 굵기 | 축척을 곱하지 않는 고정 인쇄 굵기 (15-3). 화면은 `vector-effect: non-scaling-stroke` |
| 짧은 간격 | 상침 간격 같은 작은 거리는 지면에서 `max(realCm×10×S, 0.6 mm)`로 그린다. 그려진 간격이 실제와 다르면 해당 콜아웃에 실제값을 글자로 적는다 (예: "끝 상침 0.15 cm") |
| 표기 | 도식 시트마다 "SCALE 1:5" 글자와 축척 막대(실제 0~10 cm, 1 cm 눈금, 지면 20 mm)를 넣는다. 화면에도 "인쇄 시 1:5" 배지와 막대 |
| 디테일 뷰 | 디테일 확대 뷰(MAY)는 1:2 또는 1:1을 쓸 수 있고, 뷰마다 자기 축척을 따로 적는다 |
| 축척 증명 | 내보낸 PDF에서 축척 막대 선 길이 = 56.693 pt ± 0.1, POM A 측정선 길이 = A값 × 2 mm ± 0.2 mm (27장 자동 테스트) |

**용지 배치 엔진 (22-3과 공용).** 뷰별 경계 상자(cm) × 2 = 지면 mm. 셔츠 예시 기본값은 소매 포함 가로 약 87 cm, 세로 약 75 cm → 지면 174 × 150 mm. 앞·뒤를 나란히 놓으면 가로 약 360 mm라 A4에 안 들어간다. 그래서 아래 순서로 첫 번째 맞는 배치를 고른다 (설정값):
1. A3 가로, 앞·뒤 나란히 (도식 영역 400 × 241 mm)
2. A3 세로, 앞·뒤 위아래
3. A4 가로, 한 장에 한 뷰 (도식 영역 277 × 154 mm)
4. 맞지 않음 → 경고 "1:5로 한 장에 들어가지 않습니다" + 선택: 분할 출력 / 1:10 (축척 표기 변경) [Q1]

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
atom     := NUMBER | STRING('...') | IDENT | IDENT '.' ('x'|'y') | call | '(' expr ')'
call     := FUNC '(' args ')'
FUNC     := sin cos tan atan2 (도 단위) | sqrt abs min max clamp round | if(cond,a,b)
          | P(점) V(x,y) dist(점,점) xAtY('경로id', y) yAtX('경로id', x) len('경로id')
IDENT    := 파라미터 키 | 파생값 키 | 점 이름
```
- 값 타입: number, string, vec2. `P(A)+V(1,2)`처럼 벡터 덧셈·뺄셈, 스칼라 곱 허용.
- 템플릿을 불러올 때 모든 식을 AST로 한 번만 컴파일하고, 모르는 이름·순환 참조는 로드 오류로 막는다 (오류 코드 `TEMPLATE_INVALID`, 경로와 식 표시).
- choice 파라미터는 문자열 비교(`hem_shape == 'curved'`), toggle은 1/0.

### 15-5. 풀이 순서와 의존 그래프
1. 노드 = 파라미터, 파생값, 점, 경로, 여밈, POM, 제약. 간선 = 식에서 참조한 이름 (xAtY 같은 경로 참조 포함).
2. 위상 정렬 후 순서대로 계산. 순환이 있으면 템플릿 로드 실패.
3. 값 하나가 바뀌면 그 노드의 하류만 dirty로 표시해 다시 계산한다 (예: `cuff_height` → CUFF_O, CUFF_O2, CUFF_I2 → silhouette, cuff_seam → POM H). 바뀐 경로만 React에서 다시 그린다 (경로 id를 key로, d 문자열로 memo).
4. **오프셋 경로**(상침, 립 봉제선): 기준 경로를 샘플링(곡선 길이 0.2 cm 간격)해 법선 방향으로 `distanceCm`만큼 민다. `side`는 경로 진행 방향 기준 왼쪽/오른쪽(y 아래 좌표계). 양 끝을 접선 방향으로 2 cm 늘린 뒤 `trimTo`(기본: silhouette) 경로와의 교점에서 자른다. 단, 대칭축(x = 0) 위의 끝은 늘리지 않는다.
5. **경로 길이**: 3차 베지어는 적응형 분할(허용오차 0.01 cm)로 잰다. POM `type: path`와 맞붙는 선 길이 비교(FR-10)에 쓴다.
6. 유효하지 않은 입력(빈칸, 범위 밖, 숫자 아님)은 상태에 저장하되 풀이에는 마지막 유효값을 쓴다. 캔버스는 마지막 정상 도식을 유지하고 빨간 띠로 알린다.

### 15-6. 실시간 갱신·되돌리기 (R20)
- 입력 → zustand `setParam(key, value)` → 동기 풀이 → 렌더. 디바운스 없음(숫자 입력 키 입력마다). 서버 저장만 800 ms 디바운스 PATCH.
- 성능 목표: 입력 이벤트부터 화면 반영까지 **p95 ≤ 100 ms**, 템플릿 점 300개·경로 80개 기준, 일반 노트북(4코어) Chrome. 풀이 자체는 p95 ≤ 10 ms 목표. 측정: `performance.mark('param-input')` → `requestAnimationFrame` 이후 `performance.measure`.
- 되돌리기: 명령 스택 `{key, before, after, at}` 50단계. 같은 키를 500 ms 안에 연속 수정하면 한 단계로 합친다. Ctrl/Cmd+Z, Ctrl/Cmd+Shift+Z, 버튼. 템플릿 변경도 한 단계(파라미터 전체 스냅숏).
- 양방향 연결: 행 포커스 → 캔버스 측정선 강조(파랑, 화면 전용). 캔버스 요소 클릭 → 해당 행으로 스크롤·포커스. 2차: 핸들 드래그 → 연결 파라미터 역산(직선 POM만, 0.1 cm 단위로 반올림).

### 15-7. 템플릿 예시 (발췌, 전문은 부록 D)
값은 모두 **예시 기본값(가상)**이다. 제품 요구 치수가 아니며 사용자가 고친다. 셔츠 핵심 식:

| 점 | x | y | 의미 |
|---|---|---|---|
| HPS | neck_width/2 | 0 | 옆목점 |
| CFN | 0 | front_neck_drop | 앞목점 (CF 위) |
| SP | shoulder_width/2 | shoulder_drop | 어깨점 |
| UA | chest_half/2 | armhole_depth | 진동 밑점 |
| HEM_S | hem_half/2 | body_length − hem_curve_rise (라운드일 때) | 옆선 밑단 |
| CUFF_O | SP.x + sin(θ)·(sleeve_length − cuff_height) | SP.y + cos(θ)·(…) | 소매 바깥선 끝, θ = sleeve_angle |
| CUFF_I | CUFF_O.x − cos(θ)·cuff_width | CUFF_O.y + sin(θ)·cuff_width | 소매 안쪽선 끝 |
| CUFF_O2 / I2 | CUFF_O / I + (sin θ, cos θ)·cuff_height | | 커프스 끝 (직선, DR-06) |
| STAND_CF | 0 | front_neck_drop − stand_height | 칼라가 만나는 점 = CF (DR-09) |
| COL_PT | sin(collar_angle)·collar_point | STAND_CF.y + cos(collar_angle)·collar_point | 칼라 포인트 |
| YOKE_S | xAtY('armhole_seam', yoke_depth) | yoke_depth | 요크선이 진동선과 만나는 점 |

- 앞목 곡선: `C cp1 = CFN + (neck_width/2 × 0.55, 0)`, `cp2 = HPS + (0, front_neck_drop × 0.55)` → CF에서 접선이 수평이라 대칭 결합 시 꺾임이 없다 (DR-08).
- 진동 곡선: `cp1 = SP + (−arm_scoop × 0.5, (UA.y − SP.y) × 0.5)`, `cp2 = UA + (−(UA.x − SP.x + arm_scoop) × 0.6, 0)`, `arm_scoop = clamp((chest_half/2 − shoulder_width/2) × 0.4, 0.5, 3)`.
- 단추: CF(x = 0) 위에 `first`부터 `last`까지 `count`개 등간격. 밴드 단추는 밴드 높이 가운데.
- 제약: `CUFF_I.x > UA.x` (소매와 몸판이 겹치면 error), `collar_back_width > stand_height + back_neck_drop` (warning) 등.

티셔츠: 같은 골격에 소매 각도 기본 55°, 넥 립 = 앞목 곡선을 `neck_rib`만큼 몸판 쪽으로 오프셋, 밑단·소매단 = 접어박기 폭과 커버스티치 간격 두 줄.

**참조 구현으로 검증.** 이 문서 작성 중 위 템플릿 JSON을 파이썬 참조 풀이기로 그려 형상이 맞는지 확인했다 (아래 그림, 축소 표시). 두 번째 줄은 커프스 높이 6 → 4 cm, 칼라 포인트 7 → 5.5 cm, 포켓 끔으로 값만 바꾼 결과다. 최종 엔진은 TypeScript로 새로 쓴다 (T08~T12).

![참조 구현 출력: 셔츠 기본값, 셔츠 값 수정, 티셔츠 기본값 (예시값, 가상)](proof_all.png)
