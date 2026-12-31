"""Kit "traço": 3D limpo com contorno de desenho (teste do canal "E se você…", dono 31/12/2026).
Tudo modelado aqui, em código (Blender/Cycles). Uso: ver cinema3d/esevoce_opcoes.py"""
import math, sys, os
import bpy, bmesh
from mathutils import Vector, Matrix, Euler, noise
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from massinha import limpar, cor, camera, olhar, ceu, R  # noqa: F401

TINTA = '#1b1530'        # cor do contorno: roxo quase preto, mais macio que preto puro
_m = {}
CLIMA = {'frio': 0.0}    # 0 = cores normais · 1 = mundo congelado em azul


def _tom(hexa):
    k = CLIMA['frio']
    if not k: return hexa
    h = hexa.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; l = .3 * c[0] + .59 * c[1] + .11 * c[2]
    f = [.22 + .50 * l, .40 + .48 * l, .62 + .34 * l]
    return '#' + ''.join(f'{round(255 * (a * (1 - k) + b * k)):02x}' for a, b in zip(c, f))


def zerar():
    _m.clear()
    return limpar()


# ---------- materiais ----------
def cheio(hexa, luz=.42, brilho=0.0, hexa2=None, escala=1.0):
    """Cor chapada de desenho: um pouco de luz própria (sombra nunca fica preta) + luz do sol em degrau macio."""
    hexa = _tom(hexa); hexa2 = _tom(hexa2) if hexa2 else None; k = (hexa, luz, brilho, hexa2, escala)
    if k in _m: return _m[k]
    m = bpy.data.materials.new('cheio_' + hexa); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); add = n.new('ShaderNodeAddShader')
    em = n.new('ShaderNodeEmission'); em.inputs[1].default_value = luz
    df = n.new('ShaderNodeBsdfDiffuse'); df.inputs[1].default_value = 1
    if hexa2:                       # mancha macia de outra cor (casca do pão, enferrujado…)
        tc = n.new('ShaderNodeTexCoord'); ru = n.new('ShaderNodeTexNoise'); ru.inputs['Scale'].default_value = 2.4 * escala; ru.inputs['Detail'].default_value = 1.5
        rp = n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .50; rp.color_ramp.elements[1].position = .60
        rp.color_ramp.elements[0].color = cor(hexa); rp.color_ramp.elements[1].color = cor(hexa2)
        l.new(tc.outputs['Object'], ru.inputs['Vector']); l.new(ru.outputs[0], rp.inputs[0])
        l.new(rp.outputs[0], em.inputs[0]); l.new(rp.outputs[0], df.inputs[0])
    else:
        em.inputs[0].default_value = cor(hexa); df.inputs[0].default_value = cor(hexa)
    l.new(em.outputs[0], add.inputs[0]); l.new(df.outputs[0], add.inputs[1]); fim = add
    if brilho:
        gl = n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .18
        mx = n.new('ShaderNodeMixShader'); mx.inputs[0].default_value = brilho
        l.new(add.outputs[0], mx.inputs[1]); l.new(gl.outputs[0], mx.inputs[2]); fim = mx
    l.new(fim.outputs[0], out.inputs[0]); _m[k] = m
    return m


def tostado(baixo, alto, z0, z1, luz=.60):
    """Pão assado: clareia embaixo e doura em cima, com a borda da cor meio irregular."""
    baixo, alto = _tom(baixo), _tom(alto); k = ('tostado', baixo, alto, z0, z1)
    if k in _m: return _m[k]
    m = bpy.data.materials.new('tostado'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); add = n.new('ShaderNodeAddShader'); em = n.new('ShaderNodeEmission'); em.inputs[1].default_value = luz; df = n.new('ShaderNodeBsdfDiffuse')
    tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); ru = n.new('ShaderNodeTexNoise'); ru.inputs['Scale'].default_value = 3.2
    so = n.new('ShaderNodeMath'); so.operation = 'MULTIPLY_ADD'; so.inputs[1].default_value = .22; mr = n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = z0 + .11; mr.inputs['From Max'].default_value = z1 + .11
    rp = n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = cor(baixo); rp.color_ramp.elements[1].color = cor(alto)
    l.new(tc.outputs['Object'], ru.inputs['Vector']); l.new(tc.outputs['Object'], sp.inputs[0]); l.new(ru.outputs[0], so.inputs[0]); l.new(sp.outputs['Z'], so.inputs[2])
    l.new(so.outputs[0], mr.inputs['Value']); l.new(mr.outputs[0], rp.inputs[0]); l.new(rp.outputs[0], em.inputs[0]); l.new(rp.outputs[0], df.inputs[0])
    l.new(em.outputs[0], add.inputs[0]); l.new(df.outputs[0], add.inputs[1]); l.new(add.outputs[0], out.inputs[0]); _m[k] = m
    return m


def aceso(hexa, forca=1.0, alfa=1.0):
    hexa = _tom(hexa); k = ('aceso', hexa, forca, alfa)
    if k in _m: return _m[k]
    m = bpy.data.materials.new('aceso_' + hexa); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); em = n.new('ShaderNodeEmission'); em.inputs[0].default_value = cor(hexa); em.inputs[1].default_value = forca
    if alfa < 1:
        tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader'); mx.inputs[0].default_value = alfa
        l.new(tr.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    else: l.new(em.outputs[0], out.inputs[0])
    _m[k] = m
    return m


def _nanquim(hexa=TINTA):
    k = ('nanquim', hexa)
    if k in _m: return _m[k]
    m = bpy.data.materials.new('nanquim'); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); em = n.new('ShaderNodeEmission'); em.inputs[0].default_value = cor(hexa)
    tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader')
    ge = n.new('ShaderNodeNewGeometry'); lp = n.new('ShaderNodeLightPath')
    nb = n.new('ShaderNodeMath'); nb.operation = 'SUBTRACT'; nb.inputs[0].default_value = 1; l.new(ge.outputs['Backfacing'], nb.inputs[1])
    mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; l.new(nb.outputs[0], mu.inputs[0]); l.new(lp.outputs['Is Camera Ray'], mu.inputs[1])
    l.new(mu.outputs[0], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    _m[k] = m
    return m


def contorno(o, esp=.014, hexa=TINTA):
    """Traço de nanquim: casca virada do avesso em volta da peça."""
    o.data.materials.append(_nanquim(hexa)); s = o.modifiers.new('traco', 'SOLIDIFY')
    s.thickness = esp; s.offset = 1; s.use_flip_normals = True; s.use_rim = False; s.material_offset = len(o.data.materials) - 1
    s.use_quality_normals = True
    return o


# ---------- formas (escala sempre aplicada, senão o traço sai torto) ----------
def _fim(nome, bm, mat, traco, pai, loc, rot, liso=True):
    me = bpy.data.meshes.new(nome); bm.normal_update(); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    me.polygons.foreach_set('use_smooth', [liso] * len(me.polygons))
    o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = [R(a) for a in rot]
    if pai: o.parent = pai
    if traco: contorno(o, traco)
    return o


def ovo(loc, r, mat, traco=.014, pai=None, rot=(0, 0, 0), seg=48, nome='ovo', calombo=0, sem=0, achata=None):
    r = (r, r, r) if isinstance(r, (int, float)) else r
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5 if seg >= 48 else 4, radius=1)
    for v in bm.verts:
        d = v.co.normalized(); k = 1
        if calombo: k += calombo * noise.noise(d * 1.9 + Vector((sem, 0, 0))) + calombo * .35 * noise.noise(d * 5 + Vector((0, sem, 0)))
        v.co = Vector((d.x * r[0], d.y * r[1], d.z * r[2])) * k
        if achata is not None and v.co.z < achata: v.co.z = achata + (v.co.z - achata) * .12
    return _fim(nome, bm, mat, traco, pai, loc, rot)


def caixa(loc, tam, mat, traco=.012, canto=.03, pai=None, rot=(0, 0, 0), nome='caixa', seg=4):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x * tam[0], v.co.y * tam[1], v.co.z * tam[2]))
    c = min(canto, min(tam) * .49)
    if c > 0: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=c, segments=seg, profile=.5, affect='EDGES')
    return _fim(nome, bm, mat, traco, pai, loc, rot)


def disco(loc, r, h, mat, traco=.012, pai=None, rot=(0, 0, 0), r2=None, nome='disco', canto=.01, seg=56):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    if canto:
        ar = [e for e in bm.edges if e.calc_face_angle(0) > .6]
        bmesh.ops.bevel(bm, geom=ar, offset=min(canto, h * .4), segments=3, profile=.5, affect='EDGES')
    return _fim(nome, bm, mat, traco, pai, loc, rot)


def tubo(pts, r, mat, traco=.012, pai=None, nome='tubo', n=26, seg=20, tampa=True):
    """Braço, perna, fio: tubo macio que passa pelos pontos. r = número ou lista (um por ponto)."""
    P = [Vector(p) for p in pts]; rs = r if isinstance(r, (list, tuple)) else [r] * len(P)
    if len(P) == 2: P = [P[0], (P[0] + P[1]) / 2, P[1]]; rs = [rs[0], (rs[0] + rs[-1]) / 2, rs[-1]]
    def cr(A, t):
        i = min(int(t), len(A) - 2); f = t - i
        g = lambda j: A[max(0, min(len(A) - 1, j))]
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        return .5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
    pp = [cr(P, (len(P) - 1) * i / n) for i in range(n + 1)]; rr = [cr(rs, (len(P) - 1) * i / n) for i in range(n + 1)]
    bm = bmesh.new(); an = []; up = Vector((.13, .97, .2)).normalized()
    # bolinhas nas pontas para fechar redondo
    ini = []; fim = []
    if tampa:
        for k in range(5, 0, -1): a = R(18 * k); ini.append((pp[0] - (pp[1] - pp[0]).normalized() * rr[0] * math.sin(a), rr[0] * math.cos(a) + 1e-4))
        for k in range(1, 6): a = R(18 * k); fim.append((pp[-1] + (pp[-1] - pp[-2]).normalized() * rr[-1] * math.sin(a), rr[-1] * math.cos(a) + 1e-4))
    T = ini + list(zip(pp, rr)) + fim
    for i, (c, q) in enumerate(T):
        d = (T[min(i + 1, len(T) - 1)][0] - T[max(i - 1, 0)][0]); d = d.normalized() if d.length > 1e-9 else Vector((0, 0, 1))
        x = d.cross(up).normalized(); y = d.cross(x)
        an.append([bm.verts.new(c + (x * math.cos(2 * math.pi * j / seg) + y * math.sin(2 * math.pi * j / seg)) * q) for j in range(seg)])
    for A, B in zip(an, an[1:]):
        for j in range(seg): bm.faces.new((A[j], A[(j + 1) % seg], B[(j + 1) % seg], B[j]))
    bm.faces.new(an[0][::-1]); bm.faces.new(an[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return _fim(nome, bm, mat, traco, pai, (0, 0, 0), (0, 0, 0))


def funde(partes, mat, traco=.014, voxel=.02, suave=10, pai=None, loc=(0, 0, 0), rot=(0, 0, 0), nome='funde'):
    """Une ovos e cápsulas numa peça só, lisa: ('ovo', centro, raios[, rot]) ou ('cap', a, b, ra, rb)."""
    bm = bmesh.new()
    for q in partes:
        if q[0] == 'ovo':
            r = q[2]; r = (r, r, r) if isinstance(r, (int, float)) else r
            ro = Euler([R(x) for x in q[3]]).to_matrix().to_4x4() if len(q) > 3 else Matrix.Identity(4)
            bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1, matrix=Matrix.Translation(q[1]) @ ro @ Matrix.Diagonal((*r, 1)))
        elif q[0] == 'cx':
            ro = Euler([R(x) for x in q[3]]).to_matrix().to_4x4() if len(q) > 3 else Matrix.Identity(4)
            bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation(q[1]) @ ro @ Matrix.Diagonal((*q[2], 1)))
        else:
            a, b = Vector(q[1]), Vector(q[2]); n = max(2, int((b - a).length / (min(q[3], q[4]) * .35)) + 1)
            for i in range(n + 1):
                t = i / n; bmesh.ops.create_icosphere(bm, subdivisions=3, radius=q[3] + (q[4] - q[3]) * t, matrix=Matrix.Translation(a.lerp(b, t)))
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o)
    rm = o.modifiers.new('r', 'REMESH'); rm.mode = 'VOXEL'; rm.voxel_size = voxel
    sm = o.modifiers.new('s', 'SMOOTH'); sm.iterations = suave; sm.factor = .5
    novo = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = novo; bpy.data.meshes.remove(me)
    novo.materials.clear(); novo.materials.append(mat); novo.polygons.foreach_set('use_smooth', [True] * len(novo.polygons))
    o.location = loc; o.rotation_euler = [R(a) for a in rot]
    if pai: o.parent = pai
    if traco: contorno(o, traco)
    return o


def chapa(pts, h, mat, traco=.012, pai=None, loc=(0, 0, 0), rot=(0, 0, 0), nome='chapa', canto=.008):
    """Recorte plano com espessura (x, z), virado para a câmera (−y)."""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((p[0], 0, p[1])) for p in pts]); bm.normal_update()
    if f.normal.y > 0: f.normal_flip()
    ex = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [g for g in ex['geom'] if isinstance(g, bmesh.types.BMVert)]: v.co.y += h
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if canto:
        ar = [e for e in bm.edges if e.calc_face_angle(0) > 1.2 and abs(e.verts[0].co.y - e.verts[1].co.y) < 1e-6]
        bmesh.ops.bevel(bm, geom=ar, offset=canto, segments=2, profile=.5, affect='EDGES')
    return _fim(nome, bm, mat, traco, pai, loc, rot, liso=False)


def nada(loc=(0, 0, 0), rot=(0, 0, 0), pai=None, esc=1, nome='no'):
    o = bpy.data.objects.new(nome, None); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = [R(a) for a in rot]; o.scale = (esc,) * 3
    if pai: o.parent = pai
    return o


# ---------- luz e imagem ----------
def sol(rot=(48, 8, 32), forca=2.6, hexa='#fff1d6', ang=3):
    d = bpy.data.lights.new('sol', 'SUN'); d.energy = forca; d.color = cor(hexa)[:3]; d.angle = R(ang)
    o = bpy.data.objects.new('sol', d); bpy.context.scene.collection.objects.link(o); o.rotation_euler = [R(a) for a in rot]
    return o


def foto(saida, W=1280, H=720, amostras=16, exposicao=0.0):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = amostras
    c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 2; c.diffuse_bounces = 1; c.glossy_bounces = 1; c.transmission_bounces = 0; c.transparent_max_bounces = 24
    c.caustics_reflective = False; c.caustics_refractive = False; s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = W, H, 100
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = exposicao
    s.render.image_settings.file_format = 'PNG'; s.render.filepath = saida; bpy.ops.render.render(write_still=True)
