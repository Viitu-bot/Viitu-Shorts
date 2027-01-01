"""Assiste às cegas (Gemini, sem views) e anota fatos. python3 viitu/o_que_separa_assiste.py <segundos> <em paralelo> <quantos> <pasta com pares.json>"""
import json,os,sys,time,requests,threading
from concurrent.futures import ThreadPoolExecutor as T
S=sys.argv[4].rstrip('/')+'/'; OUT=S+'vistos.jsonl'; K=os.environ['GEMINI_API_KEY']; lock=threading.Lock()
d=json.load(open(S+'pares.json')); vis=set(); ids=[]
ch=set()
for a in d['A']:
    if a[2] in ch or max(a[8],a[9])>150: continue
    ch.add(a[2]); ids+=[a[0],a[1]]
ids+=[c[0] for c in d['C']]; ids=list(dict.fromkeys(ids))
if os.path.exists(OUT): vis={json.loads(l)['id'] for l in open(OUT)}
P='''Você vai assistir a um Short em português e anotar FATOS, sem opinar se é bom. Não adivinhe quantas views tem. Responda só em JSON com estas chaves:
{"q0":"o que aparece no primeiro quadro, em até 15 palavras",
"t_estranho": segundo em que aparece NA IMAGEM a primeira coisa impossível, perigosa ou absurda ACONTECENDO (não só falada); use 999 se nunca,
"frase1":"primeira frase falada, exata",
"abre_com_pergunta": true/false (a primeira frase é a pergunta do título, tipo "e se você..."),
"preambulo_s": segundos gastos em introdução antes de a história começar a andar (0 se já começa dentro),
"regra_numero": true/false (a ideia tem um número ou limite claro, ex.: dobra todo dia, só 10 segundos),
"quer_algo": true/false (há uma pessoa tentando conseguir algo ou escapar de algo concreto),
"outra_pessoa": true/false (há outra pessoa com nome ou papel, ex.: mãe, amigo, chefe, que reage e importa na história),
"situacoes": número de situações diferentes mostradas,
"piora": 0 a 3 (0 = lista de fatos soltos; 3 = cada situação nasce da anterior e fica maior ou pior),
"vira_contra": true/false (a coisa se volta contra o protagonista),
"piadas": número de piadas ou gracinhas claras,
"planos_10s": número de imagens/planos diferentes nos 10 primeiros segundos,
"movimento": 0 imagem parada, 1 imagem parada com zoom, 2 movimento parcial, 3 personagens animados de verdade o tempo todo,
"estilo":"boneco branco|2D colorido|3D desenho|IA realista|jogo|imagem real|outro",
"voz":"humana|sintética natural|sintética robótica|sem voz",
"explica_ciencia": true/false (a maior parte é explicação científica ou histórica),
"familiar": true/false (usa algo que brasileiro vive ou conhece bem: ENEM, mãe brava, jogador, anime famoso, bairro),
"final":"resolve a história|piada|volta ao começo|corta no meio|pede inscrição|moral",
"entende_sem_som": 0 a 3}'''
MOD=['gemini-3.8-flash','gemini-3-flash-preview','gemini-3.1-flash-lite']
fim=time.time()+float(sys.argv[1]); N=int(sys.argv[2]); so=int(sys.argv[3]) if len(sys.argv)>3 else 999
def f(i):
    c={"contents":[{"parts":[{"file_data":{"file_uri":f"https://www.youtube.com/watch?v={i}","mime_type":"video/mp4"}},{"text":P}]}],"generationConfig":{"temperature":0.1,"responseMimeType":"application/json","mediaResolution":"MEDIA_RESOLUTION_LOW"}}
    for k in range(7):
        if time.time()>fim: return 'tempo'
        m=MOD[k%3]
        try:
            r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",params={"key":K},json=c,timeout=100); j=r.json()
            if r.ok:
                t=json.loads(''.join(p.get('text','') for p in j['candidates'][0]['content']['parts'])); t=t[0] if isinstance(t,list) else t
                with lock: open(OUT,'a').write(json.dumps({'id':i,'m':m,**t},ensure_ascii=False)+'\n')
                return 'ok'
            e=(r.status_code,j.get('error',{}).get('message','')[:90])
        except Exception as x: e=(0,str(x)[:90])
        if e[0] in (400,403): return str(e)
        time.sleep(4)
    return str(e)
Q=[i for i in ids if i not in vis][:so]; print(len(ids),'no total; faltam',len(Q),flush=True)
with T(N) as p: R=list(p.map(f,Q))
from collections import Counter; print(Counter(R))
