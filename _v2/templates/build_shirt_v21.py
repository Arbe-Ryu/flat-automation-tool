"""v2.1 (2026-10-28): shirt template rework. Run from _v2/templates. Source of truth = shirt_basic.json output.
Reference values (example M size) from Techpackz 'Classic Oxford Shirt' tech pack, ATDC men's shirt spec (Scribd),
Orvis Methods of Measuring, Cesario Codex. See _review/CHANGELOG_20261028.md."""
import json
import os
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../_backup_20261028/_v2/templates/shirt_basic.json')  # v2.0 base (unchanged backup)
d=json.load(open(SRC))
P={p['key']:p for p in d['params']}
def setp(key,**kw): P[key].update(kw)
def addp(after,obj):
    keys=[p['key'] for p in d['params']]; d['params'].insert(keys.index(after)+1,obj); P[obj['key']]=obj
L=lambda ko,en:{"ko":ko,"en":en}
# --- defaults aligned to Techpackz Classic Oxford Shirt size M (example values) ---
setp('body_length',default=76); setp('chest_half',default=56); setp('hem_half',default=54)
setp('shoulder_width',default=47); setp('sleeve_length',default=64); setp('cuff_width',default=12)
setp('cuff_height',default=6.5); setp('neck_width',default=17); setp('front_neck_drop',default=8)
setp('back_neck_drop',default=1.5); setp('collar_point',default=7.5); setp('pocket_width',default=12)
setp('pocket_height',default=13.5)
# armhole: vertical depth -> straight SP-UA (Techpackz J "Armhole straight", 24 cm @M)
i=[p['key'] for p in d['params']].index('armhole_depth')
d['params'][i]={"key":"armhole_straight","kind":"length","label":L("진동 직선 (어깨점-겨드랑점)","Armhole straight (SP to underarm)"),
 "unit":"cm","default":24,"min":15,"max":40,"step":0.1,"group":"shoulder","order":3,"pomCode":"E","required":True}
P.pop('armhole_depth'); P['armhole_straight']=d['params'][i]
# sleeve angle: drawing only; engine raises it to the no-reverse-taper minimum
setp('sleeve_angle',default=45,min=20,max=80,label=L("소매 각도 (도식 표현용, 최소값 자동)","Sleeve angle (drawing only, auto minimum)"))
addp('cuff_width',{"key":"bicep_width","kind":"length","label":L("소매통 (겨드랑 2.5 cm 아래 단면)","Bicep width (2.5 cm below underarm)"),
 "unit":"cm","default":21,"min":12,"max":35,"step":0.1,"group":"sleeve","order":3,"pomCode":"R","required":True})
addp('sleeve_placket_length',{"key":"cuff_pleat_count","kind":"count","label":L("커프스 턱 수","Cuff pleats"),"unit":"ea",
 "default":2,"min":0,"max":2,"step":1,"group":"sleeve","order":7,"required":True})
# collar: ATDC spec collar height @CB 1 3/4" (4.4 cm), band @CB 1 1/8" (2.9 cm)
setp('stand_height',default=2.9); setp('collar_back_width',default=4.4,min=2.5,
 label=L("뒤 칼라 높이 (CB, 접힘선~칼라 끝)","Collar height at CB (fold to edge)"),pomCode="T")
# yoke: measured from CB neck seam (Orvis #37, Techpackz O, White Cotton Y1); ATDC 3 1/2" = 8.9 cm, Cesario standard 3.5"
setp('yoke_depth',default=8.9,min=4,max=16,label=L("뒤 요크 깊이 (CB 목 봉제선에서)","Back yoke depth (from CB neck seam)"))
addp('yoke_depth',{"key":"front_yoke_depth","kind":"length","label":L("앞 요크 깊이 (HPS에서, 어깨 앞으로 넘어온 폭)","Front yoke depth (from HPS)"),
 "unit":"cm","default":3.2,"min":0,"max":8,"step":0.1,"group":"back","order":2,"pomCode":"S","required":True})
setp('box_pleat',order=3); setp('pleat_depth',order=4)
# buttonhole orientation now drives closure (DR-01)
for i,p in enumerate(d['params']):
    if p['group'] in ('sleeve','back'): pass
# --- derived ---
D=d['derived']
D.pop('a',None)
D.update({
 "arm_dx":"chest_half/2 - shoulder_width/2",
 "arm_dy":"sqrt(max(armhole_straight*armhole_straight - arm_dx*arm_dx, 1))",
 "arm_len":"sqrt(arm_dx*arm_dx + arm_dy*arm_dy)",
 "arm_theta":"atan2(arm_dx, arm_dy)",
 "cuff_ratio":"min(cuff_width/arm_len, 0.99)",
 "a_min":"arm_theta + atan2(cuff_ratio, sqrt(1 - cuff_ratio*cuff_ratio))",
 "a":"max(sleeve_angle, a_min)",
 "back_top_y":"back_neck_drop - stand_height",
 "yoke_y":"back_neck_drop + yoke_depth",
})
# keep evaluation order: arm_* before a, a before ux..
order=["arm_dx","arm_dy","arm_len","arm_theta","cuff_ratio","a_min","a","ux","uy","nx","ny","sleeve_body","side_hem_y","arm_scoop","stand_top_y","back_top_y","yoke_y","button_pitch"]
d['derived']={k:D[k] for k in order}
# --- points ---
Pt=d['points']
Pt['UA']={"x":"chest_half/2","y":"shoulder_drop + arm_dy"}
Pt['TOP_C']={"x":"0","y":"back_top_y"}
Pt['YOKE_C']={"x":"0","y":"yoke_y"}
Pt['YOKE_S']={"x":"xAtY('armhole_seam', yoke_y)","y":"yoke_y"}
Pt['PLT_T']={"x":"pleat_depth","y":"yoke_y"}
Pt['PLT_B']={"x":"pleat_depth","y":"yoke_y + 6"}
Pt['BCOL_BOT_C']={"x":"0","y":"back_top_y + collar_back_width"}
Pt['BCOL_BOT_S']={"x":"HPS.x + 1.6","y":"SP.y*1.6/(SP.x - HPS.x)"}
Pt['BCOL_TOP']={"x":"HPS.x + 0.8","y":"-stand_height"}
Pt['FY_N']={"x":"xAtY('neck_seam', front_yoke_depth)","y":"front_yoke_depth"}
Pt['FY_A']={"x":"xAtY('armhole_seam', SP.y + front_yoke_depth)","y":"SP.y + front_yoke_depth"}
for k,f in (('CP1',0.55),('CP2',0.65)):
    Pt['CPL_'+k+'_B']={"x":f"CUFF_O.x + (CUFF_I.x-CUFF_O.x)*{f}","y":f"CUFF_O.y + (CUFF_I.y-CUFF_O.y)*{f}"}
    Pt['CPL_'+k+'_T']={"x":f"CPL_{k}_B.x - ux*3","y":f"CPL_{k}_B.y - uy*3"}
# --- paths ---
F,B=d['views'][0]['paths'],d['views'][1]['paths']
fid=[p['id'] for p in F]
F.insert(fid.index('neck_seam')+1,{"id":"front_yoke_seam","layer":"seam","segs":[["M","FY_N"],["L","FY_A"]],"visibleIf":"front_yoke_depth > 0"})
fid=[p['id'] for p in F]
F.insert(fid.index('front_yoke_seam')+1,{"id":"front_yoke_topstitch","layer":"topstitch","visibleIf":"front_yoke_depth > 0",
 "offsetOf":{"pathId":"front_yoke_seam","distanceCm":"edge_stitch*2","side":"right","trimTo":["silhouette","armhole_seam","neck_seam"]}})
for p in B:
    if p['id']=='back_collar':
        p['segs']=[["M","BCOL_BOT_C"],["C","P(BCOL_BOT_C)+V(HPS.x*0.6,0)","P(BCOL_BOT_S)+V(-1.5,0.6)","BCOL_BOT_S"],["L","BCOL_TOP"],
                   ["C","P(BCOL_TOP)+V(-1.2,0)","P(TOP_C)+V(HPS.x*0.6,0)","TOP_C"]]
    if p['id']=='back_collar_ref':
        p['segs']=[["M","BCOL_BOT_C"],["C","P(BCOL_BOT_C)+V(HPS.x*0.6,0)","P(BCOL_BOT_S)+V(-1.5,0.6)","BCOL_BOT_S"]]
bid=[p['id'] for p in B]
B.insert(bid.index('sleeve_placket')+1,{"id":"cuff_pleat_1","layer":"pleat","visibleIf":"cuff_pleat_count >= 1","segs":[["M","CPL_CP1_B"],["L","CPL_CP1_T"]]})
B.insert(bid.index('sleeve_placket')+2,{"id":"cuff_pleat_2","layer":"pleat","visibleIf":"cuff_pleat_count >= 2","segs":[["M","CPL_CP2_B"],["L","CPL_CP2_T"]]})
# closure: buttonhole orientation is an expression (string), side follows overlap rule (DR-10)
d['views'][0]['closures'][0]['buttonhole']={"orientation":"buttonhole_orientation","side":"right"}
# v2.1b: cuff button (back view, both sleeves). Midway between cuff outer edge and placket opening (SPLK at 0.35), mid cuff height.
Pt['CUFF_BTN']={"x":"CUFF_O.x + (CUFF_I.x-CUFF_O.x)*0.175 + ux*cuff_height/2","y":"CUFF_O.y + (CUFF_I.y-CUFF_O.y)*0.175 + uy*cuff_height/2"}
bk=[v for v in d['views'] if v['view']=='back'][0]
bk['closures']=[{"type":"button","at":"CUFF_BTN","mirror":True,"diameterCm":"button_diameter*0.9","buttonhole":{"orientation":"horizontal","side":"right"}}]
# v2.1b: callout F03 pointed at a non-existent path id 'cuff' and old value 6 cm -> path 'cuff_seam', default 6.5 cm
for c in d['views'][0].get('callouts',[]):
    if c['id']=='F03': c['target']='cuff_seam'; c['text']=L('커프스 높이 6.5 cm','Cuff height 6.5 cm')
# --- POMs: every pomCode has a measure (spec 13-2 PomDef). tolerances = Techpackz example (config table overrides) ---
def pom(code,ko,en,hko,hen,measure,view='front',tol=None):
    r={"code":code,"label":L(ko,en),"howToMeasure":L(hko,hen),"measure":measure,"view":view}
    if tol is not None: r["toleranceCm"]=tol
    return r
S=lambda a,b,ax=None: dict({"type":"straight","from":a,"to":b},**({"axis":ax} if ax else {}))
d['poms']=[
 pom("A","총장 (HPS에서)","Body length from HPS","HPS에서 밑단까지 수직","From HPS straight down to hem",{"type":"param","param":"body_length"},tol=1),
 pom("B","가슴 단면","Chest width","겨드랑점 높이에서 좌우 끝까지","Across at underarm, edge to edge",S("UA","UA'","x"),tol=1),
 pom("C","밑단 단면","Hem width","옆선 밑단 끝에서 끝까지","Across the hem at the side seams",S("HEM_S","HEM_S'","x"),tol=1),
 pom("D","어깨너비","Shoulder width","어깨점에서 어깨점까지","Shoulder point to shoulder point",S("SP","SP'","x"),view='back',tol=1),
 pom("E","진동 직선","Armhole straight","어깨점에서 겨드랑점까지 직선","Shoulder point to underarm, straight",S("SP","UA"),tol=0.5),
 pom("F","소매 길이","Sleeve length","어깨점에서 커프스 끝까지 (커프스 포함)","Shoulder point to cuff edge, cuff included",S("SP","CUFF_O2"),tol=1),
 pom("G","커프스 폭","Cuff width","커프스를 채우고 끝에서 끝까지","Buttoned, edge to edge",S("CUFF_O2","CUFF_I2"),tol=0.5),
 pom("H","커프스 높이","Cuff height","완성 커프스 높이","Finished cuff height",S("CUFF_O","CUFF_O2"),tol=0.3),
 pom("I","목너비","Neck width","HPS에서 HPS까지","HPS to HPS",S("HPS","HPS'","x"),tol=0.5),
 pom("J","앞목 깊이","Front neck drop","HPS 선에서 CF 밴드 봉제선까지","HPS line to CF band seam",S("HPS","CFN","y"),tol=0.5),
 pom("K","뒷목 깊이","Back neck drop","HPS 선에서 CB 밴드 봉제선까지","HPS line to CB band seam",S("HPS","CBN","y"),view='back',tol=0.3),
 pom("L","칼라 밴드 높이 (CB)","Collar band height at CB","CB 목 봉제선에서 칼라 접힘선까지","Neck seam to collar fold at CB",{"type":"param","param":"stand_height"},view='back'),
 pom("M","칼라 포인트 길이","Collar point length","밴드 봉제선에서 칼라 끝까지","Band seam to collar point",S("STAND_CF","COL_PT"),tol=0.3),
 pom("N","앞단 폭","Placket width","완성 앞단 폭","Finished placket width",S("PLK_B","PLK_B'","x")),
 pom("P","포켓 너비","Chest pocket width","포켓 윗단 끝에서 끝까지","Across the pocket top edge",S("POC_TL","POC_TR","x"),tol=0.3),
 pom("Q","뒤 요크 깊이 (CB)","Back yoke depth at CB","CB 목 봉제선에서 요크 봉제선까지 수직","Neck seam to yoke seam at CB",S("CBN","YOKE_C","y"),view='back',tol=0.3),
 pom("R","소매통","Bicep width","겨드랑 2.5 cm 아래 단면 (도식은 표현용 각도라 길이 표시만)","2.5 cm below underarm, across (value only; drawing angle is schematic)",{"type":"param","param":"bicep_width"},tol=0.5),
 pom("S","앞 요크 깊이","Front yoke depth","HPS에서 앞 요크 봉제선까지 수직","From HPS straight down to front yoke seam",S("HPS","FY_N","y")),
 pom("T","뒤 칼라 높이 (CB)","Collar height at CB","칼라 접힘선에서 칼라 끝까지 (CB)","Collar fold to collar edge at CB",S("TOP_C","BCOL_BOT_C","y"),view='back'),
]
# --- constraints ---
d['constraints']=[c for c in d['constraints'] if c['id'] not in ('C3',)]+[
 {"id":"C3","expr":"collar_back_width > stand_height","severity":"warning","message":L("뒤 칼라가 밴드를 덮지 못합니다","Collar fall does not cover the band")},
 {"id":"C6","expr":"yoke_y > SP.y + 1 && yoke_y < UA.y","severity":"error","message":L("요크선이 진동선과 만나지 않습니다 (어깨점 아래~겨드랑점 위)","Yoke seam must meet the armhole between shoulder point and underarm")},
 {"id":"C7","expr":"armhole_straight > arm_dx + 1","severity":"error","message":L("진동 직선이 가슴-어깨 차이보다 짧습니다","Armhole straight is shorter than chest-shoulder offset")},
 {"id":"C8","expr":"bicep_width > cuff_width","severity":"warning","message":L("소매통이 커프스보다 좁습니다","Bicep narrower than cuff")},
 {"id":"C9","expr":"front_yoke_depth < front_neck_drop && SP.y + front_yoke_depth < UA.y","severity":"error","message":L("앞 요크선이 목둘레·진동선과 만나지 않습니다","Front yoke seam must meet neckline and armhole")},
 {"id":"C10","expr":"sleeve_angle >= a_min","severity":"info","message":L("소매가 거꾸로 넓어지지 않도록 도식 각도를 자동으로 키웠습니다","Sleeve angle raised automatically to avoid reverse taper")},
]
d['version']="1.1.0"
json.dump(d,open('shirt_basic.json','w'),ensure_ascii=False,indent=1)
print('ok',len(d['params']),'params',len(d['poms']),'poms')
