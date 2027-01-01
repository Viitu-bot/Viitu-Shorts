"""Que tipo de "e se" anda melhor? Amostra por sorteio (viitu/estreia_bombou.py baixa): compara cada vídeo com o normal do PRÓPRIO canal.
python3 viitu/regra_tema_ese.py <saida.json>   (não gasta API)"""
import json, re, statistics as st, sys
R=json.load(open(sys.argv[1])); V=[]
for r in R:
    med=max(1,st.median(r['v']))
    if len(r['v'])<5: continue
    for p,v in zip(r['P'],r['v']):
        t=p[2].lower()
        if re.search(r'\be se\b',t): V.append((t,v,v/med,r['cid'],p[1],p[2]))
F={'regra que repete (cada, toda vez, sempre que)':r'\bcada\b|toda vez|sempre que|todo dia|todos os dias|a cada','poder só seu (tivesse, pudesse)':r'pudesse|tivesse (o|um|uma|super|poder|vis)|conseguisse','tempo (parar, voltar, 10 segundos)':r'tempo|segundos|voltasse|futuro|passado|\bano \d|anos','perigo real (preso, cair, ataque)':r'preso|ca[ií]sse|atacasse|sobreviv|afog|enterrad|despenc|queda|inc[eê]ndio|enchente','anime e herói pronto':r'naruto|goku|gojo|sukuna|jujutsu|anime|jojo|sharingan|luffy|solo leveling|sololeveling|ben ?10|homem.aranha|dragon ball|blue lock|titã','família e amigo':r'\bm[ãa]e\b|\bpai\b|\bv[óo]\b|av[óôo]|irm[ãa]o?|amigo','escola':r'escola|\bsala\b|prova|professor|enem|castigo|recreio','futebol':r'futebol|gol\b|goleiro|copa|p[eê]nalti|7 a 1|neymar|cr7|messi','acordasse como/em':r'acordasse','ciência e planeta':r'\bterra\b|\blua\b|\bsol\b|planeta|gravidade|oceano|f[ií]sica','objeto de casa':r'chinelo|geladeira|porta|sombra|espelho|sof[áa]|cama|elevador|escada|controle|celular|mochila|panela|sorvete|bola\b','número no título':r'\d'}
print(len(V),'vídeos "e se" em',len({x[3] for x in V}),'canais | mediana',int(st.median(x[1] for x in V)),'| passou de 100 mil',round(100*sum(x[1]>=1e5 for x in V)/len(V),1),'% | 10x o normal do canal',round(100*sum(x[2]>=10 for x in V)/len(V),1),'%')
L=[]
for n,q in F.items():
    g=[x for x in V if re.search(q,x[0])]; L.append((round(100*sum(x[2]>=10 for x in g)/len(g),1),n,len(g),len({x[3] for x in g}),int(st.median(x[1] for x in g)),round(st.median(x[2] for x in g),2),round(100*sum(x[1]>=1e5 for x in g)/len(g),1)))
for a,n,k,c,m,rel,cem in sorted(L,reverse=True): print(f'{n:48} {k:4} vídeos {c:3} canais | mediana {m:6} | x normal {rel:4} | >=100 mil {cem:4}% | 10x o canal {a:4}%')
print('\nde quantos canais saem os que passaram de 100 mil:')
for n,q in F.items():
    g=[x for x in V if re.search(q,x[0]) and x[1]>=1e5]; print(f'{n:48} {len(g):3} vídeos de {len({x[3] for x in g}):2} canais')
if '-v' in sys.argv:
    for x in sorted([x for x in V if re.search(F['regra que repete (cada, toda vez, sempre que)'],x[0])],key=lambda x:-x[1])[:14]: print(x[1],x[4],x[5][:90])
