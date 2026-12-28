# CHANGELOG 2026-10-28 — PRD v2 → v2.1 패치 (도식 형태 + 검증 리포트 5건)

백업: `/workspace/flat-tool/_backup_20261028/` (PRD md 원본, `_v2/` 전체: 원본 템플릿·refsolver·field_definitions).
수정 대상: md·json·py·sql만. **docx/PDF는 건드리지 않음.** `PRD_v2.1_수정안_A4_1to10.md`, `PRD_v2_검토.md`, `_v2/review_*.md`도 수정하지 않음.

## 0. 14:39 이후 들어온 업데이트 (읽기만)
| 파일 | 내용 요지 |
|---|---|
| `PRD_v2_검토.md` | PM 검토 |
| `PRD_v2.1_수정안_A4_1to10.md` | Arbe 결정: A4만, P1 1:10, 디테일 뷰 필수, 전 품목. DR-25 예약. 셔츠 폭을 v2.0 값 87 cm로 가정 |
| `_v2/review_fashion_expert_v1.md` | POM 부족(각 3개), 공차 없음, 앞 요크선·커프스 단추·커프스 주름 없음. 공차값 확인 필요 |

## 1. 검증 리포트 오류 5건
| # | 무엇 | 왜 | PRD 위치 | 파일 | 검증 |
|---|---|---|---|---|---|
| a | 13-2 타입을 템플릿 실사용 키로 확장(`joinMirror`, `trimTo`, `guide`, `side:'left'|'right'`, 여밈 orientation=식, `toleranceCm`, `count` 설명), "템플릿 JSON 스키마(zod)가 기준" 명시, zod 조각 추가 | 타입과 부록 D JSON 불일치 | 13-2 | — | 부록 D JSON 4블록 `json.loads` 통과, 템플릿 키 집합과 대조 |
| b | 모든 POM 문자에 `measure` (셔츠 A~T 19개, 티셔츠 A~M), 대칭점 `X'` 문법(PT_MIRROR), atan2 결과 도 단위, `&&`/`||` | measure 없는 POM, 정의 안 된 `'` 표기 | 13-2, 15-4, 부록 D | `_v2/refsolver.py` (`poms()`, `_M_X`, tan/atan2/round/yAtX/len) | refsolver `poms()`가 기본값에서 입력값과 같은 값 측정 (셔츠 A76 B56 C54 … T4.4) |
| c | 교점 실패 = 예외 아닌 `GEOM_NO_INTERSECTION` error + 가까운 끝점 대체, 요크·앞 요크 위치 제약 C6/C9, C7 | xAtY 실패 시 풀이 예외 | 15-5 ⑦, 16-3, 27, 부록 D | `refsolver.py`, `templates/*.json` | 퍼즈 100세트×2: 예외 0, NaN 0. 셔츠 교점 실패 31회 모두 C6/C7/C9 error와 함께 보고 (`fuzz_output.txt`) |
| d | `field_definitions.json`을 DDL 열 이름·영문 코드·`{ko,en}` 라벨로 변환(103행), DDL에 `note jsonb`, `unique nulls not distinct`. 예시 키 `bom.main_fabric` → `bom.description_and_ref` / `brief.brand` | 시드가 DDL에 안 들어감, 존재하지 않는 키 | 6장, 13-3, 14-2, 21-3 | `_v2/convert_field_definitions.py`, `_v2/field_definitions.json` (원형은 백업) | 로컬 PG에 103행 적재, 표준 키 중복 insert 거부 (test_rls) |
| e | 전 표 RLS 정책 + `block_approved_edit`·`block_version_edit`·`audit_row_change`/`audit_put`·`submit_version`·`approve_version`·`handle_new_user` 본문 | 14-3이 styles 예시뿐, 함수 본문 없음 | 14-2, 14-3 | `_v2/sql/0000~0007`, `test_rls.py` | PostgreSQL 17.5(로컬, Supabase 흉내 shim) 30/30 PASS (`sql_test_output.txt`). 실제 Supabase 아님 |

## 2. 셔츠·티셔츠 도식 형태 (Arbe 지적)
| 지적 | 원인 | 수정 | PRD |
|---|---|---|---|
| 팔(소매) 이상 | 각도 20°에서 소매가 커프스 쪽으로 넓어짐(역테이퍼) | `a_min = atan2(arm_dx,arm_dy)+asin(cuff/arm_len)`, `a = max(sleeve_angle,a_min)`, 기본 45°. `bicep_width`(R) 추가, 커프스 주름 표시 | 15-7, DR-26 |
| 뒷목 라인 위치 | 뒤 칼라 윗선이 back_neck_drop 무시 | `TOP_C.y = back_neck_drop − stand_height`, 칼라 아랫선 = +collar_back_width(T 4.4) | 15-7, DR-27 |
| 요크 너무 짧음 | HPS 기준 6 cm, 앞 요크 없음 | CB 목 봉제선 기준 `yoke_depth` 8.9 cm(3½") → yoke_y 10.4, 앞 요크선 3.2 cm(1¼") | 15-7, DR-13, DR-27 |
| 진동 깊이 | y값 직접 입력 | `armhole_straight`(E 24) 입력 | 15-7, 부록 D |
| 기본값 | 가상값 | 셔츠 Techpackz Oxford M, 티셔츠 Techpackz 가이드 M | 부록 D |

티셔츠: 같은 a_min 규칙(기본 60°, a_min 59.52°), `armhole_straight`(F), `bicep_width`(M), 제약 C4~C6.
템플릿 버전 1.0.0 → 1.1.0. 생성 스크립트: `_v2/templates/build_shirt_v21.py`, `build_tshirt_v21.py` (백업 원본에서 재생성).

참고 URL (PRD 부록 C S59~S68):
- https://techpackz.com/examples/shirt-tech-pack
- https://techpackz.com/samples/classic-oxford-shirt-tech-pack.pdf
- https://cdn.orvis.com/files/OrvisMethodsOfMeasuringNov10.pdf
- https://www.whitecotton.pt/resources/tech-packs/shirt
- https://www.scribd.com/document/330627066/Mens-Shirt-spec-sheet
- https://www.cesarioshirts.com/codex
- https://techpackz.com/guides/t-shirt-measurement-spec
- https://clothix3d.com/tech-pack/t-shirt/
- https://collectivestudioltd.com/resources/t-shirt-tech-pack-template
- https://www.youtube.com/watch?v=9KwvS9HLg7w

## 3. PRD md 변경 위치 목록
머리말(v2.1 패치 표) · 6장 시드 형식 · 13-2 타입·zod · 13-3 예시 키 · 14-2 field_definitions · 14-3 전체 SQL+검증 · 15-2 경계 상자/배치 [결정 필요 Q1] · 15-4 문법 · 15-5 ⑦ · 15-7 전면 교체 · 16 제목·DR-13·DR-26·DR-27 · 16-3 ④⑤ · 21-3 예시 키 · 25 US-02 (6 → 6.5 cm) · 27 퍼즈 행 · 부록 C S59~S68 · 부록 D 전문 교체 · 저장소 구조 `rules/ DR-01…DR-27`.
새 그림 `PRD_v2.1_flat_proof.png` (15-7 링크 변경. 기존 `PRD_v2_flat_proof.png`는 그대로).

## 4. 산출물
- 비교: `_review/shirt_before_after.png` (위 v2.0, 아래 v2.1, 같은 축척), `_review/tshirt_before_after.png`
- 렌더: `_review/before/*`, `_review/after/*`
- 퍼즈: `_review/fuzz_output.txt`, SQL: `_review/sql_test_output.txt`

## 5. 남은 문제
1. 배치: 셔츠 기본값 경계 상자 137.5 × 79.0 cm(티셔츠 88.1 × 72.0). 1:5면 한 뷰 275 mm → A3 가로 나란히 불가(US-07/T25와 충돌). 1:10 A4 가로도 앞·뒤 간격 제외 275 mm vs 277 mm. v2.1 수정안(87 cm 가정) 재계산 필요 — Arbe 결정(Q1).
2. ~~커프스 단추 미표시~~ → 해결 (아래 6장).
3. 공차는 Techpackz 예시 값, 공장 기준 아님. 어깨 처짐 4.5, 칼라 각도, 단추 위치 등은 출처 없는 예시값.
4. `PRD_v2.1_수정안_A4_1to10.md` 미병합. DR-25는 그 문서가 예약해 새 규칙은 DR-26/27.
5. SQL은 로컬 PG17 + shim 검증. 실제 Supabase(auth 스키마·storage) 재실행 필요. approve_version minor 규칙은 DECISION(Q5).
6. ~~gen_fields.py 옛 형식, proof_all.png 옛 그림~~ → 해결 (아래 6장).
7. TS 엔진·zod 스키마는 PRD 조각뿐, 실제 코드 없음 (refsolver는 참조용 Python).


---

# 2차 갱신 (2026-10-28 15:34 지시: 참고 작업지시서 구조 + 배치/축척)

## 6. 무엇을 바꿨나
| 무엇 | 왜 | 위치 |
|---|---|---|
| 참고 4장 레이아웃 구조 측정 (영역 %, 표 열 구성) | 기입 정보를 참고 양식처럼 표로 정리 (구조만, 문구·도식 복사 없음) | `_review/layout_analysis/LAYOUT_ANALYSIS.md` |
| P0 MAIN 시트 mm 그리드, 칸 ↔ field_key 매핑, SIZE SPEC 열, 넘침, KO/EN 전환, 추가 필요 칸 3개(만들지 않음) | 같은 이유 | PRD 22-6 (신규), 22-2 P0 행 |
| 22장을 Arbe 결정(A4 전용, P1 1:10)에 맞춤: P1·P4 1:10, 배치 순서 ①~⑤, 셔츠·티셔츠 결과표, 막대 28.346 pt, 1:5 전체 도식 쪽 없음 명시 | v2 본문이 1:5·A3 기준으로 남아 있었음 | PRD 22-2, 22-3, 22-5 |
| 15-2 Q1 메모를 결정 반영 문장으로 교체, 부록 B Q1-b 추가 | MAIN DETAIL 1:20 개요 여부만 미결 | PRD 15-2, 부록 B |
| 4-1 축척 막대 문구 1:10, 4-5 MAIN 미리보기(칸 클릭 → STEP·행 이동) | 화면/출력 일치 | PRD 4-1, 4-5 |
| 커프스 단추: ClosureDef `at`/`mirror`, 셔츠 뒤 뷰 `CUFF_BTN` 양쪽 | 남은 문제 2 | `_v2/refsolver.py`, `_v2/templates/build_shirt_v21.py` → `shirt_basic.json`, PRD 13-2·15-7·부록 D-1 |
| 콜아웃 F03 대상 `cuff`(없는 경로 id) → `cuff_seam`, 문구 6 → 6.5 cm | 기본값 변경 뒤 남은 불일치 | 같은 파일 |
| `gen_fields.py`가 DDL 시드 형식을 바로 출력 | 남은 문제 6 | `_v2/gen_fields.py` (임시 폴더 실행 결과가 현재 `field_definitions.json`과 바이트 단위 동일) |
| `proof_all.png`, `PRD_v2.1_flat_proof.png`, `shirt_before_after.png` 다시 생성 | 커프스 단추 반영 | `_v2/proof/`, 루트, `_review/` |
| MAIN·P1 샘플 렌더러 | 렌더 검증 | `_review/tools/sheet.py` |

## 7. 축척 재계산 (이전 수치 정정 여부)
- refsolver 뷰별 경계 상자: 셔츠 앞 137.51 × 78.98 cm, 뒤 137.51 × 78.90 cm (137.5 cm는 **한 뷰** 폭). 티셔츠 88.11 × 72.00 cm.
- 1:10 → 한 뷰 137.5 mm, 앞·뒤 275.0 mm(간격 제외). 이전 보고 "1:10이어도 앞·뒤 나란히 275 mm"는 맞는 값 → 정정 없음.
- MAIN DETAIL(152 mm): 1:10 281.0 mm(간격 6 포함) 안 됨, a_min에서도 267.3 mm 안 됨, 1:15 189.4 mm 안 됨, 1:20 143.5 mm 됨.
- P1 1:10 (22-3): 셔츠 = A4 세로 위아래(폭 187.5 ≤ 190, 높이 178.0 ≤ 241), 티셔츠 = A4 가로 나란히(폭 251.2 ≤ 277, 높이 72.0 ≤ 154).
- 1:5: 셔츠 한 뷰 275 mm → A4 도식 폭 277 mm에 콜아웃 칸을 둘 수 없음. PRD v2 22장의 1:5(P1·P4)는 v2.1 수정안대로 1:10으로 바뀌었고 1:5 전용 쪽은 없음.

## 8. 렌더 검증
- `_review/P1_main_sheet_sample.pdf` (2쪽: 1쪽 MAIN A4 가로 297.00 × 210.00 mm, 2쪽 P1 A4 세로 210.00 × 297.00 mm), PNG `_review/P1_main_sheet_sample.png`(1쪽), `_review/P1_main_sheet_sample_p2_flats_1to10.png`(2쪽). 예시 데이터 표기.
- PyMuPDF 경로 좌표 측정: 1쪽 막대(1:20, 0~20 cm) 28.343 pt = 9.999 mm, 2쪽 막대(1:10, 0~10 cm) 28.343 pt = 9.999 mm, 2쪽 POM A 보조선 215.434 pt = 76.000 mm (앞·뒤). 기대값 28.346 / 215.433 pt, 허용 ±0.1 / ±0.5 안.
- 언어 전환: `_review/sheet/P0_main_ko.png`, `P0_main_en.png` (그리드 동일, 라벨만 바뀜).
- 퍼즈 재실행(커프스 단추 추가 후): 셔츠·티셔츠 100세트씩 예외 0, NaN 0.

## 9. 남은 문제 (2차 갱신 후)
1. ~~MAIN DETAIL 1:20 결정 필요(Q1-b)~~ → 결정됨 (아래 10장).
2. `PRD_v2.1_수정안_A4_1to10.md` C-2·C-3·D-1의 셔츠 수치(87.04 × 75.22 cm)는 옛 형상 값 — 수정안 파일은 고치지 않음. PRD 22장만 새 수치로 맞춤. ~~다른 장의 1:5 문구 미병합~~ → 10장에서 일괄 수정.
3. field_definitions에 없는 칸 3개(작업 메모 전용 필드, BOM 겉감 구분 enum, 문서 작성일) — 추가 필요/확인 필요로만 표시.
4. 예시 데이터의 사이즈별 값·편차는 비움(그레이딩 입력 없음).
5. 기존 남은 문제 1·3·4·5·7 유지.


---

# 3차 갱신 (2026-10-28 15:50, Arbe 결정 Q1-b)

## 10. 결정과 반영
- **결정**: P0 MAIN 시트 DETAIL = 1:20 유지(축척 막대 표기), 정축척 = 2쪽 P1 1:10. 품목 공통: MAIN은 항상 1:20, 안 들어가면 `MAIN_DETAIL_OVERFLOW` 오류.
- **Arbe 원 요구 1:5(R15 "1/5로 축약")는 이 결정(Q1 A4·P1 1:10, Q1-b MAIN 1:20)으로 대체됨.** R15 원문과 Q1 원 질문은 기록으로 남김.
- PRD 수정 섹션: 머리말 v2.1 패치 표(행 8), v1 대비 변경 요약 3번, 1-2 R15, 1-3 해석·가정, 2-1 한 줄 정의, 2-3 범위(도식 엔진), 8장 FR-08·FR-21, 11장 지침 5, 15-2(제목·표 전체·배치 엔진 문단: MAIN 1:20 품목 공통 + 오류, P1 1:10), 16-2 DR-22(간격 = 실제 × 10 / D), 20장 A21(paper A4만), 22-3·22-5·22-6(결정됨, 티셔츠 결과, 품목 공통 규칙, 넘침 예), 24장 ScaleBar, 25장 US-07, 26장 T24·T25, 27장 PDF 축척 행, 29장 위험, 부록 B Q1·Q1-b(결정됨).
- 수용 기준 추가: MAIN 막대 28.346 pt ± 0.1(실제 0~20 cm), P1 막대 28.346 pt ± 0.1(실제 0~10 cm), P1 POM A 보조선 = A × 72 / 25.4 pt ± 0.5, 넘침 픽스처 → `MAIN_DETAIL_OVERFLOW` (US-07, T24, T25, 27장).
- `PRD_v2.1_수정안_A4_1to10.md`는 수정하지 않음. 그 파일의 셔츠 87.04 × 75.22 cm 계산과 다른 부분은 PRD 본문이 기준(15-2에 한 줄 명시).

## 11. 남은 1:5 언급 (모두 의도적)
- v1 대비 변경 요약 3번·v2.1 패치 표 행 8: "1:5는 결정으로 대체" 기록.
- 1-2 R15 원 요구 "1/5", 1-3 "1/5 축약" 해석 문장(결정으로 바뀌었다고 명시).
- 22-2 공통 문단: "1:5 전체 도식 쪽은 없다"(275 mm라 A4에 콜아웃 칸 불가) 근거.
- 부록 B Q1: 원 질문 기록(결정됨 표시).

## 12. 티셔츠 확인 (같은 규칙 적용)
- MAIN DETAIL 1:20: 필요 94.1 mm ≤ 152 mm, 좌우 여유 28.95 mm → 들어감. P1 1:10: A4 가로 나란히(25 × 3 + 2 × 88.1 = 251.2 ≤ 277, 높이 72.0 ≤ 154).
- PDF 측정(PyMuPDF): MAIN 막대 28.343 pt, P1 막대 28.343 pt, POM A 보조선 204.094 pt(A = 72, 기대 204.094). 셔츠 재생성본도 28.343 / 28.343 / 215.434 pt.
- 넘침 확인: 셔츠 템플릿 최대값 조합 → 필요 253.3 mm > 152 → `MAIN_DETAIL_OVERFLOW` (렌더러가 예외로 막음).
- 파일: `_review/P1_main_sheet_sample_tshirt.pdf`, `_review/P1_main_sheet_sample_tshirt.png`, `_review/P1_main_sheet_sample_tshirt_p2_flats_1to10.png`. 셔츠 샘플 재생성: `_review/P1_main_sheet_sample.pdf`(+ .png, _p2_flats_1to10.png). 렌더러 `_review/tools/sheet.py`(뷰 경계 상자 자동 계산, P1 배치 22-3 자동 선택, MAIN 넘침 오류).
