# -*- coding: utf-8 -*-
# 예시 분석 결과 2건 (EXAMPLE — 실제 제품·실측 아님). 셔츠 cm = shirt_basic 1.2.0 기본값(Techpackz Oxford M)과 같게 되는 비율
EX = "예시 값 (EXAMPLE) — 실제 제품·실측 아님"
def seam(i,kind,part,view,fr,to,vis,conf,basis,rule=None,cons=None,side="mirror"):
    d=dict(id=i,kind=kind,part=part,view=view,**{"from":fr},to=to,side=side,visibility=vis,confidence=conf,basis=basis)
    if rule: d["rule_id"]=rule
    if cons: d["construction"]=dict(zip(["preset","iso4915","ts_rows"],cons),sa_cm=None)
    return d
def comp(i,part,typ,view,vis,conf,basis,params=None,side="mirror",rule=None,count=None,children=None,crop=None):
    d=dict(id=i,part=part,type=typ,view=view,side=side,visibility=vis,confidence=conf,basis=basis,params=params or {})
    if rule: d["rule_id"]=rule
    if count is not None: d["count"]=count
    if children: d["children"]=children
    if crop: d["crop_cm"]=crop   # 디테일 크롭 크기 (엔진 계산값을 받는 자리. 셔츠 = PRD 15-8 표)
    return d

SHIRT = {
 "schema":"ft.analysis/2","example":EX,
 "input":{"files":["shirt_front_flatlay.jpg"],"input_type":"flatlay","views_seen":["front"]},
 "garment_group":"top","in_scope":True,
 "category_candidates":[{"template_id":"shirt_basic","score":0.9}],"nearest_template_id":None,
 "garment":{"category":"shirt","block":"top_set_in","template_id":"shirt_basic","material_class":"woven","stretch_class":"none","gender":"women","fit":"fitted"},
 "reference":{"key":"body_length","pom":"A","value_cm":76.0,"source":"user"},
 "shape":[{"key":"collar_type","value":"button_down","confidence":"high","basis":"visible"},
          {"key":"hem_shape","value":"curved","confidence":"high","basis":"visible"},
          {"key":"pocket_enabled","value":True,"confidence":"high","basis":"visible"},
          {"key":"button_count","value":7,"confidence":"high","basis":"visible"},
          {"key":"overlap","value":"right_over_left","confidence":"medium","basis":"visible overlap"}],
 "ratios":[{"key":"chest_half","pom":"B","ratio_to":"body_length","ratio":0.7368,"confidence":"medium"},
           {"key":"hem_half","pom":"C","ratio_to":"body_length","ratio":0.7105,"confidence":"medium"},
           {"key":"shoulder_width","pom":"D","ratio_to":"body_length","ratio":0.6184,"confidence":"medium"},
           {"key":"sleeve_length","pom":"F","ratio_to":"body_length","ratio":0.8421,"confidence":"low"},
           {"key":"cuff_height","pom":"H","ratio_to":"body_length","ratio":0.0855,"confidence":"medium"},
           {"key":"pocket_width","pom":"P","ratio_to":"body_length","ratio":0.1579,"confidence":"medium"}],
 "unreadable":["yoke_depth","back_neck_drop","pleat_depth","cuff_pleat_count"],
 "components":[
  comp("C01","silhouette","straight","front","confirmed","high","외곽선",{"length_class":"hip"}),
  comp("C02","neck_collar","collar.button_down","front","confirmed","high","깃 끝 단추 2개 보임",count=2,crop=[12.0,16.2]),
  comp("C03","closure","placket.front","front","confirmed","high","앞단 양쪽 상침 2줄",children=[
     comp("C03a","closure","button","front","confirmed","high","CF 위 7개",count=7),
     comp("C03b","closure","buttonhole","front","confirmed","medium","세로 구멍",{"direction":"vertical"})],crop=[12.5,12.6]),
  comp("C04","pocket","patch","front","confirmed","high","왼가슴 패치, 뾰족 하단",{"corner":"pointed"},side="wearer_left",crop=[14.0,15.5]),
  comp("C05","sleeve_cuff","cuff.barrel","front","confirmed","high","커프스 이음선·단추 1",{"corner":"square"},count=1,crop=[15.1,15.1]),
  comp("C06","sleeve_cuff","placket.sleeve","back","inferred","high","커프스 → 소매 트임",rule="IR-SH-06",crop=[16.1,16.1]),
  comp("C07","sleeve_cuff","pleat.cuff","back","inferred","medium","커프스 쪽 소매 여유",rule="IR-SH-07"),
  comp("C08","seamline","yoke.front","front","confirmed","high","어깨선이 앞으로 넘어옴"),
  comp("C09","seamline","yoke.back","back","inferred","high","앞 요크 → 뒤 요크",rule="IR-SH-01",crop=[10.0,11.0]),
  comp("C10","neck_collar","collar.button_down","back","inferred","high","뒤 칼라·밴드",rule="IR-SH-03",crop=[22.0,7.9]),
  comp("C11","hem_vent","hem.curved","front","confirmed","high","라운드 밑단 상침 1줄"),
  comp("C12","lining_interlining","interlining.fusible","inside","inferred","medium","칼라·밴드·커프스·앞단 심지",rule="IR-SH-04"),
 ],
 "seams":[
  seam("S01","seam","seamline.yoke.front","front","seam:neck","seam:armhole","confirmed","high","앞 요크선 보임",cons=("lapped","301",1)),
  seam("S02","seam","seamline.yoke.back","back","CBN+param:yoke_depth","seam:armhole","inferred","high","앞 요크가 보여 뒤 요크 추정","IR-SH-01",("lapped","301",1)),
  seam("S03","seam","neck_collar.collar.button_down","front","STAND_CF","HPS","confirmed","high","밴드 이음 보임",cons=("plain","301",1)),
  seam("S04","seam","neck_collar.collar.button_down","back","CBN","HPS","inferred","high","밴드는 뒤까지","IR-SH-03",("plain","301",1)),
  seam("S05","seam","silhouette","front","SP","UA","confirmed","high","진동선 보임",cons=("flat_felled","401",2)),
  seam("S06","seam","silhouette","back","SP","UA","inferred","high","진동은 뒤에도","IR-CM-03",("flat_felled","401",2)),
  seam("S07","seam","silhouette","front+back","UA","HEM_S","inferred","medium","옆선 쌈솔 관행","IR-SH-08",("flat_felled","401",2)),
  seam("S08","seam","sleeve_cuff.sleeve.set_in","front+back","UA","CUFF_I","inferred","medium","소매 밑선 쌈솔 관행","IR-SH-08",("flat_felled","401",2)),
  seam("S09","seam","closure.placket.front","front","STAND_CF","HEM_C","confirmed","high","앞단 상침 2줄",cons=("lapped","301",2),side="wearer_right"),
  seam("S10","seam","sleeve_cuff.cuff.barrel","front","CUFF_O","CUFF_I","confirmed","high","커프스 이음",cons=("plain","301",1)),
  seam("S10b","seam","sleeve_cuff.cuff.barrel","back","CUFF_O","CUFF_I","inferred","high","커프스 이음은 한 바퀴","IR-SH-06",("plain","301",1)),
  seam("S11","seam","sleeve_cuff.placket.sleeve","back","CUFF_O~CUFF_I@0.5","param:sleeve_placket_length","inferred","high","커프스 → 트임","IR-SH-06",("plain","301",1)),
  seam("S12","edge","hem_vent.hem.curved","front","HEM_C","HEM_S","confirmed","high","밑단 상침 1줄",cons=("edge_turned","301",1)),
  seam("S12b","edge","hem_vent.hem.curved","back","HEM_C","HEM_S","inferred","medium","라운드 밑단 접어박기","IR-SH-10",("edge_turned","301",1)),
  seam("S13","topstitch","pocket.patch","front","POC_TL","POC_TR","confirmed","high","포켓 끝상침",cons=("lapped","301",1),side="wearer_left"),
  seam("S14","hidden","neck_collar.collar.button_down","front+back","CFN","HPS","inferred","high","칼라 아래 목둘레 봉제선","IR-CM-05",("plain","301",0)),
 ],
 "materials":[{"role":"shell","hint":"면 옥스퍼드","confidence":"medium","visibility":"confirmed"},
              {"role":"interlining","hint":"접착 심지","confidence":"medium","visibility":"inferred","rule_id":"IR-SH-04"},
              {"role":"trim","hint":"4구멍 단추","confidence":"high","visibility":"confirmed"}],
 "needs_confirmation":[{"q":"요크: 2겹 / 1겹?","rule_id":"IR-SH-02","target":"C09"},
                       {"q":"쌈솔 / 일반(오버로크)?","rule_id":"IR-SH-08","target":"S07"},
                       {"q":"뒤 칼라 CB 단추 있음 / 없음?","rule_id":"IR-SH-05","target":"C10"},
                       {"q":"소매 턱 수·방향?","rule_id":"IR-SH-07","target":"C07"},
                       {"q":"뒤 박스 주름 유무 (뒤 사진 없음)","rule_id":"IR-CM-10","target":"back"}],
 "warnings":["뒤 사진 없음: 뒤 뷰는 구조선만 추정"],
}

# 크롭 = 오른쪽 반쪽(PRD 15-8 crop.half=right) 기준 예시 크기
# 장식 많은 원피스: 스퀘어넥, 레이스 요크 + 비즈, 퍼프 소매(소매부리 개더), 가슴 밑 절개, 3단 티어 + 밑단 러플, 앞 여밈 없음
DRESS = {
 "schema":"ft.analysis/2","example":EX,
 "input":{"files":["dress_front_flatlay.jpg"],"input_type":"flatlay","views_seen":["front"]},
 "garment_group":"dress","in_scope":True,
 "category_candidates":[{"template_id":None,"score":0.0}],"nearest_template_id":None,
 "garment":{"category":"dress","block":"dress_waist_seam","template_id":None,"material_class":"woven","stretch_class":"none","gender":"women","fit":"fitted"},
 "reference":{"key":"body_length","pom":"A","value_cm":120.0,"source":"user"},
 "shape":[{"key":"tier_count","value":3,"confidence":"high","basis":"visible"},
          {"key":"neckline","value":"neck.square","confidence":"high","basis":"visible"}],
 "ratios":[{"key":"chest_half","pom":"B","ratio_to":"body_length","ratio":0.375,"confidence":"medium"},
           {"key":"shoulder_width","pom":"D","ratio_to":"body_length","ratio":0.30,"confidence":"low"},
           {"key":"empire_from_hps","pom":"E","ratio_to":"body_length","ratio":0.25,"confidence":"medium"},
           {"key":"sleeve_length","pom":"F","ratio_to":"body_length","ratio":0.20,"confidence":"medium"},
           {"key":"neck_width","pom":"I","ratio_to":"body_length","ratio":0.20,"confidence":"medium"},
           {"key":"front_neck_drop","pom":"J","ratio_to":"body_length","ratio":0.10,"confidence":"medium"},
           {"key":"ruffle_height","pom":"R1","ratio_to":"body_length","ratio":0.10,"confidence":"medium"},
           {"key":"hem_half","pom":"C","ratio_to":"body_length","ratio":0.80,"confidence":"low"}],
 "unreadable":["back_neck_drop","zip_length","lining","bead_count"],
 "components":[
  comp("C01","silhouette","tiered","front","confirmed","high","3단 티어",{"tier_count":3,"length_class":"maxi"}),
  comp("C02","neck_collar","neck.square","front","confirmed","high","스퀘어넥",crop=[13.0,16.0]),
  comp("C03","neck_collar","trim.facing","inside","inferred","medium","겉 단처리 안 보임",rule="IR-DR-11"),
  comp("C04","seamline","yoke.lace","front","confirmed","high","가슴 레이스 요크",{"material_hint":"코튼 레이스"},children=[
     comp("C04a","decoration","bead","front","confirmed","medium","요크 가운데 비즈 군집",{"technique":"hand"},side="center",rule="IR-DR-13")],crop=[13.0,18.0]),
  comp("C05","sleeve_cuff","sleeve.puff","front","confirmed","high","소매산 개더 보임",crop=[18.0,20.0]),
  comp("C06","sleeve_cuff","cuff.elastic","front","inferred","low","소매부리 개더, 밴드 없음",rule="IR-DR-10"),
  comp("C07","seamline","empire_seam","front","confirmed","high","가슴 밑 절개",children=[comp("C07a","shaping","gather","front","confirmed","high","절개 아래 개더")],crop=[11.0,10.0]),
  comp("C08","seamline","tier_seam","front","confirmed","high","티어 이음 2줄",count=2,children=[comp("C08a","shaping","gather","front","confirmed","high","티어 개더")],crop=[11.0,10.0]),
  comp("C09","decoration","ruffle","front","confirmed","high","밑단 러플",{"position":"HEM_C→HEM_S"},crop=[11.0,15.0]),
  comp("C10","closure","zip.invisible","back","inferred","medium","앞 여밈 없음 + 상체 밀착",rule="IR-DR-01",crop=[8.0,12.0]),
  comp("C11","lining_interlining","lining.full","inside","inferred","low","비치는 보일, 안감 판단 불가",rule="IR-DR-06"),
 ],
 "seams":[
  seam("S01","seam","silhouette","front+back","HPS","SP","inferred","high","어깨 봉제선","IR-CM-02",("french","301",0)),
  seam("S02","seam","sleeve_cuff.sleeve.puff","front","SP","UA","confirmed","high","진동 + 개더",cons=("gather_attach","301+504",0)),
  seam("S03","seam","sleeve_cuff.sleeve.puff","back","SP","UA","inferred","high","진동은 뒤에도","IR-CM-03",("gather_attach","301+504",0)),
  seam("S04","seam","silhouette","front+back","UA","HEM_S","inferred","high","옆선","IR-CM-01",("french","301",0)),
  seam("S05","seam","seamline.yoke.lace","front","CF@0.10","seam:armhole","confirmed","high","레이스 요크 아랫선",cons=("set_on","301",1)),
  seam("S06","seam","seamline.empire_seam","front","CF@0.25","seam:side","confirmed","high","가슴 밑 절개",cons=("gather_attach","301+504",0)),
  seam("S07","seam","seamline.empire_seam","back","CB@0.25","seam:side","inferred","medium","가슴 밑 절개 뒤 연장","IR-DR-14",("gather_attach","301+504",0)),
  seam("S08","seam","seamline.tier_seam","front","CF@0.50","seam:side","confirmed","high","1·2단 이음",cons=("gather_attach","301+504",0)),
  seam("S09","seam","seamline.tier_seam","front","CF@0.75","seam:side","confirmed","high","2·3단 이음",cons=("gather_attach","301+504",0)),
  seam("S10","seam","seamline.tier_seam","back","CB@0.50","seam:side","inferred","high","티어는 한 바퀴","IR-DR-03",("gather_attach","301+504",0)),
  seam("S11","seam","seamline.tier_seam","back","CB@0.75","seam:side","inferred","high","티어는 한 바퀴","IR-DR-03",("gather_attach","301+504",0)),
  seam("S12","seam","decoration.ruffle","front","HEM_C","HEM_S","confirmed","high","러플 달린 선 보임",cons=("gather_attach","301+504",0)),
  seam("S12b","seam","decoration.ruffle","back","HEM_C","HEM_S","inferred","high","옆선에서 끝나는 가로선은 뒤로 이어짐","IR-CM-04",("gather_attach","301+504",0)),
  seam("S13","edge","decoration.ruffle","front+back","HEM_C","HEM_S","inferred","low","러플 끝 처리","IR-DR-08",("edge_turned","504",0)),
  seam("S14","seam","closure.zip.invisible","back","CBN","CB@0.40","inferred","medium","뒤 콘실 지퍼","IR-DR-01",("plain","301+504",0),side="center"),
  seam("S15","hidden","neck_collar.trim.facing","inside","CFN","HPS","inferred","medium","목 안단","IR-DR-11"),
 ],
 "materials":[{"role":"shell","hint":"면 보일 (비침)","confidence":"medium","visibility":"confirmed"},
              {"role":"trim","hint":"코튼 레이스","confidence":"medium","visibility":"confirmed"},
              {"role":"trim","hint":"비즈","confidence":"medium","visibility":"confirmed"},
              {"role":"trim","hint":"콘실 지퍼","confidence":"medium","visibility":"inferred","rule_id":"IR-DR-01"},
              {"role":"trim","hint":"소매부리 고무줄","confidence":"low","visibility":"inferred","rule_id":"IR-DR-10"},
              {"role":"lining","hint":"안감 (유무·범위)","confidence":"low","visibility":"inferred","rule_id":"IR-DR-06"}],
 "needs_confirmation":[{"q":"여밈: 뒤 콘실 / 옆 콘실 / 뒤 단추?","rule_id":"IR-DR-01","target":"C10"},
   {"q":"안감: 전체 / 몸판만 / 스커트만 / 없음?","rule_id":"IR-DR-06","target":"C11"},
   {"q":"러플 끝: 롤 오바 / 접어박기?","rule_id":"IR-DR-08","target":"S13"},
   {"q":"소매부리: 고무줄 / 바이어스 / 커프?","rule_id":"IR-DR-10","target":"C06"},
   {"q":"레이스 부착: 덧대기 / 이음?","rule_id":"IR-DR-12","target":"C04"},
   {"q":"비즈: 손작업 / 기계 / 외주? 개수?","rule_id":"IR-DR-13","target":"C04a"},
   {"q":"뒤: 같은 절개 / 셔링?","rule_id":"IR-DR-14","target":"S07"},
   {"q":"뒤 장식 유무 (뒤 사진 없음)","rule_id":"IR-CM-10","target":"back"}],
 "warnings":["뒤 사진 없음: 뒤 뷰는 구조선만 추정","MVP 템플릿 없음: 블록 dress_waist_seam 조합 (D15·T40)"],
}
