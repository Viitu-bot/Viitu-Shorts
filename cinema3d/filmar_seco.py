"""Filma as cenas do pastel. Só refaz o retângulo que mudou de um desenho para o outro.
<python do blender> cinema3d/filmar_seco.py <pasta> <cena> <larg> <amostras> [desenhos "0,5,9"]   (com desenhos = prévia)"""
import sys, os, time, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from PIL import Image
import importlib; pc = importlib.import_module(os.environ.get("CENAS", "pastel_cenas"))      # CENAS=sombra_cenas para o 2º vídeo
from pastel_motor import *
from bpy_extras.object_utils import world_to_camera_view
from filmar import juntar


def estado(s):
    """Retângulo na tela de cada peça visível (com a sombra dela) + o que obriga a refazer tudo: câmera e onda."""
    ob = {}; cam = s.camera; alc = C.ALC[0]; so = -C.LUZ
    for o in s.objects:
        if o.type not in ('MESH', 'CURVE') or o.hide_render: continue
        mw = o.matrix_world; ob[o.name] = (tuple(round(v, 4) for r in mw for v in r), o.get('q', 0), o)
    g = bpy.data.node_groups.get('CLIMA'); tudo = [tuple(round(v, 5) for r in cam.matrix_world for v in r), round(cam.data.lens, 3)]
    if g: tudo += [round(g.nodes[q].outputs[0].default_value, 4) for q in ('fora', 'dentro', 'forca')] + [round(g.nodes['centro'].inputs[q].default_value, 3) for q in range(3)]
    return ob, tudo


def ret(s, o, mw):
    P = []; so = -C.LUZ; alc = C.ALC[0]; M = Matrix([mw[i:i + 4] for i in range(0, 16, 4)])
    for c in o.bound_box:
        w = M @ Vector(c); P.append(w); k = min(alc, max(0, (w.z + .1) / C.LUZ.z)); P.append(w + so * k)
    q = [world_to_camera_view(s, s.camera, w) for w in P]
    if any(v.z < .02 for v in q): return None
    return [min(v.x for v in q), min(v.y for v in q), max(v.x for v in q), max(v.y for v in q)]


ADAP = float(os.environ.get('ADAP', 0))
def tira(saida, W, H, N):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = N; c.use_adaptive_sampling = bool(ADAP); c.adaptive_min_samples = 4; c.adaptive_threshold = ADAP or .01; c.use_denoising = False; c.max_bounces = 0; c.transparent_max_bounces = 24; c.caustics_reflective = c.caustics_refractive = False
    s.render.use_persistent_data = True; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = W, H, 100; s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = 0
    s.render.image_settings.file_format = 'PNG'; s.render.filepath = saida; bpy.ops.render.render(write_still=True)


def main():
    pasta, nome, W, N = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); H = W * 16 // 9; os.makedirs(pasta, exist_ok=True); f, dur, _ = pc.CENAS[nome]; nq = round(dur * FPS); so = None
    if len(sys.argv) > 5: so = [min(nq - 1, int(float(x) * nq)) if '.' in x else min(nq - 1, int(x)) for x in sys.argv[5].split(',')]
    arq = lambda q: f'{pasta}/{nome}_{q:03d}.png'
    if so is None and all(os.path.exists(arq(q)) for q in range(nq)): return print(nome, 'pronta')
    t0 = time.time(); limpa_cena(); pose = f(); s = bpy.context.scene; s.render.use_crop_to_border = True; print(nome, 'montagem', round(time.time() - t0, 1), flush=True); ant = None; cont = [0, 0, 0]
    for q in (so if so is not None else range(nq)):
        t = time.time(); pose(q / FPS); bpy.context.view_layer.update(); at = estado(s)
        at = ({n: (a, b, ret(s, o, a)) for n, (a, b, o) in at[0].items()}, at[1]); s.cycles.seed = 7
        if so is None and os.path.exists(arq(q)): ant = at; continue
        L = 'tudo'
        if so is None and ant is not None and ant[1] == at[1]:
            L = []
            for n in set(ant[0]) | set(at[0]):
                a, b = ant[0].get(n), at[0].get(n)
                if a and b and a[:2] == b[:2]: continue
                for st in (a, b):
                    if not st: continue
                    if st[2] is None: L = 'tudo'; break
                    c = st[2]; c = [max(0, c[0] - 16 / W), max(0, c[1] - 16 / H), min(1, c[2] + 16 / W), min(1, c[3] + 16 / H)]
                    if c[2] > c[0] and c[3] > c[1]: L.append(c)
                if L == 'tudo': break
            if L != 'tudo':
                L = juntar(L) if L else L
                if sum((r[2] - r[0]) * (r[3] - r[1]) for r in L) > .80: L = 'tudo'
        if L == 'tudo': s.render.use_border = False; tira(arq(q) + '.tmp.png', W, H, N); cont[0] += 1; fr = 1
        else:
            base = Image.open(arq(q - 1)).convert('RGB'); fr = 0; cont[1 if L else 2] += 1
            for r in L:
                x0, x1 = int(r[0] * W), min(W, int(r[2] * W) + 1); y0, y1 = int(r[1] * H), min(H, int(r[3] * H) + 1); fr += (x1 - x0) * (y1 - y0) / W / H
                s.render.use_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = x0 / W, x1 / W, y0 / H, y1 / H
                tira(arq(q) + '.p.png', W, H, N); im = Image.open(arq(q) + '.p.png').convert('RGB'); base.paste(im, (x0, H - y1))
            base.save(arq(q) + '.tmp.png'); os.path.exists(arq(q) + '.p.png') and os.remove(arq(q) + '.p.png')
        os.replace(arq(q) + '.tmp.png', arq(q)); ant = at; print(nome, q, f'{round(time.time() - t, 1)}s', f'{fr:.0%}', flush=True)
    print(nome, 'fim · inteiros', cont[0], '· pedaço', cont[1], '· parado', cont[2], round(time.time() - t0), 's', flush=True)


if __name__ == '__main__': main()
