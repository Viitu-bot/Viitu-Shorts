"""Capa do bv008: o Petisco enorme, encarando a gente por cima do caderninho, com o lápis na pata.
python filmar.py capa_relatorio <pasta> 01 1080 1920 24 "0"  → depois cinema3d/capa.py põe o texto."""
from relatorio import *

CENAS, FIM, INTEIRAS = [], 1.0, ()
def duracao(c): return 1.0
def montar(c):
    dia((-.62, 2.30)); gt = G((0, -.05, .0), 0, 2.30, palp=.36); cd = caderno((-.12, -.92, .53), (-8, 0, 4), 1.35); W = vazio('mescreve', (.42, -.86, .98)); bolha('mem', [((0, 0, 0), (.105, .095, .090)), ((.04, .08, -.06), (.10, .30, -.24), .085, .100)], massa('#FBF3E6'), .010, 6, W, mao=0); lapis((-.075, -.035, -.10), (0, 24, 0), 1.10, W); C = Cam((0, (0, -4.7, 1.30), (0, 0, 1.14), 62, (0, -.5, 1.0)))
    def pose(t): C(t); cab(gt, 8, 0, 6); rosto(gt, 0, 0, .36); orelhas_g(gt, .1)
    return pose
