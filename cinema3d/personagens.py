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
    """Vira-lata caramelo. Assinatura: uma orelha em pé e a outra dobrada, focinho creme, meia branca, dente torto."""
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
    prato('medalha', (0, pesc[1] - .155, pesc[2] - .125), .034, .014, liso('#E9B93A', .25, .7), z, rot=(80, 0, 0), chanfro=.004)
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
    tijolo('dente', (.045, -.288, -.125), (.022, .014, .032), massa('#FFFDF2', digital=0, brilho=.6), .006, (10, 8, 0), h, cortes=0)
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


def vo(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), pose='cintura', boca='reta'):
    """Vó. Assinatura: bobes coloridos no cabelo, óculos de gatinho turquesa, vestido florido, pano de prato no ombro, chinelo."""
    PELE, VE, CAB, N = massa('#CF9068', sss=.2), massa('#6A5ACD'), massa('#DAD3E6'), massa(ESC, digital=0, brilho=.5)
    z = vazio('vo', loc, rot=(0, 0, vira))
    ve = bolha('vestido', [((0, 0, .34), (.30, .25, .12)), ((0, 0, .34), (0, 0, .62), .27, .235), ((0, -.03, .62), (.25, .23, .2)), ((0, 0, .82), (.215, .165, .12))], VE, .016, 10, z, mao=.012)
    # florzinhas coladas na superfície
    from mathutils.bvhtree import BVHTree
    bm = bmesh.new(); bm.from_mesh(ve.data); arv = BVHTree.FromBMesh(bm); bm.free()
    rd = random.Random(4); feitas = []
    for _ in range(900):
        a, h_ = rd.uniform(-math.pi, math.pi), rd.uniform(.28, .84)
        p, nn, _, _ = arv.ray_cast(Vector((math.cos(a) * 1, math.sin(a) * 1, h_)), Vector((-math.cos(a), -math.sin(a), 0)))
        if not p or any((p - q).length < .092 for q in feitas): continue
        feitas.append(p); f = vazio('flor', p, z); f.rotation_euler = nn.to_track_quat('Z', 'Y').to_euler(); f.scale = (rd.uniform(.85, 1.15),) * 3
        c1 = massa(rd.choice(['#FFF6E4', '#FFF6E4', '#F7A8B8']), digital=0)
        for k in range(5): bola('pet', (math.cos(k * 1.2566) * .017, math.sin(k * 1.2566) * .017, 0), (.0125, .0125, .006), c1, f, seg=12)
        bola('mio', (0, 0, .003), (.009, .009, .007), massa('#F4B92E', digital=0), f, seg=12)
    BR, PN = {}, {}
    for s in (1, -1):
        zp = PN[s] = vazio('pernadavo', (0, 0, 0), z)
        rolinho('pernav', [(s * .11, 0, .34), (s * .115, 0, .2), (s * .12, -.01, .05)], .052, PELE, zp)
        bolha('pe', [((s * .125, -.06, .05), (.055, .1, .036))], PELE, .009, 6, zp)
        tijolo('sola', (s * .125, -.06, .014), (.125, .235, .024), massa('#2D7FC1', digital=0), .011, (0, 0, 0), zp, torto=0, cortes=2)
        rolinho('tira', [(s * .125 - .055, -.03, .03), (s * .125 - .03, -.09, .088), (s * .125, -.145, .07), (s * .125 + .03, -.09, .088), (s * .125 + .055, -.03, .03)], .0095, massa('#F4B92E', digital=0), zp)
        bolha('manga', [((s * .185, 0, .825), (s * .255, 0, .765), .098, .088)], VE, .012, 7, z)
        if pose == 'cintura':
            pts = [(s * .25, 0, .77), (s * .40, .02, .66), (s * .40, -.06, .54), (s * .265, -.14, .53)]
        elif isinstance(pose, dict) and s in pose: pts = [(s * .25, 0, .77), *pose[s]]
        elif pose == 'alto': pts = [(s * .25, 0, .77), (s * .37, -.02, .92), (s * .36, -.03, 1.22), (s * .33, -.03, 1.50)]
        else:
            pts = [(s * .25, 0, .77), (s * .34, -.02, .62), (s * .34, -.06, .46), (s * .33, -.10, .36)]
        omb = BR[s] = vazio('ombro', pts[0], z); pts = [(a - pts[0][0], b - pts[0][1], c - pts[0][2]) for a, b, c in pts]
        rolinho('braco', pts, .05, PELE, omb, raios=[1.1] + [1] * (len(pts) - 3) + [.9, .85])
        mx = pts[-1]
        bolha('mao', [(mx, (.056, .05, .05)), ((mx[0] - s * .03, mx[1] - .03, mx[2] + .012), (mx[0] - s * .075, mx[1] - .05, mx[2] + .01), .021, .018), ((mx[0] - s * .03, mx[1] - .035, mx[2] - .022), (mx[0] - s * .075, mx[1] - .055, mx[2] - .022), .021, .018)], PELE, .007, 5, omb)
    for zp in PN.values():          # a perna gira no quadril
        zp.location = (0, 0, .34)
        for c in zp.children: c.location.z -= .34
    # gola de crochê
    for k in range(18):
        a = k * math.tau / 18; bola('gola', (math.cos(a) * .128, math.sin(a) * .115 - .01, .908 - .022 * (1 - math.sin(a))), (.027, .027, .013), massa('#FFF6E4', digital=0), z, seg=14)
    # pano de prato no ombro
    rolinho  # (peças retas): faixa que cai na frente e atrás
    pano = [(-.17, .13, .74), (-.17, .09, .90), (-.17, -.02, .945), (-.17, -.13, .88), (-.175, -.215, .74), (-.175, -.245, .62)]
    fita('pano', pano, .15, .014, massa('#FDF7EA'), z)
    for zz in (.665, .64): fita('lis', [(-.175, -.2465, zz + .008), (-.175, -.2475, zz - .008)], .152, .016, massa('#D8343B', digital=0), z)
    h = vazio('cabeca', (0, -.02, 1.10), z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], bracos=BR, pernas=PN)
    bolha('rosto', [((0, 0, 0), (.215, .2, .215)), ((.095, -.05, -.075), (.115, .12, .1)), ((-.095, -.05, -.075), (.115, .12, .1)), ((0, -.06, -.14), (.085, .09, .06))], PELE, .011, 10, h, mao=.006)
    for s in (1, -1):
        bola('bochecha', (s * .125, -.158, -.075), (.047, .022, .038), massa('#E8806F', digital=0), h, rot=(12, 0, s * 32))
        bolha('orelha', [((s * .215, .01, -.02), (.028, .045, .055))], PELE, .008, 5, h)
        bola('brinco', (s * .235, -.02, -.085), .02, liso('#F6E7B0', .2, .2, 1), h)
        T['olhos'].append(olho('ov%d' % s, (s * .078, -.168, .022), .046, h, mira, iris='#3B2418', pupila=.6))
        T['palp'].append(palpebra('pv%d' % s, (s * .078, -.168, .022), (.046, .043, .052), PELE, h, .42, s * -6)); PARES.append((T['olhos'][-1], T['palp'][-1]))
        # óculos de gatinho
        pts = [(-.066, 0, .022), (-.05, 0, -.045), (0, 0, -.062), (.052, 0, -.045), (.074, 0, .012), (.098, 0, .066), (.045, 0, .056), (-.03, 0, .05)]
        rolinho('aro', [(s * x, y, q) for x, y, q in pts], .0125, massa('#12A5A0', digital=0, brilho=.7), h, fechado=True, loc=(s * .083, -.232, .02), rot=(4, 0, s * 12))
        rolinho('haste', [(s * .165, -.20, .06), (s * .215, -.10, .05), (s * .225, .02, .03)], .009, massa('#12A5A0', digital=0, brilho=.7), h)
        rolinho('sobrv', [(s * .035, -.203, .108), (s * .08, -.202, .128), (s * .13, -.17, .118)], .0145, CAB, h, raios=[.8, 1.1, .6])
    rolinho('ponte', [(-.025, -.236, .03), (0, -.243, .04), (.025, -.236, .03)], .0105, massa('#12A5A0', digital=0, brilho=.7), h)
    bolha('narizv', [((0, -.235, -.045), (.043, .046, .038)), ((0, -.205, .0), (.024, .03, .05))], PELE, .007, 6, h)
    bv = {'reta': [(-.06, -.222, -.128), (-.02, -.238, -.12), (.02, -.238, -.12), (.06, -.222, -.128)], 'feliz': [(-.075, -.205, -.105), (-.035, -.232, -.135), (.035, -.232, -.135), (.075, -.205, -.105)],
          'torta': [(-.06, -.222, -.135), (-.02, -.238, -.125), (.03, -.236, -.115), (.075, -.21, -.1)]}[boca]
    rolinho('bocav', bv, .0095, massa('#9C3B34', digital=0), h)
    # cabelo + bobes
    bolha('cabelo', [((0, .045, .055), (.232, .205, .2)), ((0, .09, -.02), (.225, .16, .18))], CAB, .012, 8, h, mao=.01)
    cores = ['#F2668B', '#7CC75B', '#F4B92E', '#4FB0E5']
    i = 0
    for fil, (yy, zz, xs) in enumerate([(-.135, .195, (-.13, 0, .13)), (-.02, .265, (-.145, 0, .145)), (.11, .245, (-.13, 0, .13))]):
        for x in xs:
            cz = zz - abs(x) * .55; b = vazio('bobe', (x, yy, cz), h, (0, x * 200, 0))
            prato('tubo', (0, 0, 0), .046, .125, massa(cores[i % 4], digital=0, brilho=.55), b, rot=(0, 90, 0), chanfro=.01, seg=24)
            for q in (-.036, -.012, .012, .036):
                rolinho('mecha', [(q, math.cos(a) * .052, math.sin(a) * .052) for a in [k * math.tau / 8 for k in range(8)]], .0135, CAB, b, fechado=True)
            i += 1
    for s in (1, -1):
        b = vazio('bobe', (s * .215, .0, .05), h, (0, 90, 0)); prato('tubo', (0, 0, 0), .043, .12, massa(cores[(i + s) % 4], digital=0, brilho=.55), b, rot=(0, 90, 0), chanfro=.01, seg=24)
        for q in (-.034, -.011, .011, .034): rolinho('mecha', [(q, math.cos(a) * .049, math.sin(a) * .049) for a in [k * math.tau / 8 for k in range(8)]], .013, CAB, b, fechado=True)
    return T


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
    """Braço da vó entrando em cena (mão aberta apontando para -> +Y local). Devolve o vazio e a palma (para corar)."""
    g = vazio('braco', loc, rot=rot); PELE = massa('#CF9068', sss=.2)
    bolha('antebraco', [((0, -1.3, 0), (0, -.12, 0), .085, .058)], PELE, .012, 8, g)
    bolha('mao', [((0, 0, 0), (.075, .085, .038)), *[((x, .05, 0), (x * 1.25, .165 - abs(x + .008) * .5, -.004), .023, .019) for x in (-.052, -.018, .018, .052)], ((-.06, -.02, 0), (-.125, .055, .0), .025, .02)], PELE, .008, 4, g)
    bolha('mangab', [((0, -1.25, 0), (0, -.86, 0), .15, .118)], massa('#6A5ACD'), .014, 7, g)
    rolinho('pulseira', [(math.cos(a) * .066, -.17, math.sin(a) * .066) for a in [k * math.tau / 10 for k in range(10)]], .013, massa('#F4B92E', digital=0), g, fechado=True)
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
