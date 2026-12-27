"""Prova de modelo da lagartixa e dos bichos do bv003 (só para olhar): filmar.py elenco_lagartixa <pasta> <a|b|c|d> ..."""
from pecas_lagartixa import *
CENAS, FIM, INTEIRAS = ['a', 'b', 'c', 'd'], 1, ()
def duracao(c): return 1
def montar(c):
    if c == 'a':
        dentro_de_casa(True, janela=(-.45, 2.35)); T = na_parede(.05, 1.35, 0, e=1.9); encara(T); lustre((.55, .9, 2.05)); C = Cam((0, (0, -5.0, 1.6), (0, 1.4, 1.45), 90, (0, 1.4, 1.4)))
        def pose(t): C(t); encara(T, 0, 0, 10 * SI(t * 6)); ondula(T['rabo'], t, 6, 9)
    elif c == 'b':
        dentro_de_casa(True); T = lagartixa((0, -.3, .02), (0, 0, 14), pose='pe', e=2.1); ondula(T['rabo'], .4, 6, 14, .5); C = Cam((0, (0, -4.6, 1.1), (0, -.3, .70), 88, (0, -.4, .7)))
        def pose(t): C(t); ondula(T['rabo'], t, 5, 14, .5, base=8)
    elif c == 'c':
        dentro_de_casa(True); A = aranha((-.32, -.55, .16), (0, 0, 20), 1.5); barata((.42, -.62, .03), (0, 0, -20), 1.6); Mp = mariposa((.35, -.3, 1.05), 1.8); Mp['raiz'].rotation_euler = (R(60), 0, 0); V = virus((-.35, -.2, 1.05), 1.0); bacteria((.05, -.4, .70), 1.2); C = Cam((0, (0, -4.6, 1.5), (0, -.3, .62), 84, (0, -.5, .5)))
        def pose(t): C(t); anda_ar(A, t); bate(Mp, t)
    else:
        dentro_de_casa(True); v = vizinha((-.38, .1, .55), 10); vassoura((.45, -.1, .9), (0, 14, 0)); toalha((.05, -.75, .05), .40); cocozinho((.10, -.80, .07), 2); crache(None, (.45, -.55, .75), .8); C = Cam((0, (0, -5.4, 1.9), (0, -.2, .85), 72, (0, -.3, .8)))
        def pose(t): C(t); rosto(v, .3, 0)
    return pose
