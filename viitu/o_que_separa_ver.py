"""Compara o que foi ANOTADO (às cegas, pelo Gemini) no vídeo que estourou x vizinho do mesmo canal, e canal forte x canal fraco.
python3 viitu/o_que_separa_ver.py <pares.json> <vistos.jsonl>"""
import json, statistics as st, sys
from scipy.stats import binomtest, mannwhitneyu as mw, fisher_exact as fe
d=json.load(open(sys.argv[1])); V={}
for l in open(sys.argv[2]):
    x=json.loads(l); V[x['id']]=x
for x in V.values():
    for k in ('t_estranho','preambulo_s','situacoes','piora','piadas','planos_10s','movimento','entende_sem_som'):
        try: x[k]=float(x.get(k))
        except (TypeError,ValueError): x[k]=None
    x['estranho_ate_3s']=None if x['t_estranho'] is None else x['t_estranho']<=3; x['anima_de_verdade']=None if x['movimento'] is None else x['movimento']>=3; x['final_resolve']=x.get('final') in ('resolve a história','piada'); x['voz_humana']=x.get('voz')=='humana'; x['t_estranho']=min(x['t_estranho'],60) if x['t_estranho'] is not None else None
ch=set(); P=[]
for a in d['A']:
    if a[2] in ch or a[0] not in V or a[1] not in V: continue
    ch.add(a[2]); P.append((V[a[0]],V[a[1]]))
F=[V[c[0]] for c in d['C'] if c[1]=='forte' and c[0] in V]; N=[V[c[0]] for c in d['C'] if c[1]=='fraco' and c[0] in V]
print(len(P),'pares no mesmo canal |',len(F),'de canal forte x',len(N),'de canal fraco | modelos',{m:sum(x['m']==m for x in V.values()) for m in {x['m'] for x in V.values()}})
B=['estranho_ate_3s','abre_com_pergunta','regra_numero','quer_algo','outra_pessoa','vira_contra','explica_ciencia','familiar','anima_de_verdade','voz_humana','final_resolve']; M=['t_estranho','preambulo_s','situacoes','piora','piadas','planos_10s','movimento','entende_sem_som']
print('\nSIM/NÃO               mesmo canal: estourou x vizinho (só um dos dois tem)        canal forte x fraco')
for k in B:
    p=[(a[k],b[k]) for a,b in P if a.get(k) is not None and b.get(k) is not None]; s=sum(a and not b for a,b in p); n=sum(b and not a for a,b in p); f=[bool(x[k]) for x in F if x.get(k) is not None]; g=[bool(x[k]) for x in N if x.get(k) is not None]
    print(f"{k:20} {100*sum(a for a,_ in p)/len(p):3.0f}% x {100*sum(b for _,b in p)/len(p):3.0f}%  ({s:2} x {n:2})  p={binomtest(s,s+n).pvalue if s+n else 1:.2f}      |  {100*sum(f)/len(f):3.0f}% x {100*sum(g)/len(g):3.0f}%  p={fe([[sum(f),len(f)-sum(f)],[sum(g),len(g)-sum(g)]])[1]:.2f}")
print('\nNÚMERO')
for k in M:
    p=[(a[k],b[k]) for a,b in P if a[k] is not None and b[k] is not None]; s=sum(a>b for a,b in p); n=sum(a<b for a,b in p); f=[x[k] for x in F if x[k] is not None]; g=[x[k] for x in N if x[k] is not None]
    print(f"{k:20} média {st.mean(a for a,_ in p):5.1f} x {st.mean(b for _,b in p):5.1f}  (maior em {s:2} x {n:2})  p={binomtest(s,s+n).pvalue if s+n else 1:.2f}   |  {st.mean(f):5.1f} x {st.mean(g):5.1f}  p={mw(f,g).pvalue:.2f}")
if '-v' in sys.argv:
    for a,b in P: print('\n+',a['id'],a['q0'],'|',a['frase1'][:90],'|',a.get('estilo'),'piora',a['piora'],'\n-',b['id'],b['q0'],'|',b['frase1'][:90],'|',b.get('estilo'),'piora',b['piora'])
