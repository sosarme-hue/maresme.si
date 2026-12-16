import sys,json,urllib.request,urllib.parse,time
UA={'User-Agent':'PenedesSiBot/1.0 (https://penedes.si; guide builder)'}
def get(u):
    for i in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(int(e.headers.get('retry-after') or 20)+2)
    raise SystemExit('429')
if __name__=='__main__':
    lang,title=sys.argv[1],sys.argv[2]
    d=get(f'https://{lang}.wikipedia.org/w/api.php?action=query&format=json&prop=extracts&explaintext=1&redirects=1&titles='+urllib.parse.quote(title))
    for p in d['query']['pages'].values(): print(p.get('extract','')[:int(sys.argv[3]) if len(sys.argv)>3 else 6000])
