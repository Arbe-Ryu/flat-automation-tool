export interface CalloutDef {
  id: string;
  target: string;      // 같은 뷰의 PathDef.id | ClosureDef.id | 'spec:DSxx' (경로 없는 사양: 라벨·여유 단추)
  text: { ko: string; en: string };   // 자리표시 {param} = 값(cm 숫자), {opt:param} = 선택지 라벨. 숫자 직접 쓰기 금지 (DR-28)
  star?: boolean;
  visibleIf?: Expr;
}
// PomDef 추가: measure에 { type: 'expr'; expr: Expr } (예: 목둘레 봉제선), visibleIf?: Expr
// ConstraintDef 추가: visibleIf?: Expr (해당 옵션일 때만 검사)

// v3 추가: DetailSpecDef (DR-28) — 디자인 디테일 1개 = 1행, 콜아웃과 1:1, 수치는 params 참조만
export interface DetailSpecDef {
  id: string;                 // 'DS01'
  calloutId: string;          // 'F01' (1:1)
  type: 'collar' | 'band' | 'placket' | 'buttonhole' | 'button' | 'pocket' | 'flap' | 'cuff' | 'sleeve_placket' | 'pleat' | 'yoke'
      | 'dart' | 'vent' | 'loop' | 'bartack' | 'label' | 'artwork' | 'neck_trim' | 'hem' | 'topstitch' | 'spare_button';
  view: 'front' | 'back';
  variant?: Expr;             // 표에 보일 선택값. 예: 'collar_type'
  params: string[];           // 참조 파라미터 키 (값 복사 금지)
  size?: { lengthCm?: Expr; widthCm?: Expr; heightCm?: Expr };
  position?: { ref: 'HPS' | 'CF' | 'CB' | 'SP' | string; dxCm?: Expr; dyCm?: Expr };
  anchor?: Expr;              // spec: 콜아웃 지시선 끝점 (경로가 없을 때)
  seamRequired: boolean; bomRequired: boolean;
  grain: null | 'straight' | 'cross' | 'bias';   // flats.grain_map과 같은 값
  status: 'template_default' | 'user_set' | 'factory_proposal' | 'confirmed';
  source: 'template_default' | 'user' | 'factory';
  visibleIf?: Expr;
}

// v3 추가: DetailDef (DR-25·29, 기획 수정안 B-12 + 패치 2개 필드)
export type ScaleDen = 10 | 5 | 2 | 1;           // 1:분모. P1 본 도식 = 10, MAIN = 20(출력 전용, DetailDef에는 안 씀)
export interface DetailDef {
  id: string;                                     // 'D01' (FR-12 D + 2자리)
  label: { ko: string; en: string };
  sourceView: 'front' | 'back';
  crop:                                            // 본 도식 geometry에서 자를 영역
    | { kind: 'paths'; pathIds: string[]; closures?: boolean; closureIds?: string[]; half?: 'right' | 'both'; marginCm: Expr }
    | { kind: 'rect'; x0: Expr; y0: Expr; x1: Expr; y1: Expr; closureIds?: string[]; half?: 'right' | 'both' };
  scale: 'auto' | ScaleDen;                       // auto = 15-8 선택 규칙. 1.2.0 템플릿은 2(아트워크 5)
  marker: 'circle' | 'rect';                      // 본 도식 위 표시 모양 (1.2.0: 파선 사각)
  realValueParams: string[];                      // 글자로 적을 실제값 (예: 'edge_stitch')
  required: boolean;                              // DR-25 대상
  visibleIf?: Expr;                               // 예: 'pocket_enabled == 1'
}
// 13-2 TemplateView.view의 'detail'은 쓰지 않는다. 디테일은 GarmentTemplate.details로만 정의한다 (중복 정의 방지).
// Geometry에 추가: details: { id: string; scaleDen: ScaleDen; cropBox: BBox; paths: SolvedPath[]; closures: SolvedClosure[]; minGapApplied: string[] }[];
// 식 함수 추가 (15-4 화이트리스트): has(list, 'v'), count(list), norm(V), lerp(A, B, t). 문자 '!'는 not (단 '!=' 유지)
