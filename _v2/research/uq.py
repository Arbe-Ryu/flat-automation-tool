import json,re,html,subprocess,urllib.parse,sys,time
UA="Mozilla/5.0"
def get(u):
    return subprocess.run(["curl","-s","-A",UA,u],capture_output=True).stdout.decode('utf-8','ignore')
def search(q,limit=100):
    u="https://www.uniqlo.com/jp/api/commerce/v5/ja/products?q="+urllib.parse.quote(q)+f"&limit={limit}&offset=0"
    d=json.loads(get(u)); return [(it['productId'],it['name'],it.get('genderName')) for it in d['result']['items']]
def sizepage(pid):
    n=pid.split('-')[0].lstrip('E')
    u=f"https://www.uniqlo.com/jp/ja/size/{n}_size.html"
    s=get(u)
    rows={}
    for tb in re.findall(r'<table.*?</table>',s,flags=re.S):
        trs=re.findall(r'<tr.*?</tr>',tb,flags=re.S)
        cells=[[html.unescape(re.sub(r'<[^>]+>','',c)).strip() for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',tr,flags=re.S)] for tr in trs]
        if not cells: continue
        hdr=cells[0]
        for r in cells[1:]:
            for i,h in enumerate(hdr[1:],1):
                if i<len(r): rows.setdefault(r[0],{})[h]=r[i]
    return u,rows
if __name__=="__main__":
    cat=sys.argv[1]; qs=sys.argv[2:]
    seen={};out=[]
    for q in qs:
        for pid,name,g in search(q):
            if g!='WOMEN' or pid in seen: continue
            seen[pid]=1
            u,rows=sizepage(pid)
            if rows: out.append({"pid":pid,"name":name,"url":u,"rows":rows})
            time.sleep(0.3)
    json.dump(out,open(f"uq_{cat}.json","w"),ensure_ascii=False,indent=1)
    for o in out:
        print(o['pid'],o['name'],{k:v.get('M') for k,v in o['rows'].items()})
