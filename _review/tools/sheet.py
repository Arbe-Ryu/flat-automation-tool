"""P0 MAIN (A4 landscape, reference-structure grid) + P1 flats 1:10 (A4 portrait, stacked) sample renderer.
Content = our field_definitions keys + our engine's flats only. All values are EXAMPLE data."""
import json,sys,os,math,html
sys.path.insert(0,'/workspace/flat-tool/_v2'); import refsolver as R
FD={r['field_key']:r for r in json.load(open('/workspace/flat-tool/_v2/field_definitions.json'))}
LW={'outline':0.53,'seam':0.32,'topstitch':0.21,'pleat':0.21,'hidden':0.21,'grid':0.21,'grid_b':0.32,'thin':0.15}
DA={'topstitch':'1.2 0.8','pleat':'3 1 0.5 1','hidden':'0.4 0.6'}
FONT="Noto Sans CJK KR"
LOC='ko+en'
INFO={}
def esc(s): return html.escape(str(s))
class S:
    def __init__(s,w,h): s.w=w; s.h=h; s.p=[]
    def rect(s,x,y,w,h,lw=0.21,fill='none'): s.p.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="{fill}" stroke="black" stroke-width="{lw}"/>')
    def line(s,x1,y1,x2,y2,lw=0.21,color='black',da=None,id=None):
        s.p.append(f'<path{f" id=\"{id}\"" if id else ""} d="M{x1:.3f},{y1:.3f} L{x2:.3f},{y2:.3f}" stroke="{color}" stroke-width="{lw}" fill="none"{f" stroke-dasharray=\"{da}\"" if da else ""}/>')
    def text(s,x,y,t,size=2.0,anchor='start',weight='normal',color='black'):
        s.p.append(f'<text x="{x:.3f}" y="{y:.3f}" font-family="{FONT}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}">{esc(t)}</text>')
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}mm" height="{s.h}mm" viewBox="0 0 {s.w} {s.h}"><rect width="{s.w}" height="{s.h}" fill="white"/>'+''.join(s.p)+'</svg>'
def lab(key=None,ko=None,en=None):
    if key: ko,en=FD[key]['label']['ko'],FD[key]['label']['en']
    return {'ko':[ko],'en':[en],'ko+en':[ko,en]}[LOC]
def labcell(s,x,y,w,h,lines,size=1.9):
    # 22-6 rule: label shrinks to fit cell width (min 1.2 mm), never overflows
    fit=lambda t,sz: max(1.2,min(sz,(w-0.8)/max(0.1,sum(1.0 if ord(ch)>0x2e80 else 0.56 for ch in t))))
    if len(lines)==2: size=min(fit(lines[0],size),fit(lines[1],size/0.72)/0.95*0.95)
    else: size=fit(lines[0],size)
    if len(lines)==1: s.text(x+w/2,y+h/2+size*0.35,lines[0],size,'middle')
    else:
        s.text(x+w/2,y+h*0.45,lines[0],size*0.95,'middle'); s.text(x+w/2,y+h*0.45+size*0.95,lines[1],size*0.72,'middle',color='#555')
def flats(s,tpl,over,D,origins,show_callouts=True,marker_A=False,cw_half=68.76,callout_dy=12):
    """origins: list of (view, X0 mm of CF, Y0 mm of HPS line). returns engine"""
    e=R.Engine(tpl,over); k=10/D
    for vname,X0,Y0 in origins:
        vw=[v for v in tpl['views'] if v['view']==vname][0]; res,cl=e.view(vw)
        for p,pl,closed in res:
            if p['layer']=='guide': continue
            d='M'+' L'.join(f'{X0+q.x*k:.3f},{Y0+q.y*k:.3f}' for q in pl)+(' Z' if closed else '')
            fill='white' if (closed or p.get('fill')=='white') else 'none'
            da=f' stroke-dasharray="{DA[p["layer"]]}"' if p['layer'] in DA else ''
            s.p.append(f'<path data-id="{p["id"]}" class="{p["layer"]}" d="{d}" fill="{fill}" stroke="black" stroke-width="{LW[p["layer"]]}" stroke-linejoin="round"{da}/>')
        for x,y,r in cl: s.p.append(f'<circle cx="{X0+x*k:.3f}" cy="{Y0+y*k:.3f}" r="{max(r*k,0.25):.3f}" fill="white" stroke="black" stroke-width="0.15"/>')
        if show_callouts and vw.get('callouts'):
            byid={}
            for p,pl,_ in res: byid.setdefault(p['id'],pl)
            tg=[]
            for c in vw['callouts']:
                pl=byid.get(c['target'])
                if pl: q=pl[len(pl)//2]; tg.append((X0+q.x*k,Y0+q.y*k,c))
            tg.sort(key=lambda t:t[0])           # DR-23: texts in target-x order on one row above the view -> leaders do not cross
            # DR-23: vertical leaders at distinct target x never cross; texts sit at the leader top, outside the drawing
            topY=Y0-callout_dy
            # row order: right-side texts (anchor start) rightmost lowest, left-side (anchor end) leftmost lowest -> no leader crosses a text
            tg=[t for t in tg if t[0]>=X0][::-1]+[t for t in tg if t[0]<X0]
            for i,(px,py,c) in enumerate(tg):
                ty=topY-i*3.4
                txt=('★ ' if c.get('star') else '')+c['id']+' '+(c['text']['ko'] if LOC!='en' else c['text']['en'])
                anchor='end' if px<X0 else 'start'
                s.text(px+(-0.8 if anchor=='end' else 0.8),ty+0.6,txt,1.7,anchor)
                s.line(px,ty,px,py,0.15); s.p.append(f'<circle cx="{px:.3f}" cy="{py:.3f}" r="0.35" fill="black"/>')
        if marker_A:   # hidden marker for scale proof: POM A line HPS(y=0)->hem along CF+... (stroke near-white)
            a=e.poms()['A']; s.line(X0,Y0,X0,Y0+a*k,0.1,color='#fffffe',id=f'pomA_{vname}')
    return e
def bbox(tpl,over=None):
    e=R.Engine(tpl,over); out={}
    for vw in tpl['views']:
        if vw['view'] not in('front','back'): continue
        res,_=e.view(vw); pts=[q for p,pl,_ in res if p['layer']!='guide' for q in pl]
        out[vw['view']]=(min(q.x for q in pts),max(q.x for q in pts),min(q.y for q in pts),max(q.y for q in pts))
    return out
class MainDetailOverflow(Exception): pass
def scalebar(s,x,y,D,real_cm):
    L=real_cm*10/D
    s.line(x,y,x+L,y,0.32,color='#000001',id='scalebar')
    for i in range(real_cm+1 if real_cm<=10 else 0): s.line(x+i*L/real_cm,y-0.8 if i in(0,real_cm) else y-0.5,x+i*L/real_cm,y,0.15)
    if real_cm>10:
        for i in range(0,real_cm+1,5): s.line(x+i*L/real_cm,y-0.8 if i in(0,real_cm) else y-0.5,x+i*L/real_cm,y,0.15)
    s.text(x,y+2.6,f'SCALE 1:{D}   0–{real_cm} cm = {L:g} mm',1.8)
    s.text(x,y+4.8,f'축척 확인: 이 막대가 자로 {L:g} mm면 정상 (실제 크기 인쇄)' if LOC!='en' else f'Check: this bar = {L:g} mm when printed at actual size',1.5,color='#555')

# ---------------- EXAMPLE data (fields from field_definitions.json) ----------------
EX={'brief.brand':'EXAMPLE','brief.season':'예시 시즌','brief.style_no':'EX-SH-0001','brief.style_name':'베이직 셔츠 (예시)',
    'brief.category':'셔츠','brief.version':'v1.0 DRAFT','sample.sample_request_no':'SR-EX-0001','sample.stage_and_round':'Proto 1차',
    'brief.gender_and_age_group':'남성 성인','size.base_size':'M','size.size_range':'S · M · L · XL','size.fit_and_ease':'레귤러',
    'bom.description_and_ref':'면 옥스포드 (예시)','bom.composition_weight':'면 100% (예시)','colour.colourway':'WHITE (예시)',
    'sample.factory_contact':'예시 공장','brief.target_market':'KR','sample.dates':'예시 일정',
    'grading.pattern_maker':'예시 담당','pom.measuring_condition':'평평하게 놓고','size.stretch_class':'비신축',
    'label.origin_and_responsible_party':'KR (예시)','flat.scale_note':'DETAIL 1:20 · P1 1:10'}
HEADER=[['brief.brand','brief.season','brief.style_no','brief.style_name','brief.category','brief.version'],
        ['sample.sample_request_no','sample.stage_and_round','brief.gender_and_age_group','size.base_size','size.size_range','size.fit_and_ease'],
        ['bom.description_and_ref','bom.composition_weight','colour.colourway','sample.factory_contact','brief.target_market','sample.dates'],
        ['grading.pattern_maker','pom.measuring_condition','size.stretch_class','label.origin_and_responsible_party','flat.scale_note',None]]
BOM=[('원단','면 옥스포드 (예시)','예시 공급처','면 100%','—','WHITE','몸판·소매·칼라'),
     ('부자재','단추 (예시)','예시 공급처','—','지름 1.1 cm','WHITE','앞단·커프스'),
     ('부자재','심지 (예시)','예시 공급처','—','—','—','칼라·커프스'),
     ('실','봉사 (예시)','예시 공급처','—','—','원단색','전체')]
NOTES=['★ F01 칼라 끝 상침 0.15 cm (design.defining_features)','도식·POM은 기준 사이즈 M 기준 (size.base_size)','측정은 평평하게 놓고 (pom.measuring_condition)','세부 봉제는 P3 봉제 사양 우선 (sample.precedence)']
REVS=['(review.comments / issue.revision_log — 예시: 내용 없음)']

def main_sheet(tpl,fn):
    s=S(297,210); M=10; FX0,FX1,FY0,FY1=10,287,10,194
    # R1 title + sign-off
    s.rect(FX0,FY0,FX1-FX0,FY1-FY0,0.32)
    s.text((FX0+215)/2,FY0+11.5,'작업지시서 MAIN / WORK SHEET MAIN',5.2,'middle','bold')
    s.text(FX0+1,FY0+16.5,'예시 데이터 — EXAMPLE DATA (가상 값, 템플릿 기본값)',1.8,color='#b00')
    sx=215; cw=24
    for i,(ko,en) in enumerate([('담당','Prepared'),('검토','Reviewed'),('승인','Approved')]):
        s.rect(sx+i*cw,FY0,cw,5); labcell(s,sx+i*cw,FY0,cw,5,{'ko':[ko],'en':[en],'ko+en':[ko,en]}[LOC],1.7); s.rect(sx+i*cw,FY0+5,cw,13)
    s.line(FX0,28,FX1,28,0.32)
    # R2 header grid 4 x 6 pairs
    pw=(FX1-FX0)/6; lw_=16
    for r,row in enumerate(HEADER):
        y=28+r*5
        for c,key in enumerate(row):
            x=FX0+c*pw; s.rect(x,y,lw_,5,0.15,'#f2f2f2'); s.rect(x+lw_,y,pw-lw_,5,0.15)
            if key:
                labcell(s,x,y,lw_,5,lab(key),1.55); s.text(x+lw_+1,y+3.4,EX.get(key,''),1.9)
            else:
                labcell(s,x,y,lw_,5,lab(ko='상태',en='Status'),1.55); s.text(x+lw_+1,y+3.4,'DRAFT (style_versions.status)',1.6)
    s.line(FX0,48,FX1,48,0.32)
    # R3 bars
    DX1=162
    for x0,x1,t in [(FX0,DX1,'DETAIL'),(DX1,FX1,'SIZE SPEC')]:
        s.rect(x0,48,x1-x0,5,0.21,'#e6e6e6'); s.text((x0+x1)/2,51.6,t,2.2,'middle','bold')
    # DETAIL flats 1:20 side by side, HPS baseline aligned
    D=20; e=R.Engine(tpl,None); bb=bbox(tpl); k=10/D
    W=max(b[1]-b[0] for b in bb.values()); H=max(b[3]-b[2] for b in bb.values()); top=min(b[2] for b in bb.values())
    bw=W*k; gap=6; need=2*bw+gap
    # 22-6 / 15-2: MAIN DETAIL is always 1:20; if it does not fit -> MAIN_DETAIL_OVERFLOW (no rescale)
    if need>DX1-FX0 or H*k+32+12>117: raise MainDetailOverflow(f'MAIN_DETAIL_OVERFLOW need {need:.1f} mm > {DX1-FX0} mm or height {H*k:.1f} mm')
    X0f=FX0+(DX1-FX0-need)/2+bw/2; X0b=X0f+bw+gap; Yh=53+28-top*k
    INFO['main']=dict(view_w_cm=round(W,2),view_h_cm=round(H,2),need_mm=round(need,1),detail_w_mm=DX1-FX0,margin_each_mm=round((DX1-FX0-need)/2,2))
    flats(s,tpl,None,D,[('front',X0f,Yh),('back',X0b,Yh)])
    s.text(X0f,Yh+(top+H)*k+4,'FRONT 앞' if LOC!='en' else 'FRONT',2,'middle'); s.text(X0b,Yh+(top+H)*k+4,'BACK 뒤' if LOC!='en' else 'BACK',2,'middle')
    scalebar(s,FX0+3,160,D,20)
    s.line(DX1,48,DX1,FY1,0.32)
    # COLOR / TRIM table under DETAIL
    s.rect(FX0,170,DX1-FX0,4,0.21,'#e6e6e6'); s.text((FX0+DX1)/2,173,'원단·부자재 / MATERIALS & TRIMS (bom.*)',1.9,'middle','bold')
    cols=[('bom.item_id_and_type',16),('bom.description_and_ref',30),('bom.supplier',22),('bom.composition_weight',22),('bom.size_and_spec',18),('bom.colour',16),('bom.placement',28)]
    x=FX0
    for key,w in cols:
        s.rect(x,174,w,4,0.15,'#f2f2f2'); s.text(x+w/2,176.9,lab(key)[0] if LOC!='ko+en' else FD[key]['label']['ko'],1.5,'middle'); x+=w
    for r,row in enumerate(BOM):
        x=FX0
        for (key,w),v in zip(cols,row): s.rect(x,178+r*4,w,4,0.15); s.text(x+1,178+r*4+2.9,v,1.6); x+=w
    # SIZE SPEC
    sizes=['S','M','L','XL']; base='M'; poms=e.poms()
    sc=[('코드','Code',7),('측정 부위','Point of measure',36),('허용 ±','Tol. ±',10)]+[(z,z,9) for z in sizes]+[('편차','Grade Δ',9),('측정 방법','How to measure',FX1-DX1-7-36-10-9*len(sizes)-9)]
    y=53; x=DX1
    for ko,en,w in sc:
        s.rect(x,y,w,5,0.15,'#f2f2f2'); labcell(s,x,y,w,5,{'ko':[ko],'en':[en],'ko+en':[ko,en]}[LOC],1.6); x+=w
    y+=5; MAXR=19
    for i,p in enumerate(tpl['poms'][:MAXR]):
        x=DX1; vals=[p['code'],p['label']['ko'] if LOC!='en' else p['label']['en'],'' if p.get('toleranceCm') is None else f"{p['toleranceCm']:g}"]+[f"{poms[p['code']]:g}" if z==base else '' for z in sizes]+['',p['howToMeasure']['ko'] if LOC!='en' else p['howToMeasure']['en']]
        for (ko,en,w),v in zip(sc,vals):
            s.rect(x,y,w,4,0.15); 
            if v: 
                fs=1.55 if w>20 else 1.7
                maxc=int(w/ (fs*0.95))
                s.text(x+(1 if w>12 else w/2),y+2.9,v if len(v)<=maxc else v[:maxc-1]+'…',fs,'start' if w>12 else 'middle')
            x+=w
        y+=4
    s.text(DX1+1,y+2.6,f'기준 사이즈 {base} 값 = 엔진 측정값(pom.base_size_value). 다른 사이즈·편차는 grading.grade_rules 입력 후 채움 (예시: 비움)',1.45,color='#555')
    yN=y+4
    s.rect(DX1,yN,FX1-DX1,4,0.21,'#e6e6e6'); s.text((DX1+FX1)/2,yN+3,'작업 시 주의사항 / WORK NOTES',1.9,'middle','bold')
    for i,t in enumerate(NOTES): s.text(DX1+1.5,yN+7.5+i*3.6,f'{i+1}. {t}',1.75)
    s.rect(DX1,170,FX1-DX1,4,0.21,'#e6e6e6'); s.text((DX1+FX1)/2,173,'수정 내용 / REVISIONS',1.9,'middle','bold')
    for i,t in enumerate(REVS): s.text(DX1+1.5,178+i*3.6,t,1.75)
    s.text(FX0,FY1+4.5,EX['brief.style_no']+' · v1.0 DRAFT · 예시 데이터',1.7); s.text(FX1,FY1+4.5,'1 / 2',1.7,'end')
    open(fn,'w').write(s.svg()); return D,(FX0+3,160,20*10/D)

def p1_sheet(tpl,fn):
    s=S(210,297); FX0,FX1,FY0,FY1=10,200,10,289
    s.rect(FX0,FY0,FX1-FX0,FY1-FY0,0.32)
    s.text(FX0+2,FY0+9,'P1 도식 / Flats — 1:10 (A4 세로, 앞·뒤 위아래)',4,'start','bold')
    s.text(FX0+2,FY0+14,'예시 데이터 — EXAMPLE DATA',1.8,color='#b00')
    sx=FX1-72
    for i,(ko,en) in enumerate([('담당','Prepared'),('검토','Reviewed'),('승인','Approved')]):
        s.rect(sx+i*24,FY0,24,5); labcell(s,sx+i*24,FY0,24,5,[ko,en],1.7); s.rect(sx+i*24,FY0+5,24,13)
    s.line(FX0,38,FX1,38,0.32)
    D=10; k=10/D; bb=bbox(tpl); W=max(b[1]-b[0] for b in bb.values()); H=max(b[3]-b[2] for b in bb.values()); top=min(b[2] for b in bb.values())
    # 22-3 order (A4, 1:10 fixed): (1) landscape side by side (2) portrait side by side (3) portrait stacked; callout cells 25 mm, title 28, bottom 8, gap 20
    if 25*3+2*W*k<=277 and H*k<=154: lay='A4 가로 나란히'
    elif 25*3+2*W*k<=190 and H*k<=241: lay='A4 세로 나란히'
    elif 25*2+W*k<=190 and 2*H*k+20<=241: lay='A4 세로 위아래'
    else: raise Exception('P1 split needed')
    INFO['p1']=dict(layout=lay,view_w_mm=round(W*k,1),view_h_mm=round(H*k,1))
    if lay=='A4 가로 나란히':
        s.w,s.h=297,210; FX0,FX1,FY0,FY1=10,287,10,202
        s.p=[]; s.rect(FX0,FY0,FX1-FX0,FY1-FY0,0.32)
        s.text(FX0+2,FY0+9,'P1 도식 / Flats — 1:10 ('+lay+')',4,'start','bold'); s.text(FX0+2,FY0+14,'예시 데이터 — EXAMPLE DATA',1.8,color='#b00')
        sx=FX1-72
        for i,(ko,en) in enumerate([('담당','Prepared'),('검토','Reviewed'),('승인','Approved')]):
            s.rect(sx+i*24,FY0,24,5); labcell(s,sx+i*24,FY0,24,5,[ko,en],1.7); s.rect(sx+i*24,FY0+5,24,13)
        s.line(FX0,38,FX1,38,0.32)
        X0f=FX0+25+W*k/2; X0b=X0f+W*k+25; Y1=38+25-top*k
        flats(s,tpl,None,D,[('front',X0f,Y1),('back',X0b,Y1)],show_callouts=True,marker_A=True,callout_dy=4)
        s.text(X0f,Y1+(top+H)*k+5,'FRONT 앞',2.2,'middle'); s.text(X0b,Y1+(top+H)*k+5,'BACK 뒤',2.2,'middle')
    else:
        X0=105; Y1=38+20-top*k; Y2=Y1+H*k+20
        flats(s,tpl,None,D,[('front',X0,Y1),('back',X0,Y2)],show_callouts=True,marker_A=True)
        s.text(X0,Y1+(top+H)*k+5,'FRONT 앞',2.2,'middle'); s.text(X0,Y2+(top+H)*k+5,'BACK 뒤',2.2,'middle')
    s.title_=lay
    scalebar(s,FX0+3,FY1-12,D,10)
    s.text(s.w-10,s.h-3,'2 / 2',1.7,'end')
    open(fn,'w').write(s.svg()); return D,lay

TEE_EX={'brief.style_no':'EX-TS-0001','brief.style_name':'베이직 티셔츠 (예시)','brief.category':'티셔츠','bom.description_and_ref':'면 싱글 저지 (예시)'}
TEE_BOM=[('원단','면 싱글 저지 (예시)','예시 공급처','면 100%','—','WHITE','몸판·소매'),
         ('부자재','넥 립 (예시)','예시 공급처','—','—','WHITE','목둘레'),
         ('실','봉사 (예시)','예시 공급처','—','—','원단색','전체')]
TEE_NOTES=['도식·POM은 기준 사이즈 M 기준 (size.base_size)','측정은 평평하게 놓고 (pom.measuring_condition)','세부 봉제는 P3 봉제 사양 우선 (sample.precedence)']
def build(tplpath,name):
    import cairosvg,pymupdf,shutil
    tpl=json.load(open(tplpath)); out='/workspace/flat-tool/_review/'; tmp=out+'sheet/'
    m=main_sheet(tpl,tmp+name+'_P0_main.svg'); p=p1_sheet(tpl,tmp+name+'_P1_1to10.svg')
    doc=pymupdf.open()
    for n in [name+'_P0_main',name+'_P1_1to10']:
        cairosvg.svg2pdf(url=tmp+n+'.svg',write_to=tmp+n+'.pdf'); cairosvg.svg2png(url=tmp+n+'.svg',write_to=tmp+n+'.png',dpi=200)
        doc.insert_pdf(pymupdf.open(tmp+n+'.pdf'))
    suffix='' if name=='shirt' else '_'+name
    doc.save(out+f'P1_main_sheet_sample{suffix}.pdf')
    shutil.copy(tmp+name+'_P0_main.png',out+f'P1_main_sheet_sample{suffix}.png'); shutil.copy(tmp+name+'_P1_1to10.png',out+f'P1_main_sheet_sample{suffix}_p2_flats_1to10.png')
    return dict(INFO)
if __name__=='__main__':
    LOC=sys.argv[1] if len(sys.argv)>1 else 'ko+en'
    print('shirt',build('/workspace/flat-tool/_v2/templates/shirt_basic.json','shirt'))
    EX.update(TEE_EX); BOM[:]=TEE_BOM; NOTES[:]=TEE_NOTES
    print('tshirt',build('/workspace/flat-tool/_v2/templates/tshirt_basic.json','tshirt'))
    # overflow check (template range extremes): shirt with max chest/sleeve
    t=json.load(open('/workspace/flat-tool/_v2/templates/shirt_basic.json')); P={q['key']:q for q in t['params']}
    over={'chest_half':P['chest_half']['max'],'hem_half':P['hem_half']['max'],'shoulder_width':P['shoulder_width']['max'],'sleeve_length':P['sleeve_length']['max'],'sleeve_angle':P['sleeve_angle']['max']}
    bb=bbox(t,over); W=max(b[1]-b[0] for b in bb.values()); need=2*W*0.5+6
    print('overflow fixture',over,'view W cm %.1f need %.1f mm > 152 ->'%(W,need),'MAIN_DETAIL_OVERFLOW' if need>152 else 'fits')
