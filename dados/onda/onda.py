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
for faixa,(lo,hi) in {'até 5 mil insc':(0,5000),'5 a 100 mil':(5000,100000),'mais de 100 mil':(100000,9e9)}.items():
    A=[v for v in V if lo<=v['sub']<hi and v['cur']>=.35]
    print('\n==',faixa,'(canais de curiosidade)',len({v['c'] for v in A}))
    hit=[];flop=[];nada=[];dts=defaultdict(list);par=[]
    for v in A:
        P=pares(v,45,.45)
        H=[(dt,u) for dt,u in P if u['v']>=300000 and u['r']>=2]
        if H: hit.append(v); dt=min(H,key=lambda z:z[0]); dts['0-3 dias' if dt[0]<=3 else '4-10' if dt[0]<=10 else '11-45'].append(v); par.append((v,dt))
        elif P: flop.append(v)
        else: nada.append(v)
    res(hit,'tema que JÁ tinha estourado em outro canal (45 dias)'); res(flop,'tema repetido, mas que não tinha estourado'); res(nada,'tema sem ninguém antes na base')
    for k in ('0-3 dias','4-10','11-45'): res(dts[k],'   estouro há '+k)
    for v,(dt,u) in sorted(par,key=lambda z:-z[0]['r'])[:6]: print(f"     {v['r']:.1f}× {v['v']:,} «{v['t'][:60]}» ← {dt:.0f}d «{u['t'][:55]}» {u['v']:,}")
print('\n=== PARES FORTES (≥0,62), canais ≤100 mil, para olhar a olho')
A=[v for v in V if v['sub']<100000 and v['cur']>=.35]; out=[]
for v in A:
    H=[(dt,u) for dt,u in pares(v,60,.62) if u['v']>=200000 and u['r']>=2]
    if H: dt,u=min(H,key=lambda z:z[0]); out.append((v,dt,u))
res([v for v,_,_ in out],'par forte'); 
for v,dt,u in out[:70]: print(f"{v['r']:6.1f}× {v['v']:>9,} {v['sub']:>6} «{v['t'][:58]}» ← {dt:.0f}d «{u['t'][:52]}» {u['v']:,}")
