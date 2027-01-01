"""O que separa o vídeo que vai bem? Amostra por sorteio de canais novos de "e se" (viitu/estreia_bombou.py baixa).
python3 viitu/o_que_separa.py baixa <sorteio2.json> <stats.json>   (~140 unidades)  ·  python3 viitu/o_que_separa.py mede <sorteio2.json> <stats.json>"""
import json, math, re, statistics as st, sys
R=json.load(open(sys.argv[2]))
if sys.argv[1]=='baixa':
    sys.path.insert(0,'/home/user/Viitu-Shorts'); from viitu import youtube_api as yt; from concurrent.futures import ThreadPoolExecutor as T
    I=[p[1] for r in R for p in r['P']]
    def f(k): return [{'id':v['id'],'d':v['contentDetails']['duration'],'v':int(v['statistics'].get('viewCount',0)),'l':int(v['statistics'].get('likeCount',-1)),'c':int(v['statistics'].get('commentCount',-1)),'t':v['snippet']['title'],'p':v['snippet']['publishedAt'],'cid':v['snippet']['channelId'],'lang':v['snippet'].get('defaultAudioLanguage')} for v in yt._get('videos',1,part='snippet,statistics,contentDetails',id=','.join(I[k:k+50]))['items']]
    with T(8) as p: L=sum(p.map(f,range(0,len(I),50)),[])
    json.dump(L,open(sys.argv[3],'w'),ensure_ascii=False); print(len(L),'de',len(I)); sys.exit()
import numpy as np
from scipy.stats import spearmanr, wilcoxon
seg=lambda d:sum(int(x or 0)*k for x,k in zip(re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',d).groups(),(3600,60,1)))
L=[x for x in json.load(open(sys.argv[3])) if x['v']>0]; C={}
for x in L: x['s']=seg(x['d']); x['lg']=math.log10(x['v']); C.setdefault(x['cid'],[]).append(x)
C={k:sorted(v,key=lambda x:x['p']) for k,v in C.items() if len(v)>=6}; L=sum(C.values(),[])
print(len(L),'vídeos',len(C),'canais')
tot=np.var([x['lg'] for x in L]); den=sum(np.var([x['lg'] for x in g])*len(g) for g in C.values())/len(L); print('quanto da diferença de views vem de QUAL É O CANAL:',round(100*(1-den/tot)),'% | sobra dentro do mesmo canal:',round(100*den/tot),'%')
TIPO=[r'\bcada\b|toda vez|sempre que|todo dia|todos os dias',r'pudesse|tivesse|conseguisse',r'tempo|segundos|voltasse|futuro|passado',r'preso|atacasse|sobreviv|afog',r'naruto|goku|gojo|anime|ben ?10|homem.aranha|dragon ball|blue lock',r'\bm[ãa]e\b|\bpai\b|irm[ãa]o?|amigo',r'escola|prova|professor',r'futebol|gol\b|goleiro|copa',r'acordasse',r'\bterra\b|\blua\b|\bsol\b|planeta|gravidade']
res=np.array([x['lg']-np.mean([y['lg'] for y in C[x['cid']]]) for x in L]); X=np.array([[bool(re.search(q,x['t'].lower())) for q in TIPO] for x in L],float); X=np.c_[X,np.ones(len(L))]; b=np.linalg.lstsq(X,res,rcond=None)[0]; print('do que sobra, o TIPO DE TEMA (pelo título) explica:',round(100*(1-np.var(res-X@b)/np.var(res)),1),'%')
for n,k in (('duração',lambda x:x['s']),('letras no título',lambda x:len(x['t'])),('ordem no canal',lambda x:C[x['cid']].index(x)),('likes por view',lambda x:x['l']/x['v'] if x['l']>=0 else np.nan),('comentários por view',lambda x:x['c']/x['v'] if x['c']>=0 else np.nan)):
    rs=[]
    for g in C.values():
        q=[(k(x),x['lg']) for x in g if not np.isnan(k(x)) and x['v']>=200]
        if len(q)>=8 and len({a for a,_ in q})>3: rs.append(spearmanr(*zip(*q))[0])
    rs=[r for r in rs if r==r]; print(f'  dentro do canal, {n:22} x views: correlação típica {st.median(rs):+.2f} ({len(rs)} canais, {sum(r>0 for r in rs)} positivas)')
print('\nduração (todos):')
for a,b_ in ((0,20),(20,35),(35,50),(50,62),(62,90),(90,181)):
    g=[x for x in L if a<=x['s']<b_]
    if g: print(f'  {a:3}-{b_:3}s {len(g):5} vídeos {len({x["cid"] for x in g}):3} canais mediana {int(st.median(x["v"] for x in g)):6} | >=100 mil {100*sum(x["v"]>=1e5 for x in g)/len(g):.1f}%')
print('\ncanais por qualidade média (a mediana do canal):'); M={k:st.median(x['v'] for x in g) for k,g in C.items()}; nome={r['cid']:r['nome'] for r in R}
for k in sorted(M,key=M.get,reverse=True)[:22]: g=C[k]; print(f"  {nome[k][:26]:26} mediana {int(M[k]):7} n {len(g):3} maior {max(x['v'] for x in g):8} dur {int(st.median(x['s'] for x in g)):3}s  {k}  {max(g,key=lambda x:x['v'])['t'][:60]}")
