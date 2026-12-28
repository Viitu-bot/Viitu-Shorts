from beija import *
from pecas_hamster import *
CENAS.clear() if hasattr(CENAS,'clear') else None
@cena('01', 0)
def t1():
    dia((-.62, 2.34)); hamster((-.36, -.6, .02), 14, (.1, 0), cheia=0); hamster((.36, -.6, .02), -14, (-.1, 0), cheia=1, boca='reta', preso=False, cor_='#A9B2C4'); C = Cam((0, (0, -3.4, .75), (0, 0, .34), 60, (0, -.6, .34)))
    def pose(t): C(t)
    return pose
@cena('02', 1)
def t2():
    dia((-.62, 2.34)); terreno((0, -.4, .02), toca=True); q = hamster((-.30, -.62, .20), 60, (.2, 0), pose='quatro', e=.40); hamster((.02, -.62, .40), 0, (0, 0), pose='pe', e=.34, cheia=1); C = Cam((0, (0, -4.0, 1.0), (0, 0, .52), 60, (0, -.6, .5)))
    def pose(t): C(t)
    return pose
@cena('03', 2)
def t3():
    dia((-.62, 2.34)); rodinha((-.42, -.4, .02), .34); h = hamster((-.42, -.42, .10), 90, (0, 0), pose='quatro', e=.70); samambaia((.42, -.5, .02), .9); rolo_papel((.42, -.95, .13), .8); C = Cam((0, (0, -4.0, .85), (0, 0, .45), 60, (0, -.5, .4)))
    def pose(t): C(t)
    return pose
@cena('04', 3)
def t4():
    dia((-.62, 2.34)); gaiola_torre((-.36, -.3, .02), .72, .5, 1.45); cartaz((.42, -.35, .62), 1.0, (-6, 0, 0)); lupa((.45, -1.0, .30), 1.0); caminha_h((.10, -1.1, .02), .7); C = Cam((0, (0, -4.2, .95), (0, 0, .66), 60, (0, -.5, .6)))
    def pose(t): C(t)
    return pose
FIM = 4
