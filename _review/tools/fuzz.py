import json,math,random,sys
sys.path.insert(0,'/workspace/flat-tool/_v2'); import refsolver as R
def rnd(t,rng):
    o={}
    for p in t['params']:
        if p['kind'] in('length','angle','ratio'): o[p['key']]=round(rng.uniform(p['min'],p['max']),1)
        elif p['kind']=='count': o[p['key']]=rng.randint(p['min'],p['max'])
        elif p['kind']=='choice': o[p['key']]=rng.choice(p['options'])['value']
        elif p['kind']=='toggle': o[p['key']]=rng.choice([True,False])
    return o
for name in ['shirt_basic','tshirt_basic']:
    t=json.load(open(f'/workspace/flat-tool/_v2/templates/{name}.json')); rng=random.Random(1)
    exc={}; nan=0; viol={}; ok=0
    for i in range(100):
        o=rnd(t,rng)
        try:
            e=R.Engine(t,o)
            for v in t['views']:
                res,cl=e.view(v)
                if any(math.isnan(q.x) or math.isnan(q.y) for _,pl,_ in res for q in pl): nan+=1
            e.poms()
            for c in e.check(): viol[c[0]+'/'+c[1]]=viol.get(c[0]+'/'+c[1],0)+1
            ok+=1
        except Exception as ex:
            k=type(ex).__name__+': '+str(ex)[:90]; exc[k]=exc.get(k,0)+1
    print(f'{name}: runs 100, ok {ok}, exceptions {sum(exc.values())} {exc}, NaN {nan}, reported constraint/geom hits {dict(sorted(viol.items()))}')
