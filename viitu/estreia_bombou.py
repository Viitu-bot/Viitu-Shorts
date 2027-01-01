"""Como começaram os canais que BOMBARAM (>= 100 mil num vídeo) e os que não, na amostra por sorteio do viitu/estreia.py.
python3 viitu/estreia_bombou.py baixa <sorteio.json> <saida.json>   (~700 unidades)  ·  python3 viitu/estreia_bombou.py mede <saida.json>"""
import sys
if sys.argv[1]=='baixa':
    import json,sys,re,statistics as st; sys.path.insert(0,'/home/user/Viitu-Shorts')
    from datetime import datetime as D
    from concurrent.futures import ThreadPoolExecutor as T
    from viitu import youtube_api as yt
    R=json.load(open(sys.argv[2])); h=lambda s:D.fromisoformat(s.replace('Z','+00:00'))
    ch={}
    for k in range(0,len(R),50):
        for v in yt._get('videos',1,part='snippet',id=','.join(r['id1'] for r in R[k:k+50]))['items']: ch[v['id']]=v['snippet']['channelId']
    def f(r):
        c=ch[r['id1']]; P=[];tok=None
        while True:
            a=dict(part='snippet,contentDetails',playlistId='UU'+c[2:],maxResults=50)
            if tok:a['pageToken']=tok
            x=yt._get('playlistItems',1,**a); P+=[(i['contentDetails']['videoPublishedAt'],i['contentDetails']['videoId'],i['snippet']['title']) for i in x['items'] if i['contentDetails'].get('videoPublishedAt')]; tok=x.get('nextPageToken')
            if not tok: break
        P.sort(); r['cid']=c; r['P']=P[:50]; r['ese']=sum(bool(re.search(r'\be se\b',p[2].lower())) for p in P)/len(P); return r
    with T(8) as p: R=list(p.map(f,R))
    json.dump(R,open(sys.argv[3],'w'),ensure_ascii=False); print(len(R))
else:
    import json,statistics as st
    from datetime import datetime as D
    from scipy.stats import mannwhitneyu as mw, fisher_exact as fe
    R=json.load(open(sys.argv[2])); h=lambda s:D.fromisoformat(s.replace('Z','+00:00'))
    for r in R:
        d0=h(r['criado']); t=[h(p[0]) for p in r['P']]; n=min(len(t),len(r['v'])); r['ok']=abs(len(t)-len(r['v']))==0
        r['gap']=(t[0]-d0).total_seconds()/3600; r['s1']=sum((x-t[0]).total_seconds()<7*86400 for x in t); r['d2']=(t[1]-t[0]).total_seconds()/3600 if len(t)>1 else None
        r['idade']=(D.fromisoformat('2027-01-01T21:00:00+00:00')-t[0]).days
        i=next((i for i,x in enumerate(r['v'][:n]) if x>=1e5),None); r['i']=i; r['di']=(t[i]-t[0]).total_seconds()/86400 if i is not None else None
    print('alinhados',sum(r['ok'] for r in R),'de',len(R),'| pelo menos metade "e se":',sum(r['ese']>=.5 for r in R))
    def rel(R,tit):
        W=[r for r in R if r['max']>=1e5]; N=[r for r in R if r['max']<1e5]; print(f'\n==== {tit}: {len(R)} canais, {len(W)} bombaram (>=100 mil), {sum(r["max"]>=1e6 for r in W)} >1 mi')
        for n,g in (('BOMBOU',W),('NAO',N)):
            q=lambda L:[round(x,1) for x in st.quantiles(L,n=4)]
            print(n,len(g),'| espera h quartis',q([r['gap'] for r in g]),'| 1o video quartis',q([r['v'][0] for r in g]),'| 1o<1000:',sum(r['v'][0]<1000 for r in g),'1-10mil:',sum(1e3<=r['v'][0]<1e4 for r in g),'10-100mil',sum(1e4<=r['v'][0]<1e5 for r in g),'>100mil:',sum(r['v'][0]>=1e5 for r in g),'| videos na 1a semana',q([r['s1'] for r in g]),'| 1o->2o h',q([r['d2'] for r in g if r['d2'] is not None]),'| idade',q([r['idade'] for r in g]))
        print('p espera',round(mw([r['gap'] for r in W],[r['gap'] for r in N]).pvalue,3),'p semana1',round(mw([r['s1'] for r in W],[r['s1'] for r in N]).pvalue,3),'p v1',round(mw([r['v'][0] for r in W],[r['v'][0] for r in N]).pvalue,4))
        for n,a,b in (('<=1h',0,1),('1-24h',1,24),('1-2d',24,48),('2-5d',48,120),('5-7d',120,168),('>7d',168,1e9)):
            g=[r for r in R if a<=r['gap']<b or (n=='<=1h' and r['gap']<1)]; w=[r for r in g if r['max']>=1e5]; print(f"  espera {n:6} {len(g):3} canais, bombaram {len(w):2} = {100*len(w)/max(1,len(g)):.0f}%")
        for n,a,b in (('<100',0,100),('100-999',100,1000),('1-10mil',1e3,1e4),('10mil+',1e4,1e12)):
            g=[r for r in R if a<=r['v'][0]<b]; w=[r for r in g if r['max']>=1e5]; print(f"  1o video {n:7} {len(g):3} canais, bombaram {len(w):2} = {100*len(w)/max(1,len(g)):.0f}%")
        print('  qual video bombou (ordem):',sorted(r['i']+1 for r in W),'mediana',st.median([r['i']+1 for r in W]),'| dias desde a estreia: mediana',round(st.median([r['di'] for r in W]),1),[round(x,1) for x in st.quantiles([r['di'] for r in W],n=4)])
        return W
    W=rel(R,'todos'); W2=rel([r for r in R if r['ese']>=.5],'so canal de "e se"')
    print()
    for r in sorted(W,key=lambda r:-r['max']): print(f"{r['nome'][:24]:24} {r['criado'][:10]} espera {r['gap']:7.1f}h 1o {r['v'][0]:>8} sem1 {r['s1']:3} bombou no {r['i']+1:2}o ({r['di']:5.1f} d) maior {r['max']:>9} med {int(r['med']):>7} n {r['n']:3} ese {r['ese']:.0%} | {r['P'][r['i']][1]} {r['P'][r['i']][2][:50]}")
    print('\n--- bombou DEPOIS do 1o video')
    for tit,Q in (('todos',R),('e se',[r for r in R if r['ese']>=.5])):
        Q=[r for r in Q if r['i']!=0]; A=[r for r in Q if r['gap']<=24]; B=[r for r in Q if 48<=r['gap']<168]; C=[r for r in Q if r['gap']>=168]; M=[r for r in Q if 24<r['gap']<48]; w=lambda g:sum(r['max']>=1e5 for r in g)
        print(tit,'ate 24h',w(A),len(A),'| 1-2d',w(M),len(M),'| 2-7d',w(B),len(B),'| >7d',w(C),len(C),'| Fisher 2-7d x 24h',fe([[w(B),len(B)-w(B)],[w(A),len(A)-w(A)]])[1])
    A=[r for r in R if r['gap']<=24];B=[r for r in R if 48<=r['gap']<168];w=lambda g:sum(r['max']>=1e5 for r in g);print('incluindo o 1o:',w(A),len(A),w(B),len(B),fe([[w(B),len(B)-w(B)],[w(A),len(A)-w(A)]])[1]); print('ate o 10o video:',sum(r['i']<10 for r in W),'de',len(W))
