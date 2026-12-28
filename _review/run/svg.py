import json,sys
import refsolver as R
W={'outline':0.53,'seam':0.32,'topstitch':0.21,'pleat':0.21}
DA={'topstitch':'1.2 0.8','pleat':'3 1 0.5 1'}
def svg(t,over,fn):
    e=R.Engine(t,over); parts=[]; off=0; xs=[]
    views=[v for v in t['views'] if v['view'] in('front','back')]
    solved=[e.view(v) for v in views]
    allx=[q.x for r,_ in solved for _,pl,_ in r for q in pl]; ally=[q.y for r,_ in solved for _,pl,_ in r for q in pl]
    w=max(allx)-min(allx); h=max(ally)-min(ally); gap=10
    for k,(res,cl) in enumerate(solved):
        dx=-min(allx)+k*(w+gap)
        for p,pl,closed in res:
            if p['layer']=='guide': continue
            d='M'+' L'.join(f'{(q.x+dx)*2:.3f},{(q.y-min(ally))*2:.3f}' for q in pl)+(' Z' if closed else '')
            fill='white' if (closed or p.get('fill')=='white') else 'none'
            da=f' stroke-dasharray="{DA[p["layer"]]}"' if p['layer'] in DA else ''
            parts.append(f'<path data-id="{p["id"]}" class="{p["layer"]}" d="{d}" fill="{fill}" stroke="black" stroke-width="{W[p["layer"]]}"{da}/>')
        for x,y,r in cl: parts.append(f'<circle cx="{(x+dx)*2:.3f}" cy="{(y-min(ally))*2:.3f}" r="{r*2:.3f}" fill="white" stroke="black" stroke-width="0.32"/>')
    W_mm=(2*w+gap)*2+20; H_mm=h*2+30
    parts.append(f'<path d="M0,{h*2+10} h20" stroke="black" stroke-width="0.53"/><text x="0" y="{h*2+16}" font-size="3">SCALE 1:5 — bar 0–10 cm = 20 mm</text>')
    open(fn,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_mm:.1f}mm" height="{H_mm:.1f}mm" viewBox="-10 -10 {W_mm:.1f} {H_mm:.1f}"><rect x="-10" y="-10" width="100%" height="100%" fill="white"/>'+''.join(parts)+'</svg>')
sh=json.load(open('templates/shirt_basic.json')); te=json.load(open('templates/tshirt_basic.json'))
svg(sh,None,'../shirt_default.svg'); svg(sh,{'cuff_height':4,'collar_point':5.5,'pocket_enabled':False},'../shirt_edit.svg'); svg(te,None,'../tshirt_default.svg')
