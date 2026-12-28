import subprocess,re,html,json,time
ids=[308454532,308578354,308787282,308873217,308873215,308870913,308873378,308769832,308871226,308871039,308132002,307259097,309011315,309027991,308839596,308872263,308872260,308872286,308902218,308902571]
out=[]
for i in ids:
    u=f"https://www.wconcept.co.kr/Product/{i}"
    h=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0",u],capture_output=True).stdout.decode('utf-8','ignore')
    open(f"wc/{i}.html","w").write(h)
    brand=(re.search(r'"brandName":"([^"]+)"',h) or [None,''])[1]
    name=re.search(r'<title>(.*?)</title>',h,re.S); title=html.unescape(name.group(1)).strip() if name else ''
    pn=re.search(r'<h3 class="product cut"[^>]*>(.*?)</h3>',h,re.S)
    nm=html.unescape(re.sub(r'<.*?>','',pn.group(1))).strip() if pn else ''
    if not nm:
        m=re.search(r'"productName"\s*:\s*"([^"]+)"',h) or re.search(r"og:title\" content=\"([^\"]+)",h); nm=m.group(1) if m else title
    tabs=[]
    for t in re.findall(r'<table class="tbl_info".*?</table>',h,flags=re.S):
        rows=[[html.unescape(re.sub(r'<.*?>','',c)).strip() for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',tr,flags=re.S)] for tr in re.findall(r'<tr.*?</tr>',t,flags=re.S)]
        rows=[r for r in rows if r]
        if rows and rows[0][0]=='사이즈': tabs.append(rows)
    sex='여성' if ('우먼' in nm or '레이디스' in brand or 'LADIES' in brand.upper()) else ''
    print(i,len(h),brand,nm[:50],len(tabs))
    out.append(dict(goodsNo=i,name=nm,brand=brand,styleNo=(re.search(r'\(?([0-9A-Z]{10})\)?\s*$',nm) or [None,''])[1],url=u,api=u,tables=tabs))
    time.sleep(0.5)
json.dump(out,open('wc_tables.json','w'),ensure_ascii=False,indent=1)
