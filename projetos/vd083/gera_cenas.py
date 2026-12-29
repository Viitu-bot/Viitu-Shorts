import json,glob
def A(n): return [x for x in glob.glob("biblioteca_sfx/*/*.mp3") if n in x][0]
MOSQ=A("carabiner_snapping"); CLANG=A("single_loud_heavy_iron_clang"); RADIO=A("walkie_talkie"); VENTO=A("strong_gust_of_wind"); TRAVA=A("trava_metal_solta"); QUEDA=A("queda_vento"); HIDRA=A("hidraulico_grande"); CORDA=A("thick_rope_being_pulled_tight"); BRACO=A("braco_metal")
def c(em,clipe,inicio,alvo,zoom,parte,sens,func,enq,**k):
    d={"em":em,"clipe":clipe,"inicio":inicio,"alvo":alvo,"zoom":zoom,"_parte":parte,"_sensacao":sens,"_funcao":func,"_enquadramento":enq,
       "foley":"vento_calmo","som_original":False,"revisao":"manual","_sujeito":True,
       "trecho_conferido":"cada clipe olhado quadro a quadro 29/12: tomada contínua, é a câmera ou a pá se mexendo"}
    d.update(k); d["zoom"]=[zoom[0],round(max(zoom[1],zoom[0]+.13),2)]; return d
def s(arq,db,dur,desc,em,no): return [{"arquivo":arq,"db":db,"dur":dur,"desc":desc,"em":em,"no_clipe":no}]
cenas=[
 c("Tem um","miolo.mp4",1.5,[.45,.4],[1.12,1.25],"GANCHO","espanto","REAL: a câmera está dentro da pá; no meio da roda de pinos, a pessoa em pé no miolo aberto, com o chão lá embaixo (ÁPICE VISÍVEL: sim)","AÇÃO: a pessoa no meio do buraco, chegando perto (centro = a pessoa)",_choque="contradição",legenda_y=330,
   sfx_cena=s(MOSQ,-12,.7,"a metal clasp clicking shut","enfiado",2.1)),
 c("desse","gigante.mp4",0.2,[.5,.45],[1.0,1.13],"GANCHO","escala","APOIO: o cata-vento inteiro, de frente, girando: o miolo é aquele nó no centro","AÇÃO: as pás girando em volta do miolo (centro = o miolo)",_sujeito=False,_choque="contraste",
   sfx_cena=s(QUEDA,-14,1.2,"a fast whoosh","gigante.",1.0)),
 c("Uma pá","pa.mp4",0.4,[.45,.5],[1.0,1.13],"INÍCIO","ameaça","REAL: a pá sai da neblina com a boca cheia de pinos","AÇÃO: a boca da pá chegando (centro = a boca da pá)",_sujeito=False,_choque="perigo"),
 c("vem na","vem.mp4",0.9,[.5,.4],[1.08,1.21],"INÍCIO","aflição","REAL: visto de dentro do miolo, a pá cresce até tapar o céu, com a pessoa na beirada","AÇÃO: a pá fechando a janela em cima da pessoa (centro = a pessoa e a pá)",_choque="perigo",legenda_y=330),
 c("São dezenas","pinos.mp4",0.3,[.5,.55],[1.0,1.13],"INÍCIO","vertigem","REAL: a fileira de pinos de aço e, embaixo deles, só o chão distante","CLOSE: os pinos por cima do vazio (centro = os pinos)",_sujeito=False),
 c("cada um","furo.mp4",0.5,[.6,.6],[1.12,1.25],"INÍCIO","precisão","REAL: os pinos descem na direção dos furos do miolo","CLOSE: pinos e furos frente a frente (centro = os furos)",seta=[[.3,625,1440,12],[.4,625,1405,12],[.6,625,1330,12],[.8,630,1265,12],[1.0,628,1240,12],[1.2,625,1165,12],[1.4,625,1135,12]],seta_atraso=.3,
   sfx_cena=s(CLANG,-14,1.0,"a loud metal clang","furo",1.4)),
 c("O guindaste","guindaste.mp4",0.5,[.5,.45],[1.0,1.13],"INÍCIO","peso","REAL: a pá inteira pendurada no gancho do guindaste","AÇÃO: o gancho segurando a pá (centro = o gancho)",_sujeito=False,
   sfx_cena=s(HIDRA,-14,1.0,"a hydraulic machine","segura,",1.1)),
 c("quem mira","radio.mp4",0.4,[.55,.5],[1.05,1.18],"INÍCIO","controle","REAL: a mão dele com o microfone do rádio, falando com o guindaste enquanto os pinos passam","CLOSE: a mão com o rádio na frente dos pinos (centro = a mão)",
   sfx_cena=s(RADIO,-13,.8,"walkie talkie beep","rádio",1.7)),
 c("E pro","anel.mp4",0.3,[.5,.45],[1.0,1.13],"MEIO","instabilidade","REAL: a boca da pá balança de um lado pro outro em cima da mata","AÇÃO: a pá balançando no vento (centro = a boca da pá)",_sujeito=False,_choque="perigo"),
 c("tem gente","embaixo.mp4",0.35,[.5,.5],[1.0,1.13],"MEIO","vertigem","REAL: a mão dele aponta para o chão, com a obra minúscula lá embaixo","AÇÃO: a mão apontando para o chão (centro = a mão e a obra)",_choque="contraste"),
 c("segurando","corda.mp4",0.2,[.45,.62],[1.12,1.25],"MEIO","descoberta","REAL: a corda pendurada embaixo da boca da pá, descendo na direção do chão","CLOSE: a corda presa na pá (centro = a corda)",_sujeito=False,seta=[600,1150,60],
   sfx_cena=s(CORDA,-12,1.0,"rope stretching","corda,",0.95)),
 c("feito","pipa.mp4",0.2,[.5,.5],[1.0,1.13],"MEIO","riso","APOIO: a pipa no céu, a comparação de boteco","AÇÃO: a pipa balançando no vento (centro = a pipa)",_sujeito=False,_choque="contraste",legenda_y=1180),
 c("Mas se","aperta.mp4",0.9,[.45,.4],[1.12,1.25],"MEIO","susto","REAL: a pá sai do lugar e vem de lado pra cima da pessoa","AÇÃO: a pá torta em cima da pessoa (centro = a pessoa e a pá)",_choque="perigo",legenda_y=1240,
   sfx_cena=s(VENTO,-13,1.3,"wind blowing","vento",1.2)),
 c("para tudo","para.mp4",0.45,[.5,.55],[1.0,1.13],"MEIO","tensão","REAL: as duas mãos dele agarradas nos pinos","CLOSE: as mãos segurando (centro = as mãos)",
   sfx_cena=s(BRACO,-12,.7,"metal clanking","para",0.5)),
 c("E ele","cara.mp4",0.4,[.5,.42],[1.12,1.25],"MEIO","agonia","REAL: a pessoa sentada na beirada, com a boca da pá a um palmo do rosto","AÇÃO: a pessoa sentada e a pá tapando tudo (centro = a pessoa)",_choque="contradição",legenda_y=600),
 c("Botava","dedo.mp4",0.2,[.5,.6],[1.05,1.18],"CTA","nervoso","REAL: a mão dele entra no vão entre os pinos e o miolo","CLOSE: a mão no meio dos pinos (centro = a mão)",_choque="perigo",
   sfx_cena=s(MOSQ,-12,.7,"a metal clasp clicking shut","dedo",0.8)),
 c("Comenta","comenta.mp4",0.5,[.55,.69],[1.5,1.63],"CTA","respeito","REAL: a pessoa se estica com o braço pra fora, no meio da roda de pinos","AÇÃO: a pessoa esticada, vista de dentro da pá (centro = a pessoa)",legenda_y=400),
 c("porque","fecha.mp4",0.3,[.5,.5],[1.0,1.13],"FINAL","expectativa","REAL: a boca da pá passando em cima do campo; emenda no gancho","AÇÃO: a boca da pá passando (centro = a boca da pá)",_sujeito=False),
]
cfg={
 "formato":"cena_real",
 "fonte_viral":{"link":"https://www.tiktok.com/@hearn_man/video/7693500044103666975","views":20700000},
 "impacto_em":["Mas se"],
 "destaques":["miolo","gigante","setenta","dezenas","furo","guindaste","rádio","corda","pipa","vento","cara","dedo"],
 "musica":"jogo_antigo/acao/fase3_subspaceaudio.mp3",
 "cta":{"em":"vão","texto":"💬 COMENTA"},"cta_tipo":"pergunta","video_anterior":"vd082",
 "sujeito":{"nome":"o montador de cata-vento dentro do miolo (@hearn_man)","tipo":"pessoa"},
 "sujeito_real_fonte":"vídeos virais do TikTok do próprio montador (crédito na descrição)",
 "bruto_livre":["miolo.mp4","pa.mp4","vem.mp4","pinos.mp4","furo.mp4","guindaste.mp4","radio.mp4","anel.mp4","embaixo.mp4","corda.mp4","aperta.mp4","para.mp4","cara.mp4","dedo.mp4","comenta.mp4","fecha.mp4"],
 "sem_3d":"formato cena_real (repaginada, dono 29/12): só imagem real",
 "revisao_pt_ok":"revisor de português (Gemini) 29/12: 0 graves",
 "creditos_descricao":"Imagens (TikTok): @hearn_man. Apoio (Pexels): Shafiq, Sapol Churanon. Música: It Takes a Hero, Zane Little (CC0). Sons: ElevenLabs.",
 "excecao_dono":{"bruto_de_terceiro":"BÍBLIA §0j ampliada 20/12: brutos virais crus do TikTok, transformados; áudio original desligado; crédito na descrição"},
 "visual_v2":True,"estetica":"exagero_limpo",
 "baloes":[],
 "area_livre_ok":[{"de":4.8,"ate":6.1,"motivo":"fileira de parafusos do cubo, não é letra (olhado em 29/12)"},{"de":16.6,"ate":17.9,"motivo":"fileira de parafusos do cubo, não é letra (olhado em 29/12)"},{"de":18.6,"ate":21.0,"motivo":"fileira de parafusos do cubo, não é letra (olhado em 29/12)"}],
 "som_v2":{"musica_alvo_db":-12,"musica_grave_db":-8,"whoosh_em":["Mas se","Botava"],"sfx_passa_baixa":6500,"sfx_manter":["carabiner@1,16","iron_clang@6","walkie_talkie@8","strong_gust@13"],"sfx_3d":[],"sfx_db":-2,
           "transicao":{"sons":["pop_macio","clique_seco"],"repete":3,"db":-11}},
 "cenas":cenas}
json.dump(cfg,open("projetos/vd083/cenas.json","w"),ensure_ascii=False,indent=1)
