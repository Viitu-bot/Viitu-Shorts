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
import sys,requests; sys.path.insert(0,'/home/user/Viitu-Shorts'); from viitu.conselho import _chave; from concurrent.futures import ThreadPoolExecutor
K=_chave(); Q=[]
for v in V:
    if v['cur']<.35: continue
    P=pares(v,60,.5)
    if P:
        H=[p for p in P if p[1]['v']>=300000 and p[1]['r']>=2]
        dt,u=min(H or P,key=lambda z:z[0]); Q.append((v,dt,u,bool(H)))
print('pares para julgar',len(Q))
import random; random.seed(1); Q=[q for q in Q if q[3]]+random.sample([q for q in Q if not q[3]],min(500,len([q for q in Q if not q[3]])))
B=[Q[i:i+40] for i in range(0,len(Q),40)]; E=[]
def f(z):
    i,b=z; p='Para cada par de títulos de Shorts, diga 1 se os dois são sobre o MESMO assunto específico (a mesma coisa, truque, cena ou história), e 0 se só dividem palavras. Seja rigoroso. Responda só um JSON com a lista de '+str(len(b))+' números, na ordem.\n'+'\n'.join(f"{k+1}. A: {q[0]['t'][:90]} || B: {q[2]['t'][:90]}" for k,q in enumerate(b))
    for t in range(4):
        m=['gemini-3.5-flash-lite','gemini-3.1-flash-lite'][(i+t)%2]
        try:
            r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",params={"key":K},json={"contents":[{"parts":[{"text":p}]}],"generationConfig":{"temperature":0,"responseMimeType":"application/json"}},timeout=40)
            if r.status_code==200:
                L=json.loads(re.search(r'\[[\s\d,]*\]',r.json()['candidates'][0]['content']['parts'][-1]['text'])[0])
                if len(L)==len(b): return L
            E.append((m,r.status_code))
        except Exception as e: E.append((m,str(e)[:30]))
    return [None]*len(b)
with ThreadPoolExecutor(6) as e: J=sum(e.map(f,enumerate(B)),[])
print('julgados',sum(j is not None for j in J),Counter(E).most_common(4))
G=[(v,dt,u,h) for (v,dt,u,h),j in zip(Q,J) if j==1]
json.dump([(v['t'],v['c'],v['sub'],v['v'],v['r'],round(dt,1),u['t'],u['v'],h) for v,dt,u,h in G],open(O+'pares_onda.json','w'),ensure_ascii=False)
for nome,F in {'TODOS':lambda v:1,'até 5 mil':lambda v:v['sub']<5000,'5 a 100 mil':lambda v:5000<=v['sub']<1e5,'+100 mil':lambda v:v['sub']>=1e5}.items():
    print('\n--',nome); g=[z for z in G if F(z[0])]
    res([v for v,dt,u,h in g if h],'mesmo tema, já tinha ESTOURADO noutro canal'); res([v for v,dt,u,h in g if not h],'mesmo tema, não tinha estourado')
    for a,b in ((0,3),(3,7),(7,20),(20,60)): res([v for v,dt,u,h in g if h and a<dt<=b],f'   estouro {a}-{b} dias antes')
    res([v for v in V if F(v) and v['cur']>=.35],'todos os vídeos dessa faixa (referência)')
