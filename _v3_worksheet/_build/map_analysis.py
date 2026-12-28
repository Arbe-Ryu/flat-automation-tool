# -*- coding: utf-8 -*-
# 분석 결과(ft.analysis/2) → 채워진 작업지시서(ft.worksheet_filled/1) 참조 구현. 규칙 = analysis_to_worksheet_mapping.md
import json, os
from gen import worksheet, taxonomy, rules, OUT
WS, TX, RU = worksheet(), taxonomy(), rules()
FIELDS = {f["id"]:f for s in WS["sections"] for f in s["fields"]}
PART = {p["id"]:p for p in TX["parts"]}
TYPE = {(p["id"],t["id"]):t for p in TX["parts"] for t in p["types"]}
RULE = {r["id"]:r for r in RU["rules"]}
PRIO = {"closure":1,"neck_collar":1,"sleeve_cuff":2,"pocket":3,"seamline":4,"shaping":4,"decoration":5,"hem_vent":6,"trims":7}
POM_LABEL = {"A":"총장 (HPS에서)","B":"가슴 단면","C":"밑단 단면","D":"어깨너비","E":"가슴 밑 절개 높이 (HPS에서)","F":"소매 길이","H":"커프스 높이","I":"목너비","J":"앞목 깊이","P":"포켓 너비","R1":"러플 높이"}
STEP = 0.5   # 예시 반올림 (실제는 템플릿 step, 17-1 ⑦)

def val(v, st, src, pdf=None, **k):
    d={"v":v,"st":st,"src":src}
    if pdf: d["pdf"]=pdf
    d.update(k); return d

def dv_needed(c):
    t=c["type"]; p=c["part"]
    if p=="neck_collar" and not t.startswith("trim.facing"): return "DV-01"
    if p=="closure" or c.get("count") and p in("closure",): return "DV-03"
    if p=="sleeve_cuff" and (t.startswith("cuff") or t.startswith("placket") or t.startswith("hem") or t.startswith("sleeve.puff")): return "DV-01"
    if p=="pocket": return "DV-01"
    if p=="decoration" or any(ch["part"]=="decoration" for ch in c.get("children",[])): return "DV-05"
    if p in("seamline","shaping") and c.get("children"): return "DV-04"
    if p=="seamline" and t=="yoke.back": return "DV-04"
    return None

def place(views):
    """P1-D 칸 배치 (worksheet_template detail_views.fit/flow)."""
    page,row,slots=1,1,[]; cur=[]  # cur = 현재 행에 놓인 칸 종류
    def nxt():
        nonlocal page,row,cur
        row+=1; cur=[]
        if row>2: page+=1; row=1
    for v in views:
        w,h=v["crop_mm"]
        kind = "L" if w<=92 and h<=102 else ("Wh" if h<=45 else "W")
        if cur and not ((kind=="L" and cur==["L"]) or (kind=="Wh" and cur==["Wh"])): nxt()
        idx=len(cur)+1; cur.append(kind)
        v["cell"]=f"P1-D({page}).ROW{row}.{kind}{idx}"
        if (kind=="L" and len(cur)==2) or kind=="W" or (kind=="Wh" and len(cur)==2): nxt()
    return views

def build(a):
    out={"schema":"ft.worksheet_filled/1","example":a.get("example"),"template":WS["version"],"values":{},
         "callouts":[],"detail_specs":[],"detail_views":[],"pom":[],"bom":[],"construction":[],"seams":[],"questions":[],"notes":[]}
    V=out["values"]; g=a["garment"]
    # S01 헤더: 분석이 채우는 칸 = 추정, 사용자만 아는 칸 = 빈칸
    for fid in FIELDS:
        if FIELDS[fid]["req"] in("R",) and fid.startswith("ws.h."): V[fid]=val(None,"empty","user",FIELDS[fid]["pdf"])
    KO={"top":"상의","dress":"원피스","bottom":"하의","outer":"아우터","shirt":"셔츠","dress_cat":"원피스","women":"여성","men":"남성","fitted":"정핏","regular":"레귤러","oversized":"오버핏","none":"없음 (우븐)","flatlay":"플랫레이 사진","flat":"플랫 일러스트","worn":"착용 사진"}
    V["ws.h.category"]=val(f"{KO[a['garment_group']]} / {KO.get(g['category'] if g['category']!='dress' else 'dress_cat')}","estimate","ai",FIELDS["ws.h.category"]["pdf"])
    V["ws.h.gender"]=val(KO[g["gender"]]+" 성인","estimate","ai")
    V["ws.h.fit"]=val(KO[g.get("fit","fitted")],"estimate","template_default",note="기본 정핏 (AD-07)")
    V["ws.h.stretch"]=val(KO[g["stretch_class"]],"estimate","ai")
    V["ws.h.source"]=val(", ".join(a["input"]["files"]),"confirmed","user",note="파일명만, 이미지 저장 안 함 (D1)")
    V["ws.h.input_type"]=val(KO[a["input"]["input_type"]],"confirmed","user")
    V["ws.h.preview"]=val("flat.front.svg","estimate","engine")
    V["ws.h.version"]=val("v1.0","confirmed","auto"); V["ws.h.state"]=val("초안","confirmed","auto")
    V["ws.h.scale"]=val("MAIN 1:20 · P1 1:10 · D 1:2","confirmed","auto")
    shell=[m for m in a["materials"] if m["role"]=="shell"]
    if shell: V["ws.h.shell"]=val(shell[0]["hint"],"estimate","ai"); V["ws.h.shell_comp"]=val(None,"needs_check","—",text="[확인 필요]")
    # POM: 기준 치수 + 비율 × 기준
    ref=a["reference"]
    out["pom"].append({"code":ref["pom"],"name":POM_LABEL.get(ref["pom"],ref["key"]),"base":ref["value_cm"],"st":"confirmed","src":"user","pdf":"P0.SPEC / P4.POM (굵게)"})
    for r in sorted(a["ratios"],key=lambda r:r["pom"]):
        cm=round(r["ratio"]*ref["value_cm"]/STEP)*STEP
        out["pom"].append({"code":r["pom"],"name":POM_LABEL.get(r["pom"],r["key"]),"base":cm,"st":"estimate","src":"computed","conf":r["confidence"],"tol":"[확인 필요]","pdf":"P0.SPEC / P4.POM (회색 기울임 + '(추정)')"})
    V["ws.m.ref"]=val(ref,"confirmed","user")
    # 부위 → 콜아웃·DS·확대도
    flat=[]
    def walk(cs,parent=None):
        for c in cs:
            flat.append((c,parent)); walk(c.get("children",[]),c["id"])
    walk(a["components"])
    order=sorted(flat,key=lambda x:(PRIO.get(x[0]["part"],8), 0 if x[0]["view"]=="front" else 1, x[0]["id"]))
    nF=nB=0; dvs=[]
    for c,parent in order:
        if c["part"]=="silhouette" or c["view"]=="inside": continue
        if c["view"]=="back": nB+=1; co=f"B{nB:02d}"
        else: nF+=1; co=f"F{nF:02d}"
        t=TYPE[(c["part"],c["type"])]
        st="estimate"; rid=c.get("rule_id")
        if rid and RULE[rid]["grade"]=="C": st="needs_check"
        ds={"id":f"DS{len(out['detail_specs'])+1:02d}","calloutId":co,"part":f"{c['part']} / {c['type']}","label":t["ko"],
            "count_dir":{k:c[k] for k in("count",) if k in c} | ({"side":c["side"]} if c["side"]!="mirror" else {}) | ({k:v for k,v in c["params"].items() if k in("direction","corner")}),
            "visibility":c["visibility"]+(f" ({rid})" if rid else ""),"st":st,"comp":c["id"],"parent":parent,
            "pdf":["P1.DS"]+PART[c["part"]]["pdf"]}
        out["detail_specs"].append(ds); out["callouts"].append({"id":co,"target":c["id"],"text":t["ko"]+(" (추정)" if c["visibility"]=="inferred" else "")})
        trig=dv_needed(c)
        if trig and c.get("crop_cm"):
            dvs.append({"comp":c["id"],"calloutId":co,"title":t["ko"]+(" (뒤)" if c["view"]=="back" else " (앞)"),"trigger":trig,"priority":PRIO.get(c["part"],8),
                        "scale":"1:2","crop_mm":[round(c["crop_cm"][0]*5,1),round(c["crop_cm"][1]*5,1)],"estimate_band":c["visibility"]=="inferred"})
    dvs.sort(key=lambda v:(v["priority"],0 if v["calloutId"].startswith("F") else 1,v["calloutId"]))
    for i,v in enumerate(place(dvs),1): v["id"]=f"D{i:02d}"
    out["detail_views"]=dvs
    # 재봉선 → 도식 seams + 봉제 사양
    for s in a["seams"]:
        st="estimate"
        if s["visibility"]=="inferred" and RULE[s["rule_id"]]["grade"]=="C": st="needs_check"
        out["seams"].append({k:s[k] for k in("id","kind","part","view","from","to","side","visibility","confidence")}|{"rule_id":s.get("rule_id"),"st":st,
            "pdf":"P1.VIEW"+(" + △추정" if s["visibility"]=="inferred" else "")})
        if s.get("construction"):
            c=s["construction"]; pre=RU["presets"][c["preset"]]["ko"]
            stn=" + ".join(RU["stitch"][x]["ko"]+f"({x})" for x in c["iso4915"].split("+")) if c["iso4915"] not in("—",) else "—"
            ts=f"상침 {c['ts_rows']}줄" if c["ts_rows"] else ""
            pp=s["part"].split(".",1); nm=PART[pp[0]]["ko"] if len(pp)==1 else TYPE[(pp[0],pp[1])]["ko"]
            VK={"front":"앞","back":"뒤","front+back":"앞·뒤","inside":"안"}
            out["construction"].append({"loc":f"{s['id']} {nm} {s['from']}→{s['to']} ({VK[s['view']]})","preset":pre,"stitch":stn,
              "spc":"[확인 필요]","sa":"[공장 기준]","ts":ts or "—","vis":("추정 · "+s["rule_id"]) if s["visibility"]=="inferred" else "보임",
              "st":st,"sop":f"{s['id']}: {pre}, {stn}"+(f", {ts}" if ts else "")+", 시접 [공장 기준]"})
    # BOM: 소재 + 부자재 (단추 수는 부위 count 합)
    btn=sum(c.get("count",0) for c,_ in flat if c["type"]=="button")+sum(c.get("count",0) for c,_ in flat if c["type"]=="collar.button_down" and c["view"]=="front")
    btn+= sum(c.get("count",0)*2 for c,_ in flat if c["type"]=="cuff.barrel")
    for i,m in enumerate(a["materials"],1):
        cls={"shell":"겉감","lining":"안감","interlining":"심지","trim":"부자재"}[m["role"]]
        row={"id":f"B{i:02d}","class":cls,"desc":m["hint"],"st":"needs_check" if m["confidence"]=="low" else "estimate","vis":m["visibility"]+(f" ({m['rule_id']})" if m.get("rule_id") else ""),
             "supplier":None,"comp":"[확인 필요]" if m["role"] in("shell","lining") else None,"pdf":"P2.BOM"+(" / P0.BOM" if i<=4 else "")}
        if "단추" in m["hint"]: row["qty"]=f"{btn}개 (도식 계산, 여분 0)"
        out["bom"].append(row)
    # 확인 필요 질문, 주의사항
    out["questions"]=[q|{"pdf":"P3.Q"} for q in a["needs_confirmation"]]
    n_inf=sum(1 for s in a["seams"] if s["visibility"]=="inferred")
    out["notes"]=[f"★ "+c["basis"] for c,_ in flat if c["visibility"]=="confirmed" and c["part"] in("neck_collar","decoration")][:2]+[
        f"추정 재봉선 {n_inf}개 → P1 △추정 · P3", f"확인 필요 질문 {len(out['questions'])}건 → P3.Q"]+a.get("warnings",[])
    V["ws.n.estimates"]=val(out["notes"][-2-len(a.get('warnings',[])):],"estimate","auto")
    empty=[k for k,x in V.items() if x["st"]=="empty"]
    out["banner"]=f"미완성 {len(empty)}건 (사용자 입력 칸) · 예시 값 (EXAMPLE)"
    out["empty_required"]=empty
    return out

if __name__=="__main__":
    import ex_data
    for n,a in [("shirt",ex_data.SHIRT),("dress",ex_data.DRESS)]:
        json.dump(a,open(os.path.join(OUT,"examples",f"ex_{n}_analysis.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
        f=build(a)
        json.dump(f,open(os.path.join(OUT,"examples",f"ex_{n}_worksheet.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
        print(n, len(f["detail_specs"]), "DS", len(f["detail_views"]), "DV", [ (v['id'],v['title'],v['cell']) for v in f["detail_views"]])
