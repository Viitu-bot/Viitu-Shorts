"""Trecho-teste de movimento (dono 25/12): 3 planos, 12 imagens por segundo, como massinha de verdade.
python anim_teste.py <pasta> <plano A|B|C> [larg alt amostras] [quadros "0,5,9"]"""
import sys, time, os, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cena_teste import *
FPS = 12


def rampa(t, a, b, x, y):
    k = min(1, max(0, (t - a) / (b - a))) if b > a else float(t >= a); k = k * k * (3 - 2 * k); return x + (y - x) * k


def cai(t, a, dur=.42):
    """0→1 com passada do ponto e volta (peso)."""
    k = (t - a) / dur
    if k <= 0: return 0
    if k >= 1: return 1
    return 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2


def pisca(t, quando, normal, d=.09):
    for q in quando:
        x = abs(t - q) / d
        if x < 1: return normal + (1 - normal) * (1 - x * .6)
    return normal


def rapido():
    """Ajustes de velocidade medidos em 25/12: imagem quase igual, 11 s por quadro em 720×1280."""
    for m in bpy.data.materials:
        if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes: m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value = 0
    c = bpy.context.scene.cycles; c.use_fast_gi = True; c.fast_gi_method = 'REPLACE'; c.ao_bounces_render = 1
    bpy.context.scene.world.light_settings.distance = 1.2


def plano_A():
    """0,0–3,7 s · Se você dá uma casinha pro seu cachorro, ele já tem onde dormir."""
    base(); cobogo(-.62, 1.47, 1.62, 3, 2); nuvem(-.6, 3.6, 3.55, 1.1); nuvem(.95, 4.2, 3.25, .8); varal(-1.7, 1.7, 1.02, 2.12)
    cs = casinha((.60, .72, .02), -14, 'CARAMELO', FONTE, olhos=True); tapete((-.20, -.46, .02), 8)
    car = caramelo((-.17, -.40, .05), vira=14, mira=(.75, .12), cabeca=(4, 0, 18), palp=(.52, .40), sobr=(0, 10), boca='triste')
    v = vo((-.70, .66, .02), vira=22, mira=(.55, -.45), cabeca=(6, 0, 6), boca='torta')
    lata((1.12, .12, .02), 'espada', '#4FB0E5')
    cam = camera((0, -7.4, 2.35), (0, .3, 1.12), 72, (-.2, -.5, .7), 1.5)
    roupa = [o for o in bpy.data.objects if o.name.split('.')[0] in ('calcola', 'camisa', 'meia1')]
    oz = [o for o in bpy.data.objects if o.name.startswith('oz')]
    for o in oz: o['z0'] = o.scale[2]

    def pose(t):
        cam.data.lens = rampa(t, 0, 3.7, 70, 80)
        k = cai(t, .0, .55); cs.scale = (1 + .06 * (1 - k), 1 + .06 * (1 - k), .82 + .18 * k); cs.location.z = .02  # assenta no chão com peso
        yaw = rampa(t, 2.55, 2.95, 18, -12)
        car['cabeca'].rotation_euler = (R(4 + 2 * math.sin(t * 2.2)), R(rampa(t, 2.6, 3.0, 0, -6)), R(yaw + rampa(t, .1, .4, -26, 0)))
        mx = rampa(t, .05, .25, -.2, .85) if t < 1 else rampa(t, 2.35, 2.5, .85, -.05); mz = rampa(t, 2.35, 2.5, .15, 0)
        for e in car['olhos']: mirar(e, mx, mz)
        for i, p in enumerate(car['palp']): piscar(p, pisca(t, (.12, 1.55, 2.42), rampa(t, 2.95, 3.2, rampa(t, .3, .7, .1, (.42, .30)[i]), .55)))
        car['orelhas'][0].rotation_euler[1] = R(-14 + 12 * math.sin(t * 20) * (rampa(t, 1.5, 1.55, 0, 1) - rampa(t, 1.8, 1.9, 0, 1)))
        car['rabo'].rotation_euler = (0, 0, R(12 * math.sin(t * 6) * (1 - rampa(t, 1.0, 1.6, 0, .85))))
        v['cabeca'].rotation_euler = (R(6 - rampa(t, .9, 1.2, 0, 4)), 0, R(6 + 10 * math.sin(t * 8) * rampa(t, 2.9, 3.1, 0, 1)))
        for e in v['olhos']: mirar(e, rampa(t, .9, 1.05, .9, .5), rampa(t, .9, 1.05, .0, -.5))
        for p in v['palp']: piscar(p, pisca(t, (.95, 2.7), .42))
        for i, o in enumerate(roupa): o.rotation_euler = (R(5 * math.sin(t * 2.6 + i)), 0, 0)
        for o in oz: o.scale[2] = o['z0'] * (0.01 if t < 1.35 else .12 if abs(t - 2.1) < .08 or abs(t - 3.3) < .05 else 1)
    return pose, 3.7


def plano_B():
    """3,7–5,5 s · Só que ele nem chega perto."""
    base(); varal(-1.7, 1.7, 1.02, 2.12); tapete((-.05, -.42, .02), 8); casinha((.72, .95, .02), -14, 'CARAMELO', FONTE)
    car = caramelo((-.05, -.36, .05), vira=6, mira=(-.05, 0), cabeca=(0, 0, 0), palp=(.4, .4), boca='reta')
    cam = camera((-.25, -3.4, 1.25), (0, -.4, .80), 84, (0, -.65, .85), 2.2)

    def pose(t):
        cam.data.lens = rampa(t, 0, 1.8, 84, 96)
        nao = 13 * math.sin((t - .35) * 11) * (rampa(t, .35, .4, 0, 1) - rampa(t, 1.0, 1.1, 0, 1))  # "nem" = balança a cabeça
        car['cabeca'].rotation_euler = (R(rampa(t, 0, .25, 6, -2)), R(rampa(t, 1.05, 1.3, 0, 12)), R(-4 + nao))
        for e in car['olhos']: mirar(e, rampa(t, 1.2, 1.3, -.05, .75), rampa(t, 1.2, 1.3, .0, .1))
        for i, p in enumerate(car['palp']): piscar(p, pisca(t, (.3, 1.22), rampa(t, 1.2, 1.35, .22, (.56, .32)[i])))
        for i, s in enumerate(car['sobr']): s.location[2] = rampa(t, 1.2, 1.35, .008, (-.014, .022)[i])
        for n, b in car['bocas'].items(): b.hide_render = n != ('reta' if t < 1.2 else 'triste')
        car['orelhas'][0].rotation_euler[1] = R(-14 - nao * .9); car['orelhas'][1].rotation_euler[1] = R(-nao * .9)
    return pose, 1.8


def forno(g, loc=(0, -.12, .35)):
    d = bpy.data.lights.new('forno', 'POINT'); d.color = (1, .25, .04); d.shadow_soft_size = .12
    o = bpy.data.objects.new('forno', d); bpy.context.scene.collection.objects.link(o); o.parent = g; o.location = loc
    return d


def plano_C():
    """5,5–7,6 s · Aí você põe a mão lá dentro..."""
    base(); g = casinha((.10, .55, .02), -10, 'CARAMELO', FONTE); d = forno(g, (0, -.05, .35)); lata((-.98, .45, .02), 'mj', '#F2668B')
    m = braco_vo((.55, -1.6, .55), (0, 0, 14)); fum = [fumaca((0, 0, 0)) for _ in range(2)]
    cam = camera((-.25, -4.6, 1.55), (.12, .1, .60), 88, (.05, .05, .42), 2.4)

    def pose(t):
        cam.location.z = rampa(t, 0, 2.1, 1.6, 1.35); olhar(cam, (.12, .1, .60))
        ent = rampa(t, .15, .95, 0, 1); sai = rampa(t, 1.42, 1.62, 0, 1)
        y = -1.75 + 1.72 * ent - 1.05 * sai; treme = .02 * math.sin(t * 60) * (rampa(t, 1.3, 1.35, 0, 1))
        m.location = (.34 - .20 * ent + .22 * sai + treme, y, .30 + .05 * math.sin(t * 5) + .34 * sai); m.rotation_euler = (R(-4 + 22 * sai), R(18 * math.sin(t * 34) * sai), R(8))
        d.energy = rampa(t, .7, 1.4, 6, 44) + 5 * math.sin(t * 17)
        for i, f in enumerate(fum):
            u = (max(0, t - 1.15) * .8 + i * .5) % 1; f.location = (-.02 + i * .1, -.02 - u * .15, .62 + u * .5); f.scale = (max(.001, math.sin(u * math.pi)) * 1.15 * (t > 1.15),) * 3
        s_ = 1 + .03 * math.sin(t * 40) * rampa(t, 1.3, 1.4, 0, 1); g.scale = (s_, 1, 2 - s_)
    return pose, 2.1


def plano_D():
    """7,6–9,6 s · ...e parece um forno."""
    base(); lata((-1.0, .85, .02), 'mj', '#F2668B')
    g = casinha((.24, .30, .02), -38, 'CARAMELO', FONTE); d = forno(g)
    ovos = [ovo(g, (.30, -.24, 1.02), (0, 36, 10), 1.3), ovo(g, (.34, .17, 1.0), (0, 36, 60), 1.15)]; zs = (1.02, 1.0)
    fum = [fumaca((x, y, z)) for x, y, z in ((.42, -.10, 1.15), (.74, .10, 1.1))]
    car = caramelo((-.50, -.62, .02), vira=34, mira=(.6, .3), cabeca=(-6, 0, 10), palp=(.1, .1), boca='feliz'); li = lingua(car['cabeca'])
    gt = [gota(car['cabeca'], (-.17, -.10, .12)), gota(car['cabeca'], (.17, -.13, .13), .018)]
    le, L = letreiro('FORNINHO', (0, -.55, 1.80), .27, FONTE, (82, 0, 0))
    cam = camera((-.1, -6.2, 3.0), (0, 0, .96), 72, (0, -.3, .9), 2.2)

    def pose(t):
        cam.location.x = rampa(t, 0, 2.0, -.35, .15); olhar(cam, (0, 0, .96))
        d.energy = 26 + 5 * math.sin(t * 13) + 3 * math.sin(t * 29)
        for i, o in enumerate(ovos):
            k = cai(t, -.05 + i * .2, .36); o.scale = ((1.3, 1.15)[i] * max(.001, k) * (1 + .03 * math.sin(t * 30 + i)),) * 3; o.location.z = zs[i] + (1 - min(1, k)) * .5
        for i, f in enumerate(fum):
            u = (t * .8 + i * .5) % 1; f.location.z = 1.15 + u * .5; f.scale = (max(.001, math.sin(u * math.pi)) * 1.25,) * 3; f.rotation_euler[1] = R(12 * math.sin(t * 4 + i * 2))
        for i, o in enumerate(L):
            k = cai(t, .72 + i * .055, .36); o.location.z = (1 - k) * .9; o.scale = (max(.001, min(1, k * 1.6)),) * 3; o.hide_render = k <= 0
        car['cabeca'].rotation_euler = (R(-6 + 3 * math.sin(t * 16)), 0, R(10 + rampa(t, 1.25, 1.5, 0, -46)))
        for e in car['olhos']: mirar(e, rampa(t, 1.15, 1.25, .6, -.05), rampa(t, 1.15, 1.25, .4, 0))
        for p in car['palp']: piscar(p, pisca(t, (1.2,), rampa(t, 1.45, 1.6, .08, .5)))
        li.rotation_euler = (R(4 * math.sin(t * 16)), 0, 0)
        for i, o in enumerate(gt): u = (t * 1.1 + i * .5) % 1; o.location = (0, 0, -.16 * u); o.scale = (min(1, u * 4) if u < .9 else .001,) * 3
    return pose, 2.0


if __name__ == '__main__':
    pasta, pl = sys.argv[1], sys.argv[2]; W, H, N = (int(x) for x in (sys.argv[3:6] or (720, 1280, 6)))
    os.makedirs(pasta, exist_ok=True); pose, dur = globals()['plano_' + pl](); rapido()
    qs = [int(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else range(round(dur * FPS))
    s = bpy.context.scene
    for q in qs:
        f = f'{pasta}/{pl}_{q:03d}.png'
        if os.path.exists(f) and len(sys.argv) <= 6: continue
        pose(q / FPS); acertar_brilhos()
        for o in bpy.data.objects:
            if o.name.startswith('fumaca'):
                for c in o.children: c.hide_render = o.scale[0] < .25
        t = time.time(); s.cycles.use_adaptive_sampling = False; s.cycles.seed = q
        render(f, W, H, N, None, 0, 'Standard'); print(pl, q, round(time.time() - t, 1), flush=True)
