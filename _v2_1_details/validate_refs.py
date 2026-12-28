"""validate_refs.py (v2.1-details, 2026-10-28 KST)
Static + dynamic reference validation for parametric flat templates.
usage: python3 validate_refs.py TEMPLATE.json [--engine v21|v2] ; exit 1 when any ERROR.
Static : S01 callout target  S02 POM refs  S03 pomCode<->POM  S04 seg/offsetOf/trimTo refs  S05 identifiers in every expression
         S06 choice literals  S07 orphan params  S08 details/crop refs  S09 detailSpec<->callout (DR-28)  S10 ko/en labels  S11 text placeholders
Dynamic: D01 each visible callout's target is drawn (non-empty) for every single-option variant  D02 visible POM measurable  D03 no exception / NaN."""
import json, re, sys, os, math, copy, itertools
HERE=os.path.dirname(os.path.abspath(__file__))
FUNCS={'count','sin','cos','tan','atan2','min','max','abs','sqrt','clamp','if','_if','P','V','dist','xAtY','yAtX','round','len','has','norm','lerp','not','and','or','True','False','x','y','pi'}
STR=re.compile(r"'[^']*'|\"[^\"]*\"")
ID=re.compile(r"(?<![\.\w])([A-Za-z_][A-Za-z0-9_]*)('?)")
def idents(e):
    if not isinstance(e,str): return []
    e2=STR.sub(' ',e); return [(m.group(1),m.group(2)) for m in ID.finditer(e2)]
def walk_exprs(o,path=''):
    """yield (where, expr) for every expression-valued field"""
    EXPR_KEYS={'x','y','expr','visibleIf','mirrorIf','distanceCm','count','first','last','diameterCm','lengthCm','startOffsetCm','towardEdge','dir','p','hidden','minExpr','maxExpr','marginCm','dimLabel','anchor','dxCm','dyCm','widthCm','heightCm','step','x0','y0','x1','y1','orientation'}
    if isinstance(o,dict):
        for k,v in o.items():
            if k in ('label','text','message','howToMeasure','note','options','basis','default','id','pathId','layer','type','view','kind','unit','group','code','ref','status','source','variant','marker','sourceView','calloutId','params','realValueParams','pathIds','closureIds','trimTo','trimMode','side','axis','on','from','to','param','target','fill','arrows','half','pom','grain','segs','seriesKey','dims','paths','closures','callouts','measure','sizes','pairWith','rangeStatus'):
                if k=='segs' and isinstance(v,list):
                    for i,sg in enumerate(v):
                        for j,a in enumerate(sg[1:]): yield (f'{path}.segs[{i}][{j+1}]',a)
                elif k in('paths','closures','callouts','measure','options') or isinstance(v,(dict,list)) and k not in('label','text','message','howToMeasure','note','basis','default'):
                    yield from walk_exprs(v,f'{path}.{k}')
                continue
            if k=='orientation':
                if v not in('vertical','horizontal','along'): yield (f'{path}.{k}',v)
                continue
            if k=='derived' and isinstance(v,dict):
                for dk,dv in v.items(): yield (f'derived.{dk}',dv)
                continue
            if k in EXPR_KEYS and isinstance(v,(str,int,float)) and not isinstance(v,bool): yield (f'{path}.{k}',v)
            elif isinstance(v,(dict,list)): yield from walk_exprs(v,f'{path}.{k}')
    elif isinstance(o,list):
        for i,v in enumerate(o):
            if isinstance(v,str) and path.endswith('.items'): yield (f'{path}[{i}]',v)
            else: yield from walk_exprs(v,f'{path}[{i}]')
def static(t):
    E=[];Wn=[]
    err=lambda c,m:E.append((c,m)); warn=lambda c,m:Wn.append((c,m))
    params={p['key']:p for p in t['params']}; derived=set(t.get('derived',{})); points=set(t.get('points',{}))
    settings=set((t.get('settings') or {}).keys()) if isinstance(t.get('settings'),dict) else set()
    known=set(params)|derived|points|settings|FUNCS
    specs={d['id']:d for d in t.get('detailSpecs',[])}
    used=set()
    # S05 identifiers
    for where,e in walk_exprs({k:v for k,v in t.items() if k not in('params',)}):
        for name,prime in idents(e):
            used.add(name)
            if prime and name not in points: err('S05',f'{where}: mirror point {name}\' undefined')
            elif name not in known: err('S05',f'{where}: identifier "{name}" undefined in "{e}"')
    for p in t['params']:
        for k in('visibleIf','minExpr','maxExpr'):
            if k in p:
                for name,_ in idents(p[k]):
                    used.add(name)
                    if name not in known: err('S05',f'param {p["key"]}.{k}: "{name}" undefined')
    # S06 choice literals
    alltxt=json.dumps({k:v for k,v in t.items() if k!='params'},ensure_ascii=False)
    for p in t['params']:
        if p['kind'] in('choice','multichoice'):
            vals={o['value'] for o in p['options']}
            for m in re.finditer(rf"\b{p['key']}\s*(?:==|!=)\s*\\?'([^'\\]*)\\?'",alltxt+json.dumps(t['params'],ensure_ascii=False)):
                if m.group(1) not in vals: err('S06',f'{p["key"]} compared with unknown literal \'{m.group(1)}\' (options {sorted(vals)})')
            for m in re.finditer(rf"has\(\s*{p['key']}\s*,\s*\\?'([^'\\]*)",alltxt):
                if m.group(1) not in vals: err('S06',f'has({p["key"]}, \'{m.group(1)}\') unknown option')
            d=p.get('default')
            if p['kind']=='choice' and d not in vals: err('S06',f'{p["key"]} default {d!r} not in options')
            if p['kind']=='multichoice' and any(x not in vals for x in d): err('S06',f'{p["key"]} default {d} not in options')
    # S03 pomCode <-> POM
    codes={m['code'] for m in t.get('poms',[])}
    for p in t['params']:
        if p.get('pomCode') and p['pomCode'] not in codes: err('S03',f'param {p["key"]} pom "{p["pomCode"]}" has no POM row')
    for m in t.get('poms',[]):
        ms=m['measure']
        if ms['type']=='param':
            if ms['param'] not in params: err('S02',f'POM {m["code"]} param {ms["param"]} undefined')
            elif params[ms['param']].get('pomCode')!=m['code']: warn('S03',f'POM {m["code"]} measures {ms["param"]} but the param has pom={params[ms["param"]].get("pomCode")}')
        if ms['type']=='straight':
            for k in('from','to'):
                q=ms[k].rstrip("'")
                if q not in points: err('S02',f'POM {m["code"]} {k} point {ms[k]} undefined')
        if ms['type']=='path':
            vw=[v for v in t['views'] if v['view']==m.get('view','front')]
            if vw and ms.get('pathId') not in {p['id'] for p in vw[0]['paths']}: err('S02',f'POM {m["code"]} path {ms.get("pathId")} not in view {m.get("view")}')
    # S01, S04, S11 per view
    for v in t['views']:
        pids=[p['id'] for p in v['paths']]; pidset=set(pids)
        cids={c.get('id') for c in v.get('closures',[]) if c.get('id')}
        for p in v['paths']:
            o=p.get('offsetOf')
            if o:
                if o['pathId'] not in pidset: err('S04',f'{v["view"]}.{p["id"]}: offsetOf {o["pathId"]} not in view')
                for tg in o.get('trimTo',[]):
                    if tg not in pidset: err('S04',f'{v["view"]}.{p["id"]}: trimTo {tg} not in view')
            for i,sg in enumerate(p.get('segs',[])):
                if sg[0] not in('M','L','C','Z','Q'): err('S04',f'{v["view"]}.{p["id"]} seg {i} op {sg[0]}')
            pw=p.get('pairWith')
            if pw and '.' in pw:
                vv,pp=pw.split('.',1); ov=[x for x in t['views'] if x['view']==vv]
                if not ov or pp not in {q['id'] for q in ov[0]['paths']}: err('S04',f'{v["view"]}.{p["id"]} pairWith {pw} missing')
            elif pw and pw not in pidset: err('S04',f'{v["view"]}.{p["id"]} pairWith {p["pairWith"]} missing')
        seen=set()
        for c in v.get('callouts',[]):
            if c['id'] in seen: err('S01',f'{v["view"]}: duplicate callout id {c["id"]}')
            seen.add(c['id']); tg=c['target']
            if tg.startswith('spec:'):
                if tg[5:] not in specs: err('S01',f'{v["view"]}.{c["id"]}: target {tg} - no such DetailSpec')
            elif tg not in pidset and tg not in cids:
                err('S01',f'{v["view"]}.{c["id"]}: target "{tg}" is not a path or closure in view {v["view"]}')
            for lang in('ko','en'):
                txt=(c.get('text') or {}).get(lang)
                if not txt: err('S10',f'{v["view"]}.{c["id"]}: text.{lang} missing')
                for ph in re.findall(r'\{(?:opt:)?([A-Za-z_][A-Za-z0-9_]*)\}',txt or ''):
                    if ph not in params and ph not in derived: err('S11',f'{v["view"]}.{c["id"]}: placeholder {{{ph}}} undefined')
                    used.add(ph)
            ko=(c.get('text') or {}).get('ko','')
            if '{' not in ko and re.search(r'\d+(\.\d+)?\s*(cm|mm|개|L)',ko):
                warn('S11',f'{v["view"]}.{c["id"]}: hard-coded number in callout text (goes stale when the param changes)')
    # S08 details
    for d in t.get('details',[]):
        vw=[v for v in t['views'] if v['view']==d['sourceView']]
        if not vw: err('S08',f'detail {d["id"]} sourceView {d["sourceView"]} missing'); continue
        ps={p['id'] for p in vw[0]['paths']}; cs={c.get('id') for c in vw[0].get('closures',[])}
        for pid in d['crop'].get('pathIds',[]):
            if pid not in ps: err('S08',f'detail {d["id"]} crop path {pid} missing')
        for cid in d['crop'].get('closureIds',[]):
            if cid not in cs: err('S08',f'detail {d["id"]} crop closure {cid} missing')
        for rp in d.get('realValueParams',[]):
            if rp not in params: err('S08',f'detail {d["id"]} realValueParam {rp} undefined')
            used.add(rp)
        if d.get('scale') not in (1,2,5,'auto'): err('S08',f'detail {d["id"]} scale {d.get("scale")} not in {{1,2,5,auto}} (DR-29)')
    # S09 DR-28 detailSpec <-> callout
    allc={c['id']:(v['view'],c) for v in t['views'] for c in v.get('callouts',[])}
    for s in specs.values():
        if s['calloutId'] not in allc: err('S09',f'DetailSpec {s["id"]} calloutId {s["calloutId"]} missing (DR-28)')
        for pk in s.get('params',[]):
            if pk not in params: err('S09',f'DetailSpec {s["id"]} param {pk} undefined')
            used.add(pk)
    # S07 orphan params
    for p in t['params']:
        if p['key'] not in used and not p.get('pomCode'): warn('S07',f'param {p["key"]} is not used by any drawing, callout, POM or spec')
    # S10 labels
    def lab(obj,where,key='label'):
        L=obj.get(key) or {}
        for lang in('ko','en'):
            if not L.get(lang): err('S10',f'{where}: {key}.{lang} missing')
    for p in t['params']:
        lab(p,f'param {p["key"]}')
        for o in p.get('options',[]): lab(o,f'param {p["key"]} option {o["value"]}')
    for m in t.get('poms',[]): lab(m,f'POM {m["code"]}')
    for c in t.get('constraints',[]): lab(c,f'constraint {c["id"]}','message')
    for d in t.get('details',[]): lab(d,f'detail {d["id"]}')
    return E,Wn
def variants(t):
    base={}
    yield 'default',{}
    for p in t['params']:
        if p['kind']=='choice':
            for o in p['options']:
                if o['value']!=p['default']: yield f'{p["key"]}={o["value"]}',{p['key']:o['value']}
        elif p['kind']=='toggle': yield f'{p["key"]}=on',{p['key']:True}
        elif p['kind']=='multichoice': yield f'{p["key"]}=all',{p['key']:[o['value'] for o in p['options']]}
        elif p['kind'] in('count','int') and p.get('max') is not None:
            yield f'{p["key"]}=max',{p['key']:p['max']}
    # pairs that gate each other
    yield 'pocket flap+round',{'pocket_type':'patch_flap','pocket_corner':'round','pocket_flap_button':True}
    yield 'artwork back',{'artwork_enabled':True,'artwork_view':'back'}
    yield 'tape+binding',{'back_neck_tape':True,'neck_trim_type':'binding'}
def dynamic(t,R):
    E=[]
    keys={p['key'] for p in t['params']}
    for name,ov in variants(t):
        ov={k:v for k,v in ov.items() if k in keys}
        try:
            e=R.Engine(t,ov)
            for v in t['views']:
                res,cl=e.view(v)
                drawn={p['id'] for p,pl,_ in res if pl}
                for p,pl,_ in res:
                    if any(math.isnan(q.x) or math.isnan(q.y) for q in pl): E.append(('D03',f'[{name}] {v["view"]}.{p["id"]} NaN'))
                cdrawn=set() if (cl and isinstance(cl[0],tuple) and len(cl[0])==3) else {c.get('id') for c,items in cl if items}   # v2 engine returns bare (x,y,r)
                for c in v.get('callouts',[]):
                    if 'visibleIf' in c and not e.ev(c['visibleIf']): continue
                    tg=c['target']
                    if tg.startswith('spec:'):
                        sp=next((s for s in t.get('detailSpecs',[]) if s['id']==tg[5:]),None)
                        if sp and 'visibleIf' in sp and not e.ev(sp['visibleIf']): E.append(('D01',f'[{name}] {v["view"]}.{c["id"]} shown but spec {tg} hidden'))
                    elif tg not in drawn and tg not in cdrawn:
                        E.append(('D01',f'[{name}] {v["view"]}.{c["id"]} shown but target "{tg}" not drawn'))
            for m in t.get('poms',[]):
                if 'visibleIf' in m and not e.ev(m['visibleIf']): continue
                try:
                    val=e.poms()[m['code']] if hasattr(e,'poms') else None
                    if val is None or (isinstance(val,float) and math.isnan(val)): E.append(('D02',f'[{name}] POM {m["code"]} not measurable'))
                except Exception as ex: E.append(('D02',f'[{name}] POM {m["code"]}: {ex}'))
        except Exception as ex:
            E.append(('D03',f'[{name}] exception {type(ex).__name__}: {ex}'))
    return E
if __name__=='__main__':
    a=sys.argv[1:]; eng='v21'
    if '--engine' in a: i=a.index('--engine'); eng=a[i+1]; del a[i:i+2]
    sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(HERE,'base'))
    if eng.endswith('.py'):   # explicit engine file, e.g. ../_v2/refsolver.py (read-only import)
        import importlib.util; sp=importlib.util.spec_from_file_location('eng_ext',eng); R=importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
    else: R=__import__('refsolver_v21' if eng=='v21' else 'refsolver_v2')
    bad=0
    for fn in a:
        t=json.load(open(fn)); E,Wn=static(t)
        D=dynamic(t,R) if not any(c=='S05' for c,_ in E) or True else []
        print(f'== {os.path.basename(fn)}  ({t.get("id")} {t.get("version")})')
        for c,m in E: print(f'  ERROR {c} {m}')
        for c,m in D: print(f'  ERROR {c} {m}')
        for c,m in Wn: print(f'  warn  {c} {m}')
        n=len(E)+len(D); bad+=n
        print(f'  -> {n} error(s), {len(Wn)} warning(s), variants checked: {sum(1 for _ in variants(t))}')
    sys.exit(1 if bad else 0)
