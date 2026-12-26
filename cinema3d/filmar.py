"""Filma uma cena do piloto. Só refaz o pedaço da imagem que mudou (o resto é o quadro anterior, como em massinha de verdade).
python filmar.py <modulo> <pasta> <cena> <larg> <alt> <amostras> [quadros "0,5,9"]   (com quadros = imagem inteira, para prévia)
INTEIRO=1 refaz a imagem toda em cada quadro (sem emenda, mais lento)."""
import sys, os, time, importlib, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, __file__.rsplit('/', 1)[0])
from massinha import *
from anim_teste import rapido, FPS
from personagens import acertar_brilhos
from bpy_extras.object_utils import world_to_camera_view
from PIL import Image


def estado(s):
    ob, luz = {}, []
    for o in s.objects:
        m = o.matrix_world
        if o.type in ('MESH', 'CURVE', 'FONT'):
            if 'nunca' in o: continue
            ob[o.name] = (tuple(round(v, 4) for r in m for v in r), o.hide_render)
        elif o.type == 'LIGHT': luz.append((o.name, round(o.data.energy, 2), tuple(round(v, 3) for r in m for v in r)))
        elif o.type == 'CAMERA' and o is s.camera: luz.append((tuple(round(v, 5) for r in m for v in r), round(o.data.lens, 3)))
    for m in bpy.data.materials:
        if m.name.startswith('em') and m.use_nodes: luz.append(round(m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value, 3))
    b = s.world.node_tree.nodes.get('Background'); luz.append(round(b.inputs[1].default_value, 3))
    return ob, luz


def caixa(s, o, mat, sold):
    """Retângulo na tela do objeto + da sombra dele (chão e parede). None = passou por trás da câmera."""
    P = []; M = Matrix([mat[i:i + 4] for i in range(0, 16, 4)])
    for c in o.bound_box:
        w = M @ Vector(c); P.append(w)
        if sold.z < -.05 and w.z > .02:
            k = (w.z - .02) / -sold.z
            if sold.y > .05 and w.y < 1.5: k = min(k, (1.5 - w.y) / sold.y)
            P.append(w + sold * k)
    q = [world_to_camera_view(s, s.camera, w) for w in P]
    if any(v.z < .05 for v in q): return None
    return [min(v.x for v in q), min(v.y for v in q), max(v.x for v in q), max(v.y for v in q)]


def juntar(R, mx=3):
    ar = lambda r: (r[2] - r[0]) * (r[3] - r[1]); un = lambda a, b: [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
    if len(R) > 12:      # personagem com centenas de peças: junta por vizinhança antes (a conta exata abaixo cresce ao cubo)
        P = []
        for r in sorted(R, key=ar, reverse=True):
            k = min(range(len(P)), key=lambda i: ar(un(P[i], r)) - ar(P[i]), default=None)
            if k is not None and (len(P) >= 12 or ar(un(P[k], r)) - ar(P[k]) - ar(r) < .01): P[k] = un(P[k], r)
            else: P.append(r)
        R = P
    while len(R) > 1:
        custo, i, j = min((ar(un(a, b)) - ar(a) - ar(b), i, j) for i, a in enumerate(R) for j, b in enumerate(R) if i < j)
        if custo > .02 and len(R) <= mx: break
        n = un(R[i], R[j]); R = [r for k, r in enumerate(R) if k not in (i, j)] + [n]
    return R


def main():
    mod, pasta, cena = importlib.import_module(sys.argv[1]), sys.argv[2], sys.argv[3]; W, H, N = map(int, sys.argv[4:7]); os.makedirs(pasta, exist_ok=True)
    dur = mod.duracao(cena); nq = round(dur * FPS); so = [int(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else None
    arq = lambda q: f'{pasta}/{cena}_{q:03d}.png'
    if so is None and all(os.path.exists(arq(q)) for q in range(nq)): return print(cena, 'pronta')
    t0 = time.time(); pose = mod.montar(cena); rapido(); s = bpy.context.scene; s.cycles.use_adaptive_sampling = False; s.render.use_crop_to_border = True
    sold = next((o.matrix_world.to_3x3() @ Vector((0, 0, -1)) for o in s.objects if o.name.startswith('sol') and o.type == 'LIGHT'), Vector((0, 0, -1)))
    dentro = next((o for o in s.objects if o.type == 'LIGHT' and o.name.startswith('dentro')), None); perto = any(o.type == 'LIGHT' and o.name.startswith(('luzporta', 'luzjan', 'quente', 'abajur')) for o in s.objects)
    def comodo():      # luz de dentro da casinha cortada: a sombra anda na parede do fundo, então refaz o cômodo todo
        q = [world_to_camera_view(s, s.camera, o.matrix_world @ Vector(c)) for o in dentro.parent.children_recursive if o.type in ('MESH', 'CURVE') for c in o.bound_box]
        return [max(0, min(v.x for v in q) - .02), max(0, min(v.y for v in q) - .06), min(1, max(v.x for v in q) + .02), min(1, max(v.y for v in q) + .02)]
    print(cena, 'montagem', round(time.time() - t0, 1), flush=True); ant = None; cont = [0, 0, 0]
    for q in (so if so is not None else range(nq)):
        q = min(q, nq - 1); pose(q / FPS); acertar_brilhos()
        for o in s.objects:
            if o.name.startswith('fumaca'):
                for c in o.children: c.hide_render = o.scale[0] < .25
        bpy.context.view_layer.update(); at = estado(s)
        if so is None and os.path.exists(arq(q)): ant = at; continue
        t = time.time(); s.cycles.seed = q; R = 'tudo'
        if so is None and ant is not None and ant[1] == at[1] and not os.environ.get('INTEIRO') and cena not in getattr(mod, 'INTEIRAS', ()):      # INTEIRAS = cenas em que a sombra grande muda e o pedaço deixaria emenda
            R = []
            for n, v in at[0].items():
                a = ant[0].get(n)
                if a == v or (a and a[1] and v[1]): continue
                o = s.objects[n]
                for st in (a, v):
                    if st and not st[1]:
                        c = caixa(s, o, st[0], sold)
                        if c is None: R = 'tudo'; break
                        mg = (.14 if o.active_material and o.active_material.name.startswith('em') else .09 if perto else .03) + 14 / W; c = [max(0, c[0] - mg), max(0, c[1] - mg * W / H), min(1, c[2] + mg), min(1, c[3] + mg * W / H)]
                        if c[2] > c[0] and c[3] > c[1]: R.append(c)
                if R == 'tudo': break
            if R != 'tudo':
                if R and dentro: k = comodo(); R = [r for r in R if not (r[0] >= k[0] and r[1] >= k[1] and r[2] <= k[2] and r[3] <= k[3])] + [k]
                R = juntar(R)
                if sum((r[2] - r[0]) * (r[3] - r[1]) for r in R) > .72: R = 'tudo'
        if R == 'tudo':
            s.render.use_border = False; render(arq(q) + '.tmp.png', W, H, N, None, 0, 'Standard'); os.replace(arq(q) + '.tmp.png', arq(q)); cont[0] += 1; fr = 1
        else:
            base = Image.open(arq(q - 1)).convert('RGB'); fr = 0; cont[1 if R else 2] += 1
            for r in R:
                x0, x1 = int(r[0] * W), min(W, int(r[2] * W) + 1); y0, y1 = int(r[1] * H), min(H, int(r[3] * H) + 1); fr += (x1 - x0) * (y1 - y0) / W / H
                s.render.use_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = x0 / W, x1 / W, y0 / H, y1 / H
                render(arq(q) + '.p.png', W, H, N, None, 0, 'Standard'); im = Image.open(arq(q) + '.p.png').convert('RGB'); w, h = im.size
                X, Y = np.arange(w), np.arange(h); F = 12.
                ax = np.minimum(np.where(x0 > 0, (X + 1) / F, 1), np.where(x1 < W, (w - X) / F, 1)).clip(0, 1); ay = np.minimum(np.where(y1 < H, (Y + 1) / F, 1), np.where(y0 > 0, (h - Y) / F, 1)).clip(0, 1)
                base.paste(im, (x0, H - y1), Image.fromarray((np.outer(ay, ax) * 255).astype('uint8')))
            base.save(arq(q) + '.tmp.png'); os.replace(arq(q) + '.tmp.png', arq(q))
            if os.path.exists(arq(q) + '.p.png'): os.remove(arq(q) + '.p.png')
        ant = at; print(cena, q, f'{round(time.time() - t, 1)}s', f'{fr:.0%}', flush=True)
    print(cena, 'fim · inteiros', cont[0], '· pedaço', cont[1], '· parado', cont[2], flush=True)


import numpy as np
if __name__ == '__main__': main()
