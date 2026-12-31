"""Acabamento do quadro do traço seco: grão de papel bem leve e legenda. Uso: python3 cinema3d/seco_quadro.py <entrada.png> <saida.jpg> ["LEGENDA"]"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fontes', 'Anton.ttf')


def acaba(im, texto='', semente=1):
    a = np.asarray(im.convert('RGB')).astype(np.float32); H, W = a.shape[:2]; g = np.random.default_rng(semente).normal(0, 1, (H // 2, W // 2)).astype(np.float32); g = np.asarray(Image.fromarray(g).resize((W, H), Image.BILINEAR)); y, x = np.mgrid[0:H, 0:W]
    v = 1 - .10 * np.clip(((x / W - .5) ** 2 + (y / H - .5) ** 2) * 2 - .25, 0, 1); im = Image.fromarray(np.clip(a * v[..., None] * np.float32([1.015, 1.0, .975]) + g[..., None] * 1.6, 0, 255).astype('uint8'))
    if texto: d = ImageDraw.Draw(im); d.text((W / 2, H * .725), texto, font=ImageFont.truetype(F, round(W * .098)), fill='#ffffff', stroke_width=round(W * .012), stroke_fill='#14101f', anchor='mm')
    return im


if __name__ == '__main__': acaba(Image.open(sys.argv[1]), sys.argv[3] if len(sys.argv) > 3 else '').save(sys.argv[2], quality=93)
