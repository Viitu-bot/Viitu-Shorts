"""Troca de voz sem refazer cena: as cenas foram animadas em cima da voz antiga (palavras_v1.json); aqui o relógio delas é esticado ou apertado,
palavra por palavra, para a voz nova (palavras.json). Sem palavras_v1.json, nada muda."""
import difflib, json, re
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'projetos/bv001_caramelo'
limpa = lambda w: re.sub(r'\W', '', w.lower())


def _pontos():
    a, b = P / 'palavras_v1.json', P / 'palavras.json'
    if not a.exists(): return [(0, 0), (1, 1)]
    A, B = json.loads(a.read_text()), json.loads(b.read_text()); L = [(0.0, 0.0)]
    for i, j, n in difflib.SequenceMatcher(None, [limpa(x['palavra']) for x in A], [limpa(x['palavra']) for x in B], autojunk=False).get_matching_blocks():
        L += [(A[i + k]['inicio'], B[j + k]['inicio']) for k in range(n)]
    L.append((A[-1]['fim'], B[-1]['fim'])); r = [L[0]]
    for p in L[1:]:
        if p[0] > r[-1][0] + .04 and p[1] > r[-1][1] + .04: r.append(p)
    return _alisa(r, .07)


def _alisa(r, tol):
    """Só os pontos que fazem falta (desvio até `tol` s): o movimento não fica acelerando e freando a cada palavra."""
    if len(r) < 3: return r
    (a, b), (c, d) = r[0], r[-1]; e, k = max((abs(b + (x - a) * (d - b) / (c - a) - y), i) for i, (x, y) in enumerate(r[1:-1], 1))
    return [r[0], r[-1]] if e <= tol else _alisa(r[:k + 1], tol)[:-1] + _alisa(r[k:], tol)


PT = _pontos()


def _vai(t, a, b):
    k = 1
    while k < len(PT) - 1 and PT[k][a] < t: k += 1
    p, q = PT[k - 1], PT[k]
    if t > PT[-1][a]: return PT[-1][b] + t - PT[-1][a]
    return p[b] + (t - p[a]) * (q[b] - p[b]) / (q[a] - p[a])


def novo(t): return _vai(t, 0, 1)      # segundo da voz antiga → segundo da voz nova
def velho(t): return _vai(t, 1, 0)
