"""Peças do bv007 (o beija-flor que amanheceu duro): Ligeirinho e o Vigia, bebedouro, formigas de mochila, galho, caixinha, copinho-fosso, flor, vidros."""
from pecas_peixe import *
from pecas_peixe import _some

CORES_B = {'verde': ('#19B07F', '#FFF6E4', '#F0327A', '#2F8FD0', '#8FD4F2', '#F2603C'),      # corpo, barriga, papo, pena, risco da pena, bico (besourinho-de-bico-vermelho)
           'frio': ('#86A8A6', '#DDE3E4', '#B98CA0', '#8CA3B8', '#C9D6E2', '#B88A80'),
           'vigia': ('#2B3FB0', '#1C8F86', '#5B34C4', '#1F2C78', '#6C86E8', '#2B2733'),
           'roxo': ('#8A4FD0', '#FFF6E4', '#F4B92E', '#5B34C4', '#C7A8F2', '#2B2733'),
           'azul': ('#1FA8D8', '#FFF6E4', '#19B07F', '#2F6FC1', '#A9E3F7', '#F2603C')}


# ---------- os beija-flores ----------
def beija(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), palp=.22, cor_='verde', e=1.0, pai=None, gravata=True, pes=False, leve=False, lado=None):
    """Beija-flor de cabeção, bico comprido para -Y. As asas são as mãos (T['asas']). bate_b() faz voar; pousa_b() fecha tudo."""
    c0, c1, c2, c3, c4, c5 = CORES_B[cor_]; vx = .013 if leve else .0105; P_, V_, G_, A_, R_, B_ = massa(c0, digital=.4, brilho=.75), massa(c1, digital=.4, brilho=.4), massa(c2, digital=.2, brilho=.85), massa(c3, digital=.3, brilho=.65), massa(c4, digital=0, brilho=.7), massa(c5, digital=0, brilho=.8)
    z = vazio('beija', loc, pai, (0, 0, vira), e); c = vazio('bjtronco', (0, 0, 0), z); AS = {}
    cp = bolha('bjcorpo', [((0, .035, -.040), (.118, .125, .150)), ((0, .080, -.120), (0, .150, -.220), .088, .050)], P_, vx, 8, c, mao=.005); bolha('bjbar', [((0, -.014, -.070), (.094, .098, .122))], V_, vx, 6, c, mao=0)
    RB = vazio('bjrabo', (0, .150, -.215), c, (24, 0, 0))
    if cor_ == 'vigia': CA = [petala(RB, L, .046, A_, R_, 180 - a, (0, .006 * i, 0), .30) for i, (a, L) in enumerate(((-24, .62), (24, .62), (-10, .36), (10, .36)))]
    else: CA = [petala(RB, L, .046, A_, R_, 180 - a, (0, .006 * abs(i - 2), 0), .30) for i, (a, L) in enumerate(((-38, .24), (-19, .28), (0, .30), (19, .28), (38, .24)))]
    for s in (1, -1): g = AS[s] = vazio('asa', (s * .100, .035, .030), c); [petala(g, L, w, A_ if i % 2 == 0 else P_, R_, s * a, (0, .010 * i, 0), .26) for i, (a, L, w) in enumerate(((72, .40, .058), (92, .35, .054), (114, .28, .050)))]
    BR = [bola('bjbor', (s * .30, .06, .06), (.235, .012, .150), vidro(c4, .10, .91), c, rot=(0, s * -12, 0), seg=24) for s in (1, -1)]; [(setattr(o, 'visible_shadow', False), setattr(o, 'hide_render', True)) for o in BR]
    PE = []
    if pes: PE = [rolinho('bjpe', [(s * .045, -.01, -.185), (s * .048, -.04, -.235), (s * .050, -.085, -.225)], .012, massa('#5A4A46', digital=0), c, raios=[1, 1, .7]) for s in (1, -1)]
    h = vazio('cabeca', (0, -.030, .110), c, cabeca); T = dict(raiz=z, tronco=c, cabeca=h, olhos=[], palp=[], asas=AS, cauda=CA, rabo=RB, borrao=BR, sobr=[], pes=PE, bocas={}, corpo=cp)
    bolha('bjcab', [((0, .010, .055), (.152, .140, .140)), *[((s * .066, -.052, .010), (.070, .066, .060)) for s in (1, -1)]], P_, vx, 8, h, mao=.004); [bola('bjpapo', (x, -.112 + .50 * x * x + .10 * (k * .030), -.066 - .024 * k), (.0225, .012, .020), G_, h, rot=(-14, 0, 0), seg=14) for k, xs in enumerate(((-.075, -.0375, 0, .0375, .075), (-.056, -.019, .019, .056), (-.0375, 0, .0375))) for x in xs]
    lado = (30 * (1 if vira >= 0 else -1) if abs(vira) < 25 else 0) if lado is None else lado; bi = vazio('bico', (0, -.128, -.002), h, (0, 0, lado)); T['bico'] = {}
    for nome, dz, r in (('cima', .008, .0215), ('baixo', -.010, .0165)): q = vazio('bjb_' + nome, (0, 0, dz), bi); rolinho('bjbc', [(0, .020, 0), (0, -.11, .000), (0, -.24, -.016), (0, -.360, -.046)], r, B_, q, raios=[1.35, .95, .68, .36]); T['bico'][nome] = q
    for s in (1, -1):
        ex = (s * .076, -.100, .070); ol = olho('oj%d' % s, ex, .066, h, mira, iris='#4A2A1A' if cor_ != 'vigia' else '#8A1E1E', pupila=.68); T['olhos'].append(ol); T['palp'].append(palpebra('pj%d' % s, ex, (.067, .062, .074), P_, h, palp[(1 - s) // 2] if isinstance(palp, (tuple, list)) else palp, s * 5)); PARES.append((ol, T['palp'][-1]))
        q = vazio('sobr', (s * .078, -.150, .160), h); rolinho('sjp', [(-.040, .008, -.004 * s), (0, -.006, .010), (.040, .008, .004 * s)], .0135, massa('#0E5C46' if cor_ == 'verde' else '#5C6B70' if cor_ == 'frio' else '#101848' if cor_ == 'vigia' else '#3A2A66', digital=0), q, raios=[.7, 1.1, .7]); T['sobr'].append(q)
    TP = T['topete'] = vazio('topete', (0, .010, .180), h); [petala(TP, L, .020, P_ if cor_ != 'vigia' else A_, R_, a, (0, .008 * i, -.02), .5) for i, (a, L) in enumerate(((-26, .085), (2, .115), (28, .085)))]
    if gravata and cor_ in ('verde', 'frio'): g = T['grav'] = vazio('grav', (0, -.118, -.040), c); [bolha('gvl', [((s * .010, 0, 0), (s * .058, 0, 0), .012, .036)], massa('#F4B92E' if cor_ == 'verde' else '#CBB98C', digital=0, brilho=.6), .007, 4, g, mao=0) for s in (1, -1)]; bola('gvn', (0, -.012, 0), .017, massa('#F28A1C' if cor_ == 'verde' else '#B59A72', digital=0), g, seg=14)
    return T
def bate_b(T, t, on=True, a=46, base=0, amp=.022):
    """Voa parado: a asa troca de lado a cada desenho e um borrão claro fica no lugar dela."""
    k = 1 if int(round(t * 12)) % 2 == 0 else -1
    for s in (1, -1): T['asas'][s].rotation_euler = (R(14 * k), R(-s * (base + a * k * .5 + 6)), R(s * 12 * k)) if on else (0, 0, 0)
    for o in T['borrao']: o.hide_render = not on
    if on: T['tronco'].location.z = amp * SI(t * 7); T['rabo'].rotation_euler[0] = R(24 + 9 * SI(t * 7 + 1))
def pousa_b(T, k=1.0):
    """Asa fechada nas costas, encolhido no galho."""
    for s in (1, -1): T['asas'][s].rotation_euler = (R(-52 * k), R(s * 58 * k), R(s * -34 * k))
    for o in T['borrao']: o.hide_render = True
def bico_b(T, a): T['bico']['cima'].rotation_euler = (R(-a * .45), 0, 0); T['bico']['baixo'].rotation_euler = (R(a * .55), 0, 0)
def mao_j(T, s, x=0, y=0, z=0): T['asas'][s].rotation_euler = (R(x), R(y), R(z))
def sobr_j(T, sobe=(0, 0), gira=(0, 0)): [(setattr(q, 'rotation_euler', (0, R(g), 0)), setattr(q.location, 'z', .160 + .03 * u)) for q, u, g in zip(T['sobr'], sobe, gira)]
def gelado(T, n=7, semente=3):
    """Cristalzinho de gelo na cabeça e na pena de quem passou a noite fria."""
    rd = random.Random(semente); m = massa('#EAF8FF', digital=0, brilho=.95); G = []
    for i in range(n): a = rd.uniform(-1.2, 1.2); G.append(bolha('gelin', [((0, 0, 0), (0, 0, rd.uniform(.022, .04)), .014, .004)], m, .005, 2, T['cabeca'], mao=0)); G[-1].location = (.13 * SI(a), -.02 + rd.uniform(-.05, .05), .060 + .13 * CO(a)); G[-1].rotation_euler = (0, a, 0)
    return G


# ---------- o boteco ----------
def flor_plast(loc, e=1.0, pai=None, hexa='#F4B92E', rot=(0, 0, 0), miolo='#E0243C'):
    """Florzinha de plástico do bebedouro (5 pétalas), de frente para -Y."""
    g = vazio('flp', loc, pai, rot, e); m = massa(hexa, digital=0, brilho=.8); [bola('flpp', (CO(a) * .052, 0, SI(a) * .052), (.040, .014, .040), m, g, seg=16) for a in [math.pi / 2 + k * math.tau / 5 for k in range(5)]]; bola('flpm', (0, -.012, 0), (.026, .016, .026), massa(miolo, digital=0, brilho=.8), g, seg=16); return g
def _perfil(z):
    """Raio da garrafa em cada altura: gargalo embaixo, ombro, corpo reto e fundo redondo em cima."""
    if z < .17: u = max(0, (z - .085) / .085); return .060 + .078 * (u * u * (3 - 2 * u))
    if z < .49: return .138
    u = min(1, (z - .49) / .085); return .052 + .086 * math.sqrt(max(0, 1 - u * u))
def _torno(nome, mat, pai, z0, z1, k=1.0, an=26, seg=36):
    """Peça redonda girada no torno, seguindo o perfil da garrafa."""
    V, Fc = _aneis(z0, z1, k, an, seg), []
    for i in range(an - 1): Fc += [(i * seg + q, i * seg + (q + 1) % seg, (i + 1) * seg + (q + 1) % seg, (i + 1) * seg + q) for q in range(seg)]
    Fc += [tuple(range(seg))[::-1], tuple((an - 1) * seg + q for q in range(seg))]; me = bpy.data.meshes.new(nome); me.from_pydata(V, [], Fc); me.update(); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); o.parent = pai; me.materials.append(mat)
    for f in me.polygons: f.use_smooth = len(f.vertices) == 4
    return o
def _aneis(z0, z1, k, an, seg): return [(_perfil(z) * k * CO(q * math.tau / seg), _perfil(z) * k * SI(q * math.tau / seg), z) for z in [z0 + (z1 - z0) * i / (an - 1) for i in range(an)] for q in range(seg)]
def nivel_b(B, k, mat=None):
    """Nível do líquido de 0 a 1 (e a cor). O tamanhinho muda junto para o filme saber que a garrafa mudou."""
    q = B['liq']; V = _aneis(.088, .100 + .455 * max(.01, min(1, k)), .90, 26, 36); q.data.vertices.foreach_set('co', [c for v in V for c in v]); q.data.update()
    if mat is not None and q.data.materials[0] is not mat: q.data.materials[0] = mat; B['troca'] = B.get('troca', 0) + 1
    q.scale = (1, 1, 1 + .012 * k + .0006 * (B.get('troca', 0) % 9))
def bebedouro(loc=(0, 0, 0), e=1.0, pai=None, liquido='#F3FBFF', base='#E0243C', nivel=.86, fio=1.2, flores=3, rotulo=None):
    """Bebedouro de garrafa: vidro de cabeça para baixo, base vermelha com flor de plástico. (0,0,0) = meio da base. nivel_b(B, k) enche."""
    g = vazio('beb', loc, pai, esc=e); M_ = massa(base, digital=.1, brilho=.8); D = dict(raiz=g, flores=[])
    prato('bba', (0, 0, -.045), .175, .085, M_, g, r2=.215, chanfro=.02); prato('bbb', (0, 0, .050), .085, .080, M_, g, chanfro=.015)
    D['liq'] = _torno('bbl', massa(liquido, digital=0, brilho=.95, mancha=0), g, .088, .5); v = _torno('bbv', vidro('#E6F7FF', .05, .93), g, .085, .575); v.visible_shadow = False; nivel_b(D, nivel)
    lamina('bbr', (-.070, -.146, .36), (.018, .004, .20), vidro('#FFFFFF', .42, 1), g, (0, 0, 0)); D['tampa'] = prato('bbt', (0, 0, .590), .060, .050, M_, g, chanfro=.012)
    if fio: rolinho('bbf', [(0, 0, .61), (0, 0, .61 + fio)], .008, massa('#6B7784', digital=0), g)
    for i in range(flores): a = (i - (flores - 1) / 2) * 46; D['flores'].append(flor_plast((.200 * SI(R(a)), -.200 * CO(R(a)), -.030), .92, g, rot=(0, 0, a)))
    if rotulo: q = tijolo('bbq', (0, -.150, .31), (.20, .012, .115), massa('#FFF6E4', digital=0), .012, pai=g, torto=0, cortes=0); letras(rotulo, (0, -.160, .31), .062, massa('#E0243C', digital=0), FONTE, (90, 0, 0), .004, g)
    return D
def copinho(loc=(0, 0, 0), e=1.0, pai=None):
    """Copinho com água no fio: o fosso da formiga."""
    g = vazio('cpf', loc, pai, esc=e); prato('cpa', (0, 0, 0), .070, .080, massa('#2D7FC1', digital=.1, brilho=.7), g, r2=.110, chanfro=.012); prato('cpw', (0, 0, .040), .098, .012, massa('#8FDCF2', digital=0, brilho=.95), g, chanfro=.003); return g
def galho(loc=(0, 0, 0), L=1.6, pai=None, e=1.0, folhas_=6, semente=2, flor=False):
    """Galho atravessado, com folha. Quem pousa fica em cima de z=.045."""
    g = vazio('galho', loc, pai, esc=e); rd = random.Random(semente); M_ = massa('#8A5A3C'); rolinho('gla', [(-L / 2, .02, -.05), (-L * .2, 0, .01), (L * .18, 0, -.01), (L / 2, .03, .06)], .042, M_, g, raios=[1.2, 1, .95, .7]); rolinho('glb', [(L * .20, 0, 0), (L * .32, -.03, .13), (L * .36, -.02, .26)], .026, M_, g, raios=[1, .9, .5])
    F = [folha((x, -.02, zz), rot, .9 + .3 * rd.random(), g, ('#4FA45A', '#5DB565', '#3F9A56')[i % 3]) for i, (x, zz, rot) in enumerate(((L * .36, .28, 20), (L * .30, .13, 74), (-L * .34, -.02, -150), (-L * .42, .02, -40), (L * .46, .06, 60), (L * .02, -.03, 165))[:folhas_])]
    if flor: flor_plast((L * .40, -.05, .17), 1.4, g, '#F2668B', miolo='#F4B92E')
    return g
def folha(loc, giro=0, e=1.0, pai=None, hexa='#4FA45A'):
    g = vazio('fol', loc, pai, (0, giro, 0), e); o = bolha('flh', [((0, 0, .01), (0, 0, .09), .012, .044), ((0, 0, .09), (0, 0, .19), .044, .008)], massa(hexa, digital=.3, brilho=.5), .010, 4, g, mao=0); o.scale = (1, .3, 1); rolinho('fln', [(0, -.015, .02), (0, -.017, .10), (0, -.006, .17)], .005, massa('#BFE6A8', digital=0), g); return g
def hibisco(loc=(0, 0, 0), e=1.0, pai=None, hexa='#F0327A', rot=(0, 0, 0)):
    """Flor grande de verdade, de frente para -Y, com o miolo comprido e uma gota de néctar transparente (dict: raiz, gota)."""
    g = vazio('hib', loc, pai, rot, e); m, m2 = massa(hexa, digital=.4, brilho=.5), massa('#FF8FB4', digital=0, brilho=.5); [setattr(petala(g, .36, .145, m, m2, a, (0, .012 * i, 0), .22), 'name', 'hibp') for i, a in enumerate((0, 72, 144, 216, 288))]; bola('hbm', (0, -.05, 0), (.060, .040, .060), massa('#A3154A', digital=0), g, seg=18)
    rolinho('hbe', [(0, -.05, 0), (0, -.17, .025), (0, -.27, .07)], .018, massa('#F9D76B', digital=0), g); [bola('hbp', (CO(a) * .030, -.265 + .01 * (k % 2), .075 + SI(a) * .030), .016, massa('#F4B92E', digital=0), g, seg=12) for k, a in enumerate([i * math.tau / 6 for i in range(6)])]; return g


# ---------- formigas ----------
def formiga(loc=(0, 0, 0), vira=0, e=1.0, pai=None, mochila='#E0243C', palp=.1, bone=None, camera_=False, mapa=False):
    """Formiga turista (de lado: anda para +X com vira=0; os olhos olham para a câmera). A['pernas'] anda com anda_f()."""
    g = vazio('form', loc, pai, (0, 0, vira), e); c = vazio('fmc', (0, 0, 0), g); M_ = massa('#7A2E1E', digital=.2, brilho=.75); F = dict(raiz=g, tronco=c, pernas=[], olhos=[], palp=[], bracos={})
    bolha('fmb', [((-.150, 0, .125), (.098, .080, .080)), ((-.02, 0, .120), (.055, .050, .052)), ((-.09, 0, .12), (.03, 0, .125), .030, .034)], M_, .009, 6, c, mao=.003); h = F['cabeca'] = vazio('cabeca', (.085, 0, .180), c); bolha('fmh', [((.010, 0, .020), (.088, .080, .080))], M_, .009, 6, h, mao=.003)
    for s in (1, -1): ex = (.010 + s * .038, -.066, .034); ol = olho('of%d' % s, ex, .036, h, (0, 0), iris='#2B1A14', pupila=.7); F['olhos'].append(ol); F['palp'].append(palpebra('pf%d' % s, ex, (.0365, .034, .040), M_, h, palp, s * 5)); PARES.append((ol, F['palp'][-1])); rolinho('fma', [(.010 + s * .030, 0, .090), (.010 + s * .055, -.01, .150), (.010 + s * .095, -.02, .165)], .008, M_, h)
    F['sorriso'] = rolinho('fmr', [(-.018, -.078, -.020), (.010, -.084, -.032), (.038, -.078, -.020)], .0065, massa('#2B1210', digital=0), h)
    for i, x in enumerate((-.075, -.02, .035)):
        for s in (1, -1): q = vazio('fmp', (x, s * .040, .105), c); rolinho('fmpp', [(0, 0, 0), (.004, s * .050, -.028), (.010, s * .066, -.105)], .0095, M_, q); F['pernas'].append((q, i, s))
    if mochila: m = massa(mochila, digital=.4, brilho=.4); bolha('fmm', [((-.085, .0, .215), (.064, .060, .068))], m, .009, 5, c, mao=0); bolha('fmm2', [((-.085, -.058, .200), (.036, .018, .034))], massa('#F4B92E', digital=0), .007, 4, c, mao=0)
    if bone: bolha('fmk', [((.012, 0, .092), (.074, .070, .034)), ((.055, -.02, .080), (.10, -.035, .076), .020, .016)], massa(bone, digital=.2), .008, 4, h, mao=0)
    if camera_: tijolo('fmc1', (.090, -.075, .085), (.060, .036, .044), massa('#2B2733', digital=0), .006, pai=c, torto=0, cortes=0); bola('fmc2', (.090, -.098, .085), .015, liso('#BFE4F2', .1), c, seg=14)
    if mapa: tijolo('fmd', (.125, -.050, .120), (.105, .008, .075), massa('#FFF6E4', digital=0), .004, (0, 10, 0), pai=c, torto=0, cortes=0); rolinho('fmd2', [(.095, -.058, .100), (.120, -.058, .130), (.150, -.058, .115)], .004, massa('#E0243C', digital=0), c)
    return F
def anda_f(F, t, v=22, a=26, on=1):
    for q, i, s in F['pernas']: q.rotation_euler = (0, R(on * a * SI(t * v + i * 2.1 + (s > 0) * math.pi)), 0)
    F['tronco'].location.z = on * .010 * abs(SI(t * v))


# ---------- mesa do Juninho, da vó e o enterro ----------
def vidro_mel(loc=(0, 0, 0), e=1.0, pai=None, nome='MEL', hexa='#F2A31C', tampa_='#FFF6E4'):
    g = vazio('mel', loc, pai, esc=e); bolha('mlc', [((0, 0, .12), (.130, .130, .120)), ((0, 0, .05), (0, 0, .20), .110, .110)], massa(hexa, digital=0, brilho=.95, mancha=.02), .011, 6, g, mao=0); prato('mlt', (0, 0, .275), .105, .055, massa(tampa_, digital=0, brilho=.6), g, chanfro=.012); tijolo('mlr', (0, -.124, .13), (.170, .014, .100), massa('#FFF6E4', digital=0), .012, pai=g, torto=0, cortes=0); letras(nome, (0, -.134, .13), .066, massa('#8A3A12', digital=0), FONTE, (90, 0, 0), .004, g); return g
def frasquinho(loc=(0, 0, 0), e=1.0, pai=None, nome='CORANTE', hexa='#E0162C', rot=(0, 0, 0)):
    g = vazio('frs', loc, pai, rot, e); bolha('frc', [((0, 0, .05), (0, 0, .20), .072, .072), ((0, 0, .20), (0, 0, .27), .050, .026)], massa(hexa, digital=0, brilho=.95), .009, 6, g, mao=0); prato('frt', (0, 0, .300), .030, .055, massa('#FFF6E4', digital=0), g, r2=.018, chanfro=.006); tijolo('frr', (0, -.066, .125), (.128, .014, .070), massa('#FFF6E4', digital=0), .008, pai=g, torto=0, cortes=0); letras(nome, (0, -.076, .125), .030, massa('#A3101E', digital=0), FONTE, (90, 0, 0), .003, g); return g
def pa(loc=(0, 0, 0), e=1.0, pai=None, rot=(0, 0, 0)):
    """Pazinha de jardim, lâmina para baixo; a mão segura em cima."""
    g = vazio('pa', loc, pai, rot, e); rolinho('pac', [(0, 0, 0), (0, 0, -.52)], .020, massa('#C98544', digital=.2), g); rolinho('pah', [(-.075, 0, .015), (.075, 0, .015)], .022, massa('#E0243C', digital=0), g); o = bolha('pal', [((0, 0, -.55), (0, 0, -.68), .078, .086), ((0, 0, -.70), (0, 0, -.79), .076, .020)], massa('#9AA7B4', digital=0, brilho=.8), .010, 5, g, mao=0); o.scale = (1, .28, 1); return g
def cova(loc=(0, 0, 0), e=1.0, pai=None, terra=True):
    """Buraco redondo no canteiro com o montinho de terra do lado."""
    g = vazio('cova', loc, pai, esc=e); prato('cvb', (0, 0, .004), .26, .02, massa('#4A2C1E', digital=.5, brilho=.1), g, chanfro=.004); rolinho('cvr', [(CO(a) * .27, SI(a) * .20, .02) for a in [k * math.tau / 16 for k in range(16)]], .045, massa('#7A4B30', digital=.8, brilho=.1), g, fechado=True)
    if terra: bolha('cvm', [((.50, .06, .02), (.22, .18, .16)), ((.40, .0, .0), (.14, .12, .08)), ((.62, -.02, .0), (.12, .12, .09))], massa('#7A4B30', digital=.9, brilho=.1), .014, 5, g, mao=.02)
    return g
def caixinha(loc=(0, 0, 0), e=1.0, pai=None, furos=False, tampa_=False, hexa='#C98F5A'):
    """Caixinha de papelão com algodão. tampa_=True: fechada, com furinho."""
    g = vazio('cxa', loc, pai, esc=e); M_ = massa(hexa, digital=.15, brilho=.15); W, D_, H = .56, .36, .20
    for s in (1, -1): tijolo('cxl', (0, s * D_ / 2, H / 2), (W, .022, H), M_, .006, pai=g, torto=0, cortes=0); tijolo('cxl', (s * W / 2, 0, H / 2), (.022, D_, H), M_, .006, pai=g, torto=0, cortes=0)
    tijolo('cxf', (0, 0, .01), (W, D_, .02), M_, .004, pai=g, torto=0, cortes=0); rd = random.Random(4)
    if not tampa_: [bola('alg', (rd.uniform(-.21, .21), rd.uniform(-.12, .12), .105 + rd.uniform(0, .025)), (.085, .070, .050), massa('#FFFFFF', digital=.6, brilho=.1), g, seg=14) for _ in range(14)]
    T_ = None
    if tampa_: T_ = tijolo('cxt', (0, 0, H + .02), (W + .05, D_ + .05, .055), massa('#D9A26C', digital=.15, brilho=.15), .010, pai=g, torto=0, cortes=0)
    if furos: [prato('cxo', (x, -D_ / 2 - .012, zz), .017, .006, massa('#3A2418', digital=0), g, rot=(90, 0, 0), chanfro=.001) for x in (-.18, -.06, .06, .18) for zz in ((.13,) if tampa_ else (.07, .13))]
    return g
def coracao_b(loc=(0, 0, 0), e=1.0, pai=None, hexa='#E0243C', cara=True):
    """Coração de massinha com cara (dict: raiz, olhos, palp)."""
    g = vazio('cor', loc, pai, esc=e); o = bolha('crc', [((.075, 0, .060), (.110, .085, .100)), ((-.075, 0, .060), (.110, .085, .100)), ((0, 0, .02), (0, 0, -.150), .130, .022), ((.08, 0, .02), (0, 0, -.12), .085, .03), ((-.08, 0, .02), (0, 0, -.12), .085, .03)], massa(hexa, digital=.2, brilho=.8), .011, 7, g, mao=0); C_ = dict(raiz=g, olhos=[], palp=[], cabeca=g, bocas={})
    if cara:
        for s in (1, -1): ex = (s * .058, -.072, .050); ol = olho('oc%d' % s, ex, .042, g, (0, 0), iris='#4A1420', pupila=.66); C_['olhos'].append(ol); C_['palp'].append(palpebra('pc%d' % s, ex, (.0425, .040, .047), massa(hexa, digital=0, brilho=.8), g, .1, s * 5)); PARES.append((ol, C_['palp'][-1]))
        C_['bocas']['feliz'] = rolinho('crb', [(-.030, -.092, -.030), (0, -.094, -.046), (.030, -.092, -.030)], .008, massa('#5A0E1C', digital=0), g)
    return C_
def spray(loc=(0, 0, 0), e=1.0, pai=None, nome='VENENO'):
    """Borrifador de veneno com cara de aposentado (dict: raiz, olhos, palp)."""
    g = vazio('spr', loc, pai, esc=e); M_ = massa('#8FBF3F', digital=.1, brilho=.7); bolha('spc', [((0, 0, .06), (0, 0, .26), .115, .105), ((0, 0, .28), (0, 0, .36), .070, .042)], M_, .011, 6, g, mao=0); bolha('spg', [((0, .03, .44), (0, -.11, .45), .042, .034), ((0, 0, .38), (0, 0, .44), .034, .036)], massa('#E0243C', digital=0, brilho=.7), .009, 4, g, mao=0); rolinho('spk', [(0, -.050, .42), (0, -.075, .37), (0, -.065, .33)], .013, massa('#E0243C', digital=0, brilho=.7), g)
    tijolo('spr', (0, -.108, .085), (.170, .014, .072), massa('#FFF6E4', digital=0), .010, pai=g, torto=0, cortes=0); letras(nome, (0, -.118, .085), .036, massa('#8A1E1E', digital=0), FONTE, (90, 0, 0), .003, g); Z = dict(raiz=g, olhos=[], palp=[], cabeca=g, bocas={})
    for s in (1, -1): ex = (s * .044, -.092, .215); ol = olho('oz%d' % s, ex, .038, g, (0, 0), iris='#3A4A14', pupila=.62); Z['olhos'].append(ol); Z['palp'].append(palpebra('pz%d' % s, ex, (.0385, .036, .043), M_, g, .5, s * 5)); PARES.append((ol, Z['palp'][-1]))
    rolinho('spb', [(-.030, -.112, .150), (0, -.116, .156), (.030, -.112, .150)], .007, massa('#2B3A10', digital=0), g); return Z
def mala(loc=(0, 0, 0), e=1.0, pai=None, hexa='#8A5A3C'):
    g = vazio('mala', loc, pai, esc=e); tijolo('mla', (0, 0, .11), (.28, .11, .20), massa(hexa, digital=.3, brilho=.4), .03, pai=g, torto=0, cortes=0); rolinho('mlh', [(-.05, 0, .21), (-.04, 0, .255), (.04, 0, .255), (.05, 0, .21)], .012, massa('#5A3826', digital=0), g); [tijolo('mlf', (s * .075, -.056, .11), (.022, .010, .20), massa('#F4B92E', digital=0), .003, pai=g, torto=0, cortes=0) for s in (1, -1)]; return g
def mosquito_b(loc=(0, 0, 0), e=1.0, pai=None):
    g = vazio('mosq', loc, pai, esc=e); M_ = massa('#4A4458', digital=0, brilho=.6); bola('mqb', (0, .03, 0), (.022, .045, .022), M_, g, seg=14); bola('mqh', (0, -.028, .010), .026, M_, g, seg=14); [bola('mqo', (s * .014, -.046, .018), .012, liso('#FFFDF6', .2), g, seg=10) for s in (1, -1)]; [bola('mqp', (s * .014, -.057, .018), .006, massa('#1A1520', digital=0), g, seg=8) for s in (1, -1)]; rolinho('mqt', [(0, -.050, .004), (0, -.095, -.016)], .0045, M_, g); A = [bola('mqa', (s * .045, .02, .030), (.044, .020, .004), vidro('#DDF1FA', .20, .80), g, rot=(0, s * -20, 0), seg=14) for s in (1, -1)]; [setattr(o, 'visible_shadow', False) for o in A]; return g
