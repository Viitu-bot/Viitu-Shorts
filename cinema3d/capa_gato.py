"""Capa do bv002: o Petisco na pia, água escorrendo na cabeça, de cara fechada para o pote com o nome dele.
python filmar.py capa_gato <pasta> 01 1080 1920 24 "3"  → depois cinema3d/capa.py põe o texto."""
from gato_agua import *

CENAS, FIM, INTEIRAS = [], 1.0, ()
def duracao(c): return 1.0
def montar(c):
    g = cozinha_pia(jan=None, extra=False); gt = gato_na_pia(vira=6, palp=.50, mira=(.8, 0)); W = molhado(gt); b = g['bico']; F = fio(b, (b[0], b[1], PZ + .33), .030); p, L = pote((.37, .84, PZ), -14, 1.02); D2 = respingo(9, (0, 1.12, PZ + .38), .42, .016, 5, .55); O = onda((0, 0, .100), .10, 2, p)
    C = Cam((0, (.10, -2.3, 1.50), (.17, 1.0, 1.13), 90, (.05, 1.0, 1.0)))
    def pose(t):
        C(t); corre(F, .3); corre(W, .38); espirra(D2, .22, 0, PZ + .1); mexe(O, .3, 2.2); rosto(gt, .85, -.25, .50); cab(gt, 4, -5, 14); orelhas_g(gt, .55); rabo_g(gt, .3)
    return pose
