"""field_definitions_v21.json = base/field_definitions_v2.json (103 rows, unchanged copy) + detail rows. 2026-10-28 KST.
Adds keys to every row: mvp (bool|null = not decided in this patch), options (enum list|null), item_schema (object|null), change ('new'|'retyped'|null)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
rows=json.load(open(os.path.join(H,'base','field_definitions_v2.json')))
def O(v,ko,en,**k): d={"value":v,"label":{"ko":ko,"en":en}}; d.update(k); return d
def row(key,leg,step,ko,en,dt,req,ds,role,mvp,options=None,item=None,validation=None,note=None,change='new'):
    return {"org_id":None,"field_key":key,"legacy_id":leg,"step":step,"label":{"ko":ko,"en":en},"data_type":dt,"required":req,
            "default_status":ds,"author_role":role,"validation":validation,"include_in_export":True,"sort_order":None,
            "note":note,"mvp":mvp,"options":options,"item_schema":item,"change":change}
for r in rows: r.update({"mvp":None,"options":None,"item_schema":None,"change":None})
by={r['legacy_id']:r for r in rows}
DS_TYPES=[O('collar',"칼라","Collar"),O('band',"밴드","Band"),O('placket',"앞단","Placket"),O('buttonhole',"단추구멍","Buttonhole"),O('button',"단추","Button"),
          O('pocket',"포켓","Pocket"),O('flap',"플랩","Flap"),O('cuff',"커프스","Cuff"),O('sleeve_placket',"소매 트임","Sleeve placket"),O('pleat',"주름(턱)","Pleat"),
          O('yoke',"요크","Yoke"),O('dart',"다트","Dart"),O('vent',"트임","Vent"),O('loop',"루프","Loop"),O('bartack',"바택(통크)","Bartack"),
          O('label',"라벨","Label"),O('artwork',"아트워크","Artwork"),O('neck_trim',"넥 트림","Neck trim"),O('hem',"밑단","Hem"),O('topstitch',"상침","Topstitch"),O('spare_button',"여유 단추","Spare button")]
new=[
 ('F04-07', row("flat.detail_specs","F04-08",4,"디테일 사양표","Detail spec table","detail_spec[] (jsonb)","required","factory_proposal","D/TS",True,options=DS_TYPES,
   item={"id":"DS + 2자리","callout_id":"F/B/D + 2자리 (DR-28: 1:1, 표시 조건 같음)","type":"enum options","view":"front|back|detail","variant":"string (선택 파라미터 값, 예: collar_type)",
         "params":"param key[] (도식 입력과 같은 값 참조, 복사 금지)","size":"{lengthCm?,widthCm?,heightCm?} 식","position":"{ref: HPS|CF|CB|SP|seam id, dxCm, dyCm}",
         "seam_required":"bool → construction.area_and_operation 행 필요","bom_required":"bool → bom.* 행 필요","grain":"null|straight|cross|bias (F08-09)",
         "status":"template_default|user_set|factory_proposal|confirmed","source":"template_default|user|factory"},
   validation="DR-28: 표시 중인 DetailSpec마다 표시 중인 콜아웃 1개. seam_required면 C 행 1개 이상, bom_required면 BOM 행 1개 이상",
   note={"ko":"도식 템플릿 detailSpecs에서 자동 생성 → 사용자가 수정. 값은 파라미터 참조라 도식과 어긋나지 않음"})),
 ('F04-08', row("flat.detail_views","F04-09",4,"디테일 확대 뷰","Detail close-up views","detail_view[] (DetailDef, v2.1 B-12)","required","confirmed","자동",True,
   options=[O(1,"1:1","1:1"),O(2,"1:2 (기본)","1:2 (default)"),O(5,"1:5","1:5"),O('auto',"자동 (가장 큰 맞는 배율)","Auto")],
   item={"id":"D + 2자리","label":"{ko,en}","source_view":"front|back","crop":"{kind: paths|rect, pathIds[], closureIds[], marginCm}","scale":"1|2|5|auto",
         "marker":"rect (본 도식에 같은 ID)","real_value_params":"param key[] (실제 cm 글자 표기)","required":"bool (DR-25)","visible_if":"식"},
   validation="DR-25 필수 디테일 생성, DR-29 칼라·커프스·포켓 기본 1:2",note={"ko":"P1-D 쪽. 본 도식과 같은 geometry를 잘라 씀"})),
 ('F06-14', row("bom.shrinkage","F06-15",6,"수축률 (경사·위사)","Shrinkage (warp / weft)","jsonb {warp_pct: decimal(5,2), weft_pct: decimal(5,2), method, wash_procedure, tested_at, report_asset}","conditional","on_hold","A/F",True,
   options=[O('iso5077_iso6330',"ISO 5077 + ISO 6330 (KS K ISO 5077)","ISO 5077 with ISO 6330"),O('aatcc135',"AATCC TM135","AATCC TM135"),O('aatcc150',"AATCC TM150 (완제품)","AATCC TM150 (garment)"),O('other',"기타 (직접 입력)","Other")],
   validation="부호: 음수 = 수축, 양수 = 늘어남 (ISO 5077 표기). 허용 한계값은 브랜드 기준 [확인 필요]",
   note={"ko":"원단(M) 행마다. 패턴 수축 보정의 입력. F06-13 원단 시험의 수축 항목을 구조화"})),
 ('F06-15', row("bom.button_spec","F06-16",6,"단추 사양","Button spec","button_spec[] (jsonb)","conditional","confirmed","D",True,
   options=[O('2_hole',"2구멍","2-hole"),O('4_hole',"4구멍","4-hole"),O('shank',"생크(다리)","Shank"),O('snap',"스냅","Snap")],
   item={"use":"front|band|button_down|cuff|flap|spare (템플릿 closures id)","ligne":"integer L (1 L = 0.635 mm)","diameter_mm":"computed = ligne × 0.635 (반올림 0.1)",
         "holes":"enum options","material":"polyester|shell|corozo|metal|wood|other","finish_colour":"string","qty_per_garment":"computed from closures (+ spare_button_count)",
         "attach":"cross|parallel|shank_wrap, thread ref (F08-06)","callout_ids":"string[]"},
   validation="diameter_mm ↔ 도식 button_diameter(cm×10) 차 ≤ 0.5 mm. 단추구멍 길이 = 지름 + bh_extra_cm (DR-12)",
   note={"ko":"F06-07 규격의 단추 부분을 구조화. 단추 수는 도식에서 셈"})),
 ('F08-08', row("construction.grain_map","F08-09",8,"식서 방향 (부위별)","Grain line by piece","jsonb[] {piece, grain, note}","conditional","factory_proposal","TS/F",True,
   options=[O('straight',"식서 (경사)","Straight grain"),O('cross',"푸서 (위사)","Cross grain"),O('bias',"바이어스 45°","Bias")],
   item={"piece":"front|back|sleeve|yoke|collar|band|cuff|pocket|flap|placket|binding|other","grain":"enum options","note":"text_i18n (예: 체크 요크 바이어스)"},
   validation="binding(바이어스 테이프)은 bias 권장 경고 [관행]",note={"ko":"DetailSpec.grain과 같은 값. 체크·스트라이프 패턴 매칭(F07-06)과 함께 확인"})),
 ('F08-09', row("construction.bartack","F08-10",8,"바택(통크) 위치·길이","Bartacks","jsonb {positions[], length_cm, stitch_type, stitches}","conditional","factory_proposal","D/F",True,
   options=[O('pocket_corners',"포켓 입구 양끝","Pocket mouth corners"),O('sleeve_placket_top',"소매 트임 끝","Sleeve placket top"),O('side_vent_top',"옆트임 끝","Side vent top"),O('hidden_placket_tacks',"히든 앞단 단추 사이","Hidden placket tacks"),O('other',"기타","Other")],
   validation="positions = 도식 bartack_points 값. stitch_type 기본 'ISO 4915 304 (지그재그)', length 기본 0.64 cm (1/4 in) [출처: knit construction standard]",
   note={"ko":"도식에 지그재그 기호로 그려짐 (DR-30)"})),
]
retype={
 'F04-05':dict(data_type="enum",options=[O('right_over_left',"착용자 오른쪽이 위 (여성 관행)","Right over left (women's convention)"),O('left_over_right',"착용자 왼쪽이 위 (남성 관행)","Left over right (men's convention)")],
               validation="도식 파라미터 overlap과 같은 값 (DR-10 수정안). 기본값은 성별 관행, 사용자 변경 가능",mvp=True,change='retyped'),
 'F04-07':dict(note={"ko":"\"SCALE 1:10\" + 디테일 \"1:D\" (v2.1). 기존 문구 \"비율 도식, 실척 아님\"은 v2.1 수정안 기준으로 교체 필요 [확인: 다른 작업자 범위]"},change='note'),
 'F07-05':dict(data_type="jsonb {detail_spec_id, technique, asset, width_cm, height_cm, position{ref,dx_cm,dy_cm}, colours[]}",
               options=[O('embroidery',"자수","Embroidery"),O('screen_print',"실크 스크린","Screen print"),O('dtf',"DTF 전사","DTF transfer"),O('heat_transfer',"열전사","Heat transfer"),O('applique',"아플리케","Appliqué"),O('other',"기타","Other")],
               validation="width/height/position은 DetailSpec(type=artwork)이 참조하는 도식 파라미터(artwork_*)와 같은 값",mvp=True,change='retyped'),
 'F08-05':dict(data_type="topstitch_spec[] {area_callout_id, rows, width_cm, gauge_cm, needle}",
               options=[O('single',"외침 (1줄)","Single needle"),O('double',"쌍침 (2줄)","Twin needle (2 rows)"),O('edge_plus_quarter',"끝상침 + 0.6 cm","Edge + 1/4 in"),O('triple',"3줄","Triple")],
               validation="width_cm = 도식 edge_stitch 등 파라미터 참조. 쌍침 gauge > 0",mvp=True,change='retyped'),
 'F08-06':dict(data_type="thread_spec[] {use_area[], type, tex, ticket, colour_mode, colour_code}",
               options=[O('core_spun_poly',"코어스펀 폴리","Core-spun polyester"),O('spun_poly',"스펀 폴리","Spun polyester"),O('filament_poly',"필라멘트 폴리","Filament polyester"),O('cotton',"면사","Cotton"),O('bonded_nylon',"본딩 나일론","Bonded nylon"),O('other',"기타","Other")],
               item_schema={"use_area":"construction 행 id / callout id[]","type":"enum options","tex":"integer Tex","ticket":"string (예: 120)","colour_mode":"match_fabric|contrast","colour_code":"string"},
               validation="tex 또는 ticket 중 하나 필수. 값 범위는 공장 제안 [확인 필요]",mvp=True,change='retyped'),
 'F09-01':dict(data_type="label_spec[]",
               options=[O('main',"메인 라벨","Main label"),O('size',"사이즈 라벨","Size label"),O('care',"케어 라벨","Care label"),O('composition',"혼용률 라벨","Composition label"),O('origin',"원산지","Origin"),O('hang_tag',"행택","Hang tag"),O('loop_label',"루프 라벨","Loop label")],
               item_schema={"type":"enum options","position":"cb_neck|back_yoke|left_side_seam_inside|hem_inside|other","offset_cm":"{dx,dy} from position","attach":"sewn_4side|sewn_2side_fold|in_seam|heat_transfer|printed",
                     "size_cm":"{w,h}","callout_id":"string (DetailSpec type=label)","asset":"asset"},
               validation="케어·혼용률 라벨 필수 여부는 판매국 규칙(19-3)",mvp=True,change='retyped'),
}
retype['F05-04']=dict(validation="템플릿 softRange(출처 범위) 밖이면 RANGE_<key> 경고만, 그림은 입력값대로",
  note={"ko":"추정 표시, 사용자 확정. 기준 사이즈 시작값 = 템플릿 기본값. 티셔츠 1.2.0 정핏 기본: 총장 72→58.5(TS-A), 가슴 단면 56→44.0(TS-B, 니트라 여유 0 허용), 밑단 단면 56→48.5(TS-C, n=15 적음), 어깨너비 50→38.6(TS-E), 소매 길이 22→18.3(TS-G), 소매부리 19→16.0(TS-H, n=14) — pom_defaults_women_v1.csv 중앙값 (Arbe 결정 2026-10-28). ★-3 실측 표본(_v2/research/tee_fit_sources.csv, 여성 M/66, 가슴 단면 41~47): 밑단 단면 48.5→42.0(n=62, P10~P90 38.1~45.7, A라인 해소), 목너비 19→18.9(기본 크루 n=5·전체 n=14, 18.8~25.8, 측정 기준 [확인 필요]), 진동 직선 24→19.8(무신사 암홀=SP→겨드랑 직선 n=25, 18.3~21.0), 소매통 22→16.4(n=33, 15.1~17.4, 측정 위치 [확인 필요]). 수직 진동 깊이 = shoulder_drop + √(진동 직선² − ((가슴 단면 − 어깨너비)/2)²) = 23.62"},change='note')
for k,v in retype.items(): by[k].update(v)
out=list(rows)
for after,nr in new:   # anchors may be rows added just before (F04-08 -> F04-09)
    i=[r['legacy_id'] for r in out].index(after); out.insert(i+1,nr)
for i,r in enumerate(out,1): r['sort_order']=i
json.dump(out,open(os.path.join(H,'field_definitions_v21.json'),'w'),ensure_ascii=False,indent=1)
print(len(out),'rows; new',len(new),'retyped/noted',len(retype))
# format check
keys=set(rows[0])
for r in out:
    assert set(r)==keys,(r['field_key'],set(r)^keys)
    assert r['label']['ko'] and r['label']['en']
    for o in r['options'] or []: assert o['label']['ko'] and o['label']['en']
    assert r['required'] in('required','conditional','optional') and r['default_status'] in('confirmed','factory_proposal','on_hold','not_applicable')
print('format ok; legacy ids unique', len({r['legacy_id'] for r in out})==len(out))
