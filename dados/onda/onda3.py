# Estudo da onda (29/12/2026). Lê videos.json (base de 33 mil vídeos da YouTube Data API), que fica fora do repositório.
import json,re,statistics as st,unicodedata,math,datetime as D
from collections import Counter,defaultdict
O='/tmp/claude-0/s/679921025614/scratchpad/rep/'
C=json.load(open(O+'canais0.json')); R=json.load(open(O+'videos.json')); X={x['c']:x for x in json.load(open(O+'x.json'))}
SW=set('a o as os um uma uns umas de do da dos das no na nos nas em e ou que se por pra para com sem mais ao aos seu sua seus suas ele ela eles elas esse essa esses essas este esta isso isto voce como foi era tem ter ser sao esta estao nao sim ja so ate quando porque qual quais quem onde muito muita todo toda tudo nunca sempre fez faz fazer pelo pela pelos pelas meu minha dele dela sobre entre depois antes shorts short viral fyp curiosidades curiosidade mundo homem mulher coisa video parte vai vou seria pode podia sabia fato fatos incrivel verdade porque dia anos ano'.split())
def tk(t):
    t=unicodedata.normalize('NFD',re.sub(r'#\S+','',t.lower())); t=''.join(c for c in t if not unicodedata.combining(c))
    return {w[:6] for w in re.findall(r'[a-z0-9]{3,}',t) if w not in SW}
V=[]
for c,x in X.items():
    W=[v for v in R[c] if '2026-10-15'<=v['d'][:10]<='2026-12-25' and 0<v['s']<=180]
    vs=[v['v'] for v in W]
    for i,v in enumerate(W):
        r=vs[:i]+vs[i+1:]
        if len(r)<8: continue
        m=st.median(r); k=tk(v['t'])
        if len(k)<2: continue
        V.append(dict(c=c,sub=x['sub'],cur=x['cur'],d=D.datetime.fromisoformat(v['d'][:19]),v=v['v'],r=v['v']/max(m,1),k=k,t=v['t']))
df=Counter(w for v in V for w in v['k']); N=len(V); idf={w:math.log(N/n) for w,n in df.items()}
for v in V: v['n']=math.sqrt(sum(idf[w]**2 for w in v['k']))
inv=defaultdict(list)
for i,v in enumerate(V):
    for w in v['k']:
        if df[w]<N*.02: inv[w].append(i)
print('vídeos PT',N,'canais',len({v['c'] for v in V}))
def pares(v,dias,lim):
    s=Counter()
    for w in v['k']:
        for j in inv.get(w,()): s[j]+=idf[w]**2
    out=[]
    for j,a in s.items():
        u=V[j]
        if u['c']==v['c']: continue
        dt=(v['d']-u['d']).total_seconds()/86400
        if 0.2<dt<=dias and a/(v['n']*u['n'])>=lim: out.append((dt,u))
    return out
def res(L,n):
    if not L: print(f'{n:58} 0'); return
    r=[x['r'] for x in L]; print(f"{n:58} n={len(L):5} normal×{st.median(r):.2f}  passou de 3×: {sum(a>=3 for a in r)/len(r):5.1%}  5×: {sum(a>=5 for a in r)/len(r):5.1%}  mediana views {st.median(x['v'] for x in L):,.0f}")
# onda de ASSUNTO: palavra que está rendendo acima do normal nos OUTROS canais nos 7 dias anteriores
import bisect
inv2=defaultdict(list)
for v in sorted(V,key=lambda v:v['d']):
    for w in v['k']:
        if 12<=df[w]<=600: inv2[w].append((v['d'],v['c'],math.log10(max(v['r'],.01)),v['v']))
dd={w:[x[0] for x in L] for w,L in inv2.items()}
def quente(v,dias=7):
    B=[]
    for w in v['k']:
        L=inv2.get(w)
        if not L: continue
        a=bisect.bisect_left(dd[w],v['d']-D.timedelta(days=dias)); b=bisect.bisect_left(dd[w],v['d']-D.timedelta(hours=6))
        X_=[x for x in L[a:b] if x[1]!=v['c']]
        if len(X_)>=4: B.append((st.mean(x[2]>=math.log10(3) for x in X_),len(X_),w))
    return max(B) if B else None
for nome,lo,hi in (('até 5 mil',0,5000),('5 a 100 mil',5000,1e5),('+100 mil',1e5,9e9)):
    A=[v for v in V if lo<=v['sub']<hi and v['cur']>=.35 and v['d']>=D.datetime(2026,11,1)]
    Z=[(quente(v),v) for v in A]; Z=[(q,v) for q,v in Z if q]
    print('\n--',nome,'com assunto medível',len(Z),'de',len(A)); res([v for q,v in Z],'referência')
    res([v for q,v in Z if q[0]>=.4],'assunto QUENTE (≥40% dos vídeos da semana passaram de 3×)')
    res([v for q,v in Z if .25<=q[0]<.4],'assunto morno (25–40%)'); res([v for q,v in Z if q[0]<.15],'assunto frio (<15%)')
    print('   palavras quentes:',Counter(q[2] for q,v in Z if q[0]>=.4).most_common(14))
