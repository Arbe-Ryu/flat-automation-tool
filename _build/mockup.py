from PIL import Image, ImageDraw, ImageFont
W,H=1800,1100
PAPER=(251,248,241); INK=(29,43,74); GRID=(228,222,208); RED=(192,57,43); AMB=(214,137,16); GRN=(46,125,50); GREY=(120,120,120)
F='/usr/share/fonts/truetype/sand-box/google/Nanum Gothic/NanumGothic-Regular.ttf'
FB='/usr/share/fonts/truetype/sand-box/google/Nanum Gothic/NanumGothic-Bold.ttf'
def f(s,b=False): return ImageFont.truetype(FB if b else F,s)
im=Image.new('RGB',(W,H),(236,232,222)); d=ImageDraw.Draw(im)
# top app bar
d.rectangle([0,0,W,54],fill=INK); d.text((24,15),'도식화·작업지시서  |  STYLE-001  예시 셔츠  v1.2 (작성 중)',font=f(20,True),fill='white')
for i,t in enumerate(['저장됨 11:05','미리보기','PDF/IMG 출력','발행']):
    x=W-560+i*135; d.rounded_rectangle([x,12,x+122,42],6,outline='white',fill=INK if i<3 else RED); d.text((x+14,18),t,font=f(15,i==3),fill='white')
# left index tabs
steps=[('01','기획 브리프','g'),('02','디자인 입력','g'),('03','기준 사이즈','g'),('04','도식화','a'),('05','치수·POM','a'),('06','원단·부자재','r'),('07','컬러·아트웍','a'),('08','봉제 사양','r'),('09','라벨·표시','r'),('10','패턴·그레이딩','n'),('11','샘플 의뢰','r'),('12','샘플 검토','n'),('13','양산 준비','n'),('14','품질·검품','n'),('15','포장·출고','n'),('16','점검·발행','r')]
col={'g':GRN,'a':AMB,'r':RED,'n':(170,170,170)}
for i,(n,t,s) in enumerate(steps):
    y=70+i*62; act=(n=='04')
    d.rounded_rectangle([10,y,230,y+54],8,fill=PAPER if act else (246,242,232),outline=INK if act else GRID,width=2 if act else 1)
    d.text((22,y+9),n,font=f(26,True),fill=INK); d.text((70,y+16),t,font=f(17,act),fill=INK)
    d.ellipse([205,y+20,219,y+34],fill=col[s])
# sheet
sx,sy,sw,sh=250,70,1130,1010
d.rectangle([sx,sy,sx+sw,sy+sh],fill=PAPER,outline=INK,width=2)
for gx in range(sx,sx+sw,20): d.line([gx,sy+150,gx,sy+sh],fill=GRID)
for gy in range(sy+150,sy+sh,20): d.line([sx,gy,sx+sw,gy],fill=GRID)
# title block
d.rectangle([sx,sy,sx+sw,sy+150],fill=PAPER,outline=INK,width=2)
d.text((sx+20,sy+14),'작업지시서  WORK ORDER / TECH PACK',font=f(26,True),fill=INK)
rows=[('브랜드','BRAND'),('품번','STYLE-001'),('품명','예시 셔츠'),('시즌','27SS'),('기준 사이즈','KR M (가슴 88)'),('샘플 단계','Proto+Fit 1차')]
for i,(k,v) in enumerate(rows):
    cx=sx+20+(i%3)*250; cy=sy+58+(i//3)*42
    d.rectangle([cx,cy,cx+240,cy+36],outline=INK); d.rectangle([cx,cy,cx+80,cy+36],fill=(240,235,222),outline=INK)
    d.text((cx+8,cy+9),k,font=f(14,True),fill=INK); d.text((cx+88,cy+9),v,font=f(14),fill=INK)
# 결재란
bx=sx+sw-300
for i,t in enumerate(['담당','검토','승인']):
    x=bx+i*95; d.rectangle([x,sy+14,x+90,sy+40],fill=(240,235,222),outline=INK); d.text((x+30,sy+19),t,font=f(15,True),fill=INK); d.rectangle([x,sy+40,x+90,sy+136],outline=INK)
d.ellipse([bx+14,sy+56,bx+76,sy+118],outline=RED,width=3); d.text((bx+26,sy+77),'담당',font=f(15,True),fill=RED)
d.text((bx+108,sy+80),'검토 대기',font=f(14),fill=GREY); d.text((bx+203,sy+80),'—',font=f(14),fill=GREY)
# flat image
fl=Image.open('proof_flats.png').convert('RGB'); fl=fl.resize((760,int(760*fl.height/fl.width)))
fl=fl.crop((0,0,760,int(fl.height*0.80)))
im.paste(fl,(sx+20,sy+175)); d=ImageDraw.Draw(im)
d.text((sx+24,sy+170),'STEP 04  도식화  FRONT / BACK',font=f(16,True),fill=INK)
# swatch boxes
for i,t in enumerate(['M01 겉감','M02 배색','T01 단추']):
    x=sx+810; y=sy+180+i*120
    d.rectangle([x,y,x+150,y+100],outline=INK); 
    for k in range(0,150,8): d.line([x+k,y+100,x+min(k+8,150),y+100],fill=PAPER)
    d.text((x+8,y+6),t,font=f(13,True),fill=INK); d.text((x+18,y+45),'스와치 부착 칸',font=f(13),fill=GREY)
    d.rectangle([x+160,y,x+300,y+100],outline=GRID); d.text((x+168,y+8),['코튼 100% 80s','TCX 11-0601','11.5mm 4H'][i],font=f(13),fill=INK)
# callout table
ty=sy+600
d.text((sx+20,ty),'콜아웃 / Callouts',font=f(16,True),fill=INK)
hdr=['ID','부위','지시','연결','상태']; ws=[60,140,420,140,130]
data=[('F01','칼라','스탠드 칼라 3.0','C02, A','확정'),('F02 ★','칼라 끝','버튼다운 단추 ×2','T02, C02','공장제안'),('F03','소매','커프스 + 트임','C07, G','확정'),('B01','뒤 요크','요크 절개 + 상침 0.5','C03','보류')]
sc={'확정':(217,234,211),'공장제안':(252,229,205),'보류':(244,204,204)}
y=ty+28; x=sx+20
for j,h in enumerate(hdr): d.rectangle([x,y,x+ws[j],y+30],fill=INK); d.text((x+8,y+7),h,font=f(14,True),fill='white'); x+=ws[j]
for r in data:
    y+=30; x=sx+20
    for j,v in enumerate(r):
        d.rectangle([x,y,x+ws[j],y+30],outline=INK,fill=sc.get(v,PAPER)); d.text((x+8,y+7),v,font=f(14),fill=INK); x+=ws[j]
d.text((sx+20,y+50),'비율 도식, 실척 아님 (기준 M POM 비율)  ·  ★ 정의적 특징',font=f(13),fill=GREY)
# memo sticky
d.rectangle([sx+830,sy+790,sx+1100,sy+930],fill=(255,244,196),outline=(230,210,140))
d.text((sx+845,sy+805),'실장 메모',font=f(15,True),fill=INK); d.text((sx+845,sy+835),'칼라 심지 두께는\n샘플실 회신 후 확정',font=f(14),fill=INK)
# right inspector
rx=1400; d.rectangle([rx,70,W-10,H-20],fill='white',outline=GRID)
d.text((rx+16,84),'치수 추정 / 재봉선 길이',font=f(18,True),fill=INK)
d.rounded_rectangle([rx+16,116,W-26,150],6,fill=(255,242,204)); d.text((rx+26,124),'AI 추정 예시값 · 확인 후 확정 (신뢰도: 중)',font=f(14),fill=(120,80,0))
pr=[('A 총장 HPS→밑단','62.0'),('C 가슴 1/2','52.0'),('F 어깨너비','38.5'),('G 소매길이','58.0'),('S1 옆선 (앞=뒤)','41.5'),('S2 진동둘레','46.0'),('S3 소매산 봉제선','47.5 (+1.5 이세)')]
y=166
for k,v in pr:
    d.rectangle([rx+16,y,W-26,y+38],outline=GRID); d.text((rx+24,y+10),k,font=f(14),fill=INK); d.rectangle([W-150,y+5,W-34,y+33],outline=INK); d.text((W-142,y+10),v,font=f(14,True),fill=INK); y+=40
d.text((rx+16,y+8),'숫자를 고치면 도식이 함께 바뀝니다',font=f(13),fill=GREY)
y+=50; d.text((rx+16,y),'발송 전 점검',font=f(18,True),fill=INK); y+=34
for t,c in [('빨강 4  (BOM 규격, 봉제 시접, 라벨, 샘플 일정)',RED),('주황 3  (공장제안 담당·마감 지정됨)',AMB),('초록 15',GRN)]:
    d.ellipse([rx+18,y+3,rx+34,y+19],fill=c); d.text((rx+44,y),t,font=f(14),fill=INK); y+=30
d.rounded_rectangle([rx+16,y+14,W-26,y+54],8,fill=(200,200,200)); d.text((rx+90,y+24),'빨강 0개일 때 발행 가능',font=f(15,True),fill='white')
im.save('ui_mockup.png'); print('ok')
