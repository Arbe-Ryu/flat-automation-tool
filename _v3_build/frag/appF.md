## 부록 F. 코드·데이터 파일 색인 (경로로 참조)

코딩 에이전트가 직접 열어 쓰는 작업 사본이다. 이 PRD와 다르면 0-2 우선순위를 따른다. 입력 사본 전체는 `_backup_v3_inputs_20261028/`.

| 분류 | 경로 | 용도 | 비고 |
|---|---|---|---|
| 템플릿 (v3 기준) | `_v2_1_details/shirt_basic_v21.json`, `_v2_1_details/tshirt_basic_v21.json` | 1.2.0 템플릿 | D-0 ①② 적용 후 사용 |
| 템플릿 생성기 | `_v2_1_details/build_templates_v21_details.py`, 입력 `_v2_1_details/base/*_v1.1.0.json` | 1.2.0 생성 | D-0 ① 수정 대상 |
| 템플릿 (1.1.0) | `_v2/templates/shirt_basic.json`, `tshirt_basic.json`, `build_templates.py`, `build_shirt_v21.py`, `build_tshirt_v21.py` | 부록 D-1·D-2 골격 | D-0 ①② 수정 대상 |
| 참조 풀이기 | `_v2_1_details/refsolver_v21.py` (1.1.0용 `_v2/refsolver.py`) | 점·경로·오프셋·크롭 참조 구현 (TS 엔진 T09~T12의 정답지) | 파이썬, 출력 안 함 |
| 검사 | `_v2_1_details/validate_refs.py`, `_v2_1_details/fuzz_v21.py`, 결과 `_v2_1_details/fuzz/` | 참조 검사 S01~S11·D01~D03, 퍼즈 2종 | T14에서 TS로 포팅 |
| 렌더 샘플 | `_v2_1_details/render_v21.py`, `render_combos.py`, `render/` | 셔츠 A~D 변형 + 디테일, 티셔츠 | ① 수정 전 결과 (골든 아님) |
| 필드 | `_v2/field_definitions.json`(103행), `_v2/gen_fields.py`, `_v2_1_details/field_definitions_v21.json`(109행, 6-1 매핑용) | `field_definitions` 시드 | 시드는 103행 |
| SQL | `_v2/sql/0001_0005_ddl.sql`, `0006_rls_policies.sql`, `0007_functions_triggers.sql`, `0000_supabase_shim_TEST_ONLY.sql`, `test_rls.py` | DDL·RLS·트리거·테스트 30건 | 0008·0009는 14-2 본문(새로 작성, 미실행) |
| 핏·치수 | `_v2/pom_defaults_women_v1.(md\|csv)`, `_v2/pom_defaults_women_v2.(md\|csv)`, `_v2/pom_defaults_men_v1.(md\|csv)`, `_v2/size_chart_it_ko.md`, `_v2/research/` | `fit_presets`·사이즈표 시드 (부록 E) | 표본 목록 `research/ms_sources.csv`, `msm_sources.csv` |
| 배치·MAIN | `_review/layout_analysis/LAYOUT_ANALYSIS.md`, `_review/tools/sheet.py`, `_review/P1_main_sheet_sample*.pdf`, `_ref_layout/` | 22-6 그리드 근거, 축척 검증 참조 구현 | 참고 작업지시서는 영역 배치만 사용 |
| 검토 기록 | `_review/CHANGELOG_20261028.md`, `_review/PRD_v2_검증리포트.md`, `PRD_v2_검토.md`, `PRD_v2.1_수정안_A4_1to10.md`, `_v2/review_fashion_expert_v1.md`, `_v2/review_fashion_expert_v2_details.md`, `_v2_1_details/PRD_patch_details.md` | 결정 경위 | 수정안의 셔츠 87 × 75 cm 계산은 쓰지 않음 |

**핵심 스니펫: 이미지 우선 병합 (17-3, TS 의사 코드)**

```ts
const RANK = { user: 4, ai: 3, computed: 2, template_default: 1 } as const;
export function mergeParam(cur: { value: unknown; meta: ParamMeta }, next: { value: unknown; meta: ParamMeta }) {
  if (cur.meta.locked || cur.meta.source === 'user') return cur;          // 확정·잠금은 절대 덮지 않음
  return RANK[next.meta.source] >= RANK[cur.meta.source] ? next : cur;    // 같은 출처면 최신
}
export function convertRatio(ratio: number, ref: ReferenceMeasure, step: number): number {
  return Math.round((ratio * ref.valueCm) / step) * step;                // 실제 cm, 템플릿 step 반올림
}
```

**핵심 스니펫: 짧은 간격 하한 (DR-22, 15-8)**

```ts
export const paperGapMm = (realCm: number, den: ScaleDen | 20) => Math.max((realCm * 10) / den, MIN_GAP_MM /* 0.6 [설정값] */);
// 하한이 적용되면(realCm*10/den < MIN_GAP_MM) 콜아웃에 실제값 "{realCm} cm"를 붙이고 minGapApplied에 경로 id 기록
```
