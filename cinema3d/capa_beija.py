"""Capa do bv007: o beija-flor duro de gelo no galho, enorme, e o Juninho chorando com a pá atrás.
python filmar.py capa_beija <pasta> 01 1080 1920 24 "0"  → depois cinema3d/capa.py põe o texto."""
from beija import *

CENAS, FIM, INTEIRAS = [], 1.0, ()
def duracao(c): return 1.0
def montar(c):
    mato(frio=True); J = juninho((.40, .30, .02), -10, (-.4, -.6), (10, 0, 0), {1: [(.32, -.18, .88), (.26, -.38, .92), (.10, -.46, .98)], -1: [(-.32, -.18, .84), (-.22, -.38, .78), (.04, -.48, .74)]}, 'triste', .06); J['raiz'].scale = (1.18,) * 3; pa((.02, -.50, .98), 1.05, J['raiz'], (12, 0, -8)); [gota(J['cabeca'], (s * .10, -.225, z), .020) for s, z in ((1, -.04), (-1, -.06), (1, -.13))]
    galho((-.10, -.62, .50), 2.3, semente=5); e = 2.10; T = beija(pouso(-.24, -.64, .50, e), 14, cor_='frio', e=e, pes=True, palp=1.0); gelado(T, 12); pousa_b(T, .8); C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.20), 60, (0, -.5, 1.0)))
    def pose(t): C(t); cab(J, 10, 0, 6); rosto(J, -.4, -.5, .06)
    return pose
