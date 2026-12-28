## 부록 D. 템플릿 JSON 전문 (예시 기본값, 가상)

아래 JSON은 `packages/flat-engine/templates/`에 그대로 넣는다. 이 문서 작성 중 파이썬 참조 풀이기로 그려 15-7 그림을 만들었다. 기본값은 형상 확인용 가상 값이며 제품 요구 치수가 아니다. `trimTo`는 오프셋 경로를 자를 대상 경로 id 목록(기본 silhouette), `joinMirror`는 대칭 결합, `layer: guide`는 출력 안 함.

### D-1. shirt_basic.json

```json
{
 "id":"shirt_basic","version":"1.0.0","category":"shirt","units":"cm","label":{"ko":"기본 셔츠 (예시)","en":"Basic shirt (example)"},
 "params":[
  {"key":"body_length","kind":"length","label":{"ko":"총장","en":"Body length"},"unit":"cm","default":72,"min":40,"max":120,"step":0.1,"group":"body","order":1,"pomCode":"A","required":true},
  {"key":"chest_half","kind":"length","label":{"ko":"가슴 단면","en":"Chest width (1/2)"},"unit":"cm","default":54,"min":30,"max":90,"step":0.1,"group":"body","order":2,"pomCode":"B","required":true},
  {"key":"hem_half","kind":"length","label":{"ko":"밑단 단면","en":"Hem width (1/2)"},"unit":"cm","default":53,"min":30,"max":100,"step":0.1,"group":"body","order":3,"pomCode":"C","required":true},
  {"key":"hem_shape","kind":"choice","label":{"ko":"밑단 형태","en":"Hem shape"},"default":"curved","options":[{"value":"straight","label":{"ko":"일자","en":"Straight"}},{"value":"curved","label":{"ko":"라운드(셔츠테일)","en":"Curved (shirt tail)"}}],"group":"body","order":4,"required":true},
  {"key":"hem_curve_rise","kind":"length","label":{"ko":"옆선 밑단 올림","en":"Side hem rise"},"unit":"cm","default":6,"min":0,"max":15,"step":0.1,"group":"body","order":5,"required":false,"visibleIf":"hem_shape == 'curved'"},
  {"key":"shoulder_width","kind":"length","label":{"ko":"어깨너비","en":"Shoulder width"},"unit":"cm","default":46,"min":30,"max":70,"step":0.1,"group":"shoulder","order":1,"pomCode":"D","required":true},
  {"key":"shoulder_drop","kind":"length","label":{"ko":"어깨 처짐","en":"Shoulder drop"},"unit":"cm","default":4.5,"min":0,"max":10,"step":0.1,"group":"shoulder","order":2,"required":true},
  {"key":"armhole_depth","kind":"length","label":{"ko":"진동 깊이 (HPS 기준 수직)","en":"Armhole depth (from HPS)"},"unit":"cm","default":23,"min":14,"max":40,"step":0.1,"group":"shoulder","order":3,"pomCode":"E","required":true},
  {"key":"sleeve_length","kind":"length","label":{"ko":"소매 길이 (커프스 포함)","en":"Sleeve length (incl. cuff)"},"unit":"cm","default":60,"min":10,"max":90,"step":0.1,"group":"sleeve","order":1,"pomCode":"F","required":true},
  {"key":"sleeve_angle","kind":"angle","label":{"ko":"소매 내림 각도 (도식 표현용)","en":"Sleeve angle (drawing only)"},"unit":"deg","default":20,"min":5,"max":70,"step":1,"group":"sleeve","order":2,"required":true},
  {"key":"cuff_width","kind":"length","label":{"ko":"커프스 폭 (펼친 단면)","en":"Cuff width (flat)"},"unit":"cm","default":11,"min":6,"max":20,"step":0.1,"group":"sleeve","order":3,"pomCode":"G","required":true},
  {"key":"cuff_height","kind":"length","label":{"ko":"커프스 높이","en":"Cuff height"},"unit":"cm","default":6,"min":2,"max":12,"step":0.1,"group":"sleeve","order":4,"pomCode":"H","required":true},
  {"key":"sleeve_placket_length","kind":"length","label":{"ko":"소매 트임 길이","en":"Sleeve placket length"},"unit":"cm","default":12,"min":5,"max":20,"step":0.1,"group":"sleeve","order":5,"required":true},
  {"key":"neck_width","kind":"length","label":{"ko":"목너비 (HPS-HPS)","en":"Neck width (HPS to HPS)"},"unit":"cm","default":16,"min":10,"max":30,"step":0.1,"group":"collar","order":1,"pomCode":"I","required":true},
  {"key":"front_neck_drop","kind":"length","label":{"ko":"앞목 깊이","en":"Front neck drop"},"unit":"cm","default":8,"min":2,"max":20,"step":0.1,"group":"collar","order":2,"pomCode":"J","required":true},
  {"key":"back_neck_drop","kind":"length","label":{"ko":"뒷목 깊이","en":"Back neck drop"},"unit":"cm","default":2,"min":0,"max":8,"step":0.1,"group":"collar","order":3,"pomCode":"K","required":true},
  {"key":"stand_height","kind":"length","label":{"ko":"칼라 밴드 높이","en":"Collar stand height"},"unit":"cm","default":3,"min":1.5,"max":6,"step":0.1,"group":"collar","order":4,"pomCode":"L","required":true},
  {"key":"collar_point","kind":"length","label":{"ko":"칼라 포인트 길이","en":"Collar point length"},"unit":"cm","default":7,"min":3,"max":14,"step":0.1,"group":"collar","order":5,"pomCode":"M","required":true},
  {"key":"collar_angle","kind":"angle","label":{"ko":"칼라 포인트 각도","en":"Collar point angle"},"unit":"deg","default":35,"min":5,"max":75,"step":1,"group":"collar","order":6,"required":true},
  {"key":"collar_back_width","kind":"length","label":{"ko":"뒤 칼라 폭 (CB)","en":"Collar width at CB"},"unit":"cm","default":5.5,"min":3,"max":12,"step":0.1,"group":"collar","order":7,"required":true},
  {"key":"placket_width","kind":"length","label":{"ko":"앞단 폭","en":"Placket width"},"unit":"cm","default":3.5,"min":0,"max":6,"step":0.1,"group":"closure","order":1,"pomCode":"N","required":true},
  {"key":"button_count","kind":"count","label":{"ko":"앞단 단추 수 (밴드 제외)","en":"Front buttons (excl. stand)"},"unit":"ea","default":7,"min":2,"max":12,"step":1,"group":"closure","order":2,"required":true},
  {"key":"first_button_from_neck","kind":"length","label":{"ko":"첫 단추 위치 (앞목점부터)","en":"First button from CF neck"},"unit":"cm","default":6.5,"min":2,"max":15,"step":0.1,"group":"closure","order":3,"required":true},
  {"key":"last_button_from_hem","kind":"length","label":{"ko":"마지막 단추 위치 (밑단부터)","en":"Last button from hem"},"unit":"cm","default":12,"min":3,"max":30,"step":0.1,"group":"closure","order":4,"required":true},
  {"key":"button_diameter","kind":"length","label":{"ko":"단추 지름","en":"Button diameter"},"unit":"cm","default":1.1,"min":0.6,"max":3,"step":0.05,"group":"closure","order":5,"required":true},
  {"key":"buttonhole_orientation","kind":"choice","label":{"ko":"단추구멍 방향","en":"Buttonhole orientation"},"default":"vertical","options":[{"value":"vertical","label":{"ko":"세로","en":"Vertical"}},{"value":"horizontal","label":{"ko":"가로","en":"Horizontal"}}],"group":"closure","order":6,"required":true},
  {"key":"pocket_enabled","kind":"toggle","label":{"ko":"가슴 포켓","en":"Chest pocket"},"default":true,"group":"pocket","order":1,"required":true},
  {"key":"pocket_width","kind":"length","label":{"ko":"포켓 너비","en":"Pocket width"},"unit":"cm","default":11,"min":6,"max":18,"step":0.1,"group":"pocket","order":2,"pomCode":"P","required":false,"visibleIf":"pocket_enabled == 1"},
  {"key":"pocket_height","kind":"length","label":{"ko":"포켓 높이","en":"Pocket height"},"unit":"cm","default":13,"min":6,"max":20,"step":0.1,"group":"pocket","order":3,"required":false,"visibleIf":"pocket_enabled == 1"},
  {"key":"pocket_from_hps","kind":"length","label":{"ko":"포켓 위치 (HPS 아래)","en":"Pocket from HPS"},"unit":"cm","default":20,"min":10,"max":35,"step":0.1,"group":"pocket","order":4,"required":false,"visibleIf":"pocket_enabled == 1"},
  {"key":"pocket_from_cf","kind":"length","label":{"ko":"포켓 위치 (CF에서)","en":"Pocket from CF"},"unit":"cm","default":6,"min":3,"max":15,"step":0.1,"group":"pocket","order":5,"required":false,"visibleIf":"pocket_enabled == 1"},
  {"key":"yoke_depth","kind":"length","label":{"ko":"뒤 요크 깊이 (CB)","en":"Back yoke depth at CB"},"unit":"cm","default":9,"min":0,"max":20,"step":0.1,"group":"back","order":1,"pomCode":"Q","required":true},
  {"key":"box_pleat","kind":"toggle","label":{"ko":"뒤 중심 박스 주름","en":"CB box pleat"},"default":true,"group":"back","order":2,"required":true},
  {"key":"pleat_depth","kind":"length","label":{"ko":"주름 깊이 (한쪽)","en":"Pleat depth (each side)"},"unit":"cm","default":2,"min":0.5,"max":5,"step":0.1,"group":"back","order":3,"required":false,"visibleIf":"box_pleat == 1"},
  {"key":"edge_stitch","kind":"length","label":{"ko":"끝 상침 간격","en":"Edge stitch distance"},"unit":"cm","default":0.15,"min":0.1,"max":1.5,"step":0.05,"group":"stitch","order":1,"required":true},
  {"key":"topstitch_width","kind":"length","label":{"ko":"상침 간격","en":"Topstitch distance"},"unit":"cm","default":0.6,"min":0.2,"max":2.5,"step":0.05,"group":"stitch","order":2,"required":true}
 ],
 "derived":{"a":"sleeve_angle","ux":"sin(a)","uy":"cos(a)","nx":"-cos(a)","ny":"sin(a)","sleeve_body":"sleeve_length - cuff_height","side_hem_y":"if(hem_shape == 'curved', body_length - hem_curve_rise, body_length)","arm_scoop":"clamp((chest_half/2 - shoulder_width/2) * 0.4, 0.5, 3)","stand_top_y":"front_neck_drop - stand_height","button_pitch":"(body_length - last_button_from_hem - front_neck_drop - first_button_from_neck) / max(button_count - 1, 1)"},
 "points":{
  "HPS":{"x":"neck_width/2","y":"0"},
  "CFN":{"x":"0","y":"front_neck_drop"},
  "CBN":{"x":"0","y":"back_neck_drop"},
  "SP":{"x":"shoulder_width/2","y":"shoulder_drop"},
  "UA":{"x":"chest_half/2","y":"armhole_depth"},
  "HEM_S":{"x":"hem_half/2","y":"side_hem_y"},
  "HEM_C":{"x":"0","y":"body_length"},
  "CUFF_O":{"x":"SP.x + ux*sleeve_body","y":"SP.y + uy*sleeve_body"},
  "CUFF_I":{"x":"CUFF_O.x + nx*cuff_width","y":"CUFF_O.y + ny*cuff_width"},
  "CUFF_O2":{"x":"CUFF_O.x + ux*cuff_height","y":"CUFF_O.y + uy*cuff_height"},
  "CUFF_I2":{"x":"CUFF_I.x + ux*cuff_height","y":"CUFF_I.y + uy*cuff_height"},
  "STAND_CF":{"x":"0","y":"stand_top_y"},
  "COL_BACK":{"x":"HPS.x + 0.6","y":"-stand_height"},
  "COL_PT":{"x":"sin(collar_angle)*collar_point","y":"stand_top_y + cos(collar_angle)*collar_point"},
  "PLK_T":{"x":"placket_width/2","y":"front_neck_drop"},
  "PLK_B":{"x":"placket_width/2","y":"body_length"},
  "POC_TL":{"x":"pocket_from_cf","y":"pocket_from_hps"},
  "POC_TR":{"x":"pocket_from_cf + pocket_width","y":"pocket_from_hps"},
  "POC_BR":{"x":"pocket_from_cf + pocket_width","y":"pocket_from_hps + pocket_height - 1.5"},
  "POC_BM":{"x":"pocket_from_cf + pocket_width/2","y":"pocket_from_hps + pocket_height"},
  "POC_BL":{"x":"pocket_from_cf","y":"pocket_from_hps + pocket_height - 1.5"},
  "YOKE_C":{"x":"0","y":"yoke_depth"},
  "BCOL_BOT_C":{"x":"0","y":"-stand_height + collar_back_width"},
  "BCOL_BOT_S":{"x":"HPS.x + 1.6","y":"-stand_height + collar_back_width + 0.8"},
  "STAND_END":{"x":"placket_width/2","y":"stand_top_y"},
  "STAND_END_B":{"x":"placket_width/2","y":"front_neck_drop"},
  "TOP_C":{"x":"0","y":"-stand_height"},
  "ROLL_S":{"x":"HPS.x - 0.4","y":"-stand_height*0.5"},
  "YOKE_S":{"x":"xAtY('armhole_seam', yoke_depth)","y":"yoke_depth"},
  "PLT_T":{"x":"pleat_depth","y":"yoke_depth"},
  "PLT_B":{"x":"pleat_depth","y":"yoke_depth + 6"},
  "SPLK_B":{"x":"CUFF_O.x + (CUFF_I.x-CUFF_O.x)*0.35","y":"CUFF_O.y + (CUFF_I.y-CUFF_O.y)*0.35"},
  "SPLK_T":{"x":"SPLK_B.x - ux*sleeve_placket_length","y":"SPLK_B.y - uy*sleeve_placket_length"},
  "BCOL_TOP":{"x":"HPS.x + 0.8","y":"-stand_height"},
  "COL_SIDE":{"x":"HPS.x + 1.6","y":"1.0"}
 },
 "views":[
  {"view":"front","mirror":"x","paths":[
   {"id":"silhouette","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","CFN"],["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"],["L","SP"],["L","CUFF_O"],["L","CUFF_O2"],["L","CUFF_I2"],["L","CUFF_I"],["L","UA"],["L","HEM_S"],["C","P(HEM_S)+V(-HEM_S.x*0.35,(body_length-side_hem_y)*0.9)","P(HEM_C)+V(HEM_S.x*0.45,0)","HEM_C"]]},
   {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],["C","P(SP)+V(-arm_scoop*0.5,(UA.y-SP.y)*0.5)","P(UA)+V(-(UA.x-SP.x+arm_scoop)*0.6,0)","UA"]],"pairWith":"back.armhole_seam"},
   {"id":"armhole_topstitch","layer":"topstitch","offsetOf":{"pathId":"armhole_seam","distanceCm":"topstitch_width","side":"right"}},
   {"id":"cuff_seam","layer":"seam","segs":[["M","CUFF_O"],["L","CUFF_I"]]},
   {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],["C","P(HEM_S)+V(-HEM_S.x*0.35,(body_length-side_hem_y)*0.9)","P(HEM_C)+V(HEM_S.x*0.45,0)","HEM_C"]]},
   {"id":"hem_topstitch","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"edge_stitch*2","side":"right"}},
   {"id":"placket_seam","layer":"seam","segs":[["M","STAND_END_B"],["L","PLK_B"]]},
   {"id":"placket_topstitch","layer":"topstitch","offsetOf":{"pathId":"placket_seam","distanceCm":"edge_stitch*2","side":"right","trimTo":["silhouette","neck_seam"]}},
   {"id":"neck_seam","layer":"seam","segs":[["M","CFN"],["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"]]},
   {"id":"stand_end","layer":"outline","mirror":false,"segs":[["M","STAND_END_B"],["L","STAND_END"]]},
   {"id":"collar_leaf","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","STAND_CF"],["L","COL_PT"],["C","P(COL_PT)+V(1.5,-2.0)","P(COL_SIDE)+V(-0.3,2.0)","COL_SIDE"],["L","COL_BACK"],["C","P(COL_BACK)+V(-1.2,-0.5)","P(TOP_C)+V(HPS.x*0.6,0)","TOP_C"]]},
   {"id":"collar_roll","layer":"seam","segs":[["M","STAND_CF"],["C","P(STAND_CF)+V(1.2,-2.0)","P(ROLL_S)+V(-1.5,0.6)","ROLL_S"]]},
   {"id":"collar_outer_ref","layer":"guide","segs":[["M","STAND_CF"],["L","COL_PT"],["C","P(COL_PT)+V(1.5,-2.0)","P(COL_SIDE)+V(-0.3,2.0)","COL_SIDE"]]},
   {"id":"collar_topstitch","layer":"topstitch","offsetOf":{"pathId":"collar_outer_ref","distanceCm":"edge_stitch*2","side":"left","trimTo":["collar_leaf"]}},
   {"id":"pocket","layer":"outline","fill":"white","visibleIf":"pocket_enabled == 1","mirror":false,"segs":[["M","POC_TL"],["L","POC_TR"],["L","POC_BR"],["L","POC_BM"],["L","POC_BL"],["Z"]]},
   {"id":"pocket_hem","layer":"topstitch","visibleIf":"pocket_enabled == 1","mirror":false,"segs":[["M","P(POC_TL)+V(0,2)"],["L","P(POC_TR)+V(0,2)"]]}
  ],
   "closures":[{"type":"button","on":"CF","count":"button_count","first":"front_neck_drop + first_button_from_neck","last":"body_length - last_button_from_hem","diameterCm":"button_diameter","buttonhole":{"orientation":"param:buttonhole_orientation","side":"overlap"}},{"type":"button","on":"CF","count":"1","first":"front_neck_drop - stand_height/2","last":"front_neck_drop - stand_height/2","diameterCm":"button_diameter*0.9","buttonhole":{"orientation":"horizontal","side":"right"}}],
   "callouts":[{"id":"F01","target":"collar_leaf","text":{"ko":"칼라 끝 상침 0.15 cm","en":"Collar edge stitch 0.15 cm"},"star":true},{"id":"F02","target":"placket_seam","text":{"ko":"앞단 3.5 cm, 끝 상침","en":"Placket 3.5 cm, edge stitch"}},{"id":"F03","target":"cuff","text":{"ko":"커프스 높이 6 cm","en":"Cuff height 6 cm"}}]},
  {"view":"back","mirror":"x","paths":[
   {"id":"silhouette","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"],["L","SP"],["L","CUFF_O"],["L","CUFF_O2"],["L","CUFF_I2"],["L","CUFF_I"],["L","UA"],["L","HEM_S"],["C","P(HEM_S)+V(-HEM_S.x*0.35,(body_length-side_hem_y)*0.9)","P(HEM_C)+V(HEM_S.x*0.45,0)","HEM_C"]]},
   {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],["C","P(SP)+V(-arm_scoop*0.5,(UA.y-SP.y)*0.5)","P(UA)+V(-(UA.x-SP.x+arm_scoop)*0.6,0)","UA"]]},
   {"id":"cuff_seam","layer":"seam","segs":[["M","CUFF_O"],["L","CUFF_I"]]},
   {"id":"sleeve_placket","layer":"seam","segs":[["M","SPLK_B"],["L","SPLK_T"]]},
   {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],["C","P(HEM_S)+V(-HEM_S.x*0.35,(body_length-side_hem_y)*0.9)","P(HEM_C)+V(HEM_S.x*0.45,0)","HEM_C"]]},
   {"id":"hem_topstitch","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"edge_stitch*2","side":"right"}},
   {"id":"yoke_seam","layer":"seam","segs":[["M","YOKE_C"],["L","YOKE_S"]]},
   {"id":"yoke_topstitch","layer":"topstitch","offsetOf":{"pathId":"yoke_seam","distanceCm":"edge_stitch*2","side":"left","trimTo":["silhouette","armhole_seam"]}},
   {"id":"box_pleat","layer":"pleat","visibleIf":"box_pleat == 1","segs":[["M","PLT_T"],["L","PLT_B"]]},
   {"id":"back_collar","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","BCOL_BOT_C"],["L","BCOL_BOT_S"],["L","BCOL_TOP"],["C","P(BCOL_TOP)+V(-1.2,-0.5)","P(TOP_C)+V(HPS.x*0.6,0)","TOP_C"]]},
   {"id":"back_collar_ref","layer":"guide","segs":[["M","BCOL_BOT_C"],["L","BCOL_BOT_S"]]},
   {"id":"back_collar_topstitch","layer":"topstitch","offsetOf":{"pathId":"back_collar_ref","distanceCm":"edge_stitch*2","side":"left","trimTo":["back_collar"]}}
  ]}
 ],
 "poms":[
  {"code":"A","label":{"ko":"총장 (HPS에서)","en":"Body length from HPS"},"howToMeasure":{"ko":"HPS에서 밑단까지 수직","en":"From HPS straight down to hem"},"measure":{"type":"param","param":"body_length"},"view":"front"},
  {"code":"B","label":{"ko":"가슴 단면","en":"Chest width"},"howToMeasure":{"ko":"진동 아래 1 cm, 좌우 끝까지","en":"1 cm below armhole, edge to edge"},"measure":{"type":"straight","from":"UA","to":"UA'","axis":"x"},"view":"front"},
  {"code":"F","label":{"ko":"소매 길이","en":"Sleeve length"},"howToMeasure":{"ko":"어깨점에서 커프스 끝까지","en":"Shoulder point to cuff edge"},"measure":{"type":"param","param":"sleeve_length"},"view":"front"}
 ],
 "constraints":[
  {"id":"C1","expr":"hem_half >= chest_half - 10","severity":"warning","message":{"ko":"밑단이 가슴보다 10 cm 이상 좁습니다","en":"Hem is more than 10 cm narrower than chest"}},
  {"id":"C2","expr":"CUFF_I.x > UA.x","severity":"error","message":{"ko":"소매가 몸판과 겹칩니다. 소매 각도를 키우세요","en":"Sleeve overlaps body; increase sleeve angle"}},
  {"id":"C3","expr":"collar_back_width > stand_height + back_neck_drop","severity":"warning","message":{"ko":"뒤 칼라가 목 봉제선을 덮지 못합니다","en":"Back collar does not cover the neck seam"}},
  {"id":"C4","expr":"button_pitch >= button_diameter * 3","severity":"warning","message":{"ko":"단추 간격이 너무 좁습니다","en":"Button spacing too tight"}},
  {"id":"C5","expr":"shoulder_width/2 < chest_half/2 + 6","severity":"warning","message":{"ko":"어깨너비가 가슴에 비해 비정상적으로 넓습니다","en":"Shoulder unusually wide vs chest"}}
 ]
}
```

### D-2. tshirt_basic.json

```json
{
 "id":"tshirt_basic","version":"1.0.0","category":"tshirt","units":"cm","label":{"ko":"기본 반팔 티셔츠 (예시)","en":"Basic short-sleeve T-shirt (example)"},
 "params":[
  {"key":"body_length","kind":"length","label":{"ko":"총장","en":"Body length"},"unit":"cm","default":68,"min":40,"max":110,"step":0.1,"group":"body","order":1,"required":true,"pomCode":"A"},
  {"key":"chest_half","kind":"length","label":{"ko":"가슴 단면","en":"Chest width (1/2)"},"unit":"cm","default":50,"min":30,"max":90,"step":0.1,"group":"body","order":2,"required":true,"pomCode":"B"},
  {"key":"hem_half","kind":"length","label":{"ko":"밑단 단면","en":"Hem width (1/2)"},"unit":"cm","default":50,"min":30,"max":95,"step":0.1,"group":"body","order":3,"required":true,"pomCode":"C"},
  {"key":"hem_height","kind":"length","label":{"ko":"밑단 접어박기 폭","en":"Hem height"},"unit":"cm","default":2.5,"min":1,"max":5,"step":0.1,"group":"body","order":4,"required":true,"pomCode":"D"},
  {"key":"shoulder_width","kind":"length","label":{"ko":"어깨너비","en":"Shoulder width"},"unit":"cm","default":44,"min":30,"max":70,"step":0.1,"group":"shoulder","order":1,"required":true,"pomCode":"E"},
  {"key":"shoulder_drop","kind":"length","label":{"ko":"어깨 처짐","en":"Shoulder drop"},"unit":"cm","default":4,"min":0,"max":10,"step":0.1,"group":"shoulder","order":2,"required":true},
  {"key":"armhole_depth","kind":"length","label":{"ko":"진동 깊이 (HPS 기준 수직)","en":"Armhole depth (from HPS)"},"unit":"cm","default":21,"min":14,"max":35,"step":0.1,"group":"shoulder","order":3,"required":true,"pomCode":"F"},
  {"key":"sleeve_length","kind":"length","label":{"ko":"소매 길이","en":"Sleeve length"},"unit":"cm","default":20,"min":5,"max":40,"step":0.1,"group":"sleeve","order":1,"required":true,"pomCode":"G"},
  {"key":"sleeve_angle","kind":"angle","label":{"ko":"소매 각도 (도식 표현용)","en":"Sleeve angle (drawing only)"},"unit":"deg","default":55,"min":30,"max":80,"step":1,"group":"sleeve","order":2,"required":true},
  {"key":"sleeve_opening_half","kind":"length","label":{"ko":"소매부리 단면","en":"Sleeve opening (1/2)"},"unit":"cm","default":17,"min":10,"max":30,"step":0.1,"group":"sleeve","order":3,"required":true,"pomCode":"H"},
  {"key":"sleeve_hem_height","kind":"length","label":{"ko":"소매단 접어박기 폭","en":"Sleeve hem height"},"unit":"cm","default":2.5,"min":1,"max":5,"step":0.1,"group":"sleeve","order":4,"required":true},
  {"key":"neck_width","kind":"length","label":{"ko":"목너비 (HPS-HPS)","en":"Neck width (HPS to HPS)"},"unit":"cm","default":18,"min":12,"max":30,"step":0.1,"group":"neck","order":1,"required":true,"pomCode":"I"},
  {"key":"front_neck_drop","kind":"length","label":{"ko":"앞목 깊이","en":"Front neck drop"},"unit":"cm","default":9,"min":4,"max":20,"step":0.1,"group":"neck","order":2,"required":true,"pomCode":"J"},
  {"key":"back_neck_drop","kind":"length","label":{"ko":"뒷목 깊이","en":"Back neck drop"},"unit":"cm","default":2.5,"min":0.5,"max":8,"step":0.1,"group":"neck","order":3,"required":true,"pomCode":"K"},
  {"key":"neck_rib","kind":"length","label":{"ko":"넥 립 폭","en":"Neck rib width"},"unit":"cm","default":2,"min":1,"max":4,"step":0.1,"group":"neck","order":4,"required":true,"pomCode":"L"},
  {"key":"coverstitch_gauge","kind":"length","label":{"ko":"커버스티치 간격","en":"Coverstitch gauge"},"unit":"cm","default":0.64,"min":0.3,"max":1.0,"step":0.01,"group":"stitch","order":1,"required":true}
 ],
 "derived":{"a":"sleeve_angle","ux":"sin(a)","uy":"cos(a)","nx":"-cos(a)","ny":"sin(a)","arm_scoop":"clamp((chest_half/2 - shoulder_width/2)*0.4, 0.5, 3)"},
 "points":{
  "HPS":{"x":"neck_width/2","y":"0"},
  "CFN":{"x":"0","y":"front_neck_drop"},
  "CBN":{"x":"0","y":"back_neck_drop"},
  "SP":{"x":"shoulder_width/2","y":"shoulder_drop"},
  "UA":{"x":"chest_half/2","y":"armhole_depth"},
  "HEM_S":{"x":"hem_half/2","y":"body_length"},
  "HEM_C":{"x":"0","y":"body_length"},
  "SL_O":{"x":"SP.x + ux*sleeve_length","y":"SP.y + uy*sleeve_length"},
  "SL_I":{"x":"SL_O.x + nx*sleeve_opening_half","y":"SL_O.y + ny*sleeve_opening_half"}
 },
 "views":[
  {"view":"front","mirror":"x","paths":[
   {"id":"silhouette","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","CFN"],["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"],["L","SP"],["L","SL_O"],["L","SL_I"],["L","UA"],["L","HEM_S"],["L","HEM_C"]]},
   {"id":"back_neck_inside","layer":"outline","segs":[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"]]},
   {"id":"back_rib_inside","layer":"seam","offsetOf":{"pathId":"back_neck_inside","distanceCm":"neck_rib","side":"right","trimTo":["silhouette"]}},
   {"id":"front_neck_ref","layer":"guide","segs":[["M","CFN"],["C","P(CFN)+V(neck_width/2*0.55,0)","P(HPS)+V(0,front_neck_drop*0.55)","HPS"]]},
   {"id":"front_rib_seam","layer":"seam","offsetOf":{"pathId":"front_neck_ref","distanceCm":"neck_rib","side":"right"}},
   {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],["C","P(SP)+V(-arm_scoop*0.5,(UA.y-SP.y)*0.5)","P(UA)+V(-(UA.x-SP.x+arm_scoop)*0.6,0)","UA"]]},
   {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],["L","HEM_C"]]},
   {"id":"hem_stitch_1","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height","side":"right"}},
   {"id":"hem_stitch_2","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height - coverstitch_gauge","side":"right"}},
   {"id":"sleeve_hem_ref","layer":"guide","segs":[["M","SL_O"],["L","SL_I"]]},
   {"id":"sleeve_stitch_1","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height","side":"right"}},
   {"id":"sleeve_stitch_2","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height - coverstitch_gauge","side":"right"}}
  ]},
  {"view":"back","mirror":"x","paths":[
   {"id":"silhouette","layer":"outline","fill":"white","joinMirror":true,"segs":[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"],["L","SP"],["L","SL_O"],["L","SL_I"],["L","UA"],["L","HEM_S"],["L","HEM_C"]]},
   {"id":"back_neck_ref","layer":"guide","segs":[["M","CBN"],["C","P(CBN)+V(neck_width/2*0.6,0)","P(HPS)+V(0,back_neck_drop*0.5)","HPS"]]},
   {"id":"back_rib_seam","layer":"seam","offsetOf":{"pathId":"back_neck_ref","distanceCm":"neck_rib","side":"right"}},
   {"id":"armhole_seam","layer":"seam","segs":[["M","SP"],["C","P(SP)+V(-arm_scoop*0.5,(UA.y-SP.y)*0.5)","P(UA)+V(-(UA.x-SP.x+arm_scoop)*0.6,0)","UA"]]},
   {"id":"hem_ref","layer":"guide","segs":[["M","HEM_S"],["L","HEM_C"]]},
   {"id":"hem_stitch_1","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height","side":"right"}},
   {"id":"hem_stitch_2","layer":"topstitch","offsetOf":{"pathId":"hem_ref","distanceCm":"hem_height - coverstitch_gauge","side":"right"}},
   {"id":"sleeve_hem_ref","layer":"guide","segs":[["M","SL_O"],["L","SL_I"]]},
   {"id":"sleeve_stitch_1","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height","side":"right"}},
   {"id":"sleeve_stitch_2","layer":"topstitch","offsetOf":{"pathId":"sleeve_hem_ref","distanceCm":"sleeve_hem_height - coverstitch_gauge","side":"right"}}
  ]}
 ],
 "poms":[
  {"code":"A","label":{"ko":"총장 (HPS에서)","en":"Body length from HPS"},"howToMeasure":{"ko":"HPS에서 밑단까지 수직","en":"From HPS straight down to hem"},"measure":{"type":"param","param":"body_length"},"view":"front"},
  {"code":"B","label":{"ko":"가슴 단면","en":"Chest width"},"howToMeasure":{"ko":"진동 아래 2.5 cm에서 좌우 끝까지","en":"2.5 cm below armhole, edge to edge"},"measure":{"type":"param","param":"chest_half"},"view":"front"},
  {"code":"I","label":{"ko":"목너비","en":"Neck width"},"howToMeasure":{"ko":"HPS에서 HPS까지 직선","en":"HPS to HPS straight"},"measure":{"type":"straight","from":"HPS","to":"HPS'","axis":"x"},"view":"front"}
 ],
 "constraints":[
  {"id":"C1","expr":"SL_I.x > UA.x","severity":"error","message":{"ko":"소매가 몸판과 겹칩니다. 소매 각도를 키우세요","en":"Sleeve overlaps body; increase sleeve angle"}},
  {"id":"C2","expr":"neck_rib < front_neck_drop - 1","severity":"warning","message":{"ko":"넥 립이 앞목 깊이에 비해 너무 넓습니다","en":"Neck rib too wide for front neck drop"}},
  {"id":"C3","expr":"sleeve_opening_half <= dist(SP, UA) + 3","severity":"warning","message":{"ko":"소매부리가 진동보다 넓습니다","en":"Sleeve opening wider than armhole"}}
 ]
}
```
