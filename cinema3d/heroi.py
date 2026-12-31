"""O mesmo menino passado pelos critérios da pesquisa (dados/canal_novo/e_se/pesquisa_personagem.md): forma simples, silhueta forte, uma marca só.
'gente' = pessoa simplificada · 'neutro' = pele de cor que não é de ninguém, sem orelha detalhada, nariz nem bochecha.
Uso: <python do blender> cinema3d/heroi.py <cena> <saida.png> [largura] [amostras] · cenas: antes gente neutro (corpo) · c_antes c_gente c_neutro (cena do pastel) · s_* (silhueta)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import menino as m
from menino import *  # noqa: F401,F403
from cel import _elip
from traco import _fim
import pastel_elenco as pe

TOM = {'gente': ('#cf9560', '#a5633e'), 'neutro': ('#ffd84d', '#e79a1f')}


def nuvem(c, giro=0):
    """Cabelo numa forma só: nuvem de cachos assimétrica, com UM cacho caído na testa (a marca)."""
    H = cel(RUIVO, RUIVO_S, -.04, False); D = tinta('#7c3418'); random.seed(4)
    Q = [('ovo', (0, .050, .130), (.285, .250, .235)), ('ovo', (0, .15, -.02), (.235, .15, .18)), ('ovo', (-.236, .06, .03), (.040, .10, .10)), ('ovo', (.236, .06, .03), (.040, .10, .10))]
    L = [(-.262, .120, .092), (-.225, .235, .098), (-.120, .325, .104), (.020, .370, .112), (.155, .335, .108), (.250, .235, .100), (.278, .110, .086)]
    for x, z, r in L: Q += [('ovo', (x, .010, z), (r, r * .95, r)), ('ovo', (x * .92, .150, z * .96), (r, r, r))]
    for x, z, r in ((-.165, .190, .082), (-.050, .222, .088), (.080, .226, .090), (.190, .180, .080)): Q.append(('ovo', (x, -.150 + abs(x) * .38, z), (r, r * .8, r * .88)))
    h = funde(Q, H, TR * 1.15, .013, 2, c, nome='nuvem'); g = Rosto(c, h)
    for x, z, r, a0, a1 in ((-.165, .205, .040, 200, -60), (-.045, .245, .044, 215, -50), (.200, .200, .038, 200, -40), (-.215, .285, .036, 200, 0), (.030, .372, .042, 200, 0), (.205, .315, .038, 190, -10)):
        g.fita([(x + r * math.cos(R(a0 + (a1 - a0) * i / 8)) * (1 - .035 * i), z + r * math.sin(R(a0 + (a1 - a0) * i / 8)) * (1 - .035 * i)) for i in range(9)], [.0010, .0040, .0050, .0052, .0052, .0050, .0044, .0034, .0008], D, .004)
    # o cacho da testa: um "S" gordo que termina enrolado
    P = [(.060, -.120, .262), (.044, -.236, .246), (-.004, -.276, .206), (-.040, -.284, .180), (-.046, -.290, .146), (-.018, -.294, .128), (.010, -.294, .144), (-.002, -.296, .166)]
    tubo(P, [.030, .031, .029, .026, .023, .020, .016, .009], H, TR * .95, c, n=48, seg=16)


def heroi(loc=(0, 0, 0), vira=0, humor='confiante', giro=(0, 0, 0), olha=0, tipo='gente', **k):
    m.S['simples'] = True; m.PELE, m.SOMB = TOM[tipo]; neutro = tipo == 'neutro'
    n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.235, -.10, .64), cotE=(-.275, .03, .83), maoD=(.235, -.10, .64), cotD=(.275, .03, .83), peE=(-.105, -.01, 0), peD=(.115, .02, 0)); a.update(k); corpo(n, **a)
    c = nada((0, -.012, 1.400), giro, n); pl = cel(m.PELE, m.SOMB, -.10, False)
    o = funde([('ovo', (0, .010, .010), (.282, .268, .262))] if neutro else [('ovo', (0, .015, .025), (.278, .264, .258)), ('ovo', (0, -.030, -.085), (.232, .210, .172))], pl, TR * 1.1, .013, 14, c, nome='cabeca')
    if not neutro:
        for s in (-1, 1): ovo((s * .278, .015, -.040), (.036, .030, .054), pl, TR * .9, c, (0, s * 12, 0), seg=24)
    r = Rosto(c, o, olha); nuvem(c); H = {'confiante': dict(p=(.26, .26), i=.09, s=(.018, .044), si=(.10, .22), b='sorriso', m=(.012, .000)), 'mastiga': dict(p=(.30, .30), i=0, s=(.018, .034), si=(0, .12), b='mastiga', m=(.018, .002)), 'feliz': dict(p=(.08, .08), i=0, s=(.040, .040), si=(.10, .10), b='aberta', m=(0, .002)), 'susto': dict(p=(.0, .0), i=0, s=(.062, .062), si=(.12, .12), b='o', m=(0, 0))}[humor]
    for q, s in enumerate((-1, 1)):
        olho(r, s * .102, -.028, s, m.PELE, w=.068, h=.088, palp=H['p'][q], incl=H['i'], mira=H['m'], iris=IRIS); sobrancelha(r, s * .106, .086 + H['s'][q] * .5, s, comp=.056, gr=.0145, incl=-H['si'][q], mat=tinta('#5a2415'))
    boca(r, H['b'], v=-.172, e=1.08)
    if not neutro: nariz(r, m.PELE, v=-.092)
    m.S['simples'] = False; return n


def _quem(q, *a, **k): return menino(*a, **k) if q == 'antes' else heroi(*a, tipo=q, **k)


ACENO = dict(maoD=(.385, -.20, 1.14), cotD=(.335, -.02, .86), poseD='aberta', eixoD=((.12, 0, 1), (0, -1, 0)), peE=(-.12, -.03, 0), peD=(.12, .02, 0), **BOLSO)


def corpo_(q, sombra=True):
    fundo('#8fd8f7'); sombra and disco((0, .02, .001), .30, .002, aceso('#2b5f7a', 1, .32), 0, canto=0); _quem(q, (0, 0, 0), 8, 'confiante', (0, 4, 4), **ACENO); camera((0, -8.6, 1.10), (0, 0, .90), 150)


def cena_(q):
    pe.BOLA = '#fff3d6' if q == 'neutro' else '#ffd95e'
    k = dict(maoD=(.262, -.322, .985), cotD=(.335, -.06, .82), poseD='nada', **BOLSO); n = pe._heroi(lambda *a, **j: _quem(q, *a, **j), giro=(0, -4, 8), **k); pe.pastel(n, (.085, -.365, 1.080), (0, -18, 0), .95, dedos=TOM[q][0] if q in TOM else '#cf9560'); pe._cam()


CENAS = {**{q: (lambda q=q: corpo_(q)) for q in ('antes', 'gente', 'neutro')}, **{'s_' + q: (lambda q=q: corpo_(q, False)) for q in ('antes', 'gente', 'neutro')}, **{'c_' + q: (lambda q=q: cena_(q)) for q in ('antes', 'gente', 'neutro')}}
if __name__ == '__main__':
    import time
    q, saida = sys.argv[1], os.path.abspath(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 1280; N = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    t = time.time(); zerar(); CENAS[q](); t2 = time.time(); foto(saida, W, W * 9 // 16, N); print(q, 'montar', round(t2 - t, 1), 's · imagem', round(time.time() - t2, 1), 's')
