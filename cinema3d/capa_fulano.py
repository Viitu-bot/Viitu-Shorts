"""Capa dos vídeos do Fulano: desenho + 3 palavras grandes no alto. Uso: python3 capa_fulano.py <pastel|sombra> <desenho.png> <saida.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont
F = str(__import__('pathlib').Path(__file__).resolve().parent.parent / 'assets/fontes/Anton-Regular.ttf')
def linha(partes, tam, larg, incl=-3):
    """Linha em Anton com contorno grosso e sombra dura; partes = [(texto, cor)]."""
    k = larg / 1080; f = ImageFont.truetype(F, int(tam * k)); w = sum(f.getlength(t) for t, _ in partes); a = Image.new('RGBA', (int(w + 160 * k), int(tam * 1.7 * k)), (0, 0, 0, 0)); d = ImageDraw.Draw(a)
    for dx, dy, cor_, e in ((10, 14, '#1b1630', 26), (0, 0, '#1b1630', 26), (0, 0, None, 0)):
        x = 80 * k
        for t, c in partes: d.text((x + dx * k, 60 * k + dy * k), t, font=f, fill=cor_ or c, stroke_width=int(e * k), stroke_fill=cor_ or c); x += f.getlength(t)
    return a.rotate(-incl, expand=True, resample=Image.BICUBIC)
B, Y = '#ffffff', '#ffd23f'
TXT = {'pastel': (([('SÓ ', B), ('5', Y)], 300, 305), ([('MORDIDAS', B)], 232, 600)), 'sombra': (([('10 ', Y), ('SEGUNDOS', B)], 196, 285), ([('ANTES', B)], 262, 545))}
im = Image.open(sys.argv[2]).convert('RGBA'); L = im.width; k = L / 1080
for partes, tam, cy in TXT[sys.argv[1]]:
    a = linha(partes, tam, L); b = a.getbbox(); a = a.crop(b); im.alpha_composite(a, (int((L - a.width) / 2), int(cy * k - a.height / 2)))
im.convert('RGB').save(sys.argv[3], quality=95)
