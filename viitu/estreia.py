"""Canal recém-criado precisa 'aquecer'? Mede a estreia dos canais novos de "e se": horas entre criar e postar, e views do 1º, 2º e 3º vídeo.
python3 viitu/estreia.py <saida do e_se_curtos.json> [criado desde AAAA-MM-DD]   (~3 unidades por canal)"""
import json, statistics as st, sys
from datetime import datetime as D
from concurrent.futures import ThreadPoolExecutor as T
sys.path.insert(0,'/home/user/Viitu-Shorts')
from viitu import youtube_api as yt
desde=sys.argv[2] if len(sys.argv)>2 else '2026-09-15'
L=[c for c in json.load(open(sys.argv[1])) if c['criado']>=desde and len(c['ese'])>=5]
h=lambda s: D.fromisoformat(s.replace('Z','+00:00'))
def f(c):
    try:
        k=yt._get('channels',1,part='snippet,statistics',id=c['id'])['items'][0]; ids=[]; tok=None
        for _ in range(10):
            a=dict(part='contentDetails',playlistId='UU'+c['id'][2:],maxResults=50)
            if tok: a['pageToken']=tok
            r=yt._get('playlistItems',1,**a); ids+=[x['contentDetails']['videoId'] for x in r['items']]; tok=r.get('nextPageToken')
            if not tok: break
        V=yt._get('videos',1,part='snippet,statistics',id=','.join(ids[-50:]))['items']; V.sort(key=lambda v:v['snippet']['publishedAt'])
        v=[int(x['statistics'].get('viewCount',0)) for x in V]
        return dict(nome=k['snippet']['title'],criado=k['snippet']['publishedAt'],gap=(h(V[0]['snippet']['publishedAt'])-h(k['snippet']['publishedAt'])).total_seconds()/3600,n=len(ids),completo=not tok,v=v,id1=V[0]['id'],max=max(v),med=st.median(v))
    except Exception as e: return dict(nome=c['nome'],erro=str(e)[:80])
with T(8) as p: R=list(p.map(f,L))
ok=[r for r in R if 'erro' not in r and r['completo']]; print(len(L),'canais;',len(ok),'completos;',[r['nome'] for r in R if 'erro' in r])
for r in sorted(ok,key=lambda r:r['gap']): print(f"{r['nome'][:24]:24} {r['criado'][:10]} estreia em {r['gap']:7.1f} h | 1º a 6º: {r['v'][:6]} | mediana {int(r['med'])} maior {r['max']} de {r['n']} | {r['id1']}")
for nome,g in (('até 24 h',[r for r in ok if r['gap']<=24]),('1 a 7 dias',[r for r in ok if 24<r['gap']<=168]),('mais de 7 dias',[r for r in ok if r['gap']>168])):
    if g: print(nome,len(g),'canais | mediana do 1º vídeo',int(st.median([r['v'][0] for r in g])),'| 2º',int(st.median([r['v'][1] for r in g])),'| 3º',int(st.median([r['v'][2] for r in g])),'| mediana das medianas',int(st.median([r['med'] for r in g])),'| com maior > 1 mi',sum(r['max']>1e6 for r in g))
print('1º vídeo abaixo de 1.000:',sum(r['v'][0]<1000 for r in ok),'de',len(ok),'| desses, chegaram a 100 mil depois:',sum(r['v'][0]<1000 and r['max']>1e5 for r in ok),'| a 1 mi:',sum(r['v'][0]<1000 and r['max']>1e6 for r in ok))
print('1º vídeo fica abaixo da mediana do canal:',sum(r['v'][0]<r['med'] for r in ok),'de',len(ok))
