"""Imagem da CAPA do 1º vídeo do Fulano (pastel): ele em cor mordendo o pastel, a rua inteira congelada no susto.
Filmar: CENAS=capa_pastel_cena <python do blender> filmar_seco.py <pasta> capa 1080 16 0"""
from pastel_cenas import *
from pastel_cenas import CENAS, DUR


@cena('01')
def capa():
    F = Feira(); F.parado(pastel=False)
    Ator(CARECA, True).pose((-.80, 1.15, .10), 26, (0, 0, -4), (0, -10, 0), humor='grito', maoE=(-.38, -.20, 1.42), poseE='aberta', maoD=(.38, -.24, 1.36), poseD='aberta', peE=(-.14, .22, .10), peD=(.14, -.20, .12), pitchE=-24)      # parado no meio do pulo
    Ator(VIZ2, True).pose((.90, .75, 0), -26, (0, 0, 0), humor='susto', maoE=(-.34, -.28, 1.30), poseE='aberta', maoD=(.34, -.20, 1.36), poseD='aberta')
    F.pombo.location = (0, 0, -9); F.pombo.scale = (1.0,) * 3; b = bola_(1.15); b.location = (.64, -.20, 1.94); b.rotation_euler = (.3, .5, .1)
    mundo(); frio(99); h = Ator(heroi_, **H0); mg = [nada((0, 0, 0)) for _ in range(8)]
    for q, (x, z, r_) in zip(mg, ((.345, 1.215, .020), (.405, 1.13, .027), (.44, 1.02, .016), (.38, 1.32, .014), (.475, .90, .020), (-.44, 1.06, .018), (-.50, .96, .026), (-.47, .84, .014))): ovo((0, 0, 0), r_, cel0('#ffd27a', '#e39a3a'), TR * .8, q, seg=18); q.location = (x, -1.45, z)
    def pose(t): h.pose((-.10, -1.30, 0), 8, (4, 0, 0), humor=('desconfia', {'b': 'mastiga2', 'e': 1.10, 's': (.03, .07)}), mira=(.0, .0), maoD=(.300, -.400, .860), poseD='segura', eixoD=((-.25, 0, 1), (0, -1, 0)), pastel=dict(loc=(.130, -.460, 1.040), rot=(0, -16, 0), e=1.35, fase=1, papel=True))
    filma((-.05, -5.3, 1.46), (.02, -1.0, 1.545), 62); return pose
