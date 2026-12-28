"""bv008 "O relatório do gato" — uma função por cena, no tempo exato da fala (projetos/bv008_gato_relatorio/palavras.json).
@cena(nome, começo no vídeo). A duração é até o começo da próxima. Mesmo jeito do beija.py."""
from lagartixa import *
from pecas_relatorio import *
from pecas_beija import _some, brilhinho, cintila, coracao_b, bate_b, beija
from gato_agua import linguinha, telefone, raios_luz, gira_raios, touca, patinho, tique, pinga
from coelho import so, voa, treme, pantufa, lacinho, estrela, celular, prancheta, botao_insc
from galinha import mesona
from beija import surge, mato, voando, UP, SEG, CINT, notas
from caramelo import coracao, zzz, sobe_z

CENAS, FIM, INTEIRAS = [], 112.0, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c):
    import bpy
    pose = next(x[2] for x in CENAS if x[0] == c)(); bpy.context.scene.cycles.transparent_max_bounces = 24
    return pose


# ---------- jeitos ----------
ROXO, AZ = '#7A5BD0', '#2D5FA8'
def dia(jan=(-.62, 2.32), noite=False, lum=None, **k): return sala(jan, lum, noite, **k)
def G(loc, vira=0, e=1.2, **k): T = gato(loc, vira, **k); T['raiz'].scale = (e,) * 3; return T
def lento(t, a, normal, d=1.0):
    """Piscada bem devagar: fecha, segura, abre."""
    u = (t - a) / d
    if u <= 0 or u >= 1: return normal
    k = min(1, u / .38) if u < .55 else max(0, 1 - (u - .55) / .45); k = k * k * (3 - 2 * k); return normal + (1 - normal) * k
def amassa_pao(gt, t, v=7, a=.030):
    """As duas patas da frente alternando."""
    for o in gt['raiz'].children:
        if o.name.startswith('gtperna') or o.name.startswith('pinta'):
            if 'x0' not in o: o['x0'] = 1 if (sum((Vector(c) for c in o.bound_box), Vector()) / 8).x > 0 else -1
            o.location.z = a * max(0, SEN(t * v + (0 if o['x0'] > 0 else M.pi)))
def pagina(titulo, z=1.24, e=1.06): return folhao(titulo, (0, .1, z), e)
def legenda_p(F, txt, z=-.70, tam=.150, hexa='#E0243C'): return letras(txt, (0, -.022, z), tam, massa(hexa, digital=0), FONTE, (90, 0, 0), .012, F)
def desenha(g, t, a, b):
    """O desenho aparece risco por risco."""
    L = [o for o in g.children_recursive if o.type in ('MESH', 'CURVE')]; n = max(0, min(1, (t - a) / (b - a))) * len(L)
    for i, o in enumerate(L): o.hide_render = i >= n
def quepe_g(T):
    """Quepe de segurança no gato."""
    from pecas_lagartixa import quepe
    q = quepe(T['cabeca'], (0, .012, .118)); q = q if hasattr(q, 'scale') else q[0]; q.scale = (1.5,) * 3; return q
def orelhinhas(T, z=.185, big=True, preto=True):
    """Tiara de orelha de gato (e bigode) na vó."""
    h = T['cabeca']; P_ = massa('#2A1B18', brilho=.5); [(bolha('tio', [((s * .125, .0, z), (s * .165, .0, z + .165), .062, .012)], P_, .009, 4, h, mao=.003), bolha('tir', [((s * .127, -.042, z + .022), (s * .160, -.026, z + .115), .038, .008)], massa('#EDA99E', digital=0), .007, 3, h, mao=0)) for s in (1, -1)]
    if big: [rolinho('tbg', [(s * .10, -.205, -.052 + d), (s * .19, -.200, -.050 + d * 1.8), (s * .275, -.165, -.050 + d * 3)], .0055, massa('#2B2733', digital=0), h) for s in (1, -1) for d in (-.018, .010)]; bola('tnz', (0, -.285, -.040), (.024, .014, .018), P_, h, seg=14)


# ---------- 0 a 5 s: o gato que anota ----------
def _mesa01():
    """O escritório do Petisco: quadro de investigação, mesa, caderninho. Ele anota e encara você. A mesma cena abre e fecha o vídeo."""
    dia(None); quadro_det((0, 1.40, 2.00), 1.0); mesona(-.32, .62, 2.2, '#C98544'); luminaria((-.62, -.30, .64), 1.15, 0); gt = G((0, .02, .62), 0, 1.42, palp=.40); chapeu(gt['cabeca'], .128, 1.10, '#8A5A3C', '#2A1B18'); cd = caderno((-.02, -.46, .905), (-10, 0, 0), .95); [bola('bpa', (x, -.62 + y, .66), .05, massa('#FFFBEF', digital=.6), seg=16) for x, y in ((.56, .06), (.70, .16), (.44, -.02))]
    W = vazio('mescreve', (.20, -.40, 1.215)); m = massa('#FBF3E6'); rolinho('meb', [(-.02, .02, -.01), (.04, .16, -.06), (-.02, .34, -.14)], .052, m, W, raios=[.95, 1.1, 1.2]); bolha('mem', [((0, 0, 0), (.070, .064, .062))], m, .009, 5, W, mao=0); [rolinho('med', [(k, -.062, .028), (k, -.068, .002)], .006, massa('#6B4A3C', digital=0), W) for k in (-.022, .022)]; lapis((-.050, -.020, -.120), (0, 26, 0), .78, W); C = Cam((0, (0, -4.8, 1.55), (0, 0, 1.42), 62, (0, -.2, 1.3)), (.62, (0, -3.55, 1.50), (0, 0, 1.36), 66, (0, -.2, 1.3)))
    def pose(t):
        C(t if t < 1.95 else 0); s = t < .60 or t > 1.50; W.location = (.20 + (.022 * SEN(t * 26) if s else 0), -.40, 1.215 + (.010 * SEN(t * 39) if s else 0)); k = vai(t, .60, .68, 0, 1); cab(gt, 20 - 16 * k, 0, 10 - 10 * k + (3 * SEN(t * 7) if t > 1.5 else 0)); rosto(gt, .35 * (1 - k), -.9 * (1 - k), .46 if t < .60 else (.52 if t < 1.0 else .34)); rabo_g(gt, t); orelhas_g(gt, .25 * k)
    return pose
@cena('01', 0)
def c01(): return _mesa01()


@cena('02', 2.13)
def c02():
    """O do Petisco: no sofá, assobiando, cara de quem não fez nada."""
    dia((-.60, 2.30)); sofa((0, .42, .02), 1.12, larg=1.55); gt = G((-.10, .30, .56), 0, 1.42, palp=.40); N_ = notas(3); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.12), 64, (0, .1, 1.1)))
    def pose(t):
        C(t); cab(gt, -8, 0, 10 * SEN(t * 5)); rosto(gt, .9 if t < .5 else -.9, .55, .40); rabo_g(gt, t, 8, 10)
        for i, o in enumerate(N_): u = (t * 1.1 + i / 3) % 1; o.location = (.22 + .42 * u, -.10, 1.32 + .55 * u + .04 * SEN(u * 9)); s = .9 * SEN(u * M.pi); o.scale = (max(.001, s),) * 3
    return pose


@cena('03', 3.05)
def c03():
    """O Juninho levanta o sofá inteiro: o gato continua sentado lá em cima, e embaixo tem de tudo."""
    dia(None); J = juninho((0, .20, .02), 0, (0, -.6), (0, 0, 0), {1: [(.36, -.02, .98), (.40, -.03, 1.26), (.38, -.03, 1.52)], -1: [(-.36, -.02, .98), (-.40, -.03, 1.26), (-.38, -.03, 1.52)]}, 'feliz', .10); s_ = sofa((0, .10, 1.52), .92, larg=1.60, alm=False); gt = G((-.04, .0, .44), 0, 1.02, palp=.46); gt['raiz'].parent = s_; cd = caderno((-.02, -.55, .31), (-12, 0, 6), 1.02); pao_frances((.52, -.45, .02), 1.2, (0, 0, 24)); prato('dsc', (-.58, -.45, .10), .10, .20, massa('#F2668B'), rot=(70, 0, 20), chanfro=.03); bola('bolinha', (.60, -.05, .12), .10, massa('#12A5A0')); pantufa(None, (-.56, -.05, .02), 1.5, vira=30); BR_ = [brilhinho((x, -.8, z), .1) for x, z in ((-.30, .66), (.30, .56), (.28, .16))]; C = Cam((0, (0, -5.6, 1.45), (0, 0, 1.30), 57, (0, -.2, 1.2)), (1.22, (0, -3.6, .75), (0, 0, .42), 62, (0, -.55, .35)))
    def pose(t):
        C(t); k = cai(t, 0, .30); f = SEN(t * 22) * .010; s_.location = (f, .10, 1.52 - .26 * (1 - k)); s_.rotation_euler = (0, R(2.5 * SEN(t * 6)), 0); cab(J, 8 + 8 * vai(t, .4, .6, 0, 1), 0, 0); rosto(J, 0, -.7, .06); cab(gt, 14, 0, 0); rosto(gt, 0, -.6, pisca(t, (.6,), .46)); rabo_g(gt, t); cintila(BR_, t, 1.6, .13)
    return pose


# ---------- 5 a 16 s: a gata grande e o aperto de mão ----------
@cena('04', 5.07)
def c04():
    dia(None); F = pagina('PÁGINA 1'); g = r_gata(F, -.04, .10, 1.12); L = legenda_p(F, 'A GATA GRANDE'); lp = lapis((0, 0, 0), (-28, 26, 0), 1.25); P0 = [(-.02, 1.50), (-.22, 1.62), (.16, 1.66), (.0, 1.52), (.0, 1.30), (-.18, 1.10), (.20, 1.12), (-.12, .92), (.14, .90), (.36, 1.20)]; C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.24), 62, (0, .05, 1.2)))
    def pose(t): C(t); desenha(g, t, -.15, .92); surge(L, t, .85, .22); i = min(len(P0) - 1, int(max(0, t) / .10)); x, z = P0[i]; lp.location = (x + .02 * SEN(t * 40), -.06, z); _some(lp, t > .98)
    return pose


@cena('05', 7.16)
def c05():
    """É a vó: a mesma pose do desenho, com a orelha e o bigode."""
    dia(None); F = folhao('', (0, .75, 1.20), 1.35); v = vo((0, 0, .02), 0, (0, 0), (0, 0, 0), {1: [(.36, -.03, .66), (.46, -.05, .56), (.54, -.07, .48)], -1: [(-.36, -.03, .66), (-.46, -.05, .56), (-.54, -.07, .48)]}, 'reta'); orelhinhas(v); rolinho('rbv', [(0, .20, .52), (.26, .24, .40), (.52, .20, .50), (.56, .16, .78), (.48, .14, .98)], .036, massa('#2A1B18', brilho=.5), v['raiz'], raios=[1, 1, 1, .95, .3]); C = Cam((0, (0, -4.6, 1.20), (0, 0, .98), 62, (0, -.1, 1.0)))
    def pose(t): C(t); k = cai(t, 0, .22); v['raiz'].scale = (1.25 * (.92 + .08 * k),) * 3; cab(v, 0, 5 * SEN(t * 5), 0); rosto(v, 0, 0, pisca(t, (.34,), .22))
    return pose


@cena('06', 7.88)
def c06():
    """Dois gatos se cumprimentam: rabo para cima, bochecha com bochecha."""
    quintal(roupa=False); a = G((-.9, -.2, .02), 90, 1.42, pose='empe', palp=.30); b = pinta_gato(G((.9, -.2, .02), -90, 1.42, pose='empe', palp=.30)); H = [coracao((0, 0, 0), 1) for _ in range(3)]; C = Cam((0, (0, -4.8, 1.05), (0, 0, .82), 62, (0, -.2, .6)), (1.36, (0, -3.4, .98), (0, 0, .86), 66, (0, -.2, .7)))
    def pose(t):
        C(t); k = vai(t, 0, .95, 0, 1); x = 1.10 - .56 * k; r = SEN(t * 7) * (k >= 1)
        for T, s in ((a, -1), (b, 1)): T['raiz'].location = (s * x, -.2 - .02 * s * (k >= 1), .02); pas_gato(T, t, 15, 24, 1 - k * .999); cab(T, -4 * k + 5 * r, s * -8 * k, -s * (10 * k + 8 * r)); rosto(T, 0, 0, .30 + .62 * vai(t, .95, 1.1, 0, 1)); orelhas_g(T, .2)
        for i, o in enumerate(H): u = ((t - .9) * .8 + i / 3) % 1; o.location = (.05 * SEN(u * 8 + i), -.35, 1.10 + .65 * u); s_ = 1.3 * SEN(u * M.pi) * (t > .95); o.scale = (max(.001, s_),) * 3; _some(o, s_ <= .01)
    return pose


def _pernas(e=2.35, y=.42, **k):
    """A vó gigante: só as pernas entram na tela."""
    dia(None, **k); tapete((0, -.1, .022)); v = vo((0, y, .02), 0, pose='solto'); v['raiz'].scale = (e,) * 3; return v
@cena('07', 10.64)
def c07():
    """Rabo para cima e esfregada na perna."""
    v = _pernas(); gt = G((-1.2, -.02, .02), 90, 1.25, pose='empe', palp=.35); L = [letras('!', (0, 0, 0), .2, massa('#F4B92E', digital=0), FONTE, (86, 0, 0), .02)]; H = [coracao((0, 0, 0), 1) for _ in range(3)]; C = Cam((0, (0, -4.8, 1.00), (0, 0, .86), 60, (0, -.1, .6)))
    def pose(t):
        C(t); k = vai(t, 0, .85, 0, 1); x = -1.15 + 1.02 * k; gt['raiz'].location = (x, -.02 + .06 * k, .02); pas_gato(gt, t, 15, 24, 1 - .999 * k); s = SEN(t * 8) * k; gt['raiz'].rotation_euler = (0, R(-7 * k - 3 * s), R(90 + 6 * s)); cab(gt, 0, 16 * k + 8 * s, 12 * k); rosto(gt, 0, 0, .35 + .60 * vai(t, .8, .95, 0, 1)); L[0].location = (x - .52, -.1, 1.18 + .03 * SEN(t * 12)); _some(L[0], not .15 < t < .8)
        for i, o in enumerate(H): u = ((t - .85) * .9 + i / 3) % 1; o.location = (x + .45 + .05 * SEN(u * 8 + i), -.35, .95 + .55 * u); s_ = 1.2 * SEN(u * M.pi) * (t > .9); o.scale = (max(.001, s_),) * 3; _some(o, s_ <= .01)
    return pose


@cena('08', 12.48)
def c08():
    """Não alcança a cara: ele pula, pula, e ela nem vê."""
    dia((-.62, 2.32)); v = vo((.26, .30, .02), -8, (0, .3), pose='cintura'); v['raiz'].scale = (1.32,) * 3; gt = G((-.44, -.30, .02), 0, 1.02, palp=.05); A_ = [bracinho(gt, s, (s * .13, -.14, .42), (s * .12, -.16, .60)) for s in (1, -1)]; P_ = poeira(((0, 0), (0, .1), (0, -.1))); C = Cam((0, (0, -5.0, 1.30), (0, 0, 1.10), 60, (0, 0, 1.0)))
    def pose(t):
        C(t); u = (t / .62) % 1; z = .66 * 4 * u * (1 - u); q = 1 - .16 * max(0, 1 - abs(u - .0) * 9) - .16 * max(0, 1 - abs(1 - u) * 9); gt['raiz'].location = (-.44, -.30, .02 + z); gt['raiz'].scale = (1.02 * (2 - q), 1.02, 1.02 * q); cab(gt, -24, 0, 0); rosto(gt, .6, .8, .05); [setattr(o, 'rotation_euler', (R(-14 * SEN(t * 20 + i)), 0, 0)) for i, o in enumerate(A_)]; gt['raiz'].rotation_euler = (0, 0, R(22)); cab(v, -5, 0, 4 * SEN(t * 3)); rosto(v, .3, .4, pisca(t, (.7,), .36)); sobe_po(P_, t, .62, .9)
    return pose


@cena('09', 13.76)
def c09():
    """Vai na canela mesmo: de perto, olho fechado."""
    v = _pernas(); gt = G((-.26, .04, .02), 62, 1.42, pose='empe', palp=.95); H = [coracao((0, 0, 0), 1) for _ in range(3)]; C = Cam((0, (.0, -3.7, .92), (0, 0, .80), 62, (0, -.35, .75)))
    def pose(t):
        C(t); s = SEN(t * 8.5); gt['raiz'].rotation_euler = (0, R(-6 - 3 * s), R(62 + 6 * s)); gt['raiz'].location = (-.28 + .05 * s, .04, .02); cab(gt, 4 + 5 * s, 20 + 10 * s, -22); rosto(gt, 0, 0, .95); orelhas_g(gt, .35 + .2 * s)
        for i, o in enumerate(H): u = (t * .9 + i / 3) % 1; o.location = (.10 + .05 * SEN(u * 8 + i) + .16 * (i - 1), -.6, 1.02 + .50 * u); s_ = 1.2 * SEN(u * M.pi); o.scale = (max(.001, s_),) * 3
    return pose


@cena('10', 14.97)
def c10():
    """Aperto de mão de negócio: a mão da vó e a pata de punho engomado."""
    dia(None); L = apelido('APERTO|DE MÃO', 2.12, -.30, .290); b = braco_vo((-.10, -.35, 1.12), (0, 90, -90)); b.scale = (1.75,) * 3; q = vazio('bgato', (.10, -.40, 1.12)); PT = massa('#2B2733', digital=.4); rolinho('bgs', [(1.7, 0, -.34), (.9, 0, -.16), (.42, 0, -.03)], .165, PT, q, raios=[1.1, 1.05, 1]); rolinho('bgp', [(.43, 0, -.032), (.36, 0, -.018)], .150, massa('#FFFFFF', digital=0), q); bola('abot', (.40, -.150, -.02), (.026, .016, .026), ouro(), q, seg=14); rolinho('bgb', [(.40, 0, -.03), (.20, 0, 0), (.06, 0, .01)], .118, massa('#6B4A3C'), q); bolha('bgm', [((-.02, 0, .01), (.150, .115, .125))], massa('#FBF3E6'), .012, 6, q, mao=.004); [rolinho('bgd', [(-.135, -.05 + 0 * k, .01 + k), (-.115, -.100, .012 + k), (-.05, -.118, .014 + k)], .009, massa('#6B4A3C', digital=0), q) for k in (-.045, .035)]; E_ = [brilhinho((x, -.9, z), .12) for x, z in ((-.26, 1.42), (.24, 1.46), (.0, .80))]; C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.36), 60, (0, -.4, 1.12)))
    def pose(t): C(t); cair(L, t, .52, .030); k = vai(t, 0, .22, .8, 0); s = .055 * SEN(t * 15) * (t > .22); b.location = (-.10 - k, -.35, 1.12 + s); q.location = (.10 + k, -.40, 1.12 + s); q.rotation_euler = (0, R(3 * SEN(t * 15)), 0); cintila(E_, t, 1.8, .14)
    return pose


# ---------- 16 a 24 s: o carimbo ----------
PATAS = ((-.128, -.072, .200, .62, -8), (.126, -.074, .160, .60, 12), (-.150, -.128, .330, .74, 10), (.125, -.130, .340, .74, -12), (.02, -.272, .560, .95, 6))
@cena('11', 16.41)
def c11():
    """Cada passada deixa uma marca de pata na vó."""
    v = _pernas(2.05, .30); PT = [pata_tinta((x, y, z), e, ROXO, v['raiz'], (0, g, 0)) for x, y, z, e, g in PATAS]; gt = G((-1.2, -.42, .02), 90, 1.05, pose='empe', palp=.35); C = Cam((0, (0, -4.8, 1.10), (0, 0, .92), 60, (0, -.1, .7)))
    def pose(t):
        C(t); d = 1 if t < 1.25 else -1; u = t / 1.25 if t < 1.25 else (t - 1.25) / 1.25; x = d * (-1.15 + 2.3 * u); gt['raiz'].location = (x, -.42, .02); pas_gato(gt, t, 17, 26, 1); gt['raiz'].rotation_euler = (0, R(-6 * d), R(90 * d)); cab(gt, 0, 14 * d, 16 * d); rosto(gt, 0, 0, .92 if abs(x) < .5 else .35); [surge(o, t, a, .20, 1.0) for o, a in zip(PT, (.40, .72, 1.02, 1.62, 2.00))]; [setattr(o, 'scale', tuple(c * PATAS[i][3] for c in o.scale)) for i, o in enumerate(PT)]
    return pose


@cena('12', 18.90)
def c12():
    """A vó na banheira de espuma, touca e patinho."""
    dia((-.60, 2.30), cor_='#CDEBF5', azulejo=(None, None)); banheira((0, -.15, .02), 1.25); v = vo((0, -.12, .02), 0, (0, .2), (0, 0, 0), {1: [(.36, -.06, .96), (.42, -.10, 1.16), (.34, -.12, 1.40)], -1: [(-.36, -.10, .92), (-.38, -.20, 1.00), (-.24, -.30, .98)]}, 'feliz'); touca(v['cabeca'], .150).scale = (2.45,) * 3; es = espumao((0, -.22, .76), 1.15); pt = patinho((-.56, -.40, .86), 1.3); BO = [bola('bol', (0, 0, 0), .05, vidro('#DDF6FF', .35, .85), seg=16) for _ in range(7)]; bu = vazio('bucha', (.32, -.20, 1.44), v['raiz']); bolha('bch', [((0, 0, 0), (.09, .07, .08))], massa('#F9C92E'), .010, 5, bu, mao=.012); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.12), 62, (0, -.2, 1.1)))
    def pose(t):
        C(t); s = SEN(t * 9); cab(v, -4, 8 * SEN(t * 5), 0); rosto(v, 0, .2, .70); v['bracos'][1].rotation_euler = (R(6 * s), R(5 * s), 0); bu.location = (.32 + .02 * s, -.20 + .02 * s, 1.44 + .03 * s); pt.location.z = .86 + .02 * SEN(t * 6); pt.rotation_euler = (0, R(7 * SEN(t * 5)), R(20))
        for i, o in enumerate(BO): u = (t * .45 + i * .37) % 1; o.location = (-.60 + .20 * i + .05 * SEN(t * 4 + i), -.40, .95 + 1.0 * u); o.scale = ((.030 + .008 * (i % 3)),) * 3
    return pose


@cena('13', 20.22)
def c13():
    """A assinatura dele descendo pelo ralo: o gato em choque."""
    dia(None, cor_='#BFE3F2'); tijolo('boxe', (-.30, .62, 1.30), (1.15, .06, 2.7), massa('#F4FBFF', digital=.1, brilho=.8), .01, torto=0); [tijolo('rej', (-.30, .588, .25 + .30 * k), (1.15, .004, .012), massa('#A9CFEA', digital=0), 0, torto=0, cortes=0) for k in range(9)]; [tijolo('rej', (-.75 + .30 * k, .587, 1.30), (.012, .004, 2.7), massa('#A9CFEA', digital=0), 0, torto=0, cortes=0) for k in range(4)]; ag = [rolinho('agu', [(x, .55, 2.7), (x + .03, .54, 1.6), (x - .02, .52, .50), (x + (-.30 - x) * .7, .20, .06)], r, vidro('#9ADCF5', .35, .8)) for x, r in ((-.62, .05), (-.30, .07), (.02, .05))]; prato('ralo', (-.30, .02, .035), .20, .03, inox(), chanfro=.008); [prato('rlf', (-.30 + .10 * CO(a), .02 + .10 * SE(a), .052), .020, .01, massa('#2B2733', digital=0)) for a in [k * M.tau / 6 for k in range(6)]]
    PT = [pata_tinta((0, 0, 0), 1.7, ROXO) for _ in range(5)]; gt = G((.50, -.30, .02), -22, 1.45, palp=.0); bc = bocao_g(gt); C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.10), 60, (0, 0, 1.0)))
    def pose(t):
        C(t); s = 1 + .15 * SEN(t * 9); bc.scale = (1.1, 1.1, 1.2 * s); cab(gt, -6 + 14 * ((t * .9) % 1), 0, -16); rosto(gt, -.7, .6 - 1.3 * ((t * .9) % 1), 0); orelhas_g(gt, .8); gt['raiz'].location.x = .50 + forca(t, 50, .004)
        for i, o in enumerate(PT): u = (t * .62 + i / 5) % 1; k = min(1, u / .82); q = max(0, (u - .82) / .18); o.location = ((-.62, -.30, .02, -.46, -.14)[i] * (1 - q) - .30 * q, .50 - .45 * q, 2.55 - 2.35 * k - .13 * q); o.rotation_euler = (0, R(14 * SEN(u * 9 + i)), 0); o.scale = (1.7 * (1 - .85 * q),) * 3
        [setattr(o, 'scale', (1 + .08 * SEN(t * 18 + i), 1, 1)) for i, o in enumerate(ag)]
    return pose


@cena('14', 21.44)
def c14():
    """Assina tudo de novo: ele roda em volta da vó."""
    dia((-.62, 2.32)); v = vo((0, .12, .02), 0, (0, -.6), (14, 0, 0), 'cintura', 'reta'); v['raiz'].scale = (1.25,) * 3; PT = [pata_tinta((x, y, z), e * 1.05, ROXO, v['raiz'], (0, g, 0)) for x, y, z, e, g in PATAS + ((.14, -.225, .700, .80, -14),)]; gt = G((0, 0, .02), 0, .86, pose='empe', palp=.90); C = Cam((0, (0, -4.9, 1.15), (0, 0, .92), 60, (0, -.1, .8)))
    def pose(t):
        C(t); a = -t * 7.2 - 2.2; gt['raiz'].location = (.52 * CO(a), .10 + .50 * SE(a), .02); pas_gato(gt, t, 24, 30, 1); gt['raiz'].rotation_euler = (0, 0, a); cab(gt, 0, 10, 0); [surge(o, t, .10 + .19 * i, .16, 1.0) for i, o in enumerate(PT)]; [setattr(o, 'scale', tuple(c * (PATAS + ((0, 0, 0, .80, 0),))[i][3] * 1.05 for c in o.scale)) for i, o in enumerate(PT)]; cab(v, 14, 0, 12 * SEN(t * 7)); rosto(v, .6 * SEN(t * 7), -.7, .20)
    return pose


@cena('15', 22.89)
def c15():
    dia(None); L = apelido('CARIMBO', 2.22, -.30, .330); mesona(-.30, .62, 2.0); gt = G((0, .18, .62), 0, 1.25, palp=.46); vz = vazio('viseira', (0, -.030, .080), gt['cabeca'], (-10, 0, 0)); prato('vsa', (0, -.055, 0), .150, .018, massa('#4FA45A', digital=0, brilho=.8), vz, chanfro=.004); rolinho('vsb', _circ(0, 0, .152, .120, 20, 0), .012, massa('#2F6A4A', digital=0), vz, fechado=True).rotation_euler = (R(90), 0, 0); D = vazio('doc', (0, -.52, .82), None, (-32, 0, 0)); tijolo('dcp', (0, 0, 0), (.72, .02, .46), massa('#FFFBEF', digital=0), .006, pai=D, torto=0); r_gata(D, -.20, .02, .36); [risco([(.02, .13 - .06 * k), (.30, .13 - .06 * k)], D, .007, '#A9B4C4') for k in range(2)]; [setattr(o, 'location', (o.location.x, o.location.y + .012, o.location.z)) for o in D.children if o.name.startswith('rab')]; cb = carimbo((0, 0, 0), (90, 0, 0), 1.15, D); PT = [pata_tinta((x, -.014, z), 1.10, ROXO, D, (0, g, 0)) for x, z, g in ((.10, -.10, -10), (.27, -.06, 14), (-.18, -.02, 4))]; C = Cam((0, (0, -4.8, 1.50), (0, 0, 1.38), 60, (0, -.3, 1.0)))
    B_ = (.34, .66, .98)
    def pose(t):
        C(t); cair(L, t, .52, .036); i = next((k for k, b in enumerate(B_) if t < b + .12), 2); b = B_[i]; d = abs(t - b); y = -.03 if d < .05 else -.36 * min(1, (d - .05) / .12); o = PT[i].location; cb.location = (o.x, y - .012, o.z); [_some(p, t < b_ - .01) for p, b_ in zip(PT, B_)]; cab(gt, 12 + (6 if d < .05 else 0), 0, 0); rosto(gt, .1, -.6, .50); D.location.z = .82 - (.012 if d < .05 else 0); rabo_g(gt, t)
    return pose


# ---------- 24 a 35 s: o miado é controle remoto ----------
@cena('16', 24.29)
def c16():
    dia(None); F = pagina('PÁGINA 2'); g = r_gatinho(F, -.28, -.02, 1.35); q = vazio('q2', (0, 0, 0), F); risco([(-.02, .20), (.10, .26), (.17, .22)], q, .012, '#E0243C'); risco([(-.01, .12), (.14, .13)], q, .012, '#E0243C'); w = vazio('q3', (0, 0, 0), F); risco([(.24, -.30), (.24, .34), (.56, .34), (.56, -.30)], w, .014, AZ, True); risco([(.24, .12), (.56, .12)], w, .012, AZ); risco([(.29, .22), (.29, .16)], w, .014, AZ); risco([(.29, .06), (.29, -.06)], w, .014, AZ); mi = letras('MIAU', (-.10, -.022, .40), .16, massa('#E0243C', digital=0), FONTE, (90, -8, 0), .012, F); L = legenda_p(F, 'COMO PEDIR'); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.24), 62, (0, .05, 1.2)))
    def pose(t): C(t); desenha(g, t, -.1, .55); desenha(q, t, .5, .7); desenha(w, t, .65, 1.05); surge(mi, t, .55, .22); surge(L, t, 1.08, .22)
    return pose


@cena('17', 26.30)
def c17():
    """Gato com gato: silêncio."""
    quintal(roupa=False); a = G((-.42, -.2, .02), 62, 1.42, palp=.35); b = pinta_gato(G((.42, -.2, .02), -62, 1.42, palp=.35)); P = [bola('pt', (-.16 + .16 * i, -.5, 1.62), .055, massa('#FFFFFF', digital=0)) for i in range(3)]; tf = tufo((0, -.7, .10), None, 2.2); C = Cam((0, (0, -4.8, 1.10), (0, 0, .92), 62, (0, -.2, .8)))
    def pose(t):
        C(t); [surge(o, t, .45 + .38 * i, .2, 1.0) for i, o in enumerate(P)]; [setattr(o, 'scale', tuple(.055 * c for c in o.scale)) for o in P]; x = -1.5 + 1.25 * t; tf.location = (x, -.75, .12 + .06 * abs(SEN(t * 7))); tf.rotation_euler = (0, t * 6, 0); m = max(-.9, min(.9, x)); rosto(a, .1 + (m * .3 if t > .9 else 0), -.1, pisca(t, (.7, 1.9), .35, .12)); rosto(b, -.1 + (m * .3 if t > .9 else 0), -.1, pisca(t, (1.3, 2.2), .35, .12)); rabo_g(a, t, 3); rabo_g(b, t + 1, 3); cab(a, 0, 0, 0); cab(b, 0, 0, 0)
    return pose


@cena('18', 28.86)
def c18():
    """Com gente: miado na cara."""
    dia((-.62, 2.36)); gt = G((0, -.55, -.30), 0, 2.35, palp=.10); bc = bocao_g(gt); L = [letras('MIAU', (0, 0, 0), .30, massa(c, digital=0), FONTE, (86, 0, 0), .03) for c in ('#E0243C', '#F4B92E', '#12A5A0')]; C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.12), 62, (0, -.9, 1.0)))
    def pose(t):
        C(t); a = (t % .67) / .67; k = SEN(min(1, a / .8) * M.pi); bc.scale = (1.25 * (.4 + .6 * k), 1.2, max(.05, 1.55 * k)); cab(gt, -12 * k, 0, 6 * SEN(t * 5)); rosto(gt, 0, .1, .10 + .75 * k); orelhas_g(gt, .5 * k); gt['raiz'].location.x = .008 * SEN(t * 50) * k
        for i, o in enumerate(L): u = (t - .10 - .33 * i) / .75; v_ = 0 < u < 1; o.location = ((-.42, .44, -.02)[i], -1.3 - .7 * max(0, u), 1.72 + .42 * max(0, u) + (.0, .12, .28)[i] * .6); s = (.35 + .75 * max(0, min(1, u * 1.6))); o.scale = (max(.001, s if v_ else 0),) * 3; o.rotation_euler = (R(86), R((-14, 12, 0)[i]), 0); _some(o, not v_)
    return pose


@cena('19', 30.20)
def c19():
    """O teste dos miados: três reprovados, um aprovado."""
    dia(None); lo = vazio('lousa', (.0, .9, 1.62)); tijolo('lom', (0, .03, 0), (1.46, .06, 1.62), massa('#8A5A3C'), .03, pai=lo); tijolo('loq', (0, -.01, 0), (1.34, .04, 1.50), massa('#2F6B4F', digital=.3, brilho=.2), .01, pai=lo); NM = ('MIAU', 'MIÉÉ', 'MRRR', 'MIAAAU'); L = [letras(n, (-.18, -.045, .54 - .36 * i), .215, massa('#FFFFFF', digital=0, brilho=.1), FONTE, (90, 0, 0), .012, lo) for i, n in enumerate(NM)]; X = [xis((.50, .82, 2.17 - .36 * i), .27) for i in range(3)]; ok = certo((.50, .80, 1.08), .62); gt = G((-.50, -.35, .02), 24, 1.10, palp=.30); bc = bocao_g(gt); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.28), 60, (0, .4, 1.3)))
    T0 = (.12, .40, .68, .98)
    def pose(t):
        C(t); [surge(o, t, T0[i], .16, .27) for i, o in enumerate(X)]; surge(ok, t, T0[3], .2, .62); k = max(max(0, 1 - abs(t - a + .04) / .11) for a in T0); bc.scale = (1, 1, max(.04, 1.3 * k)); cab(gt, -14, 0, -10); rosto(gt, .4, .5, .30)
    return pose


@cena('20', 31.51)
def c20():
    """O miado certo abre a geladeira."""
    dia(None); g, P = geladeira_abre((.22, .55, .02), 1.32); gt = G((-.42, -.40, .02), 40, 1.32, palp=.15); bc = bocao_g(gt); lz = area((.22, -.6, 1.3), (-.2, -1.6, .8), .7, 0, '#ffe39a'); RA = raios_luz(.30, 1.15, 11, 1.7, x=.22); mi = letras('MIAAAU', (0, 0, 0), .20, massa('#E0243C', digital=0), FONTE, (86, -10, 0), .025); C = Cam((0, (0, -4.9, 1.35), (0, 0, 1.12), 60, (0, 0, 1.0)))
    def pose(t):
        C(t); k = SEN(min(1, t / .75) * M.pi) if t < .75 else 0; bc.scale = (1, 1, max(.04, 1.4 * k)); cab(gt, -14 * k, 0, 10); u = t / .8; mi.location = (-.30 + .35 * u, -.75, 1.22 + .45 * u); mi.scale = (max(.001, .5 + .6 * min(1, u)),) * 3; _some(mi, u >= 1); a = vai(t, .92, 1.22, 0, 1); a = a + .10 * SEN((t - 1.22) * 14) * M.exp(-(t - 1.22) * 5) * (t > 1.22); P.rotation_euler = (0, 0, R(-112 * a)); lz.data.energy = 60 * a; gira_raios(RA, t, .22, .95, 1.15, 1.7, min(1, a)); rosto(gt, .5, .2, .15 if t < 1.1 else .50); orelhas_g(gt, 0); rabo_g(gt, t, 9, 12)
    return pose


@cena('21', 33.43)
def c21():
    dia(None); L = apelido('CONTROLE|REMOTO', 2.12, -.30, .280); v = vo((.30, .35, .02), -10, (0, 0), (0, 0, 0), {1: [(.36, -.10, .74), (.34, -.30, .84), (.30, -.48, .92)], -1: [(-.36, -.10, .74), (-.34, -.30, .84), (-.30, -.48, .92)]}, 'reta'); rolinho('ant', [(0, 0, .24), (0, 0, .36), (.0, 0, .44)], .012, inox(), v['cabeca']); an = bola('anb', (0, 0, .47), .040, emissao('#FF4F6E', 1.4), v['cabeca'], seg=16); sc = sache((.30, -.56, .90), .95, pai=v['raiz']); gt = G((-.52, -.35, .02), 30, 1.25, palp=.48); q, B = controle((-.24, -.62, .66), (-8, 16, 0), 1.05); br = bracinho(gt, 1, (.16, -.16, .34), (.19, -.22, .42)); C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.28), 60, (0, -.1, 1.0)))
    def pose(t):
        C(t); cair(L, t, .46, .024); s = int(t * 6) % 2; d = 1 if s else -1; v['raiz'].location = (.52 - .20 * min(1, t / 1.2), .35, .02 + .02 * s); v['raiz'].rotation_euler = (0, R(3 * d), R(-20)); cab(v, 0, 6 * d, 0); rosto(v, 0, 0, .0); an.hide_render = not s; [setattr(o, 'rotation_euler', (R(5 * d * k), 0, 0)) for k, o in v['bracos'].items()]; anda_vo(v, t, 18, 16); cab(gt, -4, 0, -20); rosto(gt, .5, .3, pisca(t, (.9,), .48)); B[0].location.y = -.040 + .014 * s; rabo_g(gt, t)
    return pose


# ---------- 35 a 45 s: o visualizado ----------
@cena('22', 34.95)
def c22():
    """A vó chama com a mão em concha."""
    dia((-.62, 2.36)); v = vo((-.10, .10, .02), 14, (.3, 0), (0, 0, 0), {1: [(.36, -.14, .86), (.36, -.34, .98), (.20, -.44, 1.04)], -1: [(-.36, -.14, .86), (-.36, -.34, .98), (-.20, -.44, 1.04)]}, 'feliz'); v['raiz'].scale = (1.22,) * 3; bcv = bola('bcv', (0, -.232, -.122), (.052, .030, .044), massa('#7A1F2B', digital=0), v['cabeca'], seg=20); [o.__setattr__('hide_render', True) for o in v['cabeca'].children if o.name.startswith('bocav')]; L = [letras(x, (0, 0, 0), .24, massa(c, digital=0), FONTE, (86, 0, 0), .025) for x, c in (('PETISCO!', '#E0243C'), ('PETISCO!', '#12A5A0'))]; C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.22), 60, (0, -.1, 1.2)))
    def pose(t):
        C(t); k = max(0, SEN(t * 9)); bcv.scale = (.052, .030, .016 + .034 * k); cab(v, -4 - 4 * k, 0, 0); rosto(v, .3, 0, pisca(t, (.9,), .22))
        for i, o in enumerate(L): u = (t - .55 - .72 * i) / 1.0; w = 0 < u < 1; o.location = (.02 + .22 * max(0, u) - .12 * i, -1.1, 1.92 + .36 * max(0, u)); s = .5 + .62 * min(1, max(0, u) * 2); o.scale = (max(.001, s if w else 0),) * 3; o.rotation_euler = (R(86), R(-8 + 14 * i), 0); _some(o, not w)
    return pose


@cena('23', 36.95)
def c23():
    """Nada: as costas do gato."""
    dia((-.60, 2.30)); sofa((0, .42, .02), 1.12, larg=1.55, alm=False); gt = G((0, .24, .56), 180, 1.42); C = Cam((0, (0, -4.6, 1.25), (0, 0, 1.10), 64, (0, .1, 1.0)))
    def pose(t): C(t); rabo_g(gt, t, 5, 12); cab(gt, 0, 0, 0)
    return pose


@cena('24', 37.59)
def c24():
    """O teste do nome: dois nomes quaisquer e o dele."""
    dia(None, cor_='#DDEFF2'); mesona(-.10, .52, 2.0, '#FFFFFF'); al = vazio('alto', (-.58, -.10, .54)); tijolo('alc', (0, 0, .30), (.40, .30, .60), massa('#2B2733', digital=.3), .03, pai=al); cn = [prato('alx', (0, -.155, z), r, .03, massa('#6C7480', digital=0), al, rot=(90, 0, 0)) for z, r in ((.19, .135), (.45, .075))]; cn += [bola('aly', (0, -.170, z), (r, .02, r), massa('#C3CDD8', digital=0, brilho=.7), al, seg=18) for z, r in ((.19, .060), (.45, .034))]; gt = G((.34, .0, .54), -8, 1.42, palp=.55); NM = ('MIMI', 'FUMAÇA', 'PETISCO'); L = [letras(n, (0, 0, 0), .26 if i < 2 else .33, massa('#8A93A6' if i < 2 else '#E0243C', digital=0), FONTE, (86, 0, 0), .025) for i, n in enumerate(NM)]; C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.30), 60, (0, -.1, 1.1)))
    T0 = (.08, .62, 1.18)
    def pose(t):
        C(t); k = max(0, SEN(t * 26)); [setattr(o, 'location', (o.location.x, (-.155 if i < 2 else -.170) - .012 * k, o.location.z)) for i, o in enumerate(cn)]
        for i, o in enumerate(L): a = T0[i]; f = T0[i + 1] if i < 2 else 9; w = a <= t < f; o.location = (0 if i == 2 else -.10, -.6, 2.10); surge(o, t, a, .18, 1.0); _some(o, not w)
        q = vai(t, 1.24, 1.36, 0, 1); gt['orelhas'][0].rotation_euler = (R(6), R(15 + 0 * q), R(-8 + 62 * q)); gt['orelhas'][1].rotation_euler = (R(6), R(-15), R(8 - 0 * q)); rosto(gt, -.1, -.1, .55 - .42 * q); rabo_g(gt, t, 3); cab(gt, 0, 0, 0)
    return pose


@cena('25', 39.75)
def c25():
    """A orelha vira, sozinha."""
    dia(None); gt = G((0, -.35, -.72), 180, 3.0); W_ = [rolinho('ond', [(r * CO(a), 0, r * SE(a)) for a in [M.pi * (.12 + .30 * k / 8) for k in range(9)]], .016, massa('#E0243C', digital=0)) for r in (.30, .42, .54)]; C = Cam((0, (0, -4.6, 1.40), (0, 0, 1.22), 62, (0, -.4, 1.2)))
    def pose(t):
        C(t); q = vai(t, .12, .38, 0, 1); q += .14 * SEN((t - .38) * 22) * M.exp(-(t - .38) * 7) * (t > .38); a, b = gt['orelhas']; a.rotation_euler = (R(6), R(15), R(-8)); b.rotation_euler = (R(6), R(-15 - 10 * q), R(8 + 120 * q))
        for i, o in enumerate(W_): o.location = (.32, -.5, 1.50); _some(o, not (.40 + .08 * i < t < .74 + .05 * i))
    return pose


@cena('26', 40.64)
def c26():
    """O resto do gato, não: virou estátua, só a orelha mexe."""
    mato(); prato('ped', (0, -.1, .27), .46, .54, massa('#C9CED6', digital=.6), r2=.42, chanfro=.03); prato('pdt', (0, -.1, .56), .50, .07, massa('#DDE2E8', digital=.4), chanfro=.02); placa('PETISCO', (0, -.565, .30), .115, .58, .19, '#E9B93A', '#5E2812'); gt = G((0, -.08, .60), 0, 1.42, palp=.42); PD = massa('#AEB6C2', digital=.7, brilho=.25); viva = set(o.name for o in gt['orelhas'][0].children_recursive)
    for o in gt['raiz'].children_recursive:
        if o.name not in viva and o.type in ('MESH', 'CURVE') and o.data.materials: o.data.materials.clear(); o.data.materials.append(PD)
    ps = beija((.62, -.2, 1.9), -40, e=.62, cor_='azul', palp=.08, leve=True); C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.08), 62, (0, -.2, 1.1)))
    def pose(t): C(t); q = SEN(t * 9); gt['orelhas'][0].rotation_euler = (R(6), R(15), R(-8 + 45 * max(0, q))); k = vai(t, 0, .7, 0, 1); voando(ps, t, 1.0 - .46 * k, -.25, 1.80 - .10 * k); ps['raiz'].rotation_euler = (0, 0, R(-50)); rosto(ps, -.4, -.3, .05)
    return pose


@cena('27', 42.28)
def c27():
    dia(None); L = apelido('VISUALIZADO|E NÃO|RESPONDIDO', 2.28, -.30, .215); q = vazio('fonao', (-.16, .05, 1.02), None, (0, -4, 0)); tijolo('fnc', (0, 0, 0), (.94, .10, 1.52), massa('#26232E', digital=0, brilho=.7), .09, pai=q, torto=0); tijolo('fnt', (0, -.052, 0), (.84, .012, 1.40), massa('#E8E0D2', digital=0), .05, pai=q, torto=0, cortes=0); tijolo('fnh', (0, -.060, .60), (.84, .012, .20), massa('#1F7A68', digital=0), .02, pai=q, torto=0, cortes=0); letras('PETISCO', (.05, -.068, .60), .095, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .006, q); bola('fnp', (-.30, -.068, .60), (.062, .012, .062), massa('#F0A04B', digital=0), q, seg=20); BL = []
    for i, (tx, w) in enumerate((('PETISCO!', .56), ('VEM CÁ!', .50), ('PETISCOOO', .66))):
        b = vazio('balz', (.38 - w / 2, -.062, .34 - .30 * i), q); tijolo('blz', (0, 0, 0), (w, .016, .21), massa('#D7F5C0', digital=0), .05, pai=b, torto=0, cortes=0); letras(tx, (-.03, -.012, .015), .085, massa('#2B2733', digital=0), FONTE, (90, 0, 0), .005, b); T_ = vazio('tqz', (w / 2 - .075, -.012, -.070), b); [rolinho('tq', [(-.030 + d, 0, .010), (-.012 + d, 0, -.012), (.022 + d, 0, .030)], .0070, massa('#2F9BE8', digital=0), T_) for d in (-.012, .018)]; BL.append((b, T_))
    gt = G((.52, -.45, .02), 165, 1.15); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.34), 60, (0, -.1, 1.2)))
    def pose(t): C(t); cair(L, t, .56, .030); [(surge(b, t, .04 + .34 * i, .2), _some(k, t < .5 + .34 * i)) for i, (b, k) in enumerate(BL)]; rabo_g(gt, t, 4, 14); cab(gt, 0, 0, 18 * vai(t, 1.4, 1.6, 0, 1))
    return pose


# ---------- 45 a 55 s: a barata não é presente ----------
@cena('28', 44.81)
def c28():
    """Página três: a prova colada com fita."""
    dia(None); F = pagina('PÁGINA 3'); q = vazio('prova', (.02, -.035, -.02), F, (90, 0, 14)); q.scale = (2.5,) * 3; b = barata((0, 0, 0), pai=q); [tijolo('fit', (x, -.105, z), (.46, .010, .11), massa('#F6E6A8', digital=0, brilho=.7), .004, (0, g, 0), F, torto=0, cortes=0) for x, z, g in ((-.02, .20, 24), (.06, -.22, 30))]; ex = xis((0, 0, 0), .1); _some(ex, True); L = legenda_p(F, 'PROVA Nº 1'); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.24), 62, (0, .05, 1.2)))
    def pose(t): C(t); q.rotation_euler = (R(90), 0, R(14 + 4 * SEN(t * 22))); surge(L, t, .30, .22)
    return pose


@cena('29', 45.83)
def c29():
    """Ele larga a barata na pantufa; o pé da vó vem descendo."""
    dia((-.62, 2.32)); tapete((0, -.3, .022)); v = vo((.02, .62, .02), 0, pose='solto'); v['raiz'].scale = (2.35,) * 3; P_ = pantufa(None, (.32, -.42, .02), 2.9, vira=0); pantufa(None, (-.42, -.20, .02), 2.9, vira=8); gt = G((-1.3, -.70, .02), 80, 1.05, pose='empe', palp=.42); b = barata((0, 0, 0), e=1.35); C = Cam((0, (0, -4.8, .98), (0, 0, .80), 60, (0, -.4, .5)), (1.55, (.10, -3.3, .78), (.14, 0, .56), 60, (.2, -.5, .4)))
    def pose(t):
        C(t); k = vai(t, 0, .85, 0, 1); x = -1.25 + .88 * k; gt['raiz'].location = (x, -.72, .02); pas_gato(gt, t, 15, 24, 1 - .999 * k); solta = t > 1.10; cab(gt, 20 * vai(t, .85, 1.05, 0, 1) - 20 * vai(t, 1.2, 1.35, 0, 1), 0, 0 - 50 * vai(t, 1.55, 1.7, 0, 1)); rosto(gt, .3, -.3 + .3 * (t > 1.4), .42)
        if not solta: b.location = (x + .46, -.72, .50 - .14 * vai(t, .85, 1.05, 0, 1)); b.rotation_euler = (R(70), 0, R(80 + 14 * SEN(t * 24)))
        else: u = min(1, (t - 1.10) / .22); b.location = (.09 + .23 * u, -.72 + .27 * u, .36 + .30 * SEN(u * M.pi) + .06 * u + .012 * SEN(t * 20) * (u >= 1)); b.rotation_euler = (R(58), 0, R(80 - 80 * u + 9 * SEN(t * 16) * (u >= 1)))
        pe = vai(t, 1.75, 2.55, 0, 1); v['pernas'][1].rotation_euler = (R(-46 + 26 * pe), 0, 0); v['pernas'][1].location.z = .34 + .10 * (1 - pe)
    return pose


@cena('30', 48.59)
def c30():
    """Barata de gravata numa caixa de presente. X: não é presente."""
    dia((-.62, 2.34)); mesona(-.30, .62, 2.0); v = vo((0, .34, .02), 0, (0, -.6), (8, 0, 0), {1: [(.36, -.12, .80), (.40, -.28, .92), (.34, -.40, 1.06)], -1: [(-.36, -.12, .80), (-.40, -.28, .92), (-.34, -.40, 1.06)]}, 'reta'); v['raiz'].scale = (1.12,) * 3; g, T_ = presente((0, -.38, .64), 1.15); b = barata((0, 0, .26), (78, 0, 0), 1.45, g); lacinho(b, (0, -.03, -.015), '#E0243C', .9).rotation_euler = (R(-90), 0, 0); X = xis((.0, -1.0, 1.10), 1.25); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.18), 60, (0, -.4, 1.0)))
    def pose(t): C(t); k = cai(t, .22, .30); T_.location = (.10 * k, 0, .33 + .62 * k); T_.rotation_euler = (0, R(26 * k), 0); b.location.z = .02 + .30 * k; b.rotation_euler = (R(78), 0, R(9 * SEN(t * 15))); cab(v, 8 - 14 * vai(t, .40, .5, 0, 1), 0, 7 * SEN(t * 22) * (t > .5)); rosto(v, 0, -.6, .30 - .28 * vai(t, .36, .46, 0, 1)); surge(X, t, 1.50, .20, 1.25)
    return pose


@cena('31', 50.61)
def c31():
    """Lá fora é perigoso: olhos no escuro, e ele carregando a caça para casa."""
    mato(True); O_ = []
    for x, y, z, e in ((-.62, 1.0, .62, 1.0), (.70, 1.0, .74, .8), (.10, 1.2, .52, .7)): O_.append([bola('zol', (x + s * .075 * e, y - .22, z), (.052 * e, .02, .064 * e), emissao('#FFE36B', 1.3), seg=16) for s in (1, -1)] + [bola('zop', (x + s * .075 * e, y - .25, z), (.018 * e, .015, .040 * e), massa('#1A1520', digital=0), seg=12) for s in (1, -1)])
    gt = G((-1.2, -.35, .02), 90, 1.38, pose='empe', palp=.20); b = barata((0, 0, 0), e=1.35); pl = [area((0, -2.6, 1.0), (0, 0, .5), 1.0, 24, '#ffe2c0')]; C = Cam((0, (0, -4.8, 1.10), (0, 0, .92), 60, (0, -.3, .7)))
    def pose(t):
        C(t); x = -.92 + .74 * t; gt['raiz'].location = (x, -.35, .02); pas_gato(gt, t, 13, 22, 1); cab(gt, 4, 0, -30 * (int(t * 2.2) % 2)); rosto(gt, .5 * SEN(t * 5), 0, .12); h = x + .58; b.location = (h, -.37, .60 + .01 * SEN(t * 20)); b.rotation_euler = (R(72), 0, R(84 + 12 * SEN(t * 18)))
        for i, L in enumerate(O_): f = (t * .9 + i * .33) % 1 < .12; [_some(o, f) for o in L]
    return pose


@cena('32', 52.21)
def c32():
    """Em casa: caça na mantinha, ele relaxado do lado da vó."""
    dia((-.62, 2.32), True, (.42, .1, 2.10)); v = vo((.40, .34, .02), 0, pose='solto'); v['raiz'].scale = (2.2,) * 3; al = bolha('almf', [((-.30, -.40, .10), (.42, .30, .10)), ((-.30, -.40, .16), (.34, .24, .06))], massa('#E0243C'), .016, 6, None, mao=.008); co = coracao((-.30, -.72, .13), .9, '#FFF6E4'); gt = G((-.42, -.32, .16), 14, 1.38, palp=.45); b = barata((.02, -.60, .20), (0, 0, 30), 1.30); C = Cam((0, (0, -4.6, 1.05), (0, 0, .84), 62, (0, -.3, .7)))
    def pose(t): C(t); k = vai(t, .15, .5, 0, 1); rosto(gt, 0, -.1, .30 + .65 * k); cab(gt, 4 * k, 12 * k, 3 * SEN(t * 4)); gt['raiz'].scale = (1.38, 1.38, 1.38 * (1 + .015 * SEN(t * 7))); rabo_g(gt, t, 4); b.rotation_euler = (0, 0, R(30 + 8 * SEN(t * 17))); orelhas_g(gt, .25)
    return pose


@cena('33', 53.53)
def c33():
    dia(None); L = apelido('COFRE', 2.24, -.30, .360); g, P, W = cofre((-.12, .15, .08), 1.42); pt = pantufa(g, (0, -.02, .075), 1.9, vira=0); b = barata((0, .02, .27), (62, 0, 0), 1.0, g); gt = G((.62, -.40, .02), -24, 1.20, palp=.50); qp = quepe_g(gt); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.20), 60, (0, -.2, 1.0)))
    def pose(t): C(t); cair(L, t, .40, .040); a = vai(t, .55, .95, 1, 0); a = a if t < .95 else 0; P.rotation_euler = (0, 0, R(-118 * a)); W.rotation_euler = (0, 300 * R(1) * vai(t, .95, 1.2, 0, 1), 0); b.rotation_euler = (R(62), 0, R(12 * SEN(t * 20))); cab(gt, 0, 0, 0); rosto(gt, -.2 if t > .9 else -.6, 0, .50); g.location.x = -.12 + (.012 * SEN(t * 60) if .95 < t < 1.05 else 0)
    return pose


# ---------- 55 a 70 s: a padaria e a pegadinha ----------
def _no_sofa(noite=False, lum=None, e=1.12, hexa='#7A5BD0', x=0):
    """A vó sentada no sofá, manta no colo."""
    dia((-.62, 2.42) if not noite else (-.60, 2.36), noite, lum); sofa((0, .50, .02), 1.18, hexa, 1.60, alm=False); v = vo((x, .22, .12), 0, (0, 0), (0, 0, 0), {1: [(.36, -.06, .64), (.36, -.26, .60), (.24, -.36, .62)], -1: [(-.36, -.06, .64), (-.36, -.26, .60), (-.24, -.36, .62)]}, 'feliz'); v['raiz'].scale = (e,) * 3
    bolha('manta', [((x, -.16, .60), (.36, .26, .085)), ((x, -.40, .50), (.36, .10, .12)), ((x, -.44, .32), (.35, .07, .16)), ((x, -.44, .16), (.34, .07, .12))], massa('#12A5A0'), .018, 6, None, mao=.010); [fita('mfx', [(x - .33, -.522, z), (x, -.540, z), (x + .33, -.522, z)], .035, .014, massa('#FFF6E4', digital=0)) for z in (.40, .24)]; [setattr(o, 'hide_render', True) for q in v['pernas'].values() for o in q.children_recursive]; return v
@cena('34', 54.78)
def c34():
    """No colo da vó, amassando a manta."""
    v = _no_sofa(); gt = G((0, -.16, .64), -16, 1.05, palp=.75); C = Cam((0, (0, -4.7, 1.45), (0, 0, 1.12), 62, (0, -.2, 1.1)), (1.15, (.04, -3.3, 1.30), (.0, 0, 1.08), 62, (0, -.3, 1.0)))
    def pose(t): C(t); k = cai(t, .05, .32); gt['raiz'].location = (0, -.16, .64 + .55 * (1 - k)); amassa_pao(gt, t, 11, .050 * (t > .7)); gt['raiz'].rotation_euler = (0, R(2.5 * SEN(t * 11) * (t > .7)), R(-16)); cab(gt, 6, 0, 6 * SEN(t * 5.5)); rosto(gt, 0, 0, .55 + .38 * vai(t, .7, 1.0, 0, 1)); cab(v, 10, 0, 5 * SEN(t * 3)); rosto(v, 0, -.7, .36 + .3 * vai(t, .9, 1.2, 0, 1)); rabo_g(gt, t, 5, 8)
    return pose


@cena('35', 57.19)
def c35():
    """Os filhotes amassando a barriga da mãe."""
    dia(None, cor_='#F9D9DE'); bolha('almg', [((0, .10, .10), (.95, .55, .11))], massa('#5B9BD5'), .022, 6, None, mao=.012); mae = pinta_gato(G((0, .25, .16), 0, 2.05, palp=.80), '#F0A04B', '#C9702A'); F_ = [filhotinho((x, -.42, .20), vz, .80, palp=.9) for x, vz in ((-.28, 158), (.26, -160))]; pinta_gato(F_[1], '#E9D3B0', '#B98A5A'); H = [gota(None, (0, 0, 0), .045) for _ in range(4)]; C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.06), 60, (0, -.1, .9)))
    for o in H: o.data.materials.clear(); o.data.materials.append(massa('#FFFFFF', digital=0, brilho=.9))
    def pose(t):
        C(t); cab(mae, 14, 0, 8 * SEN(t * 2.2)); rosto(mae, 0, -.5, .72 + .2 * SEN(t * 3)); orelhas_g(mae, .25)
        for i, T in enumerate(F_): f = SEN(t * 11 + i * 2); T['raiz'].rotation_euler = (R(-3 + 3 * f), R(4 * f), R((158, -160)[i])); T['raiz'].location.z = .20 + .02 * abs(f); cab(T, 12 + 6 * f, 0, 0); rabo_g(T, t + i, 8, 14)
        for i, o in enumerate(H): u = (t * .7 + i / 4) % 1; o.location = ((-.62, .62, -.50, .52)[i], -.5, 1.0 + .7 * u); s = 1.3 * SEN(u * M.pi); o.scale = (max(.001, s),) * 3
    return pose


@cena('36', 59.59)
def c36():
    """Cresceu e não fechou a padaria."""
    dia((-.66, 2.05)); mesona(-.32, .66, 2.2); pl = vazio('fach', (.14, .50, 2.18)); tijolo('fcb', (0, 0, 0), (1.42, .07, .58), massa('#E0243C'), .05, pai=pl); letras('PADARIA', (0, -.045, .10), .250, massa('#FFF6E4', digital=0), FONTE, (90, 0, 0), .016, pl); letras('DO PETISCO', (0, -.045, -.155), .150, massa('#F4B92E', digital=0), FONTE, (90, 0, 0), .014, pl); gt = G((0, .02, .66), 0, 1.30, palp=.62); chapeu_padeiro(gt['cabeca'], .128, 1.05); A_ = [bracinho(gt, s, (s * .13, -.18, .22), (s * .085, -.34, .15)) for s in (1, -1)]; ms = bolha('msp', [((0, 0, .075), (.24, .13, .085)), ((.10, 0, .10), (.12, .10, .07))], massa('#F6E3BE', brilho=.4, sss=.3), .012, 6, None, mao=.012); ms.location = (0, -.48, .67); [pao_frances((x, y, .68), 1.15, (0, 0, g)) for x, y, g in ((-.62, -.30, 20), (.62, -.34, -14), (.72, -.10, 30), (-.74, -.08, -10))]; FR = particulas(12, [massa('#FFFFFF', digital=0)], .012, ((-.3, .3), (-.7, -.4), (.8, 1.2)), 5); C = Cam((0, (0, -4.8, 1.50), (0, 0, 1.36), 60, (0, -.2, 1.1)))
    def pose(t):
        C(t); f = SEN(t * 11); [setattr(o, 'rotation_euler', (R(-16 * max(0, f * (1, -1)[i])), 0, 0)) for i, o in enumerate(A_)]; ms.scale = (1 + .10 * f, 1, 1 - .16 * abs(f)); ms.rotation_euler = (0, 0, R(6 * f)); cab(gt, 8, 0, 6 * f); rosto(gt, 0, -.5, .62); gt['raiz'].rotation_euler = (0, R(3 * f), 0); [setattr(o, 'location', (x, y, .82 + .32 * ((t * 1.1 + f_) % 1))) for o, x, y, z, f_ in FR]
    return pose


@cena('37', 61.79)
def c37():
    """De barriga para cima: patinhas no ar, barriga branca brilhando."""
    dia((.60, 2.32)); tapete((0, -.2, .022)); T = barrigudo(.10, -.25, .04, 1.62); BR_ = [brilhinho((x, -.9, z), .12) for x, z in ((.10, 1.12), (.46, .98), (-.20, 1.20))]; C = Cam((0, (0, -4.6, 1.55), (0, 0, .66), 62, (0, -.3, .5)))
    def pose(t): C(t); k = cai(t, 0, .35); patas_ar(T, t, 7, 14 * k); T['raiz'].location.z = .04 + .425 * 1.62 + .30 * (1 - k); T['cabeca'].location.z = .04 + .150 * 1.62 + .30 * (1 - k); rosto(T, .1, .1, pisca(t, (.8,), .30)); cintila(BR_, t, 1.5, .15)
    return pose


@cena('38', 63.55)
def c38():
    """O Juninho encantado, as duas mãos descendo na barriga."""
    dia((-.62, 2.36)); J = juninho((.06, .42, .02), 0, (0, -.8), (18, 0, 0), {1: [(.30, -.20, .82), (.30, -.44, .74), (.20, -.60, .74)], -1: [(-.30, -.20, .82), (-.26, -.44, .74), (-.10, -.60, .74)]}, 'feliz', .02); J['raiz'].scale = (1.12,) * 3; T = barrigudo(.10, -.42, .02, 1.18); H = [coracao((0, 0, 0), 1) for _ in range(3)]; C = Cam((0, (0, -4.8, 1.45), (0, 0, .98), 60, (0, -.3, .8)))
    def pose(t):
        C(t); k = vai(t, .2, 1.45, 0, 1); patas_ar(T, t, 5, 9); rosto(T, .1, .5 * (t > .9), .30 if t < .95 else .52); J['raiz'].rotation_euler = (R(9 * k), 0, 0); [setattr(o, 'rotation_euler', (R(-16 * (1 - k)), 0, R(3 * SEN(t * 16)))) for o in J['bracos'].values()]; cab(J, 16, 0, 4 * SEN(t * 5)); rosto(J, 0, -.8, .02)
        for i, o in enumerate(H): u = (t * .8 + i / 3) % 1; o.location = ((-.34, .36, .10)[i], -.3, 1.45 + .55 * u); s = 1.2 * SEN(u * M.pi); o.scale = (max(.001, s),) * 3
    return pose


@cena('39', 65.07)
def c39():
    """Se arrependeu: o gato grudado no braço."""
    dia((-.62, 2.36)); J = juninho((-.22, .10, .02), 0, (.5, 0), (0, 0, 0), {1: [(.36, -.10, 1.00), (.50, -.18, 1.12), (.64, -.24, 1.20)], -1: UP[-1]}, 'feliz', 0); J['raiz'].scale = (1.08,) * 3; bj = bola('bcj', (0, -.215, -.095), (.062, .034, .070), massa('#7A1F2B', digital=0), J['cabeca'], seg=22); gt = G((0, 0, 0), 0, .95, palp=.10); A_ = [bracinho(gt, s, (s * .10, -.12, .44), (s * .05, -.14, .58)) for s in (1, -1)]; E_ = [estrela((0, 0, 0), .11, '#FFD23C', 5) for _ in range(4)]; L = letras('AAAI!', (-.30, -.5, 2.16), .30, massa('#E0243C', digital=0), FONTE, (86, -6, 0), .03); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.18), 60, (0, -.2, 1.1)))
    def pose(t):
        C(t); f = SEN(t * 24); J['raiz'].location = (-.24 + .02 * f, .10, .02 + .05 * abs(SEN(t * 12))); cab(J, -10, 8 * f, 10); rosto(J, .8, 0, 0); a = 9 * f; J['bracos'][1].rotation_euler = (0, R(-a), 0); gt['raiz'].location = (.42 + .02 * f, -.24, .60 + .06 * f); gt['raiz'].rotation_euler = (0, R(18 + 9 * f), R(-12)); cab(gt, -30, 0, 0); rosto(gt, 0, .2, .12); orelhas_g(gt, 1); bj.scale = (.062, .034, .060 + .014 * f); surge(L, t, .06, .18); L.location.x = -.30 + .012 * SEN(t * 50)
        for i, o in enumerate(E_): b = t * 9 + i * M.tau / 4; o.location = (.44 + .34 * CO(b), -.55, 1.12 + .22 * SE(b)); o.scale = (.11 * (.7 + .3 * SEN(t * 20 + i)),) * 3
    return pose


@cena('40', 66.07)
def c40():
    """Barriga de museu: cordão de isolamento e plaquinha."""
    dia(None, cor_='#E9DFF5'); prato('pdm', (0, -.05, .20), .88, .36, massa('#E0243C'), r2=.82, chanfro=.04); T = barrigudo(.10, -.10, .38, 1.36); po = [(-.80, -.62), (.80, -.62)]; [(prato('psb', (x, y, .05), .10, .05, ouro(), chanfro=.012), rolinho('psh', [(x, y, .05), (x, y, .40), (x, y, .74)], .024, ouro()), bola('pst', (x, y, .78), .050, ouro())) for x, y in po]; rolinho('cord', [(-.80, -.62, .70), (-.40, -.66, .54), (0, -.68, .49), (.40, -.66, .54), (.80, -.62, .70)], .032, massa('#8A1E2E', digital=.4)); pl = placa('NÃO MEXA', (0, -.74, .24), .150, .84, .25, '#FFF6E4', '#8A1E1E'); fo = [area((s * .7, -1.2, 2.6), (0, -.1, .6), .4, 26, '#fff0c8') for s in (1, -1)]; H = [coracao((0, 0, 0), 1) for _ in range(3)]; C = Cam((0, (0, -4.8, 1.55), (0, 0, .92), 60, (0, -.3, .8)), (1.81, (-.25, -3.0, 1.35), (-.20, 0, .72), 66, (-.3, -.2, .7)))
    def pose(t):
        C(t); q = t > 1.81; patas_ar(T, t, 3, 7); rosto(T, .1, .1, .40 if not q else .40 + .55 * vai(t, 1.95, 2.25, 0, 1)); pl.rotation_euler = (0, R(2 * SEN(t * 5)), 0)
        for i, o in enumerate(H): u = ((t - 1.9) * .8 + i / 3) % 1; s = 1.0 * SEN(u * M.pi) * q; o.location = (-.45 + .20 * i + .04 * SEN(u * 8), -.5, .92 + .45 * u); o.scale = (max(.001, s),) * 3; _some(o, s <= .01)
    return pose


@cena('41', 68.84)
def c41():
    """Armadilha: a barriga fofinha é a isca."""
    dia(None); L = apelido('PEGADINHA', 2.22, -.30, .270); g, A = ratoeira((.05, -.15, .30), 1.35, 0); g.rotation_euler = (R(24), 0, 0); tijolo('calco', (.05, .10, .17), (.80, .60, .30), massa('#A9623F'), .03); bolha('isca', [((0, -.24, .10), (.15, .13, .09)), ((.07, -.28, .11), (.08, .08, .07)), ((-.07, -.28, .11), (.08, .08, .07))], massa('#FBF3E6', digital=.8), .010, 6, g, mao=.012); PE_ = massa('#DDA27C', sss=.2); m = vazio('maoj', (0, 0, 0)); rolinho('mjb', [(-1.3, .1, .60), (-.60, .04, .28), (-.10, 0, .02)], .085, PE_, m, raios=[1.2, 1.05, .9]); bolha('mjm', [((0, 0, 0), (.10, .085, .055)), *[((.06, y, .0), (.19, y * 1.25, -.03), .027, .023) for y in (-.06, -.02, .02, .06)], ((.0, -.07, 0), (.07, -.13, -.01), .028, .024)], PE_, .008, 5, m, mao=0); E_ = estrela((.05, -.62, .72), .001, '#FFD23C', 9); TX = letras('TÁ!', (.42, -.7, 1.10), .26, massa('#E0243C', digital=0), FONTE, (86, 10, 0), .025); C = Cam((0, (0, -4.8, 1.55), (0, 0, 1.12), 60, (0, -.3, .8)))
    def pose(t):
        C(t); cair(L, t, .36, .028); b = .82; k = vai(t, .05, .70, 0, 1); f = max(0, min(1, (t - b) / .09)); A.rotation_euler = (R(-172 * (1 - f)), 0, 0); foge = vai(t, b - .05, b + .08, 0, 1); m.location = (-.55 + .42 * k - .62 * foge, -.62, .90 - .20 * k + .25 * foge); m.rotation_euler = (0, R(10 * k), R(4 * SEN(t * 18))); s = .42 * max(0, 1 - abs(t - b - .10) / .14); E_.scale = (max(.001, s),) * 3; _some(E_, s < .02); surge(TX, t, b + .06, .16)
    return pose


# ---------- 70 a 86 s: o olho que fecha devagar ----------
@cena('42', 70.29)
def c42():
    """Os dois debruçados no caderninho: uma página estranha."""
    dia((-.62, 2.36)); v = vo((-.36, .16, .02), 20, (.5, -.7), (10, 0, 0), 'cintura', 'reta'); J = juninho((.36, .12, .02), -16, (-.4, -.7), (12, 0, 0), {1: SEG[1], -1: SEG[-1]}, 'feliz', .10); cd = caderno((.10, -.58, .96), (-14, 0, -4), .92); C = Cam((0, (0, -4.7, 1.45), (0, 0, 1.16), 60, (0, -.1, 1.1)))
    def pose(t): C(t); k = vai(t, .45, .6, 0, 1); cab(J, 14, 14 * k, -10); cab(v, 12, -12 * k, 10); rosto(J, -.4, -.7, .04); rosto(v, .5, -.7, pisca(t, (.8,), .20)); cd.rotation_euler = (R(-14), R(9 * k), R(-4)); cd.location.z = .96 + .01 * SEN(t * 5)
    return pose


@cena('43', 71.66)
def c43():
    """Nada escrito. Só um olho, fechando."""
    dia(None); F = pagina(''); g, A, B_, C_ = r_olho(F, 0, .10, 1.42); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.24), 62, (0, .05, 1.2)))
    def pose(t):
        C(t); [_some(o, True) for o in (A, B_, C_)]
        if t < 1.72: _some(A, t < .95); desenha(A, t, .92, 1.30)
        elif t < 2.02: _some(B_, False)
        else: _some(C_, False)
    return pose


@cena('44', 74.14)
def c44():
    """De noite, ele olhando para a vó."""
    v = _no_sofa(True, (-.62, .0, 1.95), 1.05, x=-.18); gt = G((.52, -.05, .78), -42, 1.02, palp=.25); lv = vazio('livro', (-.18, -.36, .92), None, (-24, 0, 0)); [tijolo('lvc', (s * .13, 0, 0), (.25, .03, .32), massa('#E0243C'), .010, (0, 0, s * 12), lv) for s in (1, -1)]; C = Cam((0, (0, -4.7, 1.45), (0, 0, 1.12), 62, (0, -.1, 1.1)))
    def pose(t): C(t); cab(v, 12, 0, 4 * SEN(t * 2)); rosto(v, .2, -.7, pisca(t, (.8,), .36)); cab(gt, -2, 0, -24); rosto(gt, -.6, .1, .25); rabo_g(gt, t, 3, 8)
    return pose


def _close_gato(noite=True, **k):
    dia((.60, 2.36) if noite else (-.60, 2.36), noite, (-.62, .2, 2.05) if noite else None); gt = G((0, -.50, -.28), 0, 2.45, palp=.22); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.16), 64, (0, -.9, 1.0))); return gt, C
@cena('45', 75.66)
def c45():
    """A piscada bem devagar, de perto."""
    gt, C = _close_gato()
    def pose(t): C(t); q = lento(t, .12, .22, 1.18); rosto(gt, 0, 0, q); cab(gt, 3 * q, 5 * q, 0); orelhas_g(gt, .18 * q)
    return pose


@cena('46', 77.04)
def c46():
    """Ela achava que era sono: gorro, manta e um gato ofendido."""
    v = _no_sofa(True, (-.62, .0, 1.95), 1.05, x=-.24); gt = G((.40, -.20, .60), -10, 1.25, palp=.55); gorro(gt['cabeca'], 1.12); bolha('mantag', [((.40, -.34, .84), (.26, .17, .15)), ((.40, -.40, .70), (.29, .17, .14))], massa('#F2668B'), .014, 6, None, mao=.010); Z_ = zzz((.62, -.4, 1.5), 3, .15); br = v['bracos'][1]; C = Cam((0, (0, -4.6, 1.45), (0, 0, 1.18), 62, (0, -.2, 1.1)))
    def pose(t): C(t); sobe_z(Z_, t, (.50, -.45, 1.60)); s = SEN(t * 8); br.rotation_euler = (R(8 * s), 0, R(10)); cab(v, 6, 0, 26); rosto(v, .7, -.4, .45); k = vai(t, .55, .65, 0, 1); cab(gt, 4, 0, 8 * k); rosto(gt, -.1, 0, .92 - .50 * k)
    return pose


def _lab(): dia(None, cor_='#DDEFF2')
@cena('47', 78.35)
def c47():
    """Mas mediram: prancheta e óculos."""
    _lab(); J = juninho((0, .10, .02), 0, (0, 0), (0, 0, 0), {1: [(.36, -.14, .92), (.40, -.30, 1.10), (.34, -.40, 1.30)], -1: SEG[-1]}, 'feliz', .10); J['raiz'].scale = (1.15,) * 3; [rolinho('ocr', [(s * .066 + CO(a) * .062, -.225, .040 + SE(a) * .062) for a in [k * M.tau / 16 for k in range(16)]], .013, massa('#2B2733', digital=0), J['cabeca'], fechado=True) for s in (1, -1)]; pr = prancheta((-.10, -.60, 1.0), .82, (-10, 0, 6)); [risco([(-.15, .16 - .11 * k), (.16, .16 - .11 * k)], pr, .012, '#8A93A6') for k in range(4)]; lp = lapis((.36, -.48, 1.20), (0, 30, 0), 1.0); C = Cam((0, (0, -4.6, 1.45), (0, 0, 1.24), 60, (0, -.2, 1.2)))
    def pose(t): C(t); s = SEN(t * 22); lp.location = (.30 + .03 * s, -.60, 1.12 + .02 * SEN(t * 31)); cab(J, 5, 0, 6 * vai(t, .3, .4, 0, 1)); rosto(J, .1, -.2 + .2 * (t > .35), .10)
    return pose


@cena('48', 79.11)
def c48():
    """A pessoa pisca devagar."""
    _lab(); J = juninho((0, -.35, -1.22), 0, (0, 0), (0, 0, 0), None, 'feliz', .10); J['raiz'].scale = (2.05,) * 3; C = Cam((0, (0, -4.6, 1.32), (0, 0, 1.18), 62, (0, -.8, 1.1)))
    def pose(t): C(t); q = lento(t, .30, .10, 1.12); rosto(J, 0, 0, q); cab(J, 4 * q, 0, 0)
    return pose


@cena('49', 80.63)
def c49():
    """O gato chega mais perto: três marcas no chão."""
    _lab(); fx = tijolo('fita', (0, -.52, .03), (2.0, .16, .012), massa('#F4B92E', digital=0), .003, torto=0); [tijolo('ftm', (-.9 + .1 * k, -.58, .038), (.008, .05 if k % 5 else .10, .006), massa('#2B2733', digital=0), 0, torto=0, cortes=0) for k in range(19)]; PL = [placa(tx, (x, -.12, .17), .19, .27, .27, '#FFF6E4', '#E0243C') for tx, x in (('3', -.62), ('2', -.14), ('1', .30))]; J = juninho((.78, .05, .02), -48, (-.4, -.5), (12, 0, 0), None, 'feliz', .20); J['raiz'].scale = (1.12,) * 3; gt = G((-1.0, -.45, .02), 84, 1.32, pose='empe', palp=.30); C = Cam((0, (0, -4.8, 1.15), (0, 0, .92), 60, (0, -.3, .8)))
    def pose(t): C(t); k = vai(t, .02, 1.25, 0, 1); x = -.98 + 1.06 * k; gt['raiz'].location = (x, -.46, .02); pas_gato(gt, t, 14, 24, 1 if t < 1.22 else .001); cab(gt, -8, 0, 6); rosto(gt, .3, .3, lento(t, .25, .30, .9)); cab(J, 14, 0, 0); rosto(J, -.4, -.6, lento(t, 0, .20, .9))
    return pose


@cena('50', 82.11)
def c50():
    dia(None, cor_='#F9D9DE'); L = apelido('BEIJO|DE LONGE', 2.14, -.30, .290); v = vo((-.46, .05, .02), 38, (.4, 0), pose='cintura', boca='feliz'); v['raiz'].scale = (1.06,) * 3; prato('banq', (.52, -.10, .33), .22, .62, massa('#7A5BD0'), r2=.20, chanfro=.03); gt = G((.52, -.10, .64), -40, 1.05, palp=.9); B_ = [coracao((0, 0, 0), 1, c) for c in ('#E0243C', '#F2668B', '#E0243C')]; C = Cam((0, (0, -4.8, 1.42), (0, 0, 1.32), 60, (0, -.1, 1.1)))
    def pose(t):
        C(t); cair(L, t, .44, .026); rosto(gt, -.3, 0, lento(t, -.1, .42, 1.0)); rosto(v, .4, 0, lento(t, .55, .30, .95)); cab(v, 0, 0, 8); cab(gt, 0, 0, -8)
        for i, o in enumerate(B_): u = (t - .10 - .32 * i) / .85; w = 0 < u < 1; o.location = (.34 - .62 * max(0, u), -.55, 1.18 + .22 * SEN(max(0, min(1, u)) * M.pi)); s = 1.7 * SEN(max(0, min(1, u)) * M.pi) ** .6 if w else 0; o.scale = (max(.001, s),) * 3; _some(o, not w)
    return pose


@cena('51', 83.60)
def c51():
    """A vó ri de sacudir."""
    dia((-.62, 2.36)); v = vo((0, .05, .02), 0, (0, .2), (-10, 0, 0), CINT, 'feliz'); v['raiz'].scale = (1.25,) * 3; bcv = bola('bcv', (0, -.230, -.128), (.062, .030, .040), massa('#7A1F2B', digital=0), v['cabeca'], seg=22); [setattr(o, 'hide_render', True) for o in v['cabeca'].children if o.name.startswith('bocav')]; C = Cam((0, (0, -4.7, 1.45), (0, 0, 1.20), 60, (0, -.1, 1.2)))
    def pose(t): C(t); f = SEN(t * 26); v['raiz'].location.z = .02 + .02 * abs(f); cab(v, -12 + 3 * f, 0, 5 * SEN(t * 9)); rosto(v, 0, 0, .90); bcv.scale = (.062, .030, .036 + .010 * f)
    return pose


@cena('52', 84.53)
def c52():
    """O interesseiro: guardanapo no pescoço, montanha de ração."""
    dia((-.62, 2.36)); mesona(-.42, .52, 2.0); gt = G((0, .08, .42), 0, 1.50, palp=.05); guardanapo(gt['raiz'], (0, -.150, .335), 1.15); tg = tigela((0, -.46, .53), 1.75, hexa='#5B9BD5', graos=40); GF = vazio('garf', (-.56, -.40, .92)); rolinho('gfc', [(0, 0, -.22), (0, 0, .10)], .020, inox(), GF); [rolinho('gfd', [(x, 0, .10), (x, 0, .26)], .013, inox(), GF) for x in (-.05, 0, .05)]; tijolo('gfb', (0, 0, .10), (.13, .03, .035), inox(), .010, pai=GF); FC = vazio('faca', (.56, -.40, .92)); rolinho('fcc', [(0, 0, -.22), (0, 0, .04)], .024, massa('#E0243C', digital=0), FC); tijolo('fcl', (0, 0, .17), (.07, .016, .27), inox(), .012, pai=FC, torto=0); li = linguinha(gt); C = Cam((0, (0, -4.7, 1.45), (0, 0, 1.20), 60, (0, -.3, 1.0)))
    def pose(t): C(t); s = SEN(t * 12); GF.location.z = .92 + .05 * max(0, s); FC.location.z = .92 + .05 * max(0, -s); cab(gt, 10, 0, 0); rosto(gt, 0, -.85 if t > .5 else 0, .02); k = .9 < t < 1.6; li.hide_render = not k; li.scale = (1, 1, 1 + .2 * SEN(t * 18)); orelhas_g(gt, 0)
    return pose


# ---------- 86 a 101 s: a última página ----------
@cena('53', 86.49)
def c53():
    """A folha vira por cima da câmera: a última página."""
    dia(None); F = pagina('ÚLTIMA PÁGINA'); J = juninho((.0, .55, .02), 0, (0, -.5), (12, 0, 0), None, 'feliz', .06); J['raiz'].location.z = .92; pv = vazio('vira', (0, -.030, .86), F); tijolo('vfo', (0, 0, -.86), (1.29, .012, 1.71), massa('#FFFBEF', digital=.15, mancha=.02), .006, pai=pv, torto=0); [tijolo('vfl', (0, -.008, -.30 - .125 * k), (1.25, .004, .007), massa('#A9CFEA', digital=0), 0, pai=pv, torto=0, cortes=0) for k in range(11)]; ro = r_olho(vazio('ro', (0, 0, -.76), pv), 0, 0, 1.42); [_some(o, True) for o in ro[1:3]]; C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.32), 60, (0, .05, 1.2)))
    def pose(t): C(t); u = vai(t, .55, 1.30, 0, 1); pv.rotation_euler = (R(-178 * u), 0, 0); _some(pv, u >= .995); [_some(o, True) for o in ro[1:3]]; cab(J, 14 - 6 * u, 0, 0); rosto(J, 0, -.6, .06)
    return pose


@cena('54', 88.65)
def c54():
    """O filhote sozinho numa sala enorme e estranha."""
    dia(None, cor_='#A9BBD6'); quina = [tijolo('cxm', (x, .9, h / 2), (w, .5, h), massa('#8294B5'), .03) for x, w, h in ((-.86, .50, 1.75), (.90, .46, 2.15))]; F_ = filhotinho((0, -.10, .02), 0, .52, palp=.0); som = [letras('?', (0, 0, 0), .22, massa('#FFFFFF', digital=0), FONTE, (86, 0, 0), .02) for _ in range(2)]; C = Cam((0, (0, -5.6, 2.35), (0, 0, .92), 50, (0, -.1, .4)), (1.15, (0, -3.0, .72), (0, 0, .46), 62, (0, -.2, .4)))
    def pose(t): C(t); x = SEN(t * 4); cab(F_, -6, 0, 34 * x); rosto(F_, .7 * x, .3, 0); orelhas_g(F_, .75); F_['raiz'].location.x = forca(t, 55, .004); [(surge(o, t, 1.35 + .3 * i, .2), setattr(o, 'location', ((-.24, .25)[i], -.3, (.86, .92)[i]))) for i, o in enumerate(som)]
    return pose


@cena('55', 90.93)
def c55():
    """A pessoa dele entra: o filhote corre."""
    dia(None, cor_='#A9BBD6'); tijolo('cxm', (-.86, .9, .88), (.50, .5, 1.75), massa('#8294B5'), .03); v = vo((.34, .20, .02), -12, (-.3, -.7), (14, 0, 0), 'cintura', 'feliz'); v['raiz'].scale = (1.42,) * 3; F_ = filhotinho((-.9, -.40, .02), 62, .70, palp=.0); C = Cam((0, (0, -4.9, 1.30), (0, 0, 1.02), 60, (0, 0, .9)))
    def pose(t): C(t); k = vai(t, .05, .62, 0, 1); u = (t * 5) % 1; F_['raiz'].location = (-.95 + .90 * k, -.40, .02 + .16 * 4 * u * (1 - u) * (k < 1)); cab(F_, -22, 0, -10); rosto(F_, .3, .6, .0 if k < 1 else .85); orelhas_g(F_, 0); rabo_g(F_, t, 12, 16); cab(v, 16, 0, 0); rosto(v, -.3, -.8, .20)
    return pose


@cena('56', 91.97)
def c56():
    """Sessenta e quatro em cada cem: cem carinhas, sessenta e quatro acendem."""
    dia(None); q = tijolo('pnl', (0, .30, 1.28), (1.52, .06, 1.62), massa('#2D5FA8', digital=.3), .05); Q_ = []; A_, B_ = massa('#F4B92E', digital=0, brilho=.7), massa('#6F8FC4', digital=0)
    for k in range(100): i, j = k % 10, k // 10; g = vazio('crn', (-.63 + .14 * i, .24, 1.96 - .145 * j)); a = bolha('cra', [((0, 0, 0), (.050, .022, .044)), *[((s * .032, 0, .030), (s * .038, 0, .066), .018, .005) for s in (1, -1)]], B_, .010, 2, g, mao=0); b = bpy.data.objects.new('crb', a.data.copy()); bpy.context.collection.objects.link(b); b.parent = g; b.data.materials.clear(); b.data.materials.append(A_); b.scale = (1.12, 1.4, 1.12); Q_.append((a, b))
    N_ = letras('64', (0, -.62, 1.16), .80, massa('#FFFFFF', digital=0), FONTE, (88, 0, 0), .05); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.26), 60, (0, .1, 1.2)))
    def pose(t): C(t); n = int(64 * max(0, min(1, (t - .05) / .85))); [(_some(a, i < n), _some(b, i >= n)) for i, (a, b) in enumerate(Q_)]; surge(N_, t, .52, .26)
    return pose


def _mar(noite=False):
    """Mar de massinha: céu, ondas em faixas que balançam."""
    limpar(); PARES.clear(); de_noite(False); tijolo('parede', (0, 2.6, 1.9), (7, .2, 5.6), massa('#F9D7A8', digital=.25, escala=.5, mancha=.05, brilho=.3), .02, torto=.004, cortes=6); tijolo('chao', (0, .6, -.10), (6.4, 5.0, .10), massa('#2F8FC4', digital=.6, brilho=.7), .01, torto=.004, cortes=6); luz(False); bola('solp', (.55, 2.45, 1.55), (.42, .03, .42), emissao('#FFC24A', 1.0)); nuvem(-.62, 2.3, 2.45, .8); O = []
    for i, (y, z, c) in enumerate(((1.6, .16, '#3FA9DC'), (.9, .12, '#2F9BD0'), (-.15, .06, '#3FA9DC'), (-.95, .0, '#5BBCE6'))): O.append(rolinho('ondm', [(-2.4 + .2 * k, y, z + .045 * SEN(k * 1.6)) for k in range(25)], .13, massa(c, digital=.5, brilho=.7)))
    return O
def balanca_mar(O, t): [setattr(o, 'location', (.14 * SEN(t * 2.2 + i * 1.7), 0, .025 * SEN(t * 3.1 + i))) for i, o in enumerate(O)]
@cena('57', 93.53)
def c57():
    """Porto seguro: a vó é o farol e o filhote chega de barquinho de papel."""
    O = _mar(); farol((.34, .45, .0), 1.0); v = vo((.34, .45, .98), -10, (-.3, -.4), (8, 0, 0), 'cintura', 'feliz'); v['raiz'].scale = (.92,) * 3; fh = [tijolo('facho', (0, 0, 0), (1.6, .01, .10 + .10 * k), vidro('#FFF1B0', .22, 1), .004, torto=0, cortes=0) for k in range(2)]; [setattr(o, 'visible_shadow', False) for o in fh]; b = barquinho((0, 0, 0), 1.15, 14); F_ = filhotinho((0, 0, .03), 6, .50, palp=.0); F_['raiz'].parent = b; C = Cam((0, (0, -5.4, 1.55), (0, 0, 1.22), 54, (0, -.1, 1.0)))
    def pose(t):
        C(t); balanca_mar(O, t); k = vai(t, 0, 1.75, 0, 1); b.location = (-1.05 + .72 * k, -.55, .10 + .03 * SEN(t * 4)); b.rotation_euler = (R(2 * SEN(t * 3)), R(5 * SEN(t * 4)), R(14)); cab(F_, -16, 0, 14); rosto(F_, .4, .6, .0); a = 14 * SEN(t * 1.8); [(setattr(o, 'location', (.34 - .85 * CO(R(a)), .30, 2.02 + .85 * SEN(R(a)))), setattr(o, 'rotation_euler', (0, R(a), 0))) for o in fh]; cab(v, 10, 0, -10); rosto(v, -.4, -.6, pisca(t, (1.1,), .30)); v['bracos'][1].rotation_euler = (0, 0, 0)
    return pose


@cena('58', 95.70)
def c58():
    """Bebê de gente e filhote de gato: empate técnico."""
    dia(None, cor_='#F9D9DE'); [prato('pdb', (x, -.10, h / 2), .36, h, massa(c), r2=.34, chanfro=.03) for x, h, c in ((-.40, .44, '#5B9BD5'), (.40, .42, '#F4B92E'))]; B = bebe((-.40, -.12, .44), 8, 1.28); F_ = filhotinho((.40, -.12, .42), -8, .92, palp=.25); N1, N2 = letras('65', (-.40, -.30, 1.76), .46, massa('#2D7FC1', digital=0), FONTE, (86, 0, 0), .04), letras('64', (.40, -.30, 1.76), .46, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .04); C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.18), 60, (0, -.2, 1.0)))
    def pose(t): C(t); surge(N2, t, .05, .2); surge(N1, t, 1.24, .24); k = vai(t, .55, .7, 0, 1) - vai(t, 1.55, 1.7, 0, 1); cab(B, 0, 0, 34 * k); cab(F_, 0, 0, -34 * k); rosto(B, .6 * k, 0, pisca(t, (.4, 1.4), .10)); rosto(F_, -.6 * k, 0, pisca(t, (.9,), .25)); [setattr(o, 'rotation_euler', (0, R(s * -14 * max(0, SEN(t * 11))), 0)) for s, o in B['bracos'].items()]; B['chupeta'].location.y = -.195 + .010 * SEN(t * 14); rabo_g(F_, t, 7, 12)
    return pose


@cena('59', 97.83)
def c59():
    """O Juninho lê e para."""
    dia((-.62, 2.36)); J = juninho((0, -.20, -.62), 0, (0, -.7), (12, 0, 0), {1: SEG[1], -1: SEG[-1]}, 'feliz', .10); J['raiz'].scale = (1.62,) * 3; cd = caderno((0, -1.02, .86), (-14, 0, 0), 1.10); C = Cam((0, (0, -4.6, 1.45), (0, 0, 1.24), 62, (0, -.6, 1.2)))
    def pose(t): C(t); x = -.6 + 1.2 * ((t * 1.4) % 1); k = vai(t, .85, 1.0, 0, 1); cab(J, 12 - 12 * k, 0, 0); rosto(J, x * (1 - k), -.75 * (1 - k), .10 - .08 * k)
    return pose


@cena('60', 99.07)
def c60():
    """A gata grande é a minha casa."""
    dia(None); F = pagina(''); h = r_casa(F, 0, .22, 1.18); g = r_gata(F, -.10, .02, .62); m = r_gatinho(F, .28, -.16, .62); L1 = letras('A GATA GRANDE', (0, -.022, -.52), .150, massa('#E0243C', digital=0), FONTE, (90, 0, 0), .012, F); L2 = letras('É A MINHA CASA', (0, -.022, -.71), .150, massa('#E0243C', digital=0), FONTE, (90, 0, 0), .012, F); co = coracao((.42, -.25, 1.98), .001); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.24), 62, (0, .05, 1.2)))
    def pose(t): C(t); desenha(g, t, -.2, .35); surge(L1, t, .16, .24); desenha(m, t, .5, .85); surge(L2, t, .92, .24); desenha(h, t, 1.02, 1.42); k = cai(t, 1.48, .3); s = 1.6 * k * (1 + .08 * SEN(t * 12)); co.scale = (max(.001, s),) * 3; _some(co, k <= 0)
    return pose


# ---------- 101 a 112 s: a piscada de volta, e o relatório recomeça ----------
@cena('61', 101.15)
def c61():
    """A vó, de olho molhado, procurando."""
    dia((-.62, 2.36)); v = vo((0, -.20, -.36), 0, (0, 0), (0, 0, 0), {1: SEG[1], -1: SEG[-1]}, 'feliz'); v['raiz'].scale = (1.50,) * 3; cd = caderno((0, -.98, .90), (-10, 0, 4), .92); gs = [gota(v['cabeca'], (s * .110, -.226, -.040), .016) for s in (1, -1)]; C = Cam((0, (0, -4.7, 1.45), (0, 0, 1.22), 62, (0, -.5, 1.2)))
    def pose(t): C(t); a = -26 * vai(t, .15, .4, 0, 1) + 54 * vai(t, .75, 1.0, 0, 1); cab(v, 0, 0, a); rosto(v, a / 40, 0, pisca(t, (.6,), .16)); [setattr(o, 'location', (0, 0, -.05 * ((t * .7 + i * .4) % 1))) for i, o in enumerate(gs)]
    return pose


@cena('62', 102.67)
def c62():
    """Ele no canto, meio escondido atrás do sofá, olhando."""
    dia((-.60, 2.30)); s_ = sofa((-.62, .10, .02), 1.30, larg=1.40, alm=False); gt = G((.42, .30, .02), -10, 1.62, palp=.10); C = Cam((0, (0, -4.7, 1.25), (0, 0, 1.02), 62, (0, .1, 1.0)), (.92, (.18, -3.1, 1.20), (.24, 0, 1.02), 62, (.3, 0, 1.0)))
    def pose(t): C(t); k = vai(t, .05, .40, 0, 1); gt['raiz'].location.x = .16 + .22 * k; cab(gt, 0, 9 * k, 0); rosto(gt, -.1, .05, .10); rabo_g(gt, t, 3); orelhas_g(gt, .1)
    return pose


@cena('63', 104.33)
def c63():
    """Ela pisca devagar."""
    dia((-.60, 2.40)); v = vo((0, -.40, -.98), 0, (0, 0), (0, 0, 0), 'solto', 'feliz'); v['raiz'].scale = (2.0,) * 3; C = Cam((0, (0, -4.6, 1.35), (0, 0, 1.20), 62, (0, -.9, 1.2)))
    def pose(t): C(t); q = lento(t, .06, .20, 1.10); rosto(v, 0, 0, q); cab(v, 4 * q, 0, 3 * q)
    return pose


@cena('64', 105.55)
def c64():
    """Ele pisca de volta."""
    gt, C = _close_gato(False)
    def pose(t): C(t); q = lento(t, .06, .22, 1.05); rosto(gt, 0, 0, q); cab(gt, 3 * q, 6 * q, 0); orelhas_g(gt, .18 * q)
    return pose


@cena('65', 106.71)
def c65():
    """E anotou, escondendo o caderninho."""
    dia((-.60, 2.30)); gt = G((0, -.15, .02), 0, 1.95, palp=.45); cd = caderno((-.10, -.85, .62), (-10, 0, 6), 1.05); W = vazio('mescreve', (.26, -.76, .96)); bolha('mem', [((0, 0, 0), (.095, .085, .082)), ((.02, .08, -.04), (.06, .30, -.16), .080, .090)], massa('#FBF3E6'), .011, 5, W, mao=0); lapis((-.07, -.03, -.15), (0, 26, 0), .95, W); C = Cam((0, (0, -4.6, 1.20), (0, 0, 1.02), 62, (0, -.4, 1.0)))
    def pose(t): C(t); W.location = (.26 + .03 * SEN(t * 28), -.76, .96 + .014 * SEN(t * 41)); cab(gt, 14, 0, 0); rosto(gt, .9 if t < .36 else -.9, 0, .48); orelhas_g(gt, .3)
    return pose


@cena('66', 107.42)
def c66():
    """A família inteira pisca devagar para você."""
    dia((0, 2.42)); v = vo((-.34, .28, .02), 6, pose='solto', boca='feliz'); v['raiz'].scale = (1.12,) * 3; J = juninho((.36, .30, .02), -6, palp=.10); J['raiz'].scale = (1.12,) * 3; d = caramelo((.40, -.62, .02), -8, palp=(.12, .12), boca='feliz'); d['raiz'].scale = (.98,) * 3; gt = G((-.36, -.58, .02), 8, 1.10, palp=.22); C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.02), 60, (0, -.2, .9)))
    def pose(t): C(t); [rosto(T, 0, 0, lento(t, a, n, 1.05)) for T, a, n in ((gt, .30, .22), (v, .50, .25), (J, .62, .10), (d, .74, .12))]; [cab(T, 3 * SEN(t * 2 + i), 0, 2 * SEN(t * 1.7 + i)) for i, T in enumerate((gt, v, J, d))]; rabo_g(gt, t); rabo(d, t)
    return pose


@cena('67', 109.55)
def c67():
    """A parede de fotos da família, com uma moldura esperando você."""
    dia(None); M_ = [moldura_foto((x, 1.28, z), e, c, f, n) for x, z, e, c, f, n in ((-.52, 2.12, .92, '#12A5A0', '#F9D9DE', 'VÓ'), (.52, 2.12, .92, '#E0243C', '#D9EFC4', 'BISCOITO'), (-.60, 1.22, .92, '#7A5BD0', '#FFE7A0', 'PETISCO'))]; a = vo((0, 0, 0), 0, pose='solto', boca='feliz'); a['raiz'].scale = (.44,) * 3; a['raiz'].location = (-.52, 1.12, 1.62); b = caramelo((0, 0, 0), 0, boca='feliz'); b['raiz'].scale = (.52,) * 3; b['raiz'].location = (.52, 1.10, 1.84); g_ = G((-.60, 1.10, .96), 0, .60, palp=.4)
    V_ = moldura_foto((.36, 1.10, 1.16), 1.35, '#F4B92E', '#BFE6F2', 'VOCÊ'); sl = massa('#5B8FB0', digital=0); bola('slc', (0, -.045, .06), (.105, .020, .125), sl, V_); bolha('slt', [((0, -.045, -.20), (.18, .018, .10))], sl, .010, 4, V_, mao=0); BR_ = [brilhinho((x, .4, z), .12) for x, z in ((.02, 1.62), (.72, 1.58), (.74, .86))]; C = Cam((0, (0, -4.0, 1.62), (0, 0, 1.52), 62, (0, 1.1, 1.5)))
    def pose(t): C(t); k = cai(t, .10, .34); V_.scale = (1.35 * (.80 + .20 * k),) * 3; V_.rotation_euler = (0, R(5 * SEN(t * 7) * (1 - min(1, t))), 0); cintila(BR_, t, 1.8, .15); rosto(a, .2, -.2, .2); rosto(b, -.2, -.3, .1); rosto(g_, .4, 0, .4)
    return pose


@cena('68', 110.63)
def c68():
    """"Porque…" = o mesmo escritório, um instante antes do começo."""
    pose = _mesa01(); d = round(FIM * FPS) / FPS - round(110.63 * FPS) / FPS; B = botao_insc((0, -1.05, 2.02), .92)
    def p(t): pose(t - d); k = cai(t, .04, .24) * (1 - vai(t, .92, 1.10, 0, 1)); B.scale = (max(.001, .92 * k * (1 - .06 * max(0, SEN(t * 12)))),) * 3; _some(B, k <= .01)
    return p
