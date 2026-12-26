"""Peças do piloto do caramelo: Juninho, pinguim, casa em corte, mansão, cozinha, portão, chuva, folhas, objetos das piadas."""
from quintal import *
FONTE = __file__.rsplit('/', 1)[0] + '/fontes/LilitaOne.ttf'; FONTE_JP = __file__.rsplit('/', 1)[0] + '/fontes/DelaGothicOne-neto.ttf'
import os; from mathutils import Matrix; CAMISA = os.environ.get('CAMISA', 'nuvem')          # nuvem (a do dono) | goku | pata | rosa
SOL_DIR = Vector((0, 0, -1))


# ---------- luz e lugar ----------
def luz(noite=False):
    global SOL_DIR
    if noite:
        ceu('#8fa4f2', '#3b52b4', .95); s = sol((40, 8, 30), 2.5, '#c6d4ff', 6); area((-2.2, -3.2, 2.2), (0, 0, .6), 2.4, 52, '#d3dcff')
    else:
        ceu('#d5efff', '#5fb6ee', .95); s = sol((46, 6, -36), 3.4, '#ffdca6', 7); area((-2.2, -3.2, 2.2), (0, 0, .6), 2.4, 55, '#fff0dc')
    bpy.context.view_layer.update(); SOL_DIR = s.matrix_world.to_3x3() @ Vector((0, 0, -1)); return s


def de_noite(n):
    """Parede de noite é lilás-azulada (o amarelo sob luz azul vira cinza sujo)."""
    PAL.update(parede='#A9B4F5' if n else '#FFE3A3', barrado='#2C7FC4' if n else '#1F8FA3')


def lua(x=.75, y=3.4, z=3.35, r=.20):
    bola('lua', (x, y, z), (r, .05, r), emissao('#FFF3C4', .95)); bola('luac', (x + .06, y - .05, z + .05), (.035, .01, .035), emissao('#E8D79A', .8)); bola('luac', (x - .07, y - .05, z - .04), (.05, .01, .05), emissao('#E8D79A', .8))
    rd = random.Random(5)
    for _ in range(9): bola('est', (rd.uniform(-1.2, 1.2), y, rd.uniform(3.0, 3.75)), .016, emissao('#FFFFFF', 1.2), seg=8)


def quintal(noite=False, roupa=True, cob=True, xf=1.7, y0=-2.7):
    limpar(); PARES.clear(); de_noite(noite); caquinho(-xf, xf, y0, 1.5, PAL['caco'], PAL['rejunte']); parede(-xf - .5, xf + .5, 1.5); telhado(-xf - .3, xf + .3, 1.33, 2.40); luz(noite)
    if cob: cobogo(-.62, 1.47, 1.62, 3, 2)
    if roupa: varal(-1.7, 1.7, 1.02, 2.12)
    if noite: lua()
    else: nuvem(-.6, 3.6, 3.55, 1.1); nuvem(.95, 4.2, 3.25, .8)
    return [o for o in bpy.context.scene.objects if o.name.split('.')[0] in ('calcola', 'camisa', 'meia1')]


def fura(nomes, loc, tam):
    from massinha import _obj
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); [setattr(v, 'co', Vector((v.co.x * tam[0], v.co.y * tam[1], v.co.z * tam[2]))) for v in bm.verts]
    me = bpy.data.meshes.new('furo'); bm.to_mesh(me); bm.free(); c = _obj('furo', me); c.location = loc; c.hide_render = True
    for o in bpy.context.scene.objects:
        if o.name.split('.')[0] in nomes: b = o.modifiers.new('b', 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = c


def cozinha(noite=False, janela=(-.62, 1.50), porta=.55, gente=True, portao=None):
    """Parede da cozinha: porta aberta com luz quente e janela com a vó lá dentro."""
    limpar(); PARES.clear(); de_noite(noite); caquinho(-2.3, 2.3, -2.7, 1.5, PAL['caco'], PAL['rejunte']); parede(-2.6, 2.6, 1.5); telhado(-2.2, 2.2, 1.33, 2.40); luz(noite)
    A = ('parede', 'barrado', 'friso'); MD = massa(PAL['porta']); CR = massa('#FFF6E4'); R_ = {}
    q = emissao('#FFD48A', .85 if noite else .55)
    if porta is not None:
        fura(A, (porta, 1.55, .90), (.74, .7, 1.78)); tijolo('fundoz', (porta, 2.35, .9), (1.6, .05, 2.4), q, torto=0, cortes=0); tijolo('chaoz', (porta, 1.9, .0), (1.6, 1.0, .06), massa('#E9B65B'), torto=0, cortes=0)
        for s in (-1, 1): tijolo('bat', (porta + s * .41, 1.44, .90), (.08, .12, 1.86), CR, .02)
        tijolo('bat', (porta, 1.44, 1.84), (.90, .12, .09), CR, .02)
        fl = vazio('folhap', (porta + .37, 1.42, .0), rot=(0, 0, 62)); tijolo('porta', (-.35, 0, .90), (.70, .05, 1.74), MD, .02, pai=fl); bola('mac', (-.62, -.05, .86), .035, liso('#E9B93A', .25, .7), fl)
        for zz in (.45, 1.25): tijolo('alm', (-.35, -.03, zz), (.46, .03, .5), massa('#3F83C9'), .02, pai=fl)
        # fogão com panela lá dentro
        tijolo('fogao', (porta - .12, 2.1, .42), (.52, .3, .84), massa('#F2EAD8'), .03); prato('panela', (porta - .12, 2.02, .95), .15, .17, massa('#D8343B', digital=0, brilho=.7), chanfro=.02); prato('tampap', (porta - .12, 2.02, 1.05), .155, .03, massa('#F2EAD8', digital=0), chanfro=.01)
        lz = bpy.data.lights.new('luzporta', 'AREA'); lz.size = .7; lz.energy = 26 if noite else 7; lz.color = (1, .72, .38); lo = bpy.data.objects.new('luzporta', lz); bpy.context.scene.collection.objects.link(lo); lo.location = (porta, 1.5, 1.2); olhar(lo, (porta - .1, -.6, 0)); R_['luz'] = lz
        tijolo('soleira', (porta, 1.36, .035), (.94, .22, .07), massa('#D9CBB0'), .02)
    if janela:
        jx, jz = janela; fura(A, (jx, 1.55, jz), (.86, .7, .72)); tijolo('fundoj', (jx, 2.4, jz), (1.7, .05, 1.8), q, torto=0, cortes=0)
        for (dx, dz, w, h) in ((0, .39, .98, .08), (0, -.39, .98, .08), (-.45, 0, .08, .8), (.45, 0, .08, .8), (0, 0, .035, .74)): tijolo('jan', (jx + dx, 1.42, jz + dz), (w, .12 if w != .035 else .05, h), CR, .016)
        for s in (-1, 1):
            tijolo('veneziana', (jx + s * .70, 1.40, jz), (.40, .05, .80), MD, .02)
            for k in range(6): tijolo('ripa', (jx + s * .70, 1.365, jz - .30 + k * .12), (.30, .03, .05), massa('#3F83C9'), .012, (28, 0, 0), cortes=0)
        for k in range(5): bolha('cortina', [((jx - .36 + k * .18, 1.50, jz + .30), (.095, .03, .11))], massa('#F2668B'), .014, 4)
        prato('floreira', (jx, 1.30, jz - .50), .06, .8, massa('#C9553F'), rot=(0, 90, 0), chanfro=.02); rd = random.Random(2)
        for k in range(14): bola('fl', (jx - .36 + k * .055, 1.27 + rd.uniform(-.03, .03), jz - .42 + rd.uniform(0, .06)), .04, massa(rd.choice(['#4FA45A', '#5DB565', '#F2668B', '#F4B92E']), digital=0), seg=12)
        lj = bpy.data.lights.new('luzjan', 'AREA'); lj.size = .6; lj.energy = 9; lj.color = (1, .86, .66); lj_ = bpy.data.objects.new('luzjan', lj); bpy.context.scene.collection.objects.link(lj_); lj_.location = (jx - .1, 1.62, jz + .34); olhar(lj_, (jx, 2.1, jz - .1)); R_['luzj'] = lj
        if gente: R_['vo'] = vo((jx + .04, 2.02, .42), vira=8, mira=(.1, -.5), cabeca=(14, 0, 6), boca='feliz')
    if noite: lua(-.2)
    else: nuvem(-.6, 3.6, 3.55, 1.1)
    return R_


def arvore(loc, e=1.0):
    g = vazio('arvore', loc, esc=e); T_ = massa('#8A5A3C'); bolha('tronco', [((0, 0, 0), (.05, 0, .9), .17, .11), ((.05, 0, .9), (-.35, -.1, 1.5), .10, .07), ((.05, 0, .9), (.40, .0, 1.5), .10, .07), ((0, 0, .02), (.24, .2, .07))], T_, .02, 6, g)
    rd = random.Random(8); F = [massa(c) for c in ('#4FA45A', '#5DB565', '#3F9A56')]; c = vazio('copa', (0, 0, 1.75), g)
    for k in range(13):
        a = rd.uniform(0, math.tau); r = rd.uniform(.0, .62); bolha('copa_', [((math.cos(a) * r, math.sin(a) * r * .7, rd.uniform(-.18, .32)), (.36, .33, .27))], F[k % 3], .03, 4, c, mao=.03, semente=k)
    for x, y, zz in ((-.45, -.42, -.12), (.10, -.55, .02), (.50, -.38, -.05)): bolha('manga', [((x, y, zz), (.065, .06, .085))], massa('#F4A12E', brilho=.6), .01, 4, c)
    return g, c


def gate(x, y=1.40):
    """Portão de ferro azul claro, meio torto."""
    M = massa('#F2EAD8', digital=0, brilho=.6)
    tijolo('rua', (x, y + .02, .80), (1.06, .05, 1.56), massa('#4A63D0'), .01, cortes=0); tijolo('calcada', (x, y - .015, .16), (1.06, .03, .28), massa('#8C97C9'), .008, cortes=0)
    for dx, w, h, c in ((-.30, .36, .62, '#E8607A'), (.06, .30, .78, '#F4B92E'), (.36, .30, .54, '#12A5A0')):
        tijolo('casinhar', (x + dx, y - .012, .30 + h / 2), (w, .03, h), massa(c), .012, cortes=0); tijolo('telr', (x + dx, y - .02, .33 + h), (w + .06, .03, .07), massa('#CB5A36'), .02, cortes=0)
        for d2 in (-.07, .07): tijolo('janr', (x + dx + d2, y - .03, .30 + h * .62), (.075, .012, .10), emissao('#FFE08A', .95), .006, cortes=0, torto=0)
    for s in (-1, 1): tijolo('pilar', (x + s * .62, y, .85), (.2, .24, 1.7), massa('#E9A25B'), .03); bola('bolap', (x + s * .62, y, 1.80), .12, massa('#F2EAD8'))
    for k in range(7): rolinho('barra', [(x - .45 + k * .15, y - .05, .12), (x - .45 + k * .15, y - .05, .8), (x - .45 + k * .15, y - .05, 1.42 + .12 * math.sin(k * math.pi / 6))], .022, M)
    for zz in (.25, 1.2): rolinho('barra', [(x - .5, y - .06, zz), (x, y - .06, zz + .01), (x + .5, y - .06, zz)], .026, M)
    for k in (-1, 1): rolinho('volta', [(x + k * .2 + math.cos(a) * .13, y - .08, .72 + math.sin(a) * .16) for a in [j * math.tau / 10 for j in range(10)]], .018, M, fechado=True)


# ---------- casas ----------
def corte(loc=(0, 0, 0), L=1.45, H=.78, P=.8, hexa='#F47C6C', rot=0, dentro='#FFD9B0', telha=True, aberta=False):
    """Casinha aberta na frente (casa de boneca): dá para ver o cachorro lá dentro."""
    g = vazio('corte', loc, rot=(0, 0, rot)); M = massa(hexa); I = massa(dentro)
    tijolo('chao', (0, 0, .05), (L + .06, P + .04, .09), massa('#A9683E'), .015, pai=g)
    for i in range(5): tijolo('tras', (0, P / 2, .10 + (i + .5) * H / 5), (L, .05, H / 5 - .006), I, .012, pai=g, semente=i)
    for s in (-1, 1):
        if s == -1 and aberta:      # porta do lado esquerdo: só o batente
            for yy in (-P / 2 + .03, P / 2 - .03): tijolo('lado', (-L / 2, yy, .10 + H / 2), (.07, .07, H), massa(PAL['friso']), .012, pai=g)
            continue
        for i in range(5): tijolo('lado', (s * L / 2, 0, .10 + (i + .5) * H / 5), (.06, P, H / 5 - .006), M, .012, pai=g, semente=i + 7)
    bm = bmesh.new(); v = [bm.verts.new(c) for c in ((-L / 2, 0, 0), (L / 2, 0, 0), (0, 0, L * .30))]; f = bm.faces.new(v); ex = bmesh.ops.extrude_face_region(bm, geom=[f])
    [setattr(q, 'co', q.co + Vector((0, .05, 0))) for q in ex['geom'] if isinstance(q, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('fr'); bm.to_mesh(me); bm.free(); from massinha import _obj
    o = _obj('fr', me, I, g); o.location = (0, P / 2 - .025, .10 + H)
    if telha:
        Z = massa(PAL['zinco'], digital=.5, brilho=.72, sss=0); an = math.degrees(math.atan2(L * .30, L / 2)); c = math.hypot(L * .30, L / 2)
        for s in (-1, 1): tijolo('zinc', (s * L * .27, 0, .10 + H + L * .155), (c + .16, P + .16, .045), Z, .016, (0, s * an, 0), g, torto=.008)
        rolinho('cum', [(0, -P / 2 - .1, .13 + H + L * .30), (0, 0, .135 + H + L * .30), (0, P / 2 + .1, .13 + H + L * .30)], .04, Z, g)
    q = bpy.data.lights.new('dentro', 'AREA'); q.size = .7; q.energy = 14; q.color = (1, .82, .6); o = bpy.data.objects.new('dentro', q); bpy.context.scene.collection.objects.link(o); o.parent = g; o.location = (0, -P * 1.3, H * .75); o.rotation_euler = (R(84), 0, 0)
    return g


def casa_porta_corre(loc, rot=0, e=1.0):
    """Casinha com a porta que desliza do meio para o canto (frente inteira + porta por cima)."""
    g = casinha(loc, rot, None, FONTE, porta_x=9); g.scale = (e,) * 3        # porta_x fora = frente fechada
    d = vazio('portac', (0, 0, 0), g); esc_ = massa('#3A1F22', digital=0, brilho=.1, sss=0)
    bm = bmesh.new(); pts = [(-.2, 0), (.2, 0)] + [(math.cos(a) * .2, .33 + math.sin(a) * .2) for a in [math.pi * k / 16 for k in range(17)]]; f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pts]); bm.normal_update()
    me = bpy.data.meshes.new('vao'); bm.to_mesh(me); bm.free(); from massinha import _obj
    o = _obj('vao', me, esc_, d); o.location = (0, -.4575, .10)
    arco = [(-.215, 0, .10), (-.215, 0, .42)] + [(math.cos(a) * .215, 0, .43 + math.sin(a) * .215) for a in [math.pi - math.pi * k / 8 for k in range(9)]] + [(.215, 0, .42), (.215, 0, .10)]
    rolinho('arco', arco, .026, massa(PAL['friso']), d, loc=(0, -.465, 0)); tijolo('placa', (0, -.475, .815), (.60, .03, .15), massa('#FFF6E4'), .02, (0, 2, 0), g); letras('BISCOITO', (0, -.50, .812), .115, massa('#D8343B', digital=0), FONTE, (90, 2, 0), .012, g)
    for o in bpy.context.scene.objects:
        if o.name.split('.')[0] == 'arco' and o.parent is g: o.hide_render = True; o['nunca'] = 1
        if o.name.split('.')[0] in ('corte',) and o.parent is g: o.hide_render = True
    return g, d


def mansao(loc=(0, .5, 0)):
    """Partes na ordem em que caem do céu."""
    g = vazio('mansao', loc); C1, C2, C3, Z = massa('#F47C6C'), massa('#FFF6E4'), massa('#E8607A'), massa(PAL['zinco'], brilho=.7); esc_ = massa('#4A2A33', digital=0, brilho=.2, sss=0); OU = massa('#F4B92E', digital=0, brilho=.7); P = []
    def parte(z): q = vazio('parte', (0, 0, z), g); P.append(q); return q
    a = parte(0); tijolo('t1', (0, 0, .40), (1.75, .8, .80), C1, .04, pai=a); tijolo('b1', (0, -.05, .83), (1.95, .98, .08), C2, .03, pai=a)
    for x in (-.78, -.36, .36, .78): prato('col', (x, -.46, .40), .06, .80, C2, a, chanfro=.02); prato('colb', (x, -.46, .05), .085, .09, C2, a, chanfro=.02)
    bolha('vaom', [((0, -.40, .30), (.20, .02, .36))], esc_, .012, 3, a)
    for x in (-.57, .57): tijolo('jm', (x, -.41, .45), (.24, .03, .34), esc_, .015, pai=a); tijolo('jm2', (x, -.425, .45), (.03, .02, .34), C2, .008, pai=a)
    b = parte(.87); tijolo('t2', (0, .05, .32), (1.35, .66, .64), C3, .04, pai=b); tijolo('b2', (0, 0, .67), (1.52, .82, .07), C2, .03, pai=b)
    for k in range(11): prato('bal', (-.80 + k * .16, -.46, .10), .022, .20, C2, b, chanfro=.006)
    tijolo('corr', (0, -.46, .22), (1.75, .06, .05), C2, .02, pai=b)
    for x in (-.4, 0, .4): bolha('jr', [((x, -.285, .32), (.11, .02, .19))], esc_, .01, 3, b)
    c = parte(1.57); tijolo('t3', (0, .05, .22), (.85, .55, .44), C1, .04, pai=c)
    bola('rel', (0, -.24, .24), (.13, .03, .13), C2, c); rolinho('pont', [(0, -.275, .24), (0, -.275, .33)], .012, esc_, c); rolinho('pont', [(0, -.275, .24), (.07, -.275, .22)], .012, esc_, c)
    d = parte(2.01)
    for s in (-1, 1): tijolo('zm', (s * .24, .05, .15), (.66, .78, .05), Z, .018, (0, s * 38, 0), d)
    rolinho('mastro', [(0, .05, .28), (0, .05, .50), (0, .05, .72)], .016, OU, d); bolha('osso', [((-.09, .05, .76), (.09, .05, .76), .026, .026), ((-.10, .05, .79), .036), ((-.10, .05, .73), .036), ((.10, .05, .79), .036), ((.10, .05, .73), .036)], OU, .008, 3, d)
    for q in P: q['z0'] = q.location.z
    return g, P


# ---------- gente e bicho ----------
def cacho(base, centro, comp, volta, giros, fio, mat, pai, fase=0, lado=0.0, solta=.35):
    """Um cachinho em mola: nasce no couro cabeludo e cai pela curva da cabeça."""
    b = Vector(base); n = (b - Vector(centro)).normalized(); d = Vector((n.x, n.y, 0)) * max(0, n.z) + Vector((0, 0, -1)); d = (d - n * d.dot(n)).normalized(); l = n.cross(d); d = (d + l * lado).normalized(); l = n.cross(d); N_ = max(8, int(giros * 8)); pts = []
    for j in range(N_ + 1):
        u = j / N_; a = fase + giros * math.tau * u; w = volta * (1 - .30 * u); q = b + n * (.006 + solta * comp * math.sin(math.pi * min(1, u * .95)) * .5) + d * comp * u - Vector((0, 0, .25 * comp * u * u)) + (n * math.cos(a) + l * math.sin(a)) * w; pts.append(tuple(q))
    return rolinho('cacho', pts, fio, mat, pai, raios=[.8] + [1.05] * (N_ - 2) + [.8, .25])


def patinha(o, x, zz, e, giro, pai):
    p, n = frente(o, x, zz); up = Vector((0, 0, 1)); lx = up.cross(n).normalized() * 1; lz = n.cross(lx); g = R(giro); a, b = lx * math.cos(g) + lz * math.sin(g), lz * math.cos(g) - lx * math.sin(g)
    VM, BR_ = massa('#D8242F', digital=0), massa('#FFF6E4', digital=0)
    for cx, cz, rx, rz in ((0, -.014, .036, .028), (-.040, .020, .0135, .017), (-.015, .038, .0135, .018), (.015, .038, .0135, .018), (.040, .020, .0135, .017)):
        for m, f, d in ((BR_, .007, .001), (VM, 0, .0045)):
            q = frente(o, *[(p + a * cx * e + b * cz * e)[i] for i in (0, 2)]); q = q if q[0] is not None else (p + a * cx * e + b * cz * e, n); k = bola('patinha', tuple(q[0] + q[1] * d), ((rx + f) * e, (rz + f) * e, .006), m, pai, seg=20); M = Matrix((a, b, q[1])).transposed(); k.rotation_euler = M.to_euler()


def no_pescoco(objs, Z, n=96, folga=.009):
    """Volta de corrente no pescoço: guia em U estreito na frente e rente à nuca atrás, encostada na superfície mais próxima (pele, gola ou camisa)."""
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); vs, fs = [], []
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); b = len(vs); vs += [v.co.copy() for v in me.vertices]; fs += [[b + i for i in p.vertices] for p in me.polygons]; bpy.data.meshes.remove(me)
    T = BVHTree.FromPolygons(vs, fs); r = []
    for i in range(n):
        a = math.tau * i / n; c, s = math.cos(a), math.sin(a)
        g = Vector((.080 * s * (1 + .18 * c), -.03 - .19 * c, Z(1.118) - .178 * c ** 1.15)) if c > 0 else Vector((.080 * s, -.03 - .115 * c, Z(1.118) - .012 * c)); q, nn, *_ = T.find_nearest(g); d = (g - q); r.append((q, d.normalized() if d.length > .004 and d.dot(nn) > 0 else nn))
    r = [(p + nn * folga, nn) for p, nn in r]
    for _ in range(4): r = [((r[i - 1][0] + r[i][0] * 2 + r[(i + 1) % n][0]) / 4, (r[i - 1][1] + r[i][1] * 2 + r[(i + 1) % n][1]).normalized()) for i in range(n)]
    return r


def nuvem_pano(o, alvo, az, e, giro, pai):
    """Nuvem vermelha gordinha de contorno branco, moldada na curva da roupa. alvo = ponto no eixo do corpo; az = lado (0 = frente, 90 = esquerda dele)."""
    from mathutils.bvhtree import BVHTree
    T = BVHTree.FromPolygons([v.co for v in o.data.vertices], [list(p.vertices) for p in o.data.polygons]); A = Vector(alvo); d = Vector((math.sin(R(az)), -math.cos(R(az)), 0)); p, n, *_ = T.ray_cast(A + d, -d)
    lx = Vector((0, 0, 1)).cross(n).normalized(); lz = n.cross(lx); g = R(giro); a, b = lx * math.cos(g) + lz * math.sin(g), lz * math.cos(g) - lx * math.sin(g); VM, BR_ = massa('#DB1F2B', digital=0), massa('#FFF6E4', digital=0)
    for cx, cz, rx, rz in ((-.040, .001, .023, .019), (-.012, .016, .027, .025), (.021, .010, .024, .021), (.046, -.003, .019, .015), (.002, -.011, .050, .014), (-.066, -.010, .019, .0085), (.070, -.013, .017, .0065)):
        for m, f, h_ in ((BR_, .0062, .0008), (VM, 0, .0045)):
            c = p + (a * cx + b * cz) * e; q = T.ray_cast(c + n * .3, -n); q = (q[0], q[1]) if q[0] is not None else (c, n); k = bola('nuvemp', tuple(q[0] + q[1] * h_), (rx * e + f, rz * e + f, .0062), m, pai, seg=20)
            bx = (a - q[1] * a.dot(q[1])).normalized(); k.rotation_euler = Matrix((bx, q[1].cross(bx), q[1])).transposed().to_euler()


def gente(tipo, loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), pose=None, boca='feliz', palp=.18):
    """genro = barrigudo de bigodão, camisa CHEFE curta · neto = marrento de cabelo descolorido · tio = magrelo de mullet, 'deixa comigo'.
    Mesma interface do juninho(): o escolhido entra no lugar dele sem mexer nas cenas."""
    G, NE, TI = tipo == 'genro', tipo == 'neto', tipo == 'tio'; N = massa(ESC, digital=0, brilho=.5); pose = pose or {}
    PELE = massa({'genro': '#D9966B', 'neto': '#DDA27C', 'tio': '#E0A47C'}[tipo], sss=.2); BRA, OU = massa('#FFF6E4', digital=0), liso('#E9B93A', .25, .7)
    dz = {'genro': -.04, 'neto': .0, 'tio': .20}[tipo]; ox = {'genro': .235, 'neto': .185, 'tio': .175}[tipo]; perna = .40 + dz
    z = vazio(tipo, loc, rot=(0, 0, vira)); PN, BR = {}, {}; Z = lambda v: v + dz
    if G:
        CA = massa('#7CC75B')
        bolha('pancinha', [((0, -.09, Z(.75)), (.245, .235, .17))], PELE, .013, 9, z, mao=.006); bola('umbigo', (0, -.322, Z(.715)), (.017, .008, .02), massa('#8E4F33', digital=0), z)
        bolha('tronco', [((0, 0, Z(.90)), (0, 0, Z(1.0)), .205, .20), ((0, -.095, Z(.875)), (.262, .245, .135)), ((0, 0, Z(1.05)), (.245, .135, .085))], CA, .013, 9, z, mao=.01)
        letras('CHEFE', (0, -.352, Z(.875)), .125, BRA, FONTE, (88, 0, 0), .010, z)
        bolha('bermuda', [((0, 0, Z(.62)), (.225, .185, .09)), ((.115, 0, Z(.56)), (.135, 0, .36), .115, .12), ((-.115, 0, Z(.56)), (-.135, 0, .36), .115, .12)], massa('#2D5FA8'), .013, 7, z)
        tijolo('trena', (.215, -.175, Z(.625)), (.10, .06, .10), massa('#F4B92E', digital=0, brilho=.7), .02, (0, 0, 28), z, torto=0); prato('trenab', (.231, -.204, Z(.625)), .028, .01, N, z, rot=(90, 0, 28))
    elif NE:
        CA = massa({'goku': '#F0701F', 'pata': '#26232E', 'nuvem': '#211E28', 'rosa': '#F2668B'}[CAMISA]); GO = massa({'goku': '#24356E', 'pata': '#C9242F', 'nuvem': '#C9242F', 'rosa': '#FFF6E4'}[CAMISA], digital=0)
        tro = bolha('tronco', [((0, 0, Z(.80)), (0, 0, Z(.98)), .170, .160), ((0, 0, Z(1.02)), (.195, .115, .08)), ((0, 0, Z(.72)), (.215, .175, .10))], CA, .013, 8, z, mao=.01)
        prato('barra', (0, 0, Z(.625)), .205, .10, CA, z, r2=.198, chanfro=.03); bolha('quadril', [((0, 0, Z(.56)), (.165, .13, .09))], massa('#3E3A5E'), .012, 5, z)
        bolha('bermuda', [((.085, 0, Z(.54)), (.115, 0, .30), .095, .118), ((-.085, 0, Z(.54)), (-.115, 0, .30), .095, .118)], massa('#3E3A5E'), .013, 7, z)
        gol = rolinho('gola', [tuple(p) for p, _ in volta([(tro, (0, 0, 0))], (0, 0, Z(1.088)), .10, 36, .002)[::2]], .017, GO, z, fechado=True)
        if CAMISA == 'pata':          # patinha de cachorro vermelha de contorno branco espalhada, no lugar da nuvem famosa
            for x, h_, e, g_ in ((-.030, .775, 1.45, 12), (.118, .860, .80, -18), (-.118, .925, .66, 20), (.130, .705, .72, 26), (-.150, .690, .62, -16)):
                patinha(tro, x, Z(h_), e, g_, z)
        elif CAMISA == 'nuvem':          # escolhida pelo dono (26/12): preta com nuvens vermelhas em volta do corpo todo
            for az, h_, e, g_ in ((-14, .775, 1.50, 4), (40, .880, .95, -6), (72, .735, 1.20, 5), (-72, .865, 1.10, -5), (130, .880, .95, 4), (180, .760, 1.45, -4), (-132, .875, .90, 6)): nuvem_pano(tro, (0, 0, Z(h_)), az, e, g_, z)
        else:          # 孫 = "neto" em japonês, no círculo da camisa de luta
            p, n = frente(tro, 0, Z(.790)); rx = 90 - math.degrees(math.asin(max(-1, min(1, n.z)))); prato('circulo', tuple(p + n * .002), .118, .020, BRA, z, rot=(rx, 0, 0), chanfro=.006)
            q = p + n * .012; k_ = letras('孫', tuple(q + Vector((0, 0, -.004))), .228, massa('#1C1A24', digital=0), FONTE_JP, (rx, 0, 0), .003, z); k_.data.offset = -.0030
    else:
        CA = massa('#FF8A3D')
        bolha('regata', [((0, 0, Z(.70)), (0, 0, Z(1.0)), .120, .140)], BRA, .012, 7, z, mao=.006)
        for s in (1, -1):
            bolha('camisa', [((s * .10, .015, Z(.68)), (s * .115, .02, Z(1.0)), .085, .095), ((s * .14, 0, Z(1.04)), (.07, .09, .06)), ((0, .07, Z(.70)), (0, .07, Z(1.0)), .09, .10)], CA, .012, 7, z, mao=.008)
            for x, y, h_ in ((.128, -.082, .955), (.112, -.080, .83), (.150, -.066, .735)): bola('flor', (s * x, y, Z(h_)), (.030, .012, .030), massa('#FFE27A' if h_ != .80 else '#12A5A0', digital=0), z, rot=(0, 0, s * 38))
        bolha('bermuda', [((0, 0, Z(.60)), (.145, .115, .075)), ((.075, 0, Z(.56)), (.085, 0, Z(.43)), .080, .088), ((-.075, 0, Z(.56)), (-.085, 0, Z(.43)), .080, .088)], massa('#12A5A0'), .012, 7, z)
        rolinho('cinto', [(math.cos(a) * .150, math.sin(a) * .128, Z(.665)) for a in [i * math.tau / 12 for i in range(12)]], .014, N, z, fechado=True)
        tijolo('pochete', (0, -.150, Z(.655)), (.20, .075, .105), massa('#D8343B', brilho=.6), .032, (0, 0, 0), z); rolinho('ziper', [(-.075, -.190, Z(.675)), (0, -.194, Z(.678)), (.075, -.190, Z(.675))], .006, OU, z)
    pes = bolha('pescoco', [((0, 0, Z(1.02)), (0, -.01, Z(1.16)), .085 if G else .058, .075 if G else .052)], PELE, .01, 5, z)
    if NE:          # corrente: nasce na nuca, contorna o pescoço, passa por cima da gola e cai em U no peito
        V = no_pescoco([tro, pes, gol], Z); elos(V, .0285, OU, z, (.0205, .0125), .0050); p, n = V[0]; bola('ping', tuple(p + n * .008 - Vector((0, 0, .036))), (.027, .013, .031), OU, z)
    for s in (1, -1):
        px = .135 if G else .10; q = PN[s] = vazio('perna', (s * px, 0, perna), z); r = .050 if G else .036
        rolinho('canela', [(0, 0, .05), (s * .008, -.012, -perna * .38), (0, 0, .05 - perna)], r, PELE, q); bolha('joelho', [((s * .004, -.02, -perna * .34), (r + .008, r + .006, r + .006))], PELE, .008, 4, q)
        if G:      # meia branca puxada + chinelo
            bolha('meia', [((0, 0, .06 - perna), (0, 0, .22 - perna), .058, .060), ((0, -.06, .045 - perna), (.056, .108, .036))], BRA, .009, 5, q); rolinho('listra', [(math.cos(a) * .061, math.sin(a) * .061, .205 - perna) for a in [i * math.tau / 10 for i in range(10)]], .010, massa('#D8343B', digital=0), q, fechado=True)
        else: bolha('pe', [((0, -.06, .045 - perna), (.05, .105, .033))], PELE, .009, 5, q)
        tijolo('sola', (0, -.06, .012 - perna), (.122, .25, .022), massa({'genro': '#2D7FC1', 'neto': '#FFF6E4', 'tio': '#7A4A2A'}[tipo], digital=0), .01, pai=q, torto=0, cortes=2)
        rolinho('tira', [(-.056, -.03, .025 - perna), (-.028, -.09, .090 - perna), (0, -.150, .068 - perna), (.028, -.09, .090 - perna), (.056, -.03, .025 - perna)], .010, massa({'genro': '#F4B92E', 'neto': '#12A5A0', 'tio': '#7A4A2A'}[tipo], digital=0), q)
        o0 = (s * ox, 0, Z(1.02)); pts = pose.get(s, [(s * (ox + .10), -.01, Z(.84)), (s * (ox + .10), -.05, Z(.68)), (s * (ox + .08), -.10, Z(.56))]); omb = BR[s] = vazio('ombro', o0, z); rel = [(0, 0, 0)] + [(a - o0[0], b - o0[1], c - o0[2]) for a, b, c in pts]
        ra = .052 if G else .037; mg_ = bolha('manga', [((0, 0, .01), (rel[1][0] * .55, rel[1][1] * .55, rel[1][2] * .55), .088 if G else .072, .086 if G else .070)], CA, .011, 6, omb)
        if NE and CAMISA == 'nuvem': nuvem_pano(mg_, tuple(Vector(rel[1]) * .30), s * 62, .80, s * 6, omb)
        if NE: v_ = Vector(rel[1]).normalized(); c_ = Vector(rel[1]) * .55 + v_ * .058; e1 = v_.orthogonal().normalized(); e2 = v_.cross(e1); rolinho('punhoj', [tuple(c_ + (e1 * math.cos(q) + e2 * math.sin(q)) * .050) for q in [i * math.tau / 12 for i in range(12)]], .013, GO, omb, fechado=True)
        rolinho('braco', rel, ra, PELE, omb, raios=[1.15] + [1] * (len(rel) - 2) + [.9]); m = rel[-1]
        bolha('mao', [(m, (.052, .048, .054)), *[((m[0], m[1] - .02, m[2] + d), (m[0] - s * .012, m[1] - .075, m[2] + d * 1.3), .017, .014) for d in (-.026, 0, .026)], ((m[0] - s * .02, m[1], m[2] + .02), (m[0] - s * .05, m[1] - .03, m[2] + .06), .017, .014)], PELE, .006, 4, omb)
    h = vazio('cabeca', (0, -.015, Z(1.30)), z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], sobr=[], bracos=BR, pernas=PN)
    w = {'genro': 1.22, 'neto': 1.08, 'tio': .90}[tipo]; al = 1.16 if TI else 1.0
    bolha('rosto', [((0, 0, .03), (.155 * w, .155, .17 * al)), ((0, -.035, -.10), (.112 * w, .108, .095)), ((0, -.055, -.155 * al), (.065 * w, .065, .045)), *([((s * .12, -.05, -.085), (.075, .08, .07)) for s in (1, -1)] if G else [((s * .088, -.052, -.062), (.082, .092, .078)) for s in (1, -1)] if NE else [])], PELE, .010, 9, h, mao=.005)
    ex, ez, er = (.066 if G else .058), .045, .045
    for s in (1, -1):
        bolha('orelhao', [((s * .175 * w, .01, .0), (.028, .05, .066)), ((s * .20 * w, -.005, .01), (.017, .04, .052))], PELE, .008, 5, h)
        T['olhos'].append(olho('oj%d' % s, (s * ex, -.137, ez), er, h, mira, iris='#3B2418', pupila=.55)); T['palp'].append(palpebra('pj%d' % s, (s * ex, -.137, ez), (er, er * .93, er * 1.12), PELE, h, palp, s * 8)); PARES.append((T['olhos'][-1], T['palp'][-1]))
        cs = {'genro': N, 'neto': N, 'tio': massa('#7B4322')}[tipo]
        T['sobr'].append(rolinho('sobrj', [(s * .022, -.172, .108 if not NE else .114), (s * .064, -.172, .130 if not NE else .124), (s * .112, -.142, .110 if not NE else .108)], .020 if G else .0125 if not NE else .0155, cs, h, raios=[.8, 1.2, .6]))
    bolha('narizj', [((0, -.165, -.02), (0, -.215, -.035), .030 if G else .022, .046 if G else .029)] + ([((s * .024, -.196, -.046), (.021, .021, .018)) for s in (1, -1)] if NE else []), PELE, .006, 5, h)
    BZ = {'feliz': [(-.066, -.152, -.108), (-.03, -.176, -.136), (.03, -.176, -.136), (.066, -.152, -.108)], 'triste': [(-.05, -.156, -.146), (-.02, -.174, -.124), (.02, -.174, -.124), (.05, -.156, -.146)], 'reta': [(-.045, -.162, -.126), (0, -.178, -.128), (.045, -.162, -.126)]}
    if NE: BZ['feliz'] = [(-.040, -.166, -.128), (.0, -.176, -.132), (.040, -.166, -.118), (.066, -.150, -.098)]      # sorriso de um lado só
    T['bocas'] = {}
    for k, v in BZ.items(): T['bocas'][k] = rolinho('bocaj', v, .009 if not NE else .0125, massa('#7A2E28' if not NE else '#B4584F', digital=0, brilho=.5), h, raios=[.6] + [1.1] * (len(v) - 2) + [.6] if NE else None); T['bocas'][k].hide_render = k != boca
    if G:      # careca em cima, cabelo dos lados, bigodão, lápis
        bolha('cabelo', [((s * .165, .045, .005), (.050, .095, .080)) for s in (1, -1)] + [((0, .125, .01), (.165, .055, .095))], N, .010, 6, h, mao=.006)
        bolha('bigodao', [((0, -.205, -.078), (s * .075, -.180, -.098), .032, .022) for s in (1, -1)] + [((s * .075, -.180, -.098), (s * .112, -.150, -.080), .021, .010) for s in (1, -1)], N, .007, 4, h, mao=.004)
        rolinho('lapis', [(.225, -.10, .055), (.230, .02, .062), (.232, .12, .07)], .011, massa('#E8506A', digital=0), h)
        for a, b in ((-.05, .195), (.0, .205), (.05, .195)): rolinho('fio', [(a, .02, b - .02), (a * 1.2 + .02, .0, b + .035), (a * 1.4 + .07, -.02, b + .03)], .0055, N, h)
    elif NE:      # cachos loiros descoloridos com a raiz escura aparecendo, caindo na testa; argola de prata
        RA = massa('#3A251C', digital=0, brilho=.4); LO = [massa(c, digital=0, brilho=.55) for c in ('#F2C25A', '#DDA03A', '#F8DC92')]; rd = random.Random(5); c0 = (0, .03, .06)
        bolha('raizj', [((0, .058, .128), (.182, .146, .134)), ((0, .095, -.02), (.160, .092, .115))] + [((s * .160, -.004, .050), (s * .163, -.010, -.025), .030, .013) for s in (1, -1)], RA, .010, 6, h, mao=.006)
        k = 0
        for z_, n_, e_ in ((.318, 3, 0), (.302, 9, .3), (.274, 15, .1), (.240, 19, .4), (.204, 22, .0), (.168, 22, .5), (.134, 18, .2)):
            r_ = math.sqrt(max(0, 1 - ((z_ - .125) / .200) ** 2))
            for i in range(n_):
                a = math.tau * (i + e_) / n_ + rd.uniform(-.09, .09); x, y = math.sin(a) * .200 * r_, .030 - math.cos(a) * .180 * r_; k += 1
                if z_ < .215 and y < -.070 and abs(x) < .150: continue          # a testa fica por conta das mechas soltas
                cacho((x, y, z_), c0, rd.uniform(.058, .078) * (1 if z_ > .15 else .72), rd.uniform(.019, .025), rd.uniform(1.9, 2.6), rd.uniform(.0095, .0118), LO[(k * 7 + i) % 3 if rd.random() < .75 else 0], h, rd.uniform(0, 6.28), rd.uniform(-.5, .5))
        for x, z_, co, gi, la in ((-.150, .200, .085, 2.0, -.2), (-.118, .222, .088, 1.9, .3), (-.086, .214, .066, 1.7, -.3), (-.052, .230, .094, 2.0, .3), (-.020, .222, .066, 1.6, -.4), (.014, .232, .080, 1.9, .5), (.048, .222, .068, 1.7, -.2), (.080, .230, .098, 2.1, .2), (.114, .216, .070, 1.8, -.3), (.148, .200, .090, 2.0, .3)):          # franja de cachos
            k += 1; cacho((x, -.112 + 2.4 * x * x, z_ + .004), (0, .05, .10), co * 1.08, .022, gi, .0112, LO[k % 3], h, rd.uniform(0, 6.28), la, .15)
        rolinho('argolaj', [(.214 + .006 * math.cos(a), -.030 + .027 * math.cos(a), -.072 + .031 * math.sin(a)) for a in [i * math.tau / 10 for i in range(10)]], .0085, liso('#DDE3EA', .15, .9), h, fechado=True)
    else:      # mullet, costeleta, bigodinho e dente de ouro
        MU = massa('#7B4322'); bolha('mullet', [((0, .02, .150), (.150, .155, .080)), ((0, -.105, .195), (.105, .060, .048)), ((0, .115, .04), (0, .155, -.20), .125, .085), ((.06, .15, -.20), (.10, .16, -.27), .06, .03), ((-.06, .15, -.20), (-.10, .16, -.27), .06, .03), *[((s * .145, -.03, .06), (s * .140, -.045, -.05), .030, .020) for s in (1, -1)]], MU, .010, 6, h, mao=.010)
        rolinho('bigodinho', [(-.062, -.168, -.088), (-.022, -.192, -.076), (0, -.196, -.082), (.022, -.192, -.076), (.062, -.168, -.088)], .010, MU, h, raios=[.4, 1.1, .8, 1.1, .4])
        bolha('dentes', [((-.030, -.168, -.118), (.030, -.168, -.118), .017, .017)], massa('#FFFDF2', digital=0, brilho=.6), .005, 3, h, mao=0); tijolo('ouro', (.020, -.188, -.118), (.020, .010, .026), OU, .004, (0, 0, 8), h, torto=0, cortes=0)
    return T


def martelo(pai, loc, rot=(0, 0, 0)):
    g = vazio('martelo', loc, pai, rot); rolinho('cabo', [(0, 0, -.10), (0, 0, .12), (0, 0, .24)], .017, massa('#C98544', digital=0), g); tijolo('ferro', (0, 0, .25), (.17, .065, .065), massa('#8A93A6', digital=0, brilho=.7), .014, (0, 0, 0), g, torto=0); return g


def juninho(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), pose=None, boca='feliz', palp=.18):
    """O neto escolhido pelo dono (26/12): cachos loiros descoloridos com a raiz escura, sobrancelha grossa, argola de prata, camisa rosa 100%."""
    return gente('neto', loc, vira, mira, cabeca, pose, boca, palp)


def pinguim(loc=(0, 0, 0), vira=0, e=1.0):
    g = vazio('pinguim', loc, rot=(0, 0, vira), esc=e); AZ, BR_, LA = massa('#2E3A66'), massa('#FFFDF5'), massa('#F58A2C', digital=0)
    bolha('pcorpo', [((0, .01, .17), (.125, .115, .165)), ((0, 0, .36), (.10, .095, .10))], AZ, .011, 7, g); bolha('pbarr', [((0, -.055, .16), (.092, .072, .13)), ((.035, -.065, .355), (.045, .04, .05)), ((-.035, -.065, .355), (.045, .04, .05))], BR_, .010, 5, g)
    bolha('bico', [((0, -.095, .335), (0, -.155, .325), .026, .010)], LA, .006, 3, g); A = []
    for s in (-1, 1):
        q = vazio('asa', (s * .115, .01, .26), g); A.append(q); bolha('asa', [((0, 0, 0), (s * .055, 0, -.16), .032, .018)], AZ, .009, 4, q); bolha('pp', [((s * .055, -.05, .018), (.05, .07, .02))], LA, .008, 4, g)
        bola('pol', (s * .036, -.098, .372), (.013, .008, .016), massa('#120A08', digital=0, brilho=.95), g); bola('pbl', (s * .036 - .004, -.106, .378), .004, emissao('#FFFFFF', 1.2), g)
    return {'raiz': g, 'asas': A}


def andar(T, f, amp=26):
    """Passo do cachorro em pé: f = fase."""
    for (s, k), q in T['pernas'].items(): q.rotation_euler[0] = R(amp * math.sin(f + (0 if (s == 1) == (k == 'f') else math.pi)))


def rosto(T, mx=0, mz=0, palp=None, sobr=None):
    for e in T['olhos']: mirar(e, mx, mz)
    if palp is not None:
        for i, p in enumerate(T['palp']): piscar(p, palp[i] if isinstance(palp, (tuple, list)) else palp)


def boca(T, qual):
    for k, o in T['bocas'].items(): o.hide_render = k != qual


# ---------- objetos das piadas ----------
def tijolinhos(xs, y=(-.30, .30), n=2, z=0, pai=None):
    B = []
    for x in xs:
        for yy in y:
            q = vazio('bl', (x, yy, z), pai); B.append(q)
            for k in range(n): tijolo('tj', (0, 0, .055 + k * .11), (.26, .15, .10), massa(['#C8543A', '#D8673F', '#B94A35'][(k + int(yy > 0)) % 3]), .014, (0, 0, (k * 2 - 1) * 4), q, semente=k)
    return B


def particulas(n, mat, tam, caixa, semente=1, forma='bola'):
    """n pedacinhos soltos numa caixa ((x0,x1),(y0,y1),(z0,z1)); devolve [(objeto, x, y, z, fase)]"""
    rd = random.Random(semente); L = []
    for i in range(n):
        p = [rd.uniform(*c) for c in caixa]; m = mat[i % len(mat)] if isinstance(mat, list) else mat
        o = bola('part', p, tam, m, seg=8); L.append((o, *p, rd.uniform(0, 1)))
    return L


def chuva(P, t, vel=5.5, vento=-.35, alt=3.2):
    for o, x, y, z, f in P:
        u = (f + t * vel / alt) % 1; o.location = (x + vento * alt * u, y, z + alt * (1 - u)); o.rotation_euler = (0, math.atan(-vento), 0)


def folhas(P, t, vel=2.6, larg=3.4):
    for i, (o, x, y, z, f) in enumerate(P):
        u = (f + t * vel / larg) % 1; o.location = (larg / 2 - larg * u, y, z + .14 * math.sin(t * 5 + i * 2)); o.rotation_euler = (t * 9 + i, t * 6 + i * 2, t * 4)


def pano(loc, hexa='#5B9BD5', e=1.0, pai=None, rot=0):
    """Paninho velho de estimação: remendo e mordida."""
    g = vazio('pano', loc, pai, (0, 0, rot), e); bolha('pn', [((0, 0, .035), (.20, .15, .038)), ((.10, .07, .06), (.10, .07, .045)), ((-.10, -.03, .06), (.11, .08, .042)), ((.03, -.09, .05), (.09, .05, .035))], massa(hexa), .010, 5, g, mao=.018)
    tijolo('rem', (-.09, -.05, .098), (.08, .075, .014), massa('#F4B92E', digital=0), .006, (6, -6, 20), g); tijolo('rem', (.10, .04, .102), (.065, .07, .014), massa('#F2668B', digital=0), .006, (4, 8, -15), g)
    return g


def osso(loc, e=1.0, hexa='#C98544', pai=None):
    g = vazio('osso', loc, pai, esc=e); bolha('os', [((-.07, 0, 0), (.07, 0, 0), .026, .026), ((-.085, 0, .028), .034), ((-.085, 0, -.028), .034), ((.085, 0, .028), .034), ((.085, 0, -.028), .034)], massa(hexa), .008, 3, g); return g


def certo(loc, e=1.0):
    g = vazio('certo', loc, esc=e); prato('cc', (0, 0, 0), .15, .05, massa('#3FB56B', digital=.3, brilho=.6), g, rot=(90, 0, 0), chanfro=.02); rolinho('cv', [(-.07, -.04, .0), (-.02, -.04, -.055), (-.018, -.04, -.056), (.08, -.04, .065)], .022, massa('#FFFFFF', digital=0), g); return g


def apelido(txt, z=1.95, y=-.55, tam=.27, x=0, inc=82):
    """Uma ou duas linhas ('A|B') de letras de ímã. Devolve a lista das letras para cair na fala."""
    L = []; ls = txt.split('|')
    for i, l in enumerate(ls):
        g, q = letreiro(l, (x, y, z + ((len(ls) - 1) / 2 - i) * tam * 1.06), tam, FONTE, (inc, 0, 0)); L += q
    return L


def cair(L, t, t0, passo=.045, alt=.9):
    for i, o in enumerate(L):
        k = 0 if t < t0 + i * passo else cai_(t, t0 + i * passo, .36); o.location.z = (1 - k) * alt; o.scale = (max(.001, min(1, k * 1.6)),) * 3; o.hide_render = k <= 0


def cai_(t, a, dur=.42):
    k = (t - a) / dur
    if k <= 0: return 0
    if k >= 1: return 1
    return 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2
