"""Amostra das peças do bv008."""
from lagartixa import *
from pecas_relatorio import *
CENAS, FIM, INTEIRAS = [], 8.0, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): return 1.0
def montar(c): return next(x[2] for x in CENAS if x[0] == c)()
@cena('1', 0)
def a1():
    sala(None, None, False); sofa((0, .5, .02)); caderno((-.42, -.4, .33), (-12, 0, 14), 1.0); lapis((.02, -.4, .04), (0, 14, 0), 1.0); carimbo((.35, -.5, .02), (0, 0, 0), 1.0); C = Cam((0, (0, -4.6, 1.0), (0, 0, .55), 52, (0, -.3, .5)))
    return lambda t: C(t)
@cena('2', 1)
def a2():
    sala(None, None, False); F = folhao('PÁGINA 1', (0, 0, 1.10), 1.0); r_gata(F, -.05, .02, 1.05); r_gatinho(F, .34, -.55, .7); C = Cam((0, (0, -4.6, 1.15), (0, 0, 1.10), 60, (0, -.1, 1.1)))
    return lambda t: C(t)
@cena('3', 2)
def a3():
    sala(None, None, False); F = folhao('', (0, 0, 1.10), 1.0); r_olho(F, 0, .1, 1.2)[1]; C = Cam((0, (0, -4.6, 1.15), (0, 0, 1.10), 60, (0, -.1, 1.1)))
    return lambda t: C(t)
@cena('4', 3)
def a4():
    sala(None, None, False); g, P, W = cofre((-.20, .3, .06), .95); P.rotation_euler = (0, 0, R(-95)); q, B = controle((.62, -.35, .36), (0, 10, 0), 1.0); C = Cam((0, (0, -4.6, 1.0), (0, 0, .55), 52, (0, -.3, .5)))
    return lambda t: C(t)
@cena('5', 4)
def a5():
    sala(None, None, False); g, A = ratoeira((-.36, -.1, .02), .9, 10); A.rotation_euler = (R(-150), 0, 0); T = filhotinho((.40, -.2, .02), -10); chapeu_padeiro(T['cabeca']); pao_frances((.05, -.65, .02), 1.3); chupeta((-.35, -.75, .10), 1.2); C = Cam((0, (0, -4.6, 1.0), (0, 0, .45), 52, (0, -.3, .5)))
    return lambda t: C(t)
@cena('6', 5)
def a6():
    sala(None, None, False); farol((-.25, .5, .02), 1.0); V = vo((-.25, .5, 1.02), 0, pose=None, boca='feliz'); b = barquinho((.42, -.5, .10), .95, -18); T = filhotinho((.42, -.5, .12), -18, .50); C = Cam((0, (0, -5.6, 1.6), (0, 0, 1.25), 50, (0, -.3, 1.2)))
    return lambda t: C(t)
@cena('7', 6)
def a7():
    sala(None, None, False); B = bebe((-.36, -.2, .02), 10, 1.2); T = filhotinho((.36, -.2, .02), -10, .75); C = Cam((0, (0, -4.6, .9), (0, 0, .50), 58, (0, -.3, .5)))
    return lambda t: C(t)
