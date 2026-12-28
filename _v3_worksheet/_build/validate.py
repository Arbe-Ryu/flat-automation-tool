# -*- coding: utf-8 -*-
import json, os, re
from gen import worksheet, taxonomy, rules, OUT
ws,tx,ru=worksheet(),taxonomy(),rules()
base=[x["field_key"] for x in json.load(open("/workspace/flat-tool/_v2_1_details/field_definitions_v21.json")) if x["legacy_id"] not in("F04-08","F04-09","F06-15","F06-16","F08-09","F08-10")]
assert len(base)==103, len(base)
B=set(base); err=[]; used=set()
for s in ws["sections"]:
    for f in s["fields"]:
        keys=[k for k in re.findall(r"[a-z]+\.[a-z_]+",f["fk"]) if k in B]
        if not keys and "분석 결과" not in f["fk"]: err.append(("fk",f["id"],f["fk"]))
        used|=set(keys)
cells={c["id"].split(".")[0]+"."+c["id"].split(".")[1].split("/")[0] for p in ws["pages"] for c in p["cells"]}
for s in ws["sections"]:
    for f in s["fields"]:
        for c in f["pdf"]:
            if c.startswith("*") or c.startswith("("): continue
            k=".".join(c.split(".")[:2]).split("(")[0]
            if k not in cells and c.split(".")[0] not in ("P1-D",): err.append(("cell",f["id"],c))
A={a["id"] for a in tx["anchors"]}; SEAMIDS={s["id"] for s in tx["base_seams"]}
def ep_ok(e):
    if e.startswith("<") or e.startswith("seam:") or e.startswith("param:"): return True
    e=e.rstrip("'")
    m=re.match(r"^([A-Z_0-9]+)(\+param:[a-z_]+)?$",e)
    if m: return m.group(1) in A or m.group(1).startswith(("POC_","STAND","CUFF"))
    m=re.match(r"^([A-Z_]+)(~([A-Z_0-9]+))?@[\w.*<> ]+$",e)
    if m: return m.group(1) in A and (not m.group(3) or m.group(3) in A)
    return False
for p in tx["parts"]:
    for t in p["types"]:
        for s in t["seams"]:
            for e in (s["from"],s["to"]):
                if not ep_ok(e): err.append(("tx-ep",p["id"],t["id"],e))
R={r["id"]:r for r in ru["rules"]}
for r in ru["rules"]:
    for l in r["lines"]:
        for e in (l["from"],l["to"]):
            if not ep_ok(e): err.append(("rule-ep",r["id"],e))
    if "cons" in r:
        if r["cons"]["preset"] not in ru["presets"]: err.append(("preset",r["id"]))
        for st in r["cons"]["stitch"].split("+"):
            if st not in ru["stitch"] and st!="—": err.append(("stitch",r["id"],st))
TY={(p["id"],t["id"]) for p in tx["parts"] for t in p["types"]}
for n in ("shirt","dress"):
    a=json.load(open(os.path.join(OUT,"examples",f"ex_{n}_analysis.json")))
    def walk(cs):
        for c in cs:
            if (c["part"],c["type"]) not in TY: err.append(("ex-type",n,c["id"]))
            if c["visibility"]=="inferred" and c.get("rule_id") not in R: err.append(("ex-rule",n,c["id"]))
            if c.get("rule_id") and c["rule_id"] not in R: err.append(("ex-rule?",n,c["id"]))
            walk(c.get("children",[]))
    walk(a["components"])
    for s in a["seams"]:
        for e in (s["from"],s["to"]):
            if not ep_ok(e): err.append(("ex-ep",n,s["id"],e))
        if s["visibility"]=="inferred" and s.get("rule_id") not in R: err.append(("ex-srule",n,s["id"]))
        pp=s["part"].split(".",1)
        if len(pp)==2 and tuple(pp) not in TY: err.append(("ex-spart",n,s["id"]))
    for q in a["needs_confirmation"]:
        if q["rule_id"] not in R: err.append(("ex-q",n,q))
print("103 base keys used:",len(used),"/ 103; not used:",sorted(B-used))
print("errors:",len(err)); [print(" ",e) for e in err]
