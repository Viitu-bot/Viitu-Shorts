"""Que horas os canais de "e se" postam, e a hora muda as views? (pergunta do dono, 02/01/2027)
Entrada: lista de vídeos {id, v, p (ISO em UTC), cid}. Compara cada vídeo com o normal do PRÓPRIO canal.
Uso: python3 -m viitu.hora_certa <videos.json> [idade minima em dias]"""
import json, math, random, statistics as st, sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

BR = timezone(timedelta(hours=-3))
FAIXAS = [(0, 6, 'madrugada 0–6h'), (6, 11, 'manhã 6–11h'), (11, 14, 'almoço 11–14h'), (14, 17, 'tarde 14–17h'), (17, 21, 'noitinha 17–21h'), (21, 24, 'noite 21–24h')]
hora = lambda p: datetime.fromisoformat(p.replace('Z', '+00:00')).astimezone(BR)
faixa = lambda h: next(n for a, b, n in FAIXAS if a <= h < b)


def medir(V, idade=5, minimo=6, agora=None):
    agora = agora or max(hora(x['p']) for x in V)
    C = defaultdict(list)
    for x in V:
        if (agora - hora(x['p'])).days >= idade and x['v'] is not None: C[x['cid']].append(x)
    R = []
    for c, l in C.items():
        if len(l) < minimo: continue
        m = st.median(math.log10(x['v'] + 1) for x in l); forte = sum(x['v'] >= 1e5 for x in l) > 0
        for x in l: R.append((c, hora(x['p']), math.log10(x['v'] + 1) - m, x['v'], forte))
    return R


def tabela(R, chave, ordem=None):
    G = defaultdict(list)
    for r in R: G[chave(r)].append(r)
    for k in ordem or sorted(G):
        l = G.get(k, [])
        if not l: continue
        canais = {r[0] for r in l}; d = [r[2] for r in l]
        # intervalo sorteando CANAIS, não vídeos (um canal com 100 vídeos não pode mandar no resultado)
        por = defaultdict(list); [por[r[0]].append(r[2]) for r in l]; L = list(por.values()); rnd = random.Random(1); B = []
        for _ in range(400):
            a = [y for _ in L for y in rnd.choice(L)]; B.append(st.median(a))
        B.sort(); f = lambda y: f'{10 ** y:.2f}'.replace('.', ',')
        print(f'  {str(k):18} {len(l):5} vídeos · {len(canais):3} canais · {f(st.median(d))}× o normal do canal (entre {f(B[10])} e {f(B[389])}) · passou de 5×: {100 * sum(y > math.log10(5) for y in d) / len(d):.1f}%')


def pares(R, a, b, so1=False):
    """Vídeo no período a × vizinho do MESMO canal no período b (até 3 dias). so1 = só dias com 1 vídeo (tira a vantagem de ser o 1º do dia)."""
    n = Counter((c, h.date()) for c, h, *_ in R); C = defaultdict(list); P = defaultdict(list); [C[c].append((h, d)) for c, h, d, *_ in R if not so1 or n[(c, h.date())] == 1]
    lado = lambda h: 0 if a[0] <= h < a[1] else 1 if b[0] <= h < b[1] else None
    for c, l in C.items():
        l.sort(key=lambda x: x[0])
        for u, w in zip(l, l[1:]):
            i, j = lado(u[0].hour), lado(w[0].hour)
            if None not in (i, j) and i != j and (w[0] - u[0]).days < 4: P[c].append(u[1] - w[1] if i == 0 else w[1] - u[1])
    L = [st.mean(v) for v in P.values()]; T = [x for v in P.values() for x in v]; rnd = random.Random(3)
    if len(L) < 5: return
    B = sorted(st.mean(rnd.choices(L, k=len(L))) for _ in range(1000))
    print(f'  {a}h × {b}h{" · só dias com 1 vídeo" if so1 else ""}: {len(T)} pares, {len(L)} canais · o 1º período ganha {100 * sum(x > 0 for x in T) / len(T):.0f}% · {10 ** st.mean(L):.2f}× ({10 ** B[25]:.2f} a {10 ** B[974]:.2f})')


if __name__ == '__main__':
    V = json.load(open(sys.argv[1])); R = medir(V, int(sys.argv[2]) if len(sys.argv) > 2 else 5)
    print(len(R), 'vídeos de', len({r[0] for r in R}), 'canais'); nomes = [n for *_, n in FAIXAS]
    print('quando postam:', Counter(faixa(r[1].hour) for r in R).most_common()); print('por hora:', sorted(Counter(r[1].hour for r in R).items()))
    print('TODOS'); tabela(R, lambda r: faixa(r[1].hour), nomes)
    print('SÓ CANAIS QUE JÁ TIVERAM UM DE 100 MIL'); tabela([r for r in R if r[4]], lambda r: faixa(r[1].hour), nomes)
    print('DIA DA SEMANA'); tabela(R, lambda r: 'seg ter qua qui sex sáb dom'.split()[r[1].weekday()], 'seg ter qua qui sex sáb dom'.split())
    # quanto da diferença de views a hora explica, depois de tirar o canal
    t = sum(r[2] ** 2 for r in R); m = st.mean(r[2] for r in R); G = defaultdict(list); [G[r[1].hour].append(r[2]) for r in R]
    tot = sum((r[2] - m) ** 2 for r in R); ent = sum(len(l) * (st.mean(l) - m) ** 2 for l in G.values())
    rnd = random.Random(2); y = [r[2] for r in R]; h = [r[1].hour for r in R]; acaso = []
    for _ in range(200):
        rnd.shuffle(h); g = defaultdict(list); [g[a].append(b) for a, b in zip(h, y)]; acaso.append(sum(len(l) * (st.mean(l) - m) ** 2 for l in g.values()) / tot)
    print(f'a hora explica {100 * ent / tot:.2f}% da diferença dentro do canal (por acaso daria {100 * st.mean(acaso):.2f}%)')
    print('VIZINHOS DO MESMO CANAL'); [pares(R, a, (17, 21), s) for a in ((6, 11), (11, 14)) for s in (False, True)]
