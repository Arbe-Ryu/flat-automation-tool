# -*- coding: utf-8 -*-
import json, os
from gen import md_table, OUT
from map_analysis import FIELDS
STK={"confirmed":"확정","estimate":"추정","needs_check":"[확인 필요]","empty":"(빈칸)","na":"—"}
def fmt(v):
    if v is None: return ""
    if isinstance(v,(dict,list)): return json.dumps(v,ensure_ascii=False)
    return str(v)
def shown(x):  # PDF 표기 규칙
    v=fmt(x.get("v") if "v" in x else x.get("base"))
    st=x["st"]
    if st=="estimate": return f"*{v}* (추정)"
    if st=="needs_check": return (v+" " if v else "")+"[확인 필요]"
    if st=="empty": return "(빈칸 · 미완성)"
    return v
L=["""# 예시: 분석 결과 → 채워진 작업지시서 (셔츠 1벌, 장식 많은 원피스 1벌)

> **예시 값 (EXAMPLE) — 실제 제품·실측 아님.** 분석 결과 JSON은 손으로 만든 예시이고, 채워진 작업지시서는 `_build/map_analysis.py`(매핑 참조 구현)가 그 JSON에서 자동으로 만든 결과다. 셔츠 cm 값은 shirt_basic 1.2.0 기본값(Techpackz Oxford M)과 같아지도록 비율을 잡았다. 원피스는 MVP 템플릿이 없어 블록 + 부위 조합으로 적었고, cm는 예시 기준 치수(총장 120 cm, 사용자 입력 가정) × 예시 비율이다.

PDF 표기: 추정 = *회색 기울임* + '(추정)', 추론 재봉선 = △추정, 확인 필요 = '[확인 필요]', 사용자 입력 칸이 비면 빈칸 + 1쪽 상단 '미완성 n건' 띠.

파일: `examples/ex_shirt_analysis.json` → `examples/ex_shirt_worksheet.json`, `examples/ex_dress_analysis.json` → `examples/ex_dress_worksheet.json`
"""]
for n,title in [("shirt","1. 여성 옥스퍼드 버튼다운 셔츠 (앞 플랫레이 사진 1장)"),("dress","2. 레이스 요크·비즈·퍼프 소매·3단 티어·러플 맥시 원피스 (앞 플랫레이 사진 1장)")]:
    a=json.load(open(os.path.join(OUT,"examples",f"ex_{n}_analysis.json")))
    f=json.load(open(os.path.join(OUT,"examples",f"ex_{n}_worksheet.json")))
    L.append(f"\n## {title}\n\n**띠:** {f['banner']}\n\n### P0 헤더 (분석이 채운 칸 + 빈 칸)\n\n")
    L.append(md_table([(k,FIELDS[k]["ko"],shown(x),STK[x["st"]],x["src"]) for k,x in f["values"].items() if k.startswith("ws.h.")],["필드","이름","PDF에 찍히는 값","상태","출처"]))
    L.append("\n\n### SIZE SPEC (P0.SPEC / P4.POM)\n\n")
    L.append(md_table([(p["code"],p["name"],shown(p),p.get("tol","[확인 필요]"),p["src"]+(f" · 신뢰도 {p['conf']}" if p.get("conf") else "")) for p in f["pom"]],["코드","측정 부위","기준 사이즈 값 (cm)","공차","출처"]))
    L.append("\n\n### 디테일 사양표 (P1.DS) · 콜아웃\n\n")
    L.append(md_table([(d["id"],d["calloutId"],d["part"],d["label"],fmt(d["count_dir"]),d["visibility"],STK[d["st"]]) for d in f["detail_specs"]],["DS","콜아웃","부위 / 유형","이름","수·방향·좌우","판독","상태"]))
    L.append("\n\n### 재봉선 (P1.VIEW, 기준점 → 기준점)\n\n")
    L.append(md_table([(s["id"],s["kind"],s["part"],s["view"],f"{s['from']} → {s['to']}",s["visibility"]+(f" · {s['rule_id']}" if s.get("rule_id") else ""),s["pdf"]) for s in f["seams"]],["id","종류","부위","뷰","구간","판독·규칙","PDF"]))
    L.append("\n\n### 봉제 사양 (P3.SEAM + SOP)\n\n")
    L.append(md_table([(c["loc"],c["preset"],c["stitch"],c["spc"],c["sa"],c["ts"],c["vis"]) for c in f["construction"]],["위치","봉제 형태","스티치 (ISO 4915)","땀수","시접","상침","판독"]))
    L.append("\n\n### 원단·부자재 (P2.BOM, 앞 4행은 P0.BOM)\n\n")
    L.append(md_table([(b["id"],b["class"],b["desc"]+(" (추정)" if b["st"]=="estimate" else " [확인 필요]" if b["st"]=="needs_check" else ""),b.get("qty",""),b["vis"]) for b in f["bom"]],["ID","구분","품명","장당 소요량","판독"]))
    L.append("\n\n### 디테일 확대도 배치 (P1-D, 1:2)\n\n")
    L.append(md_table([(v["id"],v["title"],v["calloutId"],v["trigger"],v["priority"],f"{v['crop_mm'][0]} × {v['crop_mm'][1]}",v["cell"],"추정 띠" if v["estimate_band"] else "") for v in f["detail_views"]],["D","부위","콜아웃","조건","순위","크롭 지면 mm","칸","비고"]))
    L.append("\n\n### 작업 시 주의사항 (P0.NOTE) · 확인 질문 (P3.Q)\n\n"+"\n".join("- "+x for x in f["notes"])+"\n\n")
    L.append(md_table([(q["target"],q["q"],q["rule_id"]) for q in f["questions"]],["대상","질문","규칙"]))
    L.append("\n")
open(os.path.join(OUT,"examples","examples_filled_v1.md"),"w",encoding="utf-8").write("".join(L)); print("ok")
