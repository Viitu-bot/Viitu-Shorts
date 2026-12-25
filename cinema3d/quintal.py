"""Cenário fixo do canal: o quintal da vó (parede com barrado, cobogó, caquinho, varal, vasos de lata, telha colonial)."""
from personagens import *

PAL = dict(parede='#FFE3A3', barrado='#1F8FA3', friso='#FFF6E4', caco=['#C9553F', '#E9B65B', '#5B3B3A', '#F3E4C8'], rejunte='#E7D8BF', zinco='#93A9B5', porta='#2F6FB3', folha='#4FA45A', terra='#7A4A34')


def telhado(x0, x1, y, z, n=None):
    """Beiral de telha colonial de barro."""
    t = [massa(c, digital=.6) for c in ('#D9683F', '#CB5A36', '#E2784A')]; g = vazio('telhado', (0, y, z), rot=(24, 0, 0)); i = 0
    x = x0
    while x < x1:
        for fil in range(3):
            pts = [(math.cos(a) * .085, math.sin(a) * .07) for a in [math.pi * k / 10 for k in range(11)]]
            bm = bmesh.new(); L = []
            for yy, e in ((0, 1.0), (.3, .86)):
                L.append([bm.verts.new((px * e, yy, pz * e)) for px, pz in pts])
            for k in range(10): bm.faces.new((L[0][k], L[0][k + 1], L[1][k + 1], L[1][k]))
            me = bpy.data.meshes.new('telha'); bm.normal_update(); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
            from massinha import _obj
            o = _obj('telha', me, t[(i * 7 + fil * 3) % 3], g); o.location = (x, fil * .24, fil * .012); o.rotation_euler = (0, 0, R(((i * 37) % 7 - 3) * .7))
            m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .022; b = o.modifiers.new('b', 'BEVEL'); b.width = .009; b.segments = 3
        x += .172; i += 1
    tijolo('calha', ((x0 + x1) / 2, y + .16, z - .03), (x1 - x0 + .2, .3, .05), massa('#8A5A3C'), torto=.004)


def cobogo(x, y, z, nx, nz, q=.2, m=None):
    m = m or massa('#F2EAD8'); t = .11
    for i in range(nx):
        for k in range(nz):
            cx, cz = x + (i - (nx - 1) / 2) * q, z + (k - (nz - 1) / 2) * q
            for a in range(4):
                an = a * math.pi / 2 + math.pi / 4
                rolinho('cob', [(cx + math.cos(an + b) * q * .24 + math.cos(an) * q * .2, y, cz + math.sin(an + b) * q * .24 + math.sin(an) * q * .2) for b in [j * math.tau / 8 for j in range(8)]], .017, m, fechado=True)
            for (px, pz, w, h) in ((cx, cz + q / 2, q, .03), (cx, cz - q / 2, q, .03), (cx + q / 2, cz, .03, q), (cx - q / 2, cz, .03, q)):
                tijolo('cobq', (px, y, pz), (w, t, h), m, .008, cortes=0, torto=.003)


def lata(loc, planta='espada', hexa='#F2668B', rot=0):
    g = vazio('lata', loc, rot=(0, 0, rot)); prato('lata', (0, 0, .13), .115, .26, massa(hexa, digital=.4, brilho=.6), g, r2=.125, chanfro=.012)
    for zz in (.045, .215): rolinho('anel', [(math.cos(a) * (.117 + zz * .03), math.sin(a) * (.117 + zz * .03), zz) for a in [k * math.tau / 12 for k in range(12)]], .009, massa(hexa, digital=.4, brilho=.6), g, fechado=True)
    prato('terra', (0, 0, .255), .108, .03, massa(PAL['terra']), g)
    rd = random.Random(int(loc[0] * 100))
    if planta == 'espada':
        for k in range(9):
            a = rd.uniform(0, math.tau); r = rd.uniform(.0, .06); hh = rd.uniform(.34, .62); inc = rd.uniform(.0, .10)
            p = [(math.cos(a) * r, math.sin(a) * r, .24), (math.cos(a) * (r + inc * .4), math.sin(a) * (r + inc * .4), .24 + hh * .5), (math.cos(a) * (r + inc), math.sin(a) * (r + inc), .24 + hh)]
            o = rolinho('folha', p, .032, massa(rd.choice(['#3F9A56', '#5DB565', '#357F4B'])), g, raios=[1, 1.05, .15]); 
            o2 = rolinho('borda', [(x, y - .012, q) for x, y, q in p], .026, massa('#D9DE7A', digital=0), g, raios=[.9, 1, .1])
    else:
        for k in range(26):
            a = rd.uniform(0, math.tau); r = rd.uniform(.02, .15); bola('mj', (math.cos(a) * r, math.sin(a) * r, .33 + rd.uniform(0, .17) - r * .5), (rd.uniform(.045, .07),) * 3, massa(rd.choice(['#3F9A56', '#5DB565', '#77C46C'])), g, seg=14)
    return g


def casinha(loc, rot=0, nome=None, fonte=None, cor_='#F47C6C', zinco=True, olhos=False, porta_x=0):
    g = vazio('casinha', loc, rot=(0, 0, rot)); M = massa(cor_); E = massa('#2A1A1E', digital=0, brilho=.1, sss=0)
    L, Pf, H = .98, .85, .72
    # frente de tábuas com porta em arco (recorte booleano)
    for i in range(5):
        zz = .06 + (i + .5) * H / 5
        for lado in (-1, 1): tijolo('lat', (lado * (L / 2 - .02), 0, zz), (.05, Pf, H / 5 - .008), M, .012, semente=i)
        for lado in (-1, 1): bpy.context.scene.objects[-1]
    objs = []
    for i in range(5):
        zz = .06 + (i + .5) * H / 5
        objs.append(tijolo('fr', (0, -Pf / 2, zz), (L, .055, H / 5 - .008), M, .012, semente=i + 9, cortes=8))
    # frontão
    bm = bmesh.new(); v = [bm.verts.new(c) for c in ((-L / 2, 0, 0), (L / 2, 0, 0), (0, 0, .34))]; f = bm.faces.new(v)
    ex = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(q, 'co', q.co + Vector((0, .055, 0))) for q in ex['geom'] if isinstance(q, bmesh.types.BMVert)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.012, segments=3, affect='EDGES')
    me = bpy.data.meshes.new('fro'); bm.to_mesh(me); bm.free(); from massinha import _obj
    objs.append(_obj('fro', me, M)); objs[-1].location = (0, -Pf / 2 - .0275, .06 + H)
    corte = bpy.data.meshes.new('corte'); bm = bmesh.new()
    pts = [(-.2, 0), (.2, 0)] + [(math.cos(a) * .2, .33 + math.sin(a) * .2) for a in [math.pi * k / 16 for k in range(17)]]
    f = bm.faces.new([bm.verts.new((x + porta_x, 0, zz)) for x, zz in pts]); ex = bmesh.ops.extrude_face_region(bm, geom=[f])
    [setattr(q, 'co', q.co + Vector((0, .5, 0))) for q in ex['geom'] if isinstance(q, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(corte); bm.free()
    co = _obj('corte', corte); co.location = (0, -Pf / 2 - .25, .10); co.hide_render = True
    for o in objs:
        b = o.modifiers.new('b', 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = co; o.parent = g
    co.parent = g
    for o in list(bpy.context.scene.objects):
        if o.name.startswith('lat.') or o.name == 'lat':
            if not o.parent: o.parent = g
    arco = [(-.215 + porta_x, 0, .10), (-.215 + porta_x, 0, .42)] + [(porta_x + math.cos(a) * .215, 0, .43 + math.sin(a) * .215) for a in [math.pi - math.pi * k / 8 for k in range(9)]] + [(.215 + porta_x, 0, .42), (.215 + porta_x, 0, .10)]
    rolinho('arco', arco, .026, massa(PAL['friso']), g, loc=(0, -Pf / 2 - .03, 0))
    tijolo('fundo', (0, .2, .45), (L - .1, .03, .9), E, cortes=0, pai=g); tijolo('chao', (0, 0, .05), (L, Pf + .03, .08), massa('#A9683E'), .015, pai=g)
    # telha de zinco ondulada, com ferrugem na ponta
    if zinco:
        Z = massa(PAL['zinco'], digital=.5, brilho=.72, sss=0)
        for lado in (-1, 1):
            bm = bmesh.new(); nx, ny = 8, 90; V = []
            for i in range(ny + 1):
                yy = (i / ny - .5) * (Pf + .3); V.append([bm.verts.new((k / nx * .70, yy, .026 * math.sin(yy * 62) + .006 * math.sin(k * 1.3 + i * .2))) for k in range(nx + 1)])
            for i in range(ny):
                for k in range(nx): bm.faces.new((V[i][k], V[i][k + 1], V[i + 1][k + 1], V[i + 1][k]))
            me = bpy.data.meshes.new('zinco'); bm.normal_update(); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
            o = _obj('zinco', me, Z, g); o.location = (0, -.03, .06 + H + .395); o.rotation_euler = (0, R(36), 0 if lado == 1 else math.pi)
            s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .012
        rolinho('cum', [(0, -Pf / 2 - .2, .06 + H + .41), (0, 0, .06 + H + .418), (0, Pf / 2 + .12, .06 + H + .41)], .036, Z, g)
    if nome:
        tijolo('placa', (porta_x, -Pf / 2 - .05, .815), (.60, .03, .15), massa('#FFF6E4'), .02, (0, 2, 0), g)
        letras(nome, (porta_x, -Pf / 2 - .075, .812), .115, massa('#D8343B', digital=0), fonte, (90, 2, 0), .012, g)
    if olhos:
        for s in (-1, 1): bola('oz', (porta_x + s * .045, .0, .30), (.028, .01, .032), emissao('#FFF3B0', 1.6), g); bola('ozp', (porta_x + s * .045, -.012, .30), (.011, .006, .017), massa('#120A08', digital=0), g)
    return g


def varal(x0, x1, y, z):
    rolinho('corda', [(x0, y, z + .06), ((x0 + x1) / 2, y, z - .05), (x1, y, z + .06)], .009, massa('#F4F1E8', digital=0))
    zc = lambda x: z + .06 - .075 * (1 - ((x - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2)
    # calçola gigante da vó
    def peca(nome, contorno, x, hexa, esp=.022):
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new((a, 0, b)) for a, b in contorno]); ex = bmesh.ops.extrude_face_region(bm, geom=[f])
        [setattr(q, 'co', q.co + Vector((0, esp, 0))) for q in ex['geom'] if isinstance(q, bmesh.types.BMVert)]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
        from massinha import _obj
        o = _obj(nome, me, massa(hexa)); o.location = (x, y - .012, zc(x)); b = o.modifiers.new('b', 'BEVEL'); b.width = .009; b.segments = 3; b.limit_method = 'ANGLE'
        w = o.modifiers.new('r', 'REMESH'); w.mode = 'VOXEL'; w.voxel_size = .008; w.use_smooth_shade = True; sm = o.modifiers.new('s', 'SMOOTH'); sm.iterations = 5
        for s in (-1, 1): tijolo('preg', (x + s * max(abs(a) for a, b in contorno) * .72, y - .02, zc(x) + .005), (.018, .035, .06), massa('#F4B92E', digital=0), .006, cortes=0, torto=0)
        return o
    cal = [(-.27, 0), (.27, 0), (.30, -.18), (.30, -.33), (.06, -.33), (0, -.25), (-.06, -.33), (-.30, -.33), (-.30, -.18)]
    pc = peca('calcola', cal, x0 + (x1 - x0) * .36, '#FFF3F0'); bpy.context.view_layer.update()
    for cx, cz in ((-.17, -.12), (.0, -.13), (.17, -.12), (-.2, -.25), (.2, -.25)):
        for s in (-1, 1): bola('cor', (cx + s * .011, -.003, cz), (.018, .009, .018), massa('#E8506A', digital=0), pc, seg=12)
        bola('cor', (cx, -.003, cz - .016), (.017, .009, .018), massa('#E8506A', digital=0), pc, seg=12, rot=(0, 45, 0))
    cam = [(-.11, 0), (.11, 0), (.25, -.08), (.20, -.19), (.13, -.15), (.14, -.38), (-.14, -.38), (-.13, -.15), (-.20, -.19), (-.25, -.08)]
    peca('camisa', cam, x0 + (x1 - x0) * .70, '#7CC75B')
    mei = [(-.04, 0), (.04, 0), (.04, -.17), (.11, -.22), (.10, -.27), (-.02, -.26), (-.045, -.2)]
    peca('meia1', mei, x0 + (x1 - x0) * .90, '#F4B92E')


def parede(x0, x1, y, h=2.35, barra=.92):
    tijolo('parede', ((x0 + x1) / 2, y + .1, h / 2), (x1 - x0, .2, h), massa(PAL['parede'], digital=.8, escala=.6, mancha=.05), .02, torto=.014, cortes=20)
    tijolo('barrado', ((x0 + x1) / 2, y - .005, barra / 2), (x1 - x0, .03, barra), massa(PAL['barrado'], digital=.8, escala=.6, mancha=.05), .012, torto=.008, cortes=20)
    tijolo('friso', ((x0 + x1) / 2, y - .012, barra + .02), (x1 - x0, .045, .05), massa(PAL['friso']), .016, torto=.006, cortes=16)


def nuvem(x, y, z, e=1):
    bolha('nuvem', [((0, 0, 0), (.32, .12, .15)), ((-.26, 0, -.03), (.2, .1, .11)), ((.28, 0, -.03), (.2, .1, .11)), ((.06, 0, .12), (.18, .1, .14))], massa('#FFFFFF', sss=.3), .03, 8, loc=(x, y, z)).scale = (e,) * 3


def tapete(loc, rot=0, hexa=('#D8343B', '#F4B92E', '#12A5A0', '#FFF6E4')):
    """Tapete de retalho trançado: cobrinhas de massinha em espiral oval."""
    g = vazio('tapete', loc, rot=(0, 0, rot)); mats = [massa(c, digital=0) for c in hexa]
    for k in range(7):
        a, b = .10 + k * .062, .02 + k * .062
        rolinho('tr', [(math.cos(t) * a, math.sin(t) * b, .02) for t in [j * math.tau / 20 for j in range(20)]], .032, mats[(k // 1) % len(mats)], g, fechado=True)
    return g


def garrafa(loc):
    prato('pet', (loc[0], loc[1], loc[2] + .1), .042, .2, liso('#BFE6F2', .1, coat=.5), chanfro=.015); prato('petb', (loc[0], loc[1], loc[2] + .225), .038, .06, liso('#BFE6F2', .1, coat=.5), r2=.015, chanfro=.008); prato('tampa', (loc[0], loc[1], loc[2] + .265), .018, .025, massa('#D8343B', digital=0), chanfro=.004)


def ovo(pai, loc, rot, e=1.0):
    """Ovo frito na telha quente."""
    g = vazio('ovo', loc, pai, rot, e)
    bolha('clara', [((0, 0, 0), (.13, .11, .018)), ((.09, .05, 0), (.07, .06, .016)), ((-.08, -.06, 0), (.075, .055, .016)), ((.03, -.09, 0), (.06, .05, .015))], massa('#FFFDF5', digital=0, brilho=.6), .008, 5, g, mao=.004)
    bola('gema', (0, 0, .016), (.052, .052, .034), liso('#F9A51B', .15, coat=1), g)
    return g


def fumaca(loc, e=1.0):
    g = vazio('fumaca', loc, esc=e); m = massa('#FFFFFF', digital=0, sss=.3)
    bolha('fu', [((0, 0, 0), .062), ((.066, 0, .012), .048), ((-.064, 0, .008), .05), ((.02, -.02, .055), .052), ((-.03, .01, .05), .042)], m, .012, 5, g)
    return g


def letreiro(texto, loc, tam, fonte, rot=(90, 0, 0), cores=('#D8343B', '#F4B92E', '#12A5A0', '#F2668B', '#7CC75B'), passo=.62):
    """Apelido em letras soltas, uma cor cada (ímã de geladeira): cada letra é um objeto para cair na hora da fala."""
    g = vazio('letreiro', loc, rot=(rot[0] - 90, rot[1], rot[2])); L = []; x = 0
    larg = {'I': .34, 'M': .86, 'W': .9, ' ': .35, 'J': .5, 'L': .52, 'F': .55, 'E': .55}
    ws = [larg.get(c, passo) * tam for c in texto]; x = -sum(ws) / 2
    for i, (c, w) in enumerate(zip(texto, ws)):
        if c != ' ':
            L.append(letras(c, (x + w / 2, 0, 0), tam, massa(cores[i % len(cores)], digital=.3, brilho=.6), fonte, (90, ((i * 53) % 9 - 4) * 1.6, 0), tam * .09, g))
        x += w
    g['n'] = len(L)
    return g, L
