"""Turma da "Casa da Vó" em massinha. Cada função devolve um dicionário de peças (para posar/animar depois)."""
from massinha import *

PARES = []  # (olho, pálpebra): o brilho do olho some quando a pálpebra desce

CAR, CARE, CREME, ESC = '#E2913A', '#B9652A', '#FBE8C6', '#3A231C'


def palpebra(nome, c, r, mat, pai, fecha, gira=0):
    """Meia-casca da cor do pelo por cima do olho. fecha 0 (aberto) .. 1 (fechado); gira = inclinação da sobrancelha."""
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=24, radius=1.15)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, -1), clear_outer=True)
    ex = bmesh.ops.extrude_edge_only(bm, edges=[e for e in bm.edges if e.is_boundary])
    for v in [g for g in ex['geom'] if isinstance(g, bmesh.types.BMVert)]: v.co = v.co * 0.9
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    hx = next((k[0] for k, v in _mats_().items() if v is mat), CAR)
    o = _obj_(nome, me, massa(hx, digital=0, escala=.12, mancha=.02, calombo=0), pai); o.location = c; o.scale = r if not isinstance(r, (int, float)) else (r, r, r)
    # fecha=0 → casca toda para trás; fecha=1 → desce até a base
    o.rotation_euler = (R(-62 + 100 * fecha), R(gira), 0)
    return o


def _mats_():
    from massinha import _mats
    return _mats


def _obj_(nome, me, mat, pai):
    from massinha import _obj
    return _obj(nome, me, mat, pai)


def olho(nome, c, r, pai, mira=(0, 0), iris='#4A2A1A', pupila=0.62, chato=0.8):
    """Olho de massinha: bola branca brilhante, pupila chata encostada, dois pontinhos de luz."""
    e = vazio(nome, c, pai)
    bola(nome + '_b', (0, 0, 0), (r, r * chato, r * 1.12), liso('#FFFDF6', .18, coat=.6), e)
    mx, mz = mira
    d = Vector((mx * .4, -1, mz * .4)).normalized()
    c0 = Vector((d.x * r, d.y * r * chato, d.z * r * 1.12))
    pr = r * pupila
    q = d.to_track_quat('-Y', 'Z')
    pu = bola(nome + '_p', c0 * .87, (pr, pr * .28, pr * 1.08), liso(iris, .12, coat=1), e); pu.rotation_euler = q.to_euler()
    pi = bola(nome + '_q', c0 * .935, (pr * .66, pr * .27, pr * .74), liso('#120A08', .08, coat=1), e); pi.rotation_euler = q.to_euler()
    for dx, dz, k in ((-.36, .12, .24), (.32, -.34, .12)):
        b = bola(nome + '_l', c0 * .94 + q @ Vector((dx * pr, -pr * .27, dz * pr)), (pr * k, pr * k * .35, pr * k), liso('#ffffff', .2), e)
        b.rotation_euler = q.to_euler()
        b.data.materials[0] = emissao('#ffffff', 1.1)
    e['r'] = r; e['chato'] = chato
    return e


def mirar(e, mx, mz):
    """Muda para onde o olho olha (para animar): mx -1..1 (esquerda/direita da tela), mz -1..1 (baixo/cima)."""
    r, chato = e['r'], e['chato']; d = Vector((mx * .4, -1, mz * .4)).normalized()
    c0 = Vector((d.x * r, d.y * r * chato, d.z * r * 1.12)); q = d.to_track_quat('-Y', 'Z')
    ps = [c for c in e.children]; pu = next(c for c in ps if '_p' in c.name); pi = next(c for c in ps if '_q' in c.name); pr = pu.scale[0]
    pu.location = c0 * .87; pi.location = c0 * .935; luz = [c for c in ps if '_l' in c.name]
    for o in (pu, pi, *luz): o.rotation_euler = q.to_euler()
    for b, (dx, dz) in zip(sorted(luz, key=lambda o: -o.scale[0]), ((-.36, .12), (.32, -.34))): b.location = c0 * .94 + q @ Vector((dx * pr, -pr * .27, dz * pr))


def emissao(hexa, f):
    k = ('em', hexa, f)
    from massinha import _mats
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new('em'); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = cor(hexa); p.inputs['Emission Color'].default_value = cor(hexa); p.inputs['Emission Strength'].default_value = f
    _mats[k] = m; return m


def caramelo(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), palp=(.35, .35), sobr=(0, 0), orelha=(1, 0), boca='reta', pose='sentado', rabo=0):
    """Vira-lata caramelo. O BISCOITO. Assinatura: uma orelha em pé e a outra dobrada + medalha de biscoito; focinho creme, meia branca, cara séria (sem nada na boca, dono 26/12)."""
    P, C, K, N = massa(CAR), massa(CREME), massa(CARE), massa(ESC, digital=0, brilho=.6)
    z = vazio('caramelo', loc, rot=(0, 0, vira))
    if pose == 'sentado':
        bolha('corpo', [((0, .10, .20), (.215, .22, .2)), ((0, .04, .24), (0, -.04, .56), .18, .135), ((.15, .06, .15), (.105, .17, .15)), ((-.15, .06, .15), (.105, .17, .15))], P, .014, 10, z, mao=.01)
        bolha('peito', [((0, -.125, .42), (.105, .06, .15)), ((0, -.13, .31), (.075, .055, .1))], C, .01, 6, z)
        for s in (1, -1):
            bolha('perna', [((s * .085, -.10, .42), (s * .095, -.155, .07), .058, .05)], P, .01, 6, z)
            bolha('meia', [((s * .096, -.158, .12), (s * .097, -.165, .06), .054, .058), ((s * .098, -.205, .042), (.062, .078, .044))], C, .009, 6, z)
            bolha('patatras', [((s * .215, -.10, .045), (.062, .105, .046))], C, .009, 6, z)
            for d in (-.024, .024): rolinho('dedo', [(s * .098 + d, -.278, .035), (s * .098 + d, -.272, .058), (s * .098 + d, -.255, .073)], .0055, K, z)
        pesc = (0, -.055, .60)
        rb = rolinho('rabo', [(0, 0, 0), (.10, .12, -.02), (.27, .14, .04 + rabo * .1), (.36, .08, .18 + rabo * .15), (.33, .05, .27 + rabo * .2)], .05, P, z, raios=[1.1, 1.05, .95, .75, .12], loc=(0, .28, .10))
    elif pose == 'empe':
        bolha('corpo', [((0, .30, .40), (.165, .19, .165)), ((0, .30, .41), (0, -.12, .45), .15, .15), ((0, -.12, .45), (.155, .15, .17)), ((0, -.16, .50), (0, -.24, .60), .12, .105)], P, .014, 10, z, mao=.008)
        bolha('peito', [((0, -.245, .47), (.085, .05, .12))], C, .01, 6, z); PE = {}
        for s in (1, -1):
            for y, k in ((-.13, 'f'), (.36, 't')):
                q = PE[(s, k)] = vazio('quadril', (s * .098, y, .36), z)
                bolha('perna', [((0, 0, .02), (0, -.005 if k == 'f' else .02, -.22), .07 if k == 'f' else .082, .047)], P, .01, 6, q)
                bolha('meia', [((0, .0, -.20), (0, -.01, -.30), .050, .052), ((0, -.045, -.315), (.058, .075, .042))], C, .009, 6, q)
        pesc = (0, -.215, .60)
        rb = rolinho('rabo', [(0, 0, 0), (0, .10, .05), (.02, .17, .18), (.03, .14, .32), (.02, .06, .40)], .046, P, z, raios=[1.1, 1.05, .95, .75, .12], loc=(0, .43, .46))
    else:  # deitado, queixo no chão
        bolha('corpo', [((0, .42, .17), (.21, .22, .17)), ((0, .38, .19), (0, .0, .17), .17, .135), ((.17, .42, .12), (.09, .17, .12)), ((-.17, .42, .12), (.09, .17, .12))], P, .014, 10, z, mao=.01)
        for s in (1, -1):
            bolha('perna', [((s * .14, .02, .07), (s * .17, -.22, .05), .055, .048)], P, .01, 6, z)
            bolha('meia', [((s * .17, -.22, .048), (s * .175, -.30, .045), .05, .056)], C, .009, 6, z)
            bolha('patatras', [((s * .27, .28, .045), (.055, .11, .046))], C, .009, 6, z)
        pesc = (0, -.10, .20)
        rb = rolinho('rabo', [(0, 0, 0), (.12, .12, -.04), (.30, .12, -.04), (.42, .02, -.03), (.46, -.08, -.01)], .048, P, z, raios=[1.1, 1.05, .95, .75, .12], loc=(0, .60, .10))
    col = rolinho('coleira', [(math.cos(a) * .142, math.sin(a) * .135, 0) for a in [i * math.pi / 6 for i in range(12)]], .022, massa('#D8343B', brilho=.5), z, fechado=True, loc=(0, pesc[1] + .012, pesc[2] - .05), rot=(14, 0, 0))
    k_ = .78 if pose == 'deitado' else 1; mx_, my_, mz_ = 0, pesc[1] - (.167 if pose != 'empe' else .134), pesc[2] - {'sentado': .147, 'empe': .128}.get(pose, .128)          # medalha de biscoito com gotas
    prato('medalha', (mx_, my_, mz_), .058 * k_, .022, massa('#E3A85A', digital=0), z, rot=(80, 0, 0), chanfro=.008)
    for a, c in ((-.022, .016), (.020, .022), (.004, -.024), (.030, -.012), (-.028, -.014)): bola('gotach', (mx_ + a * k_, my_ - .014 + c * .17, mz_ + c * k_), (.009 * k_, .007, .009 * k_), massa('#5A2E18', digital=0), z)
    h = vazio('cabeca', (pesc[0], pesc[1], pesc[2] + .16), z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], sobr=[], orelhas=[], bocas={})
    bolha('cranio', [((0, .02, .05), (.215, .195, .19)), ((.1, -.03, -.035), (.115, .125, .11)), ((-.1, -.03, -.035), (.115, .125, .11))], P, .011, 10, h, mao=.007)
    bolha('focinho', [((0, -.185, -.055), (.112, .125, .083)), ((.052, -.215, -.078), (.066, .088, .062)), ((-.052, -.215, -.078), (.066, .088, .062)), ((0, -.06, .10), (0, -.17, .0), .036, .05)], C, .008, 7, h, mao=.005)
    bolha('nariz', [((0, -.318, -.012), (.05, .036, .036)), ((0, -.31, -.035), (.026, .03, .026))], liso(ESC, .16, coat=1), .006, 5, h, mao=0)
    rolinho('risco', [(0, -.309, -.045), (0, -.312, -.07), (0, -.305, -.095)], .007, N, h)
    BZ = {'reta': ((-.085, -.235, -.112), (-.045, -.283, -.118), (0, -.303, -.094), (.045, -.283, -.118), (.085, -.235, -.112)),
          'triste': ((-.066, -.268, -.128), (-.038, -.290, -.112), (0, -.303, -.094), (.038, -.290, -.112), (.066, -.268, -.128)),
          'feliz': ((-.105, -.215, -.07), (-.055, -.28, -.125), (0, -.303, -.094), (.055, -.28, -.125), (.105, -.215, -.07))}
    for nb, bz in BZ.items():
        T['bocas'][nb] = rolinho('boca', bz, .0075, N, h); T['bocas'][nb].hide_render = nb != boca
    for i, s in enumerate((-1, 1)):  # -1 = esquerda da tela
        ex = (s * .088, -.148, .075)
        T['olhos'].append(olho('olho%d' % i, ex, .064, h, mira))
        T['palp'].append(palpebra('palp%d' % i, ex, (.064, .064 * .92, .064 * 1.12), P, h, palp[i], s * sobr[i])); PARES.append((T['olhos'][-1], T['palp'][-1]))
        T['sobr'].append(rolinho('sobr', [(s * .045, -.182, .165 + sobr[i] * -.0009), (s * .09, -.18, .178), (s * .135, -.155, .165 + sobr[i] * .0012)], .0155, C, h, raios=[.8, 1.1, .7]))
    # orelha em pé (esquerda da tela) e orelha dobrada (direita)
    def em_pe(s, k):
        g = vazio('orelha', (s * .125, .03, .185), h, (8, s * (14 + 10 * (1 - k)), 0))
        bolha('o', [((0, 0, -.03), (s * .01, 0, .17), .07, .024), ((0, 0, .03), (.068, .028, .085))], P, .009, 7, g)
        bolha('od', [((0, -.024, .045), (.038, .016, .062))], massa('#F0A9A0'), .007, 5, g)
        return g
    def dobrada(s):
        g = vazio('orelha', (s * .135, .0, .17), h, (0, 0, 0))
        bolha('o', [((s * -.02, .02, -.02), (s * .055, -.0, .055), .058, .052), ((s * .06, -.005, .055), (s * .125, -.06, -.055), .052, .028), ((s * .10, -.035, -.005), (.048, .024, .07), (0, s * -25, 0))], K, .009, 7, g)
        return g
    T['orelhas'] = [em_pe(-1, orelha[0]), dobrada(1)]; T['rabo'] = rb
    if pose == 'empe': T['pernas'] = PE
    return T


def mancha(nome, o, f, mat, pai, esp=.007, folga=.0015):
    """Placa fina de massinha de outra cor colada por cima de `o`, só onde f(ponto) > 0; a borda acompanha a linha f = 0."""
    bm = bmesh.new(); bm.from_mesh(o.data); val = {v: f(v.co) for v in bm.verts}
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if val[v] <= 0 and all(val[e.other_vert(v)] <= 0 for e in v.link_edges)], context='VERTS')
    bm.normal_update(); nn = {v: v.normal.copy() for v in bm.verts}; h_ = .002
    for v in bm.verts:
        if f(v.co) > 0: continue
        for _ in range(4):
            a = f(v.co); g = Vector([(f(v.co + d) - f(v.co - d)) / (2 * h_) for d in (Vector((h_, 0, 0)), Vector((0, h_, 0)), Vector((0, 0, h_)))]); g -= nn[v] * g.dot(nn[v])
            if g.length_squared < 1e-6: break
            p = g * (-a / g.length_squared); v.co += p if p.length < .012 else p.normalized() * .012
    for _ in range(4):          # alisa a borda
        nv = {}
        for v in bm.verts:
            vz = [e.other_vert(v).co for e in v.link_edges if e.is_boundary]
            if len(vz) == 2: nv[v] = v.co * .5 + (vz[0] + vz[1]) * .25
        for v, c in nv.items(): v.co = c
    for v in bm.verts: v.co += nn[v] * folga
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.clear(); p_ = _obj_(nome, me, mat, pai)
    p_.location = o.location; p_.rotation_euler = o.rotation_euler; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    s = p_.modifiers.new('s', 'SOLIDIFY'); s.thickness = esp; s.offset = 1; b = p_.modifiers.new('b', 'BEVEL'); b.width = esp * .5; b.segments = 3; b.limit_method = 'ANGLE'
    return p_


PELE_VO, LIMA, LIMA2, VINHO, OURO = '#E3AB88', '#A6D42A', '#86B31C', '#A81C34', '#E9B93A'


def relogio(pai, p, q):
    """Relógio de pulseira vermelha: anel em volta do braço em p, virado na direção de q."""
    g = vazio('relogio', p, pai); g.rotation_euler = (Vector(q) - Vector(p)).to_track_quat('Z', 'Y').to_euler()
    rolinho('puls', [(math.cos(a) * .056, math.sin(a) * .056, 0) for a in [k * math.tau / 10 for k in range(10)]], .013, massa('#D8202E', digital=0, brilho=.6), g, fechado=True)
    prato('mostr', (0, .064, 0), .024, .014, liso(OURO, .25, .7), g, rot=(90, 0, 0), chanfro=.004); return g


def frente(o, x, zz):
    """Ponto e normal da frente da roupa em (x, z)."""
    from mathutils.bvhtree import BVHTree
    T = BVHTree.FromPolygons([v.co for v in o.data.vertices], [list(p.vertices) for p in o.data.polygons]); h = T.ray_cast(Vector((x, -1, zz)), Vector((0, 1, 0))); return h[0], h[1]


def volta(objs, P0, k, n=72, folga=.010):
    """Pontos de uma volta completa em torno do pescoço, colada na roupa: corta os objetos por um plano inclinado (nuca alta, peito baixo).
    objs = [(objeto, deslocamento)]; P0 = centro do pescoço; k = inclinação. Devolve [(ponto, normal)]."""
    from mathutils.bvhtree import BVHTree
    vs, fs = [], []
    for o, d in objs:
        b = len(vs); vs += [v.co + Vector(d) for v in o.data.vertices]; fs += [[b + i for i in p.vertices] for p in o.data.polygons]
    T = BVHTree.FromPolygons(vs, fs); P0 = Vector(P0); r = []
    for i in range(n):
        a = math.tau * i / n; d = Vector((math.sin(a), -math.cos(a), -k * math.cos(a) * (1 if math.cos(a) > 0 else .30))); hit = T.ray_cast(P0 + d * 1.2, -d)
        if hit[0] is not None: r.append((hit[0], hit[1]))
    for _ in range(3): r = [((r[i - 1][0] + r[i][0] * 2 + r[(i + 1) % len(r)][0]) / 4, (r[i - 1][1] + r[i][1] * 2 + r[(i + 1) % len(r)][1]).normalized()) for i in range(len(r))]
    return [(p + nn * folga, nn) for p, nn in r]


def no_pescoco(objs, zn, rx=.080, y0=-.03, fr=.19, tras=.115, cai=.178, n=96, folga=.009):
    """Volta de cordão no pescoço: U estreito na frente e rente à nuca atrás, encostada na superfície mais próxima (pele, gola ou roupa).
    objs = objeto ou (objeto, deslocamento); zn = altura na lateral do pescoço; rx = meia largura; y0 = centro; fr/tras = quanto avança e recua; cai = quanto desce no peito."""
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); vs, fs = [], []
    for o in objs:
        o, d0 = o if isinstance(o, tuple) else (o, (0, 0, 0)); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); b = len(vs); vs += [v.co + Vector(d0) for v in me.vertices]; fs += [[b + i for i in p.vertices] for p in me.polygons]; bpy.data.meshes.remove(me)
    T = BVHTree.FromPolygons(vs, fs); r = []
    for i in range(n):
        a = math.tau * i / n; c, s = math.cos(a), math.sin(a)
        g = Vector((rx * s * (1 + .18 * c), y0 - fr * c, zn - cai * c ** 1.15)) if c > 0 else Vector((rx * s, y0 - tras * c, zn - .012 * c)); q, nn, *_ = T.find_nearest(g); d = (g - q); r.append((q, d.normalized() if d.length > .004 and d.dot(nn) > 0 else nn))
    r = [(p + nn * folga, nn) for p, nn in r]
    for _ in range(4): r = [((r[i - 1][0] + r[i][0] * 2 + r[(i + 1) % n][0]) / 4, (r[i - 1][1] + r[i][1] * 2 + r[(i + 1) % n][1]).normalized()) for i in range(n)]
    return r


def elos(pts, passo, mat, pai, tam=(.019, .0115), fio=.0044):
    """Corrente de elos de verdade ao longo da volta."""
    P = [p for p, _ in pts]; L = [(P[(i + 1) % len(P)] - P[i]).length for i in range(len(P))]; N_ = 2 * round(sum(L) / passo / 2); alvo, ac, i = 0, 0, 0
    for k in range(N_):
        alvo = sum(L) * k / N_
        while ac + L[i] < alvo: ac += L[i]; i += 1
        t = (P[(i + 1) % len(P)] - P[i]).normalized(); c = P[i] + t * (alvo - ac); n = pts[i][1]; b = t.cross(n).normalized()
        n = b.cross(t); u = b if k % 2 == 0 else (b * .35 + n * .94)
        rolinho('elo', [tuple(c + t * tam[0] * math.cos(q) + u * tam[1] * math.sin(q)) for q in [j * math.tau / 8 for j in range(8)]], fio, mat, pai, fechado=True)


def vo(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), pose='cintura', boca='reta', sol=False):
    """Vó (desenho escolhido pelo dono, 26/12). Assinatura: conjuntinho verde-limão de manga bufante + raiz branca no cabelo escuro cacheado.
    Apoio: óculos vinho retangular, unha e relógio vermelhos, pano de prato no ombro. sol=True = óculos escuro vermelho (só na hora da sentença)."""
    PELE, VE, VE2, CAB, N = massa(PELE_VO, sss=.2), massa(LIMA), massa(LIMA2), massa('#33221E', brilho=.5), massa(ESC, digital=0, brilho=.5)
    AR, OU, UN, AREIA = massa(VINHO, digital=0, brilho=.75), liso(OURO, .25, .7), massa('#D8202E', digital=0, brilho=.8), massa('#EAD3B6', digital=0)
    z = vazio('vo', loc, rot=(0, 0, vira))
    bolha('shorts', [((0, 0, .50), (.240, .200, .11)), ((.122, -.005, .47), (.136, -.005, .345), .128, .124), ((-.122, -.005, .47), (-.136, -.005, .345), .128, .124)], VE2, .013, 5, z, mao=.008)
    ves = bolha('vestido', [((0, 0, .505), (.284, .268, .095)), ((0, 0, .560), (0, 0, .68), .268, .240), ((0, -.02, .68), (.240, .210, .17)), ((0, 0, .83), (.212, .162, .11))], VE, .014, 8, z, mao=.010)
    rolinho('barra', [(math.cos(a) * .283, math.sin(a) * .268, .470 + .010 * math.sin(a * 5)) for a in [k * math.tau / 24 for k in range(24)]], .017, VE, z, fechado=True)
    BR, PN = {}, {}
    for s in (1, -1):
        rolinho('punho', [(s * .136 + math.cos(a) * .122, -.005 + math.sin(a) * .122, .245) for a in [k * math.tau / 12 for k in range(12)]], .012, VE2, z, fechado=True)
        zp = PN[s] = vazio('pernadavo', (0, 0, 0), z)
        rolinho('pernav', [(s * .125, 0, .34), (s * .128, 0, .2), (s * .125, -.005, .07)], .056, PELE, zp, raios=[1.15, 1.08, .92])
        bolha('pe', [((s * .125, -.055, .068), (.054, .105, .034))], PELE, .009, 6, zp)
        for k in range(4): bola('unhape', (s * (.092 + k * .022), -.152 + abs(k - 1) * .006, .082), (.0085, .010, .006), UN, zp, seg=12)
        tijolo('sola', (s * .125, -.055, .022), (.130, .250, .044), AREIA, .014, (0, 0, 0), zp, torto=0, cortes=2)
        fita('tira', [(s * .125, -.128, .096), (s * .125, -.105, .112), (s * .125, -.080, .114)], .118, .012, AREIA, zp)
        rolinho('tornoz', [(s * .125 + math.cos(a) * .060, .012 + math.sin(a) * .060, .122) for a in [k * math.tau / 10 for k in range(10)]], .012, AREIA, zp, fechado=True)
        for k in (-1, 0, 1): bola('fivela', (s * .125 + k * .026, -.112, .117), (.012, .010, .008), OU, zp, seg=14)
        mg = [((s * .232, 0, .795), (.108, .118, .092)), ((s * .272, -.002, .735), (.082, .098, .040))] + [((s * (.170 + .03 * abs(math.sin(a))), math.cos(a) * .05, .872), (s * (.262 + .055 * abs(math.sin(a))), math.cos(a) * .108, .765), .018, .024) for a in [k * math.pi / 6 for k in range(7)]]
        bolha('manga', mg, VE, .0105, 4, z, mao=.006)
        if pose == 'cintura':
            pts = [(s * .25, 0, .77), (s * .40, .02, .66), (s * .40, -.06, .54), (s * .265, -.14, .53)]
        elif isinstance(pose, dict) and s in pose: pts = [(s * .25, 0, .77), *pose[s]]
        elif pose == 'alto': pts = [(s * .25, 0, .77), (s * .37, -.02, .92), (s * .36, -.03, 1.22), (s * .33, -.03, 1.50)]
        else:
            pts = [(s * .25, 0, .77), (s * .34, -.02, .62), (s * .34, -.06, .46), (s * .33, -.10, .36)]
        omb = BR[s] = vazio('ombro', pts[0], z); pts = [(a - pts[0][0], b - pts[0][1], c - pts[0][2]) for a, b, c in pts]
        rolinho('braco', pts, .05, PELE, omb, raios=[1.1] + [1] * (len(pts) - 3) + [.9, .85])
        mx = pts[-1]; q = tuple(Vector(mx).lerp(Vector(pts[-2]), .30))
        if s == 1: relogio(omb, tuple(Vector(mx).lerp(Vector(pts[-2]), .36 if pose != 'cintura' else .40)), pts[-2])
        bolha('mao', [(mx, (.056, .05, .05)), ((mx[0] - s * .03, mx[1] - .03, mx[2] + .012), (mx[0] - s * .075, mx[1] - .05, mx[2] + .01), .021, .018), ((mx[0] - s * .03, mx[1] - .035, mx[2] - .022), (mx[0] - s * .075, mx[1] - .055, mx[2] - .022), .021, .018)], PELE, .007, 5, omb)
        for dy, dz in ((-.058, .012), (-.063, -.020)): bola('unha', (mx[0] - s * .086, mx[1] + dy, mx[2] + dz), (.014, .012, .011), UN, omb, seg=14)
    for zp in PN.values():          # a perna gira no quadril
        zp.location = (0, 0, .34)
        for c in zp.children: c.location.z -= .34
    # pano de prato no ombro
    fita('pano', [(-.17, .15, .74), (-.17, .10, .905), (-.17, -.02, .955), (-.17, -.145, .885), (-.175, -.230, .74), (-.175, -.262, .62)], .15, .014, massa('#FDF7EA'), z)
    for zz in (.665, .64): fita('lis', [(-.175, -.2625, zz + .008), (-.175, -.2635, zz - .008)], .152, .016, massa('#D8343B', digital=0), z)
    h = vazio('cabeca', (0, -.02, 1.10), z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], bracos=BR, pernas=PN)
    pes = bolha('pescoco', [((0, .01, -.14), (0, .015, -.24), .095, .10)], PELE, .012, 5, h)
    V = no_pescoco([ves, (pes, (0, -.02, 1.10))], .945, rx=.115, y0=-.01, fr=.20, tras=.12, cai=.185, folga=.0055); rolinho('cordao', [tuple(p) for p, _ in V[::3]], .0072, OU, z, fechado=True)      # cordão com medalha, dando a volta no pescoço
    p, n = frente(ves, 0, V[0][0].z - .030); prato('medalhao', tuple(p + n * .006), .032, .012, OU, z, rot=(90 - math.degrees(math.asin(max(-1, min(1, n.z)))), 0, 0), chanfro=.003)
    bolha('rosto', [((0, 0, .005), (.205, .2, .220)), ((.092, -.05, -.080), (.118, .122, .100)), ((-.092, -.05, -.080), (.118, .122, .100)), ((0, -.06, -.145), (.090, .09, .062))], PELE, .011, 10, h, mao=.006)
    for s in (1, -1):
        bola('bochecha', (s * .128, -.158, -.080), (.044, .018, .034), massa('#EE9A86', digital=0, mancha=0, calombo=0), h, rot=(12, 0, s * 32))
        T['olhos'].append(olho('ov%d' % s, (s * .078, -.168, .022), .046, h, mira, iris='#3B2418', pupila=.6))
        T['palp'].append(palpebra('pv%d' % s, (s * .078, -.168, .022), (.046, .043, .052), PELE, h, .36, s * 4)); PARES.append((T['olhos'][-1], T['palp'][-1]))
        # óculos retangular vinho
        pts = [(s * x, 0, q) for x, q in ((-.062, .046), (.0, .050), (.070, .054), (.082, .040), (.076, -.020), (.058, -.046), (.0, -.050), (-.050, -.044), (-.066, -.020), (-.070, .030))]
        rolinho('aro', pts, .0125, AR, h, fechado=True, loc=(s * .086, -.234, .020), rot=(4, 0, s * 12))
        lente = tijolo('lentesol', (s * .090, -.232, .022), (.150, .010, .100), liso('#E3122A', .06, .1, 1), .004, (4, 0, s * 12), h, torto=0, cortes=0); lente.hide_render = not sol; T.setdefault('sol', []).append(lente)
        rolinho('haste', [(s * .168, -.205, .058), (s * .210, -.10, .052), (s * .222, .02, .03)], .009, AR, h)
        rolinho('sobrv', [(s * .030, -.200, .100), (s * .078, -.200, .122), (s * .135, -.168, .104)], .0098, massa('#4A3029', digital=0), h, raios=[1.1, 1.1, .5])
        rolinho('argola', [(s * .214 + math.cos(a) * .006 * s, -.070 + math.cos(a) * .020, -.100 + math.sin(a) * .024) for a in [k * math.tau / 10 for k in range(10)]], .0068, OU, h, fechado=True)
    rolinho('ponte', [(-.022, -.238, .036), (0, -.246, .044), (.022, -.238, .036)], .0105, AR, h)
    bolha('narizv', [((0, -.235, -.045), (.041, .046, .036)), ((0, -.205, .0), (.022, .03, .05))], PELE, .007, 6, h)
    bv = {'reta': [(-.06, -.222, -.128), (-.02, -.238, -.12), (.02, -.238, -.12), (.06, -.222, -.128)], 'feliz': [(-.085, -.200, -.098), (-.040, -.234, -.136), (.040, -.234, -.136), (.085, -.200, -.098)],
          'torta': [(-.06, -.222, -.135), (-.02, -.238, -.125), (.03, -.236, -.115), (.075, -.21, -.1)], 'aberta': [(math.cos(k) * .054, -.232 + .012 * abs(math.cos(k)), -.134 + math.sin(k) * .040) for k in [j * math.tau / 14 for j in range(14)]]}[boca]
    if boca == 'aberta': bola('bocaa', (0, -.222, -.134), (.050, .026, .037), massa('#5A1420', digital=0), h, seg=22); bola('bocal', (0, -.236, -.154), (.030, .014, .014), massa('#EE6E80', digital=0, brilho=.6), h, seg=16); rolinho('bocav', bv, .0105, massa('#B8344A', digital=0, brilho=.6), h, fechado=True)
    else: rolinho('bocav', bv, .0115, massa('#B8344A', digital=0, brilho=.6), h, raios=[.7, 1.1, 1.1, .7])
    # cabelo escuro mecha por mecha: puxado para trás, ondulado até o queixo, ponta virada; as da frente nascem brancas
    cb = [((0, .050, .055), (.214, .188, .188)), ((0, .115, -.080), (.205, .110, .150))] + [((s * .205, .045, .080), (s * .222, .045, -.130), .055, .050) for s in (1, -1)]
    rolinho('risca', [(0, -.120, .196), (0, -.060, .236), (0, .02, .246), (0, .10, .225)], .022, massa('#D9D0CB', digital=0), h)
    bolha('cabelo', cb, CAB, .012, 7, h, mao=.010); CB2, BRC = massa('#4A332C', brilho=.5), massa('#D9D0CB', digital=0); rd = random.Random(8)
    for s in (1, -1):
        for k in range(7):
            y = -.112 + k * .043; topo = .238 - .30 * max(0, abs(y - .02) - .03) - .012 * (k == 0); w = rd.uniform(-.008, .008); fim = -.158 + .020 * (k % 3) + w; ab = .014 * (k % 2)
            base = [(.012, topo), (.080, topo + .006), (.158 + w, topo - .050), (.222 + ab, .098), (.254 + ab, .030), (.262 + ab, -.030), (.262 + ab, -.085), (.268 + ab, fim + .012), (.292 + ab, fim - .018), (.326 + ab, fim - .008), (.334 + ab, fim + .024), (.312 + ab, fim + .036), (.300 + ab, fim + .016)]
            pts = [(s * (x + (.017 * math.sin(k * 1.9 + j * 1.75) if 2 < j < 9 else 0)), y + min(j, 4) * .004 + (.016 * math.cos(k * 1.9 + j * 1.75) if 2 < j < 9 else 0), zz) for j, (x, zz) in enumerate(base)]
            m_ = CAB if k % 2 == 0 else CB2; rolinho('mecha', pts, .034, m_, h, raios=[.75, .95, 1.05, 1.1, 1.1, 1.05, 1.05, 1, .92, .80, .66, .50, .15])
            if k < 4:          # mecha branca fina, deitada em cima da escura, que vai afinando
                rr = [.030, .029, .023, .014, .003]; RE = (.75, .95, 1.05, 1.1, 1.1); fio = []
                for j in range(5 - (k > 1)): q_ = Vector(pts[j]); nn = (q_ - Vector((0, .04, .05))).normalized(); fio.append(tuple(q_ + nn * (.034 * RE[j] - rr[j] * .55)))
                rolinho('raiz', fio, .030, BRC, h, raios=[x / .030 for x in rr[:len(fio) - 1]] + [.08])
            if k in (1, 3, 5): rolinho('cachinho', [(s * (.205 + .022 * math.cos(q * 1.3)), y + .030 * math.sin(q * 1.3), .02 - q * .021) for q in range(10)], .020, m_, h, raios=[.6, 1, 1.05, 1.05, 1, 1, .95, .85, .6, .2])
    return T


def gato(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), palp=.42, rabo=0, pose='sentado'):
    """Petisco, o gato. Assinatura: focinho preto, de quem enfiou a cara no café. Apoio: máscara marrom com risco branco, pinta na pata, orelhão pontudo."""
    MA, PR, BR_, RS = massa('#6B4A3C'), massa('#2A1B18', brilho=.5), massa('#FBF3E6'), massa('#EDA99E', digital=0); z = vazio('gato', loc, rot=(0, 0, vira))
    PE = {}; pc = (0, -.035, .475)
    if pose == 'sentado':
        cp = bolha('gtcorpo', [((0, .11, .150), (.150, .165, .145)), ((0, .06, .19), (0, -.015, .37), .128, .088), *[((s * .105, .05, .105), (.075, .125, .100)) for s in (1, -1)]], MA, .011, 8, z, mao=.008)
        mancha('peito', cp, lambda p: min(-.030 - p.y - abs(p.x) * .45 + (p.z - .2) * .16, .5), BR_, z, .008)
        for s in (1, -1):
            pt = bolha('gtperna', [((s * .056, -.070, .285), (s * .062, -.112, .055), .044, .036), ((s * .064, -.140, .034), (.044, .060, .033))], BR_, .009, 6, z)
            if s == 1: mancha('pinta', pt, lambda p: 1 - math.sqrt(((p.x - .085) / .042) ** 2 + ((p.y + .125) / .060) ** 2 + ((p.z - .150) / .040) ** 2), massa('#3A2A26', digital=0), z, .006)
            bolha('gttras', [((s * .135, -.045, .036), (.046, .085, .036))], BR_, .009, 6, z)
            for d in (-.016, .016): rolinho('dedo', [(s * .064 + d, -.196, .026), (s * .064 + d, -.193, .044), (s * .064 + d, -.180, .058)], .0045, MA, z)
        rb = rolinho('gtrabo', [(0, 0, 0), (.10, .10, -.012), (.21, .06, -.010), (.27, -.06, -.004), (.26, -.18, .004 + rabo * .06), (.20, -.25, .016 + rabo * .12), (.17, -.262, .020 + rabo * .14)], .036, PR, z, raios=[1.1, 1.05, 1, .98, .95, .85, .1], loc=(.02, .23, .045))
    else:          # em pé, para andar: barriga e pernas brancas, rabo em gancho
        cp = bolha('gtcorpo', [((0, .27, .285), (.118, .150, .122)), ((0, .26, .29), (0, -.06, .30), .110, .104), ((0, -.08, .31), (.106, .11, .114)), ((0, -.10, .34), (0, -.17, .41), .084, .074)], MA, .011, 8, z, mao=.008)
        mancha('peito', cp, lambda p: min(max(.232 - p.z, -.150 - p.y - abs(p.x) * .45 + (.42 - p.z) * .10), .5), BR_, z, .008)
        for s in (1, -1):
            for y, k in ((-.10, 'f'), (.33, 't')):
                q = PE[(s, k)] = vazio('quadril', (s * .064, y, .235), z); pt = bolha('gtperna', [((0, 0, .015), (0, -.006 if k == 'f' else .014, -.170), .047 if k == 'f' else .055, .035), ((0, -.026, -.200), (.041, .058, .032))], BR_, .009, 6, q)
                if s == 1 and k == 'f': mancha('pinta', pt, lambda p: 1 - math.sqrt(((p.x - .022) / .036) ** 2 + ((p.y + .016) / .050) ** 2 + ((p.z + .070) / .036) ** 2), massa('#3A2A26', digital=0), q, .006)
        rb = rolinho('gtrabo', [(0, 0, 0), (0, .09, .05), (.01, .13, .20), (.02, .11, .34), (.05, .05, .42), (.08, 0, .40)], .034, PR, z, raios=[1.15, 1.08, 1, .95, .88, .1], loc=(0, .37, .34)); pc = (0, -.215, .500)
    h = vazio('cabeca', pc, z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], orelhas=[], rabo=rb)
    cr = bolha('gtcranio', [((0, 0, .02), (.158, .130, .122)), *[((s * .072, -.040, -.035), (.080, .078, .064)) for s in (1, -1)], *[((s * .030, -.112, -.036), (.042, .038, .031)) for s in (1, -1)], ((0, -.100, -.064), (.034, .032, .022))], BR_, .0085, 7, h, mao=.005)
    def masc(p):
        fr = min(1, max(0, -p.y * 14)); risco = (.007 + .030 * min(1, max(0, (.075 - p.z) / .095))) * fr * min(1, max(0, (.150 - p.z) * 30))
        return min(p.z + .030 + abs(p.x) * .10 + (0 if p.y < 0 else p.y * .5), abs(p.x) - risco + (0 if fr else 1))
    mancha('mascara', cr, masc, MA, h, .007)
    mancha('focinhopreto', cr, lambda p: min(1 - math.sqrt((p.x / (.046 + .30 * max(0, -.010 - p.z))) ** 2 + ((p.z + .028) / .046) ** 2), (-.075 - p.y) * 20), PR, h, .010)
    bolha('gtnariz', [((0, -.158, -.012), (.022, .014, .014)), ((0, -.158, -.022), (.011, .012, .012))], liso('#120B0A', .14, coat=1), .004, 4, h, mao=0)
    for s in (1, -1): rolinho('gtboca', [(0, -.166, -.040), (s * .014, -.163, -.058), (s * .036, -.148, -.060)], .0042, massa('#8A6A60', digital=0), h)
    for s in (1, -1):
        for k, (dz, dx) in enumerate(((.012, 0), (-.004, .012), (-.020, 0))): rolinho('bigodeg', [(s * .062, -.130, -.038 + dz * .6), (s * (.135 + dx), -.150, -.036 + dz * 2), (s * (.205 + dx), -.135, -.050 + dz * 3.2)], .0030, liso('#FFFFFF', .3), h, raios=[1, .8, .3])
        g = vazio('orelha', (s * .092, .020, .098), h, (6, s * 15, s * -8)); g.scale = (1, .55, 1)
        bolha('o', [((0, 0, -.02), (s * .010, 0, .165), .066, .010), ((s * -.012, 0, .02), (.060, .040, .060))], PR, .008, 5, g, mao=.004); bolha('od', [((0, -.045, .012), (s * .008, -.024, .118), .042, .009)], RS, .007, 4, g, mao=0)
        rolinho('tufo', [(s * .008, 0, .155), (s * .011, 0, .180), (s * .016, .002, .198)], .009, PR, g, raios=[1.2, .7, .15]); T['orelhas'].append(g)
        for k in range(3): rolinho('pelo', [(s * -.030, -.040, .0 + k * .012), (s * (-.020 + k * .008), -.070, .032 + k * .014), (s * (-.006 + k * .01), -.068, .058 + k * .012)], .0048, BR_, g, raios=[1, .8, .2])
        ex = (s * .064, -.104, .026); e = olho('og%d' % s, ex, .043, h, mira, iris='#CDBF5A', pupila=.74); next(c for c in e.children if '_q' in c.name).scale = (.0095, .008, .027); T['olhos'].append(e)
        T['palp'].append(palpebra('pg%d' % s, ex, (.043, .040, .048), MA, h, palp, s * -9)); PARES.append((e, T['palp'][-1]))
    T['pernas'] = PE; T['corpo'] = cp
    return T


def potinho(loc, hexa='#B24BC4', racao=True, vira=0):
    """Pote de ração com orelha de gato (o do Petisco)."""
    g = vazio('potinho', loc, rot=(0, 0, vira)); m = massa(hexa, digital=0, brilho=.65)
    prato('pbase', (0, 0, .045), .150, .090, m, g, r2=.125, chanfro=.016); rolinho('pborda', [(math.cos(a) * .112, math.sin(a) * .112, .090) for a in [k * math.tau / 14 for k in range(14)]], .015, m, g, fechado=True); prato('pfundo', (0, 0, .090), .102, .006, massa('#7E2F8E', digital=0), g, chanfro=.001)
    for s in (1, -1): bolha('porelha', [((s * .078, -.100, .060), (s * .092, -.112, .122), .036, .010)], m, .008, 4, g, mao=0)
    if racao:
        rd = random.Random(3)
        for _ in range(7): bola('graoz', (rd.uniform(-.24, .24), rd.uniform(-.24, -.17), .010), .013, massa('#A8703C', digital=0), g, seg=12)
    return g


def fita(nome, pts, larg, esp, mat, pai=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Tira chata de massinha (pano, faixa) que segue os pontos; largura no eixo X."""
    from mathutils.geometry import interpolate_bezier
    P = [Vector(p) for p in pts]; fino = []
    for i in range(len(P) - 1):
        a, b = P[i], P[i + 1]; ta = (P[i + 1] - P[max(0, i - 1)]) / 6; tb = (P[min(len(P) - 1, i + 2)] - P[i]) / 6
        fino += interpolate_bezier(a, a + ta, b - tb, b, 8)[:-1]
    fino.append(P[-1])
    bm = bmesh.new(); linhas = []
    for i, p in enumerate(fino):
        w = [bm.verts.new((p.x + (k / 8 - .5) * larg, p.y + .004 * math.sin(k * 1.7 + i * .5), p.z)) for k in range(9)]; linhas.append(w)
    for a, b in zip(linhas, linhas[1:]):
        for k in range(8): bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    me = bpy.data.meshes.new(nome); bm.normal_update(); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    from massinha import _obj
    o = _obj(nome, me, mat, pai); o.location = loc; o.rotation_euler = [R(a) for a in rot]
    s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = esp; s.offset = 0
    b = o.modifiers.new('b', 'BEVEL'); b.width = esp * .45; b.segments = 3; b.limit_method = 'ANGLE'
    return o


def piscar(p, fecha):
    p.rotation_euler[0] = R(-62 + 100 * fecha)


def lingua(pai):
    """Língua de fora (calor)."""
    return bolha('lingua', [((.0, -.285, -.13), (.0, -.315, -.20), .032, .03)], massa('#F0788A', brilho=.6), .006, 5, pai, mao=0)


def gota(pai, c, r=.022):
    return bolha('gota', [((c[0], c[1], c[2]), r), ((c[0], c[1], c[2]), (c[0], c[1], c[2] + r * 2), r * .7, r * .15)], liso('#8FD8F5', .08, coat=1), .005, 3, pai, mao=0)


def braco_vo(loc=(0, 0, 0), rot=(0, 0, 0)):
    """Braço da vó entrando em cena (mão aberta apontando para -> +Y local): unha e relógio vermelhos, manga verde-limão. Devolve o vazio."""
    g = vazio('braco', loc, rot=rot); PELE, UN = massa(PELE_VO, sss=.2), massa('#D8202E', digital=0, brilho=.8); D = [((x, .05, 0), (x * 1.25, .165 - abs(x + .008) * .5, -.004)) for x in (-.052, -.018, .018, .052)]
    bolha('antebraco', [((0, -1.3, 0), (0, -.12, 0), .085, .058)], PELE, .012, 8, g)
    bolha('mao', [((0, 0, 0), (.075, .085, .038)), *[(a, b, .023, .019) for a, b in D], ((-.06, -.02, 0), (-.125, .055, .0), .025, .02)], PELE, .008, 4, g)
    for _, b in D: bola('unha', (b[0], b[1] + .008, b[2] + .011), (.0125, .015, .010), UN, g, seg=14)
    bola('unha', (-.132, .062, .012), (.013, .015, .010), UN, g, seg=14)
    bolha('mangab', [((0, -1.25, 0), (0, -.90, 0), .17, .150), ((0, -.88, 0), (.135, .05, .135))], massa(LIMA), .014, 6, g)
    rolinho('pulseira', [(math.cos(a) * .068, -.17, math.sin(a) * .068) for a in [k * math.tau / 10 for k in range(10)]], .015, massa('#D8202E', digital=0, brilho=.6), g, fechado=True); prato('mostr', (0, -.17, .080), .030, .014, liso(OURO, .25, .7), g, chanfro=.004)
    return g


def acertar_brilhos():
    for e, p in PARES:
        if e.get('oculto'): continue
        fecha = (math.degrees(p.rotation_euler[0]) + 62) / 100
        l = sorted([c for c in e.children if '_l' in c.name], key=lambda o: -o.scale[0])
        l[0].hide_render = fecha > .47; l[1].hide_render = fecha > .8


def gamba(loc=(0, 0, 0), vira=0, palp=.45):
    """Cabeça e ombros do gambá (dorme na casinha dos outros). Focinho para -Y."""
    g = vazio('gamba', loc, rot=(0, 0, vira)); CZ, CR, PR, RS = massa('#A39EAD'), massa('#F6EFE4'), massa('#3A231C'), massa('#F29AA6', digital=0)
    # sentado: barriga de pera, ombro caído, coxas e o rabo pelado de rato enrolado no chão
    bolha('gcorpo', [((0, .035, -.150), (.118, .108, .095)), ((0, .02, -.075), (.088, .080, .075)), ((0, .005, -.02), (.070, .062, .055)),
                     *[((s_ * .095, -.03, -.185), (.055, .085, .058)) for s_ in (-1, 1)], *[((s_ * .078, -.005, -.065), (s_ * .098, -.070, -.150), .032, .024) for s_ in (-1, 1)]], CZ, .010, 9, g)
    for s_ in (-1, 1):
        bolha('gpata', [((s_ * .100, -.080, -.158), (.024, .026, .018)), *[((s_ * .100 + d, -.085, -.160), (s_ * .100 + d * 1.5, -.112, -.166), .008, .006) for d in (-.013, 0, .013)]], RS, .006, 6, g)
        bolha('gpe', [((s_ * .105, -.105, -.232), (.034, .048, .016)), *[((s_ * .105 + d, -.140, -.232), (s_ * .105 + d * 1.4, -.166, -.236), .010, .007) for d in (-.018, 0, .018)]], RS, .007, 6, g)
    rab = rolinho('grabo', [(0, 0, 0), (-.03, .08, -.012), (-.12, .13, -.016), (-.24, .11, -.016), (-.32, .03, -.014), (-.36, -.06, -.006), (-.35, -.13, .02)], .021, RS, g, raios=[1.3, 1.25, 1.1, .92, .72, .5, .1], loc=(-.02, .09, -.205))
    c = vazio('gcab', (0, 0, 0), g)
    bolha('gcab', [((0, 0, .02), (.086, .078, .076)), ((0, .012, -.035), (.060, .055, .045)), *[((s_ * .060, -.02, -.005), (.040, .042, .036)) for s_ in (-1, 1)]], CZ, .010, 8, c)
    bolha('gface', [((0, -.045, .010), (.066, .052, .058)), ((0, -.055, -.004), (0, -.150, -.022), .044, .017)], CR, .009, 8, c)
    bola('gnariz', (0, -.168, -.020), (.017, .013, .013), massa('#F2808F', digital=0, brilho=.8), c)
    for s in (-1, 1):
        bolha('gor', [((s * .074, .012, .098), (.040, .013, .044))], PR, .007, 6, c, rot=(0, 0, 0)); bola('gor2', (s * .074, .000, .096), (.024, .008, .028), RS, c)
    olhos, pal = [], []
    for s in (-1, 1):
        e = vazio('goz', (s * .036, -.082, .036), c); bola('gb', (0, 0, 0), (.021, .015, .023), massa('#1B1210', digital=0, brilho=.95), e); bola('gl', (-.006, -.014, .008), (.0055, .004, .0055), emissao('#FFFFFF', 1.4), e)
        olhos.append(e)
    return {'raiz': g, 'cabeca': c, 'olhos': olhos, 'rabo': rab}
