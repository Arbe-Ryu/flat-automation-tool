# -*- coding: utf-8 -*-
import json, os
from gen import worksheet, taxonomy, rules, md_table, OUT
REQK={"R":"필수","C":"조건부","O":"선택","A":"자동"}
def w(name, text):
    open(os.path.join(OUT,name),"w",encoding="utf-8").write(text); print(name, len(text.encode()))

# ───────── worksheet
ws=worksheet(); nf=sum(len(s["fields"]) for s in ws["sections"])
L=[f"""# 작업지시서 템플릿 v1 (worksheet_template_v1)

| 항목 | 내용 |
|---|---|
| 작성 | 패션 실무 전문가 · 2026-10-31 (KST) |
| 기준 | `PRD_도식화자동화툴_v3_가최종.md` 6장(103필드)·15-8·16장(DR-01~30)·20장·22장, `_v2/review_fashion_expert_v2_details.md` 61항목 |
| 기계용 | `worksheet_template_v1.json` (같은 내용, 정적 JSON) |
| 구성 | 섹션 {len(ws['sections'])}개 · 필드 {nf}개 · PDF 쪽 {len(ws['pages'])}종 |

## 0. 먼저 읽기

1. **새 필드 ID를 만들지 않는다.** 이 템플릿의 필드 {nf}개는 모두 PRD 6장 103필드(`field_key`)의 값이거나 그 하위 구조(`fk` 열의 `.`·`[]` 경로)다 (AD-09). 한 field_key가 여러 칸으로 나뉘는 경우(예: `bom.*`는 BOM 표의 열)가 있어서 수가 103과 다르다.
2. **범위 제약 (Arbe 확정, `_v3_dev/analysis_engine_spec_v1.md` 0장 D1~D7):** 작업 중 데이터 = 브라우저 IndexedDB. PDF 출력 시 확인된(confirmed) 구조 JSON·SVG만 서버 사례 DB에 익명 저장(이미지·개인정보 없음, 추정 값 제외). 업로드 이미지는 원본·미리보기 모두 저장하지 않으므로(D1) `ws.h.source`는 파일명만, 미리보기는 저장된 SVG 도식(`ws.h.preview`)이다. 로그인이 없어 PRD 21장의 승인 상태 전이 대신 `ws.h.state` = 초안 / 발행 2값, 결재는 이름·날짜 입력 + 인쇄 후 수기 서명, 감사 로그 대신 로컬 개정 이력(`ws.r.log`).
3. **유지하는 결정:** MAIN 1:20, P1 1:10, 디테일 1:2(아트워크 1:5), DR-01~30, 기본 핏 정핏(선택 가능), 커프스 단추 ×1.0, 티셔츠 실측 기본값(AD-11).
4. **한국 공장 관행 반영:** MAIN 한 장(도식·SIZE SPEC·원단부자재·주의사항·수정 내용·결재)이 먼저고, 공장은 이 한 장으로 샘플을 시작한다. 나머지 쪽은 근거 자료다. 현장 용어는 국내 출력에서 괄호 병기(22-4). 현장 용어 중 확인되지 않은 것은 [확인 필요].
5. **필수 표기:** 필수 = R, 조건부 = C, 선택 = O, 자동 = A (시스템 계산·분석 결과).

## 1. 섹션과 필드
"""]
for s in ws["sections"]:
    L.append(f"\n### {s['id']}. {s['ko']} / {s['en']}\n\n쪽: {', '.join(s['pages'])}" + (f" · {s['note']}" if s['note'] else "") + "\n")
    L.append(md_table([(f["id"],f["ko"],f["en"],f["type"],REQK[f["req"]],f["ex"],f["term"],f"`{f['fk']}`",", ".join(f["pdf"])) for f in s["fields"]],
       ["id","한국어","English","타입","필수","예시","현장 용어","field_key (103)","PDF 칸"]))
L.append("\n\n## 2. A4 PDF 쪽 배치\n\n모든 쪽 공통: 여백 10 mm, 표제부 28 mm(P0 제외), 바닥 8 mm, 글꼴 Noto Sans KR 내장. 초안이면 대각선 워터마크 'DRAFT / 초안'. 칸 id는 `쪽.칸[.열]` 형식이고 매핑표(`analysis_to_worksheet_mapping.md`)와 JSON이 같은 id를 쓴다.\n")
for p in ws["pages"]:
    L.append(f"\n### {p['id']} {p['ko']} / {p['en']} — {p['paper']} · {p['use']}\n")
    L.append(md_table([(c["id"],c["what"],c["at"]) for c in p["cells"]],["칸","내용","좌표·위치 (mm)"]))
L.append(f"\n\n{ws['page_note']}\n")
dv=ws["detail_views"]
L.append("\n## 3. 디테일 확대도 위치 규칙 (P1-D)\n\n**언제 확대하나** — 아래 중 하나라도 맞으면 그 부위의 확대도를 만든다.\n\n")
L.append(md_table(dv["when"],["id","조건","내용"]))
L.append(f"\n\n**축척** — {dv['scale']}\n\n**우선순위** (칸 배치 순서, 넘치면 다음 P1-D 쪽)\n\n")
L.append(md_table(dv["priority"],["순위","부위","근거"]))
L.append(f"\n\n- 동순위: {dv['tie']}\n- 칸 규격: L = {dv['cells']['L']}, W = {dv['cells']['W']}, Wh = {dv['cells']['Wh']}\n- 칸 고르기: {dv['fit']}\n- 흐름: {dv['flow']}\n- 표제: {dv['title']}\n- 예: {dv['example_shirt']}\n- 비고: {dv['note']}\n")
d=ws["display"]
L.append(f"""
## 4. 표시 규칙 (추정·확인 필요·빈칸)

추정은 화면과 PDF 모두 **'추정' 글자**를 반드시 찍는다. 색·기울임만으로 구분하지 않는다 (흑백 인쇄·복사에서 사라짐).

| 대상 | 화면 | PDF |
|---|---|---|
| 추정 값 (D5: 경고만, 차단 없음) | {d['estimate']['screen']} | {d['estimate']['pdf']} |
| 추론 재봉선 | {d['inferred_seam']['screen']} | {d['inferred_seam']['pdf']} |
| 확인 필요 | {d['needs_check']['screen']} | {d['needs_check']['pdf']} |
| 빈 필수 칸 | 빨간 테두리 | {d['empty']['required']} |
| 조건 불성립 | 회색 | {d['empty']['conditional_off']} |
| 뒤 사진 없음 | 뒤 뷰 머리 띠 | {d['back_no_photo']} |

## 5. 기존 리뷰 61항목과의 연결

- ③ 기록 불가 26건은 모두 이 템플릿의 칸을 가진다: 디자인 요소(D03·D05·D10·D11·D13~D15·D17·D19·D21~D25·D27~D29·D32~D34·D42·D44) → `ws.d.*` 디테일 사양표 + `ws.f.seams` 재봉선 + P1-D 확대도, S06 바택 → `ws.c.bartack`, S08 단추 다는 법 → `ws.d.technique`, M01 식서 → `ws.f.grain`·P2.CUT, M06 원단 방향성 → `ws.a.match`·P2.CUT.
- 템플릿에 파라미터가 없는 디테일(다트·턱·개더·러플·레이스·비즈)은 분류 체계(`detail_taxonomy_v1`)의 부위·유형으로 기록되어 DS 행과 콜아웃이 된다. 도식에 그릴 경로가 아직 없는 유형은 DS 행 + 확대도 '추정 윤곽'으로 남는다 [확인 필요: 엔진 경로 지원 범위].

## 6. [확인 필요]

- 공차 값 (D08), 땀수 단위 (D09), 시접 값 — 공장 기준으로 비워 둠
- 현장 용어: 복종, 미까시, 간도메, 콘솔 지퍼, 접은단, 개키기, 마도메, 공그르기·스쿠이, 똑딱이, 하도메, 나염
- 스와치 칸 크기, P1-D 칸 규격(L·W·Wh)과 표제 높이 (D22)
- 아트워크 기법 enum에 비즈·스팽글·레이스 없음 → `other` + 메모로 받거나 enum 확장 (결정 필요)
- 로그인 없음으로 바뀐 승인·감사 로그 (PRD 14·21장과 다름, PM·개발 확인)
- 개발 명세 82번 줄(1장 7단계)의 추정 표시 문구('추정 회색·기울임')와 이 문서의 표현('회색 기울임 + 추정 글자')을 같은 문장으로 맞출 것. 점선은 쓰지 않음 (DR-02: 점선 = hidden)
""")
w("worksheet_template_v1.md","".join(L))

# ───────── taxonomy
tx=taxonomy(); nt=sum(len(p["types"]) for p in tx["parts"])
L=[f"""# 이미지 분석 디테일 분류 체계 v1 (detail_taxonomy_v1)

| 항목 | 내용 |
|---|---|
| 용도 | 이미지 분석이 내보낼 부위·유형·파라미터·재봉선의 이름표. 앱 정적 JSON(`detail_taxonomy_v1.json`)이고 분석 요청 때 AI에 참조로 보낸다 |
| 크기 | 부위 {len(tx['parts'])}개 · 유형 {nt}개 · 기준점 {len(tx['anchors'])}개 · 기본 재봉선 {len(tx['base_seams'])}개 |
| 수치 | 이 파일에는 치수가 없다. 길이는 분석이 비율(ratio)로 읽고 기준 치수 1개로 환산한다 (PRD 17장) |

## 0. 설계 원칙

1. **정해진 템플릿 고르기(1스텝) 대신 조합.** 옷 = 블록 1개 + 부위 components. 템플릿에 없는 디자인도 부위·유형 조합으로 적고, 맞는 유형이 없으면 `other` + 설명 + 끝점 체인 윤곽.
2. **재봉선 = 기준점에서 기준점까지.** 모든 선은 `from`·`to`(필요하면 `via`) 끝점으로 적는다. 끝점 문법은 1-2절. 템플릿 엔진(refsolver)의 점 이름을 그대로 쓴다(`tpl = =tpl`).
3. **보이는 선과 추론한 선을 나눈다.** 재봉선마다 `visibility: confirmed | inferred`. inferred는 `rule_id`(봉제 추론 규칙)와 근거 필수.
4. **기록 위치를 미리 정한다.** 부위마다 작업지시서 필드(`ws`)와 PDF 칸(`pdf`)이 있다. 분석 결과가 작업지시서로 바로 넘어가는 근거.
5. **기호는 PRD 15-3 레이어만.** `sym`은 outline·seam·topstitch·fold·pleat·hidden·dart·gather·annotation·closure 중에서 고른다 (DR-02·03·17).

## 1. 기준점

### 1-1. 기준점 목록
""" ]
L.append(md_table([(a["id"],a["ko"],a["en"],a["view"],a["def"],a["tpl"]) for a in tx["anchors"]],["id","한국어","English","뷰","정의","템플릿"]))
L.append("\n\n`tpl`: `=tpl` 템플릿 점과 같은 이름, `new` 이번에 추가(하의·원피스용, 엔진 점 추가 필요), `line` 선 기준점. 뷰 f = 앞, b = 뒤, fb = 둘 다.\n\n### 1-2. 끝점 문법\n\n")
L.append(md_table([(k,v) for k,v in tx["endpoint"].items()],["형식","설명"]))
L.append("\n\n### 1-3. 기본 재봉선 (몸판 골격)\n\n")
L.append(md_table([(s["id"],s["ko"],s["en"],s["from"],s["to"]) for s in tx["base_seams"]],["id","한국어","English","from","to"]))
L.append("\n\n## 2. 재봉선 기록 구조 (분석 결과 `seams[]` 1행)\n\n")
L.append(md_table([(k, v if isinstance(v,str) else " / ".join(v)) for k,v in tx["seam_record"].items()],["키","값"]))
L.append("\n\n## 3. 조합 규칙 (템플릿에 없는 디자인)\n\n")
L.append(md_table([(k, v if isinstance(v,str) else ", ".join(v)) for k,v in tx["composition"].items()],["항목","규칙"]))
L.append("\n\n## 4. 공통 파라미터\n\n`img`: 이미지에서 읽는 방법 — ratio(기준 치수 대비 비율), shape(선택·각도), count(개수), none(이미지로 못 읽음 → 기본값·질문).\n\n")
L.append(md_table([(k,v["ko"],v["en"],v["kind"],v["img"]) for k,v in tx["params"].items()],["키","한국어","English","kind","img"]))
L.append("\n\n## 5. 부위별 분류\n")
for i,p in enumerate(tx["parts"],1):
    L.append(f"\n### 5-{i}. {p['ko']} / {p['en']} (`{p['id']}`)\n\n기록 위치: 필드 {', '.join('`'+x+'`' for x in p['ws'])} → PDF {', '.join(p['pdf'])}" + (f"\n\n비고: {p['note']}" if p['note'] else "") + "\n\n")
    L.append(md_table([(t["id"],t["ko"],t["en"],t["term"],", ".join(t["params"]),", ".join(t["sym"]),"; ".join(f"{s['id']} {s['from']}→{s['to']}" for s in t["seams"])) for t in p["types"]],
        ["유형 id","한국어","English","현장 용어","파라미터","도식 기호","생기는 재봉선"]))
L.append("""

## 6. [확인 필요]

- 새 기준점(1-1 표에서 `tpl = new`인 12개)은 엔진(refsolver·TS 엔진)에 점 정의가 없다. 하의·원피스 블록(T40~T43)에서 추가해야 한다.
- 유형 중 도식 경로가 아직 없는 것(넥 V·스쿱 등, 래글런, 다트·턱·러플·레이스·비즈)은 DS 행과 콜아웃으로만 기록되고 그리기는 블록 확장 때 지원 (리뷰 3-2 2차 목록과 같음).
- 현장 용어 칸의 [확인 필요] 표시 항목.
- AI 전송량: 전체 JSON 약 40 KB. 품목군을 먼저 판정한 뒤 해당 부위만 보내는 2단계 호출을 권장 (비용 D30).
""")
w("detail_taxonomy_v1.md","".join(L))

# ───────── rules
ru=rules()
L=[f"""# 봉제 추론 규칙 v1 (sewing_inference_rules_v1)

| 항목 | 내용 |
|---|---|
| 용도 | 사진에서 보이지 않는 재봉선을 품목·부위별로 추론. 앱 정적 JSON(`sewing_inference_rules_v1.json`), 분석 요청 때 AI에 참조로 보냄 |
| 규칙 수 | {len(ru['rules'])}개 (공통 CM · 셔츠 SH · 니트 KN · 원피스 DR · 하의 BT · 아우터 OT · 여밈 CL) |
| 수치 | 시접(sa_cm)은 모두 null = 공장 기준. 스티치 번호는 ISO 4915 분류, 봉제 형태는 PRD 20-1 프리셋 |

## 1. 확신도 등급
"""]
L.append(md_table([(k,v["ko"],v["en"],v["confidence"],v["rule"]) for k,v in ru["grades"].items()],["등급","한국어","English","confidence","뜻"]))
L.append("\n\n## 2. 적용 순서\n\n"+"\n".join(ru["apply"])+"\n\n## 3. 스티치 사전 (ISO 4915)\n\n")
L.append(md_table([(k,v["ko"],v["en"],v["term"],v["class"]) for k,v in ru["stitch"].items()],["번호","한국어","English","현장 용어","클래스"]))
L.append("\n\n## 4. 봉제 형태 프리셋\n\n`verified=false`는 PRD 20-1 밖에서 이번에 추가했거나 ISO 4916 클래스가 확인되지 않은 것.\n\n")
L.append(md_table([(k,v["ko"],v["en"],v["iso4916_class"],v["verified"]) for k,v in ru["presets"].items()],["id","한국어","English","ISO 4916 클래스","verified"]))
L.append("\n\n## 5. 규칙\n\n선: `seam from→to (view)`. 기본 봉제: preset / 스티치 / 상침 줄 수. 범위: 품목군 / 품목 / 소재.\n")
groups={"CM":"공통","SH":"셔츠·블라우스","KN":"니트","DR":"원피스·장식","BT":"하의","OT":"아우터","CL":"여밈"}
for g,n in groups.items():
    rs=[x for x in ru["rules"] if x["id"].split("-")[1]==g]
    L.append(f"\n### 5-{list(groups).index(g)+1}. {n} ({g})\n\n")
    L.append(md_table([(x["id"],"/".join(x["scope"].values()),"; ".join(x["if"]),"; ".join(f"{l['seam']} {l['from']}→{l['to']} ({l['view']})" for l in x["lines"]),
        (f"{x['cons']['preset']} / {x['cons']['stitch']} / {x['cons']['ts_rows']}" if "cons" in x else ""),x["grade"],x["why"]+(f" (예외: {x['exc']})" if x.get("exc") else ""),x.get("ask","")) for x in rs],
        ["id","범위","조건","추론하는 선","기본 봉제","등급","근거","확인 질문"]))
L.append("""

## 6. 요청하신 예의 처리

- **셔츠 앞 요크 → 뒤 요크:** IR-SH-01 (A). 앞 뷰 `front_yoke` seam:neck→seam:armhole, 뒤 뷰 `back_yoke` CBN+param:yoke_depth→seam:armhole. 깊이는 사진으로 못 읽으면 템플릿 `yoke_depth` 기본값(추정).
- **니트 티셔츠 옆선 → 4사 오버로크:** IR-KN-01 (B), ISO 4915 514. 원통 몸판일 수 있어 질문을 남긴다.
- **안감 있는 재킷 → 안단 처리 다름:** IR-OT-01 (B) 앞 안단 CFN→HEM_C 안쪽 뷰 + 안감 여유, IR-OT-02 (A) 테일러드 칼라 고지선, IR-OT-03 (B) 심지.

## 7. [확인 필요]

- 모든 시접 값 (공장 기준으로 비움), 땀수 (D09)
- ISO 4916 클래스: french·flatlock(PRD 20-1)과 v1 추가 프리셋 5종
- 스티치 현장 용어: 공그르기·스쿠이, 간도메, 5사 오바, 체인, 플랫심
- B 등급 관행의 업계 비율 (통계 출처 없음, 실무 경험 기준 [내부 기준])
- 청바지 옆솔기 516 / 안솔기 401 쌈솔 관행 (IR-BT-03 범위 밖으로 둠)
""")
w("sewing_inference_rules_v1.md","".join(L))
