from youtube import *
from collections import OrderedDict
ch=OrderedDict()
for q in ['fisioterapia deportiva','fisio lesiones futbolistas explicadas','fisioterapeuta deportivo shorts lesion','test dolor de hombro fisio shorts','fisioterapia deporte dolor rodilla correr shorts','lesión futbolista explicada fisioterapeuta','fisio deportivo gym dolor hombro press banca']:
    d=init(get('https://www.youtube.com/results?search_query='+urllib.parse.quote(q)+'&hl=es&gl=ES'))
    if not d: continue
    for v in walk(d,'shortsLockupViewModel'):
        vid=next(walk(v,'videoId'),None); t=v.get('accessibilityText','')
        if vid and re.search(r'millones| mil ',t): ch.setdefault(vid,t)
print(len(ch))
import concurrent.futures as cf
def who(vid):
    h=get('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+vid)
    try: j=json.loads(h); return vid,j['author_name'],j['author_url']
    except Exception: return vid,None,None
with cf.ThreadPoolExecutor(4) as ex:
    R=list(ex.map(who,list(ch)[:90]))
agg={}
for v,n,u in R:
    if u: agg.setdefault((n,u),[]).append(ch[v].replace(' - reproducir Short','')[-110:])
for k,l in sorted(agg.items(),key=lambda x:-len(x[1])): print(k,len(l),l[:3])
