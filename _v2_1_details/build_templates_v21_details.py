"""Build shirt_basic_v21.json / tshirt_basic_v21.json (template v1.2.0, 2026-10-28 KST).
Base = _v2_1_details/base/*_v1.1.0.json (copies of the developer's v1.1.0 in _v2/templates, which are NOT modified).
Every new param carries `basis` = where the default comes from:
  sourced            : default taken from a cited source (url)
  template_existing  : value was already hard-coded in v1.1.0 geometry; now exposed as a param (same number)
  convention         : industry convention, one-line reason
  seed_unverified    : drawing start value only. [확인 필요] - the user types the real value (Arbe principle)
Ranges: only geometric/physical bounds are given (minExpr/maxExpr). Static min/max of new params are [확인 필요]
(rangeStatus:'unverified'); 0 = 'none' lower bounds are fixed."""
import json, copy, os
H=os.path.dirname(os.path.abspath(__file__))
L=lambda ko,en:{"ko":ko,"en":en}
def O(v,ko,en): return {"value":v,"label":L(ko,en)}
SRC={
 'overlap':"https://www.sewing.org/files/guidelines/6_105_button_button.pdf",
 'overlap2':"https://pubs.nmsu.edu/_c/C232/index.html",
 'bd':"https://www.threadsmagazine.com/project-guides/fit-and-sew-tops/create-a-foolproof-button-down-collar",
 'bartack':"https://assets.ctfassets.net/6ufjjlh0gzjl/381eT50BzJdGvx3Acta54L/d1c8aba6d3118325ed1ea5eb2b77b654/KNIT_CONSTRUCTION_STANDARDS_NEW.pdf",
 'iso304':"https://www.amefird.com/wp-content/uploads/2009/10/3Stitch-Matrix-10-8-10.pdf",
 'tape':"https://www.ecigroup-global.com/en/news-page/back-neck-tape-tshirt-manufacturing-guide.html",
 'kohls':"https://www.scribd.com/document/650317437/How-to-Measure-Guide-Updated-2-22021",
 'ligne':"https://www.buttoncare.com/kb/button-size-conversion-chart.html",
}
def basis(kind,ko,url=None):
    b={"status":kind,"note":{"ko":ko}}
    if url: b["url"]=url
    return b
def P(key,kind,ko,en,group,order,default,unit=None,options=None,min=None,max=None,step=None,pom=None,vis=None,b=None,minExpr=None,maxExpr=None,unverified=True,required=True):
    p={"key":key,"kind":kind,"label":L(ko,en),"default":default,"group":group,"order":order,"required":required}
    if unit: p["unit"]=unit
    if options: p["options"]=options
    for k,v in (("min",min),("max",max),("step",step),("pomCode",pom),("visibleIf",vis),("minExpr",minExpr),("maxExpr",maxExpr)):
        if v is not None: p[k]=v
    if kind in('length','count') and unverified: p["rangeStatus"]="unverified"
    if b: p["basis"]=b
    return p
def C(id,expr,sev,ko,en,vis=None):
    c={"id":id,"expr":expr,"severity":sev,"message":L(ko,en)}
    if vis: c["visibleIf"]=vis
    return c
def insert_after(lst,key,objs,field='key'):
    i=[x[field] for x in lst].index(key)
    for k,o in enumerate(objs): lst.insert(i+1+k,o)
def view(d,name): return next(v for v in d['views'] if v['view']==name)
def path(v,pid): return next(p for p in v['paths'] if p['id']==pid)
def renorder(d):
    g={}
    for p in d['params']:
        g.setdefault(p['group'],0); g[p['group']]+=1; p['order']=g[p['group']]
SETTINGS_COMMON={"bh_extra_cm":0.3,"bh_inner_cm":0.2,
 "_note":{"ko":"[설정값] DR-12: 단추구멍 길이 = 단추 지름 + bh_extra_cm, 단추 중심은 구멍 끝에서 bh_inner_cm. 관리자 설정 표가 우선"}}

# ============================ SHIRT: params ============================
def shirt_params(d):
    prm=d['params']; PK={p['key']:p for p in prm}
    PK['placket_width']['label']=L("앞단 폭 (겹침 폭 = 앞단 폭)","Placket width (= overlap extension)")
    PK['front_yoke_depth']['label']=L("앞 요크 깊이 (HPS에서, 0 = 앞 요크 없음)","Front yoke depth from HPS (0 = none)")
    PK['front_yoke_depth']['maxExpr']="min(front_neck_drop, arm_dy)"
    PK['yoke_depth']['minExpr']="shoulder_drop - back_neck_drop + 1"
    PK['yoke_depth']['maxExpr']="shoulder_drop + arm_dy - back_neck_drop"
    PK['armhole_straight']['minExpr']="arm_dx + 1"
    PK['pocket_from_cf']['minExpr']="placket_width/2"; PK['pocket_from_cf']['visibleIf']="pocket_enabled == 1"
    for k in ('pocket_width','pocket_height','pocket_from_hps'): PK[k]['visibleIf']="pocket_enabled == 1"
    PK['pleat_depth']['visibleIf']="box_pleat == 1"
    PK['cuff_pleat_count']['label']=L("소매 턱 수 (커프스 쪽)","Sleeve pleats at cuff")
    seed=lambda: basis('seed_unverified',"도식 시작값 [확인 필요]")
    insert_after(prm,'stand_height',[
     P('collar_type','choice',"칼라 종류","Collar type",'collar',0,'point',options=[
        O('point',"포인트 칼라 (레귤러)","Point collar (regular)"),O('button_down',"버튼다운 칼라","Button-down collar"),
        O('band',"밴드 칼라 (깃 없음)","Band collar (stand only)")],b=basis('template_existing',"v1.1.0 형상 = 포인트 칼라")),
    ])
    insert_after(prm,'collar_back_width',[
     P('collar_length','length',"칼라 둘레 (밴드 단추 중심~단추구멍 끝)","Collar length (button centre to far end of buttonhole)",'collar',0,44.5,unit="cm",min=0,step=0.1,pom="U",
       b=basis('template_existing',"기본값 = 템플릿 기본값의 목둘레 봉제선 계산값 + 밴드 단추구멍(지름×0.9 + 0.3) − 0.2, 0.5 단위 반올림 (예시값, 실측으로 교체)")),
     P('button_down_inset','length',"버튼다운 단추구멍 위치 (칼라 끝에서)","Button-down hole from collar point",'collar',0,1.3,unit='cm',min=0.3,step=0.1,
       vis="collar_type == 'button_down'",maxExpr="collar_point",b=basis('sourced',"Threads: 칼라 끝에서 약 1/2 in 안쪽",SRC['bd'])),
     P('collar_button_diameter','length',"칼라·소형 단추 지름","Collar (small) button diameter",'collar',0,0.8,unit='cm',min=0.5,step=0.05,
       vis="collar_type == 'button_down'",b=basis('sourced',"Threads: 12–13L(약 8 mm). 1L = 0.635 mm",SRC['bd'])),
    ])
    insert_after(prm,'placket_width',[
     P('overlap','choice',"여밈 겹침 방향","Closure overlap",'closure',0,'right_over_left',options=[
        O('right_over_left',"착용자 오른쪽이 위 (여성 관행)","Right over left (womenswear convention)"),
        O('left_over_right',"착용자 왼쪽이 위 (남성 관행)","Left over right (menswear convention)")],
        b=basis('convention',"여성복은 오른쪽 앞판이 위(단추는 착용자 왼쪽), 남성복은 반대. 파르코 페르 떼 여성 워크웨어 기준. v1.1.0 도식(밴드 끝 x>0)도 이 방향",SRC['overlap'])),
     P('placket_type','choice',"앞단 종류","Front placket type",'closure',0,'front_placket',options=[
        O('front_placket',"겉단 (덧단, 상침 2줄)","Front placket (2 rows topstitch)"),
        O('french_front',"안단 (프렌치 프런트, 겉 상침 없음)","French front (no placket)"),
        O('hidden',"히든 (단추 숨김, 플라이 프런트)","Hidden placket (fly front)")],b=basis('template_existing',"v1.1.0 형상 = 겉단")),
    ])
    insert_after(prm,'buttonhole_orientation',[
     P('spare_button_count','count',"여분 단추 수","Spare buttons",'closure',0,0,unit='ea',min=0,step=1,
       b=basis('seed_unverified',"0 = 없음. 부착 위치는 디테일 사양(글) [확인 필요]")),
    ])
    insert_after(prm,'pocket_enabled',[
     P('pocket_type','choice',"포켓 종류","Pocket type",'pocket',0,'patch',vis="pocket_enabled == 1",options=[
        O('patch',"패치 포켓","Patch pocket"),O('patch_flap',"패치 + 플랩","Patch with flap")],b=basis('template_existing',"v1.1.0 형상 = 패치")),
     P('pocket_corner','choice',"포켓 밑 모양","Pocket bottom shape",'pocket',0,'pointed',vis="pocket_enabled == 1",options=[
        O('pointed',"뾰족 (오각)","Pointed"),O('round',"둥근 모서리","Rounded corners"),O('square',"각진 모서리","Square"),O('angled',"모서리 사선","Angled corners")],
        b=basis('template_existing',"v1.1.0 형상 = 뾰족")),
     P('pocket_side','choice',"포켓 위치 (좌우)","Pocket side",'pocket',0,'wearer_left',vis="pocket_enabled == 1",options=[
        O('wearer_left',"착용자 왼쪽 가슴","Wearer's left chest"),O('both',"양쪽 가슴","Both chests")],b=basis('template_existing',"v1.1.0 = 한쪽(x>0 = 착용자 왼쪽)")),
    ])
    insert_after(prm,'pocket_from_cf',[
     P('pocket_point_depth','length',"포켓 밑 뾰족·모서리 크기","Pocket point / corner size",'pocket',0,1.5,unit='cm',min=0,step=0.1,
       vis="pocket_enabled == 1 && pocket_corner != 'square'",maxExpr="min(pocket_height/2, pocket_width/2)",b=basis('template_existing',"v1.1.0에 1.5 cm로 하드코딩돼 있던 값")),
     P('pocket_hem_height','length',"포켓 입구 접어박기 폭","Pocket hem (facing) depth",'pocket',0,2,unit='cm',min=0,step=0.1,vis="pocket_enabled == 1",
       maxExpr="pocket_height/2",b=basis('template_existing',"v1.1.0에 2 cm로 하드코딩돼 있던 값")),
     P('pocket_flap_height','length',"플랩 높이","Flap height",'pocket',0,5,unit='cm',min=0,step=0.1,pom='X',
       vis="pocket_enabled == 1 && pocket_type == 'patch_flap'",maxExpr="pocket_height",b=seed()),
     P('pocket_flap_above','length',"플랩 봉제선~포켓 입구 거리","Flap seam above pocket mouth",'pocket',0,1,unit='cm',min=0,step=0.1,
       vis="pocket_enabled == 1 && pocket_type == 'patch_flap'",maxExpr="min(pocket_flap_height, pocket_from_hps - front_yoke_depth)",b=seed()),
     P('pocket_flap_button','toggle',"플랩 단추","Flap button",'pocket',0,True,vis="pocket_enabled == 1 && pocket_type == 'patch_flap'",b=seed()),
    ])
    insert_after(prm,'cuff_height',[
     P('cuff_shape','choice',"커프스 모서리 모양","Cuff corner shape",'sleeve',0,'square',options=[
        O('square',"각진","Square"),O('round',"둥근","Rounded"),O('angled',"사선 (컷)","Angled (mitred)")],b=basis('template_existing',"v1.1.0 형상 = 각진")),
     P('cuff_corner_size','length',"커프스 모서리 크기","Cuff corner size",'sleeve',0,1.5,unit='cm',min=0,step=0.1,vis="cuff_shape != 'square'",
       maxExpr="min(cuff_height, cuff_width)/2",b=seed()),
     P('cuff_button_count','count',"커프스 단추 수","Cuff buttons",'sleeve',0,1,unit='ea',min=1,max=2,step=1,unverified=False,
       b=basis('convention',"1 = 일반 배럴 커프스, 2 = 세로 2단. 위치는 커프스 끝에서 단추 지름만큼 안쪽(겹침분 = 단추 지름 관행) [확인 필요]")),
    ])
    insert_after(prm,'cuff_pleat_count',[
     P('cuff_pleat_direction','choice',"소매 턱 방향","Sleeve pleat direction",'sleeve',0,'toward_placket',vis="cuff_pleat_count >= 1",options=[
        O('toward_placket',"트임 쪽으로 접음","Folded toward placket"),O('away_from_placket',"트임 반대쪽으로 접음","Folded away from placket")],
        b=basis('seed_unverified',"기본 방향 [확인 필요]")),
    ])
    insert_after(prm,'hem_curve_rise',[
     P('back_length_extra','length',"뒤 총장 추가 (뒤가 앞보다 긴 길이)","Back length extra (back longer than front)",'body',0,0,unit='cm',min=0,step=0.1,
       b=basis('seed_unverified',"0 = 앞뒤 같음 (v1.1.0과 동일)")),
     P('side_vent_length','length',"옆트임 길이","Side vent length",'body',0,0,unit='cm',min=0,step=0.1,pom='Y',maxExpr="dist(UA, HEM_S)",
       b=basis('seed_unverified',"0 = 없음")),
     P('waist_dart','choice',"허리 다트","Waist darts",'body',0,'none',options=[
        O('none',"없음","None"),O('back',"뒤판만","Back only"),O('front_back',"앞·뒤판","Front and back")],b=basis('template_existing',"v1.1.0 = 다트 없음")),
     P('waist_from_hps','length',"허리선 위치 (HPS에서, 다트 중심)","Waist level from HPS (dart centre)",'body',0,40,unit='cm',min=0,step=0.1,
       vis="waist_dart != 'none'",b=basis('seed_unverified',"도식 시작값 [확인 필요]. 여성 기준 사이즈 실측으로 교체")),
     P('dart_length','length',"다트 길이 (피시아이 전체)","Dart length (fisheye, total)",'body',0,24,unit='cm',min=0,step=0.1,vis="waist_dart != 'none'",b=seed()),
     P('dart_intake','length',"다트 분량 (허리선 폭)","Dart intake at waist",'body',0,2,unit='cm',min=0,step=0.1,vis="waist_dart != 'none'",b=seed()),
     P('front_dart_from_cf','length',"앞 다트 위치 (CF에서)","Front dart from CF",'body',0,10,unit='cm',min=0,step=0.1,vis="waist_dart == 'front_back'",
       minExpr="placket_width/2 + 1 + dart_intake/2",b=seed()),
     P('back_dart_from_cb','length',"뒤 다트 위치 (CB에서)","Back dart from CB",'body',0,10,unit='cm',min=0,step=0.1,vis="waist_dart != 'none'",b=seed()),
    ])
    insert_after(prm,'pleat_depth',[
     P('locker_loop','toggle',"로커 루프 (뒤 요크 CB)","Locker loop (back yoke CB)",'back',0,False,b=basis('template_existing',"v1.1.0 = 없음")),
     P('locker_loop_length','length',"로커 루프 길이","Locker loop length",'back',0,5,unit='cm',min=0,step=0.1,pom='Z',vis="locker_loop == 1",
       b=basis('seed_unverified',"측정법 = Kohl's POM A129(끝~끝, 중심선). 값은 [확인 필요]",SRC['kohls'])),
     P('locker_loop_width','length',"로커 루프 폭","Locker loop width",'back',0,1,unit='cm',min=0,step=0.1,vis="locker_loop == 1",
       b=basis('seed_unverified',"측정법 = Kohl's POM A129A. 값은 [확인 필요]",SRC['kohls'])),
    ])
    insert_after(prm,'topstitch_width',[
     P('bartack_points','multichoice',"바택(통크) 위치","Bartack locations",'stitch',0,[],options=[
        O('pocket_corners',"포켓 입구 양끝","Pocket mouth corners"),O('sleeve_placket_top',"소매 트임 끝","Sleeve placket top"),
        O('side_vent_top',"옆트임 끝","Side vent top"),O('hidden_placket_tacks',"히든 앞단 단추 사이","Between buttons on hidden placket")],
        b=basis('seed_unverified',"기본 = 없음 (기본 셔츠). 워크웨어는 보통 켬 [확인 필요]")),
     P('bartack_length','length',"바택 길이","Bartack length",'stitch',0,0.64,unit='cm',min=0.2,step=0.01,
       b=basis('sourced',"바택 1/4 in(0.64 cm), ISO 4915 #304 지그재그 본봉",SRC['bartack'])),
    ])
    prm.extend(artwork_params(22,10,7,4,"도식 시작값 [확인 필요] (왼가슴 로고 자수 예시 위치)"))
    renorder(d)

def artwork_params(start_hps,from_center,w,h,ko_note):
    b=basis('seed_unverified',ko_note)
    return [
     P('artwork_enabled','toggle',"아트워크 (자수·프린트)","Artwork (embroidery / print)",'artwork',0,False,b=basis('template_existing',"기본 = 없음")),
     P('artwork_view','choice',"아트워크 면","Artwork side",'artwork',0,'front',vis="artwork_enabled == 1",options=[O('front',"앞판","Front"),O('back',"뒤판","Back")],b=b),
     P('artwork_width','length',"아트워크 가로","Artwork width",'artwork',0,w,unit='cm',min=0,step=0.1,vis="artwork_enabled == 1",b=b),
     P('artwork_height','length',"아트워크 세로","Artwork height",'artwork',0,h,unit='cm',min=0,step=0.1,vis="artwork_enabled == 1",b=b),
     P('artwork_from_hps','length',"아트워크 위치: HPS 선에서 상자 윗변까지","Artwork top below HPS line",'artwork',0,start_hps,unit='cm',min=0,step=0.1,vis="artwork_enabled == 1",b=b),
     P('artwork_from_center','length',"아트워크 위치: CF/CB에서 상자 중심까지 (+ = 착용자 왼쪽)","Artwork centre from CF/CB (+ = wearer's left)",'artwork',0,from_center,unit='cm',step=0.1,vis="artwork_enabled == 1",b=b),
    ]
def artwork_points():
    pts={}
    for s,cx in (('F','art_cx_f'),('B','art_cx_b')):
        pts.update({f"ART{s}_TL":{"x":f"{cx} - artwork_width/2","y":"artwork_from_hps"},f"ART{s}_TR":{"x":f"{cx} + artwork_width/2","y":"artwork_from_hps"},
                    f"ART{s}_BR":{"x":f"{cx} + artwork_width/2","y":"artwork_from_hps + artwork_height"},f"ART{s}_BL":{"x":f"{cx} - artwork_width/2","y":"artwork_from_hps + artwork_height"},
                    f"ART{s}_C0":{"x":cx,"y":"0"},f"ART{s}_CT":{"x":cx,"y":"artwork_from_hps"},
                    f"ART{s}_M0":{"x":"0","y":"artwork_from_hps + artwork_height/2"},f"ART{s}_MC":{"x":cx,"y":"artwork_from_hps + artwork_height/2"}})
    return pts
def artwork_paths(s):
    S=s.upper(); vis=f"artwork_enabled == 1 && artwork_view == '{'front' if s=='f' else 'back'}'"
    return [
     {"id":f"artwork_box_{s}","layer":"hidden","mirror":False,"visibleIf":vis,"segs":[["M",f"ART{S}_TL"],["L",f"ART{S}_TR"],["L",f"ART{S}_BR"],["L",f"ART{S}_BL"],["Z"]]},
     {"id":f"artwork_dim_v_{s}","layer":"annotation","mirror":False,"visibleIf":vis,"segs":[["M",f"ART{S}_C0"],["L",f"ART{S}_CT"]],"dimLabel":"artwork_from_hps","arrows":"both"},
     {"id":f"artwork_dim_h_{s}","layer":"annotation","mirror":False,"visibleIf":vis+" && abs(artwork_from_center) > 0.05","segs":[["M",f"ART{S}_M0"],["L",f"ART{S}_MC"]],"dimLabel":"abs(artwork_from_center)","arrows":"both"},
     {"id":f"artwork_dim_hps_{s}","layer":"annotation","mirror":False,"visibleIf":vis,"segs":[["M","HPS"],["L",f"ART{S}_C0"]]},
    ]
def dart_segs(pre):
    T,Bt,Lf,R=f"{pre}_T",f"{pre}_B",f"{pre}_L",f"{pre}_R"
    return [["M",T],["C",f"P({T})+V(-dart_intake*0.25,dart_length*0.25)",f"P({Lf})+V(0,-dart_length/6)",Lf],
            ["C",f"P({Lf})+V(0,dart_length/6)",f"P({Bt})+V(-dart_intake*0.25,-dart_length*0.25)",Bt],
            ["C",f"P({Bt})+V(dart_intake*0.25,-dart_length*0.25)",f"P({R})+V(0,dart_length/6)",R],
            ["C",f"P({R})+V(0,-dart_length/6)",f"P({T})+V(dart_intake*0.25,dart_length*0.25)",T]]

# ============================ SHIRT: geometry ============================
CUFF_SEGS=[["L","CUFF_O"],["L","CO2A"],["C","if(cuff_shape == 'round', P(CUFF_O2), P(CO2A))","if(cuff_shape == 'round', P(CUFF_O2), P(CO2B))","CO2B"],
           ["L","CI2A"],["C","if(cuff_shape == 'round', P(CUFF_I2), P(CI2A))","if(cuff_shape == 'round', P(CUFF_I2), P(CI2B))","CI2B"],["L","CUFF_I"]]
def corner_segs(pre,close=True,start_top=True):
    r=lambda a,b: f"if(pocket_corner == 'round', P({pre}_{a}), P({pre}_{b}))"
    body=[["L",f"{pre}_BR1"],["C",r('BRC','BR1'),r('BRC','BR2'),f"{pre}_BR2"],["L",f"{pre}_BM"],["L",f"{pre}_BL2"],
          ["C",r('BLC','BL2'),r('BLC','BL1'),f"{pre}_BL1"]]
    return body
def shirt_geometry(d):
    D=d['derived']
    D.update({
     "ov_s":"if(overlap == 'right_over_left', 1, -1)",
     "col_fall":"max(collar_back_width - stand_height, 0.3)",
     "bh_len":"button_diameter + bh_extra_cm",
     "cc":"if(cuff_shape == 'square', 0, cuff_corner_size)",
     "poc_pd":"if(pocket_corner == 'square', 0, pocket_point_depth)",
     "poc_bot":"pocket_from_hps + pocket_height",
     "poc_xl":"pocket_from_cf","poc_xr":"pocket_from_cf + pocket_width","poc_xc":"pocket_from_cf + pocket_width/2",
     "flap_top":"pocket_from_hps - pocket_flap_above","flap_bot":"pocket_from_hps - pocket_flap_above + pocket_flap_height",
     "back_hem_y":"body_length + back_length_extra",
     "art_cx_f":"artwork_from_center","art_cx_b":"-artwork_from_center",
     "pl_dir":"if(cuff_pleat_direction == 'toward_placket', -1, 1)",
    })
    Pt=d['points']
    rc="pocket_corner == 'round' || pocket_corner == 'angled'"
    def corner_pts(pre,xl,xr,xc,bot):
        return {f"{pre}_BR1":{"x":xr,"y":f"{bot} - if(pocket_corner == 'square', 0, poc_pd)"},
                f"{pre}_BR2":{"x":f"{xr} - if({rc}, poc_pd, 0)","y":f"if(pocket_corner == 'pointed', {bot} - poc_pd, {bot})"},
                f"{pre}_BRC":{"x":xr,"y":bot},f"{pre}_BM":{"x":xc,"y":bot},
                f"{pre}_BL2":{"x":f"{xl} + if({rc}, poc_pd, 0)","y":f"if(pocket_corner == 'pointed', {bot} - poc_pd, {bot})"},
                f"{pre}_BL1":{"x":xl,"y":f"{bot} - if(pocket_corner == 'square', 0, poc_pd)"},f"{pre}_BLC":{"x":xl,"y":bot}}
    for k in ('POC_BR','POC_BM','POC_BL'): Pt.pop(k,None)
    Pt.update(corner_pts('POC','poc_xl','poc_xr','poc_xc','poc_bot'))
    Pt.update(corner_pts('FL','poc_xl','poc_xr','poc_xc','flap_bot'))
    Pt.update({
     "COL_BACK":{"x":"HPS.x + col_fall*0.4","y":"-stand_height"},
     "BCOL_TOP":{"x":"HPS.x + col_fall*0.5","y":"-stand_height"},
     "COL_SIDE":{"x":"HPS.x + col_fall","y":"SP.y*col_fall/(SP.x - HPS.x) + col_fall*0.35"},
     "BCOL_BOT_S":{"x":"HPS.x + col_fall","y":"SP.y*col_fall/(SP.x - HPS.x)"},
     "ROLL_S":{"x":"HPS.x - col_fall*0.27","y":"-0.5"},
     "BD_REF":{"x":"(STAND_CF.x + COL_SIDE.x)/2","y":"(STAND_CF.y + COL_SIDE.y)/2"},
     "BD_P":{"x":"COL_PT.x + norm(COL_PT, BD_REF).x*button_down_inset","y":"COL_PT.y + norm(COL_PT, BD_REF).y*button_down_inset"},
     "BAND_TOP_S":{"x":"HPS.x","y":"-stand_height"},
     "STAND_END":{"x":"ov_s*placket_width/2","y":"stand_top_y"},
     "STAND_END_B":{"x":"ov_s*placket_width/2","y":"front_neck_drop"},
     "PE_A":{"x":"ov_s*placket_width/2","y":"if(ov_s > 0, front_neck_drop, body_length)"},
     "PE_B":{"x":"ov_s*placket_width/2","y":"if(ov_s > 0, body_length, front_neck_drop)"},
     "PS_A":{"x":"-ov_s*placket_width/2","y":"if(ov_s > 0, body_length, front_neck_drop)"},
     "PS_B":{"x":"-ov_s*placket_width/2","y":"if(ov_s > 0, front_neck_drop, body_length)"},
     "FL_TL":{"x":"poc_xl","y":"flap_top"},"FL_TR":{"x":"poc_xr","y":"flap_top"},
     "FL_BTN":{"x":"poc_xc","y":"flap_bot - poc_pd - button_diameter"},
     "CO2A":{"x":"CUFF_O2.x - ux*cc","y":"CUFF_O2.y - uy*cc"},
     "CO2B":{"x":"CUFF_O2.x + nx*cc","y":"CUFF_O2.y + ny*cc"},
     "CI2A":{"x":"CUFF_I2.x - nx*cc","y":"CUFF_I2.y - ny*cc"},
     "CI2B":{"x":"CUFF_I2.x - ux*cc","y":"CUFF_I2.y - uy*cc"},
     "CUFF_E_T":{"x":"SPLK_B.x","y":"SPLK_B.y"},
     "CUFF_E_B":{"x":"SPLK_B.x + ux*cuff_height","y":"SPLK_B.y + uy*cuff_height"},
     "HEM_CB":{"x":"0","y":"back_hem_y"},
     "VT":{"x":"HEM_S.x + (UA.x - HEM_S.x)*side_vent_length/dist(HEM_S, UA)","y":"HEM_S.y + (UA.y - HEM_S.y)*side_vent_length/dist(HEM_S, UA)"},
     "VT_IN":{"x":"VT.x - topstitch_width","y":"VT.y"},
     "VB_IN":{"x":"HEM_S.x - topstitch_width","y":"HEM_S.y"},
     "LL_T0":{"x":"0","y":"yoke_y"},"LL_TR":{"x":"locker_loop_width/2","y":"yoke_y"},
     "LL_BR":{"x":"locker_loop_width/2","y":"yoke_y + locker_loop_length"},"LL_B0":{"x":"0","y":"yoke_y + locker_loop_length"},
    })
    for k in (1,2):   # pleat direction arrows (DR-20): symbol size 1.0 cm / head 0.35 cm (drawing symbol, not a measurement)
        b=f"CPL_CP{k}_B"
        Pt.update({f"PA{k}_0":{"x":f"{b}.x - ux*1.0","y":f"{b}.y - uy*1.0"},
                   f"PA{k}_1":{"x":f"PA{k}_0.x + nx*pl_dir*1.0","y":f"PA{k}_0.y + ny*pl_dir*1.0"},
                   f"PA{k}_H1":{"x":f"PA{k}_1.x - nx*pl_dir*0.35 + ux*0.2","y":f"PA{k}_1.y - ny*pl_dir*0.35 + uy*0.2"},
                   f"PA{k}_H2":{"x":f"PA{k}_1.x - nx*pl_dir*0.35 - ux*0.2","y":f"PA{k}_1.y - ny*pl_dir*0.35 - uy*0.2"}})
    for pre,xexpr in (('FD','front_dart_from_cf'),('BD','back_dart_from_cb')):
        Pt.update({f"{pre}_T":{"x":xexpr,"y":"waist_from_hps - dart_length/2"},f"{pre}_B":{"x":xexpr,"y":"waist_from_hps + dart_length/2"},
                   f"{pre}_L":{"x":f"{xexpr} - dart_intake/2","y":"waist_from_hps"},f"{pre}_R":{"x":f"{xexpr} + dart_intake/2","y":"waist_from_hps"}})
    Pt.pop('PLK_T',None); Pt.pop('PLK_B',None)
    Pt.update(artwork_points())

def recuff(segs):
    ids=[s[1] if len(s)>1 else None for s in segs]
    i=ids.index('CUFF_O'); j=ids.index('CUFF_I')
    return segs[:i]+CUFF_SEGS+segs[j+1:]

def shirt_views(d):
    F=view(d,'front'); B=view(d,'back'); Fp=F['paths']; Bp=B['paths']
    for v in (F,B):
        sil=path(v,'silhouette'); sil['segs']=recuff(sil['segs'])
    bsil=path(B,'silhouette')
    bsil['segs']=[s if s[0]!='C' or s[-1]!='HEM_C' else ["C","P(HEM_S)+V(-HEM_S.x*0.35,(back_hem_y-side_hem_y)*0.9)","P(HEM_CB)+V(HEM_S.x*0.45,0)","HEM_CB"] for s in bsil['segs']]
    path(B,'hem_ref')['segs']=[["M","HEM_S"],["C","P(HEM_S)+V(-HEM_S.x*0.35,(back_hem_y-side_hem_y)*0.9)","P(HEM_CB)+V(HEM_S.x*0.45,0)","HEM_CB"]]
    # collar curves now scale with collar params (was fixed cm offsets)
    leaf=[["M","STAND_CF"],["L","COL_PT"],["C","lerp(COL_PT, COL_SIDE, 0.2)","P(COL_SIDE)+V(0,(COL_PT.y-COL_SIDE.y)*0.2)","COL_SIDE"]]
    path(F,'collar_leaf')['segs']=leaf+[["L","COL_BACK"],["C","P(COL_BACK)+V(-col_fall*0.8,-col_fall*0.33)","P(TOP_C)+V(HPS.x*0.6,0)","TOP_C"]]
    path(F,'collar_outer_ref')['segs']=copy.deepcopy(leaf)
    path(F,'collar_roll')['segs']=[["M","STAND_CF"],["C","P(STAND_CF)+V(0.4,-0.7)","P(ROLL_S)+V(-col_fall,col_fall*0.4)","ROLL_S"]]
    for pid in ('collar_leaf','collar_roll','collar_topstitch'): path(F,pid)['visibleIf']="collar_type != 'band'"
    for pid in ('back_collar','back_collar_ref'):
        path(B,pid)['segs'][1]=["C","P(BCOL_BOT_C)+V(HPS.x*0.6,0)","P(BCOL_BOT_S)+V(-col_fall,col_fall*0.4)","BCOL_BOT_S"]
    path(B,'back_collar')['segs'][3]=["C","P(BCOL_TOP)+V(-col_fall*0.8,0)","P(TOP_C)+V(HPS.x*0.6,0)","TOP_C"]
    for pid in ('back_collar','back_collar_topstitch'): path(B,pid)['visibleIf']="collar_type != 'band'"
    i=[p['id'] for p in Fp].index('stand_end')
    Fp[i:i]=[
     {"id":"band_back_inside","layer":"outline","visibleIf":"collar_type == 'band'",
      "segs":[["M","BAND_TOP_S"],["C","P(BAND_TOP_S)+V(0,back_neck_drop*0.5)","P(TOP_C)+V(neck_width/2*0.6,0)","TOP_C"]]},
     {"id":"band_collar_front","layer":"outline","fill":"white","joinMirror":True,"visibleIf":"collar_type == 'band'",
      "segs":[["M","STAND_CF"],["C","P(STAND_CF)+V(neck_width/2*0.55,0)","P(BAND_TOP_S)+V(0,front_neck_drop*0.55)","BAND_TOP_S"],
              ["L","HPS"],["C","P(HPS)+V(0,front_neck_drop*0.55)","P(CFN)+V(neck_width/2*0.55,0)","CFN"]]},
     {"id":"band_top_ref","layer":"guide","segs":[["M","STAND_CF"],["C","P(STAND_CF)+V(neck_width/2*0.55,0)","P(BAND_TOP_S)+V(0,front_neck_drop*0.55)","BAND_TOP_S"]]},
     {"id":"band_topstitch","layer":"topstitch","visibleIf":"collar_type == 'band'",
      "offsetOf":{"pathId":"band_top_ref","distanceCm":"edge_stitch*2","side":"right","trimTo":["band_collar_front"]}},
    ]
    Bp.extend([
     {"id":"back_band","layer":"outline","fill":"white","joinMirror":True,"visibleIf":"collar_type == 'band'",
      "segs":[["M","TOP_C"],["C","P(TOP_C)+V(neck_width/2*0.6,0)","P(BAND_TOP_S)+V(0,back_neck_drop*0.5)","BAND_TOP_S"],
              ["L","HPS"],["C","P(HPS)+V(0,back_neck_drop*0.5)","P(CBN)+V(neck_width/2*0.6,0)","CBN"]]},
     {"id":"back_band_ref","layer":"guide","segs":[["M","TOP_C"],["C","P(TOP_C)+V(neck_width/2*0.6,0)","P(BAND_TOP_S)+V(0,back_neck_drop*0.5)","BAND_TOP_S"]]},
     {"id":"back_band_topstitch","layer":"topstitch","visibleIf":"collar_type == 'band'",
      "offsetOf":{"pathId":"back_band_ref","distanceCm":"edge_stitch*2","side":"left","trimTo":["back_band"]}},
     {"id":"back_neck_ref","layer":"guide","segs":[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"]]},
    ])
    i=[p['id'] for p in Fp].index('placket_seam')
    assert Fp[i+1]['id']=='placket_topstitch'
    Fp[i:i+2]=[
     {"id":"placket_edge","layer":"outline","mirror":False,"segs":[["M","PE_A"],["L","PE_B"]]},
     {"id":"placket_edge_topstitch","layer":"topstitch","mirror":False,"visibleIf":"placket_type != 'french_front'",
      "offsetOf":{"pathId":"placket_edge","distanceCm":"edge_stitch*2","side":"right","trimTo":["silhouette","neck_seam"]}},
     {"id":"placket_seam","layer":"seam","mirror":False,"visibleIf":"placket_type == 'front_placket'","segs":[["M","PS_A"],["L","PS_B"]]},
     {"id":"placket_seam_topstitch","layer":"topstitch","mirror":False,"visibleIf":"placket_type == 'front_placket'",
      "offsetOf":{"pathId":"placket_seam","distanceCm":"edge_stitch*2","side":"right","trimTo":["silhouette","neck_seam"]}},
     {"id":"placket_fly_stitch","layer":"topstitch","mirror":False,"visibleIf":"placket_type == 'hidden'","segs":[["M","PS_A"],["L","PS_B"]]},
    ]
    poc=[["M","POC_TL"],["L","POC_TR"]]+corner_segs('POC')+[["Z"]]
    pk=path(F,'pocket'); pk['segs']=poc; pk.pop('mirror',None); pk['mirrorIf']="pocket_side == 'both'"
    ph=path(F,'pocket_hem'); ph['segs']=[["M","P(POC_TL)+V(0,pocket_hem_height)"],["L","P(POC_TR)+V(0,pocket_hem_height)"]]
    ph.pop('mirror',None); ph['mirrorIf']="pocket_side == 'both'"; ph['visibleIf']="pocket_enabled == 1 && pocket_type == 'patch'"
    fl=[["M","FL_TL"],["L","FL_TR"]]+corner_segs('FL')+[["Z"]]
    i=[p['id'] for p in Fp].index('pocket_hem')
    Fp[i+1:i+1]=[
     {"id":"pocket_ref","layer":"guide","segs":[["M","POC_TR"]]+corner_segs('POC')+[["L","POC_TL"]]},
     {"id":"pocket_topstitch","layer":"topstitch","visibleIf":"pocket_enabled == 1","mirrorIf":"pocket_side == 'both'",
      "offsetOf":{"pathId":"pocket_ref","distanceCm":"edge_stitch*2","side":"right","trimTo":["pocket"]}},
     {"id":"pocket_flap","layer":"outline","fill":"white","visibleIf":"pocket_enabled == 1 && pocket_type == 'patch_flap'","mirrorIf":"pocket_side == 'both'","segs":fl},
     {"id":"pocket_flap_ref","layer":"guide","segs":[["M","FL_TR"]]+corner_segs('FL')+[["L","FL_TL"]]},
     {"id":"pocket_flap_topstitch","layer":"topstitch","visibleIf":"pocket_enabled == 1 && pocket_type == 'patch_flap'","mirrorIf":"pocket_side == 'both'",
      "offsetOf":{"pathId":"pocket_flap_ref","distanceCm":"edge_stitch*2","side":"right","trimTo":["pocket_flap"]}},
    ]
    cuff_ref={"id":"cuff_ref","layer":"guide","segs":[["M","CUFF_O"]]+CUFF_SEGS[1:-1]+[["L","CUFF_I"]]}
    cuff_ts={"id":"cuff_topstitch","layer":"topstitch","offsetOf":{"pathId":"cuff_ref","distanceCm":"edge_stitch*2","side":"left","trimTo":["silhouette","cuff_seam"]}}
    for lst in (Fp,Bp):
        i=[p['id'] for p in lst].index('cuff_seam'); lst[i+1:i+1]=[copy.deepcopy(cuff_ref),copy.deepcopy(cuff_ts)]
        lst.append({"id":"side_vent_stitch","layer":"topstitch","visibleIf":"side_vent_length > 0","segs":[["M","VT"],["L","VT_IN"],["L","VB_IN"]]})
    Fp.append({"id":"front_dart","layer":"dart","visibleIf":"waist_dart == 'front_back'","segs":dart_segs('FD')})
    Bp.append({"id":"back_dart","layer":"dart","visibleIf":"waist_dart != 'none'","segs":dart_segs('BD')})
    i=[p['id'] for p in Bp].index('sleeve_placket')
    Bp[i+1:i+1]=[{"id":"cuff_opening","layer":"outline","segs":[["M","CUFF_E_T"],["L","CUFF_E_B"]]}]
    for k in (1,2):
        Bp.append({"id":f"cuff_pleat_{k}_arrow","layer":"annotation","visibleIf":f"cuff_pleat_count >= {k}","segs":[["M",f"PA{k}_0"],["L",f"PA{k}_1"],["L",f"PA{k}_H1"]]})
        Bp.append({"id":f"cuff_pleat_{k}_arrow_h","layer":"annotation","visibleIf":f"cuff_pleat_count >= {k}","segs":[["M",f"PA{k}_1"],["L",f"PA{k}_H2"]]})
    Bp.append({"id":"locker_loop","layer":"outline","fill":"white","joinMirror":True,"visibleIf":"locker_loop == 1",
               "segs":[["M","LL_T0"],["L","LL_TR"],["L","LL_BR"],["L","LL_B0"]]})
    Fp.extend(artwork_paths('f')); Bp.extend(artwork_paths('b'))
    cl=F['closures']
    cl[0].update({"id":"cf_buttons","hidden":"placket_type == 'hidden'",
       "buttonhole":{"orientation":"buttonhole_orientation","towardEdge":"ov_s","lengthCm":"bh_len","startOffsetCm":"-bh_inner_cm"}})
    cl[1].update({"id":"band_button","buttonhole":{"orientation":"horizontal","towardEdge":"ov_s","lengthCm":"button_diameter*0.9 + bh_extra_cm","startOffsetCm":"-bh_inner_cm"}})
    cl.extend([
     {"id":"bd_buttons","type":"button","visibleIf":"collar_type == 'button_down'","mirror":True,"items":["P(BD_P)"],"diameterCm":"collar_button_diameter",
      "buttonhole":{"orientation":"along","dir":"norm(COL_PT, BD_REF)","lengthCm":"collar_button_diameter + bh_extra_cm","startOffsetCm":"-(collar_button_diameter + bh_extra_cm)/2"}},
     {"id":"flap_button","type":"button","visibleIf":"pocket_enabled == 1 && pocket_type == 'patch_flap' && pocket_flap_button == 1","mirror":"pocket_side == 'both'",
      "items":["P(FL_BTN)"],"diameterCm":"button_diameter","buttonhole":{"orientation":"vertical","lengthCm":"bh_len","startOffsetCm":"-bh_inner_cm"}},
     {"id":"bartacks_pocket","type":"bartack","mirror":"pocket_side == 'both'","lengthCm":"bartack_length",
      "visibleIf":"has(bartack_points, 'pocket_corners') && pocket_enabled == 1",
      "at":[{"p":"P(POC_TL)","dir":"V(0,1)"},{"p":"P(POC_TR)","dir":"V(0,1)"}]},
     {"id":"bartacks_hidden_placket","type":"bartack","lengthCm":"bartack_length","visibleIf":"has(bartack_points, 'hidden_placket_tacks') && placket_type == 'hidden'",
      "atSeries":{"count":"button_count - 1","first":"front_neck_drop + first_button_from_neck + button_pitch/2","step":"button_pitch","x":"0","dir":"V(1,0)"}},
     {"id":"bartacks_vent_f","type":"bartack","mirror":True,"lengthCm":"bartack_length","visibleIf":"has(bartack_points, 'side_vent_top') && side_vent_length > 0",
      "at":[{"p":"P(VT)","dir":"V(-1,0)"}]},
    ])
    B['closures']=[
     {"id":"cuff_buttons","type":"button","mirror":True,"diameterCm":"button_diameter",
      "items":[{"p":"P(SPLK_B) + V(ux,uy)*(cuff_height*if(cuff_button_count >= 2, 1/3, 0.5)) - V(nx,ny)*button_diameter"},
               {"p":"P(SPLK_B) + V(ux,uy)*(cuff_height*2/3) - V(nx,ny)*button_diameter","visibleIf":"cuff_button_count >= 2"}],
      "buttonhole":{"orientation":"along","dir":"V(-nx,-ny)","lengthCm":"bh_len","startOffsetCm":"-bh_inner_cm"}},
     {"id":"bartacks_sleeve_placket","type":"bartack","mirror":True,"lengthCm":"bartack_length","visibleIf":"has(bartack_points, 'sleeve_placket_top')",
      "at":[{"p":"P(SPLK_T)","dir":"V(nx,ny)"}]},
     {"id":"bartacks_vent_b","type":"bartack","mirror":True,"lengthCm":"bartack_length","visibleIf":"has(bartack_points, 'side_vent_top') && side_vent_length > 0",
      "at":[{"p":"P(VT)","dir":"V(-1,0)"}]},
    ]
    return F,B

def shirt_annotations(d,F,B):
    F['callouts']=[
     {"id":"F01","target":"collar_leaf","visibleIf":"collar_type != 'band'","text":L("{opt:collar_type}, 칼라 끝 상침 {edge_stitch} cm","{opt:collar_type}, edge stitch {edge_stitch} cm"),"star":True},
     {"id":"F06","target":"band_collar_front","visibleIf":"collar_type == 'band'","text":L("밴드 칼라 높이 {stand_height} cm","Band collar {stand_height} cm"),"star":True},
     {"id":"F07","target":"bd_buttons","visibleIf":"collar_type == 'button_down'","text":L("버튼다운 단추 Ø{collar_button_diameter} cm, 칼라 끝에서 {button_down_inset} cm","Button-down Ø{collar_button_diameter} cm, {button_down_inset} cm from point")},
     {"id":"F02","target":"placket_edge","text":L("{opt:placket_type} {placket_width} cm · {opt:overlap}","{opt:placket_type} {placket_width} cm · {opt:overlap}")},
     {"id":"F03","target":"cuff_seam","text":L("커프스 높이 {cuff_height} cm, {opt:cuff_shape}","Cuff height {cuff_height} cm, {opt:cuff_shape}")},
     {"id":"F04","target":"pocket","visibleIf":"pocket_enabled == 1","text":L("{opt:pocket_type} {pocket_width}×{pocket_height} cm, {opt:pocket_corner}","{opt:pocket_type} {pocket_width}×{pocket_height} cm, {opt:pocket_corner}")},
     {"id":"F08","target":"pocket_flap","visibleIf":"pocket_enabled == 1 && pocket_type == 'patch_flap'","text":L("플랩 높이 {pocket_flap_height} cm","Flap {pocket_flap_height} cm")},
     {"id":"F05","target":"front_yoke_seam","visibleIf":"front_yoke_depth > 0","text":L("앞 요크 {front_yoke_depth} cm, 상침 {edge_stitch} cm","Front yoke {front_yoke_depth} cm, edge stitch {edge_stitch} cm")},
     {"id":"F09","target":"front_dart","visibleIf":"waist_dart == 'front_back'","text":L("앞 다트 {dart_length}×{dart_intake} cm","Front dart {dart_length}×{dart_intake} cm")},
     {"id":"F10","target":"artwork_box_f","visibleIf":"artwork_enabled == 1 && artwork_view == 'front'","text":L("아트워크 {artwork_width}×{artwork_height} cm","Artwork {artwork_width}×{artwork_height} cm")},
     {"id":"F11","target":"hem_topstitch","text":L("밑단 {opt:hem_shape}, 상침 {edge_stitch} cm","Hem {opt:hem_shape}, stitch {edge_stitch} cm")},
     {"id":"F12","target":"side_vent_stitch","visibleIf":"side_vent_length > 0","text":L("옆트임 {side_vent_length} cm","Side vent {side_vent_length} cm")},
     {"id":"F13","target":"bartacks_pocket","visibleIf":"has(bartack_points, 'pocket_corners') && pocket_enabled == 1","text":L("바택 {bartack_length} cm (ISO 304)","Bartack {bartack_length} cm (ISO 304)")},
    ]
    B['callouts']=[
     {"id":"B01","target":"yoke_seam","text":L("뒤 요크 CB {yoke_depth} cm","Back yoke {yoke_depth} cm at CB")},
     {"id":"B02","target":"box_pleat","visibleIf":"box_pleat == 1","text":L("박스 주름 {pleat_depth} cm","Box pleat {pleat_depth} cm")},
     {"id":"B03","target":"sleeve_placket","text":L("소매 트임 {sleeve_placket_length} cm","Sleeve placket {sleeve_placket_length} cm")},
     {"id":"B04","target":"cuff_buttons","text":L("커프스 단추 {cuff_button_count}개 Ø{button_diameter} cm","Cuff buttons ×{cuff_button_count} Ø{button_diameter} cm")},
     {"id":"B05","target":"cuff_pleat_1","visibleIf":"cuff_pleat_count >= 1","text":L("소매 턱 {cuff_pleat_count}개, {opt:cuff_pleat_direction}","Sleeve pleats ×{cuff_pleat_count}, {opt:cuff_pleat_direction}")},
     {"id":"B06","target":"locker_loop","visibleIf":"locker_loop == 1","text":L("로커 루프 {locker_loop_length}×{locker_loop_width} cm","Locker loop {locker_loop_length}×{locker_loop_width} cm")},
     {"id":"B07","target":"back_dart","visibleIf":"waist_dart != 'none'","text":L("뒤 다트 {dart_length}×{dart_intake} cm","Back dart {dart_length}×{dart_intake} cm")},
     {"id":"B08","target":"artwork_box_b","visibleIf":"artwork_enabled == 1 && artwork_view == 'back'","text":L("아트워크 {artwork_width}×{artwork_height} cm","Artwork {artwork_width}×{artwork_height} cm")},
     {"id":"B09","target":"back_collar","visibleIf":"collar_type != 'band'","text":L("뒤 칼라 {collar_back_width} cm / 밴드 {stand_height} cm","Collar {collar_back_width} cm / band {stand_height} cm")},
     {"id":"B12","target":"back_band","visibleIf":"collar_type == 'band'","text":L("밴드 칼라 뒤 {stand_height} cm","Band collar back {stand_height} cm")},
     {"id":"B10","target":"spec:DS22","text":L("메인·사이즈·케어 라벨 → 라벨 사양","Main/size/care labels → label spec")},
     {"id":"B11","target":"spec:DS21","visibleIf":"spare_button_count > 0","text":L("여분 단추 {spare_button_count}개 → 디테일 사양","Spare buttons ×{spare_button_count} → detail spec")},
    ]
    d['poms']=[p for p in d['poms'] if p['code']!='N']+[
     {"code":"N","label":L("앞단 폭","Placket width"),"howToMeasure":L("완성 앞단 폭 (겉단 끝~봉제선)","Finished placket, edge to seam"),"measure":{"type":"straight","from":"PE_A","to":"PS_A","axis":"x"},"view":"front"},
     {"code":"U","label":L("칼라 둘레","Collar length"),"howToMeasure":L("칼라를 펴서 밴드 단추 중심에서 단추구멍 끝까지","Collar laid flat, button centre to far end of buttonhole"),"measure":{"type":"param","param":"collar_length"},"view":"front"},
     {"code":"V","label":L("목둘레 봉제선 (참고, 계산값)","Neck seam length (reference)"),"howToMeasure":L("밴드 봉제선 따라 CF~CF 전체","Along band seam, CF to CF"),"measure":{"type":"expr","expr":"2*(len('neck_seam') + len('back_neck_ref'))"},"view":"front"},
     {"code":"W","label":L("뒤 총장 (CB)","CB length"),"howToMeasure":L("CB 목 봉제선에서 밑단까지 수직","CB neck seam straight down to hem"),"measure":{"type":"straight","from":"CBN","to":"HEM_CB","axis":"y"},"view":"back","toleranceCm":1},
     {"code":"X","label":L("플랩 높이","Flap height"),"howToMeasure":L("플랩 봉제선에서 플랩 끝(가장 낮은 점)까지","Flap seam to lowest point"),"measure":{"type":"param","param":"pocket_flap_height"},"view":"front","visibleIf":"pocket_enabled == 1 && pocket_type == 'patch_flap'"},
     {"code":"Y","label":L("옆트임 길이","Side vent length"),"howToMeasure":L("밑단에서 트임 끝(바택)까지 옆선 따라","Along side seam, hem to top of vent"),"measure":{"type":"straight","from":"HEM_S","to":"VT"},"view":"front","visibleIf":"side_vent_length > 0"},
     {"code":"Z","label":L("로커 루프 길이","Locker loop length"),"howToMeasure":L("루프 끝에서 끝까지 중심선 따라 (Kohl's A129)","End to end along centre (Kohl's A129)"),"measure":{"type":"param","param":"locker_loop_length"},"view":"back","visibleIf":"locker_loop == 1"},
    ]
    d['poms'].sort(key=lambda p:p['code'])
    side_x_w="UA.x + (HEM_S.x - UA.x)*(waist_from_hps - UA.y)/(HEM_S.y - UA.y)"
    d['constraints']+= [
     C("C11","abs(collar_length - (2*(len('neck_seam') + len('back_neck_ref')) + button_diameter*0.9 + bh_extra_cm - bh_inner_cm)) <= collar_neck_tol_cm","warning",
       "칼라 둘레가 목둘레 봉제선 길이(+밴드 단추구멍)와 맞지 않습니다","Collar length does not match neck seam (+ band buttonhole)"),
     C("C12","pocket_from_cf > placket_width/2","error","포켓이 앞단과 겹칩니다","Pocket overlaps the placket","pocket_enabled == 1"),
     C("C13","pocket_from_cf + pocket_width < SP.x","warning","포켓이 어깨점 바깥까지 나갑니다","Pocket extends past shoulder point","pocket_enabled == 1"),
     C("C14","pocket_flap_height < pocket_height && pocket_flap_above < pocket_flap_height","error","플랩이 포켓보다 길거나 포켓 입구를 덮지 못합니다","Flap longer than pocket or does not cover mouth","pocket_enabled == 1 && pocket_type == 'patch_flap'"),
     C("C15","button_down_inset < collar_point","error","버튼다운 위치가 칼라 길이보다 깁니다","Button-down inset exceeds collar point","collar_type == 'button_down'"),
     C("C16","cuff_corner_size*2 < min(cuff_height, cuff_width)","error","커프스 모서리가 커프스보다 큽니다","Cuff corner too large","cuff_shape != 'square'"),
     C("C17","cuff_height > cuff_button_count*button_diameter","error","커프스 높이에 단추가 들어가지 않습니다","Cuff too low for buttons"),
     C("C18","side_vent_length < dist(UA, HEM_S)","error","옆트임이 겨드랑점보다 위로 올라갑니다","Side vent goes above underarm","side_vent_length > 0"),
     C("C19",f"FD_T.y > SP.y + 1 && FD_B.y < side_hem_y - 1 && FD_L.x > placket_width/2 + 1 && FD_R.x < {side_x_w} - 1","error",
       "앞 다트 끝이 외곽선·앞단에 1 cm 이내로 붙습니다 (DR-19)","Front dart within 1 cm of outline/placket (DR-19)","waist_dart == 'front_back'"),
     C("C20",f"BD_T.y > yoke_y + 1 && BD_B.y < side_hem_y - 1 && BD_L.x > 0 && BD_R.x < {side_x_w} - 1","error",
       "뒤 다트 끝이 요크·외곽선에 1 cm 이내로 붙습니다 (DR-19)","Back dart within 1 cm of yoke/outline (DR-19)","waist_dart != 'none'"),
     C("C21","artwork_from_hps > 0 && artwork_from_hps + artwork_height < body_length && abs(artwork_from_center) + artwork_width/2 < chest_half/2","warning",
       "아트워크 상자가 몸판 밖으로 나갑니다","Artwork box outside the body","artwork_enabled == 1"),
     C("C22","pocket_flap_above < pocket_from_hps - front_yoke_depth","error","플랩이 앞 요크선 위로 올라갑니다","Flap rises above front yoke seam","pocket_enabled == 1 && pocket_type == 'patch_flap'"),
     C("C25","FD_T.y > poc_bot + 1 || FD_R.x < poc_xl - 1 || FD_L.x > poc_xr + 1","error",
       "앞 다트가 가슴 포켓과 겹칩니다 (렌더 검토에서 발견, DR-19 준용 1 cm)","Front dart overlaps the chest pocket","waist_dart == 'front_back' && pocket_enabled == 1"),
     C("C23","artwork_from_hps >= if(artwork_view == 'front', front_neck_drop, back_neck_drop) + 0","error",
       "아트워크 상자가 목둘레선 위로 올라갑니다","Artwork box above the neckline","artwork_enabled == 1"),
     C("C24","abs(artwork_from_center) - artwork_width/2 >= placket_width/2 + 0.5","warning",
       "앞 아트워크가 앞단(플라켓)과 겹칩니다 (단추·단추구멍 위 자수 불가)","Front artwork overlaps the placket","artwork_enabled == 1 && artwork_view == 'front'"),
    ]

def spec(id,callout,typ,view,params,vis=None,variant=None,pos=None,size=None,count=None,seam=False,bom=False,anchor=None,note=None):
    r={"id":id,"calloutId":callout,"type":typ,"view":view,"params":params,"seamRequired":seam,"bomRequired":bom,"grain":None,"status":"factory_proposal","source":"template_default"}
    for k,v in (("visibleIf",vis),("variant",variant),("position",pos),("size",size),("count",count),("anchor",anchor),("note",note)):
        if v is not None: r[k]=v
    return r
def shirt_specs():
    return [
     spec("DS01","F01","collar","front",["collar_type","collar_point","collar_angle","collar_back_width","edge_stitch"],vis="collar_type != 'band'",variant="collar_type",
          size={"lengthCm":"collar_point","heightCm":"collar_back_width"},seam=True,bom=True),
     spec("DS02","F06","collar_stand","front",["stand_height"],vis="collar_type == 'band'",variant="collar_type",size={"heightCm":"stand_height"},seam=True,bom=True),
     spec("DS03","F07","button","front",["button_down_inset","collar_button_diameter"],vis="collar_type == 'button_down'",variant="'button_down'",
          pos={"ref":"collar_point","dyCm":"button_down_inset"},size={"widthCm":"collar_button_diameter"},count="2",bom=True),
     spec("DS04","F02","placket","front",["placket_type","placket_width","overlap","button_count","button_diameter","buttonhole_orientation","first_button_from_neck","last_button_from_hem"],
          variant="placket_type",size={"widthCm":"placket_width"},count="button_count",seam=True,bom=True),
     spec("DS05","F03","cuff","front",["cuff_shape","cuff_corner_size","cuff_height","cuff_width","cuff_button_count"],variant="cuff_shape",size={"heightCm":"cuff_height","widthCm":"cuff_width"},
          count="cuff_button_count",seam=True,bom=True),
     spec("DS06","F04","pocket","front",["pocket_enabled","pocket_type","pocket_corner","pocket_side","pocket_width","pocket_height","pocket_from_hps","pocket_from_cf","pocket_point_depth","pocket_hem_height"],
          vis="pocket_enabled == 1",variant="pocket_type",pos={"ref":"HPS","dyCm":"pocket_from_hps","dxCm":"pocket_from_cf"},size={"widthCm":"pocket_width","heightCm":"pocket_height"},
          count="if(pocket_side == 'both', 2, 1)",seam=True),
     spec("DS07","F08","pocket_flap","front",["pocket_flap_height","pocket_flap_above","pocket_flap_button"],vis="pocket_enabled == 1 && pocket_type == 'patch_flap'",
          size={"heightCm":"pocket_flap_height"},seam=True,bom=True),
     spec("DS08","F05","yoke","front",["front_yoke_depth"],vis="front_yoke_depth > 0",pos={"ref":"HPS","dyCm":"front_yoke_depth"},seam=True),
     spec("DS09","B01","yoke","back",["yoke_depth"],pos={"ref":"CB","dyCm":"yoke_depth"},seam=True),
     spec("DS10","B02","pleat","back",["box_pleat","pleat_depth"],vis="box_pleat == 1",variant="'box'",size={"depthCm":"pleat_depth"},seam=True),
     spec("DS11","B03","sleeve_placket","back",["sleeve_placket_length"],size={"lengthCm":"sleeve_placket_length"},seam=True),
     spec("DS12","B05","tuck","back",["cuff_pleat_count","cuff_pleat_direction"],vis="cuff_pleat_count >= 1",count="cuff_pleat_count",variant="cuff_pleat_direction",seam=True),
     spec("DS13","B06","loop","back",["locker_loop","locker_loop_length","locker_loop_width"],vis="locker_loop == 1",variant="'locker_loop'",
          size={"lengthCm":"locker_loop_length","widthCm":"locker_loop_width"},seam=True,bom=True),
     spec("DS14","F09","dart","front",["waist_dart","waist_from_hps","dart_length","dart_intake","front_dart_from_cf"],vis="waist_dart == 'front_back'",
          pos={"ref":"CF","dxCm":"front_dart_from_cf","dyCm":"waist_from_hps"},size={"lengthCm":"dart_length","widthCm":"dart_intake"},count="2",seam=True),
     spec("DS15","B07","dart","back",["back_dart_from_cb"],vis="waist_dart != 'none'",pos={"ref":"CB","dxCm":"back_dart_from_cb","dyCm":"waist_from_hps"},
          size={"lengthCm":"dart_length","widthCm":"dart_intake"},count="2",seam=True),
     spec("DS16","F10","artwork","front",["artwork_enabled","artwork_view","artwork_width","artwork_height","artwork_from_hps","artwork_from_center"],vis="artwork_enabled == 1 && artwork_view == 'front'",
          pos={"ref":"HPS","dyCm":"artwork_from_hps","dxCm":"artwork_from_center"},size={"widthCm":"artwork_width","heightCm":"artwork_height"},bom=True,
          note=L("기법·실·색·원본 파일은 F07-05가 이 행을 참조","Technique/thread/colour/file: F07-05 references this row")),
     spec("DS17","B08","artwork","back",[],vis="artwork_enabled == 1 && artwork_view == 'back'",pos={"ref":"HPS","dyCm":"artwork_from_hps","dxCm":"artwork_from_center"},
          size={"widthCm":"artwork_width","heightCm":"artwork_height"},bom=True),
     spec("DS18","F11","hem","front",["hem_shape","hem_curve_rise","back_length_extra"],variant="hem_shape",seam=True),
     spec("DS19","F12","vent","front",["side_vent_length"],vis="side_vent_length > 0",size={"lengthCm":"side_vent_length"},seam=True),
     spec("DS20","F13","bartack","front",["bartack_points","bartack_length"],vis="count(bartack_points) > 0",variant="bartack_points",size={"lengthCm":"bartack_length"},seam=True,
          note=L("ISO 4915 #304 지그재그 본봉","ISO 4915 #304 zig-zag lockstitch")),
     spec("DS21","B11","spare_button","back",["spare_button_count"],vis="spare_button_count > 0",count="spare_button_count",bom=True,anchor="P(HEM_S)+V(-4,-6)",
          note=L("부착 위치를 글로 기록 (예: 앞단 안쪽 밑단 위)","Write attach position (e.g. inside placket above hem)")),
     spec("DS22","B10","label","back",[],variant="'main'",pos={"ref":"CB","dyCm":"0"},bom=True,anchor="P(CBN)+V(0,2)",
          note=L("종류별 위치·부착법은 F09-01 label.labels 배열","Per-kind position/attachment in F09-01 label.labels")),
     spec("DS23","B09","collar","back",[],vis="collar_type != 'band'",seam=True),
     spec("DS24","B12","collar_stand","back",[],vis="collar_type == 'band'",seam=True),
     spec("DS25","B04","button","back",[],count="cuff_button_count*2",bom=True),
    ]
def shirt_details():
    return [
     {"id":"D01","label":L("칼라·밴드·단추","Collar, band, buttons"),"sourceView":"front","scale":2,"marker":"rect","required":True,
      "crop":{"kind":"paths","pathIds":["collar_leaf","band_collar_front","stand_end","neck_seam"],"closureIds":["band_button","bd_buttons"],"marginCm":"1","includeCenter":True},
      "realValueParams":["edge_stitch","stand_height","collar_point","button_diameter"]},
     {"id":"D02","label":L("앞단·단추·단추구멍 (1피치)","Placket, button, buttonhole (1 pitch)"),"sourceView":"front","scale":2,"marker":"rect","required":True,
      "crop":{"kind":"rect","x0":"-placket_width*1.5 - 1","y0":"front_neck_drop + first_button_from_neck - button_diameter*2","x1":"placket_width*1.5 + 1","y1":"front_neck_drop + first_button_from_neck + button_pitch + button_diameter*2"},
      "realValueParams":["placket_width","edge_stitch","button_diameter"]},
     {"id":"D03","label":L("가슴 포켓","Chest pocket"),"sourceView":"front","scale":2,"marker":"rect","required":True,"visibleIf":"pocket_enabled == 1",
      "crop":{"kind":"paths","pathIds":["pocket","pocket_flap"],"closureIds":["flap_button","bartacks_pocket"],"marginCm":"1"},
      "realValueParams":["pocket_width","pocket_height","pocket_hem_height","edge_stitch"]},
     {"id":"D04","label":L("커프스·소매 턱·단추","Cuff, pleats, buttons"),"sourceView":"back","scale":2,"marker":"rect","required":True,
      "crop":{"kind":"paths","pathIds":["cuff_ref","cuff_seam","cuff_pleat_1","cuff_pleat_2"],"closureIds":["cuff_buttons"],"marginCm":"1"},
      "realValueParams":["cuff_height","cuff_width","button_diameter","edge_stitch"]},
     {"id":"D05","label":L("소매 트임","Sleeve placket"),"sourceView":"back","scale":2,"marker":"rect","required":True,
      "crop":{"kind":"paths","pathIds":["sleeve_placket","cuff_opening"],"closureIds":["bartacks_sleeve_placket"],"marginCm":"1.5"},
      "realValueParams":["sleeve_placket_length","edge_stitch"]},
     {"id":"D06","label":L("뒤 요크 CB·박스 주름·루프","Back yoke CB, box pleat, loop"),"sourceView":"back","scale":2,"marker":"rect","required":False,"visibleIf":"box_pleat == 1 || locker_loop == 1",
      "crop":{"kind":"rect","x0":"-max(pleat_depth, locker_loop_width) - 3","y0":"yoke_y - 3","x1":"max(pleat_depth, locker_loop_width) + 3","y1":"yoke_y + max(6, locker_loop_length) + 2"},
      "realValueParams":["pleat_depth","edge_stitch"]},
     {"id":"D07","label":L("뒤 칼라·밴드","Back collar & band"),"sourceView":"back","scale":2,"marker":"rect","required":True,
      "crop":{"kind":"paths","pathIds":["back_collar","back_band"],"marginCm":"1","includeCenter":True,"half":"both"},
      "realValueParams":["collar_back_width","stand_height","edge_stitch"]},
    ]

def build_shirt():
    d=json.load(open(os.path.join(H,'base/shirt_basic_v1.1.0.json')))
    d['version']="1.2.0"
    d['settings']=dict(SETTINGS_COMMON, collar_neck_tol_cm=1.0)
    d['settings']['_note_collar']={"ko":"[설정값][확인 필요] collar_neck_tol_cm: 칼라 둘레와 (목둘레 봉제선 + 밴드 단추구멍 − 0.2) 차이 경고 기준"}
    shirt_params(d); shirt_geometry(d); F,B=shirt_views(d); shirt_annotations(d,F,B)
    d['detailSpecs']=shirt_specs(); d['details']=shirt_details()
    return d

# ============================ T-SHIRT ============================
def build_tee():
    d=json.load(open(os.path.join(H,'base/tshirt_basic_v1.1.0.json')))
    d['version']="1.2.0"; d['settings']=dict(SETTINGS_COMMON)
    prm=d['params']
    insert_after(prm,'neck_rib',[
     P('neck_trim_type','choice',"넥 단처리","Neck finish",'neck',0,'rib',options=[
        O('rib',"립 (넥밴드)","Rib neckband"),O('binding',"바인딩 (바이어스)","Binding (bias)"),O('self_fabric_facing',"안단 처리 (겉 상침 1줄)","Self-fabric facing (1 row topstitch)")],
        b=basis('template_existing',"v1.1.0 형상 = 립")),
     P('back_neck_tape','toggle',"뒷목 테이프 (어깨~어깨)","Back neck tape (shoulder to shoulder)",'neck',0,False,b=basis('template_existing',"v1.1.0 = 없음")),
     P('back_neck_tape_width','length',"뒷목 테이프 폭","Back neck tape width",'neck',0,1.0,unit='cm',min=0,step=0.05,vis="back_neck_tape == 1",
       b=basis('sourced',"3/8 in(약 1 cm) 테이프가 일반적",SRC['tape'])),
    ])
    PK={p['key']:p for p in prm}
    PK['neck_rib']['label']=L("넥 립·바인딩·안단 폭","Neck rib / binding / facing width")
    PK['armhole_straight']['minExpr']="arm_dx + 1"
    prm.extend(artwork_params(18,0,25,30,"도식 시작값 [확인 필요] (앞판 중앙 프린트 예시: 기본 앞목 8 + 립 2 아래 여유 약 8 cm, 렌더 검토로 정함)"))
    renorder(d)
    d['derived'].update({"art_cx_f":"artwork_from_center","art_cx_b":"-artwork_from_center"})
    d['points'].update(artwork_points())
    F=view(d,'front'); B=view(d,'back'); Fp=F['paths']; Bp=B['paths']
    path(F,'front_rib_seam')['visibleIf']="neck_trim_type != 'self_fabric_facing'"
    path(B,'back_rib_seam')['visibleIf']="neck_trim_type != 'self_fabric_facing'"
    path(F,'back_rib_inside')['visibleIf']="neck_trim_type != 'self_fabric_facing'"
    path(F,'back_rib_inside')['offsetOf'].update({"trimTo":["silhouette"],"trimMode":"fromStart"})   # seen through the neck opening only
    for lst,ref,anchor,s in ((Fp,'front_neck_ref','front_rib_seam','f'),(Bp,'back_neck_ref','back_rib_seam','b')):
        i=[p['id'] for p in lst].index(anchor)
        lst[i+1:i+1]=[
         {"id":f"neck_bind_stitch_1_{s}","layer":"topstitch","visibleIf":"neck_trim_type == 'binding'","offsetOf":{"pathId":ref,"distanceCm":"neck_rib/2 - coverstitch_gauge/2","side":"right"}},
         {"id":f"neck_bind_stitch_2_{s}","layer":"topstitch","visibleIf":"neck_trim_type == 'binding'","offsetOf":{"pathId":ref,"distanceCm":"neck_rib/2 + coverstitch_gauge/2","side":"right"}},
         {"id":f"neck_facing_stitch_{s}","layer":"topstitch","visibleIf":"neck_trim_type == 'self_fabric_facing'","offsetOf":{"pathId":ref,"distanceCm":"neck_rib","side":"right"}},
        ]
    i=[p['id'] for p in Fp].index('back_rib_inside')
    Fp[i+1:i+1]=[{"id":"back_neck_tape","layer":"topstitch","visibleIf":"back_neck_tape == 1",
                  "offsetOf":{"pathId":"back_neck_inside","distanceCm":"neck_rib + back_neck_tape_width","side":"right","trimTo":["silhouette"],"trimMode":"fromStart"}}]
    Fp.extend(artwork_paths('f')); Bp.extend(artwork_paths('b'))
    F['callouts']=[
     {"id":"F01","target":"front_rib_seam","visibleIf":"neck_trim_type != 'self_fabric_facing'","text":L("{opt:neck_trim_type} {neck_rib} cm","{opt:neck_trim_type} {neck_rib} cm"),"star":True},
     {"id":"F06","target":"neck_facing_stitch_f","visibleIf":"neck_trim_type == 'self_fabric_facing'","text":L("안단 처리, 상침 {neck_rib} cm","Facing, topstitch {neck_rib} cm"),"star":True},
     {"id":"F02","target":"hem_stitch_1","text":L("밑단 {hem_height} cm, 커버스티치 {coverstitch_gauge} cm","Hem {hem_height} cm, coverstitch {coverstitch_gauge} cm")},
     {"id":"F03","target":"sleeve_stitch_1","text":L("소매단 {sleeve_hem_height} cm","Sleeve hem {sleeve_hem_height} cm")},
     {"id":"F04","target":"back_neck_tape","visibleIf":"back_neck_tape == 1","text":L("뒷목 테이프 {back_neck_tape_width} cm","Back neck tape {back_neck_tape_width} cm")},
     {"id":"F05","target":"artwork_box_f","visibleIf":"artwork_enabled == 1 && artwork_view == 'front'","text":L("아트워크 {artwork_width}×{artwork_height} cm","Artwork {artwork_width}×{artwork_height} cm")},
    ]
    B['callouts']=[
     {"id":"B01","target":"back_rib_seam","visibleIf":"neck_trim_type != 'self_fabric_facing'","text":L("뒷목 {opt:neck_trim_type} {neck_rib} cm","Back neck {opt:neck_trim_type} {neck_rib} cm")},
     {"id":"B04","target":"neck_facing_stitch_b","visibleIf":"neck_trim_type == 'self_fabric_facing'","text":L("뒷목 안단 상침 {neck_rib} cm","Back neck facing {neck_rib} cm")},
     {"id":"B02","target":"artwork_box_b","visibleIf":"artwork_enabled == 1 && artwork_view == 'back'","text":L("아트워크 {artwork_width}×{artwork_height} cm","Artwork {artwork_width}×{artwork_height} cm")},
     {"id":"B03","target":"spec:DS08","text":L("라벨 → 라벨 사양","Labels → label spec")},
    ]
    d['constraints']+=[
     C("C7","neck_rib > coverstitch_gauge","error","바인딩 폭이 커버스티치 간격보다 좁습니다","Binding narrower than coverstitch gauge","neck_trim_type == 'binding'"),
     C("C8","artwork_from_hps > 0 && artwork_from_hps + artwork_height < body_length - hem_height && abs(artwork_from_center) + artwork_width/2 < chest_half/2","warning",
       "아트워크 상자가 몸판 밖으로 나갑니다","Artwork box outside the body","artwork_enabled == 1"),
     C("C9","neck_rib + back_neck_tape_width < front_neck_drop - back_neck_drop","warning","뒷목 테이프가 앞목 아래로 내려옵니다","Back neck tape shows below front neck","back_neck_tape == 1"),
     C("C10","artwork_from_hps >= if(artwork_view == 'front', front_neck_drop, back_neck_drop) + neck_rib","error",
       "아트워크 상자가 목둘레 트림과 겹칩니다 (렌더 검토에서 발견)","Artwork box overlaps the neck trim","artwork_enabled == 1"),
    ]
    d['detailSpecs']=[
     spec("DS01","F01","neck_trim","front",["neck_trim_type","neck_rib","coverstitch_gauge"],vis="neck_trim_type != 'self_fabric_facing'",variant="neck_trim_type",size={"widthCm":"neck_rib"},seam=True,bom=True),
     spec("DS02","F06","neck_trim","front",[],vis="neck_trim_type == 'self_fabric_facing'",variant="neck_trim_type",size={"widthCm":"neck_rib"},seam=True),
     spec("DS03","F02","hem","front",["hem_height"],size={"heightCm":"hem_height"},seam=True),
     spec("DS04","F03","sleeve","front",["sleeve_hem_height"],size={"heightCm":"sleeve_hem_height"},seam=True),
     spec("DS05","F04","neck_trim","front",["back_neck_tape","back_neck_tape_width"],vis="back_neck_tape == 1",variant="'back_neck_tape'",size={"widthCm":"back_neck_tape_width"},seam=True,bom=True),
     spec("DS06","F05","artwork","front",["artwork_enabled","artwork_view","artwork_width","artwork_height","artwork_from_hps","artwork_from_center"],vis="artwork_enabled == 1 && artwork_view == 'front'",
          pos={"ref":"HPS","dyCm":"artwork_from_hps","dxCm":"artwork_from_center"},size={"widthCm":"artwork_width","heightCm":"artwork_height"},bom=True),
     spec("DS07","B02","artwork","back",[],vis="artwork_enabled == 1 && artwork_view == 'back'",pos={"ref":"HPS","dyCm":"artwork_from_hps","dxCm":"artwork_from_center"},
          size={"widthCm":"artwork_width","heightCm":"artwork_height"},bom=True),
     spec("DS08","B03","label","back",[],variant="'main'",pos={"ref":"CB","dyCm":"0"},bom=True,anchor="P(CBN)+V(0,2)"),
     spec("DS09","B01","neck_trim","back",[],vis="neck_trim_type != 'self_fabric_facing'",seam=True),
     spec("DS10","B04","neck_trim","back",[],vis="neck_trim_type == 'self_fabric_facing'",seam=True),
    ]
    d['details']=[
     {"id":"D01","label":L("넥 단처리 (앞·뒤목)","Neck finish"),"sourceView":"front","scale":2,"marker":"rect","required":True,
      "crop":{"kind":"paths","pathIds":["front_neck_ref","back_neck_inside"],"marginCm":"neck_rib + 1.5","includeCenter":True},"realValueParams":["neck_rib","coverstitch_gauge"]},
     {"id":"D02","label":L("소매단 커버스티치","Sleeve hem coverstitch"),"sourceView":"front","scale":2,"marker":"rect","required":True,
      "crop":{"kind":"paths","pathIds":["sleeve_hem_ref"],"marginCm":"sleeve_hem_height + 1.5"},"realValueParams":["sleeve_hem_height","coverstitch_gauge"]},
     {"id":"D03","label":L("밑단 커버스티치 (CF에서 12 cm 구간)","Hem coverstitch (12 cm from CF)"),"sourceView":"front","scale":2,"marker":"rect","required":True,
      "crop":{"kind":"rect","x0":"-1","x1":"12","y0":"body_length - hem_height - 1.5","y1":"body_length + 1"},"realValueParams":["hem_height","coverstitch_gauge"]},
     {"id":"D04","label":L("아트워크 위치","Artwork placement"),"sourceView":"front","scale":5,"marker":"rect","required":False,"visibleIf":"artwork_enabled == 1 && artwork_view == 'front'",
      "crop":{"kind":"paths","pathIds":["artwork_box_f","artwork_dim_v_f"],"marginCm":"2","includeCenter":True,"half":"both"},"realValueParams":["artwork_width","artwork_height","artwork_from_hps"]},
    ]
    return d

# ---- soft ranges from _v2/pom_defaults_women_v1.md (S7 musinsa women M/66, P5~P95; warning only, never blocks) ----
WOMEN_MD="_v2/pom_defaults_women_v1.md"
SOFT={'shirt_basic_v21.json':{'body_length':(59.0,79.5,'SH-A n=51'),'chest_half':(47.0,68.5,'SH-B n=51'),'hem_half':(50.0,63.5,'SH-C n=23'),
                              'shoulder_width':(39.0,54.5,'SH-D n=50'),'sleeve_length':(54.7,64.0,'SH-F n=51'),'cuff_width':(11.0,19.5,'SH-G n=18 [확인 필요: 소매부리단면=커프스 폭 간주]')},
      'tshirt_basic_v21.json':{'body_length':(49.5,70.5,'TS-A n=53'),'chest_half':(37.5,56.0,'TS-B n=53'),'hem_half':(37.0,54.0,'TS-C n=15'),
                              'shoulder_width':(35.3,50.0,'TS-E n=53'),'sleeve_length':(12.2,26.0,'TS-G n=53'),'sleeve_opening_half':(15.25,19.0,'TS-H n=14')}}
# Arbe decision 2026-10-28 16:05 KST: tee defaults outside softRange -> research median (pom_defaults_women_v1.csv only)
TEE_MEDIAN={'body_length':(72,58.5,"TS-A 총장 리서치 중앙값 58.5 (무신사 여성 M/66 반소매 n=53)"),
            'hem_half':(56,48.5,"TS-C 밑단 단면 리서치 중앙값 48.5 — 표본 n=15로 적음, 재확인 권장"),
            'chest_half':(56,44.0,"TS-B 가슴 단면 리서치 중앙값 44.0 (n=53). 정핏 기준. 2×44 − 인체 가슴 88 = 여유 0 cm (S6 Close Fitting) — 니트(신축) 원단이라 여유 0 허용, 우븐 여유 규칙 적용 안 함"),
            'shoulder_width':(50,38.6,"TS-E 어깨너비 리서치 중앙값 38.6 (n=53). 이전 50은 P95(드롭숄더) 값"),
            'sleeve_length':(22,18.3,"TS-G 소매 길이 리서치 중앙값 18.3 (n=53)"),
            'sleeve_opening_half':(19,16.0,"TS-H 소매부리 단면 리서치 중앙값 16.0 (n=14)")}
# ★-3 (2026-10-28 KST): real-tee fit analysis, women M/66, chest flat 41~47 only, oversize names excluded.
# samples: _v2/research/tee_fit_sources.csv ; stats: _v2_1_details/research/tee_fit_stats.json (median, P10~P90)
FIT3_SRC="_v2/research/tee_fit_sources.csv"
TEE_FIT3={'hem_half':(48.5,42.0,38.1,45.7,62,"밑단 단면 중앙값 42.0 (n=62: SSF 사이즈표 37 + 무신사 실측 25). 밑단/가슴 비 중앙 0.97 (P10~P90 0.91~1.03) → 정핏 기본은 가슴보다 약간 좁음, A라인 해소. SSF 밑단둘레는 ÷2 환산","sourced"),
          'neck_width':(19,18.9,18.8,25.8,14,"목너비 기본 크루넥 중앙값 18.9 (n=5), 넥라인 전체 n=14 중앙 20.4·P10~P90 18.8~25.8 (범위는 전체 표본). [확인 필요] 표본 n<20, 2개 브랜드(에잇세컨즈·빈폴레이디스), 사이즈표에 봉제선 기준인지 립 안쪽 기준인지 표기 없음 — 템플릿 HPS는 봉제선 기준","sourced_low_n"),
          'armhole_straight':(24,19.8,18.3,21.0,25,"암홀 직선(SP→겨드랑점) 중앙값 19.8 (무신사 실측 '암홀' n=25, S7 정의 = SP→진동 밑점 직선 = 템플릿 POM F 정의와 같아 변환 없음). SSF '암홀길이' n=5(중앙 19.0)는 직선/곡선 표기가 없어 통계에서 뺌. 무신사 스탠다드 우먼 17/25로 브랜드 편중 [확인 필요]","sourced"),
          'bicep_width':(22,16.4,15.1,17.4,33,"소매통 단면 중앙값 16.4 (SSF 사이즈표 '소매통너비' n=33). 소매통/가슴 비 중앙 0.37 (0.35~0.39). [확인 필요] 사이즈표에 측정 위치(겨드랑점 바로 아래 / 2.5 cm 아래) 표기 없음, 2개 브랜드뿐","sourced")}
def apply_fit3(d):
    for p in d['params']:
        if p['key'] in TEE_FIT3:
            old,new,lo,hi,n,why,stt=TEE_FIT3[p['key']]; assert p['default']==old,(p['key'],p['default'])
            p['default']=new
            p['basis']={"status":stt,"note":{"ko":f"{why}. 이전 기본값 {old} → {new} (★-3 실측 표본 분석, 2026-10-28)"},"url":FIT3_SRC}
            p['softRange']={"min":lo,"max":hi,"severity":"warning","source":f"{FIT3_SRC} n={n} (P10~P90, 여성 M/66, 가슴 단면 41~47)"}
            p['rangeStatus']='sourced'
    d['constraints'].append({"id":"C11","expr":"bicep_width <= armhole_straight","severity":"warning",
        "message":{"ko":"소매통이 진동 직선보다 넓습니다 (소매통은 진동선 길이를 넘을 수 없음)","en":"Bicep wider than armhole straight"},
        "basis":{"ko":"원리: 소매통은 진동 봉제선(SP→겨드랑점)에 걸친 소매 폭이라 그 직선 길이보다 클 수 없음. 표본 소매통/암홀 비 0.81~0.90 (n=3, ★-3)"}})
    return d
def apply_soft(name,d):
    if name=='tshirt_basic_v21.json':
        for p in d['params']:
            if p['key'] in TEE_MEDIAN:
                old,new,why=TEE_MEDIAN[p['key']]; assert p['default']==old,(p['key'],p['default'])
                p['default']=new
                p['basis']={"status":"sourced","note":{"ko":f"{why}. 이전 기본값 {old} → 시장 중앙값으로 교체 (정핏 기본, Arbe 결정 2026-10-28)"},
                            "url":"_v2/pom_defaults_women_v1.csv"}
    for p in d['params']:
        r=SOFT[name].get(p['key'])
        if r:
            p['softRange']={"min":r[0],"max":r[1],"severity":"warning","source":f"{WOMEN_MD} {r[2]} (S7 P5~P95, 여성 M/66)"}
            p['rangeStatus']='sourced'
    if name=='tshirt_basic_v21.json': d=apply_fit3(d)
    return d

if __name__=='__main__':
    for name,fn in (('shirt_basic_v21.json',build_shirt),('tshirt_basic_v21.json',build_tee)):
        d=apply_soft(name,fn()); json.dump(d,open(os.path.join(H,name),'w'),ensure_ascii=False,indent=1)
        print(name,'params',len(d['params']),'points',len(d['points']),'paths',sum(len(v['paths']) for v in d['views']),'poms',len(d['poms']),
              'callouts',sum(len(v.get('callouts',[])) for v in d['views']),'specs',len(d['detailSpecs']),'details',len(d['details']))
