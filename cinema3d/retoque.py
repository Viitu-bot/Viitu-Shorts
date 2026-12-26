"""Refaz só um pedaço das imagens já desenhadas (peça trocada depois), sem redesenhar a cena toda.
python retoque.py <modulo> <pasta> <pasta_antes> <cena> <larg> <alt> <amostras> <personagem> x0,x1,y0,y1,z0,z1
<pasta_antes> guarda as imagens originais (é dela que sai o fundo). A caixa é no eixo do personagem (vazio 'vo', 'gente'...)."""
import sys, os, shutil, importlib; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from filmar import *


def main():
    mod, pasta, antes, cena = importlib.import_module(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]; W, H, N = map(int, sys.argv[5:8]); quem = sys.argv[8]; x0, x1, y0, y1, z0, z1 = map(float, sys.argv[9].split(',')); os.makedirs(antes, exist_ok=True)
    nq = round(mod.duracao(cena) * FPS); pose = mod.montar(cena); rapido(); s = bpy.context.scene; s.cycles.use_adaptive_sampling = False; s.render.use_crop_to_border = True; s.cycles.seed = 7; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = W, H, 100; ant = None; imv = None; n = 0
    R0 = [o for o in s.objects if o.type == 'EMPTY' and o.name.split('.')[0] == quem]; print(cena, quem, len(R0), flush=True)
    for q in range(nq):
        f, a, ok = f'{pasta}/{cena}_{q:03d}.png', f'{antes}/{cena}_{q:03d}.png', f'{antes}/{cena}_{q:03d}.ok'
        if os.path.exists(ok): ant = None; continue
        if not os.path.exists(a): shutil.copy(f, a + '.tmp'); os.replace(a + '.tmp', a)
        pose(q / FPS); acertar_brilhos()
        for o in s.objects:
            if o.name.startswith('fumaca'):
                for c in o.children: c.hide_render = o.scale[0] < .25
        bpy.context.view_layer.update(); at = estado(s); base = Image.open(a).convert('RGB')
        for r in R0:
            P = [world_to_camera_view(s, s.camera, r.matrix_world @ Vector((x, y, z))) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
            if any(v.z < .05 for v in P): continue
            m = 16; X0, X1 = max(0, int(min(v.x for v in P) * W) - m), min(W, int(max(v.x for v in P) * W) + m); Y0, Y1 = max(0, int(min(v.y for v in P) * H) - m), min(H, int(max(v.y for v in P) * H) + m)
            if X1 - X0 < 8 or Y1 - Y0 < 8: continue
            if imv is None or at != ant or len(R0) > 1:
                s.render.use_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = X0 / W, X1 / W, Y0 / H, Y1 / H
                render(f + '.p.png', W, H, N, None, 0, 'Standard'); imv = Image.open(f + '.p.png').convert('RGB'); imv.load(); os.remove(f + '.p.png'); n += 1
            w, h = imv.size; X, Y = np.arange(w), np.arange(h); F = 12.
            ax = np.minimum(np.where(X0 > 0, (X + 1) / F, 1), np.where(X1 < W, (w - X) / F, 1)).clip(0, 1); ay = np.minimum(np.where(Y1 < H, (Y + 1) / F, 1), np.where(Y0 > 0, (h - Y) / F, 1)).clip(0, 1)
            base.paste(imv, (X0, H - Y1), Image.fromarray((np.outer(ay, ax) * 255).astype('uint8')))
        base.save(f + '.tmp.png'); os.replace(f + '.tmp.png', f); open(ok, 'w').close(); ant = at
    print(cena, 'retocada ·', n, 'pedaços de', nq, flush=True)


if __name__ == '__main__': main()
