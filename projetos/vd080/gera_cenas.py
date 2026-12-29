import json
F="biblioteca_sfx/03_foley_textura/"
RACHA=F+"gen_axe_chops_and_splits_a_wood_log.mp3"
CATA=F+"gen_a_wooden_catapult_releasing_creak_thump.mp3"
FOGO=F+"gen_flames_igniting_with_a_sudden_fire_whoosh.mp3"
CORDA=F+"gen_a_thick_rope_being_pulled_tight_then_released_on_a.mp3"
def c(em,clipe,inicio,alvo,zoom,parte,sens,func,enq,**k):
    d={"em":em,"clipe":clipe,"inicio":inicio,"alvo":alvo,"zoom":zoom,"_parte":parte,"_sensacao":sens,"_funcao":func,"_enquadramento":enq,
       "foley":"floresta_dia","som_original":False,"revisao":"manual","_sujeito":True}
    d.update(k); d["zoom"]=[zoom[0],round(max(zoom[1],zoom[0]+.13),2)]; return d
def s(arq,db,dur,desc,em,no): return [{"arquivo":arq,"db":db,"dur":dur,"desc":desc,"em":em,"no_clipe":no}]
cenas=[
 c("Esse maluco","treb.mp4",2.56,[.45,.37],[1.28,1.41],"GANCHO","espanto","REAL: a catapulta dispara a tora por cima dele e o machado racha no ar (ÁPICE VISÍVEL: sim)","AÇÃO: a pessoa, a catapulta e a tora no alto (centro = a tora)",_choque="perigo",
   sfx_cena=s(CATA,-8,1.2,"a wooden creak and thump","maluco",2.6)),
 c("pra jogar","treino.mp4",5.03,[.5,.45],[1.0,1.13],"GANCHO","susto","REAL: pela visão dele, a tora vem na cara e abre no meio (ÁPICE VISÍVEL: sim)","AÇÃO: a tora chegando (centro = a tora)",_choque="perigo",
   sfx_cena=s(RACHA,-6,1.0,"chopping wood with an axe","mesmo.",5.72)),
 c("Um peso","treino.mp4",2.52,[.42,.4],[1.12,1.25],"INÍCIO","curiosidade","REAL: de perto, a gaiola de pesos desce e o braço sobe","AÇÃO: a gaiola de pesos caindo (centro = a gaiola)",seta=[540,690,60],legenda_y=1180,
   sfx_cena=s(CATA,-9,1.2,"a wooden creak and thump","cai",2.7)),
 c("e a tora","catapulta.mp4",2.35,[.62,.6],[1.3,1.43],"INÍCIO","descoberta","REAL: o braço da catapulta gira inteiro","AÇÃO: a catapulta girando (centro = o braço)",trecho_conferido="olhado quadro a quadro 29/12: sem corte, é o braço girando"),
 c("Ele tem","treb.mp4",0.0,[.42,.5],[1.5,1.63],"INÍCIO","tensão","REAL: de capacete e machado na mão, esperando o tiro","AÇÃO: a pessoa de frente pra catapulta (centro = a pessoa)",_choque="perigo"),
 c("pra acertar","tora.mp4",4.75,[.5,.64],[1.42,1.55],"INÍCIO","adrenalina","REAL: a tora desce rodando e o machado acerta na queda (ÁPICE VISÍVEL: sim)","AÇÃO: a tora e o machado (centro = o ponto da batida)",
   sfx_cena=s(RACHA,-7,1.0,"chopping wood with an axe","ar.",5.9)),
 c("O truque","tronco.mp4",1.2,[.5,.55],[1.0,1.13],"INÍCIO","curiosidade","APOIO: o tronco com o fio da madeira à mostra; o machado entra e ele se abre ao meio (ÁPICE VISÍVEL: sim)","CLOSE: o tronco se abrindo com o machado (centro = o tronco)",trecho_conferido="olhado quadro a quadro 29/12: sem corte, é movimento rápido",_sujeito=False,_choque="contraste"),
 c("é por","racha.mp4",2.95,[.5,.5],[1.0,1.13],"INÍCIO","satisfação","APOIO: a rachadura desce reta pelo fio e a madeira abre em duas (ÁPICE VISÍVEL: sim)","CLOSE: a rachadura abrindo, na ação (centro = a rachadura)",trecho_conferido="olhado quadro a quadro 29/12: sem corte, é movimento rápido",_sujeito=False,_choque="contraste",
   sfx_cena=s(RACHA,-6,1.0,"chopping wood with an axe","ela",3.7)),
 c("Mas a","bike.mp4",2.3,[.55,.52],[1.25,1.38],"MEIO","absurdo","REAL: vem de bicicleta com o machado na mão pra cima da tora","AÇÃO: a bicicleta chegando no toco (centro = a pessoa)",_choque="contradição"),
 c("Ele também","esquiva.mp4",0.15,[.6,.45],[1.12,1.25],"MEIO","riso","REAL: joga o corpo pra trás e as toras passam raspando, estilo Matrix","AÇÃO: a pessoa esquivando das toras (centro = a pessoa)",_choque="contradição"),
 c("pendurado","corda.mp4",0.95,[.58,.5],[1.2,1.33],"MEIO","espanto","REAL: pendurado na corda, no balanço, acerta a tora e ela abre no ar (ÁPICE VISÍVEL: sim)","AÇÃO: a pessoa no balanço e o machado na tora (centro = o ponto da batida)",_choque="perigo",
   sfx_cena=s(CORDA,-10,1.1,"rope stretching","pendurado",1.0)+s(RACHA,-6,1.0,"chopping wood with an axe","Tarzan,",2.88)),
 c("Se teu","fogao.mp4",0.15,[.5,.5],[1.0,1.13],"CTA","identificação","APOIO: a mão gira o botão e o fogo acende","AÇÃO: a mão no botão e a chama (centro = a mão)",suave_ok="mão, botão e chama em foco, conferidos no olho em 540x960; o resto é o fundo desfocado da lente",_sujeito=False,_choque="contraste",foley="cozinha",
   sfx_cena=s(FOGO,-12,1.0,"flames igniting","acende",0.5)),
 c("se inscreve","joelho.mp4",5.75,[.62,.55],[1.35,1.48],"CTA","respeito","REAL: o machado cai do alto, ele apara na tora e ajoelha, igual cavaleiro","AÇÃO: a pessoa ajoelhada com o machado (centro = a pessoa)"),
 c("porque","treino.mp4",0.0,[.55,.45],[1.0,1.13],"FINAL","expectativa","REAL: pela visão dele, machado na mão, a catapulta armada; emenda no gancho","AÇÃO: o machado e a catapulta (centro = o machado)"),
]
cfg={
 "formato":"cena_real",
 "fonte_viral":{"link":"https://www.tiktok.com/@tetonjuggler/video/7633254940344913165","views":5000000},
 "impacto_em":["Mas a catapulta"],
 "destaques":["catapulta","lenha","peso","tora","segundo","fio","abre","corda","Tarzan","botão"],
 "musica":"jogo_antigo/aventura_descoberta/pixelland_kevin_macleod.mp3",
 "cta":{"em":"se inscreve","texto":"🔔 SE INSCREVE"},"cta_tipo":"elogio","video_anterior":"vd079",
 "sujeito":{"nome":"o malabarista de machado (@tetonjuggler)","tipo":"pessoa"},
 "sujeito_real_fonte":"vídeos virais crus do TikTok do próprio autor (crédito na descrição)",
 "bruto_livre":["treb.mp4","treino.mp4","tora.mp4","corda.mp4","catapulta.mp4","bike.mp4","joelho.mp4","esquiva.mp4"],
 "sem_3d":"formato cena_real (repaginada, dono 29/12): só imagem real",
 "revisao_pt_ok":"revisor de português (Gemini) 29/12: 0 graves",
 "creditos_descricao":"Imagens (TikTok): @tetonjuggler. Apoio (Pexels): Kelly, E. Yorda, RDNE Stock project. Música: Pixelland, Kevin MacLeod (incompetech.com, CC BY 4.0). Sons: ElevenLabs.",
 "excecao_dono":{"bruto_de_terceiro":"BÍBLIA §0j ampliada 20/12: brutos virais crus do TikTok, transformados; áudio original desligado; crédito na descrição"},
 "visual_v2":True,"estetica":"exagero_limpo",
 "baloes":[],
 "som_v2":{"musica_alvo_db":-11,"whoosh_em":["Mas a","Se teu"],"sfx_passa_baixa":6500,"sfx_manter":["axe_chops@2,6,8,11"],"sfx_3d":[],"sfx_db":2,
           "transicao":{"sons":["pop_macio","clique_seco"],"repete":3,"db":-11}},
 "cenas":cenas}
json.dump(cfg,open("projetos/vd080/cenas.json","w"),ensure_ascii=False,indent=1)
