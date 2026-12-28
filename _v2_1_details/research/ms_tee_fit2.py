import json,subprocess,urllib.parse,sys,time
UA="Mozilla/5.0"
def get(u):
    r=subprocess.run(["curl","-s","-m","20","-A",UA,u],capture_output=True).stdout.decode('utf-8','ignore')
    try: return json.loads(r)
    except: return None
def search(kw,page):
    u=f"https://api.musinsa.com/api2/dp/v1/plp/goods?gf=F&keyword={urllib.parse.quote(kw)}&sortCode=POPULAR&page={page}&size=60&caller=SEARCH"
    d=get(u); return d['data']['list'] if d and d.get('data') else []
def actual(no):
    d=get(f"https://goods-detail.musinsa.com/api2/goods/{no}/actual-size")
    return d['data'] if d and d.get('data') else None
kws=["스파오 우먼 반팔 티셔츠","탑텐 여성 반팔 티셔츠","무신사 스탠다드 우먼 반팔 티셔츠","지오다노 여성 반팔 티셔츠","에잇세컨즈 우먼 반소매","슬림 반팔 티셔츠 여성 베이직","골지 반팔 티셔츠 여성","레귤러 크루넥 반팔 여성"]
out=[];seen=set()
for kw in kws:
  for page in (1,2,3):
    for g in search(kw,page):
        no=g['goodsNo']
        if no in seen or g.get('displayGenderText')!='여성': continue
        seen.add(no)
        a=actual(no)
        if not a or not a.get('sizes'): continue
        for s in a['sizes']:
            nm=s['name'].strip().upper().replace(' ','')
            if nm in ('M','66','M(66)','66(M)','M/66','66/M'):
                out.append({"goodsNo":no,"name":g['goodsName'],"brand":g.get('brandName'),"kw":kw,"type":a.get('typeName'),"size":s['name'],
                  "url":f"https://www.musinsa.com/products/{no}","api":f"https://goods-detail.musinsa.com/api2/goods/{no}/actual-size",
                  "items":{i['name']:i['value'] for i in s['items']}})
                break
        time.sleep(0.12)
    print(kw,page,len(out),flush=True)
json.dump(out,open("ms_tee_fit2.json","w"),ensure_ascii=False,indent=1)
print('done',len(out))
