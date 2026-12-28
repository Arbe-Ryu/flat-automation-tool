# -*- coding: utf-8 -*-
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import d_taxonomy as T, d_rules as RU, d_worksheet as W
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def dump(name, obj):
    p = os.path.join(OUT, name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
    return p

DISPLAY = {
 "estimate":{"text":"추정","screen":"값 회색(#6b6b6b) 기울임 + 값 옆 '추정' 글자 배지 (출처·신뢰도 상/중/하는 툴팁)","pdf":"값 회색(#6b6b6b) 기울임 + 값 뒤 '(추정)' 글자. 범례 1줄","block":False,"basis":"D5 (경고만, 차단 없음) · PRD 4-6"},
 "inferred_seam":{"text":"추정","screen":"주황 guide 덧그림 + 선 옆 '△추정' 글자","pdf":"선 모양은 DR-02 그대로(점선으로 바꾸지 않음: 점선 = hidden, 파선 = 상침이라 공장이 오독) + 선 중간 △(annotation 0.15 mm)와 '추정' 글자, P3 판독 열에 '추정 · 규칙 id'. MAIN 1:20에는 △ 생략, 주의사항에 '추정 재봉선 n개 → P1·P3'"},
 "needs_check":{"screen":"노랑 점 + 질문 문장","pdf":"글자 '[확인 필요]' (기호 아님, 인쇄·복사에서 사라지지 않게)"},
 "empty":{"required":"PDF 빈 칸(0 금지) + 미리보기 빨간 테두리 + 1쪽 상단 '미완성 n건' 띠","conditional_off":"'—' (해당 없음)","optional":"빈 칸"},
 "back_no_photo":"뒤 뷰 표제 옆 '뒤: 사진 없음 — 구조선 추정'",
}
SCOPE = {"storage":"작업 중 데이터 = 브라우저 IndexedDB. PDF 출력 시 확인된(confirmed) 구조 JSON·SVG만 서버 사례 DB에 익명 저장(이미지·개인정보 없음, 추정 값 제외)",
         "images":"업로드 이미지는 원본·미리보기 모두 저장하지 않음. 서버 메모리에서 분석 후 즉시 폐기, 미리보기 = 저장된 SVG (D1). PDF에 이미지 칸 없음",
         "static":"이 JSON과 taxonomy·rules JSON은 앱 public/ 정적 파일. 분석 요청 때 AI에 참조로 함께 보냄",
         "sign":"결재는 이름·날짜 입력 + 인쇄 후 수기 서명 (승인 상태 전이 없음)",
         "basis":"_v3_dev/analysis_engine_spec_v1.md 0장 D1~D7"}

def worksheet():
    secs=[]
    for s in W.S:
        secs.append({"id":s["id"],"ko":s["ko"],"en":s["en"],"pages":s["pages"],"note":s["note"] or None,
          "fields":[dict(zip(["id","ko","en","type","req","ex","term","fk","pdf"],f)) for f in s["fields"]]})
    pages=[{"id":p[0],"ko":p[1],"en":p[2],"paper":p[3],"use":p[4],"cells":[dict(zip(["id","what","at"],c)) for c in p[5]]} for p in W.PAGES]
    obj={"schema":"ft.worksheet_template/1","version":W.VERSION,"req":W.REQ,"scope":SCOPE,
         "fixed":{"scales":{"P0":"1:20","P1":"1:10","detail":"1:2","artwork":"1:5"},"rules":"DR-01~DR-30","fit_default":"fitted","cuff_button":"x1.0","fields_base":"PRD 6장 103필드 (AD-09)"},
         "sections":secs,"pages":pages,"page_note":W.PAGE_NOTE,"detail_views":W.DETAIL_RULES,"display":DISPLAY}
    return obj

def taxonomy():
    BS={s[0]:(s[3],s[4]) for s in T.BASE_SEAMS}
    parts=[]
    for p in T.PARTS:
        parts.append({"id":p["id"],"ko":p["ko"],"en":p["en"],"ws":p["ws"],"pdf":p["pdf"],"note":p["note"] or None,
          "types":[{"id":t[0],"ko":t[1],"en":t[2],"term":t[3],"params":t[4],"sym":t[5],
                    "seams":[({"id":s[0],"from":s[1],"to":s[2]} if not isinstance(s,str) else {"id":s,"from":BS[s][0],"to":BS[s][1],"base":True}) for s in t[6]]} for t in p["types"]]})
    return {"schema":"ft.detail_taxonomy/1","version":T.VERSION,
      "anchors":[dict(zip(["id","ko","en","view","def","tpl"],a)) for a in T.ANCHORS],
      "endpoint":T.ENDPOINT_GRAMMAR,
      "base_seams":[dict(zip(["id","ko","en","from","to"],s)) for s in T.BASE_SEAMS],
      "params":{k:dict(zip(["ko","en","kind","img"],v)) for k,v in T.PARAMS.items()},
      "side":T.SIDE,"seam_record":T.SEAM_RECORD,"composition":T.COMPOSITION,"parts":parts}

def rules():
    rs=[]
    for x in RU.R:
        d={"id":x["id"],"scope":dict(zip(["group","cat","mat"],x["scope"])),"if":x["if_"],
           "lines":[dict(zip(["seam","from","to","view"],l)) for l in x["lines"]],"grade":x["grade"],"why":x["why"]}
        if x["cons"]: d["cons"]=dict(zip(["preset","stitch","ts_rows"],x["cons"])); d["cons"]["sa_cm"]=None
        if x["ask"]: d["ask"]=x["ask"]
        if x["exc"]: d["exc"]=x["exc"]
        rs.append(d)
    return {"schema":"ft.sewing_inference_rules/1","version":RU.VERSION,"grades":RU.GRADES,
      "stitch":{k:dict(zip(["ko","en","term","class"],v)) for k,v in RU.STITCH.items()},
      "presets":{k:dict(zip(["ko","en","iso4916_class","verified"],v)) for k,v in RU.PRESETS.items()},
      "apply":["1. 분석이 confirmed 재봉선을 먼저 적는다","2. 규칙을 범위(group·cat·mat)로 거른 뒤 if가 모두 참인 규칙만 적용","3. 같은 seam id가 이미 confirmed면 규칙은 construction 기본값만 제안(선은 추가 안 함)","4. 추론 금지 규칙(lines 빈 배열 + [추론 금지])이 걸리면 해당 선을 만들지 않는다","5. 등급 → confidence: A=high, B=medium, C=low. C는 ask 문장을 needs_confirmation에 넣는다","6. sa_cm는 항상 null (공장 기준). 수치를 만들지 않는다"],
      "rules":rs}

def md_table(rows, head):
    o=["| "+" | ".join(head)+" |","|"+"---|"*len(head)]
    for r in rows: o.append("| "+" | ".join(str(c).replace("|","\\|") if c not in (None,"") else "—" for c in r)+" |")
    return "\n".join(o)

if __name__=="__main__":
    ws,tx,ru=worksheet(),taxonomy(),rules()
    for n,o in [("worksheet_template_v1.json",ws),("detail_taxonomy_v1.json",tx),("sewing_inference_rules_v1.json",ru)]:
        p=dump(n,o); print(n, os.path.getsize(p))
