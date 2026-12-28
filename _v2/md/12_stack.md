## 12. 기술 스택과 폴더 구조

### 12-1. 스택 (저비용)

| 층 | 선택 | 이유 / 비고 |
|---|---|---|
| 프레임워크 | Next.js (App Router) + TypeScript strict | 화면과 API 라우트를 한 저장소에서. Vercel 배포 |
| UI | React, Tailwind CSS, Radix UI 프리미티브 (또는 shadcn/ui) | 접근성 기본 제공 |
| 상태 | zustand + immer (편집기), TanStack Query (서버 데이터) | 되돌리기 스택을 직접 제어 |
| 폼 검증 | zod (스키마를 클라이언트·서버 공용) | 15장 규칙표를 zod로 생성 |
| DB·인증·파일 | Supabase (Postgres, Auth, Storage, RLS) | 무료 단계로 시작 |
| i18n | next-intl | `[locale]` 세그먼트 대신 쿠키 기반 UI 언어 (URL 고정) |
| 도식 | 자체 엔진 `packages/flat-engine` (의존성 없음, TS) | 화면·서버 공용 |
| PDF | pdfkit + svg-to-pdfkit (순수 JS) | Vercel 함수에서 실행. 충실도는 T24 스파이크로 확인 [확인 필요]. 대안: 클라이언트 jsPDF + svg2pdf.js |
| PNG | @resvg/resvg-js | 서버에서 SVG → PNG, 300 dpi |
| 글꼴 | Noto Sans KR (SIL OFL), 출력에 내장 | 화면은 시스템 글꼴 → Pretendard 선택 |
| AI | 비전 LLM API 1종 (공급자 Q4) | 응답은 JSON 스키마 강제 |
| 테스트 | Vitest, Playwright, pgTAP 또는 SQL 테스트 스크립트 | 27장 |
| 배포 | Vercel (Hobby → Pro), Supabase (Free → Pro) | 월 비용 목표는 Q4와 함께 확정 |

### 12-2. 폴더 구조

```text
flat-tool/
├─ app/
│  ├─ (auth)/login/page.tsx
│  ├─ (app)/styles/page.tsx                 # 스타일 보드
│  ├─ (app)/styles/[styleId]/edit/page.tsx  # 메인 편집 화면 (24장)
│  ├─ (app)/styles/[styleId]/preview/page.tsx
│  ├─ (app)/admin/rules/page.tsx            # 규칙 팩·설정 표
│  └─ api/
│     ├─ styles/route.ts                    # GET 목록, POST 생성
│     ├─ styles/[id]/route.ts               # GET, PATCH, DELETE(보관)
│     ├─ styles/[id]/versions/route.ts
│     ├─ versions/[vid]/fields/route.ts     # PUT 일괄 저장
│     ├─ versions/[vid]/flat/route.ts       # POST generate, PATCH params
│     ├─ versions/[vid]/validate/route.ts
│     ├─ versions/[vid]/submit|approve/route.ts
│     ├─ versions/[vid]/exports/route.ts
│     ├─ uploads/sign/route.ts
│     ├─ analyze/route.ts, jobs/[jobId]/route.ts
│     └─ templates/route.ts, rules/route.ts, glossary/route.ts
├─ components/
│  ├─ editor/ (TopBar, LeftNav, CenterPane, RightPanel, ParamRow …)
│  ├─ flat/ (FlatCanvas, FlatLayer, PomOverlay, CalloutLayer, ScaleBar)
│  ├─ techpack/ (StepPanel, FieldRow, BomTable, PomTable, SeamSpecTable …)
│  └─ ui/ (Button, Badge, StatusSelect, NumberInput …)
├─ packages/flat-engine/
│  ├─ src/expr/ (tokenizer.ts, parser.ts, evaluate.ts)
│  ├─ src/solve.ts          # params → points → paths
│  ├─ src/graph.ts          # 의존 그래프, 위상 정렬, dirty 전파
│  ├─ src/mirror.ts, bezier.ts, measure.ts (경로 길이)
│  ├─ src/render-svg.ts     # Geometry → SVG 문자열
│  ├─ src/rules/ (DR-01 … DR-24 검사기)
│  ├─ templates/shirt_basic.json, tshirt_basic.json
│  └─ test/ (golden/*.svg, rules.test.ts, perf.test.ts)
├─ lib/
│  ├─ supabase/ (client.ts, server.ts, admin.ts)
│  ├─ validation/ (schemas.ts, rules-table.ts)
│  ├─ compliance/ (engine.ts, packs/us.json, packs/kr.json)
│  ├─ sop/ (build-sop.ts, templates.ko.json, templates.en.json)
│  ├─ export/ (layout.ts, page-templates/*.ts, pdf.ts, png.ts, fonts/)
│  ├─ ai/ (provider.ts, mock.ts, vision.ts)
│  └─ i18n/ (config.ts, glossary.ts)
├─ messages/ko.json, messages/en.json
├─ supabase/migrations/*.sql, supabase/seed/*.json|sql
├─ e2e/*.spec.ts
└─ docs/PRD_v2.md
```
