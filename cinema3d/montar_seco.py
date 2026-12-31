"""Montagem do traço seco (teste "E se", pastel): legenda branca, contador de mordidas, lembrança, voz, música que para junto com o tempo e efeitos.
python3 cinema3d/montar_seco.py <pasta_dos_desenhos> <saida.mp4> [--so-som | --previa] [--de=NN --ate=NN] [--som=pronto.wav]   (--previa: 540 de largura, repete o último desenho que existir)
Cenas e tempos: pastel_plano.py · voz e palavras: projetos/es001. O som final vai para <saida>_ar.wav e as camadas para projetos/es001/saida/stems."""
import json, subprocess, sys, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import butter, sosfilt, sosfiltfilt
RAIZ = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(Path(__file__).parent))
from pastel_plano import INI, DUR, COMECO, FIM
from seco_quadro import acaba
SR, FPS, DES, PROJ, B = 48000, 24, 12, RAIZ / 'projetos/es001', RAIZ / 'biblioteca_sfx'; DT = sum(DUR.values()); N = lambda c, t=0.0: COMECO[c] + t
# o tempo para e volta: (para, volta)
PAROU = [(0, N('02')), (N('03', .16), N('09', .46)), (N('16', .78), N('20')), (N('24', .42), N('27', .48)), (N('34', .66), N('37')), (N('48', 1.42), N('51', .62))]
ZOOM = {'01': (1, 1.05), '02': (1, 1.06), '04': (1, 1.08), '07': (1, 1.06), '11': (1, 1.06), '17': (1, 1.07), '21': (1, 1.08), '22': (1, 1.08), '25': (1, 1.05), '31': (1, 1.10), '32': (1, 1.05), '33': (1, 1.05), '35': (1, 1.10), '36': (1, 1.08), '37': (1, 1.05), '39': (1, 1.06), '43': (1, 1.08), '44': (1, 1.07), '45': (1, 1.10), '46': (1.02, 1.12), '47': (1, 1.06), '49': (1, 1.06), '50': (1, 1.06), '51': (1, 1.10), '53': (1, 1.05)}
TREMOR = [(N('03', .16), 9), (N('10', .25), 5), (N('20', .23), 10), (N('20', .47), 10), (N('23', .84), 12), (N('28', .80), 18), (N('51', 2.0), 7), (N('52', .42), 6)]
GASTA = [(5, N('11', 1.45)), (4, N('12', .90)), (3, N('16', .78)), (2, N('24', .42)), (1, N('34', .66)), (0, N('35', .10))]      # quantas restam, a partir de quando
SEM_CONTA = [(N('20'), N('22')), (N('28'), N('31')), (N('33'), N('34')), (N('37'), N('41')), (N('41', 1.0), 999)]

LEG = (.5, .685)      # meio da legenda (largura, altura): a letra termina acima de 1400 px, onde começa o nome do canal (reclamação #56, trava viitu.area_livre)
LUGAR = {'07': (.5, .215), '20': (.5, .110), '23': (.5, .225), '33': (.5, .100), '35': (.5, .250), '36': (.5, .250), '38': (.5, .630), '39': (.5, .600), '40': (.5, .115), '45': (.64, .685), '46': (.64, .685), '47': (.62, .685)}      # onde ela cobriria rosto, caixa ou a pontinha
DIREITA = .855      # daqui para a direita ficam os botões de curtir e comentar


# ---------- som ----------
T, F = '02_transicoes_sutis/', '03_foley_textura/'
NHAC, SW, WG, WR, W2, CLIQ, POP = F + 'gen_mordida_pao_duro.mp3', T + 'swish_pano.mp3', T + 'whoosh_grave.mp3', T + 'whoosh_rapido.mp3', T + 'woosh2.mp3', T + 'clique_seco.mp3', T + 'pop_macio.mp3'
LAPIS, PAPEL, MAD, BAQUE, SINOS, DING, GOTA, PASSO = F + 'lapis_escrevendo.mp3', F + 'papel_amassando.mp3', F + 'batida_seca_madeira.mp3', F + 'baque_capim.mp3', F + 'gen_tiny_golden_bells_ringing_magical_shimmer.mp3', F + 'gen_a_short_crisp_metallic_ding_like_tapping_a_glass_w.mp3', F + 'water_drop.mp3', F + 'gen_quick_footsteps_hopping_on_a_concrete_floor.mp3'
SONS = [('01', .44, SW, -16), ('02', .55, SW, -20), ('03', .16, NHAC, -11), ('05', .70, GOTA, -17), ('10', .25, F + 'gen_ovo_quebrando.mp3', -15), *[('11', 1.45 + .09 * i, POP, -19) for i in range(5)], ('12', .10, PAPEL, -17), ('12', .90, CLIQ, -14), ('13', 1.02, W2, -16), ('15', .06, SW, -17), ('15', .46, WR, -15),
        ('16', .02, LAPIS, -20), ('16', .78, NHAC, -12), ('19', .10, LAPIS, -17), ('20', .23, MAD, -11), ('20', .47, MAD, -11), ('21', .50, SW, -20), ('23', .84, BAQUE, -12), ('23', .88, WG, -17), ('24', .42, NHAC, -12), ('26', .42, SW, -18), ('26', .86, SW, -18), ('26', 1.30, SW, -18),
        ('28', .80, BAQUE, -10), ('28', .80, '01_gancho_impacto/impacto.mp3', -17), ('31', 1.02, W2, -17), ('32', .10, SW, -18), ('33', .15, DING, -18), *[('33', .35 + .39 * i, POP, -21) for i in range(4)], ('34', .02, F + 'gen_coffee_cups_and_glasses_clinking_on_a_small_cafe_table.mp3', -19), ('34', .66, NHAC, -12),
        ('37', .20, F + 'gen_caixa_papelao_chao.mp3', -17), ('38', .02, F + 'gen_porta_rangendo_abre.mp3', -21), ('40', .86, F + 'papel_remexendo.mp3', -20), ('41', .25, PAPEL, -22), ('42', .62, F + 'motor_caminhao.mp3', -18), *[('43', .30 + .5 * i, F + 'tick.mp3', -17) for i in range(4)], ('44', .12, SW, -18), ('45', .74, SINOS, -17), ('46', .0, WG, -18), ('46', .62, SW, -19),
        ('48', .34, NHAC, -15), ('48', 1.25, NHAC, -12), ('49', 1.80, MAD, -16), ('51', .02, LAPIS, -15), ('51', 1.50, SW, -19), ('51', 2.0, WR, -16), ('52', .42, BAQUE, -15), ('53', .02, DING, -19)]
AMB = [('05_ambiencia/feira.mp3', N('02'), N('03', .16), -31), ('05_ambiencia/feira.mp3', N('09', .46), N('16'), -33), (F + 'gen_meat_sizzling_in_a_frying_pan.mp3', N('11'), N('12', 1.6), -36), (F + 'gen_a_crowd_of_tourists_chattering_excitedly_outdoors.mp3', N('22'), N('24', .42), -30), (F + 'gen_a_crowd_of_tourists_chattering_excitedly_outdoors.mp3', N('27', .48), N('33'), -28), ('05_ambiencia/rua_cidade.mp3', N('37'), N('48', 1.42), -36), ('05_ambiencia/rua_cidade.mp3', N('51', .62), N('53'), -34)]      # o som do lugar some quando o tempo para


def ler(arq, filtro='anull', ini=0):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ini), '-i', str(arq), '-af', filtro + ',aresample=48000', '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2); assert len(x), arq; return x.astype(np.float64)


db = lambda v: 10 ** (v / 20)
def filtro(x, f, tipo, o=3): return sosfiltfilt(butter(o, f, tipo, fs=SR, output='sos'), x, axis=0)
def soma(y, x, t, g=1.0):
    a = round(t * SR); c = max(0, -a); a = max(0, a); n = min(len(y) - a, len(x) - c)
    if n > 0: y[a:a + n] += x[c:c + n] * g
def rampa(n, a, b): return np.clip(np.linspace(0, 1, n), 0, 1)[:, None] * (b - a) + a


def musica():
    """Duas músicas (alegre e emocional). Quando o tempo para, a fita freia e a música continua abafada, longe; quando volta, volta inteira."""
    n = round(DT * SR); J = RAIZ / 'assets/musica'; A = ler(J / 'itty_bitty_8bit_kevin_macleod.mp3', 'loudnorm=I=-16:LRA=7:TP=-2'); E = ler(J / 'jogo_antigo/emocional/arcadia_kevin_macleod.mp3', 'loudnorm=I=-16:LRA=7:TP=-2'); y = np.zeros((n, 2)); t = np.arange(n) / SR
    for M, a, b, off, g in ((A, 0, N('38', .3), 0, 1.0), (E, N('38', -.1), N('48', 1.42), 2.0, 1.0), (A, N('48', 1.42), DT, 0, 1.0)):
        i, j = round(a * SR), round(b * SR); m = np.arange(j - i) / SR + a; x = np.take(M, (np.arange(j - i) + round(off * SR)) % len(M), axis=0); mu = filtro(x, 700, 'low', 2) * 1.35; k = np.ones(j - i); s = np.zeros(j - i)
        for p, v in PAROU:
            d = np.clip((m - p) / .02, 0, 1) * np.clip((v - m) / .02, 0, 1); k *= (1 - d) * (np.clip((m - v) / .16, .25, 1) if p or v else 1) ** (m > v); s = np.maximum(s, np.clip((m - p - (.45 if p > 0 else 0)) / .35, 0, 1) * np.clip((v - m) / .05, 0, 1))
        o = x * k[:, None] + mu * s[:, None] * .52
        for p, v in PAROU:      # a fita freando
            if a < p < b:
                q = round((p - a) * SR); L = min(round(.42 * SR), len(o) - q); u = np.arange(L) / L; pos = q + np.cumsum((1 - u) ** 1.2); f0 = np.floor(pos).astype(int) % len(x); fr = x[f0] * ((1 - u) ** .6)[:, None]; o[q:q + L] += fr
        fe = np.clip((m - a) / (.6 if a and M is E else .02), 0, 1) * np.clip((b - m) / (.5 if M is A and b < DT else .06), 0, 1); y[i:j] += o * fe[:, None] * g
    return y


def som(saida):
    n = round(DT * SR); voz = np.zeros((n, 2)); soma(voz, ler(PROJ / 'voz.mp3', 'highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2,loudnorm=I=-15:TP=-1.5:LRA=7'), 0); ef = np.zeros((n, 2)); am = np.zeros((n, 2)); med = {}
    LONGO = ('lapis', 'amassando', 'clinking', 'rangendo', 'remexendo', 'motor', 'bells')
    dos = [(N(c, t), a, g) for c, t, a, g in SONS]; oc = [t for t, _, _ in dos] + [p for q in PAROU for p in q]; W = [SW, W2, WR, WG]
    dos += [(N(c), W[i % 4], -25) for i, c in enumerate(INI) if i and not any(abs(N(c) - q) < .26 for q in oc)]                          # troca de cena: sopro bem leve, se não houver outro som ali
    dos += [(p + .06, WG, -20) for p, _ in PAROU if p > 0] + [(v, WR, -20) for _, v in PAROU if v not in (N('20'), N('37'))]      # o tempo para: sopro grave junto com a fita freando; volta: sopro rápido
    for t, a, g in dos:
        if a not in med: x = ler(B / a)[:round(2.3 * SR)].copy(); m = np.abs(x).mean(1); r = np.sqrt((m[:len(m) // 480 * 480].reshape(-1, 480) ** 2).mean(1)); med[a] = (x, np.abs(x).max(), 0 if any(k in a for k in LONGO) else float(np.argmax(r[:110])) / 100)
        x, pk, au = med[a]; x = x.copy(); L = min(len(x), round(1.3 * SR)) if 'motor' not in a else len(x); x = x[:L]; f = min(L, round(.18 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]; soma(ef, x, t - au, db(g) / pk)
    for a, i, j, g in AMB: x = filtro(ler(B / a, 'loudnorm=I=-20:TP=-3'), 3200, 'low', 2); L = round((j - i) * SR); x = np.take(x, np.arange(L) % len(x), axis=0) * db(g + 20); f = round(.12 * SR); x[:f] *= rampa(f, 0, 1); x[-round(.03 * SR):] *= rampa(round(.03 * SR), 1, 0); soma(am, x, i)
    mu = musica(); ev = np.sqrt(sosfiltfilt(butter(1, 4, 'low', fs=SR, output='sos'), voz.mean(1) ** 2).clip(1e-9)); du = np.clip((20 * np.log10(ev) + 34) / 12, 0, 1); mu = mu * db(-4.5 * du)[:, None] * db(-5.2); ef = ef * db(-2.5 * du)[:, None]
    tot = voz + ef + am + mu; fi = round(.10 * SR); tot[-fi:] *= rampa(fi, 1, 0); st = PROJ / 'saida/stems'; st.mkdir(parents=True, exist_ok=True); w = str(Path(saida).with_suffix(''))
    def grava(x, arq): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '48000', '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', str(arq)], input=x.astype(np.float32).tobytes(), check=True)
    grava(voz, st / 'voz_m.wav'); grava(mu + am, st / 'leito_m.wav'); grava(ef, st / 'efeitos_m.wav'); grava(tot, w + '.wav')
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', w + '.wav', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; g = -14 - float(json.loads(m[m.rindex('{'):m.rindex('}') + 1])['input_i'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w + '.wav', '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:level=false:attack=3:release=60,aresample=48000', '-c:a', 'pcm_s16le', w + '_ar.wav'], check=True); print('som pronto, ganho', round(g, 1), 'dB ·', len(dos), 'efeitos'); return w + '_ar.wav'


# ---------- imagem ----------
def legendas(P):
    """1 a 3 palavras por vez: as curtas andam com a seguinte; quebra em pontuação."""
    out, i = [], 0
    while i < len(P):
        g = [P[i]]
        while i + 1 < len(P) and len(g) < 3 and (g[-1]['palavra'][-1] not in '.,!?…:"' or g[-1]['palavra'] == 'E,') and (len(' '.join(x['palavra'] for x in g)) <= 4 or len(P[i + 1]['palavra'].strip('.,"')) <= 2) and len(' '.join(x['palavra'] for x in g + [P[i + 1]])) <= 13: i += 1; g.append(P[i])
        out.append([' '.join(x['palavra'] for x in g).strip('.,…!?:"\' ').replace('"', '').replace("'", '').upper(), g[0]['inicio'], g[-1]['fim']]); i += 1
    for a, b in zip(out, out[1:]): a[2] = min(b[1], a[2] + .45)
    out[-1][2] += .35; return out


def cartao(txt, W, corpo=.104):
    f = ImageFont.truetype(str(Path(__file__).parent / 'fontes/Anton.ttf'), round(W * corpo)); d = ImageDraw.Draw(Image.new('L', (1, 1))); s = round(W * .0125)
    while d.textlength(txt, font=f) > W * .69: f = f.font_variant(size=f.size - 3)
    x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f, stroke_width=s); im = Image.new('RGBA', (x1 - x0 + 16, y1 - y0 + 22)); d = ImageDraw.Draw(im); o = (8 - x0, 6 - y0)
    d.text((o[0], o[1] + round(W * .006)), txt, font=f, fill='#14101f', stroke_width=s, stroke_fill='#14101f'); d.text(o, txt, font=f, fill='#ffffff', stroke_width=s, stroke_fill='#14101f'); return im


def pastelzinho(W, cheio=True, larg=.094):
    """Um pastel do contador (desenhado grande e reduzido)."""
    w, h = 300, 400; k = 26; im = Image.new('RGBA', (w + 2 * k, h + 2 * k)); d = ImageDraw.Draw(im); R_ = [k, k, k + w, k + h]
    if cheio:
        d.rounded_rectangle(R_, 46, fill='#14101f'); a = 24; d.rounded_rectangle([k + a, k + a, k + w - a, k + h - a], 30, fill='#f6b84a'); d.ellipse([k + 78, k + 100, k + w - 70, k + h - 96], fill='#ffcf72')
        for i in range(7): z = k + 58 + i * 48; d.line([(k + w - 58, z), (k + w - 28, z)], fill='#a85a18', width=10)
        for i in range(5): x = k + 60 + i * 44; d.line([(x, k + h - 56), (x, k + h - 28)], fill='#a85a18', width=10)
    else: d.rounded_rectangle(R_, 46, fill=(20, 16, 31, 120), outline=(255, 255, 255, 120), width=14)
    q = round(W * larg); return im.resize((q, round(q * im.height / im.width)), Image.LANCZOS).rotate(8, Image.BICUBIC, expand=True)


def main():
    pasta, saida = Path(sys.argv[1]), sys.argv[2]; pre = '--previa' in sys.argv; ate = next((a[6:] for a in sys.argv if a.startswith('--ate=')), '99'); de = next((a[5:] for a in sys.argv if a.startswith('--de=')), '00'); ar = str(Path(saida).with_name(next(a[6:] for a in sys.argv if a.startswith('--som=')))) if any(a.startswith('--som=') for a in sys.argv) else som(saida)
    if '--so-som' in sys.argv: return
    W, H = (540, 960) if pre else (1080, 1920); leg = [(cartao(t, W), a, b) for t, a, b in legendas(json.loads((PROJ / 'palavras.json').read_text()))]; IC = {e: [pastelzinho(W, c, .094 * e) for c in (False, True)] for e in (1.0, 1.25, 1.5)}
    k_ = 3; FUNDO = Image.new('RGBA', (round(W * .64) * k_, round(W * .165) * k_)); ImageDraw.Draw(FUNDO).rounded_rectangle([0, 0, FUNDO.width - 1, FUNDO.height - 1], FUNDO.height // 3, fill=(20, 16, 31, 232)); FUNDO = FUNDO.resize((FUNDO.width // k_, FUNDO.height // k_), Image.LANCZOS)
    num = [(cartao(f'{i + 1}', W, .16), N('44', .98 + .44 * i)) for i in range(4)]
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-ss', f'{COMECO[de] if de in COMECO else 0:.3f}', '-i', ar, '-c:v', 'libx264', '-crf', '23' if pre else '15', '-preset', 'veryfast' if pre else 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-t', str(DT), '-movflags', '+faststart', saida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); g = 0; ult = None
    for c in INI:
        if not de <= c <= ate: g += round(DUR[c] * DES) * (FPS // DES) if c < de else 0; continue
        nq = round(DUR[c] * DES); z0, z1 = ZOOM.get(c, (1, 1.035))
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
                cx, cy = .5 + dx, .44 + dy; hw = .5 / z; cx = min(1 - hw, max(hw, cx)); cy = min(1 - hw, max(hw, cy)); im = base.resize((W, H), Image.LANCZOS, box=((cx - hw) * w, (cy - hw) * h, (cx + hw) * w, (cy + hw) * h)); im = acaba(im, '', g // 2)
                if c == '46':      # lembrança: tom de foto antiga e moldura clara
                    a = np.asarray(im).astype(np.float32); l = a.mean(2, keepdims=True); a = a * .45 + l * np.float32([1.10, .98, .78]) * .55 + np.float32([14, 9, 0]); y, x = np.mgrid[0:H, 0:W]; b = np.clip(np.maximum(np.abs(x / W - .5) * 2 - .90, (np.abs(y / H - .5) * 2 - .943) * 1.78) / .06, 0, 1)[..., None]; a = a * (1 - b) + np.float32([255, 248, 232]) * b; im = Image.fromarray(np.clip(a, 0, 255).astype('uint8')); f = max(0, 1 - (t - N('46')) / .16); f and (im := Image.blend(im, Image.new('RGB', (W, H), '#fff8e8'), f * .8))
                if t >= GASTA[0][1] and not any(a <= t < b for a, b in SEM_CONTA):
                    r, ti = [(a, b) for a, b in GASTA if t >= b - 1e-6][-1]; e_ = t - ti; zero = c in ('40', '41')
                    im.paste(FUNDO, ((W - FUNDO.width) // 2, round(H * .135) - FUNDO.height // 2), FUNDO)
                    for i in range(5):
                        ch = i < r; e = 1.0
                        if r == 5: v = e_ - .09 * i; e = 1.0 if v > .2 else 1.25 if v >= 0 else 0
                        elif i == r and e_ < .30: ch = e_ < .12; e = 1.5 if e_ < .12 else 1.25 if e_ < .2 else 1.0      # a que acabou de ser gasta estoura
                        if not e: continue
                        ic = IC[e][ch]; sx = round(W * .012 * math.sin(t * 46)) if zero and N('41') <= t < N('41', .5) else 0; im.paste(ic, (round(W * (.5 + (i - 2) * .122)) - ic.width // 2 + sx, round(H * .135) - ic.height // 2), ic)
                if c == '44' and t >= num[0][1]:
                    for i, (nm, a) in enumerate(num):
                        if a <= t < (num[i + 1][1] if i < 3 else a + .5): im.paste(nm, ((W - nm.width) // 2, round(H * .145) - nm.height // 2), nm)
                for lg, a, b in leg:
                    if a - .03 <= t < b - .031:
                        v = (t - a + .03) / .13; e = 1.0 if v >= 1 else .78 + .38 * v if v < .7 else 1.046 - .153 * (v - .7); q_ = lg if abs(e - 1) < .004 else lg.resize((int(lg.width * e), int(lg.height * e)), Image.BICUBIC); lx, ly = LUGAR.get(c, LEG); im.paste(q_, (round(min(W * lx - q_.width / 2, W * DIREITA - q_.width)), round(H * ly) - q_.height // 2), q_)
                p.stdin.write(im.tobytes()); g += 1
    p.stdin.close(); raise SystemExit(p.wait())


if __name__ == '__main__': main()
