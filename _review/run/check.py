import json, math, random, re, sys
sys.argv=['x']
import refsolver as R
out=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.append(s)
names_fn={'sin','cos','tan','atan2','sqrt','abs','min','max','clamp','round','if','P','V','dist','xAtY','yAtX','len','x','y'}
for f in ['shirt_basic','tshirt_basic']:
    t=json.load(open(f'templates/{f}.json'))
    params={p['key'] for p in t['params']}; der=set(t['derived']); pts=set(t['points'])
    known=params|der|pts|names_fn
    P(f'== {f}: params {len(params)}, derived {len(der)}, points {len(pts)}')
    # collect all expressions
    exprs=[]
    for k,e in t['derived'].items(): exprs.append((f'derived.{k}',e))
    for k,e in t['points'].items(): exprs+= [(f'points.{k}.x',e['x']),(f'points.{k}.y',e['y'])]
    for v in t['views']:
        for p in v['paths']:
            for s in p.get('segs',[]):
                for a in s[1:]: exprs.append((f"{v['view']}.{p['id']}.seg",a))
            if 'offsetOf' in p: exprs.append((f"{v['view']}.{p['id']}.offset",p['offsetOf']['distanceCm']))
            if 'visibleIf' in p: exprs.append((f"{v['view']}.{p['id']}.visibleIf",p['visibleIf']))
        for c in v.get('closures',[]) or []:
            for k in ('count','first','last','diameterCm'): exprs.append((f"{v['view']}.closure.{k}",c[k]))
    for c in t['constraints']: exprs.append((f"constraint.{c['id']}",c['expr']))
    for p in t['params']:
        if 'visibleIf' in p: exprs.append((f"param.{p['key']}.visibleIf",p['visibleIf']))
    unk=set()
    for loc,e in exprs:
        s=re.sub(r"'[^']*'",'',str(e))
        for idn in re.findall(r"[A-Za-z_][A-Za-z_0-9]*'?",s):
            if idn not in known: unk.add((loc,idn))
    P(' unknown identifiers:',sorted(unk) or 'none')
    # xAtY usage and path refs inside points
    P(' points using xAtY/yAtX/len:',[k for k,e in t['points'].items() if re.search(r'xAtY|yAtX|len\(',e['x']+e['y'])])
    # orphan params
    used=' '.join(str(e) for _,e in exprs)+json.dumps(t['poms'])
    P(' orphan params (DR-01):',[p for p in params if not re.search(r'\b'+p+r'\b',used)])
    P(' pomCodes in params:',sorted(p.get('pomCode') for p in t['params'] if p.get('pomCode')),' poms defined:',[p['code'] for p in t['poms']])
    # POM measure resolution
    e=R.Engine(t)
    for pm in t['poms']:
        m=pm['measure']
        if m['type']=='straight':
            P('  POM',pm['code'],'straight',m['from'],m['to'],'from in points:',m['from'] in e.pts,'to in points:',m['to'] in e.pts)
    # non-spec keys
    allowedPath={'id','layer','segs','closed','fill','mirror','offsetOf','seamId','pairWith','visibleIf'}
    extra=set()
    for v in t['views']:
        for p in v['paths']:
            extra|=set(p)-allowedPath
            if 'offsetOf' in p: extra|={'offsetOf.'+k for k in p['offsetOf'] if k not in('pathId','distanceCm','side')}
            if p['layer'] not in ['outline','seam','topstitch','fold','hidden','center','gather','dart','pleat']: extra.add('layer:'+p['layer'])
            if 'offsetOf' in p and p['offsetOf'].get('side') not in ('in','out'): extra.add('side:'+str(p['offsetOf'].get('side')))
        for c in v.get('closures',[]) or []:
            bh=c.get('buttonhole',{})
            if bh.get('orientation') not in ('vertical','horizontal'): extra.add('buttonhole.orientation:'+str(bh.get('orientation')))
            if bh.get('side') not in ('right','left'): extra.add('buttonhole.side:'+str(bh.get('side')))
    P(' keys/values outside TS types 13-2:',sorted(extra))
    # symmetry, NaN, joinMirror endpoints
    def analyse(over):
        e=R.Engine(t,over); issues=[]
        for k,p in e.pts.items():
            if math.isnan(p.x) or math.isnan(p.y) or math.isinf(p.x): issues.append('NaN '+k)
        for v in t['views']:
            res,cl=e.view(v)
            for p,pl,closed in res:
                if any(math.isnan(q.x) or math.isnan(q.y) for q in pl): issues.append('NaN path '+p['id'])
            for p in v['paths']:
                if p.get('joinMirror'):
                    pl=e.poly(p['segs'])
                    if abs(pl[0].x)>0.01 or abs(pl[-1].x)>0.01: issues.append(f"joinMirror end off-axis {v['view']}.{p['id']} {pl[0]} {pl[-1]}")
        return issues,e.check()
    iss,cv=analyse(None); P(' default: issues',iss,'constraint violations',cv)
    random.seed(1); fails=0; exc={}; cvc={}
    for i in range(100):
        o={}
        for p in t['params']:
            if p['kind'] in('length','angle','ratio'): o[p['key']]=round(random.uniform(p['min'],p['max']),1)
            elif p['kind']=='count': o[p['key']]=random.randint(p['min'],p['max'])
            elif p['kind']=='choice': o[p['key']]=random.choice(p['options'])['value']
            elif p['kind']=='toggle': o[p['key']]=random.choice([True,False])
        try:
            iss,cv=analyse(o)
            if iss: fails+=1; exc.setdefault(iss[0][:60],0); exc[iss[0][:60]]+=1
            for c in cv: cvc[c[0]]=cvc.get(c[0],0)+1
        except Exception as ex:
            fails+=1; k=type(ex).__name__+': '+str(ex)[:80]; exc[k]=exc.get(k,0)+1
    P(' fuzz 100 (seed 1): failing runs',fails, exc, 'constraint hits', cvc)
open('/workspace/flat-tool/_review/check_output.txt','w').write('\n'.join(out))
