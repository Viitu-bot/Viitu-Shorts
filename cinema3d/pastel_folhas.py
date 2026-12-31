"""Números e nomes na 2ª leva de personagens. Uso: python3 cinema3d/pastel_folhas.py <pasta com p_*.png> <pasta de saída>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fontes', 'LilitaOne.ttf'); TINTA = '#1b1530'
def txt(d, xy, s, tam, cor='#ffffff', borda=8, anc='mm'): d.text(xy, s, font=ImageFont.truetype(F, tam), fill=cor, stroke_width=borda, stroke_fill=TINTA, anchor=anc)
def selo(d, x, y, s, r): d.ellipse((x - r, y - r, x + r, y + r), fill='#e5383b', outline=TINTA, width=8); txt(d, (x, y + 2), s, int(r * 1.35), borda=5)
D, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); im = Image.open(f'{D}/p_elenco.png').convert('RGB'); d = ImageDraw.Draw(im)
for i, (x, nome) in enumerate(((320, 'TICO'), (960, 'NINA'), (1600, 'ZECA'))):
    w = d.textlength(nome, font=ImageFont.truetype(F, 74)); selo(d, x - w / 2 - 22, 1022, str(i + 1), 42); txt(d, (x + 38, 1024), nome, 74)
im.save(f'{O}/bonecos2.jpg', quality=92)
for i, q in enumerate(('tico', 'nina', 'capi')):
    im = Image.open(f'{D}/p_{q}.png').convert('RGB'); d = ImageDraw.Draw(im); selo(d, 92, 988, str(i + 1), 60); im.save(f'{O}/pastel_{i + 1}.jpg', quality=92)
