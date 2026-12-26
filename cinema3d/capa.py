"""Capa do canal da vó: um quadro do filme + frase curta em letra de massinha.
python3 cinema3d/capa.py <quadro.png> <saida.jpg> "LINHA 1|LINHA 2" [zoom] [cx] [cy] [y_texto]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
R = Path(__file__).resolve().parent.parent; W, H = 1080, 1920
FT = next(R.glob('**/LilitaOne*.ttf'))
q, sai, txt = sys.argv[1:4]; z, cx, cy, yt = [float(v) for v in (sys.argv[4:8] + [1, .5, .5, .10][len(sys.argv) - 4:])]
im = Image.open(q).convert('RGB'); w, h = im.size; hw = .5 / z; cx = min(1 - hw, max(hw, cx)); cy = min(1 - hw, max(hw, cy))
im = im.resize((W, H), Image.LANCZOS, box=((cx - hw) * w, (cy - hw) * h, (cx + hw) * w, (cy + hw) * h)); im = ImageEnhance.Color(im).enhance(1.08).filter(ImageFilter.UnsharpMask(2, 60, 2))
L = txt.split('|'); y = yt * H; cores = ['#FFFFFF', '#FFD23F']
for i, l in enumerate(L):
    t = 300
    while ImageFont.truetype(str(FT), t).getlength(l) > W * .88: t -= 4
    f = ImageFont.truetype(str(FT), t); x = (W - f.getlength(l)) / 2; s = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(s)
    d.text((x, y + 12), l, font=f, fill=(60, 25, 15, 150), stroke_width=22, stroke_fill=(60, 25, 15, 150)); s = s.filter(ImageFilter.GaussianBlur(10)); d = ImageDraw.Draw(s)
    d.text((x, y), l, font=f, fill=cores[i % 2], stroke_width=16, stroke_fill='#4A2215'); im.paste(s, (0, 0), s); y += t * 1.04
im.save(sai, quality=93); print(sai, im.size)
