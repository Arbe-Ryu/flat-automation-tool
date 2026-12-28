# 봉제 추론 규칙 v1 (sewing_inference_rules_v1)

| 항목 | 내용 |
|---|---|
| 용도 | 사진에서 보이지 않는 재봉선을 품목·부위별로 추론. 앱 정적 JSON(`sewing_inference_rules_v1.json`), 분석 요청 때 AI에 참조로 보냄 |
| 규칙 수 | 65개 (공통 CM · 셔츠 SH · 니트 KN · 원피스 DR · 하의 BT · 아우터 OT · 여밈 CL) |
| 수치 | 시접(sa_cm)은 모두 null = 공장 기준. 스티치 번호는 ISO 4915 분류, 봉제 형태는 PRD 20-1 프리셋 |

## 1. 확신도 등급
| 등급 | 한국어 | English | confidence | 뜻 |
|---|---|---|---|---|
| A | 구조상 필연 | Structurally required | high | 이 조건이면 이 선이 없을 수 없음. 그래도 visibility='inferred' |
| B | 품목 관행 | Category convention | medium | 같은 품목 대부분이 이렇게 만듦. 다른 방식도 있음 |
| C | 가능성 | Plausible | low | 여러 방식 중 하나. 작업지시서에 '확인 필요'로 질문을 남김 |

## 2. 적용 순서

1. 분석이 confirmed 재봉선을 먼저 적는다
2. 규칙을 범위(group·cat·mat)로 거른 뒤 if가 모두 참인 규칙만 적용
3. 같은 seam id가 이미 confirmed면 규칙은 construction 기본값만 제안(선은 추가 안 함)
4. 추론 금지 규칙(lines 빈 배열 + [추론 금지])이 걸리면 해당 선을 만들지 않는다
5. 등급 → confidence: A=high, B=medium, C=low. C는 ask 문장을 needs_confirmation에 넣는다
6. sa_cm는 항상 null (공장 기준). 수치를 만들지 않는다

## 3. 스티치 사전 (ISO 4915)

| 번호 | 한국어 | English | 현장 용어 | 클래스 |
|---|---|---|---|---|
| 101 | 단환봉(1사 체인) | Single-thread chainstitch | — | 100 |
| 103 | 공그르기(블라인드) | Blind stitch | 공그르기·스쿠이 [확인 필요] | 100 |
| 301 | 본봉 | Lockstitch | 본봉 | 300 |
| 304 | 지그재그 본봉(바택) | Zigzag lockstitch (bartack) | 간도메 [확인 필요] | 300 |
| 401 | 이중환봉 | 2-thread chainstitch | 체인 [확인 필요] | 400 |
| 406 | 2본침 커버스티치 | 2-needle bottom coverstitch | 삼봉 | 400 |
| 407 | 3본침 커버스티치 | 3-needle bottom coverstitch | 삼봉 [확인 필요] | 400 |
| 504 | 3사 오버로크 | 3-thread overedge | 3사 오바 | 500 |
| 514 | 4사 오버로크 | 4-thread overedge (2-needle) | 4사 오바 | 500 |
| 516 | 5사 세이프티 | 5-thread safety stitch (401+504) | 5사 오바 [확인 필요] | 500 |
| 602 | 2본침 상하 커버 | 2-needle top & bottom cover | 삼봉(윗실 장식) [확인 필요] | 600 |
| 605 | 3본침 상하 커버 | 3-needle top & bottom cover | [확인 필요] | 600 |
| 607 | 4본침 플랫록 | 4-needle flatlock | 플랫심 [확인 필요] | 600 |
| hand | 손바느질 | Hand sewing (no ISO class) | 손작업 | — |

## 4. 봉제 형태 프리셋

`verified=false`는 PRD 20-1 밖에서 이번에 추가했거나 ISO 4916 클래스가 확인되지 않은 것.

| id | 한국어 | English | ISO 4916 클래스 | verified |
|---|---|---|---|---|
| plain | 일반 봉제 | Plain seam | 1 | True |
| french | 통솔 | French seam | 1 [확인 필요] | False |
| flat_felled | 쌈솔 | Flat-felled seam | 2 | True |
| bound | 바이어스 감싸기 | Bound seam | 3 | True |
| lapped | 겹쳐박기 | Lapped seam | 2 | True |
| flatlock | 플랫록 | Flatlock | [확인 필요] | False |
| bonded | 접착·실링 | Bonded / sealed | — | True |
| edge_turned | 접어박기(단처리) | Turned edge / hem | 6 [확인 필요] | False |
| band_attach | 밴드·립 달기 | Band / rib attach | 1 [확인 필요] | False |
| gather_attach | 개더 달기 | Gathered seam | 1 [확인 필요] | False |
| set_on | 덧대 달기(레이스·아플리케) | Set-on / appliqué | 5 [확인 필요] | False |
| attach_item | 부속 달기(단추·비즈) | Attach item | 7 [확인 필요] | False |

## 5. 규칙

선: `seam from→to (view)`. 기본 봉제: preset / 스티치 / 상침 줄 수. 범위: 품목군 / 품목 / 소재.

### 5-1. 공통 (CM)

| id | 범위 | 조건 | 추론하는 선 | 기본 봉제 | 등급 | 근거 | 확인 질문 |
|---|---|---|---|---|---|---|---|
| IR-CM-01 | any/any/any | front.side_seam visible | side UA→HEM_S (back) | — | A | 옆선은 앞·뒤판이 만나는 한 선이라 뒤 뷰에도 같은 위치에 그린다 | — |
| IR-CM-02 | top/any/any | sleeve.set_in\|sleeve.drop\|sleeve.sleeveless; no raglan | shoulder HPS→SP (front+back) | plain / 301 / 0 | A | 앞·뒤판이 따로 재단되면 어깨 봉제선이 있다. 앞 뷰에서 가려져도 그린다 (예외: 니트 원통·일체 재단(돌먼)) | — |
| IR-CM-03 | top/any/any | front.armhole visible | armhole SP→UA (back) | — | A | 진동 봉제선은 소매를 한 바퀴 돌아 뒤에도 있다 (DR-13) | — |
| IR-CM-04 | any/any/any | front horizontal seam ends at side seam (waist\|empire\|tier\|hem band\|yoke.skirt) | <same id> CB@<same ratio>→HEM_S~UA@<same> (back) | — | A | 옆선에서 끝나는 가로 절개는 뒤판에서 같은 높이로 이어진다 (예외: 앞판만 있는 배색 패널 (옆선 앞에서 끝나면 앞만)) | — |
| IR-CM-05 | any/any/any | collar present | neck CFN→HPS (front); back_neck CBN→HPS (back) | plain / 301 / 0 | A | 칼라는 목둘레 봉제선에 달린다. 칼라에 가려도 봉제선은 기록(그리기는 hidden 레이어 선택) | — |
| IR-CM-06 | any/any/woven | hem has visible single stitch line | hem HEM_C→HEM_S (front+back) | edge_turned / 301 / 1 | B | 보이는 상침 1줄 = 접어박기 | — |
| IR-CM-07 | any/any/woven | hem has no visible stitch; fabric not knit | hem HEM_C→HEM_S (front+back) | edge_turned / 103 / 0 | C | 상침 없는 우븐 밑단은 공그르기(블라인드) 가능성 | 밑단 처리: 공그르기 / 말아박기 / 안감 연결 중 무엇입니까? |
| IR-CM-08 | any/any/any | front princess\|front waist dart; fitted | princess\|dart <mirror pattern>→<> (back) | — | B | 앞에 프린세스·다트로 몸에 맞춘 옷은 뒤에도 같은 계열의 맞춤선이 있는 경우가 많다 | 뒤 맞춤: 프린세스 / 다트 / 없음? |
| IR-CM-09 | any/any/any | visible on one side only (pocket, appliqué, asymmetric panel) | — | — | A | [추론 금지] 한쪽에만 보이는 디테일은 반대쪽에 복제하지 않는다 (mirror=false) | — |
| IR-CM-10 | any/any/any | back view not in images | — | — | A | [추론 금지] 뒤 장식(자수·비즈·프린트)·뒤 주름·뒤 포켓은 앞에서 추정하지 않는다. 뒤 뷰 머리에 '뒤: 사진 없음 — 구조선만 추정' 표기 | — |
| IR-CM-11 | any/any/any | input_type == worn_photo | — | — | A | [추론 금지] 착용 주름·당김선은 재봉선이 아니다 (DR-07). 선 판정은 봉제 상침·색 경계·단차가 있을 때만 | — |
| IR-CM-12 | any/any/any | any inferred line | — | — | A | [숫자 금지] 추론은 선의 존재·끝점만. 길이·폭은 비율 판독 또는 핏 프리셋·템플릿 기본값(추정)으로만 채운다 | — |
### 5-2. 셔츠·블라우스 (SH)

| id | 범위 | 조건 | 추론하는 선 | 기본 봉제 | 등급 | 근거 | 확인 질문 |
|---|---|---|---|---|---|---|---|
| IR-SH-01 | top/shirt/woven | front yoke seam visible (shoulder line moved forward) | back_yoke CBN+param:yoke_depth→seam:armhole (back); front_yoke seam:neck→seam:armhole (front) | lapped / 301 / 1 | A | 앞으로 넘어온 어깨선 = 뒤 요크가 어깨를 덮은 것. 뒤 요크선이 반드시 있다 (PRD DR-27) | — |
| IR-SH-02 | top/shirt/woven | back yoke (seen or IR-SH-01) | — | lapped / 301 / 1 | B | 셔츠 요크는 겉·안 2겹(더블 요크)이 일반적. 안 요크는 그리지 않고 BOM·봉제 사양에 기록 | 요크: 2겹 / 1겹? |
| IR-SH-03 | top/shirt/woven | collar.point\|collar.button_down | collar_stand_seam STAND_CF→HPS (front); collar_stand_seam CBN→HPS (back) | plain / 301 / 1 | A | 셔츠 칼라는 밴드(대) 위에 깃이 달린 2부품. 밴드 이음선이 앞·뒤에 있다 (DR-15 한 번만) | — |
| IR-SH-04 | top/shirt/woven | collar\|cuff\|placket present | — | bonded / — / 0 | B | 칼라·밴드·커프스·앞단에는 접착 심지가 일반적 → BOM 심지 행 + 사양표 interlining | 심지 부위·종류 확인 |
| IR-SH-05 | top/shirt/woven | collar.button_down | — | — | C | 버튼다운 칼라는 뒤 칼라 CB 단추가 있는 경우도 있다 (뒤 사진 없으면 그리지 않고 질문) | 뒤 칼라 CB 단추 있음 / 없음? |
| IR-SH-06 | top/shirt/woven | cuff.barrel\|cuff.french (long sleeve) | sleeve_placket CUFF_O~CUFF_I@0.5→param:sleeve_placket_length (back); cuff_seam CUFF_O→CUFF_I (front+back) | plain / 301 / 1 | A | 커프스를 여미려면 소매 트임이 필요하다. 트임은 뒤 뷰 소매 뒤쪽에 그린다 | — |
| IR-SH-07 | top/shirt/woven | cuff present; sleeve fullness at cuff | cuff_pleats CUFF_O~CUFF_I@*→<> (back) | — | B | 커프스 쪽 소매 여유는 턱 2개 전후로 정리하는 것이 일반적 (개수는 사진·기본값) | 소매 턱 수·방향? |
| IR-SH-08 | top/shirt/woven | side seam & underarm seam (casual/oxford/dress shirt) | side UA→HEM_S (front+back); underarm_sleeve UA→CUFF_I (front+back) | flat_felled / 401 / 2 | B | 남성·캐주얼 셔츠 옆선·소매 밑선은 쌈솔이 관행 (PRD 20-1 flat_felled 비고) (예외: 여성 블라우스는 IR-SH-09) | 쌈솔 / 일반(오버로크)? |
| IR-SH-09 | top/blouse/woven | side seam, light fabric | side UA→HEM_S (front+back) | plain / 301+504 / 0 | C | 블라우스는 일반 봉제 + 3사 오버로크 또는 통솔 | 옆선: 오버로크 / 통솔? |
| IR-SH-10 | top/shirt/woven | hem.curved | hem HEM_C→HEM_S (front+back) | edge_turned / 301 / 1 | B | 라운드 밑단은 좁게 두 번 접어 본봉 1줄 | — |
| IR-SH-11 | top/shirt/woven | front placket with 2 visible stitch lines | placket_seam STAND_CF→HEM_C (front) | lapped / 301 / 2 | B | 겉 앞단(덧단) = 앞단 양쪽 상침 2줄 | — |
| IR-SH-12 | top/shirt/woven | buttons on CF, no placket stitch visible | — | edge_turned / 301 / 0 | C | 상침이 안 보이면 프렌치 앞단(접은단)일 가능성 | 앞단: 겉단 / 프렌치 / 히든? |
| IR-SH-13 | top/shirt/woven | patch pocket | — | lapped / 301 / 1 | B | 패치 포켓은 겉에서 끝상침. 입구 양 끝 보강(바택 또는 삼각 상침)은 선택 | 포켓 입구 보강: 바택 / 삼각 / 없음? |
### 5-3. 니트 (KN)

| id | 범위 | 조건 | 추론하는 선 | 기본 봉제 | 등급 | 근거 | 확인 질문 |
|---|---|---|---|---|---|---|---|
| IR-KN-01 | top/tshirt/knit | knit jersey body | side UA→HEM_S (front+back) | plain / 514 / 0 | B | 니트 티셔츠 옆선은 4사 오버로크가 관행 (예외: 원통(튜블러) 몸판이면 옆선 없음) | 옆선 있음(4사) / 원통 몸판? |
| IR-KN-02 | top/tshirt/knit | shoulder seam | shoulder HPS→SP (front+back) | plain / 514 / 0 | B | 어깨는 4사 오버로크 + 늘림 방지 테이프가 일반적 → BOM 테이프 행 | 어깨 테이프 있음 / 없음? |
| IR-KN-03 | top/tshirt/knit | armhole set-in sleeve | armhole SP→UA (front+back) | plain / 514 / 0 | B | 니트 소매 달기는 4사 오버로크 | — |
| IR-KN-04 | top/tshirt/knit | neck.crew + trim.rib | neck_trim CFN→HPS (front); back_neck_trim CBN→HPS (back) | band_attach / 514 / 0 | B | 립은 4사로 달고, 봉제선 옆 커버스티치 상침이 보이면 confirmed (ISO 406/602 계열) | — |
| IR-KN-05 | top/tshirt/knit | crew rib neck | back_neck_tape HPS→HPS' (back) | lapped / 301 / 1 | C | 뒷목 테이프(어깨~어깨) 가능성. 템플릿 back_neck_tape 토글 | 뒷목 테이프 있음 / 없음? |
| IR-KN-06 | top/tshirt/knit | hem or sleeve hem with 2 parallel stitch lines | hem HEM_C→HEM_S (front+back); sleeve_hem CUFF_O→CUFF_I (front+back) | edge_turned / 406 / 2 | B | 두 줄 평행 상침 = 2본침 커버스티치(삼봉) | — |
| IR-KN-07 | top/sweat/knit | rib cuff\|rib hem | cuff_seam CUFF_O→CUFF_I (front+back); hem_band HEM_C→HEM_S (front+back) | band_attach / 514 / 0 | B | 맨투맨·후드 립은 4사로 단다 | — |
| IR-KN-08 | top/any/knit | raised flat seam with zigzag-like surface | — | flatlock / 607 / 0 | C | 겉에 납작하게 보이는 이음 = 플랫록 가능성 (스포츠웨어) | 플랫록 / 오버로크 + 커버? |
| IR-KN-09 | top/tshirt/knit | neck binding with 2 lines | neck_trim CFN→HPS (front) | bound / 406 / 2 | B | 바인딩 넥은 커버 두 줄로 감싼다 | — |
### 5-4. 원피스·장식 (DR)

| id | 범위 | 조건 | 추론하는 선 | 기본 봉제 | 등급 | 근거 | 확인 질문 |
|---|---|---|---|---|---|---|---|
| IR-DR-01 | dress/any/woven | fitted bodice, no front opening, woven | cb_seam CBN→CB@0.5 (back) | plain / 301+504 / 0 | B | 머리가 들어갈 여밈이 앞에 없으면 뒤중심 콘실 지퍼가 일반적. 지퍼 길이는 [확인 필요] | 여밈: 뒤 콘실 / 옆 콘실 / 뒤 단추? |
| IR-DR-02 | dress/any/any | waist seam visible front | waist WAIST_C→WAIST_S (back) | plain / 301+504 / 0 | A | IR-CM-04의 원피스 적용. 허리 절개는 뒤에도 같은 높이 | — |
| IR-DR-03 | dress/any/any | tier seams visible front | tier CB@t→seam:side (back) | gather_attach / 301+504 / 0 | A | 티어 이음은 몸통을 한 바퀴 돈다. 개더가 보이면 개더 달기 | — |
| IR-DR-04 | dress/any/woven | sheer / lace / chiffon shell | — | french / 301 / 0 | B | 비치는 원단은 시접이 보이므로 통솔 또는 말아박기를 쓴다 | 시접: 통솔 / 오버로크? |
| IR-DR-05 | dress/any/woven | sheer shell, opaque underlayer visible | — | — | A | 비치는 겉감 아래 불투명 층이 보이면 안감·속치마가 있다 → lining 행 필수 | — |
| IR-DR-06 | dress/any/woven | sheer shell, no underlayer visible | — | — | C | 안감 유무는 사진으로 확정 불가 | 안감: 전체 / 몸판만 / 스커트만 / 없음? |
| IR-DR-07 | any/any/any | ruffle\|frill attached to edge or seam | ruffle_attach <edge start>→<edge end> (front+back) | gather_attach / 301+504 / 0 | B | 러플은 개더 잡아 본봉 후 3사 오버로크로 시접 정리 | — |
| IR-DR-08 | any/any/any | ruffle\|frill free edge, light fabric | — | edge_turned / 504 / 0 | C | 러플 끝은 3사 말아박기(롤 오바) 또는 좁은 접어박기 | 러플 끝: 롤 오바 / 접어박기? |
| IR-DR-09 | any/any/any | sleeve.puff | armhole SP→UA (front+back) | gather_attach / 301+504 / 0 | A | 퍼프 소매는 소매산에 개더가 있다 (보이는 개더 = confirmed) | — |
| IR-DR-10 | any/any/any | sleeve.puff\|sleeve.bishop with gathered opening, no cuff band visible | — | edge_turned / 301 / 1 | C | 소매부리 개더는 고무줄 터널 또는 바이어스 감싸기 | 소매부리: 고무줄 / 바이어스 / 커프? |
| IR-DR-11 | dress/any/woven | sleeveless or no collar, no visible binding at neck/armhole | facing_neck CFN→HPS (inside) | — | B | 겉에 단처리가 안 보이는 우븐 목·진동은 안단 또는 안감으로 마무리 | 목·진동 마무리: 안단 / 안감 / 바이어스? |
| IR-DR-12 | any/any/any | lace insert\|lace yoke | yoke_line <insert outline>→<> (front) | set_on / 301 / 1 | C | 레이스는 덧대 박기(아플리케식) 또는 이음 봉제. 레이스 끝 스캘럽 사용 여부 | 레이스 부착: 덧대기 / 이음? |
| IR-DR-13 | any/any/any | bead\|sequin cluster | — | attach_item / hand / 0 | C | 비즈·스팽글은 손작업 또는 전문 업체 작업. 위치는 디테일 확대도 + 수량은 BOM | 비즈: 손작업 / 기계 / 외주? |
| IR-DR-14 | dress/any/any | empire seam front | empire CB@e→seam:side (back) | plain / 301+504 / 0 | B | 가슴 밑 절개는 뒤에도 이어지는 것이 일반적 (뒤 셔링 처리도 있음) | 뒤: 같은 절개 / 셔링? |
### 5-5. 하의 (BT)

| id | 범위 | 조건 | 추론하는 선 | 기본 봉제 | 등급 | 근거 | 확인 질문 |
|---|---|---|---|---|---|---|---|
| IR-BT-01 | bottom/pants/any | outseam visible | inseam CROTCH→HEM_IN (front+back); front_rise TOP_REF→CROTCH (front); back_rise TOP_REF→CROTCH (back) | plain / 301+504 / 0 | A | 바지는 안솔기·밑위가 반드시 있다 | — |
| IR-BT-02 | bottom/pants/woven | J-stitch on front | fly_j TOP_REF→CF@fly (front) | lapped / 301 / 1 | A | J 스티치 = 앞 지퍼 여밈. 끝에 바택 (DR-09·30) | — |
| IR-BT-03 | bottom/jeans/woven | jean front pockets | hip_yoke CB@y→WB_S~HEM_OUT@y (back) | flat_felled / 401 / 2 | B | 청바지는 뒤 요크와 뒤 패치 포켓이 관행 (뒤 사진 없으면 선만, 포켓 개수·모양은 질문) | 뒤 요크·뒤 포켓 모양? |
| IR-BT-04 | bottom/skirt/woven | no visible closure, flat waistband | cb_seam TOP_REF→CB@0.3 (back) | plain / 301+504 / 0 | B | 고무줄이 아닌 스커트는 뒤 또는 옆 콘실 지퍼 | 지퍼: 뒤 / 옆? |
| IR-BT-05 | bottom/any/any | gathered waist, no closure | — | band_attach / 301 / 1 | B | 개더 허리 + 여밈 없음 = 고무줄 허리 밴드 | — |
| IR-BT-06 | bottom/pants/any | belt loops visible front | — | attach_item / 301 / 0 | C | 뒤 CB 벨트 고리 1개가 일반적이지만 개수는 확인 | 벨트 고리 총 개수? |
### 5-6. 아우터 (OT)

| id | 범위 | 조건 | 추론하는 선 | 기본 봉제 | 등급 | 근거 | 확인 질문 |
|---|---|---|---|---|---|---|---|
| IR-OT-01 | outer/jacket/woven | lining visible at hem/cuff/inside | facing_front CFN→HEM_C (inside) | — | B | 안감 재킷은 앞 안단에 안감을 잇고, 밑단·소매단에서 안감 여유(주름분)를 둔다 → 안쪽 뷰 + 안감 BOM | — |
| IR-OT-02 | outer/jacket/woven | collar.notched | gorge CF@g→HPS (front); roll_line CF@b→HPS (front) | plain / 301 / 0 | A | 테일러드 칼라 = 앞 안단(라펠) + 겉·안 칼라. 고지선이 있다 | — |
| IR-OT-03 | outer/jacket/woven | front of tailored jacket | — | bonded / — / 0 | B | 재킷 앞판·안단·칼라에는 접착 심지 관행 | 심지 부위·종류? |
| IR-OT-04 | outer/any/woven | two-piece sleeve back seam visible | sleeve_under_seam UA→CUFF_I (front+back) | plain / 301 / 0 | A | 두 장 소매는 윗소매·밑소매 이음이 2개 | — |
| IR-OT-05 | outer/any/any | vent.cb | cb_seam CBN→HEM_C (back) | plain / 301 / 0 | A | 뒤 트임이 있으면 뒤중심 봉제선이 있다 | — |
| IR-OT-06 | outer/jacket/woven | no lining visible, open inside | — | bound / 301 / 0 | C | 홑겹 재킷은 시접을 바이어스로 감싸거나 쌈솔 | 시접 처리: 바이어스 / 쌈솔 / 오버로크? |
| IR-OT-07 | outer/any/any | collar.hood | hood_center CBN→CB@hood (back) | plain / 301+504 / 0 | B | 후드는 가운데 이음 또는 3장(가운데 패널) 구조 | 후드: 2장 / 3장? |
### 5-7. 여밈 (CL)

| id | 범위 | 조건 | 추론하는 선 | 기본 봉제 | 등급 | 근거 | 확인 질문 |
|---|---|---|---|---|---|---|---|
| IR-CL-01 | any/any/any | buttonholes visible | — | — | A | 구멍 반대쪽 앞판 CF 위에 단추 (DR-09) | — |
| IR-CL-02 | any/any/any | closure overlap not visible | — | — | B | 여밈 방향 = 성별 기본값 (DR-10, 결정 D13). 사진에 겹침이 보이면 그 값이 우선(confirmed) | — |
| IR-CL-03 | any/any/any | buttons partly hidden (fold, hair, hand) | — | — | C | 보이는 피치로 같은 간격 연장. 개수는 '추정' | 단추 총 개수? |
| IR-CL-04 | any/any/any | zipper with no visible teeth, only seam | — | — | B | 이빨 없이 봉제선만 = 콘실 지퍼 (DR-11) | — |

## 6. 요청하신 예의 처리

- **셔츠 앞 요크 → 뒤 요크:** IR-SH-01 (A). 앞 뷰 `front_yoke` seam:neck→seam:armhole, 뒤 뷰 `back_yoke` CBN+param:yoke_depth→seam:armhole. 깊이는 사진으로 못 읽으면 템플릿 `yoke_depth` 기본값(추정).
- **니트 티셔츠 옆선 → 4사 오버로크:** IR-KN-01 (B), ISO 4915 514. 원통 몸판일 수 있어 질문을 남긴다.
- **안감 있는 재킷 → 안단 처리 다름:** IR-OT-01 (B) 앞 안단 CFN→HEM_C 안쪽 뷰 + 안감 여유, IR-OT-02 (A) 테일러드 칼라 고지선, IR-OT-03 (B) 심지.

## 7. [확인 필요]

- 모든 시접 값 (공장 기준으로 비움), 땀수 (D09)
- ISO 4916 클래스: french·flatlock(PRD 20-1)과 v1 추가 프리셋 5종
- 스티치 현장 용어: 공그르기·스쿠이, 간도메, 5사 오바, 체인, 플랫심
- B 등급 관행의 업계 비율 (통계 출처 없음, 실무 경험 기준 [내부 기준])
- 청바지 옆솔기 516 / 안솔기 401 쌈솔 관행 (IR-BT-03 범위 밖으로 둠)
