## 24. 메인 화면 컴포넌트 트리 (R16~R18)

```text
app/(app)/styles/[styleId]/edit/page.tsx  (서버: 버전 로드 → EditorProvider)
└─ EditorPage
   ├─ TopBar
   │  ├─ StyleTitle (품번·품명, 인라인 수정)
   │  ├─ VersionBadge (v1.1 · DRAFT/ACTIVE_APPROVED)
   │  ├─ SaveIndicator (저장됨 / 저장 중 / 오류)
   │  ├─ UndoRedoButtons
   │  ├─ LocaleToggle (KO | EN)                 ← ui_locale
   │  ├─ DocLocaleSelect (ko / en / ko+en)       ← 내보내기 기본값
   │  ├─ PreviewButton, ExportMenu, SubmitApproveButton
   ├─ LeftNav
   │  ├─ StepTabs (01~16: 번호, 이름, RagDot)
   │  └─ SectionLinks (P0~P10)
   ├─ CenterPane  (상태 기계: EMPTY → UPLOADING → ANALYSING → READY → GENERATED / ERROR_* / INVALID)
   │  ├─ UploadDropzone (EMPTY) ── "이미지 없이 시작" 링크
   │  ├─ UploadProgress (UPLOADING)
   │  ├─ AnalysisOverlay (ANALYSING: 원본 + 스캔 표시 + 건너뛰기)
   │  ├─ SourceImageThumb (READY/GENERATED: 접힌 원본, 겹쳐 보기 토글)
   │  ├─ ViewTabs (앞 / 뒤 / 디테일 / 배색)
   │  ├─ FlatCanvas  (SVG, viewBox = cm, pan/zoom)
   │  │  ├─ FlatLayer × layer (outline, seam, topstitch, …)  ← memo(pathId, d)
   │  │  ├─ ClosureLayer (단추·지퍼·단추구멍)
   │  │  ├─ PomOverlay (측정선, 포커스 행 강조)
   │  │  ├─ CalloutLayer (번호·지시선)
   │  │  ├─ SourceImageUnderlay (선택, 30 %)
   │  │  └─ InvalidBanner (INVALID: "입력값 오류 n건")
   │  ├─ ScaleBar ("인쇄 시 1:5", 0~10 cm)
   │  └─ ZoomControls (맞춤, 100 % = 인쇄 크기, ±)
   ├─ RightPanel  (세로 스크롤, 폭 380)
   │  ├─ TemplatePicker (카테고리 → 템플릿, AI 후보 표시)
   │  ├─ BaseSizeSelect (사이즈 체계 · 기준 사이즈)
   │  ├─ ParamGroupList
   │  │  └─ ParamGroup (① 몸판 …, 접기/펼치기, 그룹 완료 수)
   │  │     └─ ParamRow  "[A] 총장 : [ 72.0 ] cm"
   │  │        ├─ NumberBadge (POM 문자 / 콜아웃 ID)
   │  │        ├─ DualLabel (UI 언어 라벨 + 툴팁: 다른 언어·현장 용어·정의)
   │  │        ├─ ValueInput (number | count | angle | select | toggle; 단위 접미사)
   │  │        ├─ ConfidenceBadge (AI 상/중/하)
   │  │        ├─ StatusSelect (확정/공장제안/보류/해당없음)
   │  │        ├─ LockPin (AI 재분석 시 덮어쓰기 방지)
   │  │        └─ FieldError (KO/EN 메시지)
   │  ├─ ConstraintSummary (정합성 경고 n, 도식 규칙 위반 n)
   │  └─ GenerateButton (하단 고정: 생성 / 다시 생성, 비활성 사유 툴팁)
   └─ StepDrawer  (STEP 05~16 패널: PomTable, BomTable, SeamSpecTable, LabelSpecForm, … 오른쪽 패널 자리를 탭으로 전환)
```

**상태 저장소 (zustand)** `editorStore`: `{template, params, paramMeta, geometry, ruleResults, selection, focusParam, undoStack, redoStack, uiState, dirtyKeys}`. 액션: `setParam`, `setMeta`, `generate`, `undo`, `redo`, `focusParam`, `selectPath`. 기하 계산은 `flat-engine`을 부르는 셀렉터 밖 액션에서만 한다.

**단축키**: Tab/Shift+Tab 다음·이전 행, ↑/↓ 값 ± step (Shift = ×10), Enter 다음 행, Ctrl/Cmd+Z·Shift+Z, Ctrl/Cmd+Enter 생성, F 맞춤 보기.
