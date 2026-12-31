"""Prancha da comparação: corpo, só a sombra e tamanho de celular. Uso: python3 cinema3d/heroi_folha.py <pasta com h_*.png> <pasta de saída>"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fontes', 'LilitaOne.ttf'); D, O = sys.argv[1:3]; T = '#1b1530'
f = lambda t: ImageFont.truetype(F, t)
W, H = 1440, 1500; im = Image.new('RGB', (W, H), '#8fd8f7'); d = ImageDraw.Draw(im); d.rectangle((0, 830, W, 1185), fill='#ffffff'); d.rectangle((0, 1185, W, H), fill='#20222b')
for i, (q, nome) in enumerate((('antes', 'COMO ESTAVA'), ('gente', '1 · GENTE'), ('neutro', '2 · NEUTRO'))):
    X = i * 480; a = Image.open(f'{D}/h_{q}.png').convert('RGB'); w = a.width / 1920
    c = a.crop((int(560 * w), 0, int(1360 * w), int(1080 * w))); c = c.resize((526, 710)); im.paste(c.crop((23, 0, 503, 710)), (X, 95)); d.text((X + 240, 50), nome, font=f(50), fill='#fff', stroke_width=7, stroke_fill=T, anchor='mm')
    s = np.asarray(Image.open(f'{D}/h_s_{q}.png').convert('RGB')).astype(int); fundo = s[5, 5]; m = (np.abs(s - fundo).sum(2) > 40); m &= np.roll(m, 2, 0) & np.roll(m, 2, 1) & np.roll(m, -2, 1); L = np.where(m.sum(0) > 3)[0]; A = np.where(m.sum(1) > 3)[0]; x, y = L, A; m = m[y.min():y.max() + 1, x.min():x.max() + 1]
    b = Image.fromarray(np.where(m, 27, 255).astype('uint8')); h = 290; b = b.resize((int(b.width * h / b.height), h), Image.LANCZOS); im.paste(b.convert('RGB'), (X + 240 - b.width // 2, 880))
    cs = Image.open(f'{D}/h_c_{q}.png').convert('RGB') if os.path.exists(f'{D}/h_c_{q}.png') else None
    if cs: cs = cs.resize((330, 186), Image.LANCZOS); im.paste(cs, (X + 75, 1270))
d.text((W // 2, 852), 'SÓ A SOMBRA: DÁ PARA SABER QUEM É?', font=f(30), fill=T, anchor='mm'); d.text((W // 2, 1225), 'DO TAMANHO QUE APARECE NO CELULAR', font=f(30), fill='#fff', anchor='mm')
im.save(f'{O}/heroi_comparacao.jpg', quality=92)
for q, n in (('gente', 1), ('neutro', 2)): Image.open(f'{D}/h_c_{q}.png').convert('RGB').save(f'{O}/heroi_pastel_{n}.jpg', quality=92)
