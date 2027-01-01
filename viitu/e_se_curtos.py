"""Tem 'E se você…' em vídeo CURTO dando certo no Brasil? Busca Shorts recentes e mede o canal de cada um (API, ~1.000 unidades).
python3 viitu/e_se_curtos.py <saida.json>"""
import json, statistics as st, sys
from concurrent.futures import ThreadPoolExecutor as T
sys.path.insert(0,'/home/user/Viitu-Shorts')
from viitu import youtube_api as yt
Q=['e se você','e se você animação 3d','e se você tivesse poder','e se o tempo parasse','e se você pudesse animação','e se sua mãe animação','e se você nunca','história animada 3d e se']
def b(q): return yt._get('search',100,part='id',q=q,type='video',videoDuration='short',order='viewCount',publishedAfter='2026-10-15T00:00:00Z',relevanceLanguage='pt',regionCode='BR',maxResults=50)['items']
ids=set()
with T(4) as p:
    for q,r in zip(Q,p.map(lambda q:(b(q)),Q)): ids|={x['id']['videoId'] for x in r}
ids=list(ids); V=[]
for k in range(0,len(ids),50): V+=yt._get('videos',1,part='snippet,statistics,contentDetails',id=','.join(ids[k:k+50]))['items']
import re
ese=lambda t: bool(re.search(r'\be se\b',t.lower()))
V=[v for v in V if ese(v['snippet']['title']) and (v['snippet'].get('defaultAudioLanguage') or v['snippet'].get('defaultLanguage') or 'pt').startswith('pt') and yt.duracao_segundos(v['contentDetails']['duration'])<=180]
chs=list({v['snippet']['channelId'] for v in V}); C={}
for k in range(0,len(chs),50):
    for c in yt._get('channels',1,part='snippet,statistics',id=','.join(chs[k:k+50]))['items']: C[c['id']]=c
def up(cid):
    try:
        i=[x['contentDetails']['videoId'] for x in yt._get('playlistItems',1,part='contentDetails',playlistId='UU'+cid[2:],maxResults=50)['items']]
        return cid,[dict(id=x['id'],t=x['snippet']['title'],d=yt.duracao_segundos(x['contentDetails']['duration']),v=int(x['statistics'].get('viewCount',0)),p=x['snippet']['publishedAt'][:10]) for x in yt._get('videos',1,part='snippet,statistics,contentDetails',id=','.join(i))['items']]
    except Exception as e: return cid,[]
with T(6) as p: U=dict(p.map(up,chs))
out=[]
for cid,c in C.items():
    cu=[x for x in U.get(cid,[]) if 0<x['d']<=180]; e=[x for x in cu if ese(x['t'])]
    out.append(dict(id=cid,nome=c['snippet']['title'],criado=c['snippet']['publishedAt'][:10],ins=int(c['statistics'].get('subscriberCount',0)),curtos=len(cu),ese=e,longos=len(U.get(cid,[]))-len(cu),achados=[dict(id=v['id'],t=v['snippet']['title'],v=int(v['statistics'].get('viewCount',0)),d=yt.duracao_segundos(v['contentDetails']['duration']),p=v['snippet']['publishedAt'][:10]) for v in V if v['snippet']['channelId']==cid]))
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False)
print(len(ids),'achados',len(V),'e se pt',len(out),'canais')
for c in sorted(out,key=lambda c:-max([x['v'] for x in c['achados']+c['ese']]))[:45]:
    e=c['ese']; top=max(c['achados']+e,key=lambda x:x['v'])
    print(f"{c['nome'][:26]:26} {c['criado']} ins {c['ins']:>8} ese {len(e):2}/{c['curtos']:2} med {int(st.median([x['v'] for x in e])) if e else 0:>8} | {top['v']:>9} {top['d']:3}s {top['p']} {top['id']} {top['t'][:60]}")
