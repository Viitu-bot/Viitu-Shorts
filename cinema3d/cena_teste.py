"""Imagem-teste da estética: python cena_teste.py <saida.png> [larg alt amostras] [cena]"""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from quintal import *
import time
FONTE = __file__.rsplit('/', 1)[0] + '/fontes/LilitaOne.ttf'


def base(barato=False):
    limpar()
    caquinho(-1.7, 1.7, -1.9, 1.5, PAL['caco'], PAL['rejunte'])
    parede(-2.2, 2.2, 1.5); telhado(-2.0, 2.0, 1.33, 2.40)
    ceu('#d5efff', '#5fb6ee', .95)
    sol((46, 6, -36), 3.4, '#ffdca6', 7)
    area((-2.2, -3.2, 2.2), (0, 0, .6), 2.4, 55, '#fff0dc')


def dia():
    base()
    cobogo(-.62, 1.47, 1.62, 3, 2); nuvem(-.6, 3.6, 3.55, 1.1); nuvem(.95, 4.2, 3.25, .8)
    varal(-1.7, 1.7, 1.02, 2.12)
    casinha((.52, .72, .02), -14, 'CARAMELO', FONTE, olhos=True)
    tapete((-.33, -.42, .02), 8); caramelo((-.30, -.36, .05), vira=14, mira=(.75, .12), cabeca=(4, 0, 18), palp=(.52, .40), sobr=(0, 10), boca='triste')
    vo((-.72, .72, .02), vira=22, mira=(.55, -.45), cabeca=(6, 0, 6), boca='torta')
    lata((1.08, .12, .02), 'espada', '#4FB0E5'); lata((-1.18, .42, .02), 'mj', '#F2668B')
    garrafa((.93, -.12, .02))
    camera((0, -7.4, 2.35), (0, .3, 1.16), 78, (-.3, -.5, .7), 1.5)


if __name__ == '__main__':
    a = sys.argv; t = time.time()
    globals()[a[5] if len(a) > 5 else 'dia']()
    print('montagem', round(time.time() - t, 1)); t = time.time()
    render(a[1], int(a[2]) if len(a) > 2 else 432, int(a[3]) if len(a) > 3 else 768, int(a[4]) if len(a) > 4 else 24, None, 0.0, 'Standard')
    print('render', round(time.time() - t, 1))
