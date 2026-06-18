import json, re, os, datetime
DIR = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(DIR,'raw.json')))
store = "tokyo-yamagawa-dmc"
out=[]
for e in d['data']['products']['edges']:
    n=e['node']; num=n['id'].split('/')[-1]; title=n['title']
    m=re.match(r'^【([^】]+)】\s*(.*)$', title)
    date=m.group(1) if m else ""; name=m.group(2) if m else title
    short=re.split(r'[｜|]', name,1)[0].strip()
    v=n['variants']['edges'][0]['node'] if n['variants']['edges'] else {}
    out.append({"name":short,"fullname":name,"date":date,
        "price":int(float(v.get('price','0'))),"available":v.get('inventoryQuantity',0),
        "status":n['status'],"storeUrl":n.get('onlineStoreUrl') or f"https://mt-tokyo.com/products/{n['handle']}",
        "adminUrl":f"https://admin.shopify.com/store/{store}/products/{num}",
        "image":(n.get('featuredImage') or {}).get('url','')})
out.sort(key=lambda x:(-(x['available'] or 0), x['name']))
meta={"total":len(out),"active":sum(1 for x in out if x['status']=='ACTIVE'),
      "instock":sum(1 for x in out if (x['available'] or 0)>0),
      "withdate":sum(1 for x in out if x['date'])}
gen=datetime.datetime.now().strftime('%Y-%m-%d')
json.dump({"meta":meta,"programs":out,"generated":gen},
          open(os.path.join(DIR,'data.json'),'w'),ensure_ascii=False,indent=2)
print("meta:",meta)
