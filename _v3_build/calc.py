import json,sys,math
sys.path.insert(0,'/workspace/flat-tool/_v2_1_details')
import refsolver_v21 as R
for name in ['shirt_basic_v21.json','tshirt_basic_v21.json']:
    s=open('/workspace/flat-tool/_v2_1_details/'+name).read()
    n2=s.count('edge_stitch*2'); s=s.replace('edge_stitch*2','edge_stitch')
    t=json.loads(s); e=R.Engine(t)
    print(name,'edge*2 count',n2,'checks',e.check() if hasattr(e,'check') else '')
    for vw in t['views']:
        res,cl=e.view(vw); xs=[q.x for p,pl,_ in res for q in pl if p['layer']!='guide']; ys=[q.y for p,pl,_ in res for q in pl if p['layer']!='guide']
        print(' ',vw['view'],'W=%.2f H=%.2f minY=%.2f maxY=%.2f'%(max(xs)-min(xs),max(ys)-min(ys),min(ys),max(ys)))
    for b in e.detail_boxes():
        x0,y0,x1,y1=b['box']; d=b['d']; D=d['scale'] if d['scale']!='auto' else 2
        print('  ',d['id'],d['label']['ko'],'crop %.1fx%.1f cm'%(x1-x0,y1-y0),'scale 1:%s'%D,'paper %.1fx%.1f mm'%((x1-x0)*10/D,(y1-y0)*10/D), d['crop'].get('marginCm'))
