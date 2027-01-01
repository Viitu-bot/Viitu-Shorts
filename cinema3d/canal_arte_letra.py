"""Nome do canal por cima da capa (2560x1440; no celular só aparece a faixa do meio, 1546x423) + conferência do que sobra no celular e na foto redonda.
python3 cinema3d/canal_arte_letra.py <pasta dos desenhos> <pasta de saida> [Nome=@endereco ...]   (com nomes soltos = arte do Fulano com outro nome)"""
import sys
from PIL import Image, ImageDraw, ImageFont
E, D = sys.argv[1:3]; SO = sys.argv[3:]; F = '/home/user/Viitu-Shorts/assets/fontes/Anton-Regular.ttf'; TI = '#1f1b33'; W, H = 2560, 1440; X0, Y0, X1, Y1 = 507, 508, 2053, 932
N = {1: ('fulano', ['FULANO'], 'E SE FOSSE VOCÊ?', '#e5483d', 'e', 810), 2: ('justo_hoje', ['JUSTO HOJE'], 'E SE FOSSE COM VOCÊ?', '#f2b01e', 'd', 755), 3: ('depois_beto', ['DEPOIS,', 'BETO'], None, '#e5483d', 'e', 690)}
ROT = {1: ('Fulano', '@canalfulano'), 2: ('Justo Hoje', '@justohoje'), 3: ('Depois, Beto', '@depoisbeto')}
if SO: P = [s.split('=') for s in SO]; N = {(i, 1): (a.lower(), [a.upper()], *N[1][2:]) for i, (a, b) in enumerate(P, 1)}; ROT = {(i, 1): tuple(x) for i, x in enumerate(P, 1)}
def escreve(d, x, y, s, f, cor, fio, sombra=None):
    if sombra: d.text((x + 9, y + 15), s, font=f, fill=TI, stroke_width=fio, stroke_fill=TI)
    d.text((x, y), s, font=f, fill=cor, stroke_width=fio, stroke_fill=TI)
for k_, (nome, linhas, frase, cor, lado, larg) in N.items():
    q = k_[1] if SO else k_
    im = Image.open(f'{E}/capa{q}.png').convert('RGB').resize((W, H), Image.LANCZOS); cam = Image.new('RGBA', im.size); d = ImageDraw.Draw(cam)
    tam = 400
    while True:
        f = ImageFont.truetype(F, tam); bb = [d.textbbox((0, 0), s, font=f, stroke_width=18) for s in linhas]; lt = max(b[2] - b[0] for b in bb); alt = [b[3] - b[1] for b in bb]; total = sum(alt) - 12 * (len(linhas) - 1) + (96 if frase else 0)
        if lt <= larg and total <= 372: break
        tam -= 4
    x = X0 + 20 if lado == 'e' else X1 - 20 - lt; y = (Y0 + Y1) // 2 - total // 2
    for i, (s, b, a) in enumerate(zip(linhas, bb, alt)): escreve(d, x - b[0], y - b[1], s, f, '#ffffff' if i == 0 else '#ffd23f', 18, True); y += a - 12
    if frase:
        g = ImageFont.truetype(F, 62); b = d.textbbox((0, 0), frase, font=g); w, h = b[2] - b[0], b[3] - b[1]; y += 22; d.rounded_rectangle((x + 8, y, x + w + 68, y + h + 34), 20, fill=cor, outline=TI, width=8); d.text((x + 38 - b[0], y + 17 - b[1]), frase, font=g, fill='#ffffff' if cor != '#f2b01e' else TI)
    im.paste(cam, (0, 0), cam); im.save(f'{D}/{nome}_capa.png', optimize=True)
    ft = Image.open(f'{E}/foto{q}.png').convert('RGB').resize((800, 800), Image.LANCZOS); ft.save(f'{D}/{nome}_foto.png')
    # como aparece no celular: faixa do meio, foto redonda grande e pequena (48 pontos)
    cel = Image.new('RGB', (1080, 620), '#0f0f0f'); cel.paste(im.crop((X0, Y0, X1, Y1)).resize((1020, 280), Image.LANCZOS), (30, 30)); m = Image.new('L', (800, 800)); ImageDraw.Draw(m).ellipse((0, 0, 799, 799), fill=255)
    for t, p in ((230, (40, 345)), (72, (980, 400))): cel.paste(ft.resize((t, t), Image.LANCZOS), p, m.resize((t, t), Image.LANCZOS))
    dd = ImageDraw.Draw(cel); import subprocess; ne = subprocess.run(['fc-match', '-f', '%{file}', 'DejaVu Sans:bold'], capture_output=True, text=True).stdout; no = ne.replace('-Bold', '')
    dd.text((300, 385), ROT[k_][0], font=ImageFont.truetype(ne, 62), fill='white'); dd.text((302, 470), ROT[k_][1], font=ImageFont.truetype(no, 34), fill='#aaaaaa'); cel.save(f'{D}/{nome}_celular.png')
