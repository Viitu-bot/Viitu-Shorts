"""Põe números, nomes e letreiros nas opções do teste "E se você…". Uso: python3 cinema3d/esevoce_folhas.py <pasta com os png>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]; F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fontes', 'LilitaOne.ttf'); TINTA = '#1b1530'


def txt(d, xy, s, tam, cor='#ffffff', borda=None, anc='mm'): d.text(xy, s, font=ImageFont.truetype(F, tam), fill=cor, stroke_width=borda if borda is not None else max(6, tam // 11), stroke_fill=TINTA, anchor=anc)


def selo(d, x, y, s, cor='#e5383b', r=62): d.ellipse((x - r, y - r, x + r, y + r), fill=cor, outline=TINTA, width=9); txt(d, (x, y + 2), s, int(r * 1.35), borda=5)


im = Image.open(f'{D}/elenco.png').convert('RGB'); d = ImageDraw.Draw(im)
for i, (x, nome) in enumerate(((325, 'PÃOZINHO'), (960, 'CHUVISCO'), (1595, 'GARFINHO'))): txt(d, (x + 38, 1018), nome, 76); selo(d, x - 200, 1016, str(i + 1), r=48)
im.save(f'{D}/bonecos.jpg', quality=92)
for q, letra, linhas in (('chinelo', 'A', [('ELE NUNCA ERRA', 465, 985, 112, '#ffd23a')]), ('fusca', 'B', [('RÉ = -1 ANO', 1610, 985, 104, '#ffd23a')]), ('pastel', 'C', [('PAROU TUDO', 385, 1005, 108, '#ffd23a')])):
    im = Image.open(f'{D}/{q}.png').convert('RGB'); d = ImageDraw.Draw(im)
    for s, x, y, t, c in linhas: txt(d, (x, y), s, t, c)
    selo(d, 96, 96, letra); im.save(f'{D}/ideia_{letra}.jpg', quality=92)
