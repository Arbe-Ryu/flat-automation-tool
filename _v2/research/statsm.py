import json,statistics as st
TYPES={'tee':['반소매티셔츠'],'shirt':['셔츠'],'jacket':['블레이져'],'pants':['바지'],'coat':['코트']}
def q(v,p): v=sorted(v); return v[min(len(v)-1,int(round(p*(len(v)-1))))]
def grp(s):
    s=s.strip().upper()
    return 'L100' if s in ('L','100','L(100)','100(L)') else ('M' if s=='M' else None)
R={};SRC=[]
for c,ts in TYPES.items():
    d=json.load(open(f'msm_{c}.json'))
    seen=set();rows={'M':[],'L100':[]}
    for x in d:
        g=grp(x['size'])
        if not g or x['type'] not in ts or (x['goodsNo'],g) in seen: continue
        seen.add((x['goodsNo'],g))
        it={k.replace(' ',''):v for k,v in x['items'].items() if v and v>5}
        rows[g].append(it); SRC.append([c,x['goodsNo'],x['brand'],x['name'],x['size'],g,x['url'],x['api'],json.dumps(it,ensure_ascii=False)])
    R[c]={}
    for g,rr in rows.items():
        R[c][g]={'N':len(rr)}
        for k in sorted({k for r in rr for k in r}):
            v=[r[k] for r in rr if k in r]
            R[c][g][k]=dict(n=len(v),med=round(st.median(v),1),p5=q(v,.05),p95=q(v,.95))
json.dump(R,open('statsm.json','w'),ensure_ascii=False,indent=1)
import csv
with open('msm_sources.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['category','goodsNo','brand','name','size','group','product_url','api','items']); w.writerows(SRC)
for c in R:
  for g in R[c]: print(c,g,{k:(v if k=='N' else (v['n'],v['med'],v['p5'],v['p95'])) for k,v in R[c][g].items()})
