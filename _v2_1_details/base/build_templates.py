import json
d=json.load(open('shirt_basic.json'))
if not any(x['key']=='sleeve_placket_length' for x in d['params']):
  d['params'].insert(12,{"key":"sleeve_placket_length","kind":"length","label":{"ko":"소매 트임 길이","en":"Sleeve placket length"},"unit":"cm","default":12,"min":5,"max":20,"step":0.1,"group":"sleeve","order":5,"required":True})
P=d['points']
for k in ['YOKE_S','BCOL_TOP']: P.pop(k,None)
P.update({
 "STAND_END":{"x":"placket_width/2","y":"stand_top_y"},
 "STAND_END_B":{"x":"placket_width/2","y":"front_neck_drop"},
 "COL_BACK":{"x":"HPS.x + 0.8","y":"-stand_height"},
 "TOP_C":{"x":"0","y":"-stand_height"},
 "ROLL_S":{"x":"HPS.x","y":"-stand_height*0.35"},
 "YOKE_S":{"x":"xAtY('armhole_seam', yoke_depth)","y":"yoke_depth"},
 "PLT_T":{"x":"pleat_depth","y":"yoke_depth"},
 "PLT_B":{"x":"pleat_depth","y":"yoke_depth + 6"},
 "SPLK_B":{"x":"CUFF_O.x + (CUFF_I.x-CUFF_O.x)*0.35","y":"CUFF_O.y + (CUFF_I.y-CUFF_O.y)*0.35"},
 "SPLK_T":{"x":"SPLK_B.x - ux*sleeve_placket_length","y":"SPLK_B.y - uy*sleeve_placket_length"},
 "BCOL_TOP":{"x":"HPS.x + 0.8","y":"-stand_height"}
})
ARM=["C","P(SP)+V(-arm_scoop*0.5,(UA.y-SP.y)*0.5)","P(UA)+V(-(UA.x-SP.x+arm_scoop)*0.6,0)","UA"]
HEMC=["C","P(HEM_S)+V(-HEM_S.x*0.35,(body_length-side_hem_y)*0.9)","P(HEM_C)+V(HEM_S.x*0.45,0)","HEM_C"]
FN=["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"]
sil_front=[["M","CFN"],FN,["L","SP"],["L","CUFF_O"],["L","CUFF_O2"],["L","CUFF_I2"],["L","CUFF_I"],["L","UA"],["L","HEM_S"],HEMC]
sil_back=[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"]]+sil_front[2:]
OUTER=[["M","STAND_CF"],["L","COL_PT"],["C","P(COL_PT)+V(2.0,-1.5)","P(COL_BACK)+V(0.6,2.5)","COL_BACK"]]
front=[
 {"id":"silhouette","layer":"outline","fill":"white","joinMirror":True,"segs":sil_front},
 {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],ARM],"pairWith":"back.armhole_seam"},
 {"id":"armhole_topstitch","layer":"topstitch","offsetOf":{"pathId":"armhole_seam","distanceCm":"topstitch_width","side":"right"}},
 {"id":"cuff_seam","layer":"seam","segs":[["M","CUFF_O"],["L","CUFF_I"]]},
 {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],HEMC]},
 {"id":"hem_topstitch","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"edge_stitch*2","side":"right"}},
 {"id":"placket_seam","layer":"seam","segs":[["M","STAND_END_B"],["L","PLK_B"]]},
 {"id":"placket_topstitch","layer":"topstitch","offsetOf":{"pathId":"placket_seam","distanceCm":"edge_stitch*2","side":"right"}},
 {"id":"neck_seam","layer":"seam","segs":[["M","CFN"],FN]},
 {"id":"stand_end","layer":"outline","mirror":False,"segs":[["M","STAND_END_B"],["L","STAND_END"]]},
 {"id":"collar_leaf","layer":"outline","fill":"white","joinMirror":True,"segs":OUTER+[["C","P(COL_BACK)+V(-1.2,-0.5)","P(TOP_C)+V(HPS.x*0.6,0)","TOP_C"]]},
 {"id":"collar_roll","layer":"seam","segs":[["M","STAND_CF"],["C","P(STAND_CF)+V(1.5,-2.5)","P(ROLL_S)+V(-1.0,0.8)","ROLL_S"]]},
 {"id":"collar_outer_ref","layer":"guide","segs":OUTER},
 {"id":"collar_topstitch","layer":"topstitch","offsetOf":{"pathId":"collar_outer_ref","distanceCm":"edge_stitch*2","side":"left"}},
 {"id":"pocket","layer":"outline","fill":"white","visibleIf":"pocket_enabled == 1","mirror":False,"segs":[["M","POC_TL"],["L","POC_TR"],["L","POC_BR"],["L","POC_BM"],["L","POC_BL"],["Z"]]},
 {"id":"pocket_hem","layer":"topstitch","visibleIf":"pocket_enabled == 1","mirror":False,"segs":[["M","P(POC_TL)+V(0,2)"],["L","P(POC_TR)+V(0,2)"]]}
]
back=[
 {"id":"silhouette","layer":"outline","fill":"white","joinMirror":True,"segs":sil_back},
 {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],ARM]},
 {"id":"cuff_seam","layer":"seam","segs":[["M","CUFF_O"],["L","CUFF_I"]]},
 {"id":"sleeve_placket","layer":"seam","segs":[["M","SPLK_B"],["L","SPLK_T"]]},
 {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],HEMC]},
 {"id":"hem_topstitch","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"edge_stitch*2","side":"right"}},
 {"id":"yoke_seam","layer":"seam","segs":[["M","YOKE_C"],["L","YOKE_S"]]},
 {"id":"yoke_topstitch","layer":"topstitch","offsetOf":{"pathId":"yoke_seam","distanceCm":"edge_stitch*2","side":"left"}},
 {"id":"box_pleat","layer":"pleat","visibleIf":"box_pleat == 1","segs":[["M","PLT_T"],["L","PLT_B"]]},
 {"id":"back_collar","layer":"outline","fill":"white","joinMirror":True,"segs":[["M","BCOL_BOT_C"],["L","BCOL_BOT_S"],["L","BCOL_TOP"],["C","P(BCOL_TOP)+V(-1.2,-0.5)","P(TOP_C)+V(HPS.x*0.6,0)","TOP_C"]]},
 {"id":"back_collar_ref","layer":"guide","segs":[["M","BCOL_BOT_C"],["L","BCOL_BOT_S"]]},
 {"id":"back_collar_topstitch","layer":"topstitch","offsetOf":{"pathId":"back_collar_ref","distanceCm":"edge_stitch*2","side":"left"}}
]
d['views'][0]['paths']=front; d['views'][1]['paths']=back
d['views'][0]['closures'][0]['buttonhole']={"orientation":"param:buttonhole_orientation","side":"overlap"}
d['views'][1].pop('closures',None)
json.dump(d,open('shirt_basic.json','w'),ensure_ascii=False,indent=1)

t={"id":"tshirt_basic","version":"1.0.0","category":"tshirt","units":"cm","label":{"ko":"기본 반팔 티셔츠 (예시)","en":"Basic short-sleeve T-shirt (example)"},
"params":[],"derived":{},"points":{},"views":[],"poms":[],"constraints":[]}
def p(key,ko,en,default,mn,mx,group,order,pom=None,kind="length",unit="cm",step=0.1):
  r={"key":key,"kind":kind,"label":{"ko":ko,"en":en},"unit":unit,"default":default,"min":mn,"max":mx,"step":step,"group":group,"order":order,"required":True}
  if pom: r["pomCode"]=pom
  t["params"].append(r)
p("body_length","총장","Body length",68,40,110,"body",1,"A")
p("chest_half","가슴 단면","Chest width (1/2)",50,30,90,"body",2,"B")
p("hem_half","밑단 단면","Hem width (1/2)",50,30,95,"body",3,"C")
p("hem_height","밑단 접어박기 폭","Hem height",2.5,1,5,"body",4,"D")
p("shoulder_width","어깨너비","Shoulder width",44,30,70,"shoulder",1,"E")
p("shoulder_drop","어깨 처짐","Shoulder drop",4,0,10,"shoulder",2)
p("armhole_depth","진동 깊이 (HPS 기준 수직)","Armhole depth (from HPS)",21,14,35,"shoulder",3,"F")
p("sleeve_length","소매 길이","Sleeve length",20,5,40,"sleeve",1,"G")
p("sleeve_angle","소매 각도 (도식 표현용)","Sleeve angle (drawing only)",55,30,80,"sleeve",2,None,"angle","deg",1)
p("sleeve_opening_half","소매부리 단면","Sleeve opening (1/2)",17,10,30,"sleeve",3,"H")
p("sleeve_hem_height","소매단 접어박기 폭","Sleeve hem height",2.5,1,5,"sleeve",4)
p("neck_width","목너비 (HPS-HPS)","Neck width (HPS to HPS)",18,12,30,"neck",1,"I")
p("front_neck_drop","앞목 깊이","Front neck drop",9,4,20,"neck",2,"J")
p("back_neck_drop","뒷목 깊이","Back neck drop",2.5,0.5,8,"neck",3,"K")
p("neck_rib","넥 립 폭","Neck rib width",2,1,4,"neck",4,"L")
p("coverstitch_gauge","커버스티치 간격","Coverstitch gauge",0.64,0.3,1.0,"stitch",1,None,step=0.01)
t["derived"]={"a":"sleeve_angle","ux":"sin(a)","uy":"cos(a)","nx":"-cos(a)","ny":"sin(a)","arm_scoop":"clamp((chest_half/2 - shoulder_width/2)*0.4, 0.5, 3)"}
t["points"]={"HPS":{"x":"neck_width/2","y":"0"},"CFN":{"x":"0","y":"front_neck_drop"},"CBN":{"x":"0","y":"back_neck_drop"},
"SP":{"x":"shoulder_width/2","y":"shoulder_drop"},"UA":{"x":"chest_half/2","y":"armhole_depth"},
"HEM_S":{"x":"hem_half/2","y":"body_length"},"HEM_C":{"x":"0","y":"body_length"},
"SL_O":{"x":"SP.x + ux*sleeve_length","y":"SP.y + uy*sleeve_length"},
"SL_I":{"x":"SL_O.x + nx*sleeve_opening_half","y":"SL_O.y + ny*sleeve_opening_half"}}
FN=["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"]
BN=["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"]
silF=[["M","CFN"],FN,["L","SP"],["L","SL_O"],["L","SL_I"],["L","UA"],["L","HEM_S"],["L","HEM_C"]]
silB=[["M","CBN"],BN]+silF[2:]
def common(): return [
 {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],ARM]},
 {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],["L","HEM_C"]]},
 {"id":"hem_stitch_1","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height","side":"right"}},
 {"id":"hem_stitch_2","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height - coverstitch_gauge","side":"right"}},
 {"id":"sleeve_hem_ref","layer":"guide","segs":[["M","SL_O"],["L","SL_I"]]},
 {"id":"sleeve_stitch_1","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height","side":"left"}},
 {"id":"sleeve_stitch_2","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height - coverstitch_gauge","side":"left"}}]
t["views"]=[{"view":"front","mirror":"x","paths":[
 {"id":"silhouette","layer":"outline","fill":"white","joinMirror":True,"segs":silF},
 {"id":"back_neck_inside","layer":"outline","segs":[["M","CBN"],BN]},
 {"id":"back_rib_inside","layer":"seam","offsetOf":{"pathId":"back_neck_inside","distanceCm":"neck_rib","side":"right"}},
 {"id":"front_neck_ref","layer":"guide","segs":[["M","CFN"],FN]},
 {"id":"front_rib_seam","layer":"seam","offsetOf":{"pathId":"front_neck_ref","distanceCm":"neck_rib","side":"left"}}]+common()},
 {"view":"back","mirror":"x","paths":[
 {"id":"silhouette","layer":"outline","fill":"white","joinMirror":True,"segs":silB},
 {"id":"back_neck_ref","layer":"guide","segs":[["M","CBN"],BN]},
 {"id":"back_rib_seam","layer":"seam","offsetOf":{"pathId":"back_neck_ref","distanceCm":"neck_rib","side":"left"}}]+common()}]
t["poms"]=[{"code":"A","label":{"ko":"총장 (HPS에서)","en":"Body length from HPS"},"howToMeasure":{"ko":"HPS에서 밑단까지 수직","en":"From HPS straight down to hem"},"measure":{"type":"param","param":"body_length"},"view":"front"},
{"code":"B","label":{"ko":"가슴 단면","en":"Chest width"},"howToMeasure":{"ko":"진동 아래 2.5 cm에서 좌우 끝까지","en":"2.5 cm below armhole, edge to edge"},"measure":{"type":"param","param":"chest_half"},"view":"front"},
{"code":"I","label":{"ko":"목너비","en":"Neck width"},"howToMeasure":{"ko":"HPS에서 HPS까지 직선","en":"HPS to HPS straight"},"measure":{"type":"straight","from":"HPS","to":"HPS'","axis":"x"},"view":"front"}]
t["constraints"]=[{"id":"C1","expr":"SL_I.x > UA.x","severity":"error","message":{"ko":"소매가 몸판과 겹칩니다. 소매 각도를 키우세요","en":"Sleeve overlaps body; increase sleeve angle"}},
{"id":"C2","expr":"neck_rib < front_neck_drop - 1","severity":"warning","message":{"ko":"넥 립이 앞목 깊이에 비해 너무 넓습니다","en":"Neck rib too wide for front neck drop"}},
{"id":"C3","expr":"sleeve_opening_half <= dist(SP, UA) + 3","severity":"warning","message":{"ko":"소매부리가 진동보다 넓습니다","en":"Sleeve opening wider than armhole"}}]
json.dump(t,open('tshirt_basic.json','w'),ensure_ascii=False,indent=1)
print('ok')
