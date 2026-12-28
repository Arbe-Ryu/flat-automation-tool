import json,statistics as st
TYPES={'pants':['바지'],'skirt':['스커트'],'dress':['원피스'],'jacket':['블레이져'],'coat':['코트'],'shirt':['셔츠'],'tee':['반소매티셔츠']}
def load(c):
    d=json.load(open(f'ms_{c}.json')); u={x['goodsNo']:x for x in d}.values()
    out=[]
    for x in u:
        if x['type'] not in TYPES[c]: continue
        it={k.replace(' ',''):v for k,v in x['items'].items() if v and v>5}
        if c=='skirt' and it.get('밑단단면',0)>150: it.pop('밑단단면')
        x['it']=it; out.append(x)
    return out
def q(v,p): v=sorted(v); return v[min(len(v)-1,int(round(p*(len(v)-1))))]
def summ(rows,k):
    v=[r['it'][k] for r in rows if k in r['it']]
    if not v: return None
    return dict(n=len(v),med=round(st.median(v),1),p5=q(v,.05),p95=q(v,.95))
if __name__=='__main__':
    R={}
    for c in TYPES:
        rows=load(c); R[c]={'N':len(rows)}
        keys=sorted({k for r in rows for k in r['it']})
        for k in keys: R[c][k]=summ(rows,k)
        if c=='skirt':
            mid=[r for r in rows if r['it'].get('총장',0)>=60]; R['skirt_midi']={'N':len(mid)}
            for k in keys: R['skirt_midi'][k]=summ(mid,k)
    json.dump(R,open('stats.json','w'),ensure_ascii=False,indent=1)
    for c,v in R.items(): print(c,v)
    # relations
    P=load('pants')
    def frac(rows,f,need):
        rr=[r['it'] for r in rows if all(k in r['it'] for k in need)]
        ok=sum(1 for r in rr if f(r)); return f"{ok}/{len(rr)}"
    print('pants waist<=hip',frac(P,lambda r:r['허리단면']<=r['엉덩이단면'],['허리단면','엉덩이단면']))
    print('pants 2*thigh>=hip',frac(P,lambda r:2*r['허벅지단면']>=r['엉덩이단면'],['허벅지단면','엉덩이단면']))
    print('pants rise<total-rise (rise<inseam)',frac(P,lambda r:r['밑위']<r['총장']-r['밑위'],['밑위','총장']))
    print('pants hem<=thigh',frac(P,lambda r:r['밑단단면']<=r['허벅지단면'],['밑단단면','허벅지단면']))
    S=load('skirt')
    print('skirt waist<=hip',frac(S,lambda r:r['허리단면']<=r['엉덩이단면'],['허리단면','엉덩이단면']))
    print('skirt hem>=hip',frac(S,lambda r:r['밑단단면']>=r['엉덩이단면'],['밑단단면','엉덩이단면']))
    for c in ['shirt','tee','jacket','coat','dress']:
        L=load(c)
        print(c,'opening<=armhole',frac(L,lambda r:r['소매부리단면']<=r['암홀'],['소매부리단면','암홀']),
              'shoulder<=2*chest',frac(L,lambda r:r['어깨너비']<=2*r['가슴단면'],['어깨너비','가슴단면']),
              'hem>=chest',frac(L,lambda r:r['밑단단면']>=r['가슴단면'],['밑단단면','가슴단면']))
