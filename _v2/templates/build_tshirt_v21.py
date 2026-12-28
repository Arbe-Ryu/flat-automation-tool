"""v2.1 (2026-10-28): T-shirt template fixes. Base = unchanged v2.0 backup. Example M values from
Techpackz 'How to write a T-shirt measurement spec' (regular fit M). See _review/CHANGELOG_20261028.md."""
import json,os
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../_backup_20261028/_v2/templates/tshirt_basic.json')
d=json.load(open(SRC)); L=lambda ko,en:{"ko":ko,"en":en}
P={p['key']:p for p in d['params']}
for k,v in dict(body_length=72,chest_half=56,hem_half=56,shoulder_width=50,sleeve_length=22,sleeve_opening_half=19,
                neck_width=19,front_neck_drop=8,back_neck_drop=2.5).items(): P[k]['default']=v
i=[p['key'] for p in d['params']].index('armhole_depth')
d['params'][i]={"key":"armhole_straight","kind":"length","label":L("진동 직선 (어깨점-겨드랑점)","Armhole straight (SP to underarm)"),
 "unit":"cm","default":24,"min":15,"max":35,"step":0.1,"group":"shoulder","order":3,"pomCode":"F","required":True}
P["sleeve_angle"].update(default=60,min=30,max=85,label=L("소매 각도 (도식 표현용, 최소값 자동)","Sleeve angle (drawing only, auto minimum)"))
j=[p['key'] for p in d['params']].index('sleeve_opening_half')
d['params'].insert(j+1,{"key":"bicep_width","kind":"length","label":L("소매통 (겨드랑 2.5 cm 아래 단면)","Bicep width (2.5 cm below underarm)"),
 "unit":"cm","default":22,"min":12,"max":35,"step":0.1,"group":"sleeve","order":4,"pomCode":"M","required":True})
for p in d['params']:
    if p['key']=='sleeve_hem_height': p['order']=5
d['derived']={"arm_dx":"chest_half/2 - shoulder_width/2","arm_dy":"sqrt(max(armhole_straight*armhole_straight - arm_dx*arm_dx, 1))",
 "arm_len":"sqrt(arm_dx*arm_dx + arm_dy*arm_dy)","arm_theta":"atan2(arm_dx, arm_dy)",
 "open_ratio":"min(sleeve_opening_half/arm_len, 0.99)","a_min":"arm_theta + atan2(open_ratio, sqrt(1 - open_ratio*open_ratio))",
 "a":"max(sleeve_angle, a_min)","ux":"sin(a)","uy":"cos(a)","nx":"-cos(a)","ny":"sin(a)",
 "arm_scoop":"clamp((chest_half/2 - shoulder_width/2)*0.4, 0.5, 3)"}
d['points']['UA']={"x":"chest_half/2","y":"shoulder_drop + arm_dy"}
def pom(code,ko,en,hko,hen,measure,view='front',tol=None):
    r={"code":code,"label":L(ko,en),"howToMeasure":L(hko,hen),"measure":measure,"view":view}
    if tol is not None: r["toleranceCm"]=tol
    return r
S=lambda a,b,ax=None: dict({"type":"straight","from":a,"to":b},**({"axis":ax} if ax else {}))
d['poms']=[
 pom("A","총장 (HPS에서)","Body length from HPS","HPS에서 밑단까지 수직","From HPS straight down to hem",{"type":"param","param":"body_length"},tol=1),
 pom("B","가슴 단면","Chest width","겨드랑점 높이에서 좌우 끝까지","Across at underarm",S("UA","UA'","x"),tol=1),
 pom("C","밑단 단면","Bottom opening","밑단 끝에서 끝까지","Across the hem",S("HEM_S","HEM_S'","x"),tol=1),
 pom("D","밑단 접어박기 폭","Hem height","완성 밑단 폭","Finished hem depth",{"type":"param","param":"hem_height"}),
 pom("E","어깨너비","Shoulder width","어깨점에서 어깨점까지","Shoulder point to shoulder point",S("SP","SP'","x"),view='back',tol=1),
 pom("F","진동 직선","Armhole straight","어깨점에서 겨드랑점까지 직선","Shoulder point to underarm, straight",S("SP","UA"),tol=0.5),
 pom("G","소매 길이","Sleeve length","어깨점에서 소매단까지","Shoulder point to sleeve hem",S("SP","SL_O"),tol=0.5),
 pom("H","소매부리 단면","Sleeve opening","소매단 끝에서 끝까지","Across the sleeve hem",S("SL_O","SL_I"),tol=0.5),
 pom("I","목너비","Neck width","HPS에서 HPS까지","HPS to HPS",S("HPS","HPS'","x"),tol=0.5),
 pom("J","앞목 깊이","Front neck drop","HPS 선에서 앞목 봉제선까지","HPS line to front neck seam",S("HPS","CFN","y"),tol=0.5),
 pom("K","뒷목 깊이","Back neck drop","HPS 선에서 뒷목 봉제선까지","HPS line to back neck seam",S("HPS","CBN","y"),view='back',tol=0.3),
 pom("L","넥 립 폭","Neck rib width","완성 립 폭","Finished rib width",{"type":"param","param":"neck_rib"}),
 pom("M","소매통","Bicep width","겨드랑 2.5 cm 아래 단면 (도식 각도는 표현용)","2.5 cm below underarm (drawing angle is schematic)",{"type":"param","param":"bicep_width"},tol=0.5),
]
d['constraints']+= [
 {"id":"C4","expr":"armhole_straight > arm_dx + 1","severity":"error","message":L("진동 직선이 가슴-어깨 차이보다 짧습니다","Armhole straight is shorter than chest-shoulder offset")},
 {"id":"C5","expr":"bicep_width >= sleeve_opening_half","severity":"warning","message":L("소매통이 소매부리보다 좁습니다","Bicep narrower than sleeve opening")},
 {"id":"C6","expr":"sleeve_angle >= a_min","severity":"info","message":L("소매가 거꾸로 넓어지지 않도록 도식 각도를 자동으로 키웠습니다","Sleeve angle raised automatically to avoid reverse taper")}]
d['version']="1.1.0"
json.dump(d,open('tshirt_basic.json','w'),ensure_ascii=False,indent=1); print('ok')
