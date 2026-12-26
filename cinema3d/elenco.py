"""Teste de elenco do canal novo (dono 26/12): opções de personagem para o dono escolher antes de redesenhar o vídeo.
python elenco.py <saida.png> <genro|neto|tio|liso|dente|lingua> [larg alt amostras]
Regra dos 3 pilares aplicada ao personagem: ATRAI (contraste que se lê em 1 s) · FICA (uma marca só dele, igual em todo vídeo) · ESPALHA (todo mundo tem um desses na família)."""
import sys, math; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from caramelo import *


def gente(tipo, loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), pose=None, boca='feliz', palp=.18):
    """genro = barrigudo de bigodão, camisa CHEFE curta · neto = marrento de cabelo descolorido · tio = magrelo de mullet, 'deixa comigo'.
    Mesma interface do juninho(): o escolhido entra no lugar dele sem mexer nas cenas."""
    G, NE, TI = tipo == 'genro', tipo == 'neto', tipo == 'tio'; N = massa(ESC, digital=0, brilho=.5); pose = pose or {}
    PELE = massa({'genro': '#D9966B', 'neto': '#D89B72', 'tio': '#E0A47C'}[tipo], sss=.2); BRA, OU = massa('#FFF6E4', digital=0), liso('#E9B93A', .25, .7)
    dz = {'genro': -.04, 'neto': -.06, 'tio': .20}[tipo]; ox = {'genro': .235, 'neto': .185, 'tio': .175}[tipo]; perna = .40 + dz
    z = vazio(tipo, loc, rot=(0, 0, vira)); PN, BR = {}, {}; Z = lambda v: v + dz
    if G:
        CA = massa('#7CC75B')
        bolha('pancinha', [((0, -.09, Z(.75)), (.245, .235, .17))], PELE, .013, 9, z, mao=.006); bola('umbigo', (0, -.322, Z(.715)), (.017, .008, .02), massa('#8E4F33', digital=0), z)
        bolha('tronco', [((0, 0, Z(.90)), (0, 0, Z(1.0)), .205, .20), ((0, -.095, Z(.875)), (.262, .245, .135)), ((0, 0, Z(1.05)), (.245, .135, .085))], CA, .013, 9, z, mao=.01)
        letras('CHEFE', (0, -.352, Z(.875)), .125, BRA, FONTE, (88, 0, 0), .010, z)
        bolha('bermuda', [((0, 0, Z(.62)), (.225, .185, .09)), ((.115, 0, Z(.56)), (.135, 0, .36), .115, .12), ((-.115, 0, Z(.56)), (-.135, 0, .36), .115, .12)], massa('#2D5FA8'), .013, 7, z)
        tijolo('trena', (.215, -.175, Z(.625)), (.10, .06, .10), massa('#F4B92E', digital=0, brilho=.7), .02, (0, 0, 28), z, torto=0); prato('trenab', (.231, -.204, Z(.625)), .028, .01, N, z, rot=(90, 0, 28))
    elif NE:
        CA = massa('#F2668B')
        bolha('tronco', [((0, 0, Z(.80)), (0, 0, Z(.98)), .170, .160), ((0, 0, Z(1.02)), (.195, .115, .08)), ((0, 0, Z(.72)), (.215, .175, .10))], CA, .013, 8, z, mao=.01)
        prato('barra', (0, 0, Z(.625)), .205, .10, CA, z, r2=.198, chanfro=.03); bolha('quadril', [((0, 0, Z(.56)), (.165, .13, .09))], massa('#3E3A5E'), .012, 5, z)
        letras('100%', (0, -.200, Z(.765)), .13, BRA, FONTE, (87, 0, 0), .008, z)
        bolha('bermuda', [((.085, 0, Z(.54)), (.115, 0, .30), .095, .118), ((-.085, 0, Z(.54)), (-.115, 0, .30), .095, .118)], N if False else massa('#3E3A5E'), .013, 7, z)
        rolinho('corrente', [(math.cos(a) * .125, -.045 + math.sin(a) * .135, Z(1.045) - .075 * max(0, -math.sin(a))) for a in [i * math.tau / 14 for i in range(14)]], .019, OU, z, fechado=True); bola('ping', (0, -.198, Z(.945)), (.032, .014, .036), OU, z)
    else:
        CA = massa('#FF8A3D')
        bolha('regata', [((0, 0, Z(.70)), (0, 0, Z(1.0)), .120, .140)], BRA, .012, 7, z, mao=.006)
        for s in (1, -1):
            bolha('camisa', [((s * .10, .015, Z(.68)), (s * .115, .02, Z(1.0)), .085, .095), ((s * .14, 0, Z(1.04)), (.07, .09, .06)), ((0, .07, Z(.70)), (0, .07, Z(1.0)), .09, .10)], CA, .012, 7, z, mao=.008)
            for x, y, h_ in ((.128, -.082, .955), (.112, -.080, .83), (.150, -.066, .735)): bola('flor', (s * x, y, Z(h_)), (.030, .012, .030), massa('#FFE27A' if h_ != .80 else '#12A5A0', digital=0), z, rot=(0, 0, s * 38))
        bolha('bermuda', [((0, 0, Z(.60)), (.145, .115, .075)), ((.075, 0, Z(.56)), (.085, 0, Z(.43)), .080, .088), ((-.075, 0, Z(.56)), (-.085, 0, Z(.43)), .080, .088)], massa('#12A5A0'), .012, 7, z)
        rolinho('cinto', [(math.cos(a) * .150, math.sin(a) * .128, Z(.665)) for a in [i * math.tau / 12 for i in range(12)]], .014, N, z, fechado=True)
        tijolo('pochete', (0, -.150, Z(.655)), (.20, .075, .105), massa('#D8343B', brilho=.6), .032, (0, 0, 0), z); rolinho('ziper', [(-.075, -.190, Z(.675)), (0, -.194, Z(.678)), (.075, -.190, Z(.675))], .006, OU, z)
    bolha('pescoco', [((0, 0, Z(1.02)), (0, -.01, Z(1.16)), .085 if G else .058, .075 if G else .052)], PELE, .01, 5, z)
    for s in (1, -1):
        px = .135 if G else .10; q = PN[s] = vazio('perna', (s * px, 0, perna), z); r = .050 if G else .036
        rolinho('canela', [(0, 0, .05), (s * .008, -.012, -perna * .38), (0, 0, .05 - perna)], r, PELE, q); bolha('joelho', [((s * .004, -.02, -perna * .34), (r + .008, r + .006, r + .006))], PELE, .008, 4, q)
        if G:      # meia branca puxada + chinelo
            bolha('meia', [((0, 0, .06 - perna), (0, 0, .22 - perna), .058, .060), ((0, -.06, .045 - perna), (.056, .108, .036))], BRA, .009, 5, q); rolinho('listra', [(math.cos(a) * .061, math.sin(a) * .061, .205 - perna) for a in [i * math.tau / 10 for i in range(10)]], .010, massa('#D8343B', digital=0), q, fechado=True)
        else: bolha('pe', [((0, -.06, .045 - perna), (.05, .105, .033))], PELE, .009, 5, q)
        tijolo('sola', (0, -.06, .012 - perna), (.122, .25, .022), massa({'genro': '#2D7FC1', 'neto': '#FFF6E4', 'tio': '#7A4A2A'}[tipo], digital=0), .01, pai=q, torto=0, cortes=2)
        rolinho('tira', [(-.056, -.03, .025 - perna), (-.028, -.09, .090 - perna), (0, -.150, .068 - perna), (.028, -.09, .090 - perna), (.056, -.03, .025 - perna)], .010, massa({'genro': '#F4B92E', 'neto': '#12A5A0', 'tio': '#7A4A2A'}[tipo], digital=0), q)
        o0 = (s * ox, 0, Z(1.02)); pts = pose.get(s, [(s * (ox + .10), -.01, Z(.84)), (s * (ox + .10), -.05, Z(.68)), (s * (ox + .08), -.10, Z(.56))]); omb = BR[s] = vazio('ombro', o0, z); rel = [(0, 0, 0)] + [(a - o0[0], b - o0[1], c - o0[2]) for a, b, c in pts]
        ra = .052 if G else .037; bolha('manga', [((0, 0, .01), (rel[1][0] * .55, rel[1][1] * .55, rel[1][2] * .55), .088 if G else .072, .086 if G else .070)], CA, .011, 6, omb)
        rolinho('braco', rel, ra, PELE, omb, raios=[1.15] + [1] * (len(rel) - 2) + [.9]); m = rel[-1]
        bolha('mao', [(m, (.052, .048, .054)), *[((m[0], m[1] - .02, m[2] + d), (m[0] - s * .012, m[1] - .075, m[2] + d * 1.3), .017, .014) for d in (-.026, 0, .026)], ((m[0] - s * .02, m[1], m[2] + .02), (m[0] - s * .05, m[1] - .03, m[2] + .06), .017, .014)], PELE, .006, 4, omb)
    h = vazio('cabeca', (0, -.015, Z(1.30)), z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], sobr=[], bracos=BR, pernas=PN)
    w = {'genro': 1.22, 'neto': 1.0, 'tio': .90}[tipo]; al = 1.16 if TI else 1.0
    bolha('rosto', [((0, 0, .03), (.155 * w, .155, .17 * al)), ((0, -.035, -.10), (.112 * w, .108, .095)), ((0, -.055, -.155 * al), (.065 * w, .065, .045)), *([((s * .12, -.05, -.085), (.075, .08, .07)) for s in (1, -1)] if G else [])], PELE, .010, 9, h, mao=.005)
    ex, ez, er = (.066 if G else .058), .045, .045
    for s in (1, -1):
        bolha('orelhao', [((s * .175 * w, .01, .0), (.028, .05, .066)), ((s * .20 * w, -.005, .01), (.017, .04, .052))], PELE, .008, 5, h)
        T['olhos'].append(olho('oj%d' % s, (s * ex, -.137, ez), er, h, mira, iris='#3B2418', pupila=.55)); T['palp'].append(palpebra('pj%d' % s, (s * ex, -.137, ez), (er, er * .93, er * 1.12), PELE, h, palp, s * (8 if not NE else -10))); PARES.append((T['olhos'][-1], T['palp'][-1]))
        cs = {'genro': N, 'neto': N, 'tio': massa('#7B4322')}[tipo]
        T['sobr'].append(rolinho('sobrj', [(s * .022, -.172, .108 if not NE else .100), (s * .064, -.172, .130), (s * .112, -.142, .110 if not NE else .124)], .020 if G else .0125, cs, h, raios=[.8, 1.2, .6]))
    bolha('narizj', [((0, -.165, -.02), (0, -.215, -.035), .030 if G else .022, .046 if G else .029)], PELE, .006, 5, h)
    BZ = {'feliz': [(-.066, -.152, -.108), (-.03, -.176, -.136), (.03, -.176, -.136), (.066, -.152, -.108)], 'triste': [(-.05, -.156, -.146), (-.02, -.174, -.124), (.02, -.174, -.124), (.05, -.156, -.146)], 'reta': [(-.045, -.162, -.126), (0, -.178, -.128), (.045, -.162, -.126)]}
    if NE: BZ['feliz'] = [(-.040, -.166, -.128), (.0, -.176, -.132), (.040, -.166, -.118), (.066, -.150, -.098)]      # sorriso de um lado só
    T['bocas'] = {}
    for k, v in BZ.items(): T['bocas'][k] = rolinho('bocaj', v, .009, massa('#7A2E28', digital=0), h); T['bocas'][k].hide_render = k != boca
    if G:      # careca em cima, cabelo dos lados, bigodão, lápis
        bolha('cabelo', [((s * .165, .045, .005), (.050, .095, .080)) for s in (1, -1)] + [((0, .125, .01), (.165, .055, .095))], N, .010, 6, h, mao=.006)
        bolha('bigodao', [((0, -.205, -.078), (s * .075, -.180, -.098), .032, .022) for s in (1, -1)] + [((s * .075, -.180, -.098), (s * .112, -.150, -.080), .021, .010) for s in (1, -1)], N, .007, 4, h, mao=.004)
        rolinho('lapis', [(.225, -.10, .055), (.230, .02, .062), (.232, .12, .07)], .011, massa('#E8506A', digital=0), h)
        for a, b in ((-.05, .195), (.0, .205), (.05, .195)): rolinho('fio', [(a, .02, b - .02), (a * 1.2 + .02, .0, b + .035), (a * 1.4 + .07, -.02, b + .03)], .0055, N, h)
    elif NE:      # descolorido, óculos espelhado na testa, risco na sobrancelha
        LO = massa('#F6E08A'); bolha('cabelo', [((0, .025, .115), (.168, .165, .095)), ((0, .10, .02), (.150, .075, .10))], LO, .010, 6, h, mao=.010)
        for s in (1, -1): bolha('lente', [((s * .060, -.142, .172), (.060, .020, .034))], liso('#3FA7F0', .05, .55, 1), .006, 5, h, rot=(0, 0, 0)); rolinho('aro', [(s * .010, -.160, .172), (s * .06, -.158, .208), (s * .122, -.118, .180), (s * .06, -.158, .136)], .009, N, h, fechado=True); rolinho('haste', [(s * .12, -.115, .172), (s * .172, -.03, .150), (s * .176, .04, .12)], .008, N, h)
        bola('brinco', (.186, -.02, -.055), .016, liso('#EAF4FF', .1, .3, 1), h); rolinho('risco', [(.086, -.182, .112), (.082, -.184, .140)], .0065, PELE, h)
    else:      # mullet, costeleta, bigodinho e dente de ouro
        MU = massa('#7B4322'); bolha('mullet', [((0, .02, .150), (.150, .155, .080)), ((0, -.105, .195), (.105, .060, .048)), ((0, .115, .04), (0, .155, -.20), .125, .085), ((.06, .15, -.20), (.10, .16, -.27), .06, .03), ((-.06, .15, -.20), (-.10, .16, -.27), .06, .03), *[((s * .145, -.03, .06), (s * .140, -.045, -.05), .030, .020) for s in (1, -1)]], MU, .010, 6, h, mao=.010)
        rolinho('bigodinho', [(-.062, -.168, -.088), (-.022, -.192, -.076), (0, -.196, -.082), (.022, -.192, -.076), (.062, -.168, -.088)], .010, MU, h, raios=[.4, 1.1, .8, 1.1, .4])
        bolha('dentes', [((-.030, -.168, -.118), (.030, -.168, -.118), .017, .017)], massa('#FFFDF2', digital=0, brilho=.6), .005, 3, h, mao=0); tijolo('ouro', (.020, -.188, -.118), (.020, .010, .026), OU, .004, (0, 0, 8), h, torto=0, cortes=0)
    return T


def martelo(pai, loc, rot=(0, 0, 0)):
    g = vazio('martelo', loc, pai, rot); rolinho('cabo', [(0, 0, -.10), (0, 0, .12), (0, 0, .24)], .017, massa('#C98544', digital=0), g); tijolo('ferro', (0, 0, .25), (.17, .065, .065), massa('#8A93A6', digital=0, brilho=.7), .014, (0, 0, 0), g, torto=0); return g


def biscoito(marca, **k):
    """Caramelo com nome: medalha de biscoito com gotas. marca = liso (sem nada na boca) | dente (dentinho de baixo, grande e branco) | lingua."""
    T = caramelo(**k)
    for o in T['raiz'].children_recursive:
        if o.name.split('.')[0] in ('dente', 'medalha'): o.hide_render = True
    m = next(o for o in T['raiz'].children_recursive if o.name.split('.')[0] == 'medalha'); x, y, zz = m.location
    b = prato('bisc', (x, y - .012, zz - .022), .058, .022, massa('#E3A85A', digital=0), T['raiz'], rot=(80, 0, 0), chanfro=.008)
    for a, c in ((-.022, .016), (.020, .022), (.004, -.024), (.030, -.012), (-.028, -.014)): bola('gotach', (x + a, y - .026 + c * .17, zz - .022 + c), (.009, .007, .009), massa('#5A2E18', digital=0), T['raiz'])
    if marca == 'dente': bolha('dentao', [((.056, -.292, -.128), (.062, -.303, -.070), .021, .012)], massa('#FFFDF2', digital=0, brilho=.7), .005, 4, T['cabeca'], mao=0)
    if marca == 'lingua': bolha('lingueta', [((.030, -.288, -.112), (.040, -.300, -.175), .030, .032)], massa('#F0708A', digital=0, brilho=.7), .006, 5, T['cabeca'], mao=0); rolinho('vinco', [(.032, -.322, -.125), (.040, -.334, -.175)], .004, massa('#C94F6C', digital=0), T['cabeca'])
    return T


if __name__ == '__main__':
    saida, quem = sys.argv[1:3]; W, H, N_ = map(int, sys.argv[3:6]) if len(sys.argv) > 5 else (720, 1280, 10)
    quintal(roupa=False, cob=False)
    if quem in ('liso', 'dente', 'lingua'):
        g = casa((.42, .84, .02), -8, nome='BISCOITO'); tapete((-.27, -.30, .02), 8); d = biscoito(quem, loc=(-.25, -.26, .05), vira=6, palp=(.40, .30), sobr=(0, 8), boca='feliz' if quem == 'lingua' else 'reta'); Cam((0, (-.02, -5.2, 1.05), (.02, 0, .66), 78, (-.2, -.4, .7)))(0)
    else:
        P = {'genro': {1: [(.40, -.02, 1.02), (.47, -.08, 1.20), (.45, -.12, 1.38)], -1: [(-.40, .0, .84), (-.44, -.06, .70), (-.31, -.17, .68)]},
             'neto': {1: [(.27, -.05, .76), (.27, -.20, .82), (.17, -.29, .92)], -1: [(-.31, .0, .78), (-.33, -.05, .62), (-.21, -.12, .56)]},
             'tio': {1: [(.31, -.03, 1.12), (.42, -.09, 1.22), (.46, -.14, 1.40)], -1: [(-.31, -.03, 1.12), (-.42, -.09, 1.22), (-.46, -.14, 1.40)]}}[quem]
        T = gente(quem, (0, -.1, .02), 4, (0, .02), (-2, 0, 0), P)
        if quem == 'genro': martelo(T['raiz'], (.45, -.16, 1.40), (12, 14, 0))
        if quem == 'neto': tijolo('cel', (.145, -.335, .965), (.085, .016, .165), massa('#2B2A33', digital=0, brilho=.7), .012, (-14, 0, 8), T['raiz'], torto=0)
        if quem == 'tio': tijolo('fitacrepe', (.02, -.02, 0), (.001, .001, .001), massa('#FFFFFF'))
        k = 1.0 if quem != 'tio' else 1.12; Cam((0, (0, -6.6, 1.25), (0, 0, .80 * k), 92 / k, (0, -.2, 1.1)))(0)
    from anim_teste import rapido
    from personagens import acertar_brilhos
    rapido(); acertar_brilhos(); s = bpy.context.scene; s.cycles.use_adaptive_sampling = False; bpy.context.view_layer.update(); render(saida, W, H, N_, None, 0, 'Standard')
