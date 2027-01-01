"""Canal recém-criado precisa 'aquecer'? Mede a estreia dos canais novos de "e se": horas entre criar e postar, e views do 1º, 2º e 3º vídeo.
python3 viitu/estreia.py <saida do e_se_curtos.json> [criado desde AAAA-MM-DD]   (~3 unidades por canal)
python3 viitu/estreia.py sorteio   (~1.700 unidades: acha os canais pela DATA da postagem, em 16 momentos espalhados, sem olhar views)"""
import json, statistics as st, sys
from datetime import datetime as D
from concurrent.futures import ThreadPoolExecutor as T
sys.path.insert(0,'/home/user/Viitu-Shorts')
from viitu import youtube_api as yt
desde=sys.argv[2] if len(sys.argv)>2 else '2026-09-15'
def sorteio():
    from datetime import timedelta as TD
    Q=['e se você','e se animação','e se você pudesse','e se você tivesse']; ini=D(2026,10,16,15)
    J=[(Q[i%4],(ini+TD(days=4.6*i,hours=5*i%24)).strftime('%Y-%m-%dT%H:%M:%SZ')) for i in range(16)]
    b=lambda j: yt._get('search',100,part='snippet',q=j[0],type='video',videoDuration='short',order='date',publishedBefore=j[1],publishedAfter='2026-10-01T00:00:00Z',relevanceLanguage='pt',regionCode='BR',maxResults=50)['items']
    with T(8) as p: I=[x for r in p.map(b,J) for x in r]
    import re
    ch=list({x['snippet']['channelId'] for x in I if re.search(r'\be se\b',x['snippet']['title'].lower())}); C=[]
    for k in range(0,len(ch),50): C+=yt._get('channels',1,part='snippet',id=','.join(ch[k:k+50]))['items']
    print(len(I),'vídeos por data;',len(ch),'canais com "e se" no título;',end=' ')
    return [dict(id=c['id'],nome=c['snippet']['title'],criado=c['snippet']['publishedAt'][:10]) for c in C if '2026-09-15'<=c['snippet']['publishedAt'][:10]<='2026-12-28']
L=sorteio() if sys.argv[1]=='sorteio' else [c for c in json.load(open(sys.argv[1])) if c['criado']>=desde and len(c['ese'])>=5]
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
    if g: print(nome,len(g),'canais | mediana do 1º vídeo',int(st.median([r['v'][0] for r in g])),'| 2º',int(st.median([r['v'][1] for r in g if r['n']>1] or [0])),'| 3º',int(st.median([r['v'][2] for r in g if r['n']>2] or [0])),'| mediana das medianas',int(st.median([r['med'] for r in g])),'| com maior > 1 mi',sum(r['max']>1e6 for r in g))
print('1º vídeo abaixo de 1.000:',sum(r['v'][0]<1000 for r in ok),'de',len(ok),'| desses, chegaram a 100 mil depois:',sum(r['v'][0]<1000 and r['max']>1e5 for r in ok),'| a 1 mi:',sum(r['v'][0]<1000 and r['max']>1e6 for r in ok))
print('1º vídeo fica abaixo da mediana do canal:',sum(r['v'][0]<r['med'] for r in ok),'de',len(ok))
mx=[r['max'] for r in ok]; print('maior vídeo do canal: nunca passou de 10 mil',sum(x<1e4 for x in mx),'| 10 a 100 mil',sum(1e4<=x<1e5 for x in mx),'| 100 mil a 1 mi',sum(1e5<=x<1e6 for x in mx),'| mais de 1 mi',sum(x>=1e6 for x in mx))
print('1º vídeo: mediana',int(st.median([r['v'][0] for r in ok])),'| menos de 100',sum(r['v'][0]<100 for r in ok),'| 100 a 999',sum(100<=r['v'][0]<1000 for r in ok),'| 1 a 10 mil',sum(1e3<=r['v'][0]<1e4 for r in ok),'| mais de 10 mil',sum(r['v'][0]>=1e4 for r in ok))
json.dump(ok,open((sys.argv[3] if len(sys.argv)>3 else '/dev/null'),'w'),ensure_ascii=False)
