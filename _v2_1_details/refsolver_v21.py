"""refsolver v2.1-details (2026-10-28 KST). Copy of _v2/refsolver.py (v2.0 + developer fixes) with the
extensions needed for detail rendering. The original file is NOT modified.
Extensions (each one is listed in PRD_patch_details.md §13-2):
  E1 ns(): has(list,value) for multichoice params, norm()/unit helpers
  E2 ParamDef.minExpr/maxExpr  -> input_violations()  (input validation = relation constraints, 19-1)
  E3 PathDef.mirrorIf          -> mirror only when expression is true (pocket_side == 'both')
  E4 ClosureDef v2: id, visibleIf, mirror, hidden, explicit item points, buttonhole geometry
     (orientation, side by overlap, length = d + bh_extra), type 'bartack' (zigzag symbol)
  E5 layer 'dimension' with label expression (artwork position), layer 'dart'
  E6 PomDef.measure.type 'expr'
  E7 callouts: text placeholders {param} / {opt:param}, visibleIf; anchor = target geometry
  E8 details (DetailDef, PRD v2.1 B-12): crop box from pathIds/closures + margin
"""
import json, math, re

class V:
    def __init__(s,x,y): s.x=float(x); s.y=float(y)
    def __add__(s,o): return V(s.x+o.x,s.y+o.y)
    def __sub__(s,o): return V(s.x-o.x,s.y-o.y)
    def __mul__(s,k): return V(s.x*k,s.y*k)
    __rmul__=__mul__
    def __repr__(s): return f'({s.x:.2f},{s.y:.2f})'

def cub(p0,p1,p2,p3,n=40):
    out=[]
    for i in range(1,n+1):
        t=i/n; mt=1-t
        out.append(V(mt**3*p0.x+3*mt*mt*t*p1.x+3*mt*t*t*p2.x+t**3*p3.x, mt**3*p0.y+3*mt*mt*t*p1.y+3*mt*t*t*p2.y+t**3*p3.y))
    return out

FUNCS={'count','sin','cos','tan','atan2','min','max','abs','sqrt','clamp','if','_if','P','V','dist','xAtY','yAtX','round','len','has','norm','lerp'}

class Engine:
    def __init__(s,tpl,overrides=None):
        s.t=tpl; s.v={p['key']:p['default'] for p in tpl['params']}
        if overrides: s.v.update(overrides)
        for k,v in list(s.v.items()):
            if isinstance(v,bool): s.v[k]=1 if v else 0
        s.settings=tpl.get('settings',{})
        s.pts={}; s.pathdefs={}; s.pathdefs_v={}; s.geom_errors=[]
        for vw in tpl['views']:
            s.pathdefs_v[vw['view']]={p['id']:p for p in vw['paths']}
            for p in vw['paths']: s.pathdefs.setdefault(p['id'],p)
        s.solve()
    def ns(s):
        d=dict(s.v); d.update(s.pts); d.update({k:v for k,v in s.settings.items() if isinstance(v,(int,float))})
        d.update({'_M_'+k:V(-p.x,p.y) for k,p in s.pts.items()})
        def norm(a,b):
            dx,dy=b.x-a.x,b.y-a.y; L=math.hypot(dx,dy) or 1; return V(dx/L,dy/L)
        d.update(sin=lambda a: math.sin(math.radians(a)), cos=lambda a: math.cos(math.radians(a)),
                 min=min,max=max,abs=abs,sqrt=math.sqrt,clamp=lambda x,a,b: max(a,min(b,x)),
                 _if=lambda c,a,b: a if c else b, P=lambda p: V(p.x,p.y), V=V,
                 dist=lambda a,b: math.hypot(a.x-b.x,a.y-b.y), xAtY=s.xAtY, yAtX=s.yAtX,
                 tan=lambda a: math.tan(math.radians(a)), atan2=lambda y,x: math.degrees(math.atan2(y,x)),
                 round=round, len=s.plen, has=lambda lst,v: (v in lst) if isinstance(lst,(list,tuple)) else False,
                 count=lambda lst: len(lst) if isinstance(lst,(list,tuple)) else 0, norm=norm, lerp=lambda a,b,t: V(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t))
        return d
    def ev(s,e):
        if isinstance(e,(int,float)): return e
        e=re.sub(r'\bif\(','_if(',str(e))
        e=re.sub(r"\b([A-Z][A-Z0-9_]*)'",r"_M_\1",e)          # X' = mirror point (-x, y), spec 15-4
        e=e.replace('&&',' and ').replace('||',' or ')
        e=re.sub(r'!(?!=)',' not ',e)
        return eval(e,{'__builtins__':{}},s.ns())
    def solve(s):
        for k,e in s.t['derived'].items():
            s.v[k]=s.ev(e)
        todo=dict(s.t['points'])
        for _ in range(12):
            for k in list(todo):
                try: s.pts[k]=V(s.ev(todo[k]['x']),s.ev(todo[k]['y'])); del todo[k]
                except (NameError,KeyError,AttributeError,TypeError): pass
            if not todo: break
        if todo: raise RuntimeError('unresolved '+str(list(todo)))
    # ---- E2 input validation (relation constraints) ----
    def range_warnings(s):
        # v2.1: softRange = sourced typical range (warning only; the user's value always draws)
        out=[]
        for p in s.t['params']:
            sr=p.get('softRange')
            if not sr or ('visibleIf' in p and not s.ev(p['visibleIf'])): continue
            v=float(s.v[p['key']])
            if v<sr['min']-1e-9 or v>sr['max']+1e-9:
                out.append(('RANGE_'+p['key'],'warning',f"{p['label']['ko']} {v:g} cm: 참고 범위 {sr['min']:g}~{sr['max']:g} 밖 ({sr['source']})"))
        return out
    def input_violations(s):
        out=[]
        for p in s.t['params']:
            if p['kind'] not in ('length','count','angle','ratio'): continue
            if 'visibleIf' in p and not s.ev(p['visibleIf']): continue
            v=float(s.v[p['key']])
            for k,op in (('minExpr','>='),('maxExpr','<=')):
                if k in p:
                    b=s.ev(p[k])
                    if (op=='>=' and v<b-1e-9) or (op=='<=' and v>b+1e-9):
                        out.append(('IN_'+p['key'],'error',f"{p['label']['ko']}: {v:g} → 허용 {'최소' if op=='>=' else '최대'} {b:.2f} cm ({p[k]})"))
        return out
    def pt(s,ref):
        return s.pts[ref] if ref in s.pts else s.ev(ref)
    def poly(s,segs):
        out=[]; cur=None
        for sg in segs:
            if sg[0]=='M': cur=s.pt(sg[1]); out.append(cur)
            elif sg[0]=='L': cur=s.pt(sg[1]); out.append(cur)
            elif sg[0]=='C':
                c1,c2,e=s.pt(sg[1]),s.pt(sg[2]),s.pt(sg[3]); out+=cub(cur,c1,c2,e); cur=e
            elif sg[0]=='Z': out.append(out[0])
        return out
    def xAtY(s,pid,y):
        pl=s.poly(s.pathdefs[pid]['segs'])
        for a,b in zip(pl,pl[1:]):
            if (a.y-y)*(b.y-y)<=0 and a.y!=b.y: return a.x+(b.x-a.x)*(y-a.y)/(b.y-a.y)
        s.geom_errors.append(('GEOM_NO_INTERSECTION','error',f"xAtY('{pid}', {y:.2f}): 교점 없음"))
        q=min((pl[0],pl[-1]),key=lambda p: abs(p.y-y)); return q.x
    def yAtX(s,pid,x):
        pl=s.poly(s.pathdefs[pid]['segs'])
        for a,b in zip(pl,pl[1:]):
            if (a.x-x)*(b.x-x)<=0 and a.x!=b.x: return a.y+(b.y-a.y)*(x-a.x)/(b.x-a.x)
        s.geom_errors.append(('GEOM_NO_INTERSECTION','error',f"yAtX('{pid}', {x:.2f}): 교점 없음"))
        q=min((pl[0],pl[-1]),key=lambda p: abs(p.x-x)); return q.y
    def plen(s,pid):
        pl=s.poly(s.pathdefs[pid]['segs']); return sum(math.hypot(b.x-a.x,b.y-a.y) for a,b in zip(pl,pl[1:]))
    def offset(s,pl,d,side):
        # v2.1: dedupe coincident samples (degenerate C at square/pointed corners) and use miter joins,
        # so topstitch keeps a constant distance around corners (fixes corner loops seen in render).
        q=[pl[0]]
        for p in pl[1:]:
            if math.hypot(p.x-q[-1].x,p.y-q[-1].y)>1e-6: q.append(p)
        if len(q)<2: return list(pl)
        sg=-1 if side=='left' else 1
        def nrm(a,b):
            dx,dy=b.x-a.x,b.y-a.y; L=math.hypot(dx,dy); return (-dy/L*sg, dx/L*sg)
        ns=[nrm(q[i],q[i+1]) for i in range(len(q)-1)]
        out=[]
        for i,p in enumerate(q):
            if i==0: n=ns[0]; out.append(V(p.x+n[0]*d,p.y+n[1]*d)); continue
            if i==len(q)-1: n=ns[-1]; out.append(V(p.x+n[0]*d,p.y+n[1]*d)); continue
            n1,n2=ns[i-1],ns[i]; mx,my=n1[0]+n2[0],n1[1]+n2[1]; L=math.hypot(mx,my)
            if L<1e-9: mx,my,L=n1[0],n1[1],1
            mx,my=mx/L,my/L; c=mx*n1[0]+my*n1[1]; k=d/max(c,0.25)
            out.append(V(p.x+mx*k,p.y+my*k))
        return out
    def mirrored(s,p,vw):
        if 'mirrorIf' in p: return bool(s.ev(p['mirrorIf']))
        return p.get('mirror',vw['mirror']=='x')
    def full(s,pid,vw):
        p=s.pathdefs_v[vw['view']][pid]; pl=s.poly(p['segs']) if 'segs' in p else s.offpoly(p,vw)
        if p.get('joinMirror'): return [pl+[V(-q.x,q.y) for q in reversed(pl)]]
        return [pl,[V(-q.x,q.y) for q in pl]] if s.mirrored(p,vw) else [pl]
    def offpoly(s,p,vw):
        o=p['offsetOf']; base=s.poly(s.pathdefs_v[vw['view']].get(o['pathId'],s.pathdefs.get(o['pathId']))['segs'])
        pl=s.offset(base,s.ev(o['distanceCm']),o['side'])
        return s.trim(pl,o.get('trimTo',['silhouette']),vw,o.get('trimMode','ends'))
    def trim(s,pl,targets,vw,mode='ends'):
        def ext(a,b):
            dx,dy=a.x-b.x,a.y-b.y; L=math.hypot(dx,dy) or 1; return V(a.x+dx/L*2,a.y+dy/L*2)
        pl=[ext(pl[0],pl[1])]+pl+[ext(pl[-1],pl[-2])]   # v2.1: always extend; ends on CF are cut at x=0 below
        cuts=[]
        tgt=[t for pid in targets for t in s.full(pid,vw)]
        if abs(pl[1].x)<0.35 or abs(pl[-2].x)<0.35: tgt=tgt+[[V(0,-1e3),V(0,1e3)]]   # CF line
        for i,(a,b) in enumerate(zip(pl,pl[1:])):
            for T in tgt:
                for c,d in zip(T,T[1:]):
                    den=(b.x-a.x)*(d.y-c.y)-(b.y-a.y)*(d.x-c.x)
                    if abs(den)<1e-12: continue
                    t=((c.x-a.x)*(d.y-c.y)-(c.y-a.y)*(d.x-c.x))/den
                    u=((c.x-a.x)*(b.y-a.y)-(c.y-a.y)*(b.x-a.x))/den
                    if 0<=t<=1 and 0<=u<=1: cuts.append(i+t)
        # v2.1: true crossings sit near the original endpoints (index 1 and len-2, the 2 cm extensions
        # are index 0->1 and len-2->len-1). Pick the cut nearest each end instead of nearest the index midpoint,
        # which failed on unevenly sampled U-shapes (pocket/cuff topstitch kept only the bottom edge).
        n=len(pl)-1
        lo=min(cuts,key=lambda c:abs(c-1),default=0); hi=min([c for c in cuts if c>lo+1e-9],key=lambda c:abs(c-(n-1)),default=n)
        if mode=='fromStart':   # v2.1: inside/behind elements seen through an opening: keep start..first crossing
            first=min([c for c in cuts if c>1.0+1e-6],default=n-1)
            lo,hi=1,first
            def at(f):
                i=min(int(f),len(pl)-2); t=f-i; a,b=pl[i],pl[i+1]; return V(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t)
            return [pl[1]]+[pl[i] for i in range(2,int(hi)+1)]+[at(hi)]
        # no crossing near an end -> keep the un-extended original end (index 1 / n-1)
        if abs(lo-1)>1.0: lo=1 if n>=2 else 0
        if abs(hi-(n-1))>1.0: hi=n-1 if n>=2 else n
        def at(f):
            i=min(int(f),len(pl)-2); t=f-i; a,b=pl[i],pl[i+1]; return V(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t)
        return [at(lo)]+[pl[i] for i in range(int(lo)+1,int(hi)+1)]+[at(hi)]
    def visible(s,obj):
        return ('visibleIf' not in obj) or bool(s.ev(obj['visibleIf']))
    def view(s,vw):
        res=[]
        for p in vw['paths']:
            if not s.visible(p): continue
            pl=s.offpoly(p,vw) if 'offsetOf' in p else s.poly(p['segs'])
            if p.get('joinMirror'):
                full=pl+[V(-q.x,q.y) for q in reversed(pl)]; res.append((p,full,True))
            else:
                res.append((p,pl,False))
                if s.mirrored(p,vw): res.append((p,[V(-q.x,q.y) for q in pl],False))
        return res,s.closures(vw)
    # ---- E4 closures ----
    def closures(s,vw):
        out=[]
        for c in vw.get('closures',[]):
            if not s.visible(c): continue
            items=[]
            if c['type']=='bartack':
                if 'atSeries' in c:
                    sr=c['atSeries']; n=int(s.ev(sr['count'])); f=s.ev(sr['first']); st=s.ev(sr['step']); x=s.ev(sr['x']); d=s.ev(sr['dir']); L=s.ev(c.get('lengthCm','0.6'))
                    for i in range(max(n,0)): items.append(dict(kind='bartack',x=x,y=f+st*i,dx=d.x,dy=d.y,len=L))
                for a in c.get('at',[]):
                    if not s.visible(a): continue
                    P0=s.ev(a['p']); d=s.ev(a.get('dir','V(0,1)')); L=s.ev(c.get('lengthCm','0.6'))
                    items.append(dict(kind='bartack',x=P0.x,y=P0.y,dx=d.x,dy=d.y,len=L))
            else:
                r=s.ev(c['diameterCm'])/2
                if 'items' in c:
                    pts=[s.ev(i) for i in c['items'] if not isinstance(i,dict)]+[s.ev(i['p']) for i in c['items'] if isinstance(i,dict) and s.visible(i)]
                else:
                    n=int(s.ev(c['count'])); f=s.ev(c['first']); l=s.ev(c['last']); x=s.ev(c.get('x','0'))
                    pts=[V(x, f if n==1 else f+(l-f)*i/max(n-1,1)) for i in range(n)]
                bh=c.get('buttonhole'); hidden=bool(s.ev(c['hidden'])) if 'hidden' in c else False
                for P0 in pts:
                    it=dict(kind='button',x=P0.x,y=P0.y,r=r,hidden=hidden)
                    if bh and not hidden and s.visible(bh):
                        L=s.ev(bh.get('lengthCm','2*%s + bh_extra'%str(r)))
                        o=bh['orientation'] if bh['orientation'] in('vertical','horizontal','along') else s.ev(bh['orientation'])
                        if 'dir' in bh: d=s.ev(bh['dir'])
                        elif o=='vertical': d=V(0,1)
                        else:
                            sg=s.ev(bh.get('towardEdge','ov_s')); d=V(-sg,0)   # hole runs away from the opening edge
                        start=s.ev(bh.get('startOffsetCm','-bh_inner'))  # button centre sits bh_inner from the hole's edge-side end (DR-12)
                        it['hole']=(P0.x+d.x*start,P0.y+d.y*start,P0.x+d.x*(start+L),P0.y+d.y*(start+L))
                    items.append(it)
            mir=s.ev(c['mirror']) if isinstance(c.get('mirror'),str) else c.get('mirror',False)
            if mir:
                items=items+[dict(it,x=-it['x'],dx=-it.get('dx',0),hole=(-it['hole'][0],it['hole'][1],-it['hole'][2],it['hole'][3]) if 'hole' in it else None) for it in items]
                for it in items:
                    if it.get('hole') is None: it.pop('hole',None)
            out.append((c,items))
        return out
    def check(s):
        out=list(dict.fromkeys(s.geom_errors))
        for c in s.t['constraints']:
            if 'visibleIf' in c and not s.ev(c['visibleIf']): continue
            if not s.ev(c['expr']): out.append((c['id'],c['severity'],c['message']['ko']))
        return out
    def poms(s):
        res={}
        for p in s.t['poms']:
            if not s.visible(p): continue
            m=p['measure']
            if m['type']=='param': v=float(s.v[m['param']])*m.get('factor',1)
            elif m['type']=='straight':
                a=s.ev(m['from']) if m['from'] not in s.pts else s.pts[m['from']]
                b=s.ev(m['to']) if m['to'] not in s.pts else s.pts[m['to']]
                ax=m.get('axis'); v=abs(b.x-a.x) if ax=='x' else abs(b.y-a.y) if ax=='y' else math.hypot(b.x-a.x,b.y-a.y)
            elif m['type']=='path': v=s.plen(m['pathId'])
            elif m['type']=='expr': v=float(s.ev(m['expr']))
            res[p['code']]=round(v,2)
        return res
    # ---- E7 callouts ----
    def text(s,t,lang='ko'):
        def rep(m):
            k=m.group(1)
            if k.startswith('opt:'):
                key=k[4:]; P=next(p for p in s.t['params'] if p['key']==key)
                val=s.v[key]
                return next((o['label'][lang] for o in P['options'] if o['value']==val),str(val))
            v=s.ev(k); return f'{v:g}' if isinstance(v,(int,float)) else str(v)
        return re.sub(r'\{([^}]+)\}',rep,t[lang])
    def callouts(s,vw,res,cl,lang='ko'):
        out=[]
        for c in vw.get('callouts',[]):
            if not s.visible(c): continue
            tgt=c['target']; anc=None
            if tgt.startswith('spec:'):
                sp=next((d for d in s.t.get('detailSpecs',[]) if d['id']==tgt[5:]),None)
                if sp and 'anchor' in sp: anc=s.ev(sp['anchor'])
            else:
                for p,pl,_ in res:
                    if p['id']==tgt and pl:
                        cand=pl[len(pl)//2] if not c.get('at') else pl[min(int(len(pl)*c['at']),len(pl)-1)]
                        if anc is None or cand.x>anc.x: anc=cand
                for cc,items in cl:
                    if cc.get('id')==tgt and items:
                        it=max(items,key=lambda i:i['x']); anc=V(it['x'],it['y'])
            out.append(dict(id=c['id'],anchor=anc,text=s.text(c['text'],lang),star=c.get('star',False)))
        return out
    # ---- E8 details ----
    def detail_boxes(s):
        out=[]
        for d in s.t.get('details',[]):
            if not s.visible(d): continue
            vw=next(v for v in s.t['views'] if v['view']==d['sourceView'])
            res,cl=s.view(vw); cr=d['crop']; pts=[]
            if cr['kind']=='paths':
                for p,pl,_ in res:
                    if p['id'] in cr['pathIds']: pts+=[q for q in pl if q.x>=-1e-6] if cr.get('half','right')=='right' else pl
                if cr.get('closureIds'):
                    for c,items in cl:
                        if c.get('id') in cr['closureIds']:
                            pts+=[V(i['x'],i['y']) for i in items if i['x']>=-1e-6]
                m=s.ev(cr['marginCm'])
                if not pts: continue
                box=(min(q.x for q in pts)-m,min(q.y for q in pts)-m,max(q.x for q in pts)+m,max(q.y for q in pts)+m)
                if cr.get('includeCenter'): box=(min(box[0],-m),box[1],box[2],box[3])
            else:
                box=(s.ev(cr['x0']),s.ev(cr['y0']),s.ev(cr['x1']),s.ev(cr['y1']))
            out.append(dict(d=d,box=box,res=res,cl=cl,vw=vw))
        return out
