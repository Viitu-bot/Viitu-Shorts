"""Primeiro quadro das 3 ideias do 2º vídeo do Fulano (01/01/2027), para o dono escolher olhando.
<python do blender> cinema3d/ideias2.py <sombra|porta|palito> <saida.png> <larg> [amostras]"""
import sys, os, time, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pastel_cenas import *


def vira_sombra(n, hexa='#5a3d5c'):
    """Chapa o boneco inteiro numa cor só."""
    M = aceso(hexa)
    for o in n.children_recursive:
        if o.type in ('MESH', 'CURVE'):
            for i in range(len(o.data.materials)): o.data.materials[i] = M


def sombra():      # ele parado; na parede, a sombra dele já levou a bolada
    caixa((0, 4, -.06), (30, 22, .1), cr0('#b9a58f', '#8f7f98'), 0, 0); [caixa((i * .7, -1, -.004), (.014, 6, .003), aceso('#9d8b80'), 0, 0) for i in range(-6, 7)]; caixa((0, 16, 8), (60, .1, 40), cel0('#4a9ad6', '#4a9ad6', .16, False), 0, 0); ceu('#4a9ad6', '#4a9ad6', 1.0)
    for x, h, c1 in ((-1.9, 4.3, '#c65b45'), (.3, 4.9, '#3b8c84'), (2.4, 4.4, '#5b7fb0')): caixa((x, 5.2, h / 2), (1.9, 1, h), cr0(c1), TR * 1.4, .02); caixa((x, 5.1, h + .05), (2.05, 1.2, .10), cr0('#8f3b2e'), TR * 1.3, .02); [caixa((x + q, 4.68, h - .62), (.42, .05, .46), aceso('#3f7ea6'), TR * 1.1, .01) for q in (-.42, .42)]
    caixa((0, .30, 1.30), (9, .16, 2.60), cr0('#f0b948', '#c98a3a'), 0, 0); caixa((0, .26, 2.66), (9.2, .36, .14), cr0('#8f3b2e', '#6b2c34'), TR, .02); caixa((0, .20, .11), (9, .08, .22), cr0('#c8623a', '#96473a'), TR, .005); bandeirinhas(0, [((-3, .0, 3.12), (3.2, .0, 3.02), .16, 17)])
    s = Ator(heroi_); n, _ = s.pose((.50, .20, .02), 0, (0, -34, 0), (0, -17, 0), esc=(1.24, .02, 1.24), humor='seco', maoE=(-.46, -.02, 1.02), poseE='aberta', maoD=(.44, -.02, .96), poseD='aberta', peE=(-.10, 0, 0), peD=(.32, 0, .22)); vira_sombra(s.no)
    M = aceso('#5a3d5c'); disco((.425, .185, 2.00), .175, .004, M, 0, None, (90, 0, 0))
    BX = .425
    for a in (8, 40, -24): q = R(a); contorno_fio([(BX + .25 * math.cos(q), .18, 2.00 + .25 * math.sin(q)), (BX + .44 * math.cos(q), .18, 2.00 + .44 * math.sin(q))], .014, M, None, False)
    bm = bmesh.new(); V = [bm.verts.new(p) for p in ((-.50, -1.14, .002), (-.20, -1.14, .002), (.62, .16, .002), (.34, .16, .002))]; bm.faces.new(V); me = bpy.data.meshes.new('chao'); bm.to_mesh(me); me.materials.append(M); bpy.context.collection.objects.link(bpy.data.objects.new('chao', me))
    Ator(heroi_).pose((-.40, -1.25, 0), 12, (0, 0, 10), humor='desconfia', mira=(.022, .006), **BOLSO_E, **BOLSO_D); camera((.0, -6.6, 1.36), (.06, 0, 1.28), 66)


def porta():      # abriu a geladeira: lá dentro é o quarto do melhor amigo
    antes = set(bpy.data.objects); quarto(); novo = [o for o in bpy.data.objects if o not in antes and o.parent is None]
    for o in novo: o.location.y += 2.9; o.location.x += .62; o.location.z += .10
    Ator(beto_).pose((.40, 1.75, .12), -14, (0, 4, -8), humor=('guloso', {'e': 1.14, 'b': 'aberta', 'r': .046}), mira=(-.014, 0), maoE=(-.34, -.20, 1.28), poseE='aberta', maoD=(.20, -.28, .88), poseD='relax')
    A, K = cr0('#7fb8b0', '#4f8a8a'), aceso('#5f9c98'); X0, X1, Z1 = -.06, .84, 2.14      # parede da cozinha com o vão
    for a, b in (((-2.54, .9, 2.0), (4.96, .1, 4.2)), ((3.34, .9, 2.0), (5.0, .1, 4.2)), ((.39, .9, 3.3), (.9, .1, 2.2))): caixa(a, b, A, 0, 0)
    for i in range(-10, 14):
        x = i * .26
        if not X0 - .1 < x < X1 + .1: caixa((x, .846, 1.9), (.010, .01, 3.9), K, 0, 0)
        else: caixa((x, .846, 3.0), (.010, .01, 1.9), K, 0, 0)
    for i in range(16): z = .26 * i; [caixa((x, .846, z), (w, .01, .010), K, 0, 0) for x, w in (((-2.5, 4.9), (3.4, 4.9)) if z < 2.3 else ((0, 9),))]
    caixa((0, -1.2, -.06), (9, 4.2, .1), cr0('#e8d3b0', '#9a7a8a'), 0, 0); [caixa((i * .5, j * .5 - .2, -.006), (.5, .5, .004), cr0('#c86a4a', '#7c4453'), 0, 0) for i in range(-5, 6) for j in range(-5, 3) if (i + j) % 2]
    G = cr0('#eef1f0', '#aab4c8'); Y = .52
    for a, b in (((X0 - .03, Y, 1.10), (.08, .80, 2.30)), ((X1 + .03, Y, 1.10), (.08, .80, 2.30)), ((.39, Y, Z1 + .07), (1.04, .80, .16)), ((.39, Y, .07), (1.04, .80, .16))): caixa(a, b, G, TR, .03)
    V = cr0('#cfeaf2', '#93bccd'); caixa((.39, .42, 1.845), (.90, .50, .022), V, TR * .8, .004)      # prateleira de cima, com comida
    caixa((.08, .30, 1.965), (.15, .15, .22), cr0('#2f6db0'), TR, .01); caixa((.08, .30, 2.085), (.15, .05, .05), cr0('#fbf0dc'), TR * .8, .005); [ovo((.26 + .10 * i, .30, 1.905), (.045, .045, .055), cr0('#f3d9b8', '#c99f86'), TR * .8) for i in range(3)]; disco((.68, .30, 1.94), .085, .16, cr0('#c8312f'), TR); disco((.68, .30, 2.03), .088, .03, cr0('#e0a02f'), TR * .8)
    d = nada((X1 + .07, .10, 0), (0, 0, 122)); caixa((-.44, 0, 1.10), (.90, .09, 2.28), G, TR, .035, d); caixa((-.44, .055, 1.10), (.78, .03, 2.06), cr0('#ffffff', '#c3cbdb'), TR * .6, .02, d)
    for z, L in ((.40, ('#2f8f63', '#c8312f', '#e0a02f')), (1.02, ('#c8312f', '#fbf0dc', '#2f6db0')), (1.60, ('#e0a02f', '#2f8f63', '#b04a78'))):
        caixa((-.44, .13, z + .07), (.72, .015, .13), V, TR * .7, .004, d); caixa((-.44, .10, z), (.72, .09, .02), V, TR * .7, .004, d)
        for k_, h_ in enumerate(L): x = -.66 + .22 * k_; disco((x, .10, z + .13), .050, .24, cr0(h_), TR * .8, d); disco((x, .10, z + .28), .024, .07, cr0('#fbf0dc'), TR * .7, d)
    caixa((-1.32, .55, .46), (1.5, .62, .92), cr0('#fbf0dc'), TR, .015); caixa((-1.32, .52, .95), (1.6, .72, .06), cr0('#8d93ad'), TR, .012); disco((-.98, .50, 1.10), .17, .24, cr0('#c8312f'), TR); disco((-.98, .50, 1.24), .18, .03, cr0('#8a2226'), TR * .8); ovo((-.98, .50, 1.28), .030, tinta(), 0)
    Ator(heroi_).pose((-.40, -.80, 0), 22, (0, 0, 2), humor='desconfia', mira=(.020, .004), maoD=(.300, -.14, 1.10), poseD='aberta', **BOLSO_E); camera((-.14, -6.2, 1.46), (.17, 0, 1.27), 72)


def palito():      # o palito manda abaixar; a bola já vem
    T_ = campo(False, True, False); pula(T_, .2); M = Ator(CHUTADOR, True); M.pose((.95, 1.9, 0), -26, (0, 0, -8), humor='grito', maoE=(-.30, -.20, 1.22), poseE='aberta', maoD=(.30, -.20, 1.22), poseD='aberta')
    b = bola_(1.25); b.location = (.42, -.95, 1.70); b.rotation_euler = (.3, .6, .1); [contorno_fio([(.61 + .03 * i, -.80, 1.84 - .12 * i), (.90 + .03 * i, -.60, 1.93 - .12 * i)], .014, aceso('#fbf0dc'), None, False) for i in range(3)]
    def com(n, c):
        q = nada((.01, -.46, 1.00), (0, -6, 0), n); w, h = .33, .084; P = [(w * (1 if math.cos(a) > 0 else -1) * .78 + .084 * math.cos(a), h * math.sin(a)) for a in (2 * math.pi * i / 40 for i in range(40))]
        chapa(P, .022, cr0('#f3cf94', '#c8935a'), TR, q, canto=.004); letra('ABAIXA', .172, aceso('#a8321f'), q, (-.018, -.026, -.002))
        funde([('ovo', (-.315, -.004, .016), (.062, .040, .094)), ('ovo', (-.292, -.004, -.076), (.022, .020, .042))], cel0('#e8537a', '#a82f5c'), TR * .8, .008, 5, q)
    Ator(heroi_).pose((-.14, -1.45, 0), 6, (10, 0, 2), humor='desconfia', mira=(.004, -.022), maoD=(.300, -.420, .965), poseD='segura', eixoD=((-1, -.1, .25), (0, -1, 0)), com=com, **BOLSO_E); camera((.04, -6.2, 1.48), (.02, 0, 1.285), 84)


if __name__ == '__main__':
    q, sa, W = sys.argv[1], os.path.abspath(sys.argv[2]), int(sys.argv[3]); N = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    t = time.time(); limpa_cena(); globals()[q](); mundo(); frio(0); foto(sa, W, W * 16 // 9, N); print(q, round(time.time() - t, 1), 's')
