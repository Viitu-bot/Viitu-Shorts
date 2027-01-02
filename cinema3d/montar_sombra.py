"""Montagem do 2º vídeo do Fulano (a sombra): mesma mesa de som e legenda do pastel (montar_seco.py), com contador que SOBE de 0 a 10 e vai ao 11.
python3 cinema3d/montar_sombra.py <pasta_dos_desenhos> <saida.mp4> [--so-som | --previa] [--de=NN --ate=NN] [--som=pronto.wav]"""
import json, math, re, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
import montar_seco as M
from sombra_plano import INI, DUR, COMECO, FIM
from seco_quadro import acaba
RAIZ = M.RAIZ; PROJ = RAIZ / 'projetos/es003'; FPS, DES, SR = 24, 12, 48000; DT = sum(DUR.values()); N = lambda c, t=0.0: COMECO[c] + t
T, F, G = '02_transicoes_sutis/', '03_foley_textura/', '01_gancho_impacto/'
ZOOM = {a: (float(b), float(c)) for a, b, c in re.findall(r"@cena\('(\d\d)', \(([\d.]+), ([\d.]+)\)\)", (Path(__file__).parent / 'sombra_cenas.py').read_text())}
PAROU = [(33.38, 34.22), (61.70, 76.48), (83.78, 84.72)]      # a fita freia: "Vivo.", a contagem do pênalti, "Devia."
TREMOR = [(N('01', .42), 13), (N('08', 1.02), 7), (N('12'), 11), (N('15', 1.22), 8), (N('19', .56), 10), (N('24', .40), 7), (N('26', .98), 9), (N('35', .87), 6), (N('39', .34), 7), (N('40', .50), 12), (N('41', .16), 18), (N('49', .37), 10), (N('54', .2), 5), (N('59'), 12)]

SW, WG, WR, W2, CLIQ, POP, DING, MAD, BAQUE, TICK = M.SW, M.WG, M.WR, M.W2, M.CLIQ, M.POP, M.DING, M.MAD, M.BAQUE, F + 'tick.mp3'
IMP, SPRAY, PASSO, CLANG = G + 'impacto.mp3', F + 'gen_borrifador.mp3', M.PASSO, F + 'gen_a_single_loud_heavy_iron_clang.mp3'
SONS = [('01', .06, SW, -17), ('01', .42, BAQUE, -9), ('01', .42, IMP, -17), ('01', 1.58, BAQUE, -21), ('03', .64, SW, -21), ('03', 1.54, BAQUE, -19), ('07', 1.16, SPRAY, -14), ('07', 1.16, WR, -18), ('08', 1.02, SPRAY, -12), ('08', 1.02, WR, -16), ('09', .76, WR, -15), ('10', .05, PASSO, -18), ('12', .0, MAD, -11), ('12', .0, IMP, -16), ('13', .02, SW, -16),
        ('14', .24, SW, -20), ('14', 1.02, SW, -20), ('14', 1.56, DING, -17), *[('15', a, CLIQ, -15) for a in (.10, .34, .56, .78, .98)], ('15', 1.22, MAD, -14), ('16', .06, M.SINOS, -19), ('17', .16, WR, -18), ('17', .36, F + 'gen_moedas_espalhando.mp3', -14), ('17', .36, MAD, -15), ('18', .12, M.GOTA, -18), ('18', .50, M.GOTA, -20), ('19', .56, F + 'gen_ovo_quebrando.mp3', -12), ('19', .56, BAQUE, -15), ('21', 1.50, F + 'galinha_cacarejo_curto.mp3', -17),
        ('23', .30, CLIQ, -17), ('24', .40, CLIQ, -10), ('24', .44, DING, -15), ('26', .62, WR, -19), ('26', .98, BAQUE, -12), ('26', .98, F + 'peca_solta.mp3', -17), ('27', .64, F + 'gen_a_single_short_tap_of_a_tiny_jingle_bell_very_shor.mp3', -17), ('28', .46, SW, -18), ('28', .94, M.GOTA, -18), ('30', .06, M.LAPIS, -19), ('33', .92, F + 'gen_a_police_whistle_blowing_two_sharp_blasts.mp3', -21), ('34', .44, SW, -19),
        ('35', .65, BAQUE, -12), ('35', .87, CLANG, -18), ('36', .38, SW, -19), ('37', .24, BAQUE, -19), ('39', .34, BAQUE, -12), ('40', .50, BAQUE, -8), ('40', .52, WG, -17), ('41', .16, CLANG, -11), ('41', .16, IMP, -16), ('42', .24, SW, -18), ('44', .02, WG, -20), *[(c, .05, TICK, -12) for c in ('44', '45', '46')], *[(c, .05, F + 'coracao_batida.mp3', -19) for c in ('45', '46')], ('47', .82, SW, -18), ('48', .19, DING, -14),
        ('49', .37, BAQUE, -10), ('49', .44, F + 'gen_galinha_assustada.mp3', -14), ('49', .44, F + 'gen_galinha_asas.mp3', -19), ('50', 1.02, F + 'batida_na_rede.mp3', -14), ('52', .92, F + 'galinha_cacarejo_curto.mp3', -18), ('53', .0, M.SINOS, -20), ('54', .24, BAQUE, -18), ('56', 1.10, F + 'gen_a_single_short_bright_notification_ding_quick_deca.mp3', -15), ('58', .32, WR, -14), ('58', .40, PASSO, -18), ('59', .0, MAD, -11), ('59', .0, IMP, -15), ('59', 1.28, PASSO, -17), ('59', 1.28, WR, -17)]
GENTE = F + 'gen_a_crowd_of_tourists_chattering_excitedly_outdoors.mp3'
AMB = [('05_ambiencia/feira.mp3', N('15'), N('20'), -34), (GENTE, N('32'), N('41', .16), -31), (GENTE, N('53'), N('57'), -28)]

# ---------- o contador ----------
_c = [(.42 + i, i) for i in range(9)] + [(N('07'), None), (N('07', 1.16), 0)] + [(11.47 + .1033 * i, i + 1) for i in range(10)] + [(N('08', 1.75), None)]
_c += [(N('09', .74) + .393 * i, i) for i in range(11)] + [(N('12', .42), None)]
_c += [(N('40', .50), 0)] + [(61.68 + .461 * i, i + 1) for i in range(7)] + [(64.91, 8), (65.68, 9), (66.44, 10), (69.11, 11), (N('50'), None)]
CONTA = _c
SONS += [('08', .05 + .1033 * i, TICK, -19) for i in range(9)] + [(next(c for c in reversed(INI) if COMECO[c] <= t), t - COMECO[next(c for c in reversed(INI) if COMECO[c] <= t)], TICK, -21) for t, n in CONTA if n and N('09') < t < N('12')]
LEG = (.5, .685); DIREITA = .855
LUGAR = {'01': (.62, .27), '02': (.5, .60), '03': (.5, .30), '06': (.5, .42), '11': (.5, .60), '15': (.5, .19), '21': (.5, .62), '22': (.5, .22), '23': (.5, .165), '24': (.5, .165), '25': (.36, .19), '26': (.62, .24), '27': (.5, .165), '33': (.5, .625), '35': (.60, .335), '49': (.5, .70), '58': (.62, .345)}      # a legenda sai de cima do que a frase está mostrando


def musica():
    """Uma música só (polca de jogo antigo). Na contagem do pênalti a fita freia e ela fica abafada, longe; volta inteira quando o bairro invade."""
    n = round(DT * SR); X = M.ler(RAIZ / 'assets/musica/jogo_antigo/animado_humor/polka_pixel_kevin_macleod.mp3', 'loudnorm=I=-16:LRA=7:TP=-2'); m = np.arange(n) / SR; x = np.take(X, np.arange(n) % len(X), axis=0); mu = M.filtro(x, 620, 'low', 2) * 1.3; k = np.ones(n); s = np.zeros(n)
    for p, v in PAROU:
        d = np.clip((m - p) / .02, 0, 1) * np.clip((v - m) / .02, 0, 1); k *= (1 - d) * np.clip((m - v) / .16, .25, 1) ** (m > v); s = np.maximum(s, np.clip((m - p - .9) / .6, 0, 1) * np.clip((v - m) / .05, 0, 1))
    o = x * k[:, None] + mu * s[:, None] * .55
    for p, v in PAROU:
        q = round(p * SR); L = min(round(.42 * SR), n - q); u = np.arange(L) / L; f0 = np.floor(q + np.cumsum((1 - u) ** 1.2)).astype(int) % n; o[q:q + L] += x[f0] * ((1 - u) ** .6)[:, None]
    return o * np.clip(m / .02, 0, 1)[:, None]


def selo(n, W, e=1.0, cor='#ffffff'):
    """Selo redondo do contador: número no meio, anel que enche até o 10. No 11, o selo inteiro muda de cor."""
    k = 3; d_ = round(W * .175 * e) * k; im = Image.new('RGBA', (d_, d_)); d = ImageDraw.Draw(im); onze = n > 10; d.ellipse([0, 0, d_ - 1, d_ - 1], fill='#14101f'); a = d_ * .055; d.ellipse([a, a, d_ - a, d_ - a], fill='#e5383b' if onze else '#3a3350'); w = round(d_ * .085)
    if not onze and n: d.arc([a, a, d_ - a, d_ - a], -90, -90 + 36 * n, fill='#ffd23f', width=w)
    if not onze: d.ellipse([a + w, a + w, d_ - a - w, d_ - a - w], fill='#211a33')
    f = ImageFont.truetype(str(Path(__file__).parent / 'fontes/Anton.ttf'), round(d_ * (.50 if n < 10 else .44))); d.text((d_ / 2, d_ / 2 + d_ * .005), str(n), font=f, fill='#ffd23f' if n == 10 else '#ffffff', anchor='mm'); return im.resize((d_ // k, d_ // k), Image.LANCZOS)


def main():
    M.PROJ, M.INI, M.DUR, M.COMECO, M.DT, M.N, M.SONS, M.AMB, M.PAROU, M.musica = PROJ, INI, DUR, COMECO, DT, N, SONS, AMB, PAROU, musica
    pasta, saida = Path(sys.argv[1]), sys.argv[2]; op = lambda k, p=None: next((a[len(k):] for a in sys.argv if a.startswith(k)), p); pre = '--previa' in sys.argv; de, ate = op('--de=', '00'), op('--ate=', '99'); ar = str(Path(saida).with_name(op('--som='))) if op('--som=') else M.som(saida)
    if '--so-som' in sys.argv: return
    W, H = (540, 960) if pre else (1080, 1920); leg = [(M.cartao(t, W), a, b) for t, a, b in M.legendas(json.loads((PROJ / 'palavras.json').read_text()))]; SEL = {}
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-ss', f'{COMECO[de] if de in COMECO else 0:.3f}', '-i', ar, '-c:v', 'libx264', '-crf', '23' if pre else '15', '-preset', 'veryfast' if pre else 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-t', str(DT), '-movflags', '+faststart', saida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); g = 0; ult = None
    for c in INI:
        nq = round(DUR[c] * DES)
        if not de <= c <= ate: g += nq * (FPS // DES) if c < de else 0; continue
        z0, z1 = ZOOM.get(c, (1, 1.035))
        for q in range(nq):
            arq = pasta / f'{c}_{q:03d}.png'
            if arq.exists(): ult = Image.open(arq).convert('RGB')
            elif not pre: raise SystemExit(f'falta {arq}')
            base = ult or Image.new('RGB', (W, H)); w, h = base.size
            for k in range(FPS // DES):
                t = g / FPS; u = (q + k / 2) / max(1, nq - .5); z = z0 + (z1 - z0) * u; dx = dy = 0
                for a, px in TREMOR:
                    v = g - round(a * FPS)
                    if 0 <= v < 8: r = px * (1 - v / 8) * (1 if v // 2 % 2 == 0 else -1) / 1080; dx += r * .5; dy += r; z = max(z, 1 + 2.4 * px / 1080)
                cx, cy = .5 + dx, .44 + dy; hw = .5 / z; cx = min(1 - hw, max(hw, cx)); cy = min(1 - hw, max(hw, cy)); im = acaba(base.resize((W, H), Image.LANCZOS, box=((cx - hw) * w, (cy - hw) * h, (cx + hw) * w, (cy + hw) * h)), '', g // 2)
                at = [(a, n) for a, n in CONTA if t >= a - 1e-6]
                if at and at[-1][1] is not None:
                    a, n = at[-1]; v = t - a; e = (1.5 if n == 11 else 1.28 if n in (0, 10) else 1.14) if v < .05 else (1.22 if n == 11 else 1.12 if n in (0, 10) else 1.05) if v < .10 else 1.12 if n == 11 else 1.0; s_ = SEL.setdefault((n, e), selo(n, W, e)); im.paste(s_, ((W - s_.width) // 2, round(H * .135) - s_.height // 2), s_)
                for lg, a, b in leg:
                    if a - .03 <= t < b - .031:
                        v = (t - a + .03) / .13; e = 1.0 if v >= 1 else .78 + .38 * v if v < .7 else 1.046 - .153 * (v - .7); q_ = lg if abs(e - 1) < .004 else lg.resize((int(lg.width * e), int(lg.height * e)), Image.BICUBIC); lx, ly = LUGAR.get(c, LEG); im.paste(q_, (round(min(W * lx - q_.width / 2, W * DIREITA - q_.width)), round(H * ly) - q_.height // 2), q_)
                p.stdin.write(im.tobytes()); g += 1
    p.stdin.close(); raise SystemExit(p.wait())


if __name__ == '__main__': main()
