# 이미지 분석 디테일 분류 체계 v1 (detail_taxonomy_v1)

| 항목 | 내용 |
|---|---|
| 용도 | 이미지 분석이 내보낼 부위·유형·파라미터·재봉선의 이름표. 앱 정적 JSON(`detail_taxonomy_v1.json`)이고 분석 요청 때 AI에 참조로 보낸다 |
| 크기 | 부위 12개 · 유형 174개 · 기준점 29개 · 기본 재봉선 14개 |
| 수치 | 이 파일에는 치수가 없다. 길이는 분석이 비율(ratio)로 읽고 기준 치수 1개로 환산한다 (PRD 17장) |

## 0. 설계 원칙

1. **정해진 템플릿 고르기(1스텝) 대신 조합.** 옷 = 블록 1개 + 부위 components. 템플릿에 없는 디자인도 부위·유형 조합으로 적고, 맞는 유형이 없으면 `other` + 설명 + 끝점 체인 윤곽.
2. **재봉선 = 기준점에서 기준점까지.** 모든 선은 `from`·`to`(필요하면 `via`) 끝점으로 적는다. 끝점 문법은 1-2절. 템플릿 엔진(refsolver)의 점 이름을 그대로 쓴다(`tpl = =tpl`).
3. **보이는 선과 추론한 선을 나눈다.** 재봉선마다 `visibility: confirmed | inferred`. inferred는 `rule_id`(봉제 추론 규칙)와 근거 필수.
4. **기록 위치를 미리 정한다.** 부위마다 작업지시서 필드(`ws`)와 PDF 칸(`pdf`)이 있다. 분석 결과가 작업지시서로 바로 넘어가는 근거.
5. **기호는 PRD 15-3 레이어만.** `sym`은 outline·seam·topstitch·fold·pleat·hidden·dart·gather·annotation·closure 중에서 고른다 (DR-02·03·17).

## 1. 기준점

### 1-1. 기준점 목록
| id | 한국어 | English | 뷰 | 정의 | 템플릿 |
|---|---|---|---|---|---|
| HPS | 옆목점 | High point shoulder | fb | 어깨선과 목둘레선이 만나는 점 | =tpl |
| CFN | 앞목점 | Center front neck | f | CF 위 앞목둘레 가장 낮은 점 | =tpl |
| CBN | 뒷목점 | Center back neck | b | CB 위 뒷목둘레 점 | =tpl |
| SP | 어깨점 | Shoulder point | fb | 어깨선 바깥 끝 = 진동 봉제선 시작 (드롭 숄더는 옮긴 점) | =tpl |
| UA | 겨드랑점 | Underarm point | fb | 진동 봉제선과 옆선이 만나는 점 | =tpl |
| RG_N | 래글런 목점 | Raglan neck point | fb | 래글런 봉제선이 목둘레와 만나는 점 | new |
| CF | 앞중심선 | Center front line | f | CFN에서 밑단까지의 수직선 (선 기준점) | line |
| CB | 뒤중심선 | Center back line | b | CBN에서 밑단까지의 수직선 (선 기준점) | line |
| BP | 유두점 | Bust point | f | 가슴 다트·프린세스 기준. 도식에서는 위치 표시만 | new |
| WAIST_C | 허리 중심 | Waist at center | fb | CF/CB 위 허리선 높이 점 | new |
| WAIST_S | 허리 옆점 | Waist at side | fb | 옆선 위 허리선 높이 점 | new |
| HIP_S | 엉덩이 옆점 | Hip at side | fb | 옆선 위 엉덩이선 높이 점 | new |
| HEM_C | 밑단 중심 | Hem at center | fb | CF/CB 위 밑단 점 | =tpl |
| HEM_S | 밑단 모서리 | Hem at side seam | fb | 옆선과 밑단이 만나는 점 | =tpl |
| SL_CAP | 소매산 꼭지 | Sleeve cap top | fb | 셋인 소매 = SP와 같은 점, 래글런 = RG_N | new |
| ELB | 팔꿈치점 | Elbow | fb | 소매 길이 중간 팔꿈치 높이 (두 장 소매·다트 기준) | new |
| CUFF_O | 소매부리 바깥점 | Sleeve opening outer | fb | 소매 바깥선 끝 (커프스 봉제선) | =tpl |
| CUFF_I | 소매부리 안점 | Sleeve opening inner | fb | 소매 안쪽선(밑선) 끝 | =tpl |
| CUFF_O2 | 커프스 끝 바깥점 | Cuff edge outer | fb | 커프스 바깥 끝 | =tpl |
| CUFF_I2 | 커프스 끝 안점 | Cuff edge inner | fb | 커프스 안쪽 끝 | =tpl |
| STAND_CF | 밴드 앞중심 | Stand at CF | f | 칼라 밴드가 CF에서 만나는 점 (DR-09) | =tpl |
| COL_PT | 칼라 포인트 | Collar point | f | 칼라 깃 끝 | =tpl |
| TOP_C | 뒤 칼라 윗점 | Collar top at CB | b | 뒤 칼라 CB 윗점 | =tpl |
| TOP_REF | 허리 윗선 중심 | Waist top at center | fb | 하의 허리 윗선 CF/CB 점 (DR-05 정렬 기준) | =tpl |
| WB_S | 허리 옆점(하의) | Waistband side | fb | 허리 윗선과 옆선이 만나는 점 | new |
| CROTCH | 밑위 교점 | Crotch point | fb | 앞·뒤 밑위선과 안솔기가 만나는 점 | new |
| KNEE_S | 무릎 옆점 | Knee at outseam | fb | 옆선 위 무릎 높이 | new |
| HEM_IN | 밑단 안솔기점 | Hem at inseam | fb | 바지 안솔기와 밑단이 만나는 점 | new |
| HEM_OUT | 밑단 옆솔기점 | Hem at outseam | fb | 바지 옆선과 밑단이 만나는 점 | new |

`tpl`: `=tpl` 템플릿 점과 같은 이름, `new` 이번에 추가(하의·원피스용, 엔진 점 추가 필요), `line` 선 기준점. 뷰 f = 앞, b = 뒤, fb = 둘 다.

### 1-2. 끝점 문법

| 형식 | 설명 |
|---|---|
| anchor | HPS \| SP \| UA ... (위 목록 id). 대칭점은 뒤에 '  (예: SP') |
| along | A~B@r : 기준점 A→B 선(또는 기존 재봉선 id) 위 비율 r (0~1, 이미지에서 읽은 비율). 예 CF@0.32 = CFN→HEM_C 32 % 지점 |
| on | seam:<재봉선id> : 다른 재봉선과의 교점 (예 seam:armhole). 교점 실패는 GEOM_NO_INTERSECTION (PRD 15-5 ⑦) |
| param | A+param:<키> : 기준점에서 파라미터 거리만큼 (예 CBN+param:yoke_depth, 템플릿과 같은 방식) |

### 1-3. 기본 재봉선 (몸판 골격)

| id | 한국어 | English | from | to |
|---|---|---|---|---|
| shoulder | 어깨 봉제선 | Shoulder seam | HPS | SP |
| armhole | 진동 봉제선 | Armhole seam | SP | UA |
| side | 옆선 | Side seam | UA | HEM_S |
| neck | 목둘레 봉제선 | Neckline seam | CFN | HPS |
| back_neck | 뒷목 봉제선 | Back neckline seam | CBN | HPS |
| hem | 밑단 | Hem | HEM_C | HEM_S |
| underarm_sleeve | 소매 밑선 | Sleeve underarm seam | UA | CUFF_I |
| cf_seam | 앞중심 봉제선 | CF seam | CFN | HEM_C |
| cb_seam | 뒤중심 봉제선 | CB seam | CBN | HEM_C |
| waist | 허리 절개선 | Waist seam | WAIST_C | WAIST_S |
| outseam | 옆솔기 | Outseam | WB_S | HEM_OUT |
| inseam | 안솔기 | Inseam | CROTCH | HEM_IN |
| front_rise | 앞 밑위 | Front rise | TOP_REF | CROTCH |
| back_rise | 뒤 밑위 | Back rise | TOP_REF | CROTCH |

## 2. 재봉선 기록 구조 (분석 결과 `seams[]` 1행)

| 키 | 값 |
|---|---|
| id | S01 형식 (S + 2자리, 분석 결과 안에서 유일) |
| kind | seam / topstitch / dart / pleat / gather_line / fold / edge / hidden |
| part | 부위 id.유형 id (예 seamline.yoke.back) |
| view | front / back / inside / detail |
| from | 끝점 (endpoint 문법) |
| to | 끝점 |
| via | [선택] 거치는 끝점 목록 |
| side | wearer_left / wearer_right / both / center / mirror |
| visibility | confirmed / inferred |
| confidence | high / medium / low |
| basis | confirmed = 사진에서 보이는 근거(짧게) / inferred = 규칙 id (sewing_inference_rules) + 근거 문장 |
| rule_id | inferred일 때 필수 (예 IR-SH-01) |
| construction | {preset, iso4915, sa_cm\|null, ts:{rows, width_cm\|null}} — 값이 없으면 null, 규칙의 기본값을 쓰면 status='estimate' |

## 3. 조합 규칙 (템플릿에 없는 디자인)

| 항목 | 규칙 |
|---|---|
| rule | 템플릿에 없는 디자인 = 블록(block) 1개 + 부위 components 조합. 각 component = 부위 id + 유형 id(없으면 'other') + 기준점 기반 위치 + 재봉선 seams[]. 'other'는 note_i18n 필수, 윤곽은 끝점 체인(outline:[끝점...])으로 적는다 |
| blocks | top_set_in, top_raglan, top_dolman, dress_waist_seam, dress_one_piece, skirt, pants, jacket, coat, jumpsuit |
| nesting | component.children[] 허용 (예: 포켓 → 플랩 → 단추). 깊이 ≤ 3 |
| repeat | 같은 유형 반복 = count + spacing (예 티어 3단, 핀턱 6줄) |
| nearest_template | 블록이 MVP 템플릿과 맞으면 template_id 기록 (치수 골격만 빌림, PRD 17장 NEAREST_MATCH) |

## 4. 공통 파라미터

`img`: 이미지에서 읽는 방법 — ratio(기준 치수 대비 비율), shape(선택·각도), count(개수), none(이미지로 못 읽음 → 기본값·질문).

| 키 | 한국어 | English | kind | img |
|---|---|---|---|---|
| length_cm | 길이 | Length | length | ratio |
| width_cm | 폭 | Width | length | ratio |
| depth_cm | 깊이 | Depth | length | ratio |
| height_cm | 높이 | Height | length | ratio |
| angle_deg | 각도 | Angle | angle | shape |
| count | 개수 | Count | count | count |
| position | 위치(기준점+dx,dy) | Position (anchor + dx, dy) | text | ratio |
| side | 좌우 | Side | choice | shape |
| direction | 방향 | Direction | choice | shape |
| spacing_cm | 간격 | Spacing | length | ratio |
| gauge_cm | 두 줄 간격 | Gauge | length | none |
| rows | 줄 수 | Rows | count | count |
| fullness_ratio | 주름 분량 비(완성:재단) | Fullness ratio | ratio | none |
| corner | 모서리 형태 | Corner shape | choice | shape |
| closure_ref | 여밈 연결 | Linked closure | text | shape |
| material_hint | 소재 추정 | Material hint | text | shape |
| technique | 기법 | Technique | choice | shape |
| colour_count | 색 수 | Number of colours | count | count |
| tier_count | 단 수 | Tier count | count | count |

## 5. 부위별 분류

### 5-1. 몸판 실루엣 / Body silhouette (`silhouette`)

기록 위치: 필드 `ws.f.front`, `ws.f.back`, `ws.m.pom` → PDF P0.DETAIL, P1.VIEW, P4.POM

비고: 길이 등급(length_class): crop/hip/thigh/knee/midi/maxi/ankle 를 함께 기록

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| straight | 일자(H) | Straight / H-line | 일자 | length_cm, width_cm | outline | — |
| boxy | 박시 | Boxy | 박시 | length_cm, width_cm | outline | — |
| fitted | 슬림·밀착 | Fitted / slim | 슬림 | length_cm, width_cm | outline | — |
| a_line | A라인 | A-line | A라인 | length_cm, width_cm | outline | — |
| fit_flare | 핏 앤 플레어 | Fit & flare | 플레어 | length_cm, width_cm | outline | waist WAIST_C→WAIST_S |
| empire | 엠파이어 | Empire line | 하이웨이스트 | length_cm, width_cm | outline | waist WAIST_C→WAIST_S |
| cocoon | 코쿤·오벌 | Cocoon / O-line | 코쿤 | length_cm, width_cm | outline | — |
| trapeze | 트라페즈 | Trapeze | 텐트 [확인 필요] | length_cm, width_cm | outline | — |
| wrap | 랩(감싸 여밈) | Wrap | 랩 | length_cm, width_cm, side | outline, seam | — |
| drop_waist | 드롭 웨이스트 | Drop waist | 로우웨이스트 | length_cm | outline, seam | waist WAIST_C→WAIST_S |
| tiered | 티어드 | Tiered | 캉캉 [확인 필요] | tier_count, length_cm | outline, seam, gather | — |
| pants_straight | 바지 일자 | Straight leg | 일자 | length_cm, width_cm | outline | outseam WB_S→HEM_OUT; inseam CROTCH→HEM_IN; front_rise TOP_REF→CROTCH; back_rise TOP_REF→CROTCH |
| pants_wide | 바지 와이드 | Wide leg | 와이드 | length_cm, width_cm | outline | outseam WB_S→HEM_OUT; inseam CROTCH→HEM_IN; front_rise TOP_REF→CROTCH; back_rise TOP_REF→CROTCH |
| pants_tapered | 바지 테이퍼드 | Tapered | 배기·테이퍼드 | length_cm, width_cm | outline | outseam WB_S→HEM_OUT; inseam CROTCH→HEM_IN; front_rise TOP_REF→CROTCH; back_rise TOP_REF→CROTCH |
| skirt_pencil | H 스커트 | Pencil skirt | H스커트 | length_cm, width_cm | outline | — |
| skirt_flare | 플레어·서큘러 스커트 | Flare / circular skirt | 플레어 | length_cm, width_cm | outline | — |
| other | 기타 (조합) | Other (composed) | — | length_cm, width_cm | outline | — |
### 5-2. 넥·칼라 / Neckline & collar (`neck_collar`)

기록 위치: 필드 `ws.d.rows`, `ws.f.callouts` → PDF P1.DS, P1-D, P3.SEAM

비고: 칼라 유형과 넥 단처리(trim.*)는 함께 기록 (예: neck.crew + trim.rib)

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| neck.crew | 크루넥 | Crew neck | 라운드넥 | depth_cm, width_cm | seam, topstitch | neck_trim CFN→HPS |
| neck.v | 브이넥 | V-neck | 브이넥 | depth_cm, width_cm, angle_deg | seam, topstitch | neck_trim CF@v→HPS |
| neck.scoop | 스쿱넥 | Scoop neck | 유넥 | depth_cm, width_cm | seam | neck_trim CFN→HPS |
| neck.square | 스퀘어넥 | Square neck | 스퀘어넥 | depth_cm, width_cm | seam | neck_trim CFN→HPS |
| neck.boat | 보트넥 | Boat neck | 보트넥 | depth_cm, width_cm | seam | neck_trim CFN→HPS |
| neck.sweetheart | 스위트하트 | Sweetheart | 하트넥 | depth_cm, width_cm | seam | neck_trim CFN→HPS |
| neck.henley | 헨리넥 | Henley | 헨리넥 | length_cm, count | seam, topstitch, closure | placket_seam CFN→CF@p |
| neck.halter | 홀터넥 | Halter | 홀터 | width_cm | outline, seam | — |
| neck.off_shoulder | 오프숄더 | Off-shoulder | 오프숄더 | depth_cm | outline, gather | — |
| neck.keyhole | 키홀 | Keyhole | 키홀 | length_cm | outline, closure | — |
| collar.point | 포인트 칼라(셔츠) | Point collar | 셔츠 에리 [확인 필요] | length_cm, angle_deg, height_cm | outline, seam, topstitch | collar_stand_seam STAND_CF→HPS; collar_edge_ts COL_PT→TOP_C |
| collar.button_down | 버튼다운 칼라 | Button-down collar | BD 칼라 | length_cm, angle_deg, count | outline, seam, topstitch, closure | collar_stand_seam STAND_CF→HPS |
| collar.band | 밴드 칼라 | Band (mandarin) collar | 차이나 칼라 [확인 필요] | height_cm | outline, seam, topstitch | collar_stand_seam STAND_CF→HPS |
| collar.peter_pan | 피터팬 칼라 | Peter Pan collar | 라운드 칼라 | width_cm | outline, seam | collar_attach CFN→HPS |
| collar.notched | 테일러드(노치드) 칼라 | Notched lapel | 테일러드 카라 | width_cm, angle_deg, length_cm | outline, seam, topstitch | gorge CF@g→HPS; roll_line CF@b→HPS |
| collar.shawl | 숄 칼라 | Shawl collar | 숄 카라 | width_cm, length_cm | outline, fold | roll_line CF@b→HPS |
| collar.ruffle | 러플 칼라 | Ruffle collar | 프릴 칼라 | width_cm, fullness_ratio | outline, gather | collar_attach CFN→HPS |
| collar.bow | 보우·타이 칼라 | Bow / tie collar | 리본 칼라 | length_cm, width_cm | outline, seam | collar_attach CFN→HPS |
| collar.hood | 후드 | Hood | 후드 | height_cm, depth_cm | outline, seam | hood_attach CFN→CBN; hood_center CBN→CB@hood |
| collar.rib | 립 칼라·넥밴드 | Rib collar / neckband | 시보리 | width_cm | outline, seam, topstitch | neck_trim CFN→HPS |
| trim.rib | 립 단처리 | Rib binding | 시보리 [확인 필요] | width_cm | seam, topstitch | — |
| trim.binding | 바이어스 감싸기 | Bias binding | 바이어스 [확인 필요] | width_cm | seam, topstitch | — |
| trim.facing | 안단 처리 | Facing | 미까시 [확인 필요] | width_cm | hidden | — |
| other | 기타 (조합) | Other (composed) | — | width_cm, length_cm | outline, seam | — |
### 5-3. 소매·커프스 / Sleeve & cuff (`sleeve_cuff`)

기록 위치: 필드 `ws.d.rows`, `ws.m.pom` → PDF P1.DS, P1-D, P4.POM

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| sleeve.set_in | 셋인 소매 | Set-in sleeve | 셋인 | length_cm, width_cm | seam | armhole SP→UA; underarm_sleeve UA→CUFF_I |
| sleeve.drop | 드롭 숄더 | Dropped shoulder | 드롭 | length_cm | seam | armhole SP→UA |
| sleeve.raglan | 래글런 | Raglan | 나그랑 | length_cm | seam | raglan_f RG_N→UA; raglan_b RG_N→UA |
| sleeve.dolman | 돌먼·기모노 | Dolman / kimono | 기모노 소매 | length_cm | outline | underarm_sleeve WAIST_S→CUFF_I |
| sleeve.two_piece | 두 장 소매(재킷) | Two-piece sleeve | 두 장 소매 | length_cm | seam | sleeve_back_seam SL_CAP~CUFF_O@0.5→CUFF_O |
| sleeve.puff | 퍼프 소매 | Puff sleeve | 퍼프 | length_cm, fullness_ratio | seam, gather | armhole SP→UA |
| sleeve.bishop | 비숍 소매 | Bishop sleeve | 비숍 | length_cm, fullness_ratio | seam, gather | armhole SP→UA |
| sleeve.flutter | 플러터·케이프 소매 | Flutter / cape sleeve | 날개 소매 [확인 필요] | length_cm | outline | armhole SP→UA |
| sleeve.sleeveless | 민소매 | Sleeveless | 나시 | — | outline, seam | — |
| cuff.barrel | 배럴 커프스 | Barrel cuff | 커프스 | height_cm, width_cm, count, corner | outline, seam, topstitch, closure | cuff_seam CUFF_O→CUFF_I |
| cuff.french | 프렌치(더블) 커프스 | French cuff | 더블 커프스 | height_cm | outline, fold, closure | cuff_seam CUFF_O→CUFF_I |
| cuff.rib | 립 커프스 | Rib cuff | 시보리 | height_cm | seam | cuff_seam CUFF_O→CUFF_I |
| cuff.elastic | 고무줄 소매부리 | Elastic cuff | 고무줄 [확인 필요] | width_cm | seam, gather | — |
| cuff.ruffle | 러플 소매부리 | Ruffle cuff | 프릴 | height_cm, fullness_ratio | outline, gather | cuff_seam CUFF_O→CUFF_I |
| hem.turned | 접어박기 소매단 | Turned sleeve hem | 접어박기 | height_cm | topstitch | — |
| placket.sleeve | 소매 트임(검렛·바인딩) | Sleeve placket | 소매 트임 [확인 필요] | length_cm, technique | outline, topstitch, closure | sleeve_placket CUFF_O~CUFF_I@0.5→param:sleeve_placket_length |
| pleat.cuff | 커프스 턱 | Cuff pleats | 턱 | count, direction | pleat, annotation | — |
| other | 기타 (조합) | Other (composed) | — | length_cm | outline, seam | — |
### 5-4. 여밈 / Closure (`closure`)

기록 위치: 필드 `ws.d.rows`, `ws.b.rows`, `ws.f.closure_dir` → PDF P1.DS, P1-D, P2.BOM

비고: 단추·구멍 기호 DR-30, 방향 DR-10·12, 지퍼 DR-11. 여밈은 CF 위 (DR-09)

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| placket.front | 겉 앞단 | Front placket | 덧단 | width_cm | seam, topstitch | placket_seam STAND_CF→HEM_C |
| placket.french | 프렌치 앞단(안단) | French front | 접은단 [확인 필요] | width_cm | fold | — |
| placket.hidden | 히든 앞단 | Hidden placket | 히든 | width_cm | topstitch, closure | placket_seam STAND_CF→HEM_C |
| button | 단추 | Buttons | 단추 | count, position, width_cm | closure | — |
| buttonhole | 단추구멍 | Buttonholes | 단추구멍 [확인 필요] | direction, length_cm | closure | — |
| zip.regular | 일반 지퍼 | Regular zipper | 지퍼(자크) | length_cm, direction | seam, topstitch, closure | — |
| zip.invisible | 콘실 지퍼 | Invisible zipper | 콘솔 지퍼 [확인 필요] | length_cm | seam, closure | — |
| zip.separating | 오픈 지퍼 | Separating zipper | 오픈 자크 | length_cm, count | seam, topstitch, closure | — |
| zip.fly | 앞 지퍼 여밈(플라이) | Fly front | 남방 지퍼 [확인 필요] | length_cm, width_cm | topstitch, closure | fly_j TOP_REF→CF@fly |
| snap | 스냅 | Snap | 똑딱이 [확인 필요] | count, position | closure | — |
| hook_eye | 훅·아이 | Hook & eye | 호크 | count | closure | — |
| tie | 끈·리본 여밈 | Tie closure | 끈 | length_cm | outline | — |
| drawcord | 스트링·조임끈 | Drawcord | 스트링 | length_cm | outline, closure | — |
| toggle_loop | 토글·루프 | Toggle & loop | 루프 단추 | count | closure | — |
| other | 기타 (조합) | Other (composed) | — | count | closure | — |
### 5-5. 포켓 / Pocket (`pocket`)

기록 위치: 필드 `ws.d.rows` → PDF P1.DS, P1-D

비고: 입술·옆선 포켓 주머니감은 hidden(선택 표시) + BOM 주머니감 행 필수

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| patch | 패치 포켓 | Patch pocket | 아웃 포켓 | width_cm, height_cm, position, corner, side | outline, topstitch | — |
| patch_flap | 플랩 패치 포켓 | Patch pocket with flap | 플랩 포켓 | width_cm, height_cm, position | outline, topstitch, closure | — |
| welt_single | 외입술 포켓 | Single welt pocket | 외입술 | width_cm, position | seam, topstitch | — |
| welt_double | 양입술 포켓 | Double welt (jetted) | 양입술 | width_cm, position | seam | — |
| flap_welt | 플랩 입술 포켓 | Flap welt pocket | 뚜껑 포켓 [확인 필요] | width_cm, height_cm | outline, seam | — |
| side_seam | 옆선 포켓 | In-seam pocket | 옆선 주머니 | length_cm | seam, hidden | — |
| slant | 사선 포켓(바지) | Slant pocket | 사선 주머니 | length_cm, angle_deg | seam, topstitch | — |
| jean_front | 청바지 앞 포켓 | Jean front pocket | J 주머니 [확인 필요] | width_cm, depth_cm | seam, topstitch | — |
| kangaroo | 캥거루 포켓 | Kangaroo pocket | 캥거루 | width_cm, height_cm | outline, topstitch | — |
| coin | 동전 포켓 | Coin pocket | 동전 주머니 | width_cm, height_cm | outline, topstitch | — |
| other | 기타 (조합) | Other (composed) | — | width_cm, height_cm | outline, seam | — |
### 5-6. 절개선 / Style lines (yoke, princess, panels) (`seamline`)

기록 위치: 필드 `ws.f.seams`, `ws.c.rows` → PDF P1.VIEW, P3.SEAM

비고: 절개선은 반드시 끝점이 기준점 또는 다른 재봉선 위에 있어야 함 (DR-13 확장)

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| yoke.back | 뒤 요크 | Back yoke | 요크 | depth_cm, corner | seam, topstitch | back_yoke CB+param:yoke_depth→seam:armhole |
| yoke.front | 앞 요크(어깨 넘어온 선) | Front yoke | 앞 요크 | depth_cm | seam, topstitch | front_yoke seam:neck→seam:armhole |
| yoke.skirt | 스커트·바지 요크 | Hip yoke | 요크 | depth_cm | seam, topstitch | hip_yoke CB@y→WB_S~HEM_OUT@y |
| yoke.lace | 레이스·시스루 요크 | Lace / sheer yoke | 레이스 요크 | depth_cm, material_hint | seam | yoke_line CF@y→seam:armhole |
| princess.shoulder | 숄더 프린세스 | Shoulder princess | 프린세스 라인 | position | seam | princess HPS~SP@r→HEM_C~HEM_S@r |
| princess.armhole | 암홀 프린세스 | Armhole princess | 프린세스 라인 | position | seam | princess seam:armhole→HEM_C~HEM_S@r |
| panel.side | 옆판 절개 | Side panel | 옆판 | width_cm | seam | panel seam:armhole→HEM_C~HEM_S@r |
| panel.vertical | 세로 절개 | Vertical panel seam | 세로 절개 | position | seam | — |
| panel.horizontal | 가로 절개 | Horizontal panel seam | 가로 절개 | position | seam | — |
| waist_seam | 허리 절개 | Waist seam | 허리 절개 | position | seam | waist WAIST_C→WAIST_S |
| empire_seam | 가슴 밑 절개 | Empire seam | 언더 절개 [확인 필요] | position | seam | empire CF@e→seam:side |
| tier_seam | 티어 이음선 | Tier seam | 단 이음 | position, count | seam, gather | tier CF@t→seam:side |
| contrast_panel | 배색 패널 | Contrast panel | 배색 | position | seam | — |
| other | 기타 (조합) | Other (composed) | — | position | seam | — |
### 5-7. 다트·턱·개더·플리츠 / Darts, tucks, gathers, pleats (`shaping`)

기록 위치: 필드 `ws.d.rows`, `ws.f.seams` → PDF P1.VIEW, P1.DS, P1-D

비고: 다트 DR-19, 주름 DR-20, 개더 표시 DR-18 (짧고 적게)

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| dart.bust | 가슴 다트 | Bust dart | 가슴 다트 | position, length_cm, depth_cm | dart | dart seam:side→BP |
| dart.waist | 허리 다트 | Waist dart | 허리 다트 | position, length_cm, depth_cm | dart | dart WAIST_C~WAIST_S@r→BP |
| dart.back | 뒤 다트 | Back dart | 뒤 다트 | position, length_cm | dart | — |
| dart.shoulder | 어깨 다트 | Shoulder dart | 어깨 다트 | position, length_cm | dart | — |
| dart.elbow | 팔꿈치 다트 | Elbow dart | 팔꿈치 다트 | length_cm | dart | — |
| tuck.pin | 핀턱 | Pin tucks | 핀턱 | count, spacing_cm, length_cm | topstitch, fold | — |
| tuck.release | 릴리스 턱 | Released tucks | 턱 | count, length_cm, direction | fold, seam | — |
| gather | 개더 | Gathers | 개더(주름잡기) [확인 필요] | fullness_ratio, length_cm | gather | — |
| shirring | 셔링 | Shirring (elastic) | 셔링 | rows, gauge_cm | topstitch, gather | — |
| smocking | 스모킹 | Smocking | 스모킹 | rows | gather | — |
| pleat.knife | 나이프 플리츠 | Knife pleats | 주름 | count, depth_cm, direction | pleat, annotation | — |
| pleat.box | 박스 플리츠 | Box pleat | 박스 주름 | depth_cm | pleat | — |
| pleat.inverted | 인버티드 플리츠 | Inverted pleat | 맞주름 | depth_cm | pleat | — |
| pleat.accordion | 아코디언 플리츠 | Accordion (sunray) pleats | 플리츠 가공 | count | pleat | — |
| other | 기타 (조합) | Other (composed) | — | — | dart | — |
### 5-8. 밑단·트임 / Hem & vents (`hem_vent`)

기록 위치: 필드 `ws.d.rows`, `ws.c.rows` → PDF P1.DS, P1-D, P3.SEAM

비고: 트임 DR-21, 열린 끝 직선 DR-06

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| hem.straight | 일자 밑단 | Straight hem | 일자 | height_cm | outline, topstitch | hem HEM_C→HEM_S |
| hem.curved | 라운드(셔츠테일) 밑단 | Curved shirttail hem | 라운드 | height_cm, depth_cm | outline, topstitch | hem HEM_C→HEM_S |
| hem.high_low | 언발란스(앞짧뒤길) | High-low hem | 언발 | length_cm | outline | hem HEM_C→HEM_S |
| hem.rib | 립 밑단 | Rib hem band | 시보리 밑단 | height_cm | seam | hem_band HEM_C→HEM_S |
| hem.band | 밑단 밴드 | Hem band | 밴드 | height_cm | seam, topstitch | hem_band HEM_C→HEM_S |
| hem.ruffle | 러플 밑단 | Ruffle hem | 프릴 밑단 | height_cm, fullness_ratio | seam, gather | ruffle_attach HEM_C→HEM_S |
| hem.raw | 컷오프·무처리 | Raw / cut edge | 컷팅 | — | outline | — |
| hem.rolled | 말아박기 | Rolled hem | 말아박기 [확인 필요] | height_cm | topstitch | — |
| hem.lettuce | 레터스 엣지 | Lettuce edge | 물결 오바 [확인 필요] | — | outline | — |
| vent.side | 옆트임 | Side vent / slit | 옆트임 | length_cm | outline, topstitch | vent HEM_S→HEM_S~UA@v |
| vent.cb | 뒤 트임(벤트) | Center back vent | 뒤트임 | length_cm, width_cm | outline, topstitch | vent HEM_C→CB@v |
| vent.front_slit | 앞 슬릿 | Front slit | 앞트임 | length_cm | outline | — |
| other | 기타 (조합) | Other (composed) | — | height_cm | outline | — |
### 5-9. 스티치 / Stitching (location, type, spacing) (`stitch`)

기록 위치: 필드 `ws.c.rows`, `ws.f.seams` → PDF P3.SEAM, P1.VIEW

비고: ISO 4915 번호는 sewing_inference_rules의 stitch 사전 사용. 지면 간격 하한 0.6 mm (DR-22)

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| ts.edge | 끝상침 | Edge stitch | 끝 스티치 [확인 필요] | spacing_cm | topstitch | — |
| ts.single | 외침 상침 | Single-needle topstitch | 외침 | spacing_cm | topstitch | — |
| ts.twin | 쌍침 | Twin-needle topstitch | 쌍침 | spacing_cm, gauge_cm | topstitch | — |
| ts.triple | 3줄 상침 | Triple-needle topstitch | 삼침 [확인 필요] | spacing_cm, gauge_cm | topstitch | — |
| cover.2n | 2본침 커버스티치 | 2-needle coverstitch | 삼봉 | gauge_cm, height_cm | topstitch | — |
| cover.3n | 3본침 커버스티치 | 3-needle coverstitch | 삼봉 [확인 필요] | gauge_cm | topstitch | — |
| flatlock | 플랫록 | Flatlock | 플랫심 [확인 필요] | gauge_cm | topstitch | — |
| decorative | 장식 스티치(새들·핸드) | Decorative / saddle stitch | 새들 스티치 | spacing_cm | topstitch | — |
| bartack | 바택 | Bartack | 간도메 [확인 필요] | length_cm, position | closure | — |
| other | 기타 | Other | — | — | topstitch | — |
### 5-10. 부자재 / Trims & hardware (`trims`)

기록 위치: 필드 `ws.b.rows`, `ws.d.rows` → PDF P2.BOM, P1.DS

비고: 부자재는 BOM 행 필수 (DR-28 bomRequired)

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| button | 단추 | Button | 단추 | count, width_cm, material_hint | closure | — |
| zipper | 지퍼 | Zipper | 지퍼 | length_cm, material_hint | closure | — |
| snap | 스냅·도트 | Snap / dot | 도트 [확인 필요] | count | closure | — |
| rivet | 리벳 | Rivet | 리벳 | count | closure | — |
| eyelet | 아일렛·하토메 | Eyelet / grommet | 하도메 [확인 필요] | count, width_cm | closure | — |
| elastic | 고무줄(밴드) | Elastic | 고무줄 | width_cm, length_cm | gather | — |
| drawcord | 스트링·끈 | Drawcord | 스트링 | length_cm | outline | — |
| cord_stopper | 스토퍼·끈끝 | Cord stopper / aglet | 스토퍼 | count | closure | — |
| tape | 테이프(늘림방지·백넥) | Tape (stay, back-neck) | 테이프 | width_cm | hidden | — |
| label | 라벨 | Label | 라벨 | position | annotation | — |
| loop | 루프·탭 | Loop / tab | 루프 | length_cm, width_cm | outline, topstitch | — |
| shoulder_pad | 어깨 패드 | Shoulder pad | 패드 | width_cm | hidden | — |
| other | 기타 | Other | — | count | closure | — |
### 5-11. 장식 / Decoration (`decoration`)

기록 위치: 필드 `ws.a.rows`, `ws.d.rows`, `ws.b.rows` → PDF P5.ART, P1.DS, P1-D

비고: 도식에는 위치·윤곽만 (DR-04 무채색), 색·원본은 P5. 아트워크 F07-05와 같은 DetailSpec 참조

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| ruffle | 러플 | Ruffle | 러플 | height_cm, fullness_ratio, position | outline, seam, gather | — |
| frill | 프릴 | Frill | 프릴 | height_cm, fullness_ratio | outline, gather | — |
| flounce | 플라운스(바이어스 원형) | Flounce (circular) | 플레어 프릴 [확인 필요] | height_cm | outline, seam | — |
| lace_insert | 레이스 삽입·덧댐 | Lace insert / overlay | 레이스 | width_cm, position, material_hint | seam, outline | — |
| lace_trim | 레이스 트리밍 | Lace trim | 레이스 테이프 | width_cm | seam | — |
| bead | 비즈 | Beads | 비즈 | count, position, technique | annotation | — |
| sequin | 스팽글 | Sequins | 스팽글 | position | annotation | — |
| embroidery | 자수 | Embroidery | 자수 | width_cm, height_cm, position, colour_count | annotation | — |
| print | 프린트 | Print | 나염 [확인 필요] | width_cm, height_cm, position, technique, colour_count | annotation | — |
| applique | 아플리케 | Appliqué | 아플리케 | width_cm, height_cm, position | outline, topstitch | — |
| piping | 파이핑 | Piping | 파이핑 | width_cm | seam | — |
| bow | 리본 장식 | Bow | 리본 | width_cm, length_cm | outline | — |
| fringe | 프린지·태슬 | Fringe / tassel | 술 | length_cm | outline | — |
| other | 기타 (조합) | Other (composed) | — | position | annotation | — |
### 5-12. 안감·심지 / Lining & interlining (`lining_interlining`)

기록 위치: 필드 `ws.b.rows`, `ws.c.rows`, `ws.f.inside` → PDF P2.BOM, P3.SEAM, P1-D

비고: 안쪽 구조는 앞·뒤 도식에 그리지 않고 안쪽 뷰(조건부) 또는 사양표에만

| 유형 id | 한국어 | English | 현장 용어 | 파라미터 | 도식 기호 | 생기는 재봉선 |
|---|---|---|---|---|---|---|
| lining.full | 전체 안감 | Full lining | 통안감 [확인 필요] | material_hint | hidden | — |
| lining.half | 부분 안감 | Half / partial lining | 반안감 | material_hint | hidden | — |
| lining.skirt | 스커트 안감(속치마) | Skirt lining | 속치마 | length_cm | hidden | — |
| lining.bodice | 상체만 안감 | Bodice lining | 상체 안감 [확인 필요] | — | hidden | — |
| facing.neck | 목 안단 | Neck facing | 목 미까시 [확인 필요] | width_cm | hidden | — |
| facing.front | 앞 안단 | Front facing | 앞 미까시 [확인 필요] | width_cm | hidden | — |
| facing.armhole | 진동 안단 | Armhole facing | 진동 미까시 [확인 필요] | width_cm | hidden | — |
| interlining.fusible | 접착 심지 | Fusible interlining | 접착 심지 | position | hidden | — |
| interlining.sew_in | 봉제 심지 | Sew-in interlining | 봉제 심지 [확인 필요] | position | hidden | — |
| other | 기타 | Other | — | — | hidden | — |

## 6. [확인 필요]

- 새 기준점(1-1 표에서 `tpl = new`인 12개)은 엔진(refsolver·TS 엔진)에 점 정의가 없다. 하의·원피스 블록(T40~T43)에서 추가해야 한다.
- 유형 중 도식 경로가 아직 없는 것(넥 V·스쿱 등, 래글런, 다트·턱·러플·레이스·비즈)은 DS 행과 콜아웃으로만 기록되고 그리기는 블록 확장 때 지원 (리뷰 3-2 2차 목록과 같음).
- 현장 용어 칸의 [확인 필요] 표시 항목.
- AI 전송량: 전체 JSON 약 40 KB. 품목군을 먼저 판정한 뒤 해당 부위만 보내는 2단계 호출을 권장 (비용 D30).
