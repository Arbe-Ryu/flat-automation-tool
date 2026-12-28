import json,subprocess,urllib.parse,re,time,html
UA="Mozilla/5.0"
def get(u):
    r=subprocess.run(["curl","-s","-m","20","-A",UA,u],capture_output=True).stdout.decode('utf-8','ignore')
    try: return json.loads(r)
    except: return None
def search(kw,page):
    u=f"https://api.musinsa.com/api2/dp/v1/plp/goods?gf=F&keyword={urllib.parse.quote(kw)}&sortCode=POPULAR&page={page}&size=60&caller=SEARCH"
    d=get(u); return d['data']['list'] if d and d.get('data') else []
KEYS=('목너비','소매통','밑단','가슴','어깨','암홀','진동','소매길이','옷길이','총장','소맷부리','소매부리','목깊이')
def tables(s):
    out=[]
    for t in re.findall(r'<table.*?</table>',s,flags=re.S|re.I):
        rows=[]
        for tr in re.findall(r'<tr.*?</tr>',t,flags=re.S|re.I):
            cells=[html.unescape(re.sub(r'<.*?>','',c)).strip() for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',tr,flags=re.S|re.I)]
            if cells: rows.append(cells)
        if rows and any(r[0].replace(' ','') in ('사이즈','SIZE','Size') for r in rows) and any(any(k in r[0] for k in ('목너비','소매통')) for r in rows):
            out.append(rows)
    return out
kws=["에잇세컨즈 우먼 반소매 티셔츠","에잇세컨즈 반소매 티셔츠 여성","빈폴레이디스 반소매 티셔츠","구호 반소매 티셔츠","구호플러스 반소매 티셔츠","르베이지 반소매 티셔츠","에잇세컨즈 슬림핏 반소매","에잇세컨즈 레귤러 반소매 티셔츠","빈폴레이디스 티셔츠","에잇세컨즈 라운드넥 티셔츠"]
out=[];seen=set()
for kw in kws:
  for page in (1,2):
    gl=search(kw,page)
    for g in gl:
        no=g['goodsNo']
        if no in seen: continue
        seen.add(no)
        d=get(f"https://goods-detail.musinsa.com/api2/goods/{no}")
        if not d or not d.get('data'): continue
        dd=d['data']; s=json.dumps(dd,ensure_ascii=False).replace('\\n','').replace('\\"','"')
        tb=tables(s)
        if tb:
            out.append({"goodsNo":no,"name":g.get('goodsName'),"brand":g.get('brandName'),"styleNo":dd.get('styleNo'),"sex":dd.get('sex'),
                        "url":f"https://www.musinsa.com/products/{no}","api":f"https://goods-detail.musinsa.com/api2/goods/{no}","tables":tb,
                        "category":json.dumps(dd.get('category'),ensure_ascii=False)[:200]})
        time.sleep(0.1)
    print(kw,page,len(gl),len(out),flush=True)
    json.dump(out,open("ms_tables.json","w"),ensure_ascii=False,indent=1)
print('done',len(out))
