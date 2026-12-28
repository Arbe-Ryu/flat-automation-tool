import json,subprocess,urllib.parse,sys,time,statistics as st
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
cat=sys.argv[1]; kws=sys.argv[2:]
out=[];seen=set()
for kw in kws:
  for page in (1,2):
    for g in search(kw,page):
        no=g['goodsNo']
        if no in seen or g.get('displayGenderText')!='여성': continue
        seen.add(no)
        a=actual(no)
        if not a or not a.get('sizes'): continue
        for s in a['sizes']:
            nm=s['name'].strip().upper()
            if nm in ('M','66','M(66)','66(M)'):
                out.append({"goodsNo":no,"name":g['goodsName'],"brand":g.get('brandName'),"kw":kw,"type":a.get('typeName'),"size":s['name'],
                  "url":f"https://www.musinsa.com/products/{no}","api":f"https://goods-detail.musinsa.com/api2/goods/{no}/actual-size",
                  "items":{i['name']:i['value'] for i in s['items']}})
                break
        time.sleep(0.15)
json.dump(out,open(f"ms_{cat}.json","w"),ensure_ascii=False,indent=1)
print(cat,len(out))
