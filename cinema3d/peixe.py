"""bv006 "O AQUÁRIO limpo demais" — uma função por cena, no tempo exato da fala (projetos/bv006_peixe/palavras.json).
@cena(nome, começo no vídeo). A duração é até o começo da próxima. Mesmo jeito do galinha.py."""
from lagartixa import *
from pecas_peixe import *
from pecas_peixe import _some
from gato_agua import telefone, raios_luz, gira_raios, tique, pinga
from coelho import so, lascas, voa, treme

CENAS, FIM, INTEIRAS = [], 112.45, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c):
    import bpy
    pose = next(x[2] for x in CENAS if x[0] == c)(); bpy.context.scene.cycles.transparent_max_bounces = 40      # nuvem de pum e vidro têm muitas camadas; com o padrão (8) saem manchas escuras
    return pose


# ---------- jeitos ----------
UP = {s: [(s * .36, -.06, 1.12), (s * .42, -.12, 1.34), (s * .38, -.14, 1.56)] for s in (1, -1)}
SEG = {s: [(s * .32, -.18, .88), (s * .28, -.40, .90), (s * .16, -.52, .96)] for s in (1, -1)}
CINT = {1: [(.36, -.02, .66), (.38, -.10, .54), (.27, -.16, .53)], -1: [(-.36, -.02, .66), (-.38, -.10, .54), (-.27, -.16, .53)]}
def dia(jan=(-.62, 2.32), **k): return sala(jan, None, False, **k)
def noite(jan=(-.62, 2.32), **k): W = sala(jan, None, True, **k); area((0, -2.8, 1.2), (0, 0, .8), 1.0, 26, '#ffe2c0'); return W
def pos(T, x, y, z): T['raiz'].location = (x, y, z)
def surge(o, t, a, d=.28, e=1.0): k = cai(t, a, d); o.scale = (max(.001, e * k),) * 3; _some(o, k <= 0)
def fraco(T, t, v=1.6): T['tronco'].scale = (1 + .02 * SEN(t * v * 3), 1, 1 - .03 * SEN(t * v * 3))
def bolha_boca(B, t, x, y, z, n0=.0, per=.9):
    for i, b in enumerate(B): u = ((t - n0) / per - i * .5); on = 0 < u < 1.6; b.location = (x + .05 * SEN(u * 6), y, z + .75 * u); _some(b, not on); b.scale = (min(1, .3 + u),) * 3 if on else (.001,) * 3
def gelo(pai, loc=(0, 0, .15), e=1.0):
    g = vazio('gelo', loc, pai, esc=e); bolha('glb', [((0, 0, .05), (.115, .100, .062))], massa('#5BC6E8', digital=.3), .010, 5, g, mao=.010); prato('glt', (0, 0, .125), .040, .05, massa('#FFFFFF', digital=0), g, chanfro=.010); return g


# ---------- 0 a 14,7 s: o aquário brilhando, o peixe mal ----------
def _lava(volta=0):
    """Primeira cena e última (a mesma, um instante antes): a cara gigante do Juninho atrás do vidro, esfregando; o Galã largado no fundo.
    volta = quantos segundos antes do começo do vídeo a cena está."""
    dia(None); J = juninho((.10, 1.05, -1.40), 0, (0, -.5), (8, 0, 0), {1: [(.36, -.10, 1.00), (.40, -.28, 1.12), (.30, -.36, 1.24)], -1: [(-.36, -.10, .96), (-.42, -.26, .92), (-.40, -.36, 1.00)]}, 'feliz', .02); J['raiz'].scale = (2.12,) * 3; A = aquario((0, 0, -.02), 1.44, .74, 2.02, .93, fundo=False, pedras=False, plantas=False); T = betta((.0, -.10, .30), 10, e=1.30, cor_='doente', palp=.52, boca='triste', deitado=-64); fecha_cauda(T, .8); T['rabo'].rotation_euler = (0, R(-62), 0); ES = esponja((.4, .43, 1.2), 1.5); B = [brilhinho((x, -.44, z), .1) for x, z in ((-.62, 1.66), (.60, 1.30), (-.56, .92), (.36, 1.78), (.66, .50))]; bb = [bolhinha((0, 0, 0), r) for r in (.040, .028)]; sb = [bola('sab', (0, .40, 0), r, massa('#FFFFFF', digital=0, brilho=.9), seg=14) for r in (.05, .035, .042, .03, .038, .046)]; C = Cam((0, (0, -5.0, 1.22), (0, 0, 1.03), 59, (0, -.2, .8)))
    def pose(t):
        u = t - volta; C(t); a = u * 9; x, z_ = .46 + .22 * SEN(a), 1.12 + .30 * SEN(a * .5 + .4); ES.location = (x, .44, z_); ES.rotation_euler = (0, R(18 * SEN(a + .6)), 0); J['bracos'][1].rotation_euler = (R(-(z_ - 1.12) * 34), 0, R(-(x - .46) * 60)); cab(J, 8 + 3 * SEN(a * .5), 5 * SEN(a), 0); rosto(J, .5 * SEN(a), -.35 + .4 * (z_ - 1.1), .02); [setattr(o, 'location', (x + .24 * SEN(i * 1.7 + a * .4), .40, z_ + .22 * CO(i * 1.7))) for i, o in enumerate(sb)]
        cintila(B, u + 4, 1.4, .15); fraco(T, u); cab(T, 4 * SEN(u * 3), 0, 0); rosto(T, -.2 if u < 1.05 else 0, .5 if u < 1.05 else 0, .52 if not 1.0 < u < 1.12 else 1); mao_b(T, 1, 0, -96 + 5 * SEN(u * 3), -30); mao_b(T, -1, 0, 20, 0); bolha_boca(bb, u, .20, -.34, .46, .15, 1.0)
    return pose


@cena('01', 0)
def c01(): return _lava()


@cena('02', 2.06)
def c02():
    W = fundo_do_mar(limpo=True); T = betta((0, -.35, .78), 0, e=2.3, cor_='doente', palp=(.62, .50), boca='triste', cabeca=(-4, 12, 0)); fecha_cauda(T, .8); gl = gelo(T['cabeca'], (.02, -.01, .165), 1.0); esconde(T['topete']); L_ = lencol((0, -.62, .0)); C = Cam((0, (0, -4.7, 1.20), (0, 0, .88), 60, (0, -.7, .9)))
    def pose(t): C(t); mar(W, t); fraco(T, t); k = cai(t, .25, .3); gl.location.z = .165 + .5 * (1 - k); _some(gl, k <= 0); sobr_b(T, (0, 0), (-16, 16)); cab(T, -4 + 2 * SEN(t * 5), 12, 0); rosto(T, .1, .3 if t < 1.0 else 0, pisca(t, (.8, 1.6), .56))
    return pose


def lencol(loc, hexa='#F2668B'):
    g = vazio('len', loc); bolha('lnc', [((-.62, 0, .20), (.62, 0, .20), .26, .26), ((-.70, .05, .06), (.70, .05, .06), .20, .20), ((-.30, -.06, .30), (.10, -.05, .34), .16, .14)], massa(hexa, digital=.4, brilho=.1), .022, 8, g, mao=.02); rolinho('lnd', [(-.80, -.14, .40), (-.3, -.22, .47), (.3, -.22, .46), (.80, -.14, .40)], .055, massa('#FFF6E4', digital=.3), g); return g


@cena('03', 4.02)
def c03():
    dia((-.62, 2.34)); mesinha(.62, 2.3, .9, -.35, '#C3CDD8'); tr = torneira_g((-.52, .55, 1.02), .95); J = juninho((.20, .20, .02), -6, (0, 0), (0, 0, 0), {1: UP[1], -1: [(-.36, -.14, .98), (-.42, -.34, 1.06), (-.38, -.46, 1.14)]}, 'feliz', .08); ES = esponja((-.36, -.52, 1.20), 1.0, (0, 0, 10), J['raiz']); ag = rolinho('jato', [(-.52, .24, 1.08), (-.52, .22, .62)], .045, agua_m()); sb = bolhas(12, (-.45, -.30, .66), .06, (.45, .22, .16)); C = Cam((0, (0, -4.9, 1.50), (0, 0, 1.18), 60, (0, -.3, 1.2)))
    def pose(t): C(t); k = cai(t, .06, .30); J['raiz'].location.z = .02 - .9 * (1 - k); cab(J, -4, 7 * SEN(t * 8), 0); rosto(J, 0, 0, pisca(t, (1.1,), .08)); J['bracos'][1].rotation_euler = (0, R(8 * SEN(t * 13)), 0); ES.location.x = -.36 + .03 * SEN(t * 13); [(setattr(o, 'location', (x, y, z + .10 * ((t * .8 + f) % 1))), setattr(o, 'scale', (q * (.4 + .6 * SEN(M.pi * ((t * .8 + f) % 1))),) * 3)) for o, x, y, z, f, q in sb]
    return pose


@cena('04', 6.62)
def c04():
    """O varal da faxina: vidro brilhando, pedrinhas penduradas uma a uma, e a esponja."""
    quintal(False, roupa=False); rolinho('corda', [(-1.5, -.1, 1.92), (0, -.1, 1.80), (1.5, -.1, 1.92)], .014, massa('#FFF6E4', digital=0)); I = []
    def preg(x, z, hexa='#F4B92E'): g = vazio('preg', (x, -.12, z)); tijolo('pgc', (0, 0, .02), (.035, .04, .12), massa(hexa, digital=0), .008, pai=g, torto=0, cortes=0); return g
    g = preg(-.40, 1.84); lamina('vd', (0, 0, -.28), (.46, .012, .46), vidro('#BFEFFF', .22, .80), g); [rolinho('vdm', p, .016, massa('#2C6FB8', digital=0), g) for p in ([(-.23, 0, -.05), (.23, 0, -.05)], [(-.23, 0, -.51), (.23, 0, -.51)], [(-.23, 0, -.05), (-.23, 0, -.51)], [(.23, 0, -.05), (.23, 0, -.51)])]; lamina('vdb', (.06, -.02, -.26), (.05, .004, .34), vidro('#FFFFFF', .5, 1), g, (0, 26, 0)); I.append((g, .05))
    for k in range(6): q = preg(-.02 + .105 * k, 1.815 + .004 * k, '#E8506A'); bola('pdr', (0, 0, -.085), (.045, .036, .038), massa(('#F2668B', '#F4B92E', '#7A5BD0', '#FFF6E4', '#12A5A0', '#E8506A')[k], digital=0, brilho=.7), q, seg=16); [bola('pdg', (0, 0, -.15), (.008, .008, .014), agua_m(), q, seg=10)]; I.append((q, .70 + .10 * k))
    g = preg(.26, 1.40); esconde(g); q = preg(0, 0); q.parent = vazio('pe', (.30, -.16, 1.48)); ES = esponja((0, 0, -.22), 1.35, (0, 0, 0), q); I.append((q.parent, 1.72)); J = juninho((-.40, -.55, .02), 24, (.4, .6), (-10, 0, 0), {1: [(.34, -.12, 1.08), (.36, -.26, 1.24), (.30, -.32, 1.40)], -1: CINT[-1]}, 'feliz', .16); B = [brilhinho((x, -.3, z), .1) for x, z in ((-.30, 1.72), (.32, 1.66), (.50, 1.34))]; pos(J, -.42, -.50, -.46); C = Cam((0, (0, -4.5, 1.40), (0, 0, 1.22), 60, (0, -.1, 1.4)))
    rolinho('fioe', [(.30, -.12, 1.80), (.30, -.14, 1.50)], .008, massa('#FFF6E4', digital=0))
    def pose(t):
        C(t); [(surge(o, t, a, .26), setattr(o, 'rotation_euler', (0, R(9 * SEN(t * 5 + i) * (t > a)), 0))) for i, (o, a) in enumerate(I)]; cintila(B, t, 1.5, .13); cab(J, -10, 5 * SEN(t * 5), 0); rosto(J, .4 + .5 * (t > .8), .6, pisca(t, (1.3,), .16))
    return pose


@cena('05', 9.68)
def c05():
    dia((0, 2.12)); mesinha(.62, 2.3, .9, -.1); A = aquario((0, -.15, .62), 1.30, .60, .82, pedras=False, plantas=False); T = betta((-.06, -.15, .82), 14, e=.92, cor_='doente', palp=.62, boca='triste', deitado=-60); fecha_cauda(T, .9); so_ = vazio('sol', (0, 1.42, 2.0)); bola('sold', (0, 0, 0), (.15, .03, .15), emissao('#FFD23C', 1.0), so_); [tijolo('solr', (SEN(a) * .22, 0, CO(a) * .22), (.03, .02, .09), emissao('#FFB52E', 1.0), .008, (0, math.degrees(a), 0), so_, torto=0, cortes=0) for a in [k * M.tau / 10 for k in range(10)]]; B = [brilhinho((x, -.52, z), .1) for x, z in ((-.5, 1.32), (.5, 1.10), (.38, .78))]; C = Cam((0, (0, -4.7, 1.55), (0, 0, 1.28), 60, (0, -.3, 1.0)))
    def pose(t): C(t); so_.location.z = 1.62 + .62 * vai(t, 0, .9, 0, 1); so_.rotation_euler = (0, t * 1.5, 0); cintila(B, t); fraco(T, t); rosto(T, 0, 0, pisca(t, (.7,), .62))
    return pose


@cena('06', 11.15)
def c06():
    W = fundo_do_mar(limpo=True); T = betta((-.05, -.35, .40), 12, e=1.95, cor_='doente', palp=.5, boca='triste', deitado=-66); fecha_cauda(T, .9); R_ = racao((0, 0, 0), .085); po = lascas(5, ('#C8642E',), .012); C = Cam((0, (0, -4.6, 1.15), (0, 0, .82), 58, (0, -.6, .6)))
    def pose(t):
        C(t); mar(W, t); fraco(T, t); q = min(1, t / .62); v = max(0, t - .62); R_.location = (.30 + .55 * v, -.62, max(.08, 2.2 - 1.32 * q * q + (1.5 * v - 3.6 * v * v) * (v > 0))) ; R_.rotation_euler = (t * 5, t * 4, 0); k = max(0, 1 - abs(t - .66) * 6); cab(T, 0, -10 * k, 0); rosto(T, .5 * (t > .7), .7 * (t < .6), .5 + .5 * k); mao_b(T, 1, 0, -70 * vai(t, 1.15, 1.4, 0, 1), -20)
    return pose


@cena('07', 13.10)
def c07():
    dia(None); L = apelido('BANHO|DE LOJA', 2.06, -.30, .285); mesinha(.50, 2.3, .8, 0); T = betta((0, -.15, 1.02), 0, e=1.72, cor_='doente', palp=(.60, .44), boca='reta'); esconde(T['topete']); [bolha('tch', [((0, .02, .17), (.150, .135, .062)), ((0, .03, .24), (.105, .105, .07)), ((.03, -.03, .29), (-.05, -.05, .27), .045, .040)], massa('#F2668B', digital=.5, brilho=.1), .011, 6, T['cabeca'], mao=.010)]; rl = [rolinho('bob', [(s * .16, -.02, .06), (s * .16, -.02, -.02)], .030, massa('#7A5BD0', digital=0), T['cabeca']) for s in (1, -1)]; J = juninho((-.66, .55, .02), 34, (.4, -.1), (4, 0, 0), {1: [(.34, -.16, .98), (.32, -.36, 1.08), (.24, -.46, 1.16)], -1: CINT[-1]}, 'feliz', .10); sc = vazio('sec', (.20, -.56, 1.20), J['raiz'], (0, 0, 24), 1.1); bolha('scc', [((0, .05, 0), .085), ((0, 0, 0), (0, -.20, 0), .060, .050)], massa('#12A5A0', digital=0, brilho=.7), .010, 4, sc, mao=0); rolinho('scp', [(0, .05, -.05), (0, .07, -.20)], .035, massa('#12A5A0', digital=0, brilho=.7), sc); ar = [rolinho('ar', [(0, 0, 0), (.09, 0, .02), (.18, 0, -.01), (.27, 0, .02)], .012, massa('#FFFFFF', digital=0), raios=[.4, 1, 1, .3]) for _ in range(3)]; B = [brilhinho((x, -.7, z), .1) for x, z in ((.55, 1.5), (-.38, .74), (.60, .82))]; C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.20), 62, (0, -.3, 1.1)))
    def pose(t): C(t); cair(L, t, .42, .030); nada(T, t, 12, 5, 0); cab(T, 0, 6 * SEN(t * 18), 0); rosto(T, 0, 0, pisca(t, (.8,), (.60, .44)) if not .72 < t < .88 else 1); sobr_b(T, (0, .5), (-10, 10)); cintila(B, t, 1.6, .13); [setattr(o, 'location', (-.30 + .16 * ((t * 3 + i / 3) % 1), -.42, 1.24 + .09 * (i - 1))) for i, o in enumerate(ar)]; cab(J, 4, 5 * SEN(t * 9), 0)
    return pose


# ---------- 14,7 a 23,5 s: o veneno que ninguém vê ----------
@cena('08', 14.72)
def c08():
    dia(None); mesinha(.60, 2.3, .8, 0); A = aquario((0, -.10, .60), 1.40, .60, 1.02, pedras=False, plantas=False, fundo=False); T = betta((-.30, -.10, 1.02), 10, e=.92, cor_='doente', palp=.5, boca='reta'); fecha_cauda(T, .9); J = juninho((.34, .62, .02), 0, (0, -.2), (6, 0, 0), {s: [(s * .40, -.12, 1.00), (s * .50, -.20, 1.16), (s * .46, -.16, 1.30)] for s in (1, -1)}, 'feliz', .02); lp = lupa((-.30, -.62, 1.15), .30, (0, 0, 18)); B = [brilhinho((x, -.5, z), .1) for x, z in ((-.60, 1.56), (.60, 1.46), (.56, .80), (-.58, .86))]; C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.16), 62, (0, -.4, 1.1)))
    def pose(t): C(t); lp.location.x = -.55 + 1.05 * vai(t, .1, 1.3, 0, 1); lp.location.z = 1.12 + .10 * SEN(t * 4); nada(T, t, 3, 4, .01); rosto(T, -.6 + 1.2 * vai(t, .1, 1.3, 0, 1), 0, .5); cintila(B, t, 1.8, .16); cab(J, 6, 6 * SEN(t * 6), 0)
    return pose


@cena('09', 16.25)
def c09():
    W = fundo_do_mar(); T = betta((.10, -.25, 1.02), 34, e=1.95, cor_='doente', palp=.46, boca='o'); fecha_cauda(T, .5); P_ = [pum((0, 0, 0), 1, forte=.7, semente=i + 1, cara=i % 2 == 0) for i in range(6)]; C = Cam((0, (0, -4.9, 1.22), (0, 0, 1.08), 60, (0, -.4, 1.0)))
    def pose(t):
        C(t); mar(W, t); nada(T, t, 4, 6); cab(T, 0, 0, -8); rosto(T, .4, .1, pisca(t, (.5, 1.5), .46))
        for i, g in enumerate(P_): u = t * 1.15 - .30 * i; on = u > 0; k = min(1, u * 1.6) if on else 0; a = (-1, 1)[i % 2]; g.location = (.12 + a * (.36 + .30 * min(1.4, u) + .04 * i), -.55 - .02 * i, .98 + .42 * min(2, max(0, u)) + .05 * SEN(t * 5 + i)); g.scale = (max(.001, 1.5 * k),) * 3; _some(g, not on); g.rotation_euler = (0, R(10 * SEN(t * 4 + i)), 0)
    return pose


@cena('10', 18.52)
def c10():
    """A guelra de perto: a portinha abre e solta o veneno."""
    W = fundo_do_mar(plantas=False, bolhas_=False); T = betta((.34, 0, .92), 52, e=2.9, cor_='doente', palp=.4, boca='reta'); fecha_cauda(T, .3); GU = [o for o in T['raiz'].children_recursive if o.name.startswith('btgu') and o.location.x < 0]; [setattr(o, 'scale', (o.scale[0] * 1.3, o.scale[1] * 1.35, o.scale[2] * 1.35)) for o in GU]; [rolinho('gur', [(-.150 - .006 * k, .055 + .016 * k, .040), (-.158 - .004 * k, .066 + .016 * k, -.030), (-.146 - .004 * k, .055 + .016 * k, -.100)], .010, massa('#D8243B', digital=0, brilho=.7), T['tronco'], raios=[.5, 1, .5]) for k in range(3)]; P_ = [pum((0, 0, 0), 1, forte=.9, semente=i + 3, cara=i == 0) for i in range(4)]; se = seta_v((-.44, -.8, 1.34), 1.05); C = Cam((0, (0, -4.7, 1.20), (0, 0, 1.02), 62, (0, -.4, 1.0)))
    def pose(t): C(t); k = abs(SEN(t * 9)); [setattr(o, 'rotation_euler', (0, 0, R(-8 - 40 * k))) for o in GU]; [(setattr(q, 'location', (-.06 - .46 * u, -.62, .84 + .10 * SI(i * 2) + .62 * u * (i % 2) - .28 * u * (1 - i % 2))), setattr(q, 'scale', (max(.001, 1.9 * min(1, u * 2)),) * 3)) for i, q, u in ((i, q, (t * 1.3 + i * .25) % 1) for i, q in enumerate(P_))]; se.location.x = -.44 + .05 * SEN(t * 14); rosto(T, -.6, 0, .4); mao_b(T, -1, 0, 40, 0)
    return pose


def seta_v(loc, e=1.0, rot=0):
    g = vazio('seta', loc, None, (0, rot, 0), e); m = massa('#E0242C', digital=.2, brilho=.6); rolinho('stc', [(-.24, 0, .16), (-.10, 0, .10), (.05, 0, -.02)], .038, m, g); bolha('stp', [((.03, 0, -.02), (.14, 0, -.13), .095, .012)], m, .010, 3, g, mao=0); return g


@cena('11', 19.36)
def c11():
    dia((-.62, 2.34)); mesinha(.36, 2.3, .8, -.1); A = aquario((0, -.15, .36), 1.36, .60, .70, pedras=False, plantas=False); T = betta((.34, -.15, .62), -22, e=.74, cor_='doente', palp=.5, boca='reta'); fecha_cauda(T, .6); J = juninho((-.36, .48, .02), 10, (.2, -.8), (26, 0, 0), {s: [(s * .34, -.14, 1.00), (s * .40, -.32, 1.02), (s * .36, -.46, 1.06)] for s in (1, -1)}, 'reta', .16); v = vo((.44, .55, .18), -12, (-.2, -.7), (14, 0, 0), {1: [(.36, -.02, .90), (.34, -.14, 1.06), (.16, -.24, 1.14)], -1: CINT[-1]}, 'torta'); P_ = [pum((x, -.18, .72), 1.25, forte=.8, semente=i + 5) for i, x in enumerate((-.42, 0, -.14))]; itr = letras('?', (0, -.42, 1.02), .42, massa(AMA, digital=0), FONTE, (86, 0, 0), .03); C = Cam((0, (0, -4.9, 1.55), (0, 0, 1.18), 60, (0, 0, 1.1)))
    def pose(t):
        C(t); s = 1 if t < 1.15 else 0; cab(J, 26 * s + 3 * SEN(t * 22) * s - 4 * (1 - s), 0, 0); rosto(J, .2, -.8 * s, .16 if s else (.02, .30)); boca(J, 'reta'); cab(v, 14 - 10 * (1 - s), 0, 10 * SEN(t * 5) * (1 - s)); rosto(v, -.2, -.7, .36); [(_some(q, t < .55 or int(t * 8) % 2 == 0), setattr(q.location, 'z', .72 + .08 * SEN(t * 3 + i))) for i, q in enumerate(P_)]; surge(itr, t, 1.20, .24); itr.location = (0, -.42, 1.92 + .02 * SEN(t * 8)); nada(T, t, 4, 5, .008)
    return pose


@cena('12', 21.68)
def c12():
    W = fundo_do_mar(bolhas_=False); L = apelido('PUM|INVISÍVEL', 2.02, -.30, .285); T = betta((0, -.20, .86), 0, e=1.85, palp=.30, boca='o', cor_='doente'); g = pum((0, 0, 0), 2.6, forte=.9, cara=True); C = Cam((0, (0, -4.9, 1.30), (0, 0, 1.12), 62, (0, -.3, .9)))
    def pose(t): C(t); mar(W, t); cair(L, t, .48, .026); nada(T, t, 5, 6); k = vai(t, .05, .5, 0, 1); T['tronco'].rotation_euler = (0, R(-10 * SEN(M.pi * min(1, t / .4))), 0); rosto(T, (-.8 if t < 1.0 else .8), .2, pisca(t, (.95,), .30)); boca(T, 'o' if t > .4 else 'reta'); sobr_b(T, (1, 1), (-6, 6)); mao_b(T, 1, 0, -30 - 20 * SEN(t * 20), 0); g.location = (-.44 - .05 * SEN(t * 3), -.70, .62 + .24 * k); g.scale = (max(.001, 2.1 * cai(t, .10, .34)),) * 3; _some(g, t < .10)
    return pose


# ---------- 23,5 a 35,7 s: as faxineiras ----------
@cena('13', 23.50)
def c13():
    W = fundo_do_mar(pedras=True); g, Jn, Q = predio_esp((0, .10, .02), 3, 4, 1.06, acesas=()); P_ = [pum((0, 0, 0), 1, forte=.8, semente=i + 2, cara=True) for i in range(3)]; se = seta_v((-.47, -.8, 1.56), .95); C = Cam((0, (0, -5.0, 1.25), (0, 0, .92), 62, (0, -.2, .9)))
    def pose(t):
        C(t); mar(W, t); [(setattr(q, 'location', (1.3 - 1.0 * min(1, u * 1.1) - .1 * i, -.45, 1.3 + .3 * SEN(i * 2 + t * 2) - .9 * max(0, u - .3) * (u > .3))), setattr(q, 'scale', (max(.001, 1.5 * (1 - max(0, u - .7) / .3)),) * 3), _some(q, u >= .98)) for i, (q, u) in enumerate((q, min(1, max(0, t * .62 - i * .12))) for i, q in enumerate(P_))]; ks = [(1, 3), (0, 2), (2, 1), (1, 1), (0, 0), (2, 3), (0, 3), (1, 2), (2, 0), (2, 2), (0, 1), (1, 0)]; [janela_on(Jn, k, t > .85 + .09 * i) for i, k in enumerate(ks)]; surge(se, t, 1.05, .22, .95); se.location.x = -.47 + .04 * SEN(t * 12)
    return pose


@cena('14', 25.85)
def c14():
    W = fundo_do_mar(); cs = ('#E0243C', '#2D7FC1', '#F28A1C', '#7A5BD0'); g, Jn, Q = predio_esp((0, .10, -.02), 3, 4, 1.16, quem={(x, z): dict(lenco=cs[(x + z) % 4], boca='feliz') for x in range(3) for z in range(4)}, porta=True); C = Cam((0, (0, -4.6, 1.15), (0, 0, .98), 62, (0, -.2, .9)))
    def pose(t): C(t); mar(W, t); [(setattr(f['tronco'].location, 'z', .15 - .22 * (1 - cai(t, .06 + .055 * i, .26))), aceno_f(f, t + i * .3, 16, 26, (1, -1)[i % 2], 64)) for i, f in enumerate(Q.values())]
    return pose


@cena('15', 27.68)
def c15():
    W = fundo_do_mar(); L = apelido('FAXINEIRAS', 1.98, -.30, .255); F = [faxineira((x, y, .02), 2.35, v, lenco=c, **k) for x, y, v, c, k in ((-.48, .10, 12, '#2D7FC1', dict(balde_=True)), (.50, .10, -12, '#F28A1C', dict(vassoura_=True)), (0, -.45, 0, '#E0243C', dict(vassoura_=True)))]; C = Cam((0, (0, -4.9, 1.20), (0, 0, 1.06), 62, (0, -.5, .8)))
    def pose(t): C(t); mar(W, t); cair(L, t, .16, .026); [(setattr(f['raiz'].location, 'z', .02 + .16 * max(0, SEN(t * 9 + i))), f['tronco'].__setattr__('rotation_euler', (0, R(7 * SEN(t * 9 + i)), 0)), aceno_f(f, t, 18, 20, -1, 80) if i == 2 else None) for i, f in enumerate(F)]
    return pose


@cena('16', 28.88)
def c16():
    """O redemoinho do ralo, visto de cima e de lado: as faxineiras rodam e somem."""
    limpar(); PARES.clear(); prato('pia', (0, 0, -.05), 2.4, .1, massa('#D9E6EE', digital=.3, brilho=.6)); tijolo('parede', (0, 2.2, 1.9), (6.4, .2, 4.4), massa('#BFE3EC', digital=.3, escala=.5), .02, torto=.004, cortes=6); luz(False); rolinho('ralo', [(CO(a) * .30, SI(a) * .30 - .2, .03) for a in [k * M.tau / 28 for k in range(28)]], .045, inox(), fechado=True); prato('ralob', (0, -.2, .012), .28, .02, massa('#1A2430', digital=0)); [rolinho('esp', [((.32 + .030 * k) * CO(k * .33 + b), (.32 + .030 * k) * SI(k * .33 + b) - .2, .03 + .006 * k) for k in range(26)], .050, massa('#7CD0EA' if i % 2 else '#FFFFFF', digital=0, brilho=.9), raios=[.3 + .035 * k for k in range(26)]) for i, b in enumerate((0, 1.57, 3.14, 4.71))]
    gp = vazio('giro', (0, -.2, 0)); [setattr(o, 'parent', gp) or setattr(o, 'location', (0, .2, 0)) for o in bpy.data.objects if o.name.startswith('esp')]; F = [faxineira((0, 0, 0), 1.25, 0, lenco=c, boca='o', palp=0, mira=(0, .4)) for c in ('#E0243C', '#2D7FC1', '#F28A1C', '#7A5BD0', '#F2668B')]; vs = vassoura((0, 0, 0), (0, 0, 0), .5); C = Cam((0, (0, -3.6, 3.0), (0, -.1, .22), 58, (0, -.3, .3)))
    def pose(t):
        C(t); gp.rotation_euler = (0, 0, t * 5)
        for i, f in enumerate(F): u = min(1, max(0, t / 2.3 + .10 * (i - 1))); a = t * 5.2 + i * 1.256; q = 1.02 * (1 - u) ** .8; f['raiz'].location = (q * CO(a), q * SEN(a) - .2, .20 * (1 - u) - .55 * max(0, u - .80) / .2); f['raiz'].rotation_euler = (R(10), R(26 * SEN(a)), R(math.degrees(a) * .3)); f['raiz'].scale = (1.25 * (1 - .5 * u),) * 3; [aceno_f(f, t + i, 26, 40, s, 80) for s in (1, -1)]; esconde(f['raiz'], u >= .99)
        vs.location = (.75 * CO(t * 5 + 2), .75 * SEN(t * 5 + 2) - .2, .25); vs.rotation_euler = (R(70), 0, t * 6); esconde(vs, t > 1.7)
    return pose


@cena('17', 31.30)
def c17():
    dia(None, cor_='#CFEAF2'); tr = torneira_g((0, .55, 1.70), 1.5); G = [gota_cloro((x, -.10, 0), .95 if i else 1.45, txt=i == 0) for i, x in enumerate((0, -.52, .52))]; esponja((0, -.75, .20), 1.5, L=.40, H=.24); f = faxineira((0, -.75, .38), 1.65, 0, boca='triste', palp=0, mira=(0, .9)); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.22), 60, (0, -.4, 1.0)), (1.45, (0, -4.1, 1.05), (0, 0, .98), 62, (0, -.7, .7)))
    def pose(t):
        C(t); b = t > 1.45; k = cai(t, .10, .5)
        for i, q in enumerate(G):
            if not b: q.location.z = 1.95 - (.62 if i == 0 else .50) * cai(t, .10 + .22 * i, .4) - .30 * max(0, t - 1.1); surge(q, t, .10 + .22 * i, .3, 1.35 if i == 0 else .9)
            else: q.location = ((0, -.42, .42)[i], .10 if i == 0 else -.20, 1.46 + .05 * SEN(t * 9 + i)); q.scale = ((1.5 if i == 0 else 1.0),) * 3; q.rotation_euler = (R(16), R(6 * SEN(t * 8 + i)), 0)
        f['tronco'].location.x = .012 * SEN(t * 60); [f['bracos'][s].__setattr__('rotation_euler', (0, R(-s * (70 + 6 * SEN(t * 40))), R(s * 40))) for s in (1, -1)]; boca(f, 'o' if b else 'triste'); rosto(f, .6 * SEN(t * 9), .9, 0)
    return pose


@cena('18', 34.20)
def c18():
    dia(None); L = apelido('DESPEJO', 1.80, -.30, .33); g, Jn, Q = predio_esp((.22, .55, .02), 3, 3, .86, acesas=(), porta=True); [tijolo('tabx', (.22, .36, .20), (.42, .03, .06), massa('#A9623F', digital=.4), .008, (0, a, 0), torto=0, cortes=0) for a in (28, -28)]; F = [faxineira((x, -.62, .02), 1.55, v, lenco=c, boca='triste', palp=.30) for x, v, c in ((-.50, 14, '#E0243C'), (.02, 0, '#2D7FC1'))]
    def mala(x, y, hexa, e=1.0): g_ = vazio('mala', (x, y, .02), esc=e); tijolo('mlc', (0, 0, .13), (.34, .14, .25), massa(hexa, digital=.4), .03, pai=g_); rolinho('mla', [(-.06, 0, .26), (-.05, 0, .31), (.05, 0, .31), (.06, 0, .26)], .012, massa('#4A2A1A', digital=0), g_); [tijolo('mlt', (s * .10, -.072, .13), (.03, .01, .25), massa('#4A2A1A', digital=0), .003, pai=g_, torto=0, cortes=0) for s in (1, -1)]; return g_
    M_ = [mala(-.24, -.85, '#F28A1C'), mala(.52, -.72, '#7A5BD0', 1.3), mala(.50, -.74, '#E8506A', .9)]; M_[2].location.z = .35; ge = vazio('sofa', (-.72, -.05, .02)); tijolo('sfa', (0, 0, .14), (.50, .26, .16), massa('#12A5A0'), .05, pai=ge); tijolo('sfb', (0, .10, .28), (.50, .10, .26), massa('#12A5A0'), .05, pai=ge); C = Cam((0, (0, -5.0, 1.20), (0, 0, .84), 62, (0, -.6, .8)))
    def pose(t): C(t); cair(L, t, .42, .032); [(f['tronco'].__setattr__('rotation_euler', (0, R(5 * SEN(t * 4 + i)), 0)), rosto(f, .3, -.2 if t < .7 else 0, pisca(t, (.7 + .2 * i,), .30))) for i, f in enumerate(F)]; [surge(m, t, .02 + .08 * i, .22, (1, 1.3, .9)[i]) for i, m in enumerate(M_)]; aceno_f(F[0], t, 14, 16, -1, 60)
    return pose


# ---------- 35,7 a 56,1 s: a faxina da vó ----------
@cena('19', 35.66)
def c19():
    dia((-.62, 2.34)); mesinha(.56, 2.3, .8, .10); A = aquario((.30, .10, .56), 1.20, .56, .74, pedras=False, plantas=False); T = betta((.30, .10, .80), 0, e=.80, cor_='doente', palp=.5, boca='triste'); fecha_cauda(T, .7); J = juninho((-.72, -.42, .02), 58, (.3, .2), (-6, 0, 0), {s: [(s * .30, -.20, .96), (s * .22, -.40, 1.00), (s * .12, -.50, 1.04)] for s in (1, -1)}, 'triste', .06); ES = esponja((0, -.60, 1.06), 1.0, (0, 0, 0), J['raiz']); v = vo((.34, -.50, .02), -34, (-.4, .2), (0, 0, 0), {1: [(.36, -.02, .66), (.38, -.10, .54), (.27, -.16, .53)], -1: [(-.34, -.22, .84), (-.34, -.42, .98), (-.32, -.50, 1.12)]}, 'reta'); C = Cam((0, (-.12, -5.0, 1.40), (-.12, 0, 1.08), 58, (0, -.5, 1.0)))
    def pose(t): C(t); k = cai(t, .20, .24); J['raiz'].location.x = -1.05 + .38 * vai(t, 0, .22, 0, 1) - .10 * k; v['bracos'][-1].rotation_euler = (R(20 - 20 * k), 0, 0); cab(v, 0, 0, 9 * SEN(t * 13) * (t > .5)); rosto(v, -.5, .1, .40); cab(J, -6 + 14 * vai(t, .5, .8, 0, 1), 0, 0); rosto(J, .3, .3 - .9 * vai(t, .5, .8, 0, 1), .06); rosto(T, -.4, .2, .5)
    return pose


@cena('20', 37.43)
def c20():
    """Um quarto só: o aquário vira 4 fatias e a de cima sai."""
    dia(None); mesinha(.50, 2.3, .8, 0); A = aquario((0, 0, .50), 1.40, .56, 1.24, .02, pedras=False, plantas=False, brilho=False); Q = [tijolo('fat', (0, .02, .50 + .15 + .292 * k), (1.32, .44, .280), massa(('#3FA9DC', '#58BEE0', '#74CDE9', '#F4B92E')[k], digital=.15, brilho=.7), .03, torto=0, cortes=0) for k in range(4)]; N_ = [letras('1/4', (0, -.24, .50 + .15 + .292 * k), .20, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .012) for k in range(4)]; mg = rolinho('mang', [(.30, 0, 1.66), (.36, -.1, 1.92), (.74, -.2, 1.90), (.92, -.3, 1.30), (.94, -.3, .60)], .040, massa('#7CC75B', digital=0, brilho=.7)); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.16), 62, (0, -.2, 1.1)))
    def pose(t):
        C(t); k = vai(t, .55, 1.15, 0, 1); q, n = Q[3], N_[3]; q.location = (1.5 * k, .02 - .5 * k, 1.526 + .16 * SEN(M.pi * k)); q.rotation_euler = (0, R(18 * k), 0); n.location = (1.5 * k, -.24 - .5 * k, 1.526 + .16 * SEN(M.pi * k)); n.rotation_euler = (R(90), R(18 * k), 0)
        for i in range(4): s = cai(t, .02 + .09 * i, .22); Q[i].scale = (1, 1, max(.02, s)); esconde(Q[i], s <= 0); surge(N_[i], t, .08 + .09 * i, .2)
        esconde(mg, True)
    return pose


@cena('21', 38.97)
def c21():
    W = fundo_do_mar(pedras=True); cg = conta_gotas((.02, -.35, 1.78), 1.7, (0, 14, 0)); gt = [bola('rem', (0, 0, 0), (.055, .055, .070), massa('#3F7BE8', digital=0, brilho=.95), seg=18) for _ in range(3)]; G = [gota_cloro((x, -.30, z), 1.35, txt=True) for x, z in ((-.45, .62), (.48, .72))]; P_ = [estrela((x, -.45, z), .001, '#FFFFFF', 9) for x, z in ((-.45, .62), (.48, .72))]; C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.14), 62, (0, -.4, 1.0)))
    def pose(t):
        C(t); mar(W, t); cg.location.z = 1.78 - .06 * max(0, SEN(t * 9))
        for i, g in enumerate(gt): u = max(0, t - .10 - .32 * i); g.location = (.02 + (-.45, .45, 0)[i] * min(1, u * 2), -.38, 1.72 - 2.6 * u * u - .5 * u); esconde(g, u <= 0 or g.location.z < .80)
        for i, (q, p) in enumerate(zip(G, P_)): a = .66 + .34 * i; k = vai(t, a, a + .14, 0, 1); q.scale = (max(.001, 1.35 * (1 - k)),) * 3; _some(q, k >= 1); q.rotation_euler = (0, R(6 * SEN(t * 10 + i) + 24 * SEN(t * 60) * (a - .15 < t < a)), 0); z = max(0, 1 - abs(t - a - .10) / .14); p.scale = (.34 * z + .001,) * 3; esconde(p, z <= .05)
    return pose


@cena('22', 40.80)
def c22():
    dia((-.62, 2.36)); mesinha(.40, 2.2, .9, -.35); B = balde((0, -.42, .40), 1.10); v = vo((0, .26, .26), 0, (0, -.6), (14, 0, 0), {s: [(s * .34, -.18, .72), (s * .28, -.42, .74), (s * .19, -.62, .72)] for s in (1, -1)}, 'feliz'); ES = esponja((0, -.40, .98), 1.05, n=20); GT = [bola('gt', (0, 0, 0), (.018, .018, .028), agua_m(), seg=12) for _ in range(6)]; f = [faxineira((x, -.52, 1.24), .62, 0, lenco=c, palp=.98) for x, c in ((-.10, '#E0243C'), (.10, '#2D7FC1'))]; C = Cam((0, (0, -4.6, 1.55), (0, 0, 1.12), 60, (0, -.5, 1.1)))
    def pose(t):
        C(t); k = max(0, SEN(t * 6.5)); ES.scale = (1.05 * (1 - .22 * k), 1.05, 1.05 * (1 + .14 * k)); [v['bracos'][s].__setattr__('rotation_euler', (0, 0, R(s * 4 * k))) for s in (1, -1)]; [(setattr(g, 'location', (-.16 + .064 * i, -.44, 1.0 - .30 * ((t * 2.4 + i * .37) % 1) ** 2)), esconde(g, t < .3)) for i, g in enumerate(GT)]
        for i, q in enumerate(f): q['raiz'].location = ((-.10, .10)[i] * (1 - .25 * k), -.50, 1.075 + .03 * k); q['tronco'].rotation_euler = (0, R(7 * SEN(t * 6.5 + i)), 0)
        cab(v, 14, 0, 4 * SEN(t * 3)); rosto(v, 0, -.7, pisca(t, (.9,), .36))
    return pose


@cena('23', 42.72)
def c23():
    """Dentro do balde: as faxineiras de férias na boia."""
    dia(None); B = balde((0, .10, .02), 3.0, agua=True); ES = esponja((.02, .30, 1.10), 1.5, (24, 0, -8)); BO = [vazio('boia', (x, y, 1.02)) for x, y in ((-.38, -.28), (.36, -.32))]; F = []
    for b, c, c2 in zip(BO, ('#E0243C', '#F28A1C'), ('#F2668B', '#12A5A0')): rolinho('boi', [(CO(a) * .185, SI(a) * .185, .03) for a in [k * M.tau / 20 for k in range(20)]], .070, massa(c2, digital=0, brilho=.7), b, fechado=True); f = faxineira((0, 0, -.06), 1.35, 0, pai=b, lenco=c); oculos_sol(f['tronco'], -.098, .042, .62); F.append(f)
    pl = placa('AQUÁRIO', (0, -.68, .52), .17, .80, .26); C = Cam((0, (0, -4.8, 1.95), (0, 0, .98), 62, (0, -.4, 1.0)))
    def pose(t): C(t); [(setattr(b.location, 'z', 1.02 + .025 * SEN(t * 5 + i * 2)), setattr(b, 'rotation_euler', (R(5 * SEN(t * 4 + i)), R(6 * SEN(t * 3.4 + i)), R(10 * SEN(t * 2 + i))))) for i, b in enumerate(BO)]; aceno_f(F[0], t, 12, 24, -1, 80); aceno_f(F[1], t, 14, 20, 1, 84); ES.location.z = 1.10 + .02 * SEN(t * 4)
    return pose


@cena('24', 44.80)
def c24():
    dia(None); L = apelido('FAXINA|DA VÓ', 2.04, -.30, .30); v = vo((-.16, .05, .02), 6, (0, 0), (0, 0, 0), {1: CINT[1], -1: [(-.36, -.10, .90), (-.44, -.18, 1.12), (-.42, -.22, 1.32)]}, 'feliz'); ES = esponja((-.42, -.26, 1.46), .80, (0, 0, 0), v['raiz']); B = balde((.46, -.45, .02), 1.25); f = faxineira((.46, -.45, .40), 1.15, -10, lenco='#2D7FC1'); BR_ = [brilhinho((x, -.6, z), .1) for x, z in ((.40, 1.30), (-.66, 1.05), (.74, .86))]; C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.14), 62, (0, -.2, 1.0)))
    def pose(t): C(t); cair(L, t, .46, .030); cab(v, -3, 6 * SEN(t * 7), 0); rosto(v, 0, 0, pisca(t, (.9,), .36)); v['bracos'][-1].rotation_euler = (0, R(6 * SEN(t * 9)), 0); aceno_f(f, t, 18, 24, -1, 82); cintila(BR_, t, 1.6, .13)
    return pose


@cena('25', 46.53)
def c25():
    W = fundo_do_mar(); g, Jn, Q = predio_esp((.16, .30, .02), 3, 4, 1.02, acesas=((1, 2),), quem={(1, 2): dict(lenco='#E0243C', boca='triste', palp=.3)}); pl = placa('TEM VAGA', (.16, -.02, 1.60), .135, .74, .22, '#3FB56B', '#FFFFFF'); f = faxineira((-1.0, -.55, .02), 1.6, 40, lenco='#F28A1C'); ml = vazio('mala', (.16, -.12, .02), f['raiz'], esc=.62); tijolo('mlc', (0, 0, .13), (.34, .14, .25), massa('#7A5BD0', digital=.4), .03, pai=ml); rolinho('mla', [(-.06, 0, .26), (-.05, 0, .31), (.05, 0, .31), (.06, 0, .26)], .014, massa('#4A2A1A', digital=0), ml); C = Cam((0, (0, -5.0, 1.30), (0, 0, 1.00), 62, (0, -.5, .8)))
    def pose(t): C(t); mar(W, t); f['raiz'].location = (-1.05 + .34 * t, -.55, .02 + .05 * abs(SEN(t * 7))); f['tronco'].rotation_euler = (0, R(6 * SEN(t * 7)), 0); rosto(f, .5, .4, pisca(t, (.8,), 0)); surge(pl, t, .16, .26); aceno_f(Q[1, 2], t, 10, 20, 1, 60)
    return pose


@cena('26', 48.40)
def c26():
    """A folhinha vira semana por semana e as janelas acendem."""
    W = fundo_do_mar(); cs = ('#E0243C', '#2D7FC1', '#F28A1C', '#7A5BD0'); ks = [(1, 1), (0, 3), (2, 2), (2, 0), (0, 1), (1, 3), (0, 0), (2, 3), (1, 0), (0, 2), (2, 1), (1, 2)]; g, Jn, Q = predio_esp((-.41, .25, .02), 3, 4, .82, acesas=(), quem={k: dict(lenco=cs[i % 4]) for i, k in enumerate(ks)}, porta=True); ca = vazio('cal', (.42, -.45, 1.02)); tijolo('clb', (0, .02, 0), (.62, .04, .74), massa('#FFFFFF', digital=0), .02, pai=ca, torto=0, cortes=0); tijolo('clt', (0, 0, .30), (.62, .05, .17), massa('#E0243C', digital=0), .02, pai=ca, torto=0, cortes=0); letras('SEMANA', (0, -.03, .30), .125, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .008, ca); N_ = [letras(str(k + 1), (0, -.01, -.07), .52, massa('#2B2733', digital=0), FONTE, (90, 0, 0), .012, ca) for k in range(6)]; C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.02), 60, (0, -.3, 1.0)))
    def pose(t):
        C(t); mar(W, t); w = min(5, int(max(0, t - .12) / .34)); u = (max(0, t - .12) / .34) % 1 if w < 5 else 1; [esconde(n, i != w) for i, n in enumerate(N_)]; ca.scale = (.92 + .09 * max(0, 1 - u * 4) * (w > 0),) * 3
        for i, k in enumerate(ks): a = .12 + .34 * (i // 2) + .10 * (i % 2); on = t >= a; janela_on(Jn, k, on); f = Q[k]; _some(f['tronco'], not on); f['tronco'].location.z = .15 - .20 * (1 - cai(t, a, .24)); on and aceno_f(f, t + i, 16, 24, 1, 60); [setattr(f['bocas'][b], 'hide_render', b != 'feliz' or not on) for b in f['bocas']]
    return pose


@cena('27', 51.13)
def c27():
    """Dia sim, dia não: a vó de jaleco, o tubo e o quadradinho do dia."""
    dia((-.66, 2.36)); mesinha(.56, 2.3, .8, -.20); v = vo((.02, .40, .02), 0, (0, .1), (4, 0, 0), {1: [(.36, -.10, .92), (.36, -.24, 1.12), (.27, -.30, 1.26)], -1: [(-.34, -.18, .78), (-.34, -.34, .76), (-.24, -.44, .74)]}, 'reta'); tb, lq = tubo((.21, -.36, 1.20), 1.25, (0, -8, 0), v['raiz'], '#6FBF4A'); A = aquario((-.55, -.20, .56), .80, .50, .58, semente=6); T = betta((-.52, -.20, .82), 14, e=.55, cor_='doente', palp=.4); D = [vazio('dia', (-.20 + .215 * k, -.55, .74), esc=1) for k in range(5)]; [(tijolo('dqa', (0, 0, 0), (.19, .04, .24), massa('#FFFFFF' if k % 2 == 0 else '#B9C4CF', digital=0), .02, pai=d, torto=0, cortes=0), letras('S T Q Q S'.split()[k], (0, -.024, .068), .080, massa('#2B2733', digital=0), FONTE, (90, 0, 0), .004, d)) for k, d in enumerate(D)]; [setattr(d, 'location', (.10 + .2 * k, -.62, .70)) for k, d in enumerate(D)]; CK = [certo((.10 + .2 * k, -.66, .665), .36) for k in (0, 2, 4)]; NA = [rolinho('nao', [(.10 + .2 * k - .045, -.66, .665), (.10 + .2 * k + .045, -.66, .665)], .013, massa('#6B7784', digital=0)) for k in (1, 3)]; [setattr(q.location, 'x', q.location.x - .37) for q in (*D, *CK, *NA)]; C = Cam((0, (0, -4.7, 1.45), (0, 0, 1.08), 60, (0, -.4, 1.0)))
    def pose(t):
        C(t); a = (.90, 1.30, 1.80, 2.15, 2.55); [surge(q, t, a[i * 2], .22, .36) for i, q in enumerate(CK)]; [esconde(q, t < a[i * 2 + 1]) for i, q in enumerate(NA)]; s = SEN(t * 16) * (t < .8); v['bracos'][1].rotation_euler = (0, R(8 * s), 0); cab(v, 0, 6 * (t > .8) * SEN(t * 3), 0); rosto(v, .5, .3, pisca(t, (1.5, 2.4), .36)); nada(T, t, 5, 5, .01); lq.data.materials[0] = massa('#6FBF4A' if t < 1.7 else '#F4D23C', digital=0, brilho=.8)
    return pose


@cena('28', 54.14)
def c28():
    W = fundo_do_mar(); L = apelido('PERÍODO DE|EXPERIÊNCIA', 2.02, -.30, .215); F = faxineira((0, -.30, .02), 3.6, 0, lenco='#7A5BD0', boca='triste', palp=0, vassoura_=True); q = vazio('crac', (.0, -.096, -.030), F['tronco'], esc=.30); tijolo('crc', (0, 0, 0), (.42, .02, .26), massa('#FFFFFF', digital=0), .02, pai=q, torto=0, cortes=0); letras('NOVATA', (0, -.014, 0), .105, massa('#E0243C', digital=0), FONTE, (90, 0, 0), .006, q); sr = [bola('suor', (0, 0, 0), (.012, .010, .018), agua_m(), F['tronco'], seg=12) for _ in range(2)]; C = Cam((0, (0, -4.9, 1.30), (0, 0, 1.12), 62, (0, -.5, .8)))
    def pose(t): C(t); mar(W, t); cair(L, t, .46, .020); F['tronco'].location.x = .005 * SEN(t * 55); rosto(F, .7 * SEN(t * 5), .2, pisca(t, (.6, 1.4), 0)); [(setattr(o, 'location', ((-.085, .088)[i], -.055, .085 - .11 * ((t * 1.1 + i * .5) % 1)))) for i, o in enumerate(sr)]; F['bracos'][1].rotation_euler = (0, 0, R(8 * SEN(t * 24))); boca(F, 'triste' if t < 1.3 else 'feliz')
    return pose


# ---------- 56,1 a 67,3 s: ração demais ----------
@cena('29', 56.12)
def c29():
    """O Juninho com olhão de dó, grudado no vidro."""
    dia(None); J = juninho((0, .85, -1.78), 0, (0, -.3), (6, 0, 0), {s: [(s * .34, -.14, 1.02), (s * .34, -.24, 1.18), (s * .28, -.26, 1.30)] for s in (1, -1)}, 'triste', .02); J['raiz'].scale = (2.05,) * 3; A = aquario((0, 0, -.02), 1.76, .60, 2.05, .93, fundo=False, brilho=True); T = betta((-.42, -.08, .56), 40, e=1.05, cor_='doente', palp=.40, boca='triste'); LG = [gota(J['cabeca'], (0, 0, 0), .020) for s in (1, -1)]; C = Cam((0, (0, -5.0, 1.22), (0, 0, 1.03), 66, (0, -.2, .8)))
    def pose(t): C(t); nada(T, t, 4, 5, .01); rosto(T, .6, .7, pisca(t, (1.0,), .40)); rosto(J, -.25, -.5, .02); cab(J, 6, 10 * vai(t, .3, .7, 0, 1), 0); [setattr(o, 'location', Vector(((1, -1)[i] * .085, -.170, .02 - .10 * vai(t, .5, 1.6, 0, 1)))) for i, o in enumerate(LG)]
    return pose


@cena('30', 57.80)
def c30():
    W = fundo_do_mar(plantas=True); T = betta((0, -.25, .92), 0, e=1.75, palp=.06, boca='o', cor_='doente'); fecha_cauda(T, .3); rd = random.Random(4); R_ = [(racao((0, 0, 0), .042), rd.uniform(-.95, .95), rd.uniform(-.85, .2), rd.uniform(0, 1.0), rd.uniform(.02, .16)) for _ in range(64)]; pt = pote_racao((.30, -.5, 2.45), 2.0, (0, 150, 0)); C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.10), 62, (0, -.4, 1.0)))
    def pose(t):
        C(t); mar(W, t); pt.location.z = 2.36 + .06 * SEN(t * 26); nada(T, t, 9, 8); mao_b(T, 1, 0, -100, 20); mao_b(T, -1, 0, 100, -20); cab(T, 0, 7 * SEN(t * 16), 0); rosto(T, .3 * SEN(t * 9), .8, .06)
        for o, x, y, f, z0 in R_: u = t * 1.35 - f * .95; z_ = 2.3 - 2.1 * u - .5 * max(0, u) ** 2; mm = z0 + .30 * max(0, 1 - abs(x) / .9) * (y < 0) * min(1, t); o.location = (x + .05 * SEN(t * 5 + f * 9) * (z_ > mm), y, max(mm, z_)); esconde(o, u < 0)
    return pose


@cena('31', 59.30)
def c31():
    """A sobra no fundo fica verde, cria mosquinha e solta o veneno."""
    W = fundo_do_mar(bolhas_=False); rd = random.Random(7); R_ = [racao((rd.gauss(0, .30), -.45 + rd.uniform(-.25, .25), 0), .075, hexa='#C8642E') for _ in range(34)]; [setattr(o.location, 'z', .05 + max(0, .46 - abs(o.location.x) * .75) * rd.uniform(.2, 1)) for o in R_]; V_ = [bola('mofo', o.location + Vector((0, -.012, .012)), (.077, .077, .066), massa(('#7FA83B', '#5E8A35', '#9BB84E')[i % 3], digital=.4, brilho=.2), seg=14) for i, o in enumerate(R_)]; P_ = [pum((0, 0, 0), 1, forte=.85, semente=i + 1, cara=True) for i in range(5)]; T = betta((.62, .30, 1.30), -34, e=1.15, cor_='doente', palp=.10, boca='triste'); C = Cam((0, (0, -4.7, 1.15), (0, 0, .86), 60, (0, -.5, .6)))
    def pose(t):
        C(t); mar(W, t); nada(T, t, 9, 7, .02); T['raiz'].location.x = .62 + .10 * vai(t, 1.4, 2.2, 0, 1); rosto(T, -.6, -.7, pisca(t, (1.2,), .10)); [esconde(o, t < .30 + .024 * i) for i, o in enumerate(V_)]
        for i, g in enumerate(P_): u = t - 1.35 - .24 * i; k = min(1, max(0, u * 2)); g.location = ((-.45, .12, -.12, .34, -.30)[i], -.62, .42 + .62 * max(0, u)); g.scale = (max(.001, (1.9, 1.5, 2.2, 1.4, 1.6)[i] * k),) * 3; _some(g, u <= 0)
    return pose


@cena('32', 62.12)
def c32():
    """Uma vez por dia: guardanapo, talher e um sininho."""
    W = fundo_do_mar(); mesinha(.46, 1.5, .5, -.45); tijolo('toal', (0, -.45, .475), (1.2, .54, .03), massa('#D8343B', digital=.3), .012, torto=0, cortes=0); T = betta((0, -.02, .98), 0, e=1.72, palp=.20, boca='feliz', cor_='doente'); gd = guardanapo(T['cabeca'], (0, -.150, -.095), 1.0); prato('prt', (0, -.50, .515), .19, .03, massa('#FFFFFF', digital=0, brilho=.8), r2=.22, chanfro=.008); cl = bolha('cloche', [((0, 0, .03), (.19, .19, .15))], inox(), .012, 4, None, mao=0); bola('clb', (0, 0, .19), .028, ouro(), cl); r = racao((0, -.50, .565), .045); br = raios_luz(-.42, .60, 9, .5); N_ = letras('1x', (.44, -.45, 1.56), .34, massa(AMA, digital=0), FONTE, (86, 0, 0), .03); C = Cam((0, (0, -4.7, 1.25), (0, 0, 1.00), 62, (0, -.5, .9)))
    def pose(t): C(t); mar(W, t); nada(T, t, 6, 7, .012); k = vai(t, .35, .62, 0, 1); cl.location = (0 + .42 * k, -.50, .52 + .55 * k); cl.rotation_euler = (0, R(50 * k), 0); gira_raios(br, t, 0, -.40, .60, .62, k * .9); rosto(T, 0, -.7 if t < 1.2 else .1, pisca(t, (.3,), .10)); sobr_b(T, (1 * k, 1 * k), (0, 0)); surge(N_, t, .70, .24); mao_b(T, 1, 0, -20 - 10 * SEN(t * 12), 0)
    return pose


@cena('33', 63.84)
def c33():
    W = fundo_do_mar(); T = betta((-.32, -.15, .88), 18, e=1.62, palp=.20, boca='o', cor_='doente'); rl, PH, PM, FQ = relogio_parede((.40, -.45, 1.74), .54); [esconde(o) for o in FQ]; R_ = [racao((0, 0, 0), .046) for _ in range(4)]; N_ = letras('2 MIN', (.40, -.60, 1.30), .20, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .02); C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.10), 62, (0, -.4, 1.0)))
    def pose(t):
        C(t); mar(W, t); nada(T, t, 9, 7); surge(N_, t, .62, .24); b = 0
        for i, o in enumerate(R_): u = min(1, max(0, (t - .08 - .32 * i) / .36)); o.location = (.55 - .74 * u, -.62, 1.02 + .30 * (1 - u) * (1, -.4, .6, -.8)[i] - .04); esconde(o, u >= 1 or t < .08 + .32 * i - .3); b = b or .7 < u < 1
        boca(T, 'o' if b else 'feliz'); cab(T, 0, 0, 10 * b); rosto(T, .5, .1, .20)
        PM.rotation_euler = (0, R(360 * t / 1.6), 0)
    return pose


@cena('34', 65.58)
def c34():
    dia(None); L = apelido('PRATO FEITO', 2.00, -.30, .212); mesinha(.60, 2.2, .9, -.2, '#C98544'); g = vazio('pf', (0, -.42, .62)); prato('pfa', (0, 0, .02), .34, .04, massa('#FFFFFF', digital=0, brilho=.8), g, r2=.40, chanfro=.012); r = racao((0, -.02, .085), .060, g); fl = vazio('bandr', (0, 0, .13), g); rolinho('bdp', [(0, 0, 0), (0, 0, .24)], .008, massa('#C98544', digital=0), fl); tijolo('bdb', (.075, 0, .19), (.15, .008, .095), massa('#3FB56B', digital=0), .004, pai=fl, torto=0, cortes=0); ga = vazio('garf', (-.56, 0, .02), g); rolinho('gfc', [(0, -.20, 0), (0, .05, 0)], .015, inox(), ga); [rolinho('gfd', [(s * .028, .05, 0), (s * .030, .18, 0)], .009, inox(), ga) for s in (-1, 0, 1)]; fa = rolinho('faca', [(.56, -.20, .02), (.56, .0, .02), (.57, .18, .02)], .018, inox(), g, raios=[.8, 1, 1.4]); T = betta((0, .38, 1.10), 0, e=1.32, palp=.15, boca='reta', cor_='doente', mira=(0, -.9)); C = Cam((0, (0, -4.6, 1.75), (0, 0, 1.18), 60, (0, -.3, .9)))
    def pose(t): C(t); cair(L, t, .30, .026); nada(T, t, 5, 6, .01); rosto(T, 0, -.9 if t < 1.0 else 0, .15 if t < 1.0 else (.10)); sobr_b(T, (0, 1.2 * (t > 1.0)), (0, 0)); k = cai(t, .10, .3); r.location.z = .085 + .8 * (1 - k); surge(fl, t, .42, .24)
    return pose


# ---------- 67,3 a 81 s: o outro macho, a suíte ----------
@cena('35', 67.26)
def c35():
    """Solidão? O Galã no banquinho, chuva de bolha e violino."""
    W = fundo_do_mar(cor_='#6FA9D8', bolhas_=True); T = betta((-.20, -.20, .92), 16, e=1.65, palp=.52, boca='triste', cor_='doente'); fecha_cauda(T, .6); BL = vazio('bal', (.36, -.34, 1.70)); bola('blp', (0, .02, 0), (.40, .05, .34), massa('#FFFFFF', digital=0, brilho=.6), BL); [bola('blq', (-.28 - .10 * i, 0, -.34 - .10 * i), (.06 - .02 * i, .03, .05 - .016 * i), massa('#FFFFFF', digital=0, brilho=.6), BL, seg=14) for i in range(2)]; T2 = betta((0, -.10, -.02), -12, e=.62, palp=.2, boca='feliz', pai=BL); C = Cam((0, (0, -4.9, 1.28), (0, 0, 1.12), 62, (0, -.3, 1.0)))
    def pose(t): C(t); mar(W, t); nada(T, t, 3, 4, .01); rosto(T, .6, .8, .52); cab(T, -8, 8, 0); surge(BL, t, .55, .3); nada(T2, t, 6, 8, .01)
    return pose


@cena('36', 68.89)
def c36():
    dia((-.62, 2.34)); J = juninho((-.40, .20, .02), 12, (.3, .1), (-4, 0, 0), {1: [(.34, -.12, 1.08), (.38, -.28, 1.24), (.34, -.36, 1.40)], -1: CINT[-1]}, 'feliz', .10); s_ = saquinho((.42, -.42, 1.00), 1.0); T = betta((0, 0, -.06), -14, e=.70, cor_='rival', palp=.42, boca='triste', pai=s_); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.14), 60, (0, -.3, 1.1)))
    def pose(t): C(t); k = cai(t, .05, .30); s_.location = (.33 + .6 * (1 - k), -.42, 1.02 + .02 * SEN(t * 6)); s_.rotation_euler = (0, R(7 * SEN(t * 6)), 0); nada(T, t, 8, 6, .01); rosto(T, -.3, 0, pisca(t, (.8,), .42)); sobr_b(T, (-.4, -.4), (20, -20)); cab(J, -4, 6 * SEN(t * 9), 0); rosto(J, .5, -.2, .10)
    return pose


@cena('37', 70.18)
def c37():
    """Cara a cara, os dois abertos."""
    W = fundo_do_mar(plantas=False); A_ = betta((-.50, -.25, 1.02), 62, e=1.55, palp=.36, boca='triste'); B_ = betta((.50, -.25, 1.02), -62, e=1.55, cor_='rival', palp=.36, boca='triste'); E_ = estrela((0, -.75, 1.10), .001, '#FFD23C', 9); C = Cam((0, (0, -4.7, 1.20), (0, 0, 1.05), 62, (0, -.4, 1.0)))
    def pose(t): C(t); mar(W, t); k = cai(t, .06, .22); [(nada(q, t, 22, 6, 0), sobr_b(q, (-.6, -.6), (22, -22)), setattr(q['raiz'].location, 'x', s * (.92 - .42 * k)), rosto(q, .0, 0, .36)) for q, s in ((A_, -1), (B_, 1))]; A_['cabeca'].rotation_euler = (0, 0, R(6 * SEN(t * 40))); surge(E_, t, .10, .2, .20)
    return pose


@cena('38', 70.94)
def c38():
    """Boxe com o próprio reflexo."""
    W = fundo_do_mar(plantas=True); g = vazio('esp', (.42, .10, .10), None, (0, 0, -34)); tijolo('emo', (0, .05, .98), (1.10, .06, 1.90), massa('#A9623F'), .05, pai=g); tijolo('evi', (0, .015, .98), (.94, .02, 1.72), massa('#CDEFF8', digital=0, brilho=.9), .01, pai=g, torto=0, cortes=0); T = betta((-.42, -.55, 1.05), 40, e=1.42, palp=.36, boca='triste'); R2 = betta((.40, -.06, 1.05), -30, e=1.05, palp=.36, boca='triste'); LV = []
    for q in (T, R2):
        for s in (1, -1): l = bolha('luv', [((s * .16, -.10, -.05), .075), ((s * .16, -.10, -.05), (s * .10, -.03, -.02), .050, .045)], massa('#E0243C' if q is T else '#D8606F', digital=.1, brilho=.8), .010, 4, q['tronco'], mao=0); LV.append((l, q, s))
    E_ = estrela((.06, -.72, 1.12), .001, '#FFD23C', 9); C = Cam((0, (0, -4.8, 1.25), (0, 0, 1.05), 62, (0, -.4, 1.0)))
    def pose(t):
        C(t); mar(W, t); [(nada(q, t, 16, 5, 0), sobr_b(q, (-.6, -.6), (22, -22))) for q in (T, R2)]
        for l, q, s in LV: p = max(0, SEN(t * 15 + (0 if s == 1 else M.pi))); l.location = (-s * .10 * p, -.20 * p, .03 * p)
        k = max(0, SEN(t * 15)); T['raiz'].location.x = -.42 + .04 * k; E_.scale = (.20 * k + .001,) * 3; esconde(E_, k < .5); rosto(T, 0, 0, pisca(t, (1.6,), .36)); rosto(R2, 0, 0, pisca(t, (1.6,), .36))
    return pose


@cena('39', 73.03)
def c39():
    """O outro volta de táxi: o saquinho no carrinho de feira."""
    quintal(False, roupa=False); g = vazio('car', (0, -.20, .02)); [rolinho('crn', p, .018, inox(), g) for p in ([(-.40, -.22, .30), (.40, -.22, .30), (.40, .22, .30), (-.40, .22, .30), (-.40, -.22, .30)], [(-.44, -.24, .70), (.44, -.24, .70), (.44, .24, .70), (-.44, .24, .70), (-.44, -.24, .70)], [(.42, 0, .30), (.52, 0, 1.0), (.74, 0, 1.06)])]; [rolinho('crn', [(x, y, .30), (x * 1.08, y * 1.08, .70)], .010, inox(), g) for x in (-.40, -.2, 0, .2, .40) for y in (-.22, .22)]; RD = [prato('rod', (x, -.24, .13), .12, .05, massa('#2B2733', digital=0), g, rot=(90, 0, 0), chanfro=.02) for x in (-.28, .28)]; [prato('rdc', (0, 0, .03), .05, .02, massa('#F4B92E', digital=0), r) for r in RD]; s_ = saquinho((-.02, 0, .78), 1.02, g); T = betta((0, 0, -.04), -34, e=.70, cor_='rival', palp=.40, boca='triste', pai=s_); po = poeira([(.6, -.3), (.8, -.2)]); pl = placa('DEVOLUÇÃO', (0, -.27, .50), .115, .66, .17, pai=g); C = Cam((0, (0, -5.0, 1.30), (0, 0, .98), 60, (0, -.3, .9)))
    def pose(t): C(t); g.location = (.34 - .62 * t, -.20, .02 + .03 * abs(SEN(t * 17))); g.rotation_euler = (0, R(2.5 * SEN(t * 17)), 0); [setattr(r, 'rotation_euler', (R(90), R(-t * 500), 0)) for r in RD]; s_.rotation_euler = (0, R(8 * SEN(t * 13)), 0); nada(T, t, 8, 5, 0); rosto(T, .6, -.1, pisca(t, (.8,), .40)); sobr_b(T, (-.3, -.3), (16, -16)); [setattr(q[0], 'location', Vector((g.location.x + .62 + .25 * ((t * 2 + i * .5) % 1), -.35, .10 + .10 * ((t * 2 + i * .5) % 1)))) or setattr(q[0], 'scale', (1.2 * SEN(M.pi * ((t * 2 + i * .5) % 1)) + .001,) * 3) for i, q in enumerate(po)]
    return pose


@cena('40', 74.56)
def c40():
    """A cortina abre: vinte litros."""
    dia(None); tijolo('pal', (0, .2, .20), (2.3, 1.1, .36), massa('#A9623F'), .04); A = aquario((0, .10, .38), 1.60, .64, 1.06, semente=8); T = betta((0, .02, .94), 0, e=1.15, palp=.24, boca='feliz'); oculos_sol(T['cabeca'], -.158, .052, 1.18); L = letreiro('20 LITROS', (0, -.42, 1.76), .26, FONTE, (84, 0, 0))[1]; CT = []
    for s in (1, -1): q = vazio('cort', (s * .02, -.55, 0)); [bolha('ctp', [((s * (.10 + .17 * k), -.02 * (k % 2), 2.4), (s * (.10 + .17 * k), -.02 * (k % 2), .02), .105, .115)], massa(('#D8243B', '#B81C32')[k % 2], digital=.3), .025, 4, q, mao=0) for k in range(6)]; CT.append((q, s))
    C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.10), 62, (0, -.1, 1.0)))
    def pose(t): C(t); k = vai(t, .30, 1.05, 0, 1); [(setattr(q.location, 'x', s * (.02 + 1.10 * k)), setattr(q, 'scale', (1 - .45 * k, 1, 1))) for q, s in CT]; cair(L, t, 1.05, .030); nada(T, t, 5, 9, .016); balanca(A['algas'][0][1], t); balanca(A['algas'][1][1], t + 1); cab(T, 0, 7 * SEN(t * 4), 0); sobr_b(T, (0, .8 * (t > 1.6)), (0, 0))
    return pose


@cena('41', 77.20)
def c41():
    """Água morna: ofurô, 25 graus."""
    W = fundo_do_mar(); T = betta((-.16, -.30, .92), 0, e=1.62, palp=.98, boca='feliz'); to = bolha('tch', [((0, .02, .17), (.150, .135, .050)), ((0, .02, .21), (.10, .10, .05))], massa('#FFFFFF', digital=.5, brilho=.1), .011, 6, T['cabeca'], mao=.010); esconde(T['topete']); pp = [prato('pep', (s * .076, -.170, .052), .058, .014, massa('#7CC75B', digital=0), T['cabeca'], rot=(90, 0, 0), chanfro=.005) for s in (1, -1)]; tm = vazio('trm', (.56, -.60, .62)); rolinho('tma', [(0, 0, 0), (0, 0, 1.05)], .060, massa('#FFFFFF', digital=0, brilho=.9), tm); bola('tmb', (0, 0, -.02), .105, massa('#E0242C', digital=0, brilho=.9), tm); ba = rolinho('tmr', [(0, -.045, 0), (0, -.045, .70)], .030, massa('#E0242C', digital=0, brilho=.8), tm); N_ = letras('25°', (.46, -.60, 1.92), .24, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .02); C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.12), 62, (0, -.4, 1.0)))
    def pose(t): C(t); mar(W, t); nada(T, t, 3, 5, .014); ba.scale = (1, 1, .3 + .7 * vai(t, 0, .45, 0, 1)); surge(N_, t, .16, .22); cab(T, 0, 6 * SEN(t * 3), 0)
    return pose


@cena('42', 78.02)
def c42():
    """O pulo e a tampada: toc."""
    dia((-.62, 2.36)); mesinha(.40, 2.2, .8, 0); A = aquario((0, 0, .40), 1.36, .60, .84, semente=9); T = betta((0, 0, .80), 0, e=.96, palp=.10, boca='o'); tp = tampa_aq(A['raiz'], 1.36, .60, .90); E_ = estrela((.02, -.36, 1.34), .001, '#FFD23C', 9); ES = [estrela((0, 0, 0), .070, '#FFD23C', 5) for _ in range(4)]; C = Cam((0, (0, -4.9, 1.55), (0, 0, 1.12), 60, (0, -.1, 1.0)))
    def pose(t):
        C(t); nada(T, t, 12, 7, 0); q = max(0, SEN(M.pi * min(1, max(0, (t - .10) / .50)))); z = .74 + .95 * q; b = t > .66; u = min(1, max(0, (t - .82) / .13)); w = min(1, max(0, (t - .95) / .4))
        T['raiz'].location.z = z if not b else .74 + .36 * u - .34 * w; tp.location.z = .90 + 1.3 * (1 - vai(t, .52, .72, 0, 1)); tp.location.z += .05 * max(0, 1 - abs(t - .95) / .10); T['raiz'].scale = (.96, .96, .96 * (1 - .28 * max(0, 1 - abs(t - .95) / .12))); k = max(0, 1 - abs(t - .97) / .16); E_.scale = (.30 * k + .001,) * 3; esconde(E_, k < .1)
        rosto(T, 0, .8 if t < .95 else 0, .10 if t < .95 else .40); boca(T, 'feliz' if t < .92 else 'triste'); [(setattr(e, 'location', (CO(t * 6 + i * 1.57) * .26, -.40 + SEN(t * 6 + i * 1.57) * .12, T['raiz'].location.z + .30)), esconde(e, t < 1.05)) for i, e in enumerate(ES)]
    return pose


@cena('43', 79.55)
def c43():
    dia(None); L = apelido('A SUÍTE', 2.04, -.30, .34); g = vazio('cama', (0, .30, .02)); tijolo('cmc', (0, .42, .62), (1.62, .12, 1.10), massa('#7A3E2A', digital=.4), .06, pai=g); tijolo('cmb', (0, -.12, .20), (1.62, 1.0, .34), massa('#7A3E2A', digital=.4), .05, pai=g); bolha('cmm', [((-.62, -.14, .46), (.62, -.14, .46), .18, .18), ((-.60, -.44, .40), (.60, -.44, .40), .16, .16)], massa('#E0243C', digital=.3), .022, 8, g, mao=.012); [bolha('trv', [((s * .40 - .14, .20, .72), (s * .40 + .14, .20, .72), .13, .13)], massa('#FFF6E4', digital=.3), .016, 6, g, mao=.01) for s in (1, -1)]; T = betta((0, -.22, .92), 0, e=1.30, palp=.40, boca='feliz'); RB = massa('#FFFFFF', digital=.5, brilho=.1); bolha('roup', [((0, .04, -.07), (.172, .19, .115))], RB, .012, 6, T['tronco'], mao=.008); [rolinho('rpg', [(s * .10, -.12, .02), (s * .03, -.17, -.07), (0, -.16, -.13)], .026, massa('#F2668B', digital=.3), T['tronco']) for s in (1, -1)]; tz = vazio('taca', (.34, -.52, .92)); prato('tzb', (0, 0, -.12), .055, .015, vidro('#FFFFFF', .4, .7), tz); rolinho('tzh', [(0, 0, -.12), (0, 0, 0)], .010, vidro('#FFFFFF', .5, .7), tz); bolha('tzc', [((0, 0, .06), (.065, .065, .070))], massa('#7CD0EA', digital=0, brilho=.95), .008, 4, tz, mao=0); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.16), 62, (0, -.2, 1.0)))
    def pose(t): C(t); cair(L, t, .52, .030); nada(T, t, 4, 6, .010); mao_b(T, 1, 0, -26, -20); tz.location.z = .96 + .03 * SEN(t * 5); rosto(T, 0, 0, pisca(t, (.9,), .40)); sobr_b(T, (0, 1.0), (0, 0)); cab(T, 0, 5 * SEN(t * 4), 0)
    return pose


# ---------- 81 a 95,3 s: voltou, e a espuma ----------
@cena('44', 81.02)
def c44():
    W = fundo_do_mar(); T = betta((-.12, -.20, .96), 20, e=1.75, palp=.10, boca='o'); r = [racao((0, 0, 0), .050) for _ in range(3)]; C = Cam((0, (0, -4.8, 1.28), (0, 0, 1.08), 62, (0, -.4, 1.0)))
    def pose(t):
        C(t); mar(W, t); nada(T, t, 10, 9); m = False
        for i, o in enumerate(r): u = min(1, max(0, (t - .42 - .30 * i) / .28)); o.location = (.80 - .84 * u + .02 * SEN(t * 6 + i), -.78, 1.36 - .30 * u - .10 * i * (1 - u)); esconde(o, u >= 1); m = m or .45 < u < 1
        boca(T, 'o' if m else 'feliz'); T['raiz'].location.x = -.12 + .10 * m; rosto(T, .6, .3, pisca(t, (1.45,), .10)); sobr_b(T, (.6, .6), (0, 0))
    return pose


@cena('45', 82.60)
def c45():
    """A cor volta de baixo para cima: o doente vira o Galã."""
    W = fundo_do_mar(); A_ = betta((0, -.20, 1.00), 0, e=2.0, cor_='doente', palp=.30, boca='reta'); B_ = betta((0, -.20, 1.00), 0, e=2.0, palp=.16, boca='feliz'); an = rolinho('anel', [(CO(a) * .62, SEN(a) * .40 - .2, 0) for a in [k * M.tau / 32 for k in range(32)]], .030, emissao('#FFF2A8', 1.2), fechado=True); BR_ = [brilhinho((x, -.75, z), .1) for x, z in ((-.62, 1.55), (.60, 1.35), (-.52, .62), (.55, .66))]; C = Cam((0, (0, -4.8, 1.28), (0, 0, 1.08), 62, (0, -.4, 1.0)))
    def pose(t): C(t); mar(W, t); b = t >= .34; [nada(q, t, 7, 8) for q in (A_, B_)]; esconde(A_['raiz'], b); esconde(B_['raiz'], not b); an.location.z = .45 + 1.5 * min(1, t / .55); esconde(an, t > .56); k = cai(t, .34, .3); B_['raiz'].scale = (2.0 * (.9 + .1 * k),) * 3; cintila(BR_, t + .2, 2.2, .18 * b + .001); rosto(B_, 0, 0, .16)
    return pose


@cena('46', 83.53)
def c46():
    """Passarela: holofote e flashes."""
    W = fundo_do_mar(cor_='#3B2C8C', pedras=False, plantas=False, bolhas_=False); tijolo('pass', (0, -.8, .03), (1.0, 3.6, .08), massa('#F2668B', digital=.2, brilho=.7), .02, torto=0, cortes=0); [bola('lmp', (s * .56, -2.2 + .42 * k, .09), .045, emissao('#FFE27A', 1.3), seg=14) for s in (1, -1) for k in range(8)]; T = betta((0, -.25, 1.02), 0, e=2.05, palp=.34, boca='feliz'); fl = area((0, -3.2, 1.6), (0, 0, 1), 1.4, 0, '#ffffff'); ES = [brilhinho((x, -.2, z), .1) for x, z in ((-.80, 1.75), (.82, 1.60), (-.74, .72), (.80, .58), (.40, 2.05))]; C = Cam((0, (0, -4.9, 1.25), (0, 0, 1.08), 62, (0, -.4, 1.0)))
    def pose(t): C(t); nada(T, t, 5, 10, .02); fl.data.energy = 130 * max(max(0, 1 - abs(t - a) * 12) for a in (.18, .55, .90)); cintila(ES, t, 2.6, .20); cab(T, 0, 9 * SEN(t * 4.5), 0); rosto(T, 0, 0, (.98 if .55 < t < .80 else .30, .30)); sobr_b(T, (0, 1.4), (0, 0)); T['topete'].rotation_euler = (0, R(7 * SEN(t * 9)), 0); mao_b(T, 1, 0, -40, 0)
    return pose


def _tanque_vivo(z=.50, L=1.50, H=1.00, e=1.0, esp=None, y=0):
    A = aquario((0, y, z), L, .62, H, semente=8); E_, B = espuma((-L * .20, y - .06, z + H * .845), .34, .20, .11, 52); return A, E_, B


@cena('47', 84.76)
def c47():
    dia((0, 2.16)); mesinha(.40, 2.3, .9, 0); A, E_, B = _tanque_vivo(.40, 1.56, 1.06); E_.location.x = 0; E_.scale = (1.55, 1.2, 1.5); T = betta((.32, 0, .82), -26, e=.95, palp=.30, boca='reta'); so_ = vazio('sol', (0, 1.42, 2.1)); bola('sold', (0, 0, 0), (.15, .03, .15), emissao('#FFD23C', 1.0), so_); [tijolo('solr', (SEN(a) * .22, 0, CO(a) * .22), (.03, .02, .09), emissao('#FFB52E', 1.0), .008, (0, math.degrees(a), 0), so_, torto=0, cortes=0) for a in [k * M.tau / 10 for k in range(10)]]; itr = letras('?!', (.10, -.50, 1.86), .44, massa('#E0242C', digital=0), FONTE, (86, 0, 0), .03); C = Cam((0, (0, -5.0, 1.55), (0, 0, 1.22), 60, (0, -.1, 1.1)), (1.72, (0, -3.3, 1.95), (0, 0, 1.36), 56, (0, -.2, 1.3)))
    def pose(t): C(t); so_.location.z = 1.86 + .42 * vai(t, 0, 1.0, 0, 1); so_.rotation_euler = (0, t * 1.5, 0); n = min(1, .15 + max(0, t - .1) / 2.3); [esconde(o, i / len(B) > n) for i, o in enumerate(B)]; nada(T, t, 5, 8, .01); rosto(T, -.6 if t < 2.4 else .7, .6 if t < 2.4 else 0, pisca(t, (1.2, 2.6), .30)); balanca(A['algas'][0][1], t); balanca(A['algas'][1][1], t + 1); surge(itr, t, 2.35, .24)
    return pose


@cena('48', 88.15)
def c48():
    """Os três suspeitos na mureta e a vó de lanterna."""
    dia(None, cor_='#CFD8E8'); [tijolo('lin', (0, 1.485, z), (4.4, .01, .018), massa('#7C8797', digital=0), .003, torto=0, cortes=0) for z in (1.0, 1.25, 1.5, 1.75, 2.0)]; J = juninho((-.58, .30, .02), 6, (.2, 0), (0, 0, 0), {s: [(s * .32, -.18, .88), (s * .26, -.36, .94), (s * .16, -.46, 1.00)] for s in (1, -1)}, 'triste', .04); B_ = caramelo((.04, .10, .02), 0, palp=(.40, .40)); G_ = gato((.62, .20, .02), -8, palp=.40); [placa(n, c, .125, .36, .17, '#2B2733', '#FFFFFF') for n, c in (('01', (-.58, -.30, .76)), ('02', (.04, -.52, .40)), ('03', (.62, -.42, .40)))]; fl = area((0, -3.2, 1.6), (0, 0, 1), 1.4, 0, '#ffffff'); C = Cam((0, (0, -5.0, 1.30), (0, 0, 1.02), 58, (0, 0, .9)))
    def pose(t): C(t); fl.data.energy = 130 * max(max(0, 1 - abs(t - a) * 12) for a in (.24, 1.06)); rosto(J, .8 * SEN(t * 7), 0, .04); rosto(B_, -.7 if t > .7 else 0, 0, pisca(t, (.6,), .40)); rosto(G_, -.8 if t > .9 else 0, 0, pisca(t, (1.2,), .40)); cab(B_, 0, 0, -20 * (t > .7)); cab(J, 0, 5 * SEN(t * 10), 0)
    return pose


@cena('49', 89.83)
def c49():
    W = fundo_do_mar(plantas=True); T = betta((0, -.25, 1.00), 0, e=2.2, palp=.30, boca='reta'); hl = rolinho('aur', [(CO(a) * .13, SI(a) * .095, 0) for a in [k * M.tau / 20 for k in range(20)]], .014, emissao('#FFD84A', 1.1), T['cabeca'], fechado=True, loc=(0, 0, .34), rot=(-12, 0, 0)); C = Cam((0, (0, -4.6, 1.25), (0, 0, 1.08), 62, (0, -.5, 1.0)))
    def pose(t): C(t); mar(W, t); nada(T, t, 5, 7, .01); k = cai(t, .05, .24); [mao_b(T, s, 0, -s * 62 * k, 0) for s in (1, -1)]; sobr_b(T, (1.3 * k, 1.3 * k), (-8 * k, 8 * k)); rosto(T, .7 if t < .4 else -.7, .3, .30); cab(T, 0, 9 * k, 0); hl.location.z = .34 + .3 * (1 - k)
    return pose


@cena('50', 90.56)
def c50():
    dia((-.62, 2.34)); mesinha(.50, .9, .8, .10); [setattr(o.location, 'x', o.location.x + .58) for o in bpy.data.objects if o.name.startswith('mes')]; A = aquario((.60, .10, .50), .84, .56, .84, semente=8); E_, B = espuma((.52, .02, 1.215), .24, .16, .09, 34); T = betta((.62, .10, .88), -30, e=.62, palp=.10, boca='o'); J = juninho((-.9, -.40, .02), 58, (.3, 0), (4, 0, 0), {1: [(.30, -.24, .98), (.26, -.46, 1.10), (.16, -.60, 1.20)], -1: [(-.34, .06, .92), (-.38, .16, .80), (-.34, .10, .68)]}, 'feliz', .08); ES = esponja((.10, -.66, 1.28), .95, (0, 0, 20), J['raiz']); po = poeira([(-.8, -.3), (-.6, -.4)]); C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.06), 60, (0, -.3, 1.0)))
    def pose(t): C(t); x = -1.10 + .42 * t; J['raiz'].location = (x, -.42, .02 + .06 * abs(SEN(t * 20))); andar_j(J, t, 1, 20, 40); ES.rotation_euler = (0, R(14 * SEN(t * 20)), R(20)); nada(T, t, 14, 8, .01); rosto(T, -.8, 0, .06); [mao_b(T, s, 0, -s * (60 + 30 * SEN(t * 24)), 0) for s in (1, -1)]; [(setattr(q[0], 'location', Vector((x - .28 - .3 * ((t * 2 + i * .5) % 1), -.45, .08 + .12 * ((t * 2 + i * .5) % 1)))), setattr(q[0], 'scale', (1.3 * SEN(M.pi * ((t * 2 + i * .5) % 1)) + .001,) * 3)) for i, q in enumerate(po)]
    return pose


def andar_j(J, t, on=1, v=15, a=24): [setattr(q, 'rotation_euler', (R(a * SEN(t * v + (0 if s == 1 else M.pi)) * on), 0, 0)) for s, q in J['pernas'].items()]


@cena('51', 92.33)
def c51():
    """A vó cresce na tela e grita; a esponja voa da mão dele."""
    dia(None); br = raios_luz(1.2, 1.15, 16, 2.0, '#FFB3A0'); v = vo((0, -.10, -1.10), 0, (0, 0), (0, 0, 0), {s: [(s * .38, -.14, .92), (s * .44, -.32, 1.06), (s * .40, -.44, 1.20)] for s in (1, -1)}, 'torta'); v['raiz'].scale = (1.72,) * 3; bc = bolha('grito', [((0, -.150, -.105), (.050, .030, .055))], massa('#5A1420', digital=0), .006, 4, v['cabeca'], mao=0); ES = esponja((.6, -1.0, .6), 1.1); L = apelido('NÃO|ENCOSTA!', 1.98, -.62, .235); C = Cam((0, (0, -4.9, 1.30), (0, 0, 1.15), 62, (0, -.5, 1.1)))
    def pose(t): C(t); k = cai(t, .10, .32); v['raiz'].location.z = -1.10 - .9 * (1 - k); gira_raios(br, t, 0, 1.2, 1.15, 2.0, k, .8); g = t > .72; s = SEN(t * 42) * g; cab(v, -4 + 2 * s, 3 * s, 0); rosto(v, 0, -.1, .10 if g else .36); bc.scale = (1, 1, 1 + .25 * s) if g else (.001,) * 3; esconde(bc, not g); [setattr(o, 'hide_render', g) for o in v['cabeca'].children_recursive if o.name.startswith('bocav')]; u = max(0, t - .74); ES.location = (.46 + .55 * u, -1.0, .55 + 2.2 * u - 2.6 * u * u); ES.rotation_euler = (u * 7, u * 9, 0); cair(L, t, .76, .018, .5); [v['bracos'][s_].__setattr__('rotation_euler', (0, R(s_ * 5 * s), 0)) for s_ in (1, -1)]
    return pose


@cena('52', 94.28)
def c52():
    """O ninho de perto, com luz de presépio."""
    W = fundo_do_mar(plantas=False, pedras=False); br = raios_luz(1.3, 1.1, 14, 1.9, '#FFF2B0'); E_, B = espuma((0, -.30, .82), .62, .34, .34, 90, e=1.15); T = betta((0, .10, .50), 0, e=1.25, palp=.20, boca='feliz', mira=(0, .8)); C = Cam((0, (0, -4.6, 1.45), (0, 0, 1.00), 62, (0, -.4, .9)))
    def pose(t): C(t); mar(W, t); gira_raios(br, t, 0, 1.3, 1.1, 1.9, cai(t, .02, .3), .5); E_.location.z = .84 + .02 * SEN(t * 4); nada(T, t, 5, 8, .01); rosto(T, 0, .8, pisca(t, (.6,), .20))
    return pose


@cena('53', 95.33)
def c53():
    W = fundo_do_mar(); T = betta((-.30, -.25, .78), 22, e=1.70, palp=.24, boca='o'); E_, B = espuma((.34, -.30, 1.86), .52, .30, .14, 60); lamina('sup', (0, -.2, 1.86), (3.4, 1.6, .012), vidro('#E8FAFF', .22, .80)); BL = [bola('nb', (0, 0, 0), .060, massa('#FFFFFF', digital=0, brilho=.9), seg=18) for _ in range(5)]; C = Cam((0, (0, -4.8, 1.32), (0, 0, 1.16), 62, (0, -.4, 1.1)))
    def pose(t):
        C(t); mar(W, t); nada(T, t, 6, 8, .012); n = .25 + .75 * min(1, t / 1.8); [esconde(o, i / len(B) > n) for i, o in enumerate(B)]; p = max(0, SEN(t * 13)); cab(T, -16, 0, 8); T['bocas']['o'].scale = (1 + .5 * p,) * 3
        for i, o in enumerate(BL): u = t * 1.9 - .72 * i + .4; o.location = (-.06 + .40 * min(1, max(0, u)), -.66 + .2 * min(1, max(0, u)), .74 + 1.08 * min(1, max(0, u))); o.scale = (.060 * max(.02, min(1, .3 + u)),) * 3; esconde(o, not 0 < u < 1)
        rosto(T, .4, .9, .24)
    return pose


@cena('54', 97.22)
def c54():
    """Berçário: berço feito de bolha, com móbile de peixinho."""
    W = fundo_do_mar(cor_='#FAD0DC'); g = vazio('berco', (.16, -.20, .30)); MD = massa('#FFFFFF', digital=.2); [tijolo('bec', (x, 0, .32), (.08, .52, .74), MD, .02, pai=g) for x in (-.62, .62)]; [rolinho('beg', [(x, -.24, .10), (x, -.24, .58)], .020, MD, g) for x in [-.5 + .125 * k for k in range(9)]]; [rolinho('beh', [(-.62, -.24, z), (.62, -.24, z)], .030, MD, g) for z in (.10, .60)]; E_, B = espuma((0, 0, .36), .52, .22, .28, 80, g); [rolinho('bep', [(x, -.24, -.28), (x, -.24, .0)], .035, MD, g) for x in (-.62, .62)]; mb = vazio('mob', (0, -.20, 2.05)); rolinho('mbc', [(0, 0, .5), (0, 0, 0)], .010, massa('#C98544', digital=0), mb); [rolinho('mbv', p, .014, massa('#C98544', digital=0), mb) for p in ([(-.44, 0, 0), (.44, 0, 0)], [(0, -.30, 0), (0, .30, 0)])]; MP = []
    for k, (x, y, c) in enumerate(((-.44, 0, 'gala'), (.44, 0, 'rival'), (0, -.30, 'doente'))): q = vazio('mbp', (x, y, 0), mb); rolinho('mbf', [(0, 0, 0), (0, 0, -.22)], .006, massa('#FFFFFF', digital=0), q); bolha('mpx', [((0, 0, -.28), (.085, .05, .06)), ((.07, 0, -.28), (.14, 0, -.25), .02, .045), ((.07, 0, -.28), (.14, 0, -.32), .02, .04)], massa(('#2C56D8', '#F4A91E', '#E8506A')[k], digital=0, brilho=.7), .009, 4, q, mao=0); bola('mpo', (-.045, -.045, -.265), .014, massa('#120A08', digital=0, brilho=.9), q, seg=12); MP.append(q)
    T = betta((-.38, -.70, .66), 26, e=1.0, palp=.24, boca='feliz'); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.14), 60, (0, -.4, .9)))
    def pose(t): C(t); mar(W, t); mb.rotation_euler = (0, 0, t * 1.3); [setattr(q, 'rotation_euler', (0, R(8 * SEN(t * 5 + i)), -t * 1.3)) for i, q in enumerate(MP)]; nada(T, t, 5, 8, .012); rosto(T, .5, .5, pisca(t, (.7,), .24)); g.rotation_euler = (0, R(2 * SEN(t * 4)), 0)
    return pose


@cena('55', 98.44)
def c55():
    """Porta-retrato vazio no ninho."""
    W = fundo_do_mar(); g = vazio('ret', (.34, -.30, 1.05), None, (0, 0, -8)); tijolo('rtm', (0, .03, 0), (.74, .06, .92), massa('#F4B92E', digital=.3, brilho=.6), .04, pai=g); tijolo('rti', (0, -.004, 0), (.58, .02, .76), massa('#CDEFF8', digital=0), .01, pai=g, torto=0, cortes=0); sl = vazio('sil', (0, -.03, 0), g); o = bolha('slb', [((0, 0, 0), (.150, .02, .135)), *[((SI(R(a)) * .10, 0, CO(R(a)) * .10), (SI(R(a)) * .27, 0, CO(R(a)) * .29), .035, .050) for a in (-120, -80, -40, 0, 40, 80, 120)]], massa('#5A8FB0', digital=0), .012, 4, sl, mao=0); itr = letras('?', (0, -.055, -.01), .26, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .01, g); co = [coracao((0, 0, 0), .001) for _ in range(2)]; T = betta((-.44, -.20, .96), 24, e=1.35, palp=.42, boca='reta'); C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.06), 62, (0, -.3, 1.0)))
    def pose(t): C(t); mar(W, t); nada(T, t, 4, 7, .012); rosto(T, .8 if t < .9 else 0, 0, pisca(t, (.85,), .42)); sobr_b(T, (.9 * (t > .9), .9 * (t > .9)), (0, 0)); itr.scale = (1 + .10 * SEN(t * 8),) * 3; cab(T, 0, 6 * (t > .9), 0)
    return pose


@cena('56', 99.95)
def c56():
    W = fundo_do_mar(cor_='#FAD0DC'); L = apelido('SOLTEIRO|PREPARADO', 2.04, -.30, .248); T = betta((-.05, -.20, .90), 0, e=1.72, palp=.26, boca='feliz'); pn = [rolinho('can', [(s * .115, -.10, .06), (s * .085, -.185, -.02), (s * .050, -.205, -.09)], .020, massa('#F4B92E', digital=0), T['tronco']) for s in (1, -1)]; bolha('cab', [((0, -.205, -.110), (.085, .040, .060))], massa('#F4B92E', digital=.2), .009, 5, T['tronco'], mao=0); bb = bolha('bbh', [((0, -.225, -.055), (.050, .040, .042))], massa('#FFFFFF', digital=0, brilho=.9), .008, 4, T['tronco'], mao=0); mm = vazio('mam', (.56, -.45, .70), None, (0, 16, 0), 1.2); prato('mmc', (0, 0, .12), .085, .24, massa('#FFFFFF', digital=0, brilho=.8), mm, chanfro=.02); prato('mmt', (0, 0, .26), .090, .05, massa('#2D7FC1', digital=0), mm, chanfro=.012); bolha('mmb', [((0, 0, .29), (0, 0, .36), .045, .022)], massa('#F2B98A', digital=0), .008, 3, mm, mao=0); [tijolo('mmr', (.04, -.083, .06 + .05 * k), (.05, .01, .008), massa('#2D7FC1', digital=0), .002, pai=mm, torto=0, cortes=0) for k in range(3)]; bs = vazio('bols', (-.66, -.40, .02), esc=1.1); tijolo('bsc', (0, 0, .19), (.44, .22, .34), massa('#12A5A0', digital=.4), .05, pai=bs); rolinho('bsa', [(-.13, 0, .34), (-.10, 0, .50), (.10, 0, .50), (.13, 0, .34)], .022, massa('#0C7A76', digital=0), bs); coracao((0, -.125, .19), .10).parent = bs; C = Cam((0, (0, -4.9, 1.35), (0, 0, 1.12), 62, (0, -.4, .9)))
    def pose(t): C(t); mar(W, t); cair(L, t, .42, .022); nada(T, t, 5, 9, .012); mm.location.z = .70 + .03 * SEN(t * 5); mao_b(T, 1, 0, -14, -20); cab(T, 0, 5 * SEN(t * 5), 0); rosto(T, 0, 0, (.26, .26) if not 1.2 < t < 1.42 else (.98, .26)); sobr_b(T, (0, 1.2 * (t > 1.2)), (0, 0))
    return pose


# ---------- 101,9 s ao fim ----------
@cena('57', 101.93)
def c57():
    """Casa brilhando: vazia, fria, e o Galã no meio."""
    W = fundo_do_mar(limpo=True, bolhas_=False); T = betta((0, .10, .42), 0, e=1.05, cor_='doente', palp=.52, boca='triste'); fecha_cauda(T, .8); BR_ = [brilhinho((x, -.9, z), .1) for x, z in ((-.70, 1.75), (.62, 1.95), (.74, 1.05), (-.60, .85), (.10, 1.55), (-.24, 2.12))]; xx = xis((0, -.75, 1.62), .80); C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.12), 58, (0, 0, .8)))
    def pose(t): C(t); cintila(BR_, t, 2.0, .20); fraco(T, t); rosto(T, 0, .5 if t < .8 else 0, .52); surge(xx, t, 1.02, .22, .80)
    return pose


@cena('58', 103.62)
def c58():
    """Casa viva: planta, castelo, caramujo, faxineiras e o ninho."""
    W = fundo_do_mar(cast=True); T = betta((.16, -.20, 1.05), -10, e=1.50, palp=.14, boca='feliz'); F = [faxineira((x, y, .02), 1.10, v, lenco=c) for x, y, v, c in ((-.70, -.60, 20, '#E0243C'), (.72, -.55, -20, '#2D7FC1'), (-.28, -.85, 8, '#F28A1C'))]; E_, B = espuma((-.10, -.10, 2.02), .60, .30, .13, 60); cr = caramujo((.34, -.95, .02), .9); C = Cam((0, (0, -5.0, 1.30), (0, 0, 1.06), 60, (0, -.4, .9)))
    def pose(t): C(t); mar(W, t); nada(T, t, 5, 10, .02); T['raiz'].location.x = .16 + .08 * SEN(t * 3); rosto(T, 0, .2, pisca(t, (.6,), .14)); [(aceno_f(f, t + i * .4, 15, 24, 1 if i != 1 else -1, 74), setattr(f['raiz'].location, 'z', .02 + .06 * max(0, SEN(t * 9 + i * 2)))) for i, f in enumerate(F)]; cr.location.x = .34 + .05 * t
    return pose


def caramujo(loc, e=1.0):
    g = vazio('crm', loc, esc=e); bolha('cmc', [((-.14, 0, .035), (.13, 0, .035), .045, .038), ((-.13, 0, .05), (-.16, 0, .15), .034, .030)], massa('#E9C08A', digital=.2), .009, 5, g, mao=0); rolinho('cmr', [(.03 + CO(a) * (.022 + .0125 * a), -.01, .155 + SI(a) * (.022 + .0125 * a)) for a in [k * .42 for k in range(20)]], .042, massa('#C8543A', digital=.2, brilho=.6), g); [(rolinho('cma', [(-.16 + s * .012, s * .02, .16), (-.18 + s * .02, s * .03, .23)], .008, massa('#E9C08A', digital=0), g), bola('cmo', (-.18 + s * .02, s * .03 - .004, .24), .018, liso('#1A1010', .1), g, seg=12)) for s in (1, -1)]; return g


@cena('59', 104.87)
def c59():
    """Quem cuida: a vó e o Juninho atrás do aquário; depois o Galã faz um coração de bolha."""
    dia((-.62, 2.36)); mesinha(.44, 2.3, .8, -.05); A, E_, B = _tanque_vivo(.44, 1.30, .72, y=-.10); T = betta((.18, -.10, .78), 0, e=.70, palp=.14, boca='feliz'); v = vo((-.36, .60, .24), 6, (.2, -.5), (8, 0, 0), {s: [(s * .34, -.16, .80), (s * .28, -.34, .86), (s * .16, -.42, .92)] for s in (1, -1)}, 'feliz'); J = juninho((.40, .62, .02), -8, (-.2, -.5), (8, 0, 0), {s: [(s * .34, -.14, .98), (s * .34, -.30, 1.08), (s * .28, -.36, 1.14)] for s in (1, -1)}, 'feliz', .16); HE = [bola('hb', (0, 0, 0), .045, massa('#FFFFFF' if i % 2 else '#FFC2CE', digital=0, brilho=.9), seg=14) for i in range(18)]; C = Cam((0, (0, -5.0, 1.50), (0, 0, 1.14), 60, (0, -.1, 1.0)), (1.62, (.16, -3.1, 1.10), (.16, 0, .98), 62, (.16, -.4, .9)))
    def pose(t):
        C(t); nada(T, t, 6, 9, .01); b = t > 1.62; rosto(T, 0, .1, pisca(t, (.8, 2.4), .14)); cab(v, 8, 5 * SEN(t * 4), 0); cab(J, 8, -5 * SEN(t * 4), 0); rosto(v, .2 * (not b), -.5 * (not b), pisca(t, (1.0,), .36)); rosto(J, -.2 * (not b), -.5 * (not b), .16)
        for i, o in enumerate(HE): a = i / 18 * M.tau; hx, hz = 16 * SEN(a) ** 3 / 17, (13 * CO(a) - 5 * CO(2 * a) - 2 * CO(3 * a) - CO(4 * a)) / 17; q = cai(t, 1.75 + .035 * i, .22); o.location = (.18 + .30 * hx, -.48, 1.16 + .27 * hz + .01 * SEN(t * 5)); o.scale = (max(.001, q),) * 3; esconde(o, q <= 0)
    return pose


@cena('60', 108.26)
def c60():
    W = fundo_do_mar(); T = betta((0, -.10, .84), 0, e=1.60, palp=.12, boca='feliz'); b = botao_insc((0, -.42, 1.72), 1.0); cu = [bolhinha((0, 0, 0), .05) for _ in range(5)]; C = Cam((0, (0, -4.9, 1.30), (0, 0, 1.12), 62, (0, -.3, 1.0))); bb = b[0] if isinstance(b, (tuple, list)) else b
    def pose(t): C(t); mar(W, t); nada(T, t, 6, 9, .014); k = cai(t, .10, .3); a = max(0, 1 - abs(t - .82) / .12); bb.location.z = 1.72 + .5 * (1 - k); bb.scale = (max(.001, k * (1 - .10 * a)),) * 3; [mao_b(T, s, 0, -s * (96 + 6 * SEN(t * 14)), 0) for s in (1, -1)]; rosto(T, 0, .8 if t < .9 else 0, .12); [(setattr(o, 'location', ((-.5 + .25 * i), -.60, 1.45 + .8 * max(0, t - .82) * (1 + .3 * (i % 2)))), esconde(o, t < .82)) for i, o in enumerate(cu)]
    return pose


@cena('61', 109.62)
def c61():
    """A esponja brilhando como tesouro na prateleira; a mão do Juninho entra."""
    dia(None); br = raios_luz(1.30, 1.10, 14, 1.9, '#FFE27A'); prato('ped', (0, -.20, .40), .34, .78, massa('#FFF6E4', digital=.3), r2=.28, chanfro=.03); ES = esponja((0, -.24, .96), 1.7, n=22); J = juninho((-.86, .20, .02), 34, (.6, -.2), (0, 0, 0), {1: [(.30, -.20, 1.04), (.30, -.40, 1.10), (.26, -.56, 1.12)], -1: CINT[-1]}, 'feliz', .14); BR_ = [brilhinho((x, -.6, z), .1) for x, z in ((.34, 1.22), (-.30, .78), (.42, .82))]; C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.12), 62, (0, -.3, 1.0)))
    def pose(t): C(t); gira_raios(br, t, 0, 1.30, 1.10, 1.9, cai(t, .02, .3), .6); k = vai(t, .30, .85, 0, 1); J['raiz'].location.x = -1.25 + .55 * k; cab(J, 0, 0, 4 * SEN(t * 6)); rosto(J, .5, -.3 if t < 1.05 else 0, .14 if t < 1.05 else (.05)); u = vai(t, 1.0, 1.25, 0, 1); ES.location = (0 - .22 * u, -.24 - .10 * u, .96 + .34 * u); ES.rotation_euler = (0, R(-14 * u + 4 * SEN(t * 8)), 0); cintila(BR_, t, 2.0, .14)
    return pose


@cena('62', 111.30)
def c62(): return _lava(FIM - 111.30)
