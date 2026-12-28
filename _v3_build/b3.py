from b_common import *
def apply(d):
    d.rep("export type ParamKind = 'length' | 'count' | 'angle' | 'choice' | 'toggle' | 'ratio';\n// count: 정수(step 1, unit 'ea'; 예 button_count, cuff_pleat_count). toggle: default true/false, 식에서는 1/0. angle: unit 'deg'",
          "export type ParamKind = 'length' | 'count' | 'angle' | 'choice' | 'multichoice' | 'toggle' | 'ratio';\n// count: 정수(step 1, unit 'ea'; 예 button_count, cuff_pleat_count). toggle: default true/false, 식에서는 1/0. angle: unit 'deg'\n// multichoice(v3): default string[], 식에서는 has(key,'value') 또는 count(key) (예: bartack_points)")
    d.rep("  visibleIf?: string;             // 식: 'pocket_enabled == 1'\n}\n\nexport interface GarmentTemplate {",
          "  visibleIf?: string;             // 식: 'pocket_enabled == 1'\n"
          "  // v3 (템플릿 1.2.0)\n"
          "  minExpr?: Expr; maxExpr?: Expr;   // 다른 값에 따라 바뀌는 범위. 위반 = IN_<key> error\n"
          "  softRange?: { min: number; max: number; severity: 'warning'; source: string };  // 출처 있는 참고 범위. 벗어나도 그림, 경고만 (RANGE_<key>)\n"
          "  rangeStatus?: 'sourced' | 'unverified';   // unverified = [확인 필요]\n"
          "  basis?: { status: 'sourced' | 'template_existing' | 'convention' | 'seed_unverified'; note: { ko: string; en?: string }; url?: string };\n"
          "  imageReadable?: 'shape' | 'ratio' | 'none';   // v3 이미지 우선(17장): shape = 선택지·개수·각도 판독, ratio = 기준 치수 대비 비율 환산, none = 기본값만\n"
          "}\n\nexport interface GarmentTemplate {")
    d.rep("  category: 'shirt' | 'tshirt' | string;", "  category: 'shirt' | 'tshirt' | string;   // v3: 'pants' | 'skirt' | 'dress' | 'jacket' | 'coat' … (T33~T36)\n  group?: GarmentGroup;           // v3: 'top' | 'bottom' | 'dress' | 'outer' (13-3)")
    d.rep("  constraints: ConstraintDef[];               // 정합성 경고\n}",
          "  constraints: ConstraintDef[];               // 정합성 경고\n"
          "  settings?: Record<string, number>;          // v3 [설정값] 시드: bh_extra_cm 0.3, bh_inner_cm 0.2, collar_neck_tol_cm 1.0. org_settings 우선\n"
          "  detailSpecs?: DetailSpecDef[];               // v3 DR-28\n"
          "  details?: DetailDef[];                       // v3 DR-25, DR-29 (필수 디테일 확대 뷰)\n}")
    d.rep("                     | 'guide';                // guide: 화면 편집·오프셋 기준, 출력 안 함 (15-1)",
          "                     | 'guide'                 // guide: 화면 편집·오프셋·크롭 기준, 출력 안 함 (15-1, DR-15)\n                     | 'annotation';           // v3: 출력함. 0.15 mm 실선. 주름 방향 화살표·치수 보조선 (DR-30)")
    d.rep("    trimTo?: string[];            // 자를 대상 경로 id 목록, 기본 ['silhouette']\n  };",
          "    trimTo?: string[];            // 자를 대상 경로 id 목록, 기본 ['silhouette']. 양 끝 2 cm 연장 후 가장 가까운 교점에서 자름.\n"
          "                                  // 끝 근처(1 샘플 이내)에 교점이 없으면 원래 끝점. 끝이 CF/CB(|x|<0.35)이면 x=0 선도 자르는 대상\n"
          "    trimMode?: 'ends' | 'fromStart';   // v3: fromStart = 시작점부터 첫 교점까지 (뒷목 안쪽 립·테이프)\n  };\n"
          "  mirrorIf?: Expr;                // v3: 참이면 x 반전 복사본도 (예 pocket_side == 'both'). mirror보다 우선\n"
          "  dimLabel?: Expr; arrows?: 'both' | 'end';   // v3 annotation 전용: 치수 글자·화살촉")
    d.sect("export interface ClosureDef {\n  type: 'button' | 'snap' | 'zipper' | 'hook';", "export interface CalloutDef {", frag('13_closure.md'))
    d.rep("export interface CalloutDef { id: string; target: string; text: { ko: string; en: string }; star?: boolean }\n", frag('13_types.md'))
    d.rep("export interface SolvedClosure { type: ClosureDef['type']; items: { x: Cm; y: Cm; r?: Cm; angleDeg?: number }[] }",
          "export interface SolvedClosure {\n  id?: string; type: ClosureDef['type'];\n  items: { kind: 'button' | 'bartack'; x: Cm; y: Cm; r?: Cm; hidden?: boolean;\n           hole?: [Pt, Pt];                 // 단추구멍 선분\n           dir?: Pt; lenCm?: Cm }[];        // 바택\n}")
    d.rep("// const LineType = z.enum(['outline','seam','topstitch','fold','hidden','center','gather','dart','pleat','guide']);",
          "// const LineType = z.enum(['outline','seam','topstitch','fold','hidden','center','gather','dart','pleat','guide','annotation']);\n// v3: 1.2.0 필드(mirrorIf, trimMode, dimLabel, arrows, softRange, minExpr, basis, settings, detailSpecs, details, ClosureDef 확장)를 모두 받아야 한다.\n//     .strict() 때문에 빠지면 1.2.0 템플릿이 TEMPLATE_INVALID가 된다 (T07 수용 조건).")
    d.rep("  status: FieldStatus; source: ValueSource; confidence?: Confidence;\n  ownerId?: string; dueDate?: string;           // 보류·공장제안이면 필수",
          "  status: FieldStatus; source: ValueSource; confidence?: Confidence;\n  ownerId?: string; dueDate?: string;           // 보류·공장제안이면 필수 (template_default 예시값의 담당·마감 의무는 D05)")
    d.rep("  spi?: number; stitchesPerCm?: number; seamAllowanceCm?: number; topstitch?: { widthCm: number; rows: number };\n  thread?: string; needle?: string; machineExample?: string; notes?: I18nText; sop?: I18nText /* 자동 */ }",
          "  spi?: number; stitchesPerCm?: number; seamAllowanceCm?: number; topstitch?: { widthCm: number; rows: number };\n  thread?: string; needle?: string; machineExample?: string; notes?: I18nText; sop?: I18nText /* 자동 */\n"
          "  threadSpec?: { useArea: string[]; type: string; tex?: number; ticket?: string; colourMode: string; colourCode?: string };   // v3 F08-06\n"
          "  topstitchKind?: 'single' | 'double' | 'edge_plus_quarter' | 'triple';                                               // v3 F08-05\n"
          "  bartack?: { positions: string[]; lengthCm: number; stitchType?: number; stitches?: number } }                       // v3 F08-02 하위")
    d.rep("export interface Violation { ruleId: string; fieldPath: string; severity: Severity;\n  messageKo: string; messageEn: string; sourceUrl?: string }\n```",
          "export interface Violation { ruleId: string; fieldPath: string; severity: Severity;\n  messageKo: string; messageEn: string; sourceUrl?: string }\n" + frag('13_3add.md') + "```\n")
    d.after("  en text not null, ja text, iso_ref text, definition jsonb, data_type text\n);\n", frag('14_0008_0009.md'))
    d.rep("아래 SQL은 `supabase/migrations/0006_rls_policies.sql`, `0007_functions_triggers.sql`에 그대로 넣는다 (작업 사본: `_v2/sql/`). 14-2 DDL 뒤에 실행한다. 요약:",
          "아래 SQL은 `supabase/migrations/0006_rls_policies.sql`, `0007_functions_triggers.sql`에 그대로 넣는다 (작업 사본: `_v2/sql/`). 14-2 DDL(0001~0005) 뒤에 실행하고, v3의 `0008_details.sql`·`0009_fit_imagefirst.sql`은 0007 뒤에 실행한다(0009에 새 표 2개의 RLS 포함). 요약:")
