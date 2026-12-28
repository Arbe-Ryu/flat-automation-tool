import json,re
F='/workspace/flat-tool/PRD_도식화자동화툴_v2.md'
md=open(F).read()
def rep(old,new,count=1):
    global md
    assert md.count(old)>=1, ('NOT FOUND',old[:80])
    md=md.replace(old,new,count)

# --- 0. v2.1 patch notice ---
rep("# 1부. 제품 정의\n","""### v2.1 패치 (2026-10-28, 검증 리포트 반영)
| # | 변경 | 위치 |
|---|---|---|
| 1 | 템플릿 JSON 스키마를 기준으로 13-2 타입 확장 (`joinMirror`, `trimTo`, `guide`, `side: left/right`, 여밈 식) + zod 조각 | 13-2 |
| 2 | 모든 POM 문자에 측정 정의, 대칭점 표기 `X'` 문법 추가 | 13-2, 15-4, 부록 D |
| 3 | 교점 없음(xAtY/yAtX) = 예외가 아닌 제약 오류 `GEOM_NO_INTERSECTION`, 요크·앞 요크 위치 제약 | 15-5, 부록 D |
| 4 | field_definitions 시드를 DDL 형식(영문 코드값, `{ko,en}` 라벨)으로, 예시 키 `bom.main_fabric` → 실제 키 | 6, 13-3, 14-2, 21-3 |
| 5 | 14-3에 전 표 RLS 정책 SQL과 `block_approved_edit`·`audit_row_change`·`approve_version` 본문 (로컬 PostgreSQL 17에서 30/30 검증) | 14-3 |
| 6 | 셔츠 도식 형태 재작성: 소매 테이퍼(역테이퍼 금지), 뒷목·칼라 높이, 뒤 요크 기준점(CB 목 봉제선), 앞 요크선. 티셔츠 같은 기준 점검 | 15-7, 16-2 DR-13·DR-26·DR-27, 부록 D |

# 1부. 제품 정의
""")

# --- 6장 seed format ---
rep("합계 103개. 시드 데이터는 `supabase/seed/field_definitions.json`으로 그대로 생성한다 (T05).",
"합계 103개. 시드 데이터는 `supabase/seed/field_definitions.json`으로 그대로 생성한다 (T05). 시드 행 형식은 14-2 DDL과 같다: `{org_id:null, field_key, legacy_id:'F01-01', step:1, label:{ko,en}, data_type, required:'required'|'conditional'|'optional', default_status:'confirmed'|'factory_proposal'|'on_hold'|'not_applicable', author_role, validation, include_in_export, sort_order, note}`. 표의 한국어 값(필수/조건부/선택, 확정/공장제안/보류/해당없음)은 화면 라벨이며 DB에는 영문 코드로 저장한다.")

# --- example keys ---
rep("versionId: string; fieldKey: string;          // 'bom.main_fabric'","versionId: string; fieldKey: string;          // 'bom.description_and_ref' (6장 키)")
rep("field_key text not null,                         -- 'bom.main_fabric'","field_key text not null,                         -- 'brief.brand' (6장 키)")
rep("'field:bom.main_fabric'","'field:bom.description_and_ref'")
rep("`fields.bom.main_fabric`","`fields.bom.description_and_ref`")
# --- 14-2 field_definitions ---
rep("""  include_in_export boolean not null default true,
  sort_order int not null,
  unique (org_id, field_key)
);""","""  include_in_export boolean not null default true,
  sort_order int not null,
  note jsonb,                                      -- {ko,en} 작성 메모 (시드 note)
  unique nulls not distinct (org_id, field_key)    -- 표준(org_id null) 키도 중복 금지 (PG15+, Supabase 기본)
);""")

# --- 13-2 types ---
a=md.index("export type LineType = 'outline'"); b=md.index("export interface CalloutDef")
md=md[:a]+"""// v2.1: 기준(Source of truth) = 템플릿 JSON 스키마 `packages/flat-engine/src/schema.ts`(zod, 아래 조각).
// 이 TS 타입은 z.infer 로 만든다. 부록 D JSON과 타입이 어긋나면 스키마 테스트가 실패해야 한다.
export type LineType = 'outline' | 'seam' | 'topstitch' | 'fold' | 'hidden' | 'center' | 'gather' | 'dart' | 'pleat'
                     | 'guide';                // guide: 화면 편집·오프셋 기준, 출력 안 함 (15-1)
export type Expr = string;                      // 15-4 식. 점 이름, 대칭점 'X\\'', 'P(A)+V(1,2)' 허용
export type Seg =
  | ['M', Expr]                 // 점 이름 또는 vec2 식
  | ['L', Expr]
  | ['C', Expr, Expr, Expr]     // cp1, cp2, 끝점 (점 이름 또는 식 'P(HPS)+V(0,drop*0.55)')
  | ['Z'];
export interface PathDef {
  id: string;                     // 'front_body_outline' (뷰 안에서 유일, 뷰 간 같은 id 허용)
  layer: LineType;
  segs?: Seg[];                   // offsetOf 가 없으면 필수
  closed?: boolean;
  fill?: 'white' | 'none';        // DR-04: 흰색 또는 없음만
  mirror?: boolean;               // 뷰 설정(mirror:'x') 덮어쓰기. false = 한쪽만 (포켓 등)
  joinMirror?: boolean;           // 오른쪽 반쪽 + 반전 왼쪽을 이어 닫힌 외곽선 하나로 (시작·끝 |x|<0.01, DR-08)
  offsetOf?: {                    // 상침·립 봉제선 (15-5 ④)
    pathId: string;
    distanceCm: Expr;
    side: 'left' | 'right';       // 기준 경로 진행 방향 기준 왼쪽/오른쪽 (y 아래 좌표계)
    trimTo?: string[];            // 자를 대상 경로 id 목록, 기본 ['silhouette']
  };
  seamId?: string;
  pairWith?: string;              // 맞붙는 봉제선 'back.armhole_seam' (FR-10)
  visibleIf?: Expr;
}
export interface ClosureDef {
  type: 'button' | 'snap' | 'zipper' | 'hook';
  on: 'CF' | 'CB' | string;       // 경로 id
  count?: Expr; first?: Expr; last?: Expr;
  diameterCm?: Expr;
  buttonhole?: { orientation: Expr /* 'vertical'|'horizontal' 로 평가되는 식. 예: 'buttonhole_orientation' 파라미터 키 */;
                 side: 'right' | 'left' };
  zipper?: { start: Expr; end: Expr; sliderAt: 'top' | 'bottom'; pull: 'down' | 'up' };
}
"""+md[b:]
rep("""         | { type: 'param'; param: string; factor?: number };   // 예: 가슴 ½ → 'chest_half'""",
"""         | { type: 'param'; param: string; factor?: number };   // 예: 가슴 ½ → 'chest_half'
  // from/to 는 점 이름, 대칭점 "UA'"(= (-UA.x, UA.y)), 또는 vec2 식. 템플릿의 모든 ParamDef.pomCode 는 PomDef 1개와 짝이 맞아야 한다 (로드 검사)""")
rep("""export interface Geometry {                    // solve() 출력, 전부 cm""","""// zod 스키마 조각 (packages/flat-engine/src/schema.ts) — 부록 D JSON 로드 시 parse, 실패 = TEMPLATE_INVALID
// import { z } from 'zod';
// const Expr = z.string().min(1);
// const Seg = z.union([z.tuple([z.literal('M'), Expr]), z.tuple([z.literal('L'), Expr]),
//                      z.tuple([z.literal('C'), Expr, Expr, Expr]), z.tuple([z.literal('Z')])]);
// const LineType = z.enum(['outline','seam','topstitch','fold','hidden','center','gather','dart','pleat','guide']);
// export const PathDefZ = z.object({ id: z.string(), layer: LineType, segs: z.array(Seg).optional(), closed: z.boolean().optional(),
//   fill: z.enum(['white','none']).optional(), mirror: z.boolean().optional(), joinMirror: z.boolean().optional(),
//   offsetOf: z.object({ pathId: z.string(), distanceCm: Expr, side: z.enum(['left','right']), trimTo: z.array(z.string()).optional() }).optional(),
//   seamId: z.string().optional(), pairWith: z.string().optional(), visibleIf: Expr.optional() })
//   .strict().refine(p => p.segs || p.offsetOf, 'segs or offsetOf required');
// export const PomDefZ = z.object({ code: z.string().regex(/^[A-Z]{1,2}$/), label: I18nZ, howToMeasure: I18nZ, view: z.enum(['front','back']),
//   toleranceCm: z.number().min(0).max(5).optional(), measure: z.discriminatedUnion('type', [
//     z.object({ type: z.literal('straight'), from: Expr, to: Expr, axis: z.enum(['x','y']).optional() }),
//     z.object({ type: z.literal('path'), pathId: z.string(), from: Expr.optional(), to: Expr.optional() }),
//     z.object({ type: z.literal('param'), param: z.string(), factor: z.number().optional() }) ]) }).strict();
// export const TemplateZ = z.object({ id, version, category, label, units: z.literal('cm'), params: z.array(ParamDefZ),
//   derived: z.record(Expr), points: z.record(z.object({ x: Expr, y: Expr })), views: z.array(TemplateViewZ),
//   poms: z.array(PomDefZ), constraints: z.array(ConstraintDefZ) }).strict()
//   .superRefine((t, ctx) => { /* ① front·back 뷰 존재(DR-05) ② pomCode ↔ poms.code 1:1 ③ 모든 식 이름 해석 가능 ④ 순환 없음 */ });

export interface Geometry {                    // solve() 출력, 전부 cm""")
rep("""  violations: { id: string; severity: Severity; message: { ko: string; en: string } }[];
}""","""  violations: { id: string; severity: Severity; message: { ko: string; en: string } }[];  // 제약 + GEOM_NO_INTERSECTION (15-5)
}""")

# --- 15-4 grammar ---
rep("""atom     := NUMBER | STRING('...') | IDENT | IDENT '.' ('x'|'y') | call | '(' expr ')'""",
"""atom     := NUMBER | STRING('...') | IDENT | PT_MIRROR | (IDENT|PT_MIRROR) '.' ('x'|'y') | call | '(' expr ')'
PT_MIRROR:= 점이름 "'"          // 대칭점: UA' = (−UA.x, UA.y). 점 이름에만 허용, 파라미터·파생값에는 오류""")
rep("""FUNC     := sin cos tan atan2 (도 단위) | sqrt abs min max clamp round | if(cond,a,b)""",
"""FUNC     := sin cos tan (인자 도) | atan2(y,x) (결과 도) | sqrt abs min max clamp round | if(cond,a,b)""")
rep("""- choice 파라미터는 문자열 비교(`hem_shape == 'curved'`), toggle은 1/0.""","""- choice 파라미터는 문자열 비교(`hem_shape == 'curved'`), toggle은 1/0.
- 대칭점 `X'`는 POM `from/to`, 경로 세그먼트, 식 어디서나 쓸 수 있다. 토크나이저는 `'`가 대문자로 시작하는 점 이름 바로 뒤에 붙으면 PT_MIRROR, 그 밖의 `'`는 문자열 시작으로 읽는다.""")

# --- 15-5 ---
rep("""6. 유효하지 않은 입력(빈칸, 범위 밖, 숫자 아님)은 상태에 저장하되 풀이에는 마지막 유효값을 쓴다. 캔버스는 마지막 정상 도식을 유지하고 빨간 띠로 알린다.""",
"""6. 유효하지 않은 입력(빈칸, 범위 밖, 숫자 아님)은 상태에 저장하되 풀이에는 마지막 유효값을 쓴다. 캔버스는 마지막 정상 도식을 유지하고 빨간 띠로 알린다.
7. **교점 실패는 예외가 아니다.** `xAtY`/`yAtX`가 교점을 못 찾으면 풀이를 멈추지 않고 경로의 가까운 끝점 좌표로 대체한 뒤 `Geometry.violations`에 `{id:'GEOM_NO_INTERSECTION', severity:'error', message:{ko:"xAtY('armhole_seam', 3.20): 교점 없음", en:…}}`를 넣는다. error이므로 STEP 04는 빨강, 생성 버튼은 INVALID와 같게 처리한다. 교점이 생길 범위는 템플릿 제약으로 미리 알린다 (예: 셔츠 C6 `yoke_y > SP.y + 1 && yoke_y < UA.y`, C9 앞 요크). 퍼즈 기준 "예외 0"은 이 규칙을 전제로 한다.""")

# --- 15-2 bbox ---
a=md.index("**용지 배치 엔진 (22-3과 공용).**"); b=md.index("\n",a)
md=md[:a]+"""**용지 배치 엔진 (22-3과 공용).** 뷰별 경계 상자(cm) × 2 = 지면 mm. v2.1 셔츠 예시 기본값(Techpackz Oxford M 값, 소매 각도 45°)은 소매 포함 가로 137.5 cm, 세로 79.0 cm → 지면 275 × 158 mm (v2.0 값 87 × 75 cm는 소매가 거꾸로 넓어지는 잘못된 형상에서 나온 값). 티셔츠는 88.1 × 72.0 cm → 176 × 144 mm. 앞·뒤를 나란히 놓으면 셔츠는 A3 가로에도 안 들어간다 → 아래 순서 4번(분할 출력 / 1:10)에 걸린다. 1:10이어도 셔츠 앞·뒤 나란히는 뷰 간격을 빼고도 275 mm라 A4 가로 도식 영역 277 mm에 간격 2 mm만 남는다. **[결정 필요: Q1 — 축척·용지(별도 수정안 `PRD_v2.1_수정안_A4_1to10.md`)를 이 경계 상자로 다시 계산]**. 아래 순서로 첫 번째 맞는 배치를 고른다 (설정값):"""+md[b:]

# restore opening (PRD DR-06 references it)
rep("""  visibleIf?: Expr;
}""","""  visibleIf?: Expr;
  opening?: boolean;              // 열린 끝 태그 (DR-06 직선 검사)
}""")
rep(", visibleIf: Expr.optional() })",", visibleIf: Expr.optional(), opening: z.boolean().optional() })")

# --- 15-7 ---
a=md.index("### 15-7. 템플릿 예시"); b=md.index("## 16. 도식 규칙")
md=md[:a]+"""### 15-7. 템플릿 예시 (발췌, 전문은 부록 D)
값은 모두 **예시 기본값**이다. 제품 요구 치수가 아니며 사용자가 고친다. v2.1 셔츠 기본값은 공개 테크팩 예시(Techpackz Classic Oxford Shirt, size M)의 POM 값을 옮겼다 (출처 부록 C-2). 출처가 없는 값(어깨 처짐 4.5, 칼라 각도, 단추 위치 등)은 형상 확인용 가상값이다.

v2.0 도식의 형태 오류와 고친 방법:

| 문제 (v2.0) | 원인 | v2.1 수정 | 근거 |
|---|---|---|---|
| 소매가 커프스 쪽으로 넓어짐 | 소매 각도 20°에서 겨드랑 쪽 도식 폭이 커프스 폭보다 좁음 (소매 안쪽선이 UA가 아닌 커프스 안쪽점으로만 결정) | 최소 각도 `a_min = arm_theta + asin(cuff_width / arm_len)`을 계산하고 `a = max(sleeve_angle, a_min)`. 소매 폭이 겨드랑→커프스로 줄어든다 (DR-26) | 표준 플랫·테크팩 예시 모두 소매가 커프스 쪽으로 좁아짐 (부록 C-2) |
| 뒷목선 위치 | 뒤 칼라 윗선이 HPS선 위 `−stand_height`에 고정, 뒷목 파임(back_neck_drop)과 무관 | 뒤 칼라 CB 윗점 `TOP_C.y = back_neck_drop − stand_height`, 뒤 칼라 아랫선 `back_top_y + collar_back_width`. 칼라 폭이 밴드를 덮어야 함(C3) | ATDC 셔츠 스펙: 뒤 칼라 높이 @CB 1¾", 밴드 1⅛" (부록 C-2) |
| 요크가 너무 짧음 | `yoke_depth`를 HPS선 기준 6 cm로 둬 진동선과 SP 아래 약 4.5 cm에서 만남. 앞 요크선 없음 | `yoke_depth` 기준을 **CB 목 봉제선**으로 바꾸고 기본 8.9 cm(3½"), `yoke_y = back_neck_drop + yoke_depth`. 앞판에 앞 요크선(어깨선에서 `front_yoke_depth` 3.2 cm 평행) 추가 | ATDC 3½" @CB, 앞 요크 1¼"; Orvis 측정법 #37·#38; Cesario 3~4.5" (부록 C-2) |
| 진동 깊이를 y값으로 직접 입력 | 측정 불가능한 내부값 | POM "진동 직선(Armhole straight)" `armhole_straight`(SP→UA 직선 거리)를 입력, `UA.y = SP.y + sqrt(armhole_straight² − arm_dx²)` | Techpackz 예시 POM "Armhole straight" |

셔츠 핵심 식 (v2.1):

| 점 | x | y | 의미 |
|---|---|---|---|
| HPS | neck_width/2 | 0 | 옆목점 |
| CFN | 0 | front_neck_drop | 앞목점 (CF 위) |
| SP | shoulder_width/2 | shoulder_drop | 어깨점 |
| UA | chest_half/2 | SP.y + arm_dy, `arm_dy = sqrt(armhole_straight² − arm_dx²)`, `arm_dx = chest_half/2 − shoulder_width/2` | 진동 밑점 |
| HEM_S | hem_half/2 | body_length − hem_curve_rise (라운드일 때) | 옆선 밑단 |
| CUFF_O | SP.x + sin(a)·(sleeve_length − cuff_height) | SP.y + cos(a)·(…) | 소매 바깥선 끝. `a = max(sleeve_angle, a_min)`, `a_min = atan2(arm_dx, arm_dy) + asin(cuff_width/arm_len)` (식에서는 atan2로 표현) |
| CUFF_I | CUFF_O.x − cos(a)·cuff_width | CUFF_O.y + sin(a)·cuff_width | 소매 안쪽선 끝 |
| CUFF_O2 / I2 | CUFF_O / I + (sin a, cos a)·cuff_height | | 커프스 끝 (직선, DR-06) |
| STAND_CF | 0 | front_neck_drop − stand_height | 칼라가 만나는 점 = CF (DR-09) |
| COL_PT | sin(collar_angle)·collar_point | STAND_CF.y + cos(collar_angle)·collar_point | 칼라 포인트 |
| TOP_C | 0 | back_neck_drop − stand_height | 뒤 칼라 CB 윗점 (뒷목 기준) |
| BCOL_BOT_C | 0 | TOP_C.y + collar_back_width | 뒤 칼라 CB 아랫점 |
| YOKE_C / YOKE_S | 0 / xAtY('armhole_seam', yoke_y) | yoke_y = back_neck_drop + yoke_depth | 뒤 요크선 (CB 목 봉제선 기준) |
| FY_N / FY_A | xAtY('neck_seam', front_yoke_depth) / xAtY('armhole_seam', SP.y + front_yoke_depth) | front_yoke_depth / SP.y + front_yoke_depth | 앞 요크선 (어깨선과 평행) |

- 앞목 곡선: `C cp1 = CFN + (neck_width/2 × 0.55, 0)`, `cp2 = HPS + (0, front_neck_drop × 0.55)` → CF에서 접선이 수평이라 대칭 결합 시 꺾임이 없다 (DR-08).
- 진동 곡선: `cp1 = SP + (−arm_scoop × 0.5, (UA.y − SP.y) × 0.5)`, `cp2 = UA + (−(UA.x − SP.x + arm_scoop) × 0.6, 0)`, `arm_scoop = clamp((chest_half/2 − shoulder_width/2) × 0.4, 0.5, 3)`.
- 단추: CF(x = 0) 위에 `first`부터 `last`까지 `count`개 등간격. 밴드 단추는 밴드 높이 가운데. 뒤 뷰 소매에 커프스 주름(`cuff_pleat_count`) 표시.
- 제약: C2 `CUFF_I.x > UA.x` (error), C3 `collar_back_width > stand_height` (warning), C6 `yoke_y > SP.y + 1 && yoke_y < UA.y` (error), C7 `armhole_straight > arm_dx + 1` (error), C8 `bicep_width > cuff_width` (warning), C9 앞 요크가 목둘레·진동선과 만남 (error), C10 `sleeve_angle >= a_min` (info: 각도 자동 상향 알림).
- 모든 POM 문자(A~T)에 `measure`가 있고, 엔진은 같은 식으로 도식에서 값을 다시 재서 입력값과 비교할 수 있다 (refsolver `poms()`).

티셔츠: 같은 골격(armhole_straight, a_min = atan2(arm_dx, arm_dy) + asin(sleeve_opening_half/arm_len))에 소매 각도 기본 60°, 넥 립 = 앞목 곡선을 `neck_rib`만큼 몸판 쪽으로 오프셋, 밑단·소매단 = 접어박기 폭과 커버스티치 간격 두 줄. 기본값은 Techpackz T-shirt 측정 가이드 M 값 (부록 C-2).

경계 상자(기본값): 셔츠 137.5 × 79.0 cm, 티셔츠 88.1 × 72.0 cm (15-2 배치 문제 참조).

**참조 구현으로 검증.** 위 템플릿 JSON을 파이썬 참조 풀이기(`_v2/refsolver.py`)로 그려 형상이 맞는지 확인했다 (아래 그림, 축소 표시). 두 번째 줄은 커프스 높이 6.5 → 4 cm, 칼라 포인트 7.5 → 5.5 cm, 포켓 끔으로 값만 바꾼 결과다. 템플릿별 무작위 값 100세트 퍼즈: 예외 0, NaN 0 (교점 실패는 15-5 ⑦대로 제약 오류로 보고). 최종 엔진은 TypeScript로 새로 쓴다 (T08~T12).

![참조 구현 출력 v2.1: 셔츠 기본값, 셔츠 값 수정, 티셔츠 기본값 (예시값)](PRD_v2.1_flat_proof.png)
"""+md[b:]

# --- 16 ---
rep("## 16. 도식 규칙 DR-01~DR-24 (도식화 팁 PDF 분석 → 개발 규칙)","## 16. 도식 규칙 DR-01~DR-27 (도식화 팁 PDF 분석 → 개발 규칙. DR-25는 `PRD_v2.1_수정안_A4_1to10.md`에서 예약)")
rep("│  ├─ src/rules/ (DR-01 … DR-24 검사기)","│  ├─ src/rules/ (DR-01 … DR-27 검사기)")
rep("| DR-13 | 어깨·진동 봉제선 위치 | 진동 봉제선은 정확히 SP에서 시작해 UA에서 끝난다. 드롭 숄더는 `shoulder_drop_extension`으로 SP를 바깥으로 옮기고 그 점에서 시작 |",
    "| DR-13 | 어깨·진동·요크 봉제선 위치 | 진동 봉제선은 정확히 SP에서 시작해 UA에서 끝난다. 드롭 숄더는 `shoulder_drop_extension`으로 SP를 바깥으로 옮기고 그 점에서 시작. 요크선(뒤·앞)은 양 끝이 진동 봉제선·목 봉제선 위에 있어야 한다 |")
i=md.index("| DR-24 | 배색 설명 뷰 분리"); j=md.index("\n",i)
md=md[:j+1]+"""| DR-26 | 소매 테이퍼 (역테이퍼 금지) | 소매 폭은 겨드랑(UA)에서 소매부리로 줄거나 같아야 한다. 도식 각도 `a = max(sleeve_angle, a_min)`, `a_min = atan2(arm_dx, arm_dy) + asin(소매부리 폭/arm_len)`. 자동 상향 시 info 알림 | 기본값·퍼즈 100세트에서 소매 안쪽선 UA→CUFF_I 구간의 소매 폭(바깥선까지 수직 거리)이 단조 비증가. 셔츠 bicep_width > cuff_width | 표준 셔츠·티셔츠 플랫 예시 (부록 C-2) |
| DR-27 | 요크·뒷목·칼라 위치 | 뒤 요크선은 CB 목 봉제선에서 `yoke_depth` 아래(`yoke_y = back_neck_drop + yoke_depth`), SP+1 cm ~ UA 사이에서 진동선과 만남. 뒤 칼라 CB 윗점 = `back_neck_drop − stand_height`, 칼라 폭이 밴드를 덮음 | C3·C6·C9 위반 시 각각 warning/error. 기본값에서 뒤 칼라 CB 윗점 y = −1.4, 요크 y = 10.4 cm | ATDC 셔츠 스펙, Orvis 측정법, Cesario (부록 C-2) |
"""+md[j+1:]
rep("4. 골든 SVG(기본값) + 무작위 값 100세트 퍼즈 테스트(풀이 예외 0, DR error 0 또는 제약 error로만 보고).",
    "4. 골든 SVG(기본값) + 무작위 값 100세트 퍼즈 테스트(풀이 예외 0, NaN 0. DR error와 교점 실패 `GEOM_NO_INTERSECTION`은 violations로만 보고).\n5. 모든 `pomCode`에 `PomDef.measure`가 있고, 교점 함수(xAtY/yAtX)를 쓰는 점마다 교점 존재를 보장하는 제약이 있다.")
rep("| 퍼즈 | Vitest + 시드 난수 | 템플릿별 범위 안 무작위 값 100세트 | 예외 0, NaN 0, DR error는 ",
    "| 퍼즈 | Vitest + 시드 난수 | 템플릿별 범위 안 무작위 값 100세트 | 예외 0, NaN 0, 교점 실패는 `GEOM_NO_INTERSECTION` violation, DR error는 ")
rep("커프스 높이 6 cm **When** 값을 4로","커프스 높이 6.5 cm **When** 값을 4로")

md=md.replace("(출처 부록 C-2)","(출처 부록 C S59~S68)").replace("(부록 C-2)","(부록 C S59~S68)")
assert "C-2" not in md[md.index("### 15-7"):md.index("## 17.")]
rep("| S58 | JSONLogic | https://jsonlogic.com/ |\n","""| S58 | JSONLogic | https://jsonlogic.com/ |
| S59 | Techpackz, Shirt Tech Pack example (도식 앞·뒤, POM 표) | https://techpackz.com/examples/shirt-tech-pack |
| S60 | Techpackz, Classic Oxford Shirt Tech Pack PDF (size M POM·공차: 셔츠 기본값 출처) | https://techpackz.com/samples/classic-oxford-shirt-tech-pack.pdf |
| S61 | Orvis, Methods of Measuring (Nov 2010) — #37 CB 요크(목 봉제선 기준), #38 앞 요크(HPS 기준) | https://cdn.orvis.com/files/OrvisMethodsOfMeasuringNov10.pdf |
| S62 | White Cotton, Shirt tech pack 자료 | https://www.whitecotton.pt/resources/tech-packs/shirt |
| S63 | ATDC Men's Shirt spec sheet (Scribd 게시본) — 뒤 요크 @CB 3½", 어깨 경사 2¼", 앞 어깨(forward shoulder) 1¼", 뒤 칼라 높이 @CB 1¾", 밴드 1⅛" | https://www.scribd.com/document/330627066/Mens-Shirt-spec-sheet |
| S64 | Cesario Shirts, Codex — 요크 깊이 어깨선 아래 3~4.5", 표준 3.5" | https://www.cesarioshirts.com/codex |
| S65 | Techpackz, T-shirt measurement spec guide (티셔츠 기본값 출처) | https://techpackz.com/guides/t-shirt-measurement-spec |
| S66 | Clothix3D, T-shirt tech pack | https://clothix3d.com/tech-pack/t-shirt/ |
| S67 | Collective Studio, T-shirt tech pack template | https://collectivestudioltd.com/resources/t-shirt-tech-pack-template |
| S68 | 플랫 도식 작도 튜토리얼 영상 (YouTube) | https://www.youtube.com/watch?v=9KwvS9HLg7w |
""")
rep("S41~S58은 v2에서 추가했다.","S41~S58은 v2에서, S59~S68은 v2.1 도식 형태 수정(2026-10-28)에서 추가했다.")

# --- 14-3 ---
a=md.index("### 14-3. RLS 규칙"); b=md.index("## 15. 도식 엔진과 축척")
old=md[a:b]; bullets=old[old.index("- 트리거 `audit_row_change()`"):].rstrip()
s6=open('/workspace/flat-tool/_v2/sql/0006_rls_policies.sql').read().rstrip()
s7=open('/workspace/flat-tool/_v2/sql/0007_functions_triggers.sql').read().rstrip()
md=md[:a]+"""### 14-3. RLS 규칙

아래 SQL은 `supabase/migrations/0006_rls_policies.sql`, `0007_functions_triggers.sql`에 그대로 넣는다 (작업 사본: `_v2/sql/`). 14-2 DDL 뒤에 실행한다. 요약:

- 헬퍼 `is_member(org)`, `has_role(org, roles[])`, `version_editable(v)` (security definer, search_path 고정).
- org 소유 표: select = 멤버, insert/update = owner·editor·approver, delete = owner (표별 예외는 SQL 주석).
- 버전 하위 표 9개: 쓰기 = 편집 권한 **그리고** 부모 버전 DRAFT. 트리거 `block_approved_edit()`가 service_role 쓰기까지 막는다.
- `style_versions`: DRAFT가 아닌 행은 상태 전이 함수만 바꾼다 (`block_version_edit`).
- 감사 로그: 사용자는 select만, 쓰기는 트리거 `audit_row_change()` → `audit_put()` (같은 사용자·같은 경로 60초 안 연속 변경은 한 줄로 합침).
- 표준/조직 혼합 표(org_id null = 표준): 표준 행은 모두 읽기, 쓰기는 자기 조직 행만. 전역 표(glossary 등)는 authenticated 읽기 전용.
- Storage: bucket `assets` 경로 첫 세그먼트 = org_id.
- `approve_version()`의 minor 번호 규칙(같은 major 안 최대 minor + 1)은 **DECISION(Q5)** 표시.

```sql
"""+s6+"\n```\n\n```sql\n"+s7+"""
```

"""+bullets+"""

**검증.** 로컬 PostgreSQL 17.5에 Supabase 흉내 스키마(`_v2/sql/0000_supabase_shim_TEST_ONLY.sql`: `auth.uid()`, anon/authenticated/service_role, `storage.objects`)를 깔고 0001~0007을 실행, `_v2/sql/test_rls.py` 30건(타 조직 읽기 차단, 역할별 쓰기, 승인 후 잠금, 감사 로그 합침, 승인 전이 등) 30/30 통과. 실제 Supabase 프로젝트에서는 T03/T04에서 다시 돌린다.

"""+md[b:]

# --- Appendix D ---
def fmt(t):
    out=["{"]
    keys=list(t.keys())
    for n,k in enumerate(keys):
        v=t[k]; comma="," if n<len(keys)-1 else ""
        if isinstance(v,list) and k!='views':
            out.append(' "%s":['%k)
            out+=["  "+json.dumps(x,ensure_ascii=False,separators=(',',':'))+("," if i<len(v)-1 else "") for i,x in enumerate(v)]
            out.append(" ]"+comma)
        elif k=='views':
            out.append(' "views":[')
            for i,vw in enumerate(v):
                out.append('  {"view":%s,"mirror":%s,'%(json.dumps(vw['view']),json.dumps(vw.get('mirror'))))
                rest={kk:vv for kk,vv in vw.items() if kk not in('view','mirror','paths')}
                for kk,vv in rest.items(): out.append('   "%s":%s,'%(kk,json.dumps(vv,ensure_ascii=False,separators=(',',':'))))
                out.append('   "paths":[')
                out+=["    "+json.dumps(p,ensure_ascii=False,separators=(',',':'))+("," if j<len(vw['paths'])-1 else "") for j,p in enumerate(vw['paths'])]
                out.append("   ]}"+("," if i<len(v)-1 else ""))
            out.append(" ]"+comma)
        elif isinstance(v,dict) and k in('derived','points'):
            out.append(' "%s":{'%k); items=list(v.items())
            out+=["  %s:%s"%(json.dumps(kk),json.dumps(vv,ensure_ascii=False,separators=(',',':')))+("," if i<len(items)-1 else "") for i,(kk,vv) in enumerate(items)]
            out.append(" }"+comma)
        else:
            out.append(' "%s":%s'%(k,json.dumps(v,ensure_ascii=False,separators=(',',':')))+comma)
    out.append("}"); s="\n".join(out); assert json.loads(s)==t; return s
a=md.index("## 부록 D."); 
end=md.find("\n## ",a+5); end=len(md) if end<0 else end
tail_old=md[a:end]
sh=json.load(open('/workspace/flat-tool/_v2/templates/shirt_basic.json')); te=json.load(open('/workspace/flat-tool/_v2/templates/tshirt_basic.json'))
md=md[:a]+"""## 부록 D. 템플릿 JSON 전문 (v1.1.0, 예시 기본값)

아래 JSON은 `packages/flat-engine/templates/`에 그대로 넣는다. **이 JSON의 형식(13-2 zod 스키마)이 기준이다.** 작업 사본은 `_v2/templates/*.json`이고, 생성 스크립트 `_v2/templates/build_shirt_v21.py`, `build_tshirt_v21.py`로 다시 만든다. 기본값 출처: 셔츠 = Techpackz Oxford size M(S60), 티셔츠 = Techpackz 측정 가이드 M(S65). 공차(`toleranceCm`)도 같은 예시 자료 값이며 제품 기준이 아니다 [확인 필요: 공장 기준]. 출처 없는 값은 형상 확인용 가상값이다. 15-7 그림은 이 JSON을 파이썬 참조 풀이기로 그린 것이다.

### D-1. shirt_basic.json

```json
"""+fmt(sh)+"""
```

### D-2. tshirt_basic.json

```json
"""+fmt(te)+"""
```
"""+md[end:]
open(F,'w').write(md)
print('OK', len(md))
