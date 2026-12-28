"""Capa do bv004: o Alicate de capacete roendo o fio do carregador, encarando a gente, com a faísca.
python filmar.py capa_coelho <pasta> 01 1080 1920 24 "3"  → depois cinema3d/capa.py põe o texto."""
from coelho import *

CENAS, FIM, INTEIRAS = [], 1.0, ()
def duracao(c): return 1.0
def montar(c):
    dia((-1.6, 2.6)); T = coelho((-.02, -.30, .02), 4, e=1.95, palp=.10); f1 = cabo([(-1.05, -.95, .40), (-.55, -1.02, .58), (-.15, -1.10, .555)], .044); f2 = cabo([(.11, -1.10, .555), (.50, -1.02, .62), (1.05, -.95, .86)], .044)
    E_ = estrela((-.02, -1.05, .53), .10); [ponta_roida((x, -1.10, .555), None, d) if False else rolinho('cobre', [(x, -1.10, .555), (x + s_ * .05, -1.12, .555 + dz)], .009, massa('#E0893A', brilho=.6, digital=0)) for x, s_ in ((-.15, 1), (.11, -1)) for dz in (-.035, 0, .035)]
    C = Cam((0, (.0, -4.05, 1.26), (.0, 0, 1.07), 62, (0, -.7, 1.1)))
    def pose(t):
        C(t); rosto(T, 0, .05, .10); orelha(T, 0, 8)
    return pose
