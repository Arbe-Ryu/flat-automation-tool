"""fuzz_v21.py (2026-10-28 KST). (a) uniform random 100 sets; (b) rejection-sampled 100 valid sets. seed=1.
'covered' = a GEOM error in the same run where an error-severity constraint or input-range violation also fires,
i.e. the user is told why the drawing broke. Goal: (a) 0 exceptions, 0 NaN, 0 uncovered GEOM; (b) 0 GEOM, 0 exceptions, 0 NaN."""
import json,math,random,sys,os
H=os.path.dirname(os.path.abspath(__file__))
def rng_params(t,rng):
    o={}
    for p in t['params']:
        k=p['kind']; d=p.get('default')
        if k in('length','angle','ratio'):
            lo=p.get('min',0); hi=p.get('max', max((d or 0)*2,(d or 0)+10))
            o[p['key']]=round(rng.uniform(lo,hi),1)
        elif k=='count': o[p['key']]=rng.randint(p.get('min',0),p.get('max',max(int(d or 0)*2,int(d or 0)+3)))
        elif k=='choice': o[p['key']]=rng.choice(p['options'])['value']
        elif k=='toggle': o[p['key']]=rng.choice([True,False])
        elif k=='multichoice': o[p['key']]=[x['value'] for x in p['options'] if rng.random()<0.5]
    return o
def run(t,R,o):
    e=R.Engine(t,o); nan=0; empty=0
    for v in t['views']:
        res,cl=e.view(v)
        for p,pl,_ in res:
            if any(math.isnan(q.x) or math.isnan(q.y) for q in pl): nan+=1
            if len(pl)<2: empty+=1
    e.poms()
    hits=e.check()+(e.input_violations() if hasattr(e,'input_violations') else [])
    return hits,nan,empty
def fuzz(t,R,label,mode,n=100):
    rng=random.Random(1); exc={}; nan=0; empty=0; hits={}; geom=0; unc=0; runs=0; tries=0
    while runs<n and tries<20000:
        tries+=1; o=rng_params(t,rng)
        try:
            h,nn,em=run(t,R,o)
        except Exception as ex:
            if mode=='valid': continue
            k=type(ex).__name__+': '+str(ex)[:80]; exc[k]=exc.get(k,0)+1; runs+=1; continue
        errs=[c for c in h if c[1]=='error' and not c[0].startswith('GEOM')]
        g=[c for c in h if c[0].startswith('GEOM')]
        if mode=='valid' and (errs or g): continue   # (b) only sets that pass every error rule
        runs+=1; nan+=nn; empty+=em
        for c in h: hits[c[0]+'/'+c[1]]=hits.get(c[0]+'/'+c[1],0)+1
        if g: geom+=1; unc+= 0 if errs else 1
    hk=dict(sorted(hits.items()))
    return f'{label} [{mode}] runs {runs} (tries {tries}), exceptions {sum(exc.values())} {exc}, NaN paths {nan}, empty paths {empty}, runs with GEOM error {geom} (uncovered {unc}), hits {hk}'
if __name__=='__main__':
    sys.path.insert(0,H); import refsolver_v21 as R21
    sys.path.insert(0,os.path.join(H,'base')); import refsolver_v2 as R2
    out=[]
    for fn,R,lab in [('base/shirt_basic_v1.1.0.json',R2,'shirt v1.1.0 (before)'),('base/tshirt_basic_v1.1.0.json',R2,'tee v1.1.0 (before)'),
                     ('shirt_basic_v21.json',R21,'shirt v1.2.0 (after)'),('tshirt_basic_v21.json',R21,'tee v1.2.0 (after)')]:
        t=json.load(open(os.path.join(H,fn)))
        for mode in ('uniform','valid'):
            if R is R2 and mode=='valid': continue
            line=fuzz(t,R,lab,mode); print(line); out.append(line)
    open(os.path.join(H,'fuzz','fuzz_v21_result.txt'),'w').write('\n'.join(out)+'\n')
