"""Foto e capa do canal "E se você…" (3 nomes para o dono escolher). Só o desenho; a letra entra em canal_arte_letra.py.
<python do blender> cinema3d/canal_arte.py <peca> <saida.png> <larg> [amostras]"""
import sys, os, time, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pastel_cenas import *
import pastel_cenas as pc


def liso(c1, c2):
    """Fundo chapado com um sol de raios, que continua legível em 48 pontos."""
    fundo(c1); n = nada((0, 2.1, 1.36))
    for i in range(12): a = R(i * 30); q = R(7.5); chapa([(0, 0), (4 * math.cos(a - q), 4 * math.sin(a - q)), (4 * math.cos(a + q), 4 * math.sin(a + q))], .004, aceso(c2), 0, n, canto=0)


def foto1():      # Fulano: a cara de quem mastiga e não deve nada a ninguém
    liso('#e5483d', '#f06a4a'); Ator(heroi_, **H0).pose((-.03, 0, 0), 10, (2, -5, 2), humor=('desconfia', {'b': 'mastiga2'}), mira=(.0, 0), **seg((.272, -.400, .925), -20, 1.08, 1)); camera((.0, -4.4, 1.36), (.0, 0, 1.318), 184)


def foto2():      # Justo Hoje: o pastel acabou bem na hora
    liso('#f2b01e', '#f9c847'); Ator(heroi_, **H0).pose((-.03, 0, 0), 8, (4, 0, -3), humor=('amarelo', {'r': .030}), mira=(0, 0), maoD=(.252, -.345, 1.05), poseD='nada', pastel=dict(loc=(.075, -.388, 1.150), rot=(0, -12, 0), e=1.05, fase=5)); camera((.02, -4.4, 1.38), (.015, 0, 1.335), 190)


def foto3():      # Depois, Beto: o dono do pastel e o amigo de olho nele
    liso('#1f8a80', '#2ea397'); Ator(beto_, **AR).pose((.225, .14, -.05), -20, (4, 6, -10), humor=('guloso', {'e': 1.20, 'r': .052}), mira=(-.020, -.016), maoE=(-.235, -.10, .66)); Ator(heroi_, **H0).pose((-.190, -.16, -.10), 16, (0, -4, 4), humor=('desconfia', {'b': 'mastiga2'}), mira=(.022, .002), **seg((.262, -.330, .955), -16, 1.0, 1)); camera((.0, -4.9, 1.38), (.02, 0, 1.335), 142)


LARGO = [((-4.5, 1.6, 3.35), (4.5, 1.6, 3.42), .30, 24), ((-4.5, .6, 2.55), (4.5, .6, 2.50), .22, 24)]
def capa1():      # Fulano: a feira congelada e só ele com cor
    F = Feira(LARGO); F.parado(); Ator(CARECA, True).pose((-2.15, .30, 0), 46, (0, 0, -6), humor='grito', maoE=(-.34, -.28, .95), poseE='aberta', maoD=(.30, .14, .78), peE=(-.09, .20, .06), peD=(.10, -.24, 0), pitchE=-24); Ator(VIZ2, True).pose((2.15, .35, 0), -40, humor='susto', maoE=(-.30, -.30, 1.10), poseE='aberta', maoD=(.30, -.10, .70)); mundo(); frio(99)
    Ator(heroi_, **H0).pose((.84, -1.30, 0), -8, (0, 0, 2), humor=('desconfia', {'b': 'mastiga2'}), mira=(-.004, 0), **seg((.262, -.322, .985), -16, 1.0, 1)); camera((.0, -6.9, 1.44), (0, -1.3, 1.375), 94)


def capa2():      # Justo Hoje: a bolada parada a um palmo da cara
    T_ = campo(True, True, False); [a.pose((x * 1.35, 4.0, .28), 0, humor='grito', **PULA) for a, x in T_]; be = Ator(beto_, True, **VOO); be.pose((-.15, 1.02, .30), 0, (0, -6, 0), (0, 82, 0), humor='grito'); mundo(); frio(99)
    b = bola_(1.35); b.location = (-.245, -1.62, 1.40); b.rotation_euler = (.3, .6, .1)
    Ator(heroi_, **H0).pose((-.80, -1.30, 0), 18, (0, 0, 10), humor=('desconfia', {'b': 'mastiga'}), mira=(.026, 0), **BOLSO_D); camera((.0, -6.9, 1.44), (0, -1.3, 1.375), 94)


def capa3():      # Depois, Beto: a feira viva e a mão do Beto chegando
    F = Feira(LARGO); F.parado('normal'); F.mol.pose((-2.55, 1.55, .03), 20, (0, -6, 0), humor='normal', **CHUTE(1)); F.bola.location = (-2.05, .92, .74); mundo(); frio(0)
    Ator(beto_, **AR).pose((.86, -1.12, -.05), -26, (0, 8, -12), humor=('guloso', {'e': 1.22, 'r': .054}), mira=(-.018, -.008), maoE=(-.270, -.36, 1.10), poseE='aberta', maoD=(.235, -.10, .66)); Ator(heroi_, **H0).pose((.14, -1.34, 0), 14, (0, 0, 4), humor=('desconfia', {'b': 'mastiga2'}), mira=(.014, 0), **seg((.262, -.322, .965), -16, 1.0, 1)); camera((.0, -6.9, 1.46), (0, -1.3, 1.42), 94)


if __name__ == '__main__':
    q, sa, W = sys.argv[1], os.path.abspath(sys.argv[2]), int(sys.argv[3]); N = int(sys.argv[4]) if len(sys.argv) > 4 else 8; H = W if q.startswith('foto') else W * 9 // 16
    t = time.time(); limpa_cena(); globals()[q](); foto(sa, W, H, N); print(q, round(time.time() - t, 1), 's')
