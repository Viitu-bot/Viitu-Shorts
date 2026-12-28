"""Peças do vídeo do peixe (bv006): o Galã (betta), aquário de vidro limpo, fundo do aquário, esponja-prédio, faxineiras (bactérias do bem), cloro, amônia, ninho de bolhas."""
from pecas_galinha import *
from pecas_galinha import _some
AZ, AZC, VERM, ROSAF = '#2C56D8', '#7DB2FF', '#DE2440', '#FF7F93'
AGUAF, AGUAE = '#8FDDF2', '#58BEE0'
CORES_G = dict(gala=(AZ, AZC, VERM, ROSAF), doente=('#93A5C0', '#C3CFDF', '#B99AA2', '#D9C3C8'), rival=('#2B2733', '#6A6478', '#F4A91E', '#FFD970'))


def vidro(hexa='#E4F8FF', k=.03, passa=.94, branco=False):
    """Vidro/água de massinha: deixa ver atrás, pinta de leve e não faz chuvisco (só passa a luz e soma um tom)."""
    n_ = 'vidro_%s_%s_%s_%d' % (hexa, k, passa, branco); m = bpy.data.materials.get(n_)
    if m: return m
    m = bpy.data.materials.new(n_); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); c = cor(hexa); t = n.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (passa, passa, passa, 1) if branco else (c[0] * passa, c[1] * passa, c[2] * passa, 1); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = c; e.inputs[1].default_value = k
    a = n.new('ShaderNodeAddShader'); s = n.new('ShaderNodeOutputMaterial'); l = m.node_tree.links; l.new(t.outputs[0], a.inputs[0]); l.new(e.outputs[0], a.inputs[1]); l.new(a.outputs[0], s.inputs[0]); return m
def lamina(nome, loc, tam, mat, pai=None, rot=(0, 0, 0)):
    """Placa fina que não faz sombra (vidro, água)."""
    o = tijolo(nome, loc, tam, mat, .001, rot, pai, torto=0, cortes=0); o.visible_shadow = False; return o


# ---------- o Galã ----------
def petala(pai, L, w, m, m2, ang=0, loc=(0, 0, 0), fino=.34):
    """Um pedaço de nadadeira: gota achatada de duas cores, presa pela ponta de baixo (gira no próprio pé)."""
    q = vazio('pet', loc, pai, (0, ang, 0)); o = bolha('ptf', [((0, 0, .02), (0, 0, L * .62), w * .42, w), ((0, 0, L * .62), (0, 0, L * .90), w, w * .52), ((w * .42, 0, L * .84), w * .42), ((-w * .42, 0, L * .80), w * .42)], m, .011, 4, q, mao=0); o.scale = (1, fino, 1)
    for k in (-1, 0, 1): rolinho('ptr', [(k * w * .10, -w * fino * .62, L * .12), (k * w * .36, -w * fino * 1.02, L * .50), (k * w * .52, -w * fino * .80, L * .86)], w * .085, m2, q, raios=[.5, 1, .55])
    return q
def betta(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), palp=.26, boca='reta', cor_='gala', e=1.0, pai=None, deitado=0, topete=True):
    """Peixe betta de frente (boca para -Y): cauda em leque atrás, topete, sobrancelha grossa. As nadadeiras do lado são as mãos (T['asas'])."""
    c0, c1, f0, f1 = CORES_G[cor_]; P_, V_, F_, G_ = massa(c0, digital=.5, brilho=.6), massa(c1, digital=.4, brilho=.6), massa(f0, digital=.3, brilho=.6), massa(f1, digital=0, brilho=.65); F2 = massa(f0, digital=.3, brilho=.6, mancha=.12)
    z = vazio('betta', loc, pai, (0, deitado, vira), e); c = vazio('bttronco', (0, 0, 0), z)
    cp = bolha('btcorpo', [((0, .06, 0), (.150, .235, .170)), ((0, .20, .005), (0, .40, .015), .115, .058)], P_, .012, 8, c, mao=.006); bolha('btbar', [((0, .02, -.060), (.128, .200, .118))], V_, .012, 6, c, mao=0)
    RB = vazio('btrabo', (0, .36, .02), c); CA = [petala(RB, L, .088, F_ if k % 2 == 0 else F2, G_, a, (0, .012 * abs(k - 4), 0)) for k, (a, L) in enumerate(((-128, .44), (-98, .52), (-66, .58), (-33, .60), (0, .62), (33, .60), (66, .58), (98, .52), (128, .44)))]
    VE = [petala(c, .34, .036, F_, G_, 180 - s * 14, (s * .050, -.02, -.120), .5) for s in (1, -1)]
    AS = {}
    for s in (1, -1): g = AS[s] = vazio('asa', (s * .138, -.020, -.020), c); petala(g, .22, .062, F_, G_, s * 112, (0, 0, 0), .38)
    h = vazio('cabeca', (0, -.110, .015), c, cabeca); T = dict(raiz=z, tronco=c, cabeca=h, olhos=[], palp=[], asas=AS, cauda=CA, rabo=RB, ventre=VE, corpo=cp, bocas={}, sobr=[])
    bolha('btcab', [((0, .02, .01), (.158, .150, .152)), *[((s * .070, -.055, -.042), (.074, .072, .060)) for s in (1, -1)]], P_, .0115, 8, h, mao=.004); bolha('btqx', [((0, -.080, -.062), (.078, .056, .042))], V_, .009, 5, h, mao=0)
    LB = massa('#F59AAA' if cor_ != 'doente' else '#D9B9BF', digital=0, brilho=.8)
    for nome, pts, fe in (('reta', [(-.036, -.128, -.052), (0, -.140, -.050), (.036, -.128, -.052)], False), ('feliz', [(-.050, -.118, -.040), (-.022, -.140, -.064), (.022, -.140, -.064), (.050, -.118, -.040)], False), ('triste', [(-.040, -.124, -.074), (-.016, -.142, -.052), (.016, -.142, -.052), (.040, -.124, -.074)], False), ('o', [(CO(a) * .026, -.142, -.056 + SI(a) * .030) for a in [k * math.tau / 12 for k in range(12)]], True)):
        o = rolinho('btb_' + nome, pts, .0155 if not fe else .0135, LB, h, fechado=fe); T['bocas'][nome] = o; o.hide_render = nome != boca
    for s in (1, -1):
        ex = (s * .076, -.098, .052); ol = olho('ob%d' % s, ex, .066, h, mira, iris='#7A4A12' if cor_ != 'rival' else '#8A1E1E', pupila=.66); T['olhos'].append(ol); T['palp'].append(palpebra('pb%d' % s, ex, (.067, .062, .074), P_, h, palp[(1 - s) // 2] if isinstance(palp, (tuple, list)) else palp, s * 5)); PARES.append((ol, T['palp'][-1]))
        q = vazio('sobr', (s * .078, -.150, .142), h); rolinho('sbp', [(-.042, .008, -.004 * s), (0, -.006, .012), (.042, .008, .004 * s)], .0145, massa('#1E2C6E' if cor_ == 'gala' else '#5C6B86' if cor_ == 'doente' else '#F4A91E', digital=0), q, raios=[.7, 1.1, .7]); T['sobr'].append(q)
        bola('btgu', (s * .148, .040, -.030), (.014, .050, .066), V_, c, rot=(0, 0, s * 8), seg=20)
    if topete:
        TP = T['topete'] = vazio('topete', (0, -.02, .140), h); bolha('btop', [((-.055, -.03, .010), (.050, -.05, .055), .046, .054), ((.050, -.05, .055), (.020, -.055, .105), .046, .032), ((0, .06, .01), (.0, .10, .05), .050, .030)], F_, .009, 5, TP, mao=0); rolinho('btof', [(-.060, -.075, .018), (.030, -.098, .050), (.062, -.080, .090)], .0085, G_, TP, raios=[.5, 1, .5])
    return T
def nada(T, t, v=5, a=10, amp=.018, base=None):
    """Nada parado: a cauda ondula pétala por pétala, o corpo sobe e desce."""
    A0 = (-128, -98, -66, -33, 0, 33, 66, 98, 128)
    for k, q in enumerate(T['cauda']): q.rotation_euler = (R(8 * SI(t * v + k * .7)), R(A0[k] + a * SI(t * v - abs(k - 4) * .6) * (1 if k >= 4 else -1)), 0)
    for i, q in enumerate(T['ventre']): q.rotation_euler = (R(10 * SI(t * v * .8 + i)), R(180 - (1 if i == 0 else -1) * 14 + 6 * SI(t * v + i)), 0)
    if amp: T['tronco'].location.z = amp * SI(t * v * .6)
def mao_b(T, s, x=0, y=0, z=0): T['asas'][s].rotation_euler = (R(x), R(y), R(z))
def sobr_b(T, sobe=(0, 0), gira=(0, 0)): [(setattr(q, 'rotation_euler', (0, R(g), 0)), setattr(q.location, 'z', .142 + .03 * u)) for q, u, g in zip(T['sobr'], sobe, gira)]
def fecha_cauda(T, k):
    """k=0 leque aberto (brabo, exibido) · k=1 cauda caída (doente)."""
    A0 = (-128, -98, -66, -33, 0, 33, 66, 98, 128)
    for i, q in enumerate(T['cauda']): q.rotation_euler = (R(-20 * k), R(A0[i] * (1 - .62 * k) + 60 * k), 0)


# ---------- aquário ----------
def pedrinhas(x0, x1, y0, y1, z, n=60, r=.034, pai=None, cores=('#F2668B', '#F4B92E', '#7A5BD0', '#FFF6E4', '#12A5A0'), semente=2, monte=.02):
    rd = random.Random(semente); return [bola('pedra', (rd.uniform(x0, x1), rd.uniform(y0, y1), z + rd.uniform(0, monte)), (r * rd.uniform(.8, 1.3), r * rd.uniform(.8, 1.2), r * rd.uniform(.6, .9)), massa(cores[i % len(cores)], digital=0, brilho=.6), pai, seg=12) for i in range(n)]
def alga(loc, h=.5, n=5, pai=None, hexa='#3FA85A', semente=1, e=1.0):
    g = vazio('alga', loc, pai, esc=e); rd = random.Random(semente); L = []
    for k in range(n):
        q = vazio('algp', ((k - (n - 1) / 2) * .045, rd.uniform(-.03, .03), 0), g, (0, (k - (n - 1) / 2) * 9, 0)); hh = h * rd.uniform(.7, 1.1); o = rolinho('algf', [(0, 0, 0), (.03, 0, hh * .35), (-.03, 0, hh * .7), (.01, 0, hh)], .026, massa(hexa if k % 2 else '#6CC26A', digital=.2, brilho=.5), q, raios=[.7, 1.15, 1, .3]); o.scale = (1, .55, 1); L.append(q)
    g['n'] = n; return g, L
def balanca(L, t, v=2.2, a=7): [setattr(q, 'rotation_euler', (0, R((i - (len(L) - 1) / 2) * 9 + a * SI(t * v + i * .8)), 0)) for i, q in enumerate(L)]
def castelo(loc, e=1.0, pai=None, hexa='#E9A3C0'):
    g = vazio('cast', loc, pai, esc=e); A, B = massa(hexa, digital=.4), massa('#7A5BD0', digital=.3)
    for x, h in ((-.16, .34), (.16, .34), (0, .24)): prato('ctorre', (x, 0, h / 2), .080 if x else .13, h, A, g, chanfro=.012)
    for x in (-.16, .16): o = bolha('ctelh', [((x, 0, .345), (x, 0, .50), .095, .012)], B, .010, 3, g, mao=0)
    bolha('cporta', [((0, -.125, .02), (0, -.125, .10), .050, .050)], massa('#4A2A3A', digital=0), .009, 3, g, mao=0); return g
def moldura(g, L, P, H, hexa, tampa_=False, r=.026):
    M_ = massa(hexa, digital=.2, brilho=.6)
    for z_ in (0, H): rolinho('mold', [(-L / 2, -P / 2, z_), (L / 2, -P / 2, z_), (L / 2, P / 2, z_), (-L / 2, P / 2, z_)] if 0 else [p for a, b in (((-L / 2, -P / 2), (L / 2, -P / 2)), ((L / 2, -P / 2), (L / 2, P / 2)), ((L / 2, P / 2), (-L / 2, P / 2)), ((-L / 2, P / 2), (-L / 2, -P / 2))) for p in [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, z_) for u in (.04, .5, .96)]], r * 1.25, M_, g, fechado=True)
    for x in (-L / 2, L / 2):
        for y in (-P / 2, P / 2): rolinho('molv', [(x, y, 0), (x, y, H)], r, M_, g)
def aquario(loc=(0, 0, 0), L=1.30, P=.66, H=.86, nivel=.84, hexa='#2C6FB8', pedras=True, plantas=True, fundo=True, pai=None, e=1.0, brilho=True, turva=0, semente=2, vira=0):
    """Aquário de vidro na mesa. Devolve dict com o grupo, a água e as algas. fundo=False deixa ver quem está atrás."""
    g = vazio('aq', loc, pai, (0, 0, vira), e); A = dict(raiz=g, L=L, P=P, H=H, algas=[]); moldura(g, L, P, H, hexa); tijolo('aqf', (0, 0, .012), (L - .02, P - .02, .03), massa('#D9F2F8' if not pedras else '#E9D5B0', digital=0), .006, pai=g, torto=0, cortes=0)
    A['agua'] = lamina('aqa', (0, P / 2 - .01, H * nivel / 2), (L - .03, .006, H * nivel), vidro(AGUAF if fundo else '#F2FBFE', .40 if fundo else .012, .55 if fundo else .995), g); A['topo'] = lamina('aqt', (0, 0, H * nivel), (L - .03, P - .02, .010), vidro('#D8F6FF', .16, .80), g); A['linha'] = rolinho('aql', [(-L / 2 + .02, -P / 2 + .005, H * nivel), (L / 2 - .02, -P / 2 + .005, H * nivel)], .0075, massa('#FFFFFF', digital=0, brilho=.8), g); A['frente'] = lamina('aqv', (0, -P / 2, H * nivel / 2), (L - .03, .004, H * nivel), vidro('#EEFAFE', .012, .99), g)
    if turva: A['frente'].data.materials[0] = vidro('#CFE3A8', .10 * turva, 1 - .25 * turva)
    if pedras: pedrinhas(-L / 2 + .06, L / 2 - .06, -P / 2 + .05, P / 2 - .06, .035, int(62 * L), .034, g, semente=semente)
    if plantas: A['algas'] = [alga((-L * .36, P * .12, .03), H * .62, 5, g, semente=3), alga((L * .38, P * .20, .03), H * .48, 4, g, semente=5)]
    if brilho: A['luzes'] = [lamina('aqb', (x, -P / 2 - .012, H * z_), (w, .003, H * h), vidro('#FFFFFF', .30, 1), g, (0, 24, 0)) for x, z_, w, h in ((L * .30, .62, .055, .44), (L * .385, .60, .020, .36))]
    return A
def fundo_do_mar(pedras=True, plantas=True, cast=False, limpo=False, y0=-2.6, bolhas_=True, cor_=None, linha=None):
    """Dentro do aquário, a tela toda é água. limpo=True = chão liso de vidro, sem nada vivo (brilhando)."""
    limpar(); PARES.clear(); c = cor_ or ('#CDEFF8' if limpo else AGUAF); tijolo('parede', (0, 1.7, 1.9), (6.4, .2, 4.4), massa(c, digital=.25, escala=.5, mancha=.05, brilho=.3), .02, torto=.004, cortes=6); tijolo('chao', (0, -.6, -.04), (6.4, 5.4, .08), massa('#E8F6FA' if limpo else '#EBCF9A', digital=.4, brilho=.5 if limpo else .2), .01, torto=.004, cortes=6); luz(False); R_ = dict(algas=[], bolhas=[])
    for k, (x, z_, w) in enumerate(((-.95, 2.2, .16), (-.30, 2.4, .09), (.72, 2.3, .20))): lamina('raio', (x, 1.45, z_), (w, .004, 2.6), vidro('#FFFFFF', .10, 1), None, (0, 14, 0))
    if pedras and not limpo: pedrinhas(-1.5, 1.5, -1.5, 1.2, .0, 150, .055, semente=4, monte=.03)
    if plantas and not limpo: R_['algas'] = [alga((-.92, .75, 0), 1.25, 6, semente=2, e=1.25), alga((.98, .95, 0), 1.0, 5, semente=7, e=1.25), alga((.62, 1.25, 0), .7, 4, semente=9, e=1.1)]
    if cast: castelo((-.55, .9, 0), 1.6)
    if bolhas_:
        rd = random.Random(8)
        for k in range(8): r = rd.uniform(.018, .045); R_['bolhas'].append((bolhinha((0, 0, 0), r), rd.uniform(-1.0, 1.0), rd.uniform(.0, 1.1), rd.uniform(0, 1)))
    return R_
def mar(R_, t):
    for i, (g, L) in enumerate(R_['algas']): balanca(L, t + i * .6)
    for o, x, y, f in R_['bolhas']: u = (f + t * .28) % 1; o.location = (x + .04 * SI(t * 4 + f * 9), y, .1 + 2.6 * u)
def bolhinha(loc, r, pai=None):
    """Bolha de ar: casquinha clara com um risco de luz."""
    g = vazio('bolh', loc, pai); o = bola('bh', (0, 0, 0), r, vidro('#D9F6FF', .22, .86), g, seg=20); o.visible_shadow = False; rolinho('bhl', [(-r * .62, -r * .66, r * .18), (-r * .46, -r * .70, r * .46), (-r * .16, -r * .72, r * .64)], r * .11, massa('#FFFFFF', digital=0, brilho=.9), g); return g
def brilhinho(loc, e=.12, pai=None):
    """Estrelinha de 4 pontas de coisa limpa."""
    g = vazio('bri', loc, pai, esc=e); m = emissao('#FFFFFF', 1.15); [bolha('brp', [((0, 0, 0), (CO(a) * k, 0, SI(a) * k), .16, .012)], m, .035, 2, g, mao=0) for a, k in ((0, 1), (math.pi, 1), (math.pi / 2, 1.35), (-math.pi / 2, 1.35))]; return g
def cintila(B, t, v=1.6, e=.12):
    for i, b in enumerate(B): k = max(0, SI((t * v + i * .37) % 1 * math.pi)) ** 1.5; b.scale = (max(.001, e * k),) * 3; _some(b, k < .08)


# ---------- esponja e faxineiras ----------
def esponja(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None, L=.42, P=.20, H=.26, hexa='#F6CF3A', n=16, semente=2):
    g = vazio('esp', loc, pai, rot, e); tijolo('espc', (0, 0, 0), (L, P, H), massa(hexa, digital=.3, escala=1.4, brilho=.2), .035, pai=g, torto=.010, cortes=8); rd = random.Random(semente); E = massa('#D79F1E', digital=0, brilho=.1)
    for k in range(n): r = rd.uniform(.010, .028); bola('espf', (rd.uniform(-L * .42, L * .42), -P / 2 - .001, rd.uniform(-H * .40, H * .40)), (r, .006, r * rd.uniform(.8, 1.2)), E, g, seg=12)
    return g
def faxineira(loc=(0, 0, 0), e=1.0, vira=0, pai=None, hexa='#7CC75B', lenco='#E0243C', boca='feliz', palp=0, vassoura_=False, balde_=False, mira=(0, 0), leve=False):
    """Bactéria do bem: cápsula verde de lenço na cabeça e luva amarela. Pés no chão em z=0, altura ~.34."""
    g = vazio('fax', loc, pai, (0, 0, vira), e); c = vazio('faxt', (0, 0, .15), g); M_, LU, LE = massa(hexa, digital=.2, brilho=.6), massa('#F7D13C', digital=0, brilho=.7), massa(lenco, digital=0, brilho=.4); vx = .012 if leve else .009
    bolha('faxc', [((0, 0, -.035), (0, 0, .075), .090, .092)], M_, vx, 5, c, mao=.004); T = dict(raiz=g, tronco=c, cabeca=c, olhos=[], palp=[], bracos={}, bocas={})
    bolha('faxl', [((0, .022, .092), (.099, .092, .070)), ((-.060, -.062, .098), (.060, -.062, .098), .034, .034)], LE, vx, 4, c, mao=0); bolha('faxl', [((0, -.085, .135), .024), ((.012, -.088, .145), (.066, -.080, .185), .016, .022), ((-.012, -.088, .145), (-.066, -.080, .185), .016, .022)], LE, .007, 3, c, mao=0)      # lenço de faxina com o nó na frente
    for s in (1, -1):
        ex = (s * .036, -.080, .044); ol = olho('of%d' % s, ex, .030, c, mira, iris='#2A1A12', pupila=.66); T['olhos'].append(ol); T['palp'].append(palpebra('pf%d' % s, ex, (.031, .029, .035), M_, c, palp, s * 5)); PARES.append((ol, T['palp'][-1]))
        q = T['bracos'][s] = vazio('fbr', (s * .080, -.010, -.010), c); rolinho('fbb', [(0, 0, 0), (s * .055, -.020, -.030), (s * .085, -.045, -.010)], .017, M_, q); bolha('fbl', [((s * .092, -.052, .002), .032), ((s * .092, -.052, -.002), (s * .076, -.040, -.012), .026, .029)], LU, .008, 4, q, mao=0)
        bola('fpe', (s * .040, -.020, .024), (.030, .044, .022), massa('#5BA63E', digital=0), g, seg=14)
        for k in range(2): rolinho('fflag', [(s * .072, .040, -.02 + k * .05), (s * .118, .058, -.01 + k * .05), (s * .150, .050, .012 + k * .05)], .0065, massa('#5BA63E', digital=0), c, raios=[1, 1, .5])
    N_ = massa('#2F6A1C', digital=0)
    for nome, pts, fe in (('feliz', [(-.026, -.088, -.012), (0, -.092, -.028), (.026, -.088, -.012)], 0), ('triste', [(-.022, -.088, -.028), (0, -.092, -.014), (.022, -.088, -.028)], 0), ('o', [(CO(a) * .012, -.092, -.022 + SI(a) * .014) for a in [k * math.tau / 10 for k in range(10)]], 1)): o = rolinho('fbo', pts, .0062, N_, c, fechado=bool(fe)); T['bocas'][nome] = o; o.hide_render = nome != boca
    if vassoura_: q = T['vassoura'] = vassoura((0, 0, 0), (0, 0, 0), .42, T['bracos'][1]); q.location = (.095, -.060, -.16)
    if balde_: balde((-.097, -.060, -.115), .30, T['bracos'][-1])
    return T
def aceno_f(T, t, v=16, a=26, s=1, base=70): T['bracos'][s].rotation_euler = (0, R(-s * (base + a * SI(t * v))), 0)
def balde(loc=(0, 0, 0), e=1.0, pai=None, hexa='#2D7FC1', agua=True):
    g = vazio('bald', loc, pai, esc=e); M_ = massa(hexa, digital=.3, brilho=.6); prato('bdc', (0, 0, .16), .21, .32, M_, g, r2=.26, chanfro=.02); rolinho('bda', [(CO(a) * .262, SI(a) * .262, .32) for a in [k * math.tau / 24 for k in range(24)]], .020, M_, g, fechado=True); prato('bdi', (0, 0, .325), .243, .012, agua_c() if agua else massa('#1D5A8C', digital=0), g, chanfro=.003); rolinho('bdal', [(-.27, 0, .31), (-.24, -.12, .16), (0, -.24, .06), (.24, -.12, .16), (.27, 0, .31)], .011, inox(), g); return g
def predio_esp(loc=(0, 0, 0), nx=3, nz=4, e=1.0, pai=None, acesas=None, quem=None, L=1.10, H=1.46, P=.34, porta=True):
    """A esponja do filtro como prédio: janelas redondas; quem = {(ix, iz): argumentos da faxineira}. Devolve (grupo, janelas, moradoras)."""
    g = vazio('pred', loc, pai, esc=e); tijolo('prc', (0, 0, H / 2), (L, P, H), massa('#F6CF3A', digital=.3, escala=1.1, brilho=.2), .06, pai=g, torto=.012, cortes=10); rd = random.Random(5); E = massa('#E0AC26', digital=0, brilho=.1); J, Q = {}, {}
    for k in range(34): r = rd.uniform(.010, .024); bola('prf', (rd.uniform(-L * .45, L * .45), -P / 2 - .003, rd.uniform(.05, H - .06)), (r, .005, r), E, g, seg=10)
    z0 = .52 if porta else .24
    for ix in range(nx):
        for iz in range(nz):
            x, z_ = (ix - (nx - 1) / 2) * L / (nx + .15), z0 + iz * (H - z0 - .16) / max(1, nz - 1); q = vazio('jn', (x, -P / 2 - .006, z_), g); on = acesas is None or (ix, iz) in acesas; r = .125; a_ = prato('jna', (0, .004, 0), r, .02, emissao('#FFE08A', .95), q, rot=(90, 0, 0), chanfro=.004); b_ = prato('jnb', (0, .002, 0), r, .022, massa('#6B4A1C', digital=0, brilho=.1), q, rot=(90, 0, 0), chanfro=.004); a_.hide_render, b_.hide_render = not on, on
            rolinho('jnm', [(CO(a) * r, -.012, SI(a) * r) for a in [k * math.tau / 20 for k in range(20)]], .020, massa('#FFF6E4', digital=0), q, fechado=True); tijolo('jnp', (0, -.030, -r - .010), (.26, .05, .03), massa('#FFF6E4', digital=0), .008, pai=q, torto=0, cortes=0); J[ix, iz] = (q, a_, b_)
            if quem and (ix, iz) in quem: f = faxineira((x, -P / 2 - .035, z_ - .185), .74, pai=g, leve=True, **quem[ix, iz]); [esconde_(o) for o in f['raiz'].children if o.name.startswith('fpe')]; Q[ix, iz] = f
    if porta: bolha('prp', [((0, -P / 2 - .004, .02), (0, -P / 2 - .004, .20), .115, .115)], massa('#D8343B', digital=.2), .012, 3, g, mao=0); bola('prmc', (.062, -P / 2 - .125, .14), .015, massa('#F4B92E', digital=0, brilho=.8), g, seg=12)
    return g, J, Q
def esconde_(o, on=True): _some(o, on)
def janela_on(J, k, on=True): J[k][1].hide_render, J[k][2].hide_render = not on, on


# ---------- amônia, cloro, ração, remédio ----------
def pum(loc=(0, 0, 0), e=1.0, pai=None, forte=.5, hexa='#A873E8', semente=1, cara=False):
    """Nuvem roxa de amônia: meio transparente (é invisível de verdade; aqui aparece só para a gente entender)."""
    g = vazio('pum', loc, pai, esc=e); rd = random.Random(semente); m = vidro(hexa, .10 * forte, 1 - .12 * forte, True)
    for k in range(6): a = k * 1.047; r = rd.uniform(.055, .085); o = bola('pmb', (CO(a) * .085, rd.uniform(-.02, .02), SI(a) * .060), r, m, g, seg=20); o.visible_shadow = False
    if cara:
        for s in (1, -1): bola('pmo', (s * .040, -.105, .020), (.020, .010, .026), massa('#3A1F66', digital=0, brilho=.8), g, seg=14); rolinho('pms', [(s * .018, -.110, .052), (s * .062, -.104, .066)], .007, massa('#3A1F66', digital=0), g)
        rolinho('pmc', [(-.030, -.110, -.030), (0, -.112, -.042), (.030, -.110, -.030)], .007, massa('#3A1F66', digital=0), g)
    return g
def gota_cloro(loc=(0, 0, 0), e=1.0, pai=None, rot=(0, 0, 0), txt=True):
    """Gota de cloro com cara de mau."""
    g = vazio('clo', loc, pai, rot, e); bolha('clg', [((0, 0, 0), (.150, .130, .150)), ((0, 0, .06), (0, 0, .30), .110, .012)], massa('#D9F27A', digital=.1, brilho=.9), .011, 6, g, mao=0); N_ = massa('#24301A', digital=0, brilho=.6)
    for s in (1, -1): bola('clo', (s * .052, -.118, .030), (.040, .020, .046), liso('#FFFDF6', .2), g, seg=18); bola('clp', (s * .044, -.138, .024), (.017, .010, .021), N_, g, seg=14); rolinho('cls', [(s * .016, -.140, .062), (s * .092, -.118, .100)], .012, N_, g)
    rolinho('clb', [(-.050, -.124, -.052), (-.020, -.136, -.040), (.020, -.136, -.040), (.050, -.124, -.052)], .010, N_, g)
    if txt: letras('CLORO', (0, -.128, -.100), .058, N_, FONTE, (78, 0, 0), .003, g)
    return g
def racao(loc=(0, 0, 0), r=.030, pai=None, hexa='#C8642E'): return bola('rac', loc, (r, r, r * .82), massa(hexa, digital=0, brilho=.3), pai, seg=14)
def pote_racao(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    g = vazio('prac', loc, pai, rot, e); prato('pra', (0, 0, .11), .085, .22, massa('#E8506A', digital=.2, brilho=.6), g, chanfro=.012); prato('prt', (0, 0, .235), .090, .05, massa('#FFF6E4', digital=.2), g, chanfro=.012); letras('RAÇÃO', (0, -.088, .12), .062, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .004, g); return g
def conta_gotas(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    g = vazio('cg', loc, pai, rot, e); bolha('cgb', [((0, 0, .26), (0, 0, .36), .046, .050)], massa('#D8343B', digital=0, brilho=.7), .008, 4, g, mao=0); prato('cga', (0, 0, .205), .036, .05, massa('#FFF6E4', digital=0), g, chanfro=.008); rolinho('cgv', [(0, 0, .19), (0, 0, .06), (0, 0, 0)], .026, massa('#BFE8FF', digital=0, brilho=.9), g, raios=[1, 1, .35]); return g
def tubo(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None, hexa='#F4D23C', cheio=.6):
    """Tubo do teste de amônia: amarelo = limpo; verde = amônia."""
    g = vazio('tub', loc, pai, rot, e); o = bolha('tbl', [((0, 0, .045), (0, 0, .045 + .30 * cheio), .040, .040)], massa(hexa, digital=0, brilho=.8), .008, 3, g, mao=0); v = bola('tbv', (0, 0, .18), (.052, .052, .19), vidro('#E4F8FF', .10, .90), g, seg=24); v.visible_shadow = False; rolinho('tbr', [(CO(a) * .050, SI(a) * .050, .36) for a in [k * math.tau / 16 for k in range(16)]], .010, massa('#FFFFFF', digital=0, brilho=.8), g, fechado=True); g['cor'] = 1; return g, o
def espuma(loc=(0, 0, 0), L=.46, P=.30, H=.10, n=46, pai=None, e=1.0, semente=3):
    """Ninho de bolhas: montinho de bolhas brancas encostadas."""
    g = vazio('espu', loc, pai, esc=e); rd = random.Random(semente); m1, m2, m3 = massa('#FFFFFF', digital=0, brilho=.85, mancha=.01), massa('#DDF4FC', digital=0, brilho=.9, mancha=.01), massa('#F4FBFF', digital=0, brilho=.9, mancha=.01); B = []
    for k in range(n): a = rd.uniform(0, math.tau); q = rd.uniform(0, 1) ** .55; r = rd.uniform(.026, .052) * (1.15 - .4 * q); B.append(bola('esb', (CO(a) * L * q, SI(a) * P * q, H * (1 - q * q) * rd.uniform(.3, 1)), r, (m1, m2, m3)[k % 3], g, seg=16))
    return g, B
def cresce_espuma(B, u): [(setattr(o, 'scale', o['s0'] if False else o.scale), setattr(o, 'hide_render', i / len(B) > u)) for i, o in enumerate(B)]
def saquinho(loc=(0, 0, 0), e=1.0, pai=None):
    """Saquinho de loja com água, amarrado com elástico. Quem vai dentro fica em (0,0,0)."""
    g = vazio('saq', loc, pai, esc=e); o = bola('sqb', (0, 0, -.02), (.42, .34, .44), vidro('#DDF6FD', .045, .95), g, seg=32); o.visible_shadow = False; rolinho('sqn', [(CO(a) * .06, SI(a) * .06, .42) for a in [k * math.tau / 14 for k in range(14)]], .020, massa('#E0243C', digital=0), g, fechado=True)
    for k in range(7): a = (k - 3) * .30; bolha('sqp', [((SI(a) * .04, 0, .42), (SI(a) * .20, 0, .62 - .03 * abs(k - 3)), .030, .052)], massa('#D9F4FB', digital=0, brilho=.8), .014, 3, g, mao=0).scale = (1, .35, 1)
    lamina('sql', (-.24, -.33, .06), (.03, .004, .30), vidro('#FFFFFF', .45, 1), g, (0, 18, 0)); return g
def tampa_aq(g, L, P, z, hexa='#2C6FB8'): return tijolo('tpaq', (0, 0, z), (L + .06, P + .06, .05), massa(hexa, digital=.3, brilho=.6), .015, pai=g, torto=0, cortes=2)
def mesinha(z=.74, l=2.2, p=1.0, y=0, hexa='#A9623F'): tijolo('mesa', (0, y, z - .045), (l, p, .09), massa(hexa), .03); [tijolo('mesp', (s * (l / 2 - .16), y, (z - .09) / 2), (.11, .11, z - .09), massa('#8E4F33'), .02) for s in (1, -1)]
def torneira_g(loc=(0, 0, 0), e=1.0, pai=None):
    """Torneira grande de parede, bico para baixo em (0,-.34,0)."""
    g = vazio('trg', loc, pai, esc=e); I = inox(); rolinho('trc', [(0, .30, .34), (0, .02, .34), (0, -.22, .32), (0, -.34, .22), (0, -.34, .06)], .075, I, g, raios=[1.1, 1, 1, 1, 1.05]); prato('trv', (0, .02, .47), .050, .14, I, g, chanfro=.01); [rolinho('trx', p, .030, massa('#D8343B', digital=0, brilho=.7), g) for p in ([(-.14, .02, .55), (.14, .02, .55)], [(0, -.12, .55), (0, .16, .55)])]; return g
