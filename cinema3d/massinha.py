"""Peças da estética "Casa de Massinha" (canal novo): tudo modelado aqui, em código, no Blender (Cycles).
Regras do visual: dados/canal_novo/estetica.md. Uso: <blender-python> cinema3d/cena_teste.py saida.png"""
import math, random
import bpy, bmesh
from mathutils import Vector, Matrix, noise

R = math.radians


def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene


def cor(hexa):
    h = hexa.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1,)


_mats = {}


def massa(hexa, digital=1.0, brilho=0.42, sss=0.12, escala=1.0, mancha=0.06, calombo=1.0):
    """Material de massinha: cor com leve mancha, calombo de mão e marca de dedo (relevo), miolo translúcido."""
    k = (hexa, digital, brilho, sss, escala, mancha, calombo)
    if k in _mats:
        return _mats[k]
    m = bpy.data.materials.new('massa_' + hexa)
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    p = n['Principled BSDF']
    geo = n.new('ShaderNodeTexCoord')
    # mancha de cor
    ruido = n.new('ShaderNodeTexNoise'); ruido.inputs['Scale'].default_value = 5 * escala; ruido.inputs['Detail'].default_value = 3
    l.new(geo.outputs['Object'], ruido.inputs['Vector'])
    hsv = n.new('ShaderNodeHueSaturation'); hsv.inputs['Color'].default_value = cor(hexa)
    faixa = n.new('ShaderNodeMapRange'); faixa.inputs['To Min'].default_value = 1 - mancha * 1.6; faixa.inputs['To Max'].default_value = 1 + mancha * 1.6
    l.new(ruido.outputs[0], faixa.inputs['Value']); l.new(faixa.outputs[0], hsv.inputs['Value'])
    l.new(hsv.outputs[0], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 1 - brilho
    p.inputs['Specular IOR Level'].default_value = 0.45
    p.inputs['Subsurface Weight'].default_value = sss
    p.inputs['Subsurface Radius'].default_value = (0.06, 0.03, 0.02)
    p.inputs['Subsurface Scale'].default_value = 0.5
    # calombo grande (mão amassando)
    g = n.new('ShaderNodeTexNoise'); g.inputs['Scale'].default_value = 9 * escala; g.inputs['Detail'].default_value = 2
    l.new(geo.outputs['Object'], g.inputs['Vector'])
    b1 = n.new('ShaderNodeBump'); b1.inputs['Strength'].default_value = 0.35 * calombo; b1.inputs['Distance'].default_value = 0.03 / escala
    l.new(g.outputs[0], b1.inputs['Height'])
    ult = b1
    if digital:
        # marca de dedo: anéis em volta do centro de células espalhadas
        v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 13 * escala; v.inputs['Randomness'].default_value = 1
        mix = n.new('ShaderNodeMixRGB'); mix.inputs[0].default_value = 0.035
        l.new(geo.outputs['Object'], mix.inputs[1]); l.new(g.outputs['Color'], mix.inputs[2])
        l.new(mix.outputs[0], v.inputs['Vector'])
        s = n.new('ShaderNodeMath'); s.operation = 'SINE'
        mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 80
        l.new(v.outputs['Distance'], mu.inputs[0]); l.new(mu.outputs[0], s.inputs[0])
        som = n.new('ShaderNodeMapRange'); som.inputs['From Min'].default_value = 0.42; som.inputs['From Max'].default_value = 0.2
        l.new(v.outputs['Distance'], som.inputs['Value'])
        # só algumas células têm marca
        esc = n.new('ShaderNodeSeparateColor'); l.new(v.outputs['Color'], esc.inputs[0])
        gt = n.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.72; l.new(esc.outputs[0], gt.inputs[0])
        a = n.new('ShaderNodeMath'); a.operation = 'MULTIPLY'; l.new(s.outputs[0], a.inputs[0]); l.new(som.outputs[0], a.inputs[1])
        c = n.new('ShaderNodeMath'); c.operation = 'MULTIPLY'; l.new(a.outputs[0], c.inputs[0]); l.new(gt.outputs[0], c.inputs[1])
        b2 = n.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = 0.14 * digital; b2.inputs['Distance'].default_value = 0.008 / escala
        l.new(c.outputs[0], b2.inputs['Height']); l.new(b1.outputs[0], b2.inputs['Normal'])
        ult = b2
    l.new(ult.outputs[0], p.inputs['Normal'])
    _mats[k] = m
    return m


def liso(hexa, rug=0.12, metal=0.0, coat=0.0):
    k = ('liso', hexa, rug, metal, coat)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new('liso_' + hexa); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = cor(hexa); p.inputs['Roughness'].default_value = rug
    p.inputs['Metallic'].default_value = metal; p.inputs['Coat Weight'].default_value = coat
    _mats[k] = m
    return m


def _obj(nome, me, mat=None, pai=None):
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    if pai: o.parent = pai
    return o


def vazio(nome, loc=(0, 0, 0), pai=None, rot=(0, 0, 0), esc=1):
    o = bpy.data.objects.new(nome, None); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = [R(a) for a in rot]; o.scale = (esc,) * 3
    if pai: o.parent = pai
    return o


def bolha(nome, partes, mat, voxel=0.02, suave=8, pai=None, loc=(0, 0, 0), rot=(0, 0, 0), mao=0.006, semente=0):
    """Une esferas/cápsulas numa peça só, como massinha alisada com o dedo.
    partes: (centro, raio|(rx,ry,rz)[, rot]) = elipsoide · (p1, p2, r1, r2) = cápsula cônica"""
    bm = bmesh.new()
    for q in partes:
        if len(q) == 4:
            a, b, r1, r2 = Vector(q[0]), Vector(q[1]), q[2], q[3]
            n = max(2, int((b - a).length / (min(r1, r2) * 0.35)) + 1)
            for i in range(n + 1):
                t = i / n
                bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r1 + (r2 - r1) * t, matrix=Matrix.Translation(a.lerp(b, t)))
        else:
            c, r = q[0], q[1]
            r = (r, r, r) if isinstance(r, (int, float)) else r
            ro = Matrix.Identity(4)
            if len(q) == 3:
                from mathutils import Euler
                ro = Euler([R(x) for x in q[2]]).to_matrix().to_4x4()
            bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1, matrix=Matrix.Translation(c) @ ro @ Matrix.Diagonal((*r, 1)))
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    o = _obj(nome, me)
    rm = o.modifiers.new('r', 'REMESH'); rm.mode = 'VOXEL'; rm.voxel_size = voxel; rm.use_smooth_shade = True
    sm = o.modifiers.new('s', 'SMOOTH'); sm.iterations = suave; sm.factor = 0.5
    dg = bpy.context.evaluated_depsgraph_get()
    novo = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear(); o.data = novo; bpy.data.meshes.remove(me)
    if mao:
        for v in novo.vertices:
            v.co += v.normal * mao * noise.noise(v.co * 7 + Vector((semente, 0, 0)))
    novo.materials.clear(); novo.materials.append(mat)
    novo.polygons.foreach_set('use_smooth', [True] * len(novo.polygons))
    o.location = loc; o.rotation_euler = [R(a) for a in rot]
    if pai: o.parent = pai
    return o


def bola(nome, c, r, mat, pai=None, rot=(0, 0, 0), seg=32):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1)
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = _obj(nome, me, mat, pai); o.location = c; o.scale = (r, r, r) if isinstance(r, (int, float)) else r
    o.rotation_euler = [R(a) for a in rot]
    return o


def rolinho(nome, pts, r, mat, pai=None, fechado=False, raios=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Cobrinha de massinha passando pelos pontos."""
    cu = bpy.data.curves.new(nome, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5
    cu.use_fill_caps = True; cu.resolution_u = 10
    s = cu.splines.new('NURBS'); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        s.points[i].co = (*p, 1); s.points[i].radius = raios[i] if raios else 1
    s.use_endpoint_u = not fechado; s.use_cyclic_u = fechado; s.order_u = min(4, len(pts))
    o = bpy.data.objects.new(nome, cu); bpy.context.scene.collection.objects.link(o)
    cu.materials.append(mat); o.location = loc; o.rotation_euler = [R(a) for a in rot]
    if pai: o.parent = pai
    return o


def tijolo(nome, loc, tam, mat, chanfro=0.02, rot=(0, 0, 0), pai=None, torto=0.006, cortes=6, semente=0):
    """Bloco com quinas amassadas (nada é perfeitamente reto)."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x * tam[0], v.co.y * tam[1], v.co.z * tam[2]))
    c = min(chanfro, min(tam) * 0.45)
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=c, segments=4, profile=0.5, affect='EDGES')
    gr = [e for e in bm.edges if e.calc_length() > max(tam) * 0.3]
    if cortes: bmesh.ops.subdivide_edges(bm, edges=gr, cuts=cortes, use_grid_fill=True)
    if torto:
        for v in bm.verts:
            q = v.co * 3.1 + Vector((semente * 3.7 + loc[0], loc[1], loc[2]))
            v.co += Vector((noise.noise(q), noise.noise(q + Vector((9, 0, 0))), noise.noise(q + Vector((0, 9, 0))))) * torto
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = _obj(nome, me, mat, pai); o.location = loc; o.rotation_euler = [R(a) for a in rot]
    return o


def prato(nome, loc, r, h, mat, pai=None, r2=None, rot=(0, 0, 0), chanfro=0.01, seg=48):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    ar = [e for e in bm.edges if e.calc_face_angle(0) > 0.6]
    bmesh.ops.bevel(bm, geom=ar, offset=chanfro, segments=3, profile=0.5, affect='EDGES')
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = _obj(nome, me, mat, pai); o.location = loc; o.rotation_euler = [R(a) for a in rot]
    return o


def caquinho(x0, x1, y0, y1, cores, rejunte, passo=0.17, altura=0.02, z=0, semente=3):
    """Piso de caquinho: cacos de verdade (Voronoi), cada um com quina gasta e altura um pouco diferente."""
    import numpy as np
    from scipy.spatial import Voronoi
    rnd = np.random.default_rng(semente)
    nx, ny = int((x1 - x0) / passo) + 4, int((y1 - y0) / passo) + 4
    P = np.array([[x0 + (i - 1.5 + rnd.uniform(-.42, .42)) * passo, y0 + (j - 1.5 + rnd.uniform(-.42, .42)) * passo] for i in range(nx) for j in range(ny)])
    vo = Voronoi(P)
    bm = bmesh.new(); mats = [massa(c, digital=0.5, brilho=0.5, sss=0.03) for c in cores]
    pesos = np.array([5, 3, 1.4, .8][:len(cores)], float); pesos /= pesos.sum()
    for i, reg in enumerate(vo.point_region):
        v = vo.regions[reg]
        if -1 in v or len(v) < 3: continue
        pol = vo.vertices[v]; c = pol.mean(0)
        if not (x0 - passo < c[0] < x1 + passo and y0 - passo < c[1] < y1 + passo): continue
        d = np.linalg.norm(pol - c, axis=1, keepdims=True)
        pol = c + (pol - c) * np.clip((d - 0.013) / d, 0.3, 1)
        h = altura + rnd.uniform(-.004, .004)
        f = bm.faces.new([bm.verts.new((p[0], p[1], z + h)) for p in pol])
        if f.normal.z < 0: f.normal_flip()
        f.material_index = int(rnd.choice(len(cores), p=pesos)); f.smooth = True
        mi = f.material_index
        ex = bmesh.ops.extrude_face_region(bm, geom=[f])
        base = [g for g in ex['geom'] if isinstance(g, bmesh.types.BMVert)]
        # a face extrudada vira o topo; a original desce e fica embaixo
        for g in base: g.co.z += 0
        for q in f.verts: q.co.z = z - 0.01
        topo = [g for g in ex['geom'] if isinstance(g, bmesh.types.BMFace)]
        for t in topo:
            for e in t.edges:
                for q in e.link_faces: q.material_index = mi; q.smooth = True
        ed = list({e for t in topo for e in t.edges})
        bmesh.ops.bevel(bm, geom=ed, offset=0.006, segments=2, profile=0.6, affect='EDGES')
    me = bpy.data.meshes.new('caquinho'); bm.normal_update(); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = _obj('caquinho', me)
    for m in mats: me.materials.append(m)
    base = tijolo('rejunte', ((x0 + x1) / 2, (y0 + y1) / 2, z - 0.05), (x1 - x0 + 1, y1 - y0 + 1, 0.12), massa(rejunte, digital=0, brilho=0.1, sss=0), torto=0)
    return o, base


def letras(texto, loc, tam, mat, fonte, rot=(90, 0, 0), fundo=0.05, pai=None):
    cu = bpy.data.curves.new('letras', 'FONT'); cu.body = texto; cu.size = tam; cu.extrude = fundo; cu.bevel_depth = fundo * 0.45; cu.bevel_resolution = 4
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.font = bpy.data.fonts.load(fonte, check_existing=True)
    o = bpy.data.objects.new('letras', cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat)
    o.location = loc; o.rotation_euler = [R(a) for a in rot]
    if pai: o.parent = pai
    return o


def olhar(o, alvo):
    d = Vector(alvo) - o.location
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


def camera(loc, alvo, lente=60, foco=None, f=1.6):
    c = bpy.data.cameras.new('cam'); c.lens = lente; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36
    o = bpy.data.objects.new('cam', c); bpy.context.scene.collection.objects.link(o); o.location = loc; olhar(o, alvo)
    if foco:
        c.dof.use_dof = True; c.dof.focus_distance = (Vector(foco) - Vector(loc)).length; c.dof.aperture_fstop = f
    bpy.context.scene.camera = o
    return o


def area(loc, alvo, tam, forca, hexa='#ffffff'):
    d = bpy.data.lights.new('area', 'AREA'); d.size = tam; d.energy = forca; d.color = cor(hexa)[:3]
    o = bpy.data.objects.new('area', d); bpy.context.scene.collection.objects.link(o); o.location = loc; olhar(o, alvo)
    return o


def sol(rot, forca, hexa, ang=6):
    d = bpy.data.lights.new('sol', 'SUN'); d.energy = forca; d.color = cor(hexa)[:3]; d.angle = R(ang)
    o = bpy.data.objects.new('sol', d); bpy.context.scene.collection.objects.link(o); o.rotation_euler = [R(a) for a in rot]
    return o


def ceu(baixo, cima, forca=0.7):
    """Céu em degradê: ilumina a sombra com azul claro (sem canto escuro)."""
    w = bpy.data.worlds.new('ceu'); bpy.context.scene.world = w; w.use_nodes = True
    n, l = w.node_tree.nodes, w.node_tree.links
    tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); rp = n.new('ShaderNodeValToRGB')
    l.new(tc.outputs['Generated'], sp.inputs[0]); l.new(sp.outputs['Z'], rp.inputs[0]); l.new(rp.outputs[0], n['Background'].inputs[0])
    rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = cor(baixo)
    rp.color_ramp.elements[1].position = 0.55; rp.color_ramp.elements[1].color = cor(cima)
    n['Background'].inputs[1].default_value = forca


def render(saida, larg=540, alt=960, amostras=48, contraste='AgX - Punchy', exposicao=0.0, transform='AgX'):
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = amostras
    s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = 0.05
    s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.max_bounces = 4; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 2; s.cycles.transmission_bounces = 3
    s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False
    s.render.use_persistent_data = True
    s.render.resolution_x = larg; s.render.resolution_y = alt; s.render.resolution_percentage = 100
    s.view_settings.view_transform = transform
    if contraste:
        try: s.view_settings.look = contraste
        except TypeError: pass
    s.view_settings.exposure = exposicao
    s.render.image_settings.file_format = 'PNG'; s.render.filepath = saida
    bpy.ops.render.render(write_still=True)
