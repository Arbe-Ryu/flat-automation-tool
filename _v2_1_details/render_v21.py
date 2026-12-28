"""Proof renderer for v2.1-details templates (2026-10-28 KST). Paper units = mm.
P1  : front + back at 1:10 (PRD v2.1: 1 cm = 1 mm), callouts, D-markers, scale bar.
P1-D: detail views at their own scale (DR-29 default 1:2 -> 1 cm = 5 mm), title "D01 ... · 1:2".
Line weights = DR-03 set {0.53, 0.32, 0.21, 0.15} mm. Stroke styles = 15-3 (+ new 'annotation', 'dart')."""
import json, sys, os, math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import refsolver_v21 as R
W={'outline':0.53,'seam':0.32,'topstitch':0.21,'pleat':0.21,'hidden':0.21,'dart':0.32,'annotation':0.15}
DA={'topstitch':'1.2 0.8','pleat':'3 1 0.5 1','hidden':'0.4 0.6'}   # 15-3
FONT="font-family='Noto Sans CJK KR, NanumGothic, sans-serif'"
def esc(t): return t.replace('&','&amp;').replace('<','&lt;')
def draw_view(e,res,cl,k,dx,dy,mm, clip=None, lw_scale=1.0):
    out=[]
    X=lambda x:(x+dx)*mm; Y=lambda y:(y+dy)*mm
    for p,pl,closed in res:
        if p['layer']=='guide' or not pl: continue
        d='M'+' L'.join(f'{X(q.x):.3f},{Y(q.y):.3f}' for q in pl)+(' Z' if (closed or (p.get('segs') and p['segs'][-1]==['Z'])) else '')
        fill='white' if (closed or p.get('fill')=='white') else 'none'
        da=f' stroke-dasharray="{DA[p["layer"]]}"' if p['layer'] in DA else ''
        out.append(f'<path data-id="{p["id"]}" class="{p["layer"]}" d="{d}" fill="{fill}" stroke="black" stroke-width="{W[p["layer"]]*lw_scale}" stroke-linejoin="round" stroke-linecap="round"{da}/>')
        if p.get('arrows') and len(pl)>=2:
            for a,b in ((pl[0],pl[1]),(pl[-1],pl[-2])):
                ang=math.atan2(b.y-a.y,b.x-a.x); s=1.2/mm*lw_scale if mm<3 else 0.4
                for sg in (0.45,-0.45):
                    out.append(f'<path class="annotation" d="M{X(a.x):.3f},{Y(a.y):.3f} L{X(a.x+math.cos(ang+sg)*s):.3f},{Y(a.y+math.sin(ang+sg)*s):.3f}" stroke="black" stroke-width="{0.15*lw_scale}" fill="none"/>')
        if p.get('dimLabel') and len(pl)>=2:
            v=e.ev(p['dimLabel']); m=pl[len(pl)//2]
            out.append(f'<text x="{X(m.x)+0.6:.2f}" y="{Y(m.y)-0.4:.2f}" font-size="{1.6 if mm<3 else 2.6}" {FONT}>{v:g} cm</text>')
    for c,items in cl:
        for it in items:
            if it['kind']=='bartack':
                L=it['len']; n=6; ax,ay=it['dx'],it['dy']; px,py=-ay,ax; amp=0.12
                pts=[(it['x']-ax*L/2+ax*L*i/n+px*amp*(1 if i%2 else -1), it['y']-ay*L/2+ay*L*i/n+py*amp*(1 if i%2 else -1)) for i in range(n+1)]
                out.append('<path class="bartack" d="M'+' L'.join(f'{X(x):.3f},{Y(y):.3f}' for x,y in pts)+f'" stroke="black" stroke-width="{0.21*lw_scale}" fill="none"/>')
                continue
            if 'hole' in it:
                x0,y0,x1,y1=it['hole']
                out.append(f'<path class="buttonhole" d="M{X(x0):.3f},{Y(y0):.3f} L{X(x1):.3f},{Y(y1):.3f}" stroke="black" stroke-width="{0.32*lw_scale}" stroke-linecap="butt"/>')
            da=' stroke-dasharray="0.4 0.4"' if it.get('hidden') else ''
            fill='none' if it.get('hidden') else 'white'
            out.append(f'<circle class="button" cx="{X(it["x"]):.3f}" cy="{Y(it["y"]):.3f}" r="{it["r"]*mm:.3f}" fill="{fill}" stroke="black" stroke-width="{0.21*lw_scale}"{da}/>')
            if not it.get('hidden') and it['r']*mm>0.8:
                for ox,oy in ((-0.3,-0.3),(0.3,-0.3),(-0.3,0.3),(0.3,0.3)):
                    out.append(f'<circle cx="{X(it["x"]+ox*it["r"]):.3f}" cy="{Y(it["y"]+oy*it["r"]):.3f}" r="{0.07*it["r"]*mm:.3f}" fill="black"/>')
    return out
def anchor_for(e,c,res,cl,prefer):
    tgt=c['target']; cands=[]
    if tgt.startswith('spec:'):
        sp=next((d for d in e.t.get('detailSpecs',[]) if d['id']==tgt[5:]),None)
        if sp and 'anchor' in sp: cands=[e.ev(sp['anchor'])]
    for p,pl,_ in res:
        if p['id']==tgt and pl: cands.append(pl[len(pl)//2])
    for cc,items in cl:
        if cc.get('id')==tgt: cands+= [R.V(i['x'],i['y']) for i in items]
    if not cands: return None
    return min(cands,key=lambda q:q.x) if prefer=='left' else max(cands,key=lambda q:q.x)
def sheet(tplpath,over,fn,title='',lang='ko'):
    t=json.load(open(tplpath)); e=R.Engine(t,over)
    views=[v for v in t['views'] if v['view'] in('front','back')]
    solved=[e.view(v) for v in views]
    allx=[q.x for r,_ in solved for _,pl,_ in r for q in pl]; ally=[q.y for r,_ in solved for _,pl,_ in r for q in pl]
    minx,maxx,miny,maxy=min(allx),max(allx),min(ally),max(ally); w=maxx-minx; h=maxy-miny
    mm=1.0; gap=12; colw=48   # 1:10
    parts=[]; ox=[colw-minx, colw+w+gap-minx]
    dboxes=e.detail_boxes()
    for k,((res,cl),vw) in enumerate(zip(solved,views)):
        dx=ox[k]; dy=14-miny
        parts+=draw_view(e,res,cl,k,dx,dy,mm)
        parts.append(f'<text x="{(dx)*mm:.1f}" y="{(maxy+dy+6)*mm:.1f}" font-size="3" text-anchor="middle" {FONT}>{["FRONT 앞","BACK 뒤"][k]}</text>')
        for db in dboxes:
            if db['d']['sourceView']!=vw['view']: continue
            x0,y0,x1,y1=db['box']
            parts.append(f'<rect x="{(x0+dx)*mm:.2f}" y="{(y0+dy)*mm:.2f}" width="{(x1-x0)*mm:.2f}" height="{(y1-y0)*mm:.2f}" fill="none" stroke="black" stroke-width="0.15" stroke-dasharray="0.8 0.5"/>')
            parts.append(f'<text x="{(x1+dx)*mm+0.4:.2f}" y="{(y0+dy)*mm+1.6:.2f}" font-size="1.8" {FONT}>{db["d"]["id"]}</text>')
        # callouts
        side='left' if k==0 else 'right'
        cos=[c for c in vw.get('callouts',[]) if e.visible(c)]
        items=[]
        for c in cos:
            a=anchor_for(e,c,res,cl,side)
            items.append((c,a))
        items.sort(key=lambda z:(z[1].y if z[1] else 1e9))
        ys=[]; ystep=4.2
        for i,(c,a) in enumerate(items):
            ly=max((a.y+dy) if a else 200, (ys[-1]+ystep) if ys else 0); ys.append(ly)
            lx=(4 if k==0 else colw+2*w+2*gap+colw-4)
            if a:
                ax_,ay_=(a.x+dx)*mm,(a.y+dy)*mm
                ex=(colw-2) if k==0 else (colw+2*w+2*gap+2)
                parts.append(f'<path d="M{ax_:.2f},{ay_:.2f} L{ex:.2f},{ly:.2f}" stroke="black" stroke-width="0.15" fill="none"/>')
                parts.append(f'<circle cx="{ax_:.2f}" cy="{ay_:.2f}" r="0.35" fill="black"/>')
            txt=('★' if c.get('star') else '')+c['id']+' '+e.text(c['text'],lang)
            anchor='start' if k==0 else 'end'
            parts.append(f'<text x="{lx:.2f}" y="{ly+0.7:.2f}" font-size="1.9" text-anchor="{anchor}" {FONT}>{esc(txt)}</text>')
    W_mm=2*colw+2*w+2*gap; H_mm=h+40
    parts.append(f'<path d="M{colw},{H_mm-10} h10" stroke="black" stroke-width="0.53"/>'+''.join(f'<path d="M{colw+i},{H_mm-10.6} v0.6" stroke="black" stroke-width="0.15"/>' for i in range(11)))
    parts.append(f'<text x="{colw}" y="{H_mm-6}" font-size="2" {FONT}>SCALE 1:10 · 막대 실제 0–10 cm = 지면 10 mm · 입력값은 실제 cm</text>')
    if title: parts.append(f'<text x="4" y="6" font-size="2.6" {FONT}>{esc(title)}</text>')
    viol=e.check()+e.input_violations()+(e.range_warnings() if hasattr(e,'range_warnings') else [])
    vt=' | '.join(f'{a}:{b}' for a,b,_ in viol) or '검사 위반 0'
    parts.append(f'<text x="4" y="10" font-size="1.8" {FONT}>{esc(vt)}</text>')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_mm:.1f}mm" height="{H_mm:.1f}mm" viewBox="0 0 {W_mm:.1f} {H_mm:.1f}"><rect width="100%" height="100%" fill="white"/>'+''.join(parts)+'</svg>'
    open(fn,'w').write(svg)
    import cairosvg; cairosvg.svg2png(url=fn,write_to=fn[:-4]+'.png',dpi=400)
    return e
def detail_sheet(tplpath,over,fn,title='',lang='ko'):
    t=json.load(open(tplpath)); e=R.Engine(t,over); parts=[]; x=6; y=14; rowh=0; Wmax=277
    for db in e.detail_boxes():
        d=db['d']; den=d['scale'] if d['scale']!='auto' else 2; mm=10/den
        x0,y0,x1,y1=db['box']; bw=(x1-x0)*mm; bh=(y1-y0)*mm
        if x+bw>Wmax: x=6; y+=rowh+12; rowh=0
        cid=f'clip{d["id"]}'
        parts.append(f'<clipPath id="{cid}"><rect x="{x:.2f}" y="{y:.2f}" width="{bw:.2f}" height="{bh:.2f}"/></clipPath>')
        parts.append(f'<g clip-path="url(#{cid})">'+''.join(draw_view(e,db['res'],db['cl'],0,-x0+x/mm,-y0+y/mm,mm,lw_scale=1.0))+'</g>')
        parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{bw:.2f}" height="{bh:.2f}" fill="none" stroke="black" stroke-width="0.15" stroke-dasharray="0.8 0.5"/>')
        side={'front':'앞','back':'뒤'}[d['sourceView']]
        parts.append(f'<text x="{x:.2f}" y="{y-2:.2f}" font-size="3" {FONT}>{d["id"]} {esc(d["label"][lang])} · 1:{den} · ({side})</text>')
        rv=' / '.join(f'{p}={e.v[p]:g} cm' for p in d.get('realValueParams',[]))
        parts.append(f'<text x="{x:.2f}" y="{y+bh+3.5:.2f}" font-size="2" {FONT}>{esc(rv)}</text>')
        x+=bw+10; rowh=max(rowh,bh)
    H=y+rowh+16
    if title: parts.append(f'<text x="6" y="6" font-size="3" {FONT}>{esc(title)}</text>')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="{H:.1f}mm" viewBox="0 0 297 {H:.1f}"><rect width="100%" height="100%" fill="white"/>'+''.join(parts)+'</svg>'
    open(fn,'w').write(svg)
    import cairosvg; cairosvg.svg2png(url=fn,write_to=fn[:-4]+'.png',dpi=300)
    return e
