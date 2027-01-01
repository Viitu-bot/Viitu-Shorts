"""Imagem da CAPA do 2º vídeo do Fulano (sombra): ele calmo, a sombra gigante no muro já em pânico.
Filmar: CENAS=capa_sombra_cena <python do blender> filmar_seco.py <pasta> 01 2160 12 0"""
from sombra_cenas import *
from sombra_kit import CENAS  # noqa: F401


@cena('01')
def capa():
    muro(alt=4.2, varal=False, casas=()); S_ = Sombra(e=1.10); h = Ator(heroi_, **BOLSOS); ra = raios((.36, 1.50), .50, .64, (28, 50, 130, 152), .020)
    def pose(t): S_.pose(.36, .0, 0, giro=(0, 8, 0), tomba=(0, 4, 0), **CABE); h.pose((-.33, -1.25, 0), 12, (0, 0, 20), humor=('desconfia', {'e': 1.10, 's': (.03, .08)}), mira=(.022, .004))
    quadra(.05, 1.50, 2.46, dz=0); return pose
