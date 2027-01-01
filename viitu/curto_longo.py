"""CURTO x LONGO no nicho 'E se você…': views de curto e de longo de cada canal (YouTube Data API, ~150 unidades).
python3 viitu/curto_longo.py <saida.json>"""
import json, statistics as st, sys
sys.path.insert(0,'/home/user/Viitu-Shorts')
from viitu import youtube_api as yt
R='/home/user/Viitu-Shorts/dados/canal_novo/'
br=[(c['id'],c['nome'],'br') for c in json.load(open(R+'onda_e_se_canais.json'))]
v=yt._get('videos',1,part='snippet',id='stwzw1QF1vg')['items'][0]['snippet']
toi=yt._get('channels',1,part='snippet',forHandle='toi-histoire')['items'][0]
L=br+[(v['channelId'],v['channelTitle'],'cara'),(toi['id'],'TOI','toi')]
out=[]
for i,(cid,nome,g) in enumerate(L):
    try:
        ids,tok=[],None
        while len(ids)<150:
            r=yt._get('playlistItems',1,part='contentDetails',playlistId='UU'+cid[2:],maxResults=50,**({'pageToken':tok} if tok else {}))
            ids+=[x['contentDetails']['videoId'] for x in r['items']]; tok=r.get('nextPageToken')
            if not tok: break
        c=yt._get('channels',1,part='snippet,statistics',id=cid)['items'][0]; vs=[]
        for k in range(0,len(ids),50):
            for x in yt._get('videos',1,part='snippet,statistics,contentDetails',id=','.join(ids[k:k+50]))['items']:
                vs.append(dict(id=x['id'],t=x['snippet']['title'],d=yt.duracao_segundos(x['contentDetails']['duration']),v=int(x['statistics'].get('viewCount',0)),p=x['snippet']['publishedAt'][:10]))
        out.append(dict(id=cid,nome=c['snippet']['title'],g=g,criado=c['snippet']['publishedAt'][:10],ins=int(c['statistics'].get('subscriberCount',0)),vs=vs))
    except Exception as e: print('erro',nome,str(e)[:120])
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False)
m=lambda x: int(st.median(x)) if x else None
for c in sorted(out,key=lambda c:-c['ins']):
    cu=[x['v'] for x in c['vs'] if 0<x['d']<=180]; lo=[x['v'] for x in c['vs'] if x['d']>180]; dl=[x['d']/60 for x in c['vs'] if x['d']>180]
    print(f"{c['g']:4} {c['nome'][:30]:30} {c['criado']} ins {c['ins']:>8} | curtos {len(cu):3} med {m(cu)} max {max(cu or [0])} | longos {len(lo):3} med {m(lo)} max {max(lo or [0])} dur {round(st.median(dl),1) if dl else '-'}")
