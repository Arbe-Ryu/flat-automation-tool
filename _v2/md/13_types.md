## 13. TypeScript 타입

### 13-1. 공통

```ts
export type Locale = 'ko' | 'en';
export type DocLocale = 'ko' | 'en' | 'ko+en';
export type I18nText = { ko?: string; en?: string };          // 자유 텍스트는 언어별 저장
export type FieldStatus = 'confirmed' | 'factory_proposal' | 'on_hold' | 'not_applicable';
// UI 라벨: 확정 / 공장제안 / 보류 / 해당없음  ·  Confirmed / Factory proposal / On hold / N/A
export type ValueSource = 'user' | 'ai' | 'template_default' | 'computed' | 'vendor';
export type Confidence = 'high' | 'medium' | 'low';
export type VersionStatus = 'DRAFT' | 'IN_REVIEW' | 'ACTIVE_APPROVED' | 'SUPERSEDED' | 'ARCHIVED';
export type Rag = 'green' | 'amber' | 'red' | 'grey';
export type Severity = 'error' | 'warning' | 'info';
export type Cm = number;   // 실제 치수 cm. 지면 mm는 PaperMm
export type PaperMm = number;
```

### 13-2. 의류 파라미터 모델 (도식 엔진 입력)

```ts
export type ParamKind = 'length' | 'count' | 'angle' | 'choice' | 'toggle' | 'ratio';

export interface ParamDef {
  key: string;                    // 'body_length'
  kind: ParamKind;
  label: { ko: string; en: string };
  help?: { ko: string; en: string };
  unit?: 'cm' | 'deg' | 'ea' | '%';
  default: number | string | boolean;   // 예시 기본값 (기준 사이즈)
  min?: number; max?: number; step?: number;   // 입력 허용 범위 (실제 cm)
  options?: { value: string; label: { ko: string; en: string } }[];  // choice
  group: string;                  // 'body' | 'shoulder' | 'sleeve' | ...
  order: number;                  // 그룹 내 순서 → 행 번호
  pomCode?: string;               // 'A' (POM 문자), 측정선 연결
  calloutId?: string;             // 'F03'
  required: boolean;
  visibleIf?: string;             // 식: 'pocket_enabled == 1'
}

export interface GarmentTemplate {
  id: string;                     // 'shirt_basic'
  version: string;                // '1.0.0' (템플릿 자체 버전)
  category: 'shirt' | 'tshirt' | string;
  label: { ko: string; en: string };
  units: 'cm';
  params: ParamDef[];
  derived: Record<string, string>;            // 'half_chest': 'chest_half / 2'
  points: Record<string, { x: string; y: string }>;  // 식 (오른쪽 반쪽, x ≥ 0)
  views: TemplateView[];
  poms: PomDef[];
  constraints: ConstraintDef[];               // 정합성 경고
}

export interface TemplateView {
  view: 'front' | 'back' | 'detail';
  mirror: 'x' | 'none';                       // x: 오른쪽 반쪽을 CF/CB 기준으로 대칭
  paths: PathDef[];
  closures?: ClosureDef[];
  callouts?: CalloutDef[];
}

export type LineType = 'outline' | 'seam' | 'topstitch' | 'fold' | 'hidden' | 'center' | 'gather' | 'dart' | 'pleat';
export type Seg =
  | ['M', string]                 // 점 이름
  | ['L', string]
  | ['C', string, string, string] // cp1, cp2, 끝점 (점 이름 또는 식 'P(HPS)+V(0,drop*0.55)')
  | ['Z'];
export interface PathDef {
  id: string;                     // 'front_body_outline'
  layer: LineType;
  segs: Seg[];
  closed?: boolean;
  fill?: 'white' | 'none';        // DR-04: 흰색 또는 없음만
  mirror?: boolean;               // 뷰 설정 덮어쓰기
  offsetOf?: { pathId: string; distanceCm: string; side: 'in' | 'out' }; // 상침선
  seamId?: string;
  pairWith?: string;              // 맞붙는 봉제선 (FR-10)
  visibleIf?: string;
}
export interface ClosureDef {
  type: 'button' | 'snap' | 'zipper' | 'hook';
  on: 'CF' | 'CB' | string;       // 경로 id
  count?: string; first?: string; last?: string;   // 식
  diameterCm?: string;
  buttonhole?: { orientation: 'vertical' | 'horizontal'; side: 'right' | 'left' };
  zipper?: { start: string; end: string; sliderAt: 'top' | 'bottom'; pull: 'down' | 'up' };
}
export interface CalloutDef { id: string; target: string; text: { ko: string; en: string }; star?: boolean }
export interface PomDef {
  code: string;                   // 'A'
  label: { ko: string; en: string };
  howToMeasure: { ko: string; en: string };
  measure: { type: 'straight'; from: string; to: string; axis?: 'x' | 'y' }
         | { type: 'path'; pathId: string; from?: string; to?: string }
         | { type: 'param'; param: string; factor?: number };   // 예: 가슴 ½ → 'chest_half'
  view: 'front' | 'back';
  toleranceCm?: number;           // 기본 허용오차 (설정 표가 우선)
}
export interface ConstraintDef { id: string; expr: string; severity: Severity; message: { ko: string; en: string } }

export type ParamValues = Record<string, number | string | boolean>;

export interface Geometry {                    // solve() 출력, 전부 cm
  points: Record<string, { x: Cm; y: Cm }>;
  views: { view: 'front' | 'back' | 'detail'; paths: SolvedPath[]; bbox: BBox; closures: SolvedClosure[] }[];
  poms: { code: string; valueCm: Cm; line: [Pt, Pt] | Pt[] }[];
  violations: { id: string; severity: Severity; message: { ko: string; en: string } }[];
}
export type Pt = { x: Cm; y: Cm };
export interface BBox { minX: Cm; minY: Cm; maxX: Cm; maxY: Cm }
export interface SolvedPath { id: string; layer: LineType; d: string /* cm 단위 SVG path */; lengthCm: Cm; fill: 'white' | 'none' }
export interface SolvedClosure { type: ClosureDef['type']; items: { x: Cm; y: Cm; r?: Cm; angleDeg?: number }[] }
```

### 13-3. 작업지시서 도메인 (요약)

```ts
export interface FieldValue {
  versionId: string; fieldKey: string;          // 'bom.main_fabric'
  value: unknown;                               // 필드 타입별 (6장)
  text?: I18nText;
  status: FieldStatus; source: ValueSource; confidence?: Confidence;
  ownerId?: string; dueDate?: string;           // 보류·공장제안이면 필수
  naReason?: string;                            // 해당없음이면 필수
}
export interface Pom { id: string; code: string; label: I18nText; baseValueCm: Cm; tolPlusCm: Cm; tolMinusCm: Cm;
  gradeRules: Record<string, Cm>;               // 사이즈 → Δ
  linkedParam?: string; status: FieldStatus; source: ValueSource }
export interface FiberComponent { genericName: string /* glossary 키: 'cotton' */; percent: number /* 소수 2자리 */;
  trademark?: string; functionalSignificance?: { flag: boolean; reason?: string } }
export interface BomItem { id: string; kind: 'fabric' | 'trim' | 'label' | 'packaging'; name: I18nText; supplier?: string;
  color?: string; placement: string[]; // 콜아웃 ID
  fabric?: { composition: FiberComponent[]; gsm?: number; cuttableWidthCm?: number; yarnCount?: string; construction?: string };
  consumption?: { net: number; gross: number; unit: 'm' | 'yd' | 'ea' | 'kg' }; status: FieldStatus }
export interface SeamSpec { id: string; location: string /* 콜아웃 ID */; isoSeamClass?: number /* 1–8 */;
  isoSeamCode?: string /* 5자리: 클래스 1 + 재료 배치 2 + 바늘 위치 2, 예 '1.01.01' */; isoStitchType?: number /* 301, 401, 504 … */;
  spi?: number; stitchesPerCm?: number; seamAllowanceCm?: number; topstitch?: { widthCm: number; rows: number };
  thread?: string; needle?: string; machineExample?: string; notes?: I18nText; sop?: I18nText /* 자동 */ }
export interface Violation { ruleId: string; fieldPath: string; severity: Severity;
  messageKo: string; messageEn: string; sourceUrl?: string }
```
