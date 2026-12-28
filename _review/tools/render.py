import json,sys,os
sys.path.insert(0,os.environ.get('REFSOLVER_DIR','/workspace/flat-tool/_v2')); import refsolver as R
W={'outline':0.53,'seam':0.32,'topstitch':0.21,'pleat':0.21,'hidden':0.21}
DA={'topstitch':'1.2 0.8','pleat':'3 1 0.5 1','hidden':'0.4 0.6'}
def svg(tplpath,over,fn,title=''):
    t=json.load(open(tplpath)); e=R.Engine(t,over)
    views=[v for v in t['views'] if v['view'] in('front','back')]
    solved=[e.view(v) for v in views]
    allx=[q.x for r,_ in solved for _,pl,_ in r for q in pl]; ally=[q.y for r,_ in solved for _,pl,_ in r for q in pl]
    w=max(allx)-min(allx); h=max(ally)-min(ally); gap=10; parts=[]
    for k,(res,cl) in enumerate(solved):
        dx=-min(allx)+k*(w+gap)
        for p,pl,closed in res:
            if p['layer']=='guide': continue
            d='M'+' L'.join(f'{(q.x+dx)*2:.3f},{(q.y-min(ally))*2:.3f}' for q in pl)+(' Z' if closed else '')
            fill='white' if (closed or p.get('fill')=='white') else 'none'
            da=f' stroke-dasharray="{DA[p["layer"]]}"' if p['layer'] in DA else ''
            parts.append(f'<path data-id="{p["id"]}" class="{p["layer"]}" d="{d}" fill="{fill}" stroke="black" stroke-width="{W[p["layer"]]}" stroke-linejoin="round"{da}/>')
        for x,y,r in cl: parts.append(f'<circle cx="{(x+dx)*2:.3f}" cy="{(y-min(ally))*2:.3f}" r="{r*2:.3f}" fill="white" stroke="black" stroke-width="0.32"/>')
        parts.append(f'<text x="{(dx)*2:.1f}" y="{h*2+8}" font-size="4" text-anchor="middle">{["FRONT","BACK"][k]}</text>')
    W_mm=(2*w+gap)*2+20; H_mm=h*2+34
    parts.append(f'<path d="M0,{h*2+16} h20" stroke="black" stroke-width="0.53"/><text x="0" y="{h*2+21}" font-size="3">SCALE 1:5  bar 0-10 cm = 20 mm</text>')
    if title: parts.append(f'<text x="0" y="-4" font-size="4">{title}</text>')
    open(fn,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_mm:.1f}mm" height="{H_mm+8:.1f}mm" viewBox="-10 -12 {W_mm:.1f} {H_mm+8:.1f}"><rect x="-10" y="-12" width="100%" height="100%" fill="white"/>'+''.join(parts)+'</svg>')
    import cairosvg; cairosvg.svg2png(url=fn,write_to=fn[:-4]+'.png',dpi=150)
    return e.check(), e.poms(), {k:round(v,2) for k,v in e.v.items() if k in('a','a_min','yoke_y','arm_dy')}
if __name__=='__main__':
    tpl=sys.argv[1]; out=sys.argv[2]; over=json.loads(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3] else None
    print(svg(tpl,over,out,sys.argv[4] if len(sys.argv)>4 else ''))
