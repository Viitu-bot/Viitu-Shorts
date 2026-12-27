"""Capa do bv003: a Jurema de quepe grudada na parede, de olhão, e a vassoura vindo.
python filmar.py capa_lagartixa <pasta> 01 1080 1920 24 "3"  → depois cinema3d/capa.py põe o texto."""
from lagartixa import *

CENAS, FIM, INTEIRAS = [], 1.0, ()
def duracao(c): return 1.0
def montar(c):
    sala(None, (-.40, 1.0, 2.30), forca_=26); T = na_parede(.10, 1.30, 0, e=2.55, palp=.0, boca='aberta'); V = vassoura(e=1.75); st = [rolinho('susto', [(0, 0, 0), (0, 0, .15)], .024, massa('#FFFFFF', digital=0), loc=(.10 + SI(R(a)) * .50, 1.0, 1.02 + CO(R(a)) * .44), rot=(0, a, 0), raios=[.4, 1.2]) for a in (52, 74, 96)]
    C = Cam((0, (.02, -3.1, 1.40), (.02, 1.3, 1.40), 66, (.1, 1.0, 1.1)))
    def pose(t):
        C(t); encara(T, 2, -5, 0); rosto(T, -.8, .25, 0); acena(T, 1, 0, 0, 26); acena(T, -1, 0, 0, -26); ondula(T['rabo'], .3, 6, 9); T['quepe'].location = (0, .030, .118); T['quepe'].rotation_euler = (R(-8), R(12), 0); aponta(V, (-.86, .50, .18), (-.30, 1.02, 1.42), 14)
    return pose
