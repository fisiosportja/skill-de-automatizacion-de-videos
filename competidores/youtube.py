import subprocess,urllib.parse,re,json,sys
def get(u):
    return subprocess.run(['curl','-sL','--max-time','40','-H','Accept-Language: es-ES,es;q=0.9','-H','Cookie: SOCS=CAI; CONSENT=YES+1','-A','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36',u],capture_output=True,text=True).stdout
def init(h):
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S); return json.loads(m.group(1)) if m else None
def walk(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield b
            yield from walk(b,k)
    elif isinstance(o,list):
        for x in o: yield from walk(x,k)
def tx(o): return (o or {}).get('simpleText') or ''.join(r.get('text','') for r in (o or {}).get('runs',[]))
if __name__=='__main__':
    for q in ['fisioterapia deportiva','fisioterapeuta dolor de hombro test shorts','fisio lesiones futbolistas explicadas','fisioterapia dolor rodilla ejercicios']:
        h=get('https://www.youtube.com/results?search_query='+urllib.parse.quote(q)+'&hl=es&gl=ES'); d=init(h)
        print('##',q,len(h),bool(d))
        if not d: print(h[:300]); continue
        for v in walk(d,'videoRenderer'):
            print(tx(v.get('title'))[:70],'|',tx(v.get('ownerText')),'|',tx(v.get('viewCountText')),'|',tx(v.get('publishedTimeText')),'|',tx(v.get('lengthText')),'|',next(walk(v.get('ownerText',{}),'canonicalBaseUrl'),''))
        for v in walk(d,'channelRenderer'): print('CANAL',tx(v.get('title')),tx(v.get('videoCountText')),tx(v.get('subscriberCountText')))
        for v in list(walk(d,'shortsLockupViewModel'))[:12]: print('SHORT',v.get('accessibilityText'))
