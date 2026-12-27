from youtube import *
import statistics as st, concurrent.futures as cf
C=['Fisiosportj.a','lesionespordentro','Clinify-es','Elfisiocurioso-v8i','FisioRichi','fisioteduca','RehabilitacionSegura','PHYSIOWODS','octaviojavier1-d3y','FisioShortss','Opendissect']
def nv(t):
    m=re.search(r'(\d[\d.,]*)?\s*(mil|mill\w+)?(?: de)?\s*visualizaci',t or '')
    if not m: return 0
    u=m.group(2) or ''; x=float((m.group(1) or '1').replace('.','').replace(',','.'))
    return int(x*(1e6 if u.startswith('mill') else 1e3 if u=='mil' else 1))
def one(c):
    h=get(f'https://www.youtube.com/@{c}/shorts?hl=es&gl=ES'); d=init(h)
    L=[]
    for v in walk(d,'shortsLockupViewModel'):
        a=v.get('accessibilityText',''); L.append((nv(a),a.replace(' - reproducir Short','')))
    subs=[x for x in re.findall(r'"content":"([^"]{1,60})"',h) if 'suscriptor' in x]
    return c,subs[:1],L
with cf.ThreadPoolExecutor(4) as ex:
    for c,s,L in ex.map(one,C):
        vs=[x[0] for x in L]
        print('\n##',c,s,'n',len(L),'mediana',st.median(vs) if vs else '-')
        print(' recientes',vs[:14])
        for x in sorted(L,reverse=True)[:7]: print('  +',x[1][:150])
        for x in sorted(L)[:3]: print('  -',x[1][:120])
