import sys,json; sys.path.insert(0,'.'); import render_v21 as RR
S='shirt_basic_v21.json'; T='tshirt_basic_v21.json'
combos=[
 (S,'shirt_A_default',{} ,'A 기본값'),
 (S,'shirt_B_buttondown_flap_round',{'collar_type':'button_down','pocket_type':'patch_flap','pocket_corner':'round','pocket_flap_button':1,'cuff_shape':'round','cuff_pleat_count':0,'bartack_points':['pocket_corners','sleeve_placket_top']},'B 버튼다운·플랩포켓·라운드 커프스·턱 0·바택'),
 (S,'shirt_C_hidden_nopocket_angled_men',{'placket_type':'hidden','pocket_enabled':0,'cuff_shape':'angled','cuff_button_count':2,'overlap':'left_over_right','bartack_points':['hidden_placket_tacks']},'C 히든플라켓·포켓 없음·각진 커프스 2단추·남성 여밈'),
 (S,'shirt_D_band_french_2pockets_darts_vent_loop',{'collar_type':'band','placket_type':'french_front','pocket_side':'both','pocket_corner':'angled','waist_dart':'front_back','dart_length':10,'side_vent_length':6,'back_length_extra':3,'locker_loop':1,'bartack_points':['side_vent_top','pocket_corners'],'artwork_enabled':1,'artwork_view':'back','spare_button_count':2},'D 밴드칼라·프렌치 앞단·양쪽 포켓·다트·트임·루프·아트워크'),
 (S,'shirt_E_square_pocket_square_cuff',{'pocket_corner':'square','cuff_shape':'square','cuff_pleat_count':1},'E 스퀘어 포켓·스퀘어 커프스·턱 1'),
 (T,'tee_A_default',{},'T-A 기본값 (립)'),
 (T,'tee_B_binding_tape_art',{'neck_trim_type':'binding','back_neck_tape':1,'artwork_enabled':1},'T-B 바인딩·뒷목 테이프·아트워크'),
 (T,'tee_C_facing',{'neck_trim_type':'self_fabric_facing','back_neck_tape':1},'T-C 자체원단 페이싱'),
]
for tp,fn,ov,ti in combos:
    e=RR.sheet(tp,ov,f'render/{fn}.svg',ti)
    RR.detail_sheet(tp,ov,f'render/{fn}_details.svg',ti+' · 디테일 1:2')
    print(fn, e.check(), e.input_violations())
