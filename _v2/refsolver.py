"""Reference prototype of the flat engine (Python, for PRD verification only).
The production engine is TypeScript (packages/flat-engine); this mirrors spec 15."""
import json, math, re, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle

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

class Engine:
    def __init__(s,tpl,overrides=None):
        s.t=tpl; s.v={p['key']:p['default'] for p in tpl['params']}
        if overrides: s.v.update(overrides)
        for k,v in list(s.v.items()):
            if isinstance(v,bool): s.v[k]=1 if v else 0
        s.pts={}; s.pathdefs={}; s.pathdefs_v={}; s.geom_errors=[]
        for vw in tpl['views']:
            s.pathdefs_v[vw['view']]={p['id']:p for p in vw['paths']}
            for p in vw['paths']: s.pathdefs.setdefault(p['id'],p)
        s.solve()
    def ns(s):
        d=dict(s.v); d.update(s.pts)
        d.update({'_M_'+k:V(-p.x,p.y) for k,p in s.pts.items()})
        d.update(sin=lambda a: math.sin(math.radians(a)), cos=lambda a: math.cos(math.radians(a)),
                 min=min,max=max,abs=abs,sqrt=math.sqrt,clamp=lambda x,a,b: max(a,min(b,x)),
                 _if=lambda c,a,b: a if c else b, P=lambda p: V(p.x,p.y), V=V,
                 dist=lambda a,b: math.hypot(a.x-b.x,a.y-b.y), xAtY=s.xAtY, yAtX=s.yAtX,
                 tan=lambda a: math.tan(math.radians(a)), atan2=lambda y,x: math.degrees(math.atan2(y,x)),
                 round=round, len=s.plen)
        return d
    def ev(s,e):
        e=re.sub(r'\bif\(','_if(',str(e))
        e=re.sub(r"\b([A-Z][A-Z0-9_]*)'",r"_M_\1",e)
        e=e.replace('&&',' and ').replace('||',' or ')   # spec 15-4 operators   # X' = mirror point (-x, y), spec 15-4
        return eval(e,{'__builtins__':{}},s.ns())
    def solve(s):
        for k,e in s.t['derived'].items():
            s.v[k]=s.ev(e)
        todo=dict(s.t['points'])
        for _ in range(10):
            for k in list(todo):
                try: s.pts[k]=V(s.ev(todo[k]['x']),s.ev(todo[k]['y'])); del todo[k]
                except (NameError,KeyError,AttributeError,TypeError): pass
            if not todo: break
        if todo: raise RuntimeError('unresolved '+str(list(todo)))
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
        # spec 15-5: no intersection -> GEOM_NO_INTERSECTION error, fall back to nearest end point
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
        out=[]
        for i,p in enumerate(pl):
            a=pl[max(i-1,0)]; b=pl[min(i+1,len(pl)-1)]
            dx,dy=b.x-a.x,b.y-a.y; L=math.hypot(dx,dy) or 1
            nx,ny=(dy/L,-dx/L) if side=='left' else (-dy/L,dx/L)
            out.append(V(p.x+nx*d,p.y+ny*d))
        return out
    def full(s,pid,vw):
        p=s.pathdefs_v[vw['view']][pid]; pl=s.poly(p['segs'])
        if p.get('joinMirror'): return [pl+[V(-q.x,q.y) for q in reversed(pl)]]
        return [pl,[V(-q.x,q.y) for q in pl]]
    def trim(s,pl,targets,vw):
        # extend ends 2 cm along tangent, then cut at intersections; keep piece containing the middle
        def ext(a,b):
            dx,dy=a.x-b.x,a.y-b.y; L=math.hypot(dx,dy) or 1; return V(a.x+dx/L*2,a.y+dy/L*2)
        pl=([pl[0]] if abs(pl[0].x)<0.01 else [ext(pl[0],pl[1])])+pl+([pl[-1]] if abs(pl[-1].x)<0.01 else [ext(pl[-1],pl[-2])])
        cuts=[]
        tgt=[t for pid in targets for t in s.full(pid,vw)]
        for i,(a,b) in enumerate(zip(pl,pl[1:])):
            for T in tgt:
                for c,d in zip(T,T[1:]):
                    den=(b.x-a.x)*(d.y-c.y)-(b.y-a.y)*(d.x-c.x)
                    if abs(den)<1e-12: continue
                    t=((c.x-a.x)*(d.y-c.y)-(c.y-a.y)*(d.x-c.x))/den
                    u=((c.x-a.x)*(b.y-a.y)-(c.y-a.y)*(b.x-a.x))/den
                    if 0<=t<=1 and 0<=u<=1: cuts.append(i+t)
        mid=(len(pl)-1)/2
        lo=max([c for c in cuts if c<mid],default=0); hi=min([c for c in cuts if c>mid],default=len(pl)-1)
        def at(f):
            i=min(int(f),len(pl)-2); t=f-i; a,b=pl[i],pl[i+1]; return V(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t)
        return [at(lo)]+[pl[i] for i in range(int(lo)+1,int(hi)+1)]+[at(hi)]
    def view(s,vw):
        res=[]
        for p in vw['paths']:
            if 'visibleIf' in p and not s.ev(p['visibleIf']): continue
            if 'offsetOf' in p:
                o=p['offsetOf']; base=s.poly(s.pathdefs[o['pathId']]['segs'])
                pl=s.offset(base,s.ev(o['distanceCm']),o['side'])
                pl=s.trim(pl,o.get('trimTo',['silhouette']),vw)
            else: pl=s.poly(p['segs'])
            mir=p.get('mirror',vw['mirror']=='x')
            if p.get('joinMirror'):
                full=pl+[V(-q.x,q.y) for q in reversed(pl)]; res.append((p,full,True))
            else:
                res.append((p,pl,False))
                if mir: res.append((p,[V(-q.x,q.y) for q in pl],False))
        cl=[]
        for c in vw.get('closures',[]):
            if 'at' in c:   # v2.1b: single button at a named point / vec2 expr (e.g. cuff), optional mirror
                q=s.pts[c['at']] if c['at'] in s.pts else s.ev(c['at']); r=s.ev(c['diameterCm'])/2
                cl.append((q.x,q.y,r))
                if c.get('mirror'): cl.append((-q.x,q.y,r))
                continue
            n=int(s.ev(c['count'])); f=s.ev(c['first']); l=s.ev(c['last']); r=s.ev(c['diameterCm'])/2
            for i in range(n):
                y=f if n==1 else f+(l-f)*i/(n-1); cl.append((0.0,y,r))
        return res,cl
    def check(s):
        out=list(dict.fromkeys(s.geom_errors))
        for c in s.t['constraints']:
            if not s.ev(c['expr']): out.append((c['id'],c['severity'],c['message']['ko']))
        return out
    def poms(s):
        res={}
        for p in s.t['poms']:
            m=p['measure']
            if m['type']=='param': v=float(s.v[m['param']])*m.get('factor',1)
            elif m['type']=='straight':
                a=s.ev(m['from']) if m['from'] not in s.pts else s.pts[m['from']]
                b=s.ev(m['to']) if m['to'] not in s.pts else s.pts[m['to']]
                ax=m.get('axis'); v=abs(b.x-a.x) if ax=='x' else abs(b.y-a.y) if ax=='y' else math.hypot(b.x-a.x,b.y-a.y)
            elif m['type']=='path': v=s.plen(m['pathId'])
            res[p['code']]=round(v,2)
        return res

STY={'outline':dict(lw=0.53,ls='-'),'seam':dict(lw=0.32,ls='-'),'topstitch':dict(lw=0.21,ls=(0,(1.2/0.21,0.8/0.21))),
     'pleat':dict(lw=0.21,ls=(0,(3/0.21,1/0.21,0.5/0.21,1/0.21))),'hidden':dict(lw=0.21,ls=':')}
MM2PT=72/25.4
def draw(tpl,over=None,fn='out.png',title=''):
    e=Engine(tpl,over); views=[vw for vw in tpl['views'] if vw['view'] in('front','back')]
    solved=[e.view(vw) for vw in views]
    xs=[q.x for r,_ in solved for _,pl,_ in r for q in pl]; ys=[q.y for r,_ in solved for _,pl,_ in r for q in pl]
    w=max(xs)-min(xs); h=max(ys)-min(ys); gap=8
    # 1:5 -> mm on paper = cm*2
    figw_mm=(2*w+gap)*2+20; figh_mm=h*2+30
    fig=plt.figure(figsize=(figw_mm/25.4,figh_mm/25.4),dpi=200); ax=fig.add_axes([0,0,1,1])
    ax.set_xlim(-10/2, figw_mm/2-10/2); ax.set_ylim(figh_mm/2-10, -10); ax.set_aspect('equal'); ax.axis('off')
    for k,(res,cl) in enumerate(solved):
        dx=-min(xs)+k*(w+gap)
        for p,pl,closed in res:
            if p['layer']=='guide': continue
            st=STY[p['layer']]
            X=[q.x+dx for q in pl]; Y=[q.y-min(ys) for q in pl]
            if closed or p.get('fill')=='white':
                ax.add_patch(Polygon(list(zip(X,Y)),closed=True,fc='white',ec='black',lw=st['lw']*MM2PT,joinstyle='round'))
            else:
                ax.plot(X,Y,color='black',lw=st['lw']*MM2PT,linestyle=st['ls'],solid_capstyle='round')
        for x,y,r in cl: ax.add_patch(Circle((x+dx,y-min(ys)),r,fc='white',ec='black',lw=0.32*MM2PT))
        ax.text(dx,h+5,['FRONT 앞','BACK 뒤'][k],ha='center',fontsize=7,family='Noto Sans CJK KR')
    # scale bar 10 cm real
    ax.plot([0-min(xs)-25, -min(xs)-15],[h+10,h+10],color='black',lw=0.53*MM2PT)
    for i in range(11): ax.plot([-min(xs)-25+i]*2,[h+9.6,h+10],color='black',lw=0.2*MM2PT)
    ax.text(-min(xs)-20,h+12.5,'1:5  0–10 cm (실물) = 20 mm',ha='center',fontsize=5.5,family='Noto Sans CJK KR')
    if title: ax.text(-min(xs)-25,-6,title,fontsize=6.5,family='Noto Sans CJK KR')
    fig.savefig(fn); plt.close(fig)
    return e.check(), (w,h)

if __name__=='__main__':
    sh=json.load(open('templates/shirt_basic.json')); te=json.load(open('templates/tshirt_basic.json'))
    print(draw(sh,None,'proof/shirt_default.png','셔츠 템플릿 예시 기본값 (가상)'))
    print(draw(sh,{'cuff_height':4,'collar_point':5.5,'pocket_enabled':False},'proof/shirt_edit.png','값 수정: 커프스 6→4, 칼라 7→5.5, 포켓 끔'))
    print(draw(te,None,'proof/tee_default.png','티셔츠 템플릿 예시 기본값 (가상)'))
