import json,csv
from it_data import *
v1=json.load(open('gen.json')); R1=v1['R']; R2=v1['R2']
P1='IT size chart PDF p.1'
MSU='무신사 https://www.musinsa.com/products/{goodsNo} + https://goods-detail.musinsa.com/api2/goods/{goodsNo}/actual-size (_v2/research/ms_sources.csv)'
i42=WSZ.index(42)
B={k:W[k][3][i42] for k in W}            # IT 42 body
B['torace']=84
G={'0°':0,'1°':1,'2°':2,'3°':3,'4°':4}
def mid(t): return (t[0]+t[1])/2
def ease(row,g): return WG[row][3][g]
def calc(body,row,g,half=True):
    lo_g=max(0,g-1); hi_g=min(4,g+1)
    d=body+mid(ease(row,g)); lo=body+ease(row,lo_g)[0]; hi=body+ease(row,hi_g)[1]
    k=2 if half else 1
    return round(d/k,2),round(lo/k,2),round(hi/k,2),f'{WG_COLS[lo_g]}~{WG_COLS[hi_g]} (인접 등급)'
def r2(x): 
    x=round(x,2); return int(x) if x==int(x) else x
# Musinsa (v1 values) median,p5,p95
MS={('티셔츠','chest'):(44.0,37.5,56.0),('티셔츠','shoulder'):(38.6,35.3,50.0),
 ('셔츠','chest'):(58.5,47.0,68.5),('셔츠','shoulder'):(47.1,39.0,54.5),
 ('팬츠','waist'):(37.0,34.0,40.0),('팬츠','hip'):(52.0,47.0,58.5),
 ('스커트','waist'):(36.1,33.0,39.25),('스커트','hip'):(49.0,43.0,54.0),
 ('원피스','chest'):(46.0,39.0,57.5),('원피스','waist'):(38.0,35.6,47.5),('원피스','hip'):(49.8,41.0,59.0),('원피스','shoulder'):(39.0,31.3,54.0),
 ('재킷','chest'):(51.5,46.5,58.0),('재킷','waist'):(37.5,37.5,41.0),('재킷','shoulder'):(44.0,40.0,49.3),
 ('코트','chest'):(60.0,53.0,63.5),('코트','shoulder'):(50.1,44.0,57.0)}
GRADE={'티셔츠':(0,'PDF 지정 없음 → 무신사 가슴 중앙값 44.0×2=88, 젖가슴 89 대비 여유 −1 → 0°(−4~0) 범위 안. 니트의 몸에 붙는 착용도 0° 정의("피부에 닿는 옷")와 맞음'),
 '셔츠':(1,'PDF 지정: 1° "camicette(블라우스)". 무신사 중앙값 여유는 +28로 4° 상한(24)도 넘음 → 오버핏 시장 경향. 규칙대로 PDF 지정을 따름'),
 '팬츠':(1,'PDF 지정: 1° "pantaloni"'),'스커트':(1,'PDF 지정: 1° "gonne"'),'원피스':(1,'PDF 지정: 1° "abiti"'),
 '재킷':(2,'PDF 지정: 2° "giacche, tailleur"'),'코트':(3,'PDF 지정: 3° "cappotti, soprabiti"')}
# which IT POMs per item: key -> (v1 code, row, body, half?, label)
ITP={'티셔츠':[('TS-B','chest'),('TS-E','shoulder'),('TS-F','armhole')],
 '셔츠':[('SH-B','chest'),('SH-X3','waist'),('SH-D','shoulder'),('SH-E','armhole')],
 '팬츠':[('PT-01','waist'),('PT-04','hip')],
 '스커트':[('SK-01','waist'),('SK-03','hip')],
 '원피스':[('OP-02','chest'),('OP-07','waist'),('OP-09','hip'),('OP-03','shoulder'),('OP-08','waistpos')],
 '재킷':[('JK-02','chest'),('JK-03','waist'),('JK-05','shoulder'),('JK-X1','hip'),('JK-X2','armhole')],
 '코트':[('CT-02','chest'),('CT-03','shoulder'),('CT-X1','waist'),('CT-X2','hip'),('CT-X3','armhole')]}
NEW={'JK-X1':('엉덩이 단면','Hip width (1/2)','엉덩이 위치 평면'),'JK-X2':('진동 깊이 (인체 겨드랑 깊이 + 진동 내림)','Armhole depth','PDF 겨드랑 깊이 기준점에서 진동 밑점까지 [기준점 확인 필요]'),
 'CT-X1':('허리 단면','Waist width (1/2)','허리선 평면'),'CT-X2':('엉덩이 단면','Hip width (1/2)','엉덩이 위치 평면'),'CT-X3':('진동 깊이','Armhole depth','JK-X2와 같음'),
 'TS-F':None,'SH-E':None,'SH-X3':None,'OP-08':None}
HDR=['품목','POM 코드','POM(한)','POM(영)','측정 방법','기본값(cm)','최솟값','최댓값','관계 제약','출처 URL','비고','여유 등급','범위 근거','IT 계산값','무신사 중앙값','차이(IT−무신사)','무신사 P5~P95']
out=[]
def itrow(item,code,kind,base):
    g=GRADE[item][0]
    if kind in('chest','waist','hip'):
        row={'chest':'seno','waist':'vita','hip':'fianchi'}[kind]; body=B[row]
        d,lo,hi,rng=calc(body,row,g)
        e=ease(row,g); note=f'IT 42 인체 {W[row][1]} {body} + {WG_COLS[g]} 여유 {f(e[0])}~{f(e[1])}(중앙 {mid(e):g}) = {body+mid(e):g} → ÷2'
        if kind=='hip' and item in('팬츠','스커트','원피스'): note+=f'. 한국 66 엉덩이 92 기준으로 보정하면 {(92+mid(e))/2:g}'
        if kind=='waist': note+=f'. 한국 66 허리 70 기준으로 보정하면 {(70+mid(e))/2:g}'
        if kind=='chest': note+=f'. 한국 66 가슴 88 기준이면 {(88+mid(e))/2:g}'
    elif kind=='shoulder':
        body=B['spalle']*2; e=ease('spalle',g); d=body+mid(e)
        lo_g=max(0,g-1);hi_g=min(4,g+1); lo=body+ease('spalle',lo_g)[0]; hi=body+ease('spalle',hi_g)[1]
        rng=f'{WG_COLS[lo_g]}~{WG_COLS[hi_g]} (인접 등급)'
        alt=2*(B['spalle']+mid(e))
        note=f'인체 ½어깨 19,5×2=39 + {WG_COLS[g]} 어깨 여유 {f(e[0])}~{f(e[1])}(중앙 {mid(e):g}). 해석 A(½어깨에 더함)이면 {alt:g} → 여유 적용 기준 확인 필요'
    elif kind=='armhole':
        body=B['ascell']; e=ease('incavo',g); d=body+mid(e)
        lo_g=max(0,g-1);hi_g=min(4,g+1); lo=body+ease('incavo',lo_g)[0]; hi=body+ease('incavo',hi_g)[1]
        rng=f'{WG_COLS[lo_g]}~{WG_COLS[hi_g]} (인접 등급)'
        note=f'겨드랑 깊이 17,5 + {WG_COLS[g]} 진동 내림 {f(e[0])}~{f(e[1])}(중앙 {mid(e):g}). PDF에 기준점이 없음(목점/어깨점) → PRD의 "HPS 수직" 진동 깊이와 같은 기준인지 확인 필요'
    elif kind=='waistpos':
        d=B['vita_dav']; lo=B['vita_die']; hi=B['vita_dav']; rng='인체 뒤 허리길이 41 ~ 앞 허리길이 43 (PDF)'
        note='여성 PDF에는 허리길이 여유가 없어서 인체값을 그대로 씀. 앞 허리길이는 HPS에서 가슴을 지나 재는 값으로 추정 → 수직 위치는 이보다 짧음, 확인 필요'
    ms=MS.get((item,kind))
    diff='' if not ms else r2(d-ms[0])
    gl=f'{WG_COLS[g]}' if kind!='waistpos' else '—'
    # base from v1
    if base:
        b=list(base)
    else:
        nm=NEW[code]; b=[item,code,nm[0],nm[1],nm[2],'','','','','','']
    b[5],b[6],b[7]=r2(d),r2(lo),r2(hi)
    b[9]=P1+'; '+('S6 등급 비교 https://weaverdee.com/pages/fit_vogue-butterick-mccall' if False else '')
    b[9]=P1 + (f'; 비교 {MSU}' if ms else '')
    b[10]=note+(f'. v1(무신사) 값 {ms[0]} ({ms[1]}~{ms[2]})' if ms else '')
    b+= [gl,rng,r2(d),ms[0] if ms else '',diff,f'{ms[1]}~{ms[2]}' if ms else '']
    return b
for item in ['셔츠','티셔츠','팬츠','스커트','원피스','재킷','코트']:
    codes={c:k for c,k in ITP[item]}
    done=set()
    for x in R1:
        if x[0]!=item: continue
        if x[1] in codes:
            out.append(itrow(item,x[1],codes[x[1]],x)); done.add(x[1])
        else:
            b=list(x)
            if 'S7' in str(b[9]): b[9]=str(b[9]).replace('S7',MSU,1)
            if b[1]=='SH-X1' or b[1]=='JK-09': b[8]=(b[8]+'; ' if b[8] else '')+'소매통 단면 ≥ 인체 위팔둘레/2 = 16 (IT 42 위팔 32) [원리: 팔이 들어가야 함]'
            if b[1] in('SH-F','JK-07','CT-04','OP-05'): b[10]=(b[10]+'. ' if b[10] else '')+'참고: IT 42 인체 팔길이 58 (p.1). 길이 여유는 PDF에 없음'
            b+=['—','v1 유지(무신사 P5~P95 또는 PRD)','','','','']
            out.append(b)
    for c,k in ITP[item]:
        if c not in done: out.append(itrow(item,c,k,None))
# extra: BP distance
e=ease('dist_seni',1)
out.append(['원피스','OP-+2','유두 간격 (BP 간격)','Bust-point distance','좌우 BP 사이 직선',r2(2*B['meta_dist_seno']+mid(e)),r2(2*B['meta_dist_seno']+ease('dist_seni',0)[0]),r2(2*B['meta_dist_seno']+ease('dist_seni',2)[1]),'가슴 다트 끝은 BP에서 [확인 필요] cm 떨어뜨림',P1,
 '[추가 제안] 인체 ½유두 간격 9×2=18 + 1° 여유 0,25~0,75. 여유가 전체 간격에 더하는 값인지는 확인 필요. 다트 위치를 정할 때 씀 (원피스·셔츠·재킷 공통)','1°','0°~2° (인접 등급)',r2(18+mid(e)),'','',''])
for x in R2: out.append(list(x[:10])+['[추가 제안] '+x[10],'—','v1 유지','','','',''])
with open('../pom_defaults_women_v2.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh); w.writerow(HDR); w.writerows(out)
json.dump(out,open('w2.json','w'),ensure_ascii=False)
for x in out:
    if x[11] not in('—',''): print(x[0],x[1],x[2],x[5],x[6],x[7],x[11],'IT',x[12],'MS',x[13],'diff',x[14])
