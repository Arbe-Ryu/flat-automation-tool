import json,csv
from it_data import *
SM=json.load(open('statsm.json'))
P2='IT size chart PDF p.2'
MSU='무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/msm_sources.csv, L/100 그룹)'
IF='https://ifit.ai.kr/magazine/mens-clothing-size-guide/'
i=MSZ.index(50); B={k:M[k][3][i] for k in M}
def r2(x): x=round(x,2); return int(x) if x==int(x) else x
def mid(t): return (t[0]+t[1])/2
def ms(c,k):
    v=SM[c]['L100'].get(k); return (v['med'],v['p5'],v['p95'],v['n']) if v else None
# category index: 0 shirt,1 fitted jacket,2 loose jacket/fitted coat,3 coat,4 raincoat
CAT={'셔츠':0,'재킷':1,'코트':3}
HDR=['품목','POM 코드','POM(한)','POM(영)','측정 방법','기본값(cm)','최솟값','최댓값','관계 제약','출처 URL','비고','여유 구분(PDF)','범위 근거','IT 계산값','무신사 중앙값(L/100)','차이(IT−무신사)','무신사 P5~P95','공공 정장 치수표 100호(ifit 인용)']
IFV={('셔츠','chest'):54,('셔츠','shoulder'):46,('셔츠','length'):76,('재킷','chest'):52,('재킷','waist'):46,('재킷','shoulder'):46,('재킷','sleeve'):63,('재킷','length'):72}
out=[]
def circ(item,code,ko,en,how,row,mkey,rel=''):
    c=CAT[item]; e=MG[row][3][c]; body=B[{'torace':'torace','vita':'vita','fianchi':'fianchi'}[row]]
    d=(body+mid(e))/2; lo=(body+e[0])/2; hi=(body+e[1])/2
    note=f'IT 50 인체 {M[row][1]} {body} + "{MG_COLS[c][0]}" 여유 {f(e[0])}~{f(e[1])}(중앙 {mid(e):g}) → ÷2'
    if ('M',row,c) in SUSPECT:
        note+=f'. [판독 확인 필요] 인쇄값 2~18로 계산함. 12~18이 맞다면 기본값 {(body+15)/2:g}, 최솟값 {(body+12)/2:g}'
    if row=='vita': note+='. 한국 남성 허리(Size Korea 6차 30대 83,6 / 20대 78,8)는 IT 50 허리 90보다 작음 → 한국 체형 보정 시 IT 46(82)~44(79) 허리 사용 권장'
    m=ms({'셔츠':'shirt','재킷':'jacket','코트':'coat'}[item],mkey) if mkey else None
    out.append([item,code,ko,en,how,r2(d),r2(lo),r2(hi),rel,P2+(f'; 비교 {MSU}' if m else ''),note+(f'. 무신사 L/100 n={m[3]}' if m else ''),MG_COLS[c][1],f'"{MG_COLS[c][0]}" 칸 자체 범위',r2(d),m[0] if m else '',r2(d-m[0]) if m else '',f'{m[1]}~{m[2]}' if m else '',IFV.get((item,{'torace':'chest','vita':'waist','fianchi':'hip'}[row]),'')])
def sh(item,code):
    c=CAT[item]; e=MG['spalle'][3][c]; body=2*B['spalle']; d=body+mid(e)
    m=ms({'셔츠':'shirt','재킷':'jacket','코트':'coat'}[item],'어깨너비')
    out.append([item,code,'어깨너비','Shoulder width','SP~SP 직선',r2(d),r2(body+e[0]),r2(body+e[1]),'목너비 < 어깨너비 [원리]',P2+f'; 비교 {MSU}',f'인체 ½어깨 23×2=46 + 어깨 여유 {f(e[0])}~{f(e[1])}. 전체 어깨에 더하는 것으로 해석. ½어깨에 더하면 {2*(B["spalle"]+mid(e)):g} → 확인 필요. 무신사 값이 큰 것은 드롭숄더 경향',MG_COLS[c][1],'칸 자체 범위',r2(d),m[0],r2(d-m[0]),f'{m[1]}~{m[2]}',IFV.get((item,'shoulder'),'')])
def arm(item,code):
    c=CAT[item]; e=MG['incavo'][3][c]; body=B['ascell']; d=body+mid(e)
    out.append([item,code,'진동 깊이 (겨드랑 깊이 + 진동 내림)','Armhole depth','PDF 겨드랑 깊이 기준점 → 진동 밑점 [기준점 확인 필요]',r2(d),r2(body+e[0]),r2(body+e[1]),'진동 깊이 < 총장 [원리]',P2,f'겨드랑 깊이 25,5 + 진동 내림 {f(e[0])}~{f(e[1])}. 무신사 "암홀"(직선)과 측정법이 달라 비교하지 않음',MG_COLS[c][1],'칸 자체 범위',r2(d),'','','',''])
def wl(item,code):
    c=CAT[item]; e=MG['lvita'][3][c]; body=B['lvita']
    if e is None:
        out.append([item,code,'허리선 위치 (뒤 허리길이)','Back waist length','뒷목점~허리선',body,'','','',P2,'셔츠 칸은 "------------"(값 없음) → 인체값 49 그대로','셔츠·조끼','PDF 값 없음',body,'','','','']); return
    out.append([item,code,'허리선 위치 (뒤 허리길이)','Back waist length','뒷목점~허리선 [기준점 확인 필요]',r2(body+mid(e)),r2(body+e[0]),r2(body+e[1]),'허리선 위치 < 총장 [원리]',P2,f'인체 49 + 허리길이 여유 {f(e[0])}~{f(e[1])}',MG_COLS[c][1],'칸 자체 범위',r2(body+mid(e)),'','','',''])
def neck(item,code):
    c=CAT[item]; e=MG['scollo'][3][c]
    ext='셔츠 칸은 값 없음. 칼라 둘레 = 목둘레 + [확인 필요]' if e is None else f'목둘레선 여유 {f(e[0])}~{f(e[1])}(목너비/파임을 넓히는 분량으로 해석, 확인 필요)'
    out.append([item,code,'목둘레 (인체 기준)','Neck circumference (body)','인체 목둘레',B['collo'],'','','칼라 둘레 ≥ 인체 목둘레 [원리]',P2,ext,MG_COLS[c][1],'—',B['collo'],'','','',''])
def musinsa(item,code,ko,en,how,cat,k,rel='',note=''):
    m=ms(cat,k)
    if not m: out.append([item,code,ko,en,how,'','','',rel,'—','확인 필요 '+note,'—','—','','','','','']); return
    out.append([item,code,ko,en,how,m[0],m[1],m[2],rel,MSU,f'PDF에 없음 → 무신사 L/100 중앙값·P5~P95 (n={m[3]}). '+note,'—','무신사 P5~P95','',m[0],'',f'{m[1]}~{m[2]}',IFV.get((item,{'총장':'length','소매길이':'sleeve'}.get(k,'')),'')])
def blank(item,code,ko,en,how,rel='',note=''):
    out.append([item,code,ko,en,how,'','','',rel,'—','확인 필요. '+note,'—','—','','','','',''])
# shirt
I='셔츠'
musinsa(I,'MSH-A','총장','Body length','HPS~밑단','shirt','총장','총장 > 진동 깊이 [원리]')
circ(I,'MSH-B','가슴 단면','Chest width (1/2)','진동 밑점 아래 평면','torace','가슴단면','소매부리 ≤ 암홀 [관행]')
circ(I,'MSH-X1','허리 단면','Waist width (1/2)','허리선 평면','vita',None,'허리 ≤ 가슴 (피티드)')
circ(I,'MSH-C','밑단 단면 (엉덩이 여유 적용)','Hem width (1/2)','밑단 평면','fianchi','밑단단면','셔츠 밑단이 엉덩이 높이에 걸리면 밑단 ≥ 엉덩이 완성치 [원리]')
sh(I,'MSH-D'); arm(I,'MSH-E')
musinsa(I,'MSH-F','소매 길이','Sleeve length','SP~커프스 끝','shirt','소매길이','','P5 30은 반소매 혼입. 참고: IT 50 인체 팔길이 66(p.2). 공공 정장 셔츠 100호 소매 86은 화장(CB 기준)으로 보임')
musinsa(I,'MSH-G','커프스 폭 (단면)','Cuff width','커프스 단면','shirt','소매부리단면','커프스 둘레 ≥ 인체 손목둘레 23 (IT 50) [원리: 손이 빠져야 하는 것은 아니지만 손목 통과]')
neck(I,'MSH-H'); wl(I,'MSH-I')
blank(I,'MSH-X2','소매통 단면','Bicep (1/2)','진동 밑점 수직','소매통 단면 ≥ 인체 위팔둘레/2 = 17 (IT 50 위팔 34) [원리]','PDF에 위팔 여유 없음')
# tee
I='티셔츠'
for code,ko,en,how,k,rel,nt in [('MTS-A','총장','Body length','HPS~밑단','총장','',''),('MTS-B','가슴 단면','Chest (1/2)','진동 밑점 아래 평면','가슴단면','','PDF에 티셔츠 칸 없음. 인체 가슴 100 대비 여유 +12 = 셔츠 칸(10~14)과 같은 수준'),
 ('MTS-C','밑단 단면','Hem (1/2)','밑단 평면','밑단단면','',''),('MTS-D','어깨너비','Shoulder','SP~SP','어깨너비','목너비 < 어깨너비 [원리]','인체 어깨 46보다 +5 → 드롭숄더 경향. 레귤러 핏이면 46~47(인체+셔츠 여유 1~1,5)'),
 ('MTS-E','소매 길이','Sleeve','SP~소매단','소매길이','',''),('MTS-F','소매부리 단면','Sleeve opening','소매단 평면','소매부리단면','소매부리 ≤ 소매통 [원리]',''),('MTS-G','암홀 (직선)','Armhole straight','SP~진동 밑점','암홀','','')]:
    musinsa(I,code,ko,en,how,'tee',k,rel,nt)
# pants
I='팬츠'
musinsa(I,'MPT-01','허리 단면','Waist (1/2)','허리밴드 위끝 평면','pants','허리단면','허리 ≤ 엉덩이 [원리]','IT 50 인체 허리 90(½=45)보다 작음 → 한국 남성 100호의 하의는 허리 기준 IT 44~46 체형(79~82)에 해당 (Size Korea 6차 20대 78,8, 30대 83,6). PDF에 바지 여유 없음')
musinsa(I,'MPT-04','엉덩이 단면','Hip (1/2)','엉덩이 위치 평면','pants','엉덩이단면','2×허벅지 ≥ 엉덩이 [원리]','IT 50 인체 엉덩이 102(½=51) → 여유 +12')
out.append([I,'MPT-05','엉덩이 위치 (허리부터)','Hip depth','허리선~엉덩이선 수직',B['alt_fianchi'],M['alt_fianchi'][3][0],M['alt_fianchi'][3][-1],'엉덩이 위치 < 앞밑위 [원리]',P2,'인체값(엉덩이 길이). 범위는 IT 44~54 사이즈 폭','—','PDF 44~54 값',B['alt_fianchi'],'','','',''])
musinsa(I,'MPT-06','앞 밑위','Front rise','샅점~앞 허리 위끝','pants','밑위','앞밑위 > 인체 밑위 깊이 26 (IT 50) [원리: 샅 여유]','')
musinsa(I,'MPT-08','허벅지 단면','Thigh (1/2)','샅 아래 평면','pants','허벅지단면','밑단 ≤ 허벅지')
out.append([I,'MPT-10','무릎 위치 (샅에서)','Knee position from crotch','샅점~무릎선',r2(B['ginocchio']-B['cavallo']),'','','무릎 위치 < 인심 [원리]',P2,'종합: 인체 무릎 길이 61 − 밑위 깊이 26 = 35. 두 값의 시작점이 모두 허리선이라고 가정 → 확인 필요. 허리부터 무릎까지는 61','—','—',r2(B['ginocchio']-B['cavallo']),'','','',''])
musinsa(I,'MPT-11','밑단 단면','Leg opening (1/2)','밑단 평면','pants','밑단단면','')
musinsa(I,'MPT-13','아웃심 (총장)','Outseam','허리 위끝~밑단','pants','총장','아웃심 > 인심 [원리]','참고: IT 50 인체 바지 길이 110(p.2)')
out.append([I,'MPT-12','인심','Inseam','샅~밑단','','','','인심 ≈ 아웃심 − 앞밑위 [원리 근사]','—','확인 필요. 원리 근사값: 무신사 중앙값 107 − 34 = 73 (참고)','—','—','','','','',''])
# jacket
I='재킷'
musinsa(I,'MJK-01','총장','Body length','HPS(또는 뒷목)~밑단','jacket','총장')
circ(I,'MJK-02','가슴 단면','Chest (1/2)','진동 밑점 아래 평면','torace','가슴단면','재킷 가슴 ≥ 셔츠 가슴 [관행: 겹쳐 입음]')
circ(I,'MJK-03','허리 단면','Waist (1/2)','허리선 평면','vita',None,'허리 ≤ 가슴')
circ(I,'MJK-X1','엉덩이(밑단) 단면','Hip (1/2)','엉덩이 위치 평면','fianchi','밑단단면','')
sh(I,'MJK-05'); arm(I,'MJK-X2'); wl(I,'MJK-X3'); neck(I,'MJK-X4')
musinsa(I,'MJK-07','소매 길이','Sleeve','SP~소매단','jacket','소매길이','','참고: IT 50 인체 팔길이 66')
musinsa(I,'MJK-08','소매부리 단면','Sleeve opening','소매단 평면','jacket','소매부리단면','소매부리 ≤ 소매통 [원리]')
blank(I,'MJK-09','소매통 단면','Bicep (1/2)','진동 밑점 수직','소매통 단면 ≥ 인체 위팔/2 = 17 [원리]')
# coat
I='코트'
musinsa(I,'MCT-01','총장','Body length','HPS~밑단','coat','총장','','하프~롱 혼합(P5 72)')
circ(I,'MCT-02','가슴 단면','Chest (1/2)','진동 밑점 아래 평면','torace','가슴단면','코트 가슴 ≥ 재킷 가슴 [관행]')
circ(I,'MCT-X1','허리 단면','Waist (1/2)','허리선 평면','vita',None,'')
circ(I,'MCT-X2','엉덩이 단면','Hip (1/2)','엉덩이 위치 평면','fianchi','밑단단면','')
sh(I,'MCT-03'); arm(I,'MCT-X3'); wl(I,'MCT-X4'); neck(I,'MCT-X5')
musinsa(I,'MCT-04','소매 길이','Sleeve','SP~소매단','coat','소매길이','','P95 90은 화장(CB 기준)이 섞인 값 → 측정 기준 통일 필요')
musinsa(I,'MCT-05','소매부리 단면','Sleeve opening','소매단 평면','coat','소매부리단면','')
with open('../pom_defaults_men_v1.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh); w.writerow(HDR); w.writerows(out)
json.dump(out,open('m1.json','w'),ensure_ascii=False)
for x in out: print(x[0],x[1],x[2],x[5],x[6],x[7],'|',x[13],x[14],x[15],x[17])
