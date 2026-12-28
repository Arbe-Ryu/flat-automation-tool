# PRD v2 구현 가능성 검증 리포트 (간결판)

- 대상: `PRD_도식화자동화툴_v2.md`, `_v2/templates/*.json`, `_v2/refsolver.py`, `_v2/field_definitions.json`
- 검증일: 2026-10-28 (KST). 원본 파일은 수정하지 않았고, 실행은 `_review/run/`에 복사한 파일로 했다.

## 1. 판정
**조건부 가능.** 제품 범위와 스택, 화면, API 목록, 작업 카드는 에이전트가 따라가기에 충분하다. 다만 아래 5곳은 PRD에 적힌 대로 구현하면 테스트나 시드가 실패하거나, 에이전트가 직접 결정을 지어내야 한다. 이 5곳을 고치면 구현에 바로 쓸 수 있다.

## 2. 구현에서 실제로 막히는 지점 (최대 5개)

| # | PRD 섹션 | 막히는 이유 | 수정안 (한 줄) |
|---|---|---|---|
| 1 | 13-2 TS 타입 ↔ 부록 D 템플릿 JSON | 부록 D(= `_v2/templates`) 안에 13-2 타입에 없는 키와 값이 있다: `joinMirror`, `offsetOf.trimTo`, `layer:"guide"`(LineType에 없음), `side:"left"/"right"`(타입은 `in`/`out`), `buttonhole.orientation:"param:buttonhole_orientation"`, `buttonhole.side:"overlap"`. TS strict로 타입을 그대로 옮기면 템플릿을 불러올 때 타입 오류나 `TEMPLATE_INVALID`가 난다. | 13-2 타입에 위 키와 값을 추가하고, 부록 D와 13-2 중 어느 쪽이 기준인지 한 줄로 적는다. |
| 2 | 13-2 PomDef, 15-4 식 문법, 부록 D `poms` | 셔츠는 pomCode가 16개(A~Q)인데 `poms` 정의는 A·B·F 3개뿐이고, 티셔츠는 12개 중 A·B·I 3개뿐이다. US-02(POM H)와 T18("POM 자동 갱신")의 근거가 없다. POM B와 I의 `to:"UA'"`/`"HPS'"`(대칭점)는 15-4 IDENT 문법과 points 목록에 없다. 22-5의 "POM A 측정 보조선"은 A가 `type:param`이라 그릴 선 정의가 없다. | 모든 pomCode에 measure를 정의하고, 대칭점 표기(`'` 접미사)를 15-4 문법에 넣는다. |
| 3 | 15-5·16-3·27 퍼즈 기준 ↔ 부록 D 셔츠 범위 | 범위 안 무작위 100세트 중 셔츠 27세트가 `xAtY` 교점 없음 예외로 실패했다(티셔츠 0세트). 원인은 `yoke_depth`(min 0)가 `shoulder_drop`보다 작거나 진동선 아래로 내려가는 경우다. 확인한 값: 0·3·4.4 → 실패, 4.6·9·20·23 → 정상, 25 → 실패. T13 완료 조건 "퍼즈 예외 0"을 그대로는 통과할 수 없고, 15-5에는 xAtY 교점이 없을 때 어떻게 처리할지 적혀 있지 않다. | `yoke_depth` 범위를 SP.y~UA.y 사이로 묶는 제약을 넣고, xAtY 실패를 예외 대신 constraint error로 보고한다고 15-5에 적는다. |
| 4 | 6장·14-2 DDL `field_definitions` ↔ `_v2/field_definitions.json` (T05) | 시드 JSON 형식이 DDL과 다르다. 키 이름이 `field_key`가 아니라 `key`이고, `step`은 int가 아닌 `"01"`이다. `label`은 jsonb `{ko,en}`이 아니라 `"브랜드 / Brand"` 문자열이다. `required`는 check 제약 값이 아닌 `"필수"`이고, `default_status`는 `confirmed` 같은 코드값이 아닌 `"확정"`이다. 그대로 넣으면 check 제약에 걸려 실패한다. 6장 103개 키와 JSON 103개 키는 서로 정확히 일치한다. 반면 PRD 예시 키 `bom.main_fabric`은 103필드에 없는데 4번 쓰였다. | 시드 JSON을 DDL 컬럼명과 영문 코드값으로 바꾸고, 예시 키를 실제 키(예: `bom.item_id_and_type`)로 바꾼다. |
| 5 | 14-3 RLS·트리거 | 실제 SQL은 `styles`의 select/insert/update와 `field_values`의 update뿐이다. 나머지는 "같은 패턴 반복"이라는 주석으로만 남아 있다. 하위 표의 insert/delete, `org_id`가 null인 공용 표(`field_definitions`, `garment_templates`, `size_charts`, `seam_type_presets`, `compliance_rules`)와 `org_id`가 없는 표(`glossary_terms`, `stitch_types`, `checklist_items`, `size_chart_rows`)의 정책은 정의되지 않았다. `audit_row_change`, `block_approved_edit`, `approve_version`은 본문 없이 설명만 있다. T04(L) 하나에서 에이전트가 보안 규칙을 스스로 정해야 한다. | 표마다 정책 SQL과 세 함수 본문을 14-3에 그대로 적는다. |

참고(차단은 아님): 22-1의 PDF 방식(서버 pdfkit + svg-to-pdfkit, 대안은 클라이언트 jsPDF)은 [확인 필요]로 열려 있다. T24 스파이크 결과에 따라 A21의 202 비동기 흐름과 `exports` 표 사용 방식이 바뀔 수 있다. 1:5 변환식(15-2: `paperMm = cm × 2`, `pt = mm × 72/25.4`, 10 cm = 56.693 pt)은 계산상 맞다.

## 3. 예제 실행 결과 (근거)

| 명령 | 결과 |
|---|---|
| `python3 refsolver.py` (복사본) | 셔츠 기본값, 셔츠 수정값(커프스 4, 칼라 포인트 5.5, 포켓 끔), 티셔츠 기본값 모두 예외 없음, 제약 위반 0. 경계 상자: 셔츠 87.04 × 75.22 cm, 티셔츠 76.77 × 68.0 cm (15-2의 "약 87 × 75 cm"와 일치) |
| 식 식별자 정적 검사 (`check.py`) | 미해결 식별자 0 (두 템플릿). 단 refsolver는 파이썬 `eval` + 10회 반복으로 풀기 때문에 순환 참조를 "unresolved"로만 알린다. 위상 정렬 검증은 아니다 |
| NaN·대칭 | 기본값에서 NaN 0, `joinMirror` 경로의 시작·끝점 \|x\| < 0.01 cm 충족. 좌우는 코드에서 x→−x 반전으로 만들기 때문에 구조상 대칭이다 |
| 고아 파라미터 (DR-01) | 셔츠 `buttonhole_orientation`은 식에서 참조되지 않는다(여밈의 `"param:..."` 문자열로만 쓰임). 티셔츠 0 |
| 퍼즈 100세트 (seed 1, 파라미터별 독립 균등) | 셔츠 27건 `ValueError: no intersection` (YOKE_S의 xAtY), 티셔츠 0건 |
| 부록 D ↔ `_v2/templates` | 두 JSON 모두 완전히 같음 (`appendix==file: True`) |
| field_definitions | 103행. PRD 6장 키 집합과 차이 0. 형식은 DDL과 불일치 (지점 4) |

시각 확인: 결과 점으로 SVG를 직접 만들었다(지면 mm, 1:5). 셔츠와 티셔츠의 앞·뒤 형상, CF 단추, 요크, 박스 주름, 커프스, 립, 이중 상침이 정상으로 보였다.
- SVG: `_review/shirt_default.svg`, `shirt_edit.svg`, `tshirt_default.svg`
- PNG(cairosvg): `_review/shirt_default_svg.png`, `shirt_edit_svg.png`, `tshirt_default_svg.png`
- refsolver 원래 출력 PNG: `_review/refsolver_shirt_default.png`, `refsolver_shirt_edit.png`, `refsolver_tee_default.png`
- 원 출력: `_review/check_output.txt`, 스크립트 `_review/run/check.py`, `_review/run/svg.py`

## 4. 작업 카드 메모
- T13(템플릿 확정)의 퍼즈 조건은 지점 3을 고치기 전에는 통과할 수 없다.
- T05(시드)는 지점 4를 고치기 전에는 실패한다.
- T04(RLS·트리거, L)는 지점 5 때문에 1세션 분량을 넘기 쉽다.
