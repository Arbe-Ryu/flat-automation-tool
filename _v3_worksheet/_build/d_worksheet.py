# -*- coding: utf-8 -*-
# 작업지시서 템플릿 v1. 모든 필드는 PRD 6장 103필드(field_key)의 값 또는 하위 구조 (AD-09, 새 필드 ID 없음)
VERSION = "1.0.0"
REQ = {"R":"필수","C":"조건부","O":"선택","A":"자동"}

# (id, ko, en, type, req, example, 현장 용어, field_key(+하위경로), pdf 칸[])
S = []
def sec(sid, ko, en, pages, fields, note=""):
    S.append(dict(id=sid, ko=ko, en=en, pages=pages, fields=fields, note=note))

sec("S01","표지·기본 정보","Cover & basic information",["P0","전 쪽 표제부"],[
 ("ws.h.brand","브랜드","Brand","string","R","ARBE","브랜드","brief.brand",["P0.HDR.r1c1","*.TB"]),
 ("ws.h.season","시즌","Season","string","R","26FW","시즌","brief.season",["P0.HDR.r1c2","*.TB"]),
 ("ws.h.style_no","품번","Style No.","string(regex)","R","AR26W-SH001","품번","brief.style_no",["P0.HDR.r1c3","*.TB"]),
 ("ws.h.style_name","품명","Style name","text_i18n","R","옥스퍼드 버튼다운 셔츠","품명","brief.style_name",["P0.HDR.r1c4","*.TB"]),
 ("ws.h.category","복종·아이템","Category","enum+string","R","상의 / 셔츠","복종 [확인 필요]","brief.category",["P0.HDR.r1c5"]),
 ("ws.h.version","버전","Version","version","A","v1.0 초안","차수","brief.version",["P0.HDR.r1c6","*.TB"]),
 ("ws.h.sample_no","의뢰번호","Sample request No.","string(auto)","A","SR-0001","—","sample.sample_request_no",["P0.HDR.r2c1"]),
 ("ws.h.stage","샘플 단계·회차","Sample stage & round","enum+integer","R","프로토 1차","1차 샘플","sample.stage_and_round",["P0.HDR.r2c2"]),
 ("ws.h.gender","성별·연령","Gender & age group","enum","R","여성 성인","여성복","brief.gender_and_age_group",["P0.HDR.r2c3"]),
 ("ws.h.size_system","사이즈 체계","Size system","enum","R","KR (한국 호칭)","호칭","size.size_system",["P0.HDR.r2c4"]),
 ("ws.h.base_size","기준 사이즈","Base size","string","R","66 (M)","기준 사이즈","size.base_size",["P0.HDR.r2c4"]),
 ("ws.h.size_range","사이즈 범위","Size range","string[]","R","55, 66, 77","사이즈","size.size_range",["P0.HDR.r2c5","P0.SPEC.head"]),
 ("ws.h.fit","핏","Fit","enum fitted|regular|oversized","R","정핏 (기본)","정핏","size.fit_and_ease",["P0.HDR.r2c6"]),
 ("ws.h.shell","겉감","Shell fabric","string","R","면 옥스퍼드","원단","bom.description_and_ref[class=shell][0]",["P0.HDR.r3c1"]),
 ("ws.h.shell_comp","겉감 혼용률·중량","Shell composition & weight","fiber[]+GSM","R","면 100 %, [확인 필요] g/m²","혼용률","bom.composition_weight[class=shell][0]",["P0.HDR.r3c2"]),
 ("ws.h.colourway","컬러","Colourway","string","R","WH (화이트)","칼라","colour.colourway",["P0.HDR.r3c3"]),
 ("ws.h.factory","공장·담당","Factory & contact","string","R","[입력]","공장","sample.factory_contact",["P0.HDR.r3c4"]),
 ("ws.h.market","판매국","Target market","string[] ISO","R","KR","—","brief.target_market",["P0.HDR.r3c5"]),
 ("ws.h.due","납기","Due date","date","R","2026-11-20","납기","sample.dates.due",["P0.HDR.r3c6"]),
 ("ws.h.pattern_maker","패턴 담당","Pattern maker","string","R","[입력]","패턴사","grading.pattern_maker",["P0.HDR.r4c1"]),
 ("ws.h.measuring","측정 상태","Measuring condition","enum[]","R","평평하게 놓고, 단추 잠금","—","pom.measuring_condition",["P0.HDR.r4c2"]),
 ("ws.h.stretch","신축성","Stretch class","enum","R","없음 (우븐)","—","size.stretch_class",["P0.HDR.r4c3"]),
 ("ws.h.origin","제조국","Country of origin","ISO alpha-2","R","KR","—","label.origin_and_responsible_party.country",["P0.HDR.r4c4"]),
 ("ws.h.scale","축척","Scale note","computed","A","MAIN 1:20 · P1 1:10 · D 1:2","—","flat.scale_note",["P0.HDR.r4c5"]),
 ("ws.h.state","문서 상태","Document state","enum draft|issued","A","초안","—","brief.version.state (로컬)",["P0.HDR.r4c6","*.WM"]),
 ("ws.h.doc_date","작성일","Issue date","date","A","2026-10-31","작성일","issue.sign_off[0].date (D20)",["P0.SIGN","*.TB"]),
 ("ws.h.source","디자인 원본 (파일명만)","Design source (file name only)","string[] 파일명 (이미지 저장 안 함, D1)","R","front.jpg","디자인","design.design_source_file.filename",["P10.SRC"]),
 ("ws.h.input_type","입력 종류","Input type","enum flat|flatlay|worn","R","플랫레이 사진","—","design.input_type",["P10.SRC"]),
 ("ws.h.preview","미리보기 (저장 SVG)","Preview (stored SVG)","svg (엔진 도식 앞 뷰 축소)","A","(엔진 SVG)","—","flat.front_and_back_flat.front.svg",["P10.SRC"]),
])

sec("S02","도식","Flats (front, back, detail)",["P0","P1","P1-D"],[
 ("ws.f.front","앞 도식","Front flat","flat(svg+geometry)","R","(엔진 출력)","앞판 도식","flat.front_and_back_flat.front",["P0.DETAIL.L","P1.VIEW.F"]),
 ("ws.f.back","뒤 도식","Back flat","flat(svg+geometry)","R","(엔진 출력, 사진 없으면 '뒤: 추정')","뒤판 도식","flat.front_and_back_flat.back",["P0.DETAIL.R","P1.VIEW.B"]),
 ("ws.f.seams","재봉선 목록","Seam lines","seam_line[] (taxonomy SEAM_RECORD)","R","S01 어깨 HPS→SP …","봉제선","flat.front_and_back_flat.geometry.seams",["P1.VIEW","P1.LEG","P3.SEAM"]),
 ("ws.f.details","디테일 확대도","Detail views","detail_view[]","R","D01 칼라 1:2","확대도","flat.side_detail_inside.detail_views",["P1-D.*"]),
 ("ws.f.inside","안쪽 도식","Inside view","flat","C","안감·안단 구조 (있을 때)","안쪽","flat.side_detail_inside.inside",["P1-D.*"]),
 ("ws.f.callouts","콜아웃","Callouts","callout[]","R","F01 칼라 · B03 요크","지시","flat.callouts",["P0.DETAIL","P1.CO.L","P1.CO.R"]),
 ("ws.f.defining","정의적 특징 ★","Defining features","jsonb[]","R","★ BD 칼라 단추 2개","포인트","design.defining_features",["P0.NOTE(1)","P1.CO"]),
 ("ws.f.closure_dir","여밈 방향","Closure direction","enum","C","right_over_left (여성)","여밈","flat.closure_direction",["P1.DS","P0.NOTE"]),
 ("ws.f.asym","의도된 비대칭","Intentional asymmetry","boolean+text","C","왼가슴 포켓만","—","flat.intentional_asymmetry",["P1.DS"]),
 ("ws.f.grain","식서 방향","Grain map","grain_map[]","R","요크 = 푸서 [확인 필요]","식서·바이어스","flat.front_and_back_flat.grain_map",["P1.DS.grain","P2.CUT"]),
 ("ws.f.linked","연결 ID","Linked IDs","string[]","R","F01↔DS01↔C03","—","flat.linked_ids",["(화면)"]),
 ("ws.f.legend","표시 범례","Legend","computed","A","회색 기울임 + '추정' = 추정 값 · △추정 = 추론 재봉선","—","flat.scale_note.legend",["P1.LEG","P1-D.LEG"]),
])

sec("S03","디테일 사양표","Detail specification table (DR-28)",["P1","P1-T"],[
 ("ws.d.id","DS 번호","DS id","string DSnn","A","DS01","—","flat.callouts.detail_specs[].id",["P1.DS.c1"]),
 ("ws.d.callout","콜아웃","Callout","string F/B/D+2","R","F01","—","flat.callouts.detail_specs[].calloutId",["P1.DS.c2"]),
 ("ws.d.part","부위·유형","Part & type","taxonomy id","R","neck_collar / collar.button_down","에리","flat.callouts.detail_specs[].type+variant",["P1.DS.c3"]),
 ("ws.d.position","위치","Position (anchor + dx, dy)","jsonb","C","CF 기준 dx 6, HPS 아래 dy 20 cm","위치","flat.callouts.detail_specs[].position",["P1.DS.c4"]),
 ("ws.d.size","크기","Size","jsonb cm","C","12 × 13.5 cm","—","flat.callouts.detail_specs[].size",["P1.DS.c5"]),
 ("ws.d.count_dir","수·방향·좌우","Count, direction, side","jsonb","C","2개 · 세로 · 착용자 왼쪽","—","flat.callouts.detail_specs[].count/direction/side",["P1.DS.c6"]),
 ("ws.d.technique","처리·기법","Finish / technique","text_i18n","C","끝상침 0.15 cm","—","flat.callouts.detail_specs[].technique",["P1.DS.c7"]),
 ("ws.d.links","BOM·봉제 연결","Linked BOM & seams","string[]","C","B03 · C05","—","flat.callouts.detail_specs[].bomItemIds+seamSpecIds",["P1.DS.c8"]),
 ("ws.d.vis","판독","Visibility","enum confirmed|inferred","A","inferred (IR-SH-01)","—","flat.callouts.detail_specs[].visibility (+rule_id)",["P1.DS.c9"]),
], "사양표 1행 = 콜아웃 1개 (DR-28). 수치는 파라미터 참조만 (복사 금지)")

sec("S04","치수표","Measurement spec (POM, sizes, tolerance)",["P0","P4"],[
 ("ws.m.code","코드","POM code","string A~Z","R","A","—","pom.pom_list[].code",["P0.SPEC.c1","P4.POM.c1"]),
 ("ws.m.name","측정 부위","Point of measure","text_i18n","R","총장 (HPS에서)","총장","pom.pom_list[].label",["P0.SPEC.c2","P4.POM.c2"]),
 ("ws.m.tol","공차","Tolerance ±","decimal(4,2) cm","R","[확인 필요] (D08)","공차","pom.tolerance",["P0.SPEC.c3","P4.POM.c3"]),
 ("ws.m.base","기준 사이즈 값","Base size value","decimal(6,2) cm","R","76.0","—","pom.base_size_value",["P0.SPEC.base","P4.POM.base"]),
 ("ws.m.sizes","사이즈별 값","Graded values","computed","A","기준 ± 편차","—","pom.base_size_value + grading.grade_rules",["P0.SPEC.sz*","P4.POM.sz*"]),
 ("ws.m.grade","편차","Grade rule Δ","jsonb","C","[확인 필요]","편차","grading.grade_rules",["P0.SPEC.grd","P4.POM.grd"]),
 ("ws.m.fixed","고정 치수","Fixed POM","boolean","C","칼라 밴드 높이 = 고정","고정","grading.fixed_poms",["P0.SPEC.grd","P4.POM.grd"]),
 ("ws.m.htm","측정 방법","How to measure","text_i18n","R","HPS에서 밑단까지 수직","재는 법","pom.how_to_measure",["P0.SPEC.htm","P4.POM.htm"]),
 ("ws.m.inch","inch 환산","Inch conversion","computed","C","29.9\"","—","pom.inch_conversion",["P4.POM.in"]),
 ("ws.m.pair","맞봉제선 길이 확인","Seam pairing check","computed","A","앞·뒤 진동 차 0.3 cm","—","pom.seam_pairing_check",["P4.CHK"]),
 ("ws.m.ref","기준 치수","Reference measurement","ReferenceMeasure","R","총장 A = 76.0 (사용자)","—","flat.front_and_back_flat.reference_measure",["P4.REF","P0.SPEC.base(굵게)"]),
 ("ws.m.src","값 출처","Value source","param_meta","A","computed · 추정","—","flat.front_and_back_flat.param_meta",["P0.SPEC(기울임 회색)","P4.POM.src"]),
])

sec("S05","원단·부자재 BOM","Fabric & trims BOM",["P0","P2"],[
 ("ws.b.class","구분","Class","enum shell|lining|interlining|pocketing|trim|label|packing","R","겉감","원단·우라·심지·부속","bom.item_id_and_type.class (D20)",["P0.BOM.c1","P2.BOM.c1"]),
 ("ws.b.id","품목 ID","Item ID","string","R","B01","—","bom.item_id_and_type.id",["P0.BOM.c1","P2.BOM.c1"]),
 ("ws.b.desc","품명·품번","Description & ref","string","R","옥스퍼드 [공급처 품번]","원단명","bom.description_and_ref",["P0.BOM.c2","P2.BOM.c2"]),
 ("ws.b.supplier","공급처","Supplier","string","R","[입력]","거래처","bom.supplier",["P0.BOM.c3","P2.BOM.c3"]),
 ("ws.b.comp","혼용률·조직·중량","Composition & weight","fiber[]+GSM","R","면 100 % 옥스퍼드","혼용률","bom.composition_weight",["P0.BOM.c4","P2.BOM.c4"]),
 ("ws.b.width","유효폭","Cuttable width","decimal cm","C","[확인 필요]","폭","bom.cuttable_width",["P2.BOM.c5"]),
 ("ws.b.colour","컬러","Colour","string","R","WH","칼라","bom.colour",["P0.BOM.c6","P2.BOM.c6"]),
 ("ws.b.spec","규격","Size & spec","string+button_spec","R","단추 4구멍 Ø1.1 cm (18 L) [확인 필요]","호수·L","bom.size_and_spec",["P0.BOM.c5","P2.BOM.c7"]),
 ("ws.b.place","사용 위치","Placement","string[] callout_ids","R","F05 앞단, F09 커프스","사용처","bom.placement",["P0.BOM.c7","P2.BOM.c8"]),
 ("ws.b.qty","장당 소요량","Consumption","decimal(8,3)+unit","R","단추 9개 (도식 계산)","요척","bom.consumption",["P2.BOM.c9"]),
 ("ws.b.loss","로스율","Wastage","decimal %","C","[공장]","로스","bom.wastage",["P2.BOM.c10"]),
 ("ws.b.source","조달","Sourced by","enum buyer|factory","R","공장 조달","사입·공장","bom.buyer_or_factory_sourced",["P2.BOM.c11"]),
 ("ws.b.sub","대체 허용","Substitution","boolean+text","R","불가","대체","bom.substitution",["P2.BOM.c12"]),
 ("ws.b.shrink","수축률","Shrinkage","{warp_pct, weft_pct, method}","C","[확인 필요]","수축","bom.fabric_tests.shrinkage",["P2.BOM.c13"]),
 ("ws.b.swatch","스와치","Swatch","asset | 부착 칸","R","실물 부착","스와치","bom.physical_swatch",["P2.SW1-4"]),
])

sec("S06","봉제 사양","Construction (seams, stitches, allowance)",["P3","P1 하단 요약(국내)"],[
 ("ws.c.loc","위치(구간)","Location (from → to)","seam_id + callout","R","S03 옆선 UA→HEM_S","부위","construction.area_and_operation",["P3.SEAM.c1"]),
 ("ws.c.preset","봉제 형태","Seam type","preset id","R","쌈솔","쌈솔·통솔·가름솔","construction.method.preset",["P3.SEAM.c2"]),
 ("ws.c.iso4916","ISO 4916","ISO 4916 seam class","string n.nn.nn","O","[확인 필요]","—","construction.method.iso_seam",["P3.SEAM.c3"]),
 ("ws.c.stitch","스티치 (ISO 4915)","Stitch type (ISO 4915)","string 3자리","R","401","본봉·오바·삼봉","construction.method.stitch",["P3.SEAM.c4"]),
 ("ws.c.spc","땀수","Stitch density","땀/cm + SPI","R","[확인 필요] (D09)","땀","construction.stitch_density",["P3.SEAM.c5"]),
 ("ws.c.sa","시접","Seam allowance","decimal cm","R","[공장 기준]","시접(누이)","construction.seam_allowance",["P3.SEAM.c6"]),
 ("ws.c.ts","상침","Topstitch","topstitch_spec","C","0.6 cm × 2줄","스티치·쌍침","construction.topstitch",["P3.SEAM.c7"]),
 ("ws.c.thread","실","Thread","thread_spec","R","[확인 필요]","실 호수","construction.thread",["P3.SEAM.c8"]),
 ("ws.c.needle","바늘","Needle","string","O","[공장]","바늘","construction.method.needle",["P3.SEAM.c9"]),
 ("ws.c.bartack","바택","Bartack","bartack jsonb","C","포켓 입구 양 끝","간도메 [확인 필요]","construction.method.bartack",["P3.SEAM.c10","P1-D"]),
 ("ws.c.interlining","심지","Interlining","string","C","칼라·밴드·커프스 접착 심지","심지","construction.interlining",["P3.INT"]),
 ("ws.c.vis","판독·근거","Visibility & rule","enum + rule_id","A","inferred · IR-SH-08","—","construction.method.inference",["P3.SEAM.c11"]),
 ("ws.c.sop","작업 문장","SOP line","computed","A","(20-3 조합)","—","construction.method → buildSop",["P3.SOP"]),
 ("ws.c.finish","마무리·프레스","Finishing & pressing","text_i18n","O","단추 달기 후 프레스","마도메 [확인 필요]","construction.finishing_and_pressing",["P3.FIN","P0.NOTE"]),
])

sec("S07","라벨·포장","Labels & packing",["P6"],[
 ("ws.l.labels","라벨 종류·위치·부착","Labels","label_spec[]","R","메인: 뒷목 CB 4면 박기","라벨","label.labels",["P6.LBL","P6.MAP"]),
 ("ws.l.fibre","섬유 조성 문안","Fibre content text","fiber[]","R","면 100 %","혼용률","label.fibre_content_text",["P6.TXT"]),
 ("ws.l.care","취급 표시","Care symbols","care_code[]","R","[입력]","케어 라벨","label.care_symbols",["P6.CARE"]),
 ("ws.l.origin","제조국·표시자","Origin & responsible party","ISO + party","R","KR / [표시자]","—","label.origin_and_responsible_party",["P6.TXT"]),
 ("ws.l.size","사이즈 표기","Size labelling","string","R","66","—","label.size_labelling",["P6.TXT"]),
 ("ws.l.trace","추적 정보","Traceability","jsonb","C","—","—","label.traceability",["P6.TXT"]),
 ("ws.l.child","아동 안전","Children's requirements","boolean+jsonb","C","해당 없음","—","label.childrens_requirements",["P6.TXT"]),
 ("ws.l.chem","화학물질","Chemical compliance","jsonb[]","C","—","—","label.chemical_compliance",["P6.TXT"]),
 ("ws.p.fold","접기·폴리백","Folding & polybag","string","R","[입력]","개키기 [확인 필요]","packing.folding_and_polybag",["P6.PACK"]),
 ("ws.p.warn","경고·바코드","Warnings & barcode","text_i18n+string","C","—","택","packing.warnings_and_barcode",["P6.PACK"]),
 ("ws.p.carton","아소트·카톤","Assortment & carton","jsonb","C","—","아소트","packing.assortment_and_carton",["P6.PACK"]),
])

sec("S08","프린트·자수·장식","Print, embroidery & decoration",["P5","P1-D"],[
 ("ws.a.technique","기법","Technique","enum (+확장안)","C","embroidery","자수·나염","colour.artwork.technique",["P5.ART.c2"]),
 ("ws.a.ds","연결 DS","Linked detail spec","string","C","DS12","—","colour.artwork.detail_spec_id",["P5.ART.c1"]),
 ("ws.a.size","크기","Size","width_cm × height_cm","C","[비율 환산]","—","colour.artwork.width_cm/height_cm",["P5.ART.c3"]),
 ("ws.a.pos","위치","Position (ref, dx, dy)","jsonb","C","HPS 아래 22, CF 기준 10","위치","colour.artwork.position",["P5.ART.c4","P1-D"]),
 ("ws.a.colours","색","Colours","string[]","C","[확인 필요]","색","colour.artwork.colours",["P5.ART.c5"]),
 ("ws.a.asset","원본","Artwork file","asset","C","logo.ai","원화","colour.artwork.asset",["P5.ART.c6"]),
 ("ws.a.std","컬러 기준","Colour standard","TCX|asset","R","[입력]","칼라 기준","colour.colour_standard",["P5.CW"]),
 ("ws.a.tol","색차·조명","Tolerance & light","jsonb","C","—","—","colour.tolerance_and_light",["P5.CW"]),
 ("ws.a.labdip","랩딥","Lab dip","enum","C","—","비이커","colour.lab_dip_status",["P5.CW"]),
 ("ws.a.match","무늬 맞춤","Pattern matching","text_i18n","C","체크 CF 맞춤","무늬 맞춤","colour.pattern_matching",["P5.CW","P2.CUT"]),
 ("ws.a.deco","장식 목록","Decoration list","detail_spec[] (decoration.*)","C","러플·레이스·비즈","장식","flat.callouts.detail_specs[type in decoration]",["P5.DECO"]),
])

sec("S09","작업 시 주의사항","Factory notes",["P0"],[
 ("ws.n.memo","작업 메모","Work memo","text_i18n","O","[입력]","주의사항","construction.finishing_and_pressing.work_memo (D20)",["P0.NOTE"]),
 ("ws.n.intent","디자인 의도","Design intent","text_i18n","O","여름 휴양지용 가벼운 핏","컨셉","design.design_intent",["P0.NOTE"]),
 ("ws.n.precedence","문서 우선순위","Document precedence","string","R","도식 > 치수표 > 사진","—","sample.precedence",["P0.NOTE"]),
 ("ws.n.estimates","추정·확인 필요 요약","Estimates & open questions","computed","A","추정 재봉선 6 · 질문 4건 → P3","—","(분석 결과 needs_confirmation)",["P0.NOTE(끝)","P3.Q"]),
])

sec("S10","수정 이력","Revision history",["P0","P10"],[
 ("ws.r.log","개정 이력","Revision log","computed (로컬)","A","v1.0 최초 작성","수정 내용","issue.revision_log",["P0.REV","P10.LOG"]),
 ("ws.r.comments","코멘트","Comments (ID)","comment[]","O","F01 칼라 포인트 0.5 줄임","수정 지시","review.comments",["P0.REV","P10.CMT"]),
])

sec("S11","확인·서명","Check & sign-off",["P0","P10"],[
 ("ws.s.sign","결재 (담당/검토/승인)","Sign-off","signature[3] {role, name, date}","R","이름 입력 + 인쇄 후 수기 서명","결재","issue.sign_off",["P0.SIGN","P10.SIGN"]),
 ("ws.s.check","점검 결과","Checklist","computed","A","빨강 0 · 노랑 3","—","issue.checklist",["P10.CHK"]),
 ("ws.s.set","출력 세트","Export set","enum","R","전체","—","issue.export_set",["(내보내기)"]),
])

# ── A4 PDF 쪽 배치 (mm, 원점 왼쪽 위). P0 = PRD 22-6 그리드 그대로
TB = "표제부 28 mm: 브랜드·품번·품명·시즌·버전·상태·작성일·쪽 n/N + 결재 3칸 (P0 제외)"
PAGES = [
 ("P0","작업지시서 MAIN","Work sheet main","A4 가로","필수",[
   ("P0.TITLE","제목","x10–215 y10–28"),("P0.SIGN","결재 3칸 (담당/검토/승인, 이름 5 + 서명 13)","x215–287 y10–28"),
   ("P0.HDR","헤더 4행 × 6쌍 (라벨 16 + 값 30.17)","x10–287 y28–48"),
   ("P0.DETAIL","앞(L)·뒤(R) 1:20, 콜아웃 ≤ 8, 축척 막대","x10–162 y53–170"),
   ("P0.SPEC","SIZE SPEC ≤ 19행 (코드7·부위36·공차10·사이즈×9·편차9·측정법)","x162–287 y53–"),
   ("P0.NOTE","작업 시 주의사항 ≤ 7줄 (★ 먼저 → 메모 → 우선순위 → 측정 상태 → 추정 요약)","x162–287 SPEC끝+4–170"),
   ("P0.BOM","원단·부자재 ≤ 4행","x10–162 y170–194"),("P0.REV","수정 내용 ≤ 5줄","x162–287 y170–194"),
   ("P0.FOOT","품번·버전·상태 / 쪽","x10–287 y194–200")]),
 ("P1","도식 1:10 + 디테일 사양표","Flats 1:10 + detail spec","배치 엔진 (셔츠 A4 세로 위아래, 티셔츠 A4 가로 나란히)","필수",[
   ("P1.TB",TB,"y10–38"),("P1.VIEW","앞(F)·뒤(B) 1:10, D 표시 파선 사각","본문"),
   ("P1.CO.L/R","콜아웃 칸 25 mm (나란히 3칸 / 위아래 2칸)","좌·우"),
   ("P1.SB","SCALE 1:10 + 막대 10 mm + '이 막대가 10 mm면 정상'","왼쪽 아래"),
   ("P1.LEG","범례: 회색 기울임 + '추정' = 추정 값 · △추정 = 추론 재봉선(P3에 규칙) · [확인 필요]","오른쪽 아래"),
   ("P1.DS","디테일 사양표 (c1 DS · c2 콜아웃 · c3 부위·유형 · c4 위치 · c5 크기 · c6 수·방향 · c7 처리 · c8 연결 · c9 판독). 칸이 모자라면 P1-T 쪽","하단 띠 r (D22) 또는 P1-T")]),
 ("P1-D","디테일 확대도 1:2 (아트워크 1:5)","Detail views","A4 세로 (P1과 같은 방향 우선)","필수",[
   ("P1-D.TB",TB,"y10–38"),("P1-D.ROW1","1행: 칸 L1·L2 (각 92 × 108) 또는 W (190 × 108) 또는 Wh·Wh","y38–146"),
   ("P1-D.ROW2","2행: 같은 구성","y152–260"),("P1-D.LEG","축척 글자·실제값 범례","y262–279")]),
 ("P2","원단·부자재","BOM","A4 세로","필수",[("P2.TB",TB,""),("P2.BOM","BOM 표 c1~c13","본문"),("P2.SW1-4","스와치 부착 4칸 [크기 내부 기준]","하단"),("P2.CUT","재단 메모: 부위/식서/무늬 맞춤","하단")]),
 ("P3","봉제 사양","Construction","A4 세로","필수",[("P3.TB",TB,""),("P3.SEAM","봉제 표 c1~c11 (재봉선 1행)","본문"),("P3.SOP","작업 문장 (20-3)","표 아래"),("P3.INT","심지 부위","하단"),("P3.FIN","마무리·프레스","하단"),("P3.Q","확인 필요 질문 (C 등급 규칙)","하단")]),
 ("P4","치수·그레이딩","Measurements & grading","A4 세로","필수",[("P4.TB",TB,""),("P4.POM","POM 전체 표","본문"),("P4.REF","기준 치수·값 출처 범례","표 위"),("P4.FIG","측정 그림 (1:10 앞 도식 위 POM 선)","다음 쪽 가능"),("P4.CHK","맞봉제선 길이 확인","하단")]),
 ("P5","프린트·자수·장식","Artwork & decoration","A4 세로","조건부 (장식·아트워크 있음)",[("P5.TB",TB,""),("P5.ART","아트워크 표 c1~c6","상단"),("P5.DECO","장식 목록 (러플·레이스·비즈…) = DS 참조","중단"),("P5.CW","컬러 기준·랩딥·무늬 맞춤","하단")]),
 ("P6","라벨·포장","Labels & packing","A4 세로","필수",[("P6.TB",TB,""),("P6.LBL","라벨 표","상단"),("P6.MAP","라벨 위치 도식 (뒤 도식 1:10 크롭)","중단"),("P6.TXT","표시 문안","중단"),("P6.CARE","취급 표시","중단"),("P6.PACK","포장","하단")]),
 ("P10","수정 이력·서명","Revision & sign-off","A4 세로","필수",[("P10.TB",TB,""),("P10.LOG","개정 이력","상단"),("P10.CMT","코멘트","중단"),("P10.CHK","점검 결과","중단"),("P10.SRC","디자인 원본: 파일명·입력 종류 + 저장된 SVG 도식 미리보기 (업로드 이미지는 원본·미리보기 모두 저장 안 함, D1)","하단"),("P10.SIGN","결재 3칸 (수기)","하단")]),
]
PAGE_NOTE = "업로드 이미지는 어느 쪽에도 넣지 않는다 (D1: 원본·미리보기 저장 안 함). 나중에 이미지 칸을 추가하더라도 그 이미지는 PDF를 출력하는 그 세션 메모리 안에서만 쓰고 저장·캐시·사례 DB 전송하지 않는다. P7 수량·P8 QC·P9 점검표는 PRD 22-2 그대로 (이 템플릿 범위 밖, 출력 세트 '전체'일 때만). 쪽 순서 P0 → P1 → P1-T → P1-D → P2 → P3 → P4 → P5 → P6 → P10"

# ── 디테일 확대도 배치 규칙 (P1-D)
DETAIL_RULES = {
 "when":[
  ("DV-01","필수 부위","칼라·넥 단처리, 앞단(여밈), 커프스·소매단, 포켓 — 있으면 항상 (DR-25, 템플릿 details required)"),
  ("DV-02","간격 하한","상침·커버 간격이 1:10에서 0.6 mm 미만으로 그려지는 부위 (실제 < 0.6 cm) — DR-22"),
  ("DV-03","여밈 부자재","단추·단추구멍·지퍼 끝·스냅·훅·바택이 있는 부위 (DR-30 기호 확인)"),
  ("DV-04","겹치는 선","2 cm 안에 재봉선·상침이 3줄 이상 모이는 교차부 (요크+주름+루프, 프린세스+다트 끝)"),
  ("DV-05","장식","러플·레이스·비즈·스팽글·자수·아플리케 (모양·간격·부착 위치). 아트워크는 1:5"),
  ("DV-06","추론 많은 부위","부위 재봉선의 50 % 이상이 inferred이고 C 등급 규칙이 걸린 부위 — 확대도에 '확인 필요' 띠 [내부 기준]"),
 ],
 "scale":"기본 1:2. 크롭 지면이 W 칸(190 × 102)을 넘거나 아트워크면 1:5 (D31). 1:5에서도 0.6 mm 하한, 넓힌 간격은 실제값 글자 (15-8)",
 "priority":[
  ("1","여밈·앞단·칼라·넥","공장 질문이 가장 많음 (리뷰 D01·D10·D11)"),
  ("2","커프스·소매 트임·소매단","D28·D29"),
  ("3","포켓·플랩","D13"),
  ("4","요크·절개 교차부·주름·다트 끝","D17·D22"),
  ("5","장식 (러플·레이스·비즈·자수)","DV-05"),
  ("6","밑단·트임","D31·D32"),
  ("7","라벨·루프·기타","D34·D43"),
 ],
 "tie":"같은 우선순위 안에서는 ★ 정의적 특징 → 앞 뷰 → 위(HPS에 가까운 순) → 왼쪽",
 "cells":{"L":"92 × 108 (크롭 92 × 102 + 표제 6)","W":"190 × 108 (크롭 190 × 102)","Wh":"190 × 51 (크롭 190 × 45), 한 행에 2개 쌓음"},
 "fit":"크롭 지면(mm) = 실제 cm × 10 / D. 폭 ≤ 92 이고 높이 ≤ 102 → L, 폭 > 92 이고 높이 ≤ 45 → Wh, 폭 > 92 → W. 높이 > 102 → 1:5 후보 (아트워크·장식만), 그 밖은 크롭 분할 [확인 필요]",
 "flow":"우선순위 순으로 P1-D(1) ROW1 L1 → L2 → ROW2 L1 → L2 → P1-D(2)… W는 빈 행 하나를 통째로 씀, 앞 행에 L이 하나만 남으면 다음 L이 채움 (역행 없음). MAIN(P0)에는 확대도를 넣지 않고 D 번호만",
 "title":"Dnn 부위명 KO / EN · 1:D · (앞/뒤) · 추정이면 '추정' 띠",
 "example_shirt":"셔츠 1.2.0 기본값 크롭(PRD 15-8): P1-D(1) ROW1 = D01 칼라 60 × 81 L1 · D02 앞단 63 × 63 L2 / ROW2 = D07 뒤 칼라 110 × 40 Wh (같은 1순위) + 빈 Wh / P1-D(2) ROW1 = D04 커프스 75 × 75 L1 · D05 소매 트임 80 × 80 L2 / ROW2 = D03 포켓 70 × 78 L1 · D06 뒤 요크 50 × 55 L2 → 2쪽",
 "note":"PRD 15-8의 '줄 단위 왼쪽부터 채움'을 칸 규격으로 고정한 안. 칸 크기·표제 높이는 D22 결정 전 [내부 기준]",
}
