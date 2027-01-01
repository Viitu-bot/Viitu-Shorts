"""O estilo "E se você…" (vídeo longo animado, canal novo) em cada língua: canais nascidos desde setembro/2026 e as views deles.
python3 viitu/e_se_linguas.py <saida.json>   (YouTube Data API, ~1.600 unidades, 1 min)"""
import json, re, statistics as st, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from viitu import youtube_api as yt
L = {  # língua: (região, buscas, molde do título)
 'pt': ('BR', ['e se você animação'], r'\be se (voc|o |a |su|se|to|fo|na|n[ãa]o)'),
 'en': ('US', ['what if you animation story', 'what if your animated'], r'what if (you|your|everyone|every|the|time)'),
 'es': ('MX', ['y si pudieras animación', 'qué pasaría si tuvieras animación'], r'(y si |qu[ée] pasar[ií]a si)'),
 'fr': ('FR', ['et si tu pouvais animation'], r'et si (tu|ta|ton|tes|t|vous|le|la|on)'),
 'de': ('DE', ['was wäre wenn du animation'], r'(was w[äa]re,? wenn|was,? wenn|stell dir vor)'),
 'it': ('IT', ['e se potessi animazione'], r'(\be se |cosa succederebbe se)'),
 'id': ('ID', ['bagaimana jika kamu animasi'], r'(bagaimana (jika|kalau)|gimana kalau|kalau kamu|jika kamu)'),
 'hi': ('IN', ['agar tum animation story hindi kya hoga agar'], r'(agar |अगर|क्या हो)'),
 'ja': ('JP', ['もし君が アニメ もしも'], r'(もし)'),
 'ko': ('KR', ['만약 당신이 애니메이션'], r'(만약|라면)'),
 'tr': ('TR', ['ya olsaydın animasyon'], r'(^ya |olsayd|sayd[ıi]n|seydin)'),
 'pl': ('PL', ['a gdybyś mógł animacja'], r'(gdyby|co je[śs]li)'),
 'ru': ('RU', ['что если бы ты анимация'], r'(что,? если|если бы)'),
 'ar': ('EG', ['ماذا لو كنت رسوم متحركة'], r'(ماذا لو)'),
}
def busca(a):
    lg, reg, q = a
    try: return lg, [i['snippet']['channelId'] for i in yt._get('search', 100, part='snippet', q=q, type='video', order='viewCount', maxResults=50, regionCode=reg, relevanceLanguage=lg, videoDuration='medium', publishedAfter='2026-10-15T00:00:00Z')['items']]
    except Exception as e: print('erro', lg, str(e)[:90]); return lg, []
def canal(a):
    lg, cid = a
    try:
        ids = [x['contentDetails']['videoId'] for x in yt._get('playlistItems', 1, part='contentDetails', playlistId='UU' + cid[2:], maxResults=50)['items']]
        vs = [dict(id=x['id'], t=x['snippet']['title'], d=yt.duracao_segundos(x['contentDetails']['duration']), v=int(x['statistics'].get('viewCount', 0)), p=x['snippet']['publishedAt'][:10], l=(x['snippet'].get('defaultAudioLanguage') or x['snippet'].get('defaultLanguage') or '')[:2])
              for x in yt._get('videos', 1, part='snippet,statistics,contentDetails', id=','.join(ids))['items']]
        return lg, cid, vs
    except Exception: return lg, cid, []
if __name__ == '__main__':
    with ThreadPoolExecutor(8) as ex: R = list(ex.map(busca, [(lg, r, q) for lg, (r, qs, _) in L.items() for q in qs]))
    C = {}
    for lg, cs in R:
        for c in cs: C.setdefault(c, lg)
    info = {}
    ids = list(C)
    for k in range(0, len(ids), 50):
        for c in yt._get('channels', 1, part='snippet,statistics', id=','.join(ids[k:k + 50]))['items']: info[c['id']] = (c['snippet']['title'], c['snippet']['publishedAt'][:10], int(c['statistics'].get('subscriberCount', 0)))
    novos = [(C[c], c) for c in ids if c in info and info[c][1] >= '2026-08-15']
    with ThreadPoolExecutor(8) as ex: V = list(ex.map(canal, novos))
    out = []
    for lg, cid, vs in V:
        lo = [x for x in vs if x['d'] > 180]; es = [x for x in lo if re.search(L[lg][2], x['t'].lower())]
        if len(lo) >= 3 and len(es) >= .4 * len(lo): out.append(dict(lg=lg, id=cid, nome=info[cid][0], criado=info[cid][1], ins=info[cid][2], n=len(lo), med=int(st.median(x['v'] for x in lo)), mx=max(x['v'] for x in lo), dur=round(st.median(x['d'] for x in lo) / 60, 1), ling=max({x['l'] for x in lo}, key=[x['l'] for x in lo].count), top=max(lo, key=lambda x: x['v'])))
    json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
    for lg in L:
        o = sorted([x for x in out if x['lg'] == lg], key=lambda x: -x['med'])
        print(f"\n== {lg}: {len(o)} canais novos · mediana>50k: {sum(x['med'] >= 50000 for x in o)} · >1mi num vídeo: {sum(x['mx'] >= 1e6 for x in o)} · canais na busca {sum(v == lg for v in C.values())}")
        for x in o[:7]: print(f"   {x['nome'][:26]:26} {x['criado']} {x['ling']:2} ins {x['ins']:>8} n{x['n']:3} med {x['med']:>9} max {x['mx']:>9} {x['dur']}min {x['id']} | {x['top']['t'][:60]}")
    print('cota', yt.cota_usada)
