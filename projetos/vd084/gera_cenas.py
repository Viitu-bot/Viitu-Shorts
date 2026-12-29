import json,glob
def A(n): return [x for x in glob.glob("biblioteca_sfx/*/*.mp3") if n in x][0]
RANGE=A("old_wooden_floor_board"); SERRA=A("serra_motor_lamina"); SERRA2=A("serra_ligada"); BAQUE=A("heavy_weight_slamming"); FACA=A("knife_slicing"); CORDA=A("thick_rope_being_pulled_tight"); SECA=A("batida_seca_madeira")
def c(em,clipe,inicio,alvo,zoom,parte,sens,func,enq,**k):
    d={"em":em,"clipe":clipe,"inicio":inicio,"alvo":alvo,"zoom":zoom,"_parte":parte,"_sensacao":sens,"_funcao":func,"_enquadramento":enq,
       "foley":"vento_calmo","som_original":False,"revisao":"manual","_sujeito":True,
       "trecho_conferido":"cada clipe olhado quadro a quadro 29/12: tomada contínua, é a câmera ou a tora se mexendo"}
    d.update(k); d["zoom"]=[zoom[0],round(max(zoom[1],zoom[0]+.13),2)]; return d
def s(arq,db,dur,desc,em,no): return [{"arquivo":arq,"db":db,"dur":dur,"desc":desc,"em":em,"no_clipe":no}]
cenas=[
 c("Esse cara","empurra.mp4",0.05,[.6,.35],[1.15,1.28],"GANCHO","espanto","REAL: visto de cima, a pessoa amarrada no topo da árvore empurra o pedaço que acabou de serrar, e ele despenca na quadra lá embaixo (ÁPICE VISÍVEL: sim)","AÇÃO: a pessoa presa no tronco e o pedaço caindo (centro = o corte)",_choque="contradição",legenda_y=1200,
   sfx_cena=s(RANGE,-8,.9,"wood creaking","cara",0.45)),
 c("que ele","serra.mp4",0.2,[.55,.5],[1.0,1.13],"GANCHO","vertigem","REAL: visão dele, a motosserra comendo o tronco com a rua lá embaixo","CLOSE: a motosserra no tronco em que ele está amarrado (centro = a motosserra)",_choque="perigo",
   sfx_cena=s(SERRA,-10,1.1,"a chainsaw","serra.",1.0)),
 c("Se cair","inteira.mp4",1.3,[.45,.5],[1.0,1.13],"INÍCIO","ameaça","REAL: a árvore inteira se solta do toco e vai embora","AÇÃO: o tronco gigante tombando (centro = o tronco)",_sujeito=False,_choque="perigo"),
 c("esmaga","casas.mp4",0.1,[.45,.4],[1.0,1.13],"INÍCIO","aflição","REAL: visão dele, a tora solta passa voando por cima das casas","AÇÃO: a tora caindo na direção das casas (centro = a tora)",_choque="perigo"),
 c("então ela","fatia.mp4",0.5,[.55,.45],[1.0,1.13],"INÍCIO","satisfação","REAL: a mão dele empurra a fatia da árvore, e ela cai no quintal","AÇÃO: a mão empurrando a fatia (centro = a fatia)",legenda_y=1200,
   sfx_cena=s(SECA,-8,.7,"heavy thud","fatiada,",1.2)),
 c("que nem","salame.mp4",0.35,[.5,.55],[1.0,1.13],"INÍCIO","riso","APOIO: a faca fatiando o salame, a comparação de boteco","CLOSE: a faca no salame (centro = o salame)",_sujeito=False,_choque="contraste",
   sfx_cena=s(FACA,-12,.7,"a knife cutting food","salame.",0.9)),
 c("Tora de","tomba.mp4",0.7,[.5,.42],[1.0,1.13],"INÍCIO","peso","REAL: a tora amarrada na corda tomba do lado da pessoa","AÇÃO: a tora tombando do lado dele (centro = a tora e a pessoa)",_choque="perigo",legenda_y=1200,
   sfx_cena=s(RANGE,-10,.8,"wood creaking","quilos,",1.3)),
 c("puxa uma","puxa.mp4",0.1,[.45,.5],[1.0,1.13],"INÍCIO","tensão","REAL: a tora some lá embaixo e as cordas azuis esticam no tronco","CLOSE: as cordas segurando o tranco no tronco (centro = as cordas azuis)",
   sfx_cena=s(CORDA,-9,1.1,"rope stretching","tonelada.",0.8)),
 c("O truque","freio.mp4",0.0,[.45,.5],[1.0,1.13],"INÍCIO","descoberta","REAL: a câmera desce o tronco até o freio azul amarrado no pé da árvore, com a corda no chão (ÁPICE VISÍVEL: sim)","AÇÃO: a câmera descendo até o freio da corda (centro = o freio azul)",_sujeito=False,_choque="contraste",seta_ang=135,seta_atraso=0.35,
   seta=[[0.2,332,1752,55],[0.3,340,1648,55],[0.4,348,1544,55],[0.5,352,1432,55],[0.6,352,1320,55],[0.7,352,1200,55],[0.8,348,1072,55],[0.9,332,928,55],[1.0,320,784,55],[1.1,308,656,55],[1.2,300,556,55]]),
 c("a turma","chao.mp4",0.0,[.5,.5],[1.0,1.13],"INÍCIO","controle","REAL: o ajudante no chão deixando a corda correr nas mãos","CLOSE: as mãos na corda (centro = as mãos)"),
 c("e freia","corda.mp4",0.35,[.5,.5],[1.0,1.13],"INÍCIO","alívio","REAL: vista de cima, a tora desce mansinha pendurada na corda","AÇÃO: a tora descendo na corda (centro = a tora)",_sujeito=False),
 c("Mas se","bate.mp4",0.9,[.6,.5],[1.0,1.13],"MEIO","susto","REAL: a tora balança na corda e bate na árvore do lado","AÇÃO: a tora batendo no outro tronco (centro = a tora)",_choque="perigo",legenda_y=1200,
   sfx_cena=s(BAQUE,-7,1.0,"a heavy thud","uma",1.65)),
 c("o tranco","tranco.mp4",0.9,[.4,.42],[1.05,1.18],"MEIO","aflição","REAL: visto de cima, o pedaço cai do lado do telhado e o tronco balança com a pessoa em cima","AÇÃO: a pessoa no topo do tronco balançando (centro = a pessoa e o corte)",_choque="perigo",legenda_y=1200,
   sfx_cena=s(SECA,-10,.6,"heavy thud","tronco.",1.8)),
 c("E adivinha","amarrado.mp4",0.05,[.72,.42],[1.3,1.43],"MEIO","aperto","REAL: a pessoa agarrada no tronco, com a motosserra na mão, presa pelo cinto","AÇÃO: a pessoa presa no tronco, de perto (centro = a pessoa)",_choque="contradição",legenda_y=1200,seta_ang=225,seta_atraso=0.5,
   seta=[[.07,810,810,75],[.27,810,780,75],[.47,780,768,75],[.67,738,768,75],[.87,720,768,75],[1.07,720,720,75],[1.27,672,702,75],[1.47,672,672,75],[1.67,660,648,75]]),
 c("Quem nunca","galho.mp4",0.1,[.45,.5],[1.0,1.13],"CTA","riso","REAL: visão dele, serrando o galho com a cidade minúscula embaixo","CLOSE: as mãos com a motosserra no galho (centro = as mãos)",_choque="perigo",
   sfx_cena=s(SERRA2,-10,1.1,"a chainsaw","serrou",0.6)),
 c("é gênio","sobe.mp4",1.2,[.68,.45],[1.12,1.25],"CTA","admiração","REAL: a pessoa sobe o tronco gigante só com a corda e as esporas","AÇÃO: a pessoa subindo, de corpo inteiro (centro = a pessoa)",_choque="contraste",legenda_y=330),
 c("porque","cima.mp4",1.5,[.55,.4],[1.0,1.13],"FINAL","expectativa","REAL: vista de cima, a tora começa a tombar com a pessoa do lado; emenda no gancho","AÇÃO: a tora tombando do lado da pessoa (centro = o corte)",_choque="perigo",legenda_y=1200),
]
cfg={
 "formato":"cena_real",
 "fonte_viral":{"link":"https://www.tiktok.com/@guilty_of_treeson/video/7688403093347667231","views":4600000},
 "impacto_em":["Mas se"],
 "destaques":["amarrado","serra","casas","fatiada","salame","quilos","tonelada","chão","corda","tranco","galho","gênio"],
 "musica":"jogo_antigo/tensao_perigo/chefe_nes_sketchylogic.mp3",
 "cta":{"em":"gênio","texto":"🔔 SE INSCREVE"},"cta_tipo":"elogio","video_anterior":"vd083",
 "sujeito":{"nome":"o podador amarrado na árvore gigante (@guilty_of_treeson)","tipo":"pessoa"},
 "sujeito_real_fonte":"vídeos do TikTok do próprio podador (crédito na descrição)",
 "bruto_livre":["empurra.mp4","serra.mp4","inteira.mp4","casas.mp4","fatia.mp4","tomba.mp4","puxa.mp4","freio.mp4","chao.mp4","corda.mp4","bate.mp4","tranco.mp4","amarrado.mp4","galho.mp4","sobe.mp4","cima.mp4"],
 "sem_3d":"formato cena_real (repaginada, dono 29/12): só imagem real",
 "revisao_pt_ok":"revisor de português (Gemini) 29/12: 0 graves",
 "creditos_descricao":"Imagens (TikTok): @guilty_of_treeson. Apoio (Pexels): RDNE Stock project. Música: Boss, SketchyLogic (CC0). Sons: ElevenLabs.",
 "excecao_dono":{"bruto_de_terceiro":"BÍBLIA §0j ampliada 20/12: brutos virais crus do TikTok, transformados; áudio original desligado; crédito na descrição"},
 "visual_v2":True,"estetica":"exagero_limpo",
 "baloes":[],
 "som_v2":{"musica_alvo_db":-11,"musica_grave_db":-6,"whoosh_em":["Mas se","Quem nunca"],"sfx_passa_baixa":6500,"sfx_manter":["wooden_floor@1","serra_motor@2","batida_seca@5","rope_being@8","heavy_weight@12","serra_ligada@15"],"sfx_3d":[],"sfx_db":2,
           "transicao":{"sons":["pop_macio","clique_seco"],"repete":3,"db":-11}},
 "cenas":cenas}
json.dump(cfg,open("projetos/vd084/cenas.json","w"),ensure_ascii=False,indent=1)
