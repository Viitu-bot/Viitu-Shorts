import json,re,statistics as st,random,sys
sys.path.insert(0,'/home/user/Viitu-Shorts')
S=sys.argv[1].rstrip('/')+'/'; random.seed(7)
seg=lambda d:sum(int(x or 0)*k for x,k in zip(re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',d).groups(),(3600,60,1)))
R=json.load(open(S+'sorteio2.json')); nome={r['cid']:r['nome'] for r in R}; L=json.load(open(S+'stats.json')); C={}
for x in L: x['s']=seg(x['d']); C.setdefault(x['cid'],[]).append(x)
C={k:sorted(v,key=lambda x:x['p']) for k,v in C.items() if len(v)>=8}; ese=lambda x:bool(re.search(r'\be se\b',x['t'].lower()))
ok=lambda x:15<=x['s']<=181 and x['lang'] in (None,'pt','pt-BR','pt-PT'); A=[]
for k,g in C.items():
    m=st.median(x['v'] for x in g); H=[(i,x) for i,x in enumerate(g) if ok(x) and x['v']>=30000 and x['v']>=8*m]; H.sort(key=lambda q:-q[1]['v']/m); us=set()
    for i,x in H[:2]:
        V=sorted([(abs(j-i),j,y) for j,y in enumerate(g) if j!=i and j not in us and ok(y) and y['v']<=1.5*m and ese(y)==ese(x)],key=lambda q:q[:2])
        if V: us.add(V[0][1]); A.append((x['id'],V[0][2]['id'],k,round(x['v']/m,1),x['v'],V[0][2]['v'],x['t'],V[0][2]['t'],x['s'],V[0][2]['s']))
print('A pares mesmo canal',len(A),'canais',len({a[2] for a in A}))
for a in A: print('  ',nome[a[2]][:18],a[3],'x |',a[4],a[6][:52],'||',a[5],a[7][:52],a[8],a[9])
M={k:st.median(x['v'] for x in g) for k,g in C.items() if sum(ese(x) for x in g)/len(g)>=.3}; print('canais e se>=30%',len(M)); T=sorted(M,key=M.get,reverse=True)[:20]; N=[k for k in M if M[k]<2500]; random.shuffle(N); N=N[:20]
def tip(k): g=[x for x in C[k] if ok(x) and ese(x)]; return min(g,key=lambda x:abs(x['v']-M[k])) if g else None
Cc=[(tip(k)['id'],'forte',k,M[k],tip(k)['v'],tip(k)['t'],tip(k)['s']) for k in T if tip(k)]+[(tip(k)['id'],'fraco',k,M[k],tip(k)['v'],tip(k)['t'],tip(k)['s']) for k in N if tip(k)]
for c in Cc: print('  ',c[1],nome[c[2]][:20],int(c[3]),c[4],c[5][:60],c[6])
json.dump({'A':A,'C':Cc},open(S+'pares.json','w'),ensure_ascii=False)
