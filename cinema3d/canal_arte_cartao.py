"""Um cartão por nome, para escolher no celular: número e nome, a capa inteira, e como fica no app. python3 cinema3d/canal_arte_cartao.py <pasta com as artes>"""
import sys
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]; F = '/home/user/Viitu-Shorts/assets/fontes/Anton-Regular.ttf'
T = {1: ('fulano', 'FULANO', '#e5483d'), 2: ('justo_hoje', 'JUSTO HOJE', '#f2b01e'), 3: ('depois_beto', 'DEPOIS, BETO', '#1f8a80')}
if sys.argv[2:]: T = {i: (a.lower(), a.upper(), c) for i, (a, c) in enumerate(zip(sys.argv[2:], ('#e5483d', '#f2b01e', '#1f8a80')), 1)}
for q, (n, t, c) in T.items():
    k = Image.new('RGB', (1080, 1480), '#0f0f0f'); d = ImageDraw.Draw(k); d.rectangle((0, 0, 1080, 170), fill=c); f = ImageFont.truetype(F, 104); d.text((40, 85), f'{q}', font=f, fill='#1f1b33', anchor='lm'); d.text((130, 85), t, font=f, fill='white', stroke_width=7, stroke_fill='#1f1b33', anchor='lm')
    k.paste(Image.open(f'{D}/{n}_capa.png').resize((1020, 574), Image.LANCZOS), (30, 200)); k.paste(Image.open(f'{D}/{n}_celular.png'), (0, 860)); d.text((32, 808), 'COMO APARECE NO CELULAR', font=ImageFont.truetype(F, 40), fill='#bbbbbb'); k.save(f'{D}/{n}_cartao.jpg', quality=92)
