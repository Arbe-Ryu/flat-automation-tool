import json,re,os,csv,statistics
import numpy as np
R=os.path.dirname(os.path.abspath(__file__))
def L(fn):
    p=os.path.join(R,fn); return json.load(open(p)) if os.path.exists(p) else []
EXN=re.compile(r'오버|루즈|박스|와이드|빅핏|민소매|슬리브리스|나시|블라우스|니트|카라|칼라|폴로|PK|원피스|롱슬리브|긴소매|긴팔|맨투맨|스웨트|풀오버|후드|후디|가디건|카디건|베스트|(?<!티)셔츠')
def f(v):
    try:
        v=float(str(v).strip()); return v if v>0 else None
    except: return None
MCOL=('M','66','M(66)','66(M)','M/66','66/M','FREE(M)')
rows=[]
# ---- A: Samsung C&T tables embedded in Musinsa goods detail (8seconds / Beanpole Ladies)
seen=set()
for fn,lab in (('ms_tables.json','SSF표(무신사 상세)'),('ms_tables2.json','SSF표(무신사 상세)'),('wc_tables.json','SSF표(W컨셉 상세)')):
    for x in L(fn):
        if x['goodsNo'] in seen: continue
        seen.add(x['goodsNo'])
        for t in x['tables']:
            hdr=[c.replace(' ','').upper() for c in t[0]]
            ci=next((i for i,c in enumerate(hdr) if c in MCOL),None)
            if ci is None: continue
            m={}
            for r in t[1:]:
                if len(r)>ci: m[r[0].replace(' ','')]=r[ci]
            g=lambda *ks: next((f(m[k]) for k in ks if k in m and f(m[k])),None)
            chest=g('가슴둘레'); hem=g('밑단둘레')
            neck_key=next((k for k in m if k.startswith('목너비')),None)
            rows.append(dict(src=lab,goodsNo=x['goodsNo'],brand=x['brand'],name=x['name'],style=(x.get('styleNo') or ''),size=t[0][ci],
                url=x['url'],api=x['api'],
                chest_half=chest/2 if chest and chest>70 else chest, hem_half=hem/2 if hem and hem>60 else hem,
                neck=f(m.get(neck_key)) if neck_key else None, neck_method=('목너비(RIB제외)=봉제선 안쪽, 표 명시' if neck_key and 'RIB' in neck_key else ('목너비, 표에 측정법 미표기 [확인 필요]' if neck_key else '')),
                bicep=g('소매통너비'), armhole=g('암홀길이','암홀'), armhole_method=('암홀길이, 직선/곡선 미표기 [확인 필요]' if g('암홀길이','암홀') else ''),
                shoulder=g('어깨너비'), sleeve=g('소매길이'), opening=g('소맷부리너비'), length=g('옷길이'),
                conv='가슴둘레·밑단둘레 ÷2 (둘레→단면)'))
            break
# ---- B: Musinsa actual-size API
seenB=set()
for fn in ('ms_tee_fit.json','ms_tee_fit2.json','../../_v2/research/ms_tee.json'):
    for x in L(fn):
        if x['goodsNo'] in seenB or x['goodsNo'] in seen: continue
        if not x.get('type') or not x['type'].startswith('반소매'): continue
        seenB.add(x['goodsNo']); it=x['items']
        rows.append(dict(src='무신사 실측 API',goodsNo=x['goodsNo'],brand=x['brand'],name=x['name'],style='',size=x['size'],url=x['url'],api=x['api'],
            chest_half=f(it.get('가슴단면')),hem_half=f(it.get('밑단단면')),neck=None,neck_method='',bicep=None,
            armhole=f(it.get('암홀')),armhole_method=('무신사 암홀 = SP→진동 밑점 직선 (S7)' if f(it.get('암홀')) else ''),
            shoulder=f(it.get('어깨너비')),sleeve=f(it.get('소매길이')),opening=f(it.get('소매부리단면')),length=f(it.get('총장')),conv='단면 그대로'))
# ---- filter
def keep(r):
    if EXN.search(r['name'] or ''): return 'name_excl'
    if not r['chest_half'] or not (41<=r['chest_half']<=47): return 'chest_out'
    if r['src'].startswith('SSF') and '에잇' in (r['brand'] or '') and r['style'][:1]=='4': return 'mens_code(8seconds 4xxxxx)'
    if r['src'].startswith('SSF') and r['sleeve'] and r['sleeve']>30: return 'long_sleeve'
    return ''
NECKX=re.compile(r'브이|V넥|V-넥|스퀘어|보트|U넥|유넥|헨리|오프숄더|맞턱|하이넥|터틀|모크|홀터|슬릿|드레이프|카울|셔링넥')
for r in rows:
    r['excl']=keep(r); r['neckline']='V/스퀘어/보트 등 변형' if NECKX.search(r['name'] or '') else '라운드(크루) 추정'
# plausibility (parse typos like '.6', '6.5')
PL=dict(hem_half=(30,70),neck=(10,32),bicep=(10,30),armhole=(12,30),shoulder=(28,60),opening=(10,25),sleeve=(5,35),length=(35,80))
for r in rows:
    r['dropped']=[]
    for k,(a,b) in PL.items():
        if r[k] is not None and not (a<=r[k]<=b): r['dropped'].append(f'{k}={r[k]}'); r[k]=None
# dedupe colour variants: same brand + identical measurement tuple
K=('chest_half','hem_half','neck','bicep','armhole','shoulder','sleeve','opening','length')
uniq={};
for r in rows:
    if r['excl']: continue
    key=(r['brand'],)+tuple(r[k] for k in K)
    if key in uniq: uniq[key]['variants'].append(r['goodsNo']); r['dup_of']=uniq[key]['goodsNo']
    else: r['variants']=[r['goodsNo']]; r['dup_of']=''; uniq[key]=r
U=list(uniq.values())
def st(vals):
    v=np.array(vals,float); return dict(n=len(v),med=round(float(np.median(v)),2),p10=round(float(np.percentile(v,10)),2),p90=round(float(np.percentile(v,90)),2),min=float(v.min()),max=float(v.max()))
res={}
for k in K:
    vals=[r[k] for r in U if r[k] is not None]
    if vals: res[k]=st(vals)
    for src in ('SSF','무신사'):
        vs=[r[k] for r in U if r[k] is not None and r['src'].startswith(src)]
        if vs: res[k+'@'+src]=st(vs)
DES=re.compile(r'변형|레이스|언밸런스|프릴|셔링|쉬어|레이어드|꼬임|장식|맞턱|스터드|핫픽스|트리밍|브이|V넥|스퀘어|보트|헨리')
vs=[r['neck'] for r in U if r['neck'] and not DES.search(r['name'])]
if vs: res['neck@basic_crew']=st(vs)
vs=[r['neck']/r['shoulder'] for r in U if r['neck'] and r['shoulder'] and not DES.search(r['name'])]
if vs: res['ratio neck/shoulder@basic_crew']={kk:(round(vv,3) if isinstance(vv,float) else vv) for kk,vv in st(vs).items()}
for r in rows: r['basic_crew']='Y' if not DES.search(r['name'] or '') else 'N'
for nl in ('라운드','변형'):
    vs=[r['neck'] for r in U if r['neck'] and r['neckline'].startswith(nl[:2])]
    if vs: res['neck@'+nl]=st(vs)
    vs=[r['neck']/r['shoulder'] for r in U if r['neck'] and r['shoulder'] and r['neckline'].startswith(nl[:2])]
    if vs: res['ratio neck/shoulder@'+nl]={kk:(round(vv,3) if isinstance(vv,float) else vv) for kk,vv in st(vs).items()}
ratios={'bicep/armhole':('bicep','armhole'),'hem/chest':('hem_half','chest_half'),'neck/shoulder':('neck','shoulder'),'bicep/chest':('bicep','chest_half'),'armhole/chest':('armhole','chest_half'),'opening/bicep':('opening','bicep')}
for nm,(a,b) in ratios.items():
    vs=[r[a]/r[b] for r in U if r[a] and r[b]]
    if vs: res['ratio '+nm]={kk:(round(vv,3) if isinstance(vv,float) else vv) for kk,vv in st(vs).items()}
res['hem>chest count']=sum(1 for r in U if r['hem_half'] and r['hem_half']>r['chest_half']), sum(1 for r in U if r['hem_half'])
res['counts']=dict(raw=len(rows),kept=sum(1 for r in rows if not r['excl']),unique=len(U),excl={e:sum(1 for r in rows if r['excl']==e) for e in set(r['excl'] for r in rows) if e})
json.dump(dict(stats=res),open(os.path.join(R,'tee_fit_stats.json'),'w'),ensure_ascii=False,indent=1)
out='/workspace/flat-tool/_v2/research/tee_fit_sources.csv'
with open(out,'w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh)
    w.writerow(['used','exclude_reason','dup_of','source','brand','goodsNo','style_no','name','size','product_url','data_url',
        'chest_half_cm','hem_half_cm','neck_width_cm','neck_method','bicep_cm','bicep_method','armhole_cm','armhole_method','shoulder_cm','sleeve_length_cm','sleeve_opening_half_cm','body_length_cm','conversion','dropped_implausible','neckline','basic_crew'])
    for r in rows:
        used='Y' if (not r['excl'] and not r.get('dup_of')) else 'N'
        w.writerow([used,r['excl'],r.get('dup_of',''),r['src'],r['brand'],r['goodsNo'],r['style'],r['name'],r['size'],r['url'],r['api'],
            r['chest_half'],r['hem_half'],r['neck'],r['neck_method'],r['bicep'],('소매통너비(단면), 측정 위치 미표기 [확인 필요]' if r['bicep'] else ''),
            r['armhole'],r['armhole_method'],r['shoulder'],r['sleeve'],r['opening'],r['length'],r['conv'],';'.join(r['dropped']),r['neckline'],r.get('basic_crew','')])
print(json.dumps(res,ensure_ascii=False,indent=0))
