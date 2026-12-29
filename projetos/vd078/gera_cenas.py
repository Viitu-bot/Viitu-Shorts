import json
RANGE="biblioteca_sfx/03_foley_textura/gen_old_wooden_floor_board_creaking_pried_up.mp3"
BATE="biblioteca_sfx/03_foley_textura/batida_seca_madeira.mp3"
PASSO="biblioteca_sfx/03_foley_textura/gen_quick_footsteps_hopping_on_a_concrete_floor.mp3"
def c(em,clipe,inicio,alvo,zoom,parte,sens,func,enq,**k):
    d={"em":em,"clipe":clipe,"inicio":inicio,"alvo":alvo,"zoom":zoom,"_parte":parte,"_sensacao":sens,"_funcao":func,"_enquadramento":enq,
       "foley":"vento_calmo","som_original":False,"revisao":"manual","_sujeito":True}
    d.update(k); d["zoom"]=[zoom[0],round(max(zoom[1],zoom[0]+.13),2)]; return d
def s(arq,db,dur,desc,em,no): return [{"arquivo":arq,"db":db,"dur":dur,"desc":desc,"em":em,"no_clipe":no}]
cenas=[
 c("Esse maluco","esc99.mp4",2.45,[.62,.62],[1.22,1.3],"GANCHO","espanto","REAL: agachado, arrancando a ponta da escada do chão (ÁPICE VISÍVEL: sim)","AÇÃO: a pessoa e a ponta da escada (centro = as mãos)",_choque="contraste",
   sfx_cena=s(RANGE,-9,1.2,"wood creaking","levanta",2.9)),
 c("uma escada","esc03b.mp4",2.2,[.35,.5],[1.0,1.12],"GANCHO","adrenalina","REAL: a escada inteira passando por cima da cabeça","AÇÃO: a escada inteira no quadro (centro = os braços erguidos)",_choque="contraste",
   sfx_cena=s(RANGE,-12,1.0,"wood creaking","inteira,",2.6)),
 c("sozinho.","esc19.mp4",0.9,[.4,.55],[1.0,1.1],"GANCHO","absurdo","REAL: a escada gigante, três vezes a altura da pessoa, sem mais ninguém na sala","AÇÃO: a pessoa pequena ao lado da escada (centro = a escada)",_choque="contraste"),
 c("O manual","esc50.mp4",5.2,[.35,.6],[1.2,1.32],"INÍCIO","respeito","REAL: subindo a ponta do chão até a cintura, o que o manual manda fazer com guincho","AÇÃO: a pessoa puxando (centro = os braços)",
   sfx_cena=s(RANGE,-11,1.2,"wood creaking","guincho,",6.3)),
 c("ou no","esc09.mp4",3.0,[.4,.5],[1.0,1.1],"INÍCIO","absurdo","REAL: outra escada gigante, e só uma pessoa empurrando","AÇÃO: a pessoa sozinha e o vazio em volta (centro = a escada)"),
 c("O truque:","esc19.mp4",6.0,[.4,.75],[1.5,1.56],"INÍCIO","curiosidade","REAL: só as pernas aparecendo debaixo da escada","CLOSE: as pernas embaixo, na ação (centro = as pernas)"),
 c("o pé","esc02.mp4",4.05,[.35,.58],[1.12,1.2],"INÍCIO","descoberta","REAL: o pé da escada fica encostado no chão enquanto a ponta sobe","CLOSE: o pé da escada no chão, na ação, com a seta (centro = o pé da escada)",seta=[132,1080,70],
   sfx_cena=s(RANGE,-12,1.2,"wood creaking","chão.",5.2)),
 c("Ele ergue","esc03.mp4",0.5,[.45,.62],[1.2,1.3],"INÍCIO","força","REAL: de perto, erguendo só a ponta","AÇÃO: a pessoa e a ponta (centro = as mãos)",
   sfx_cena=s(RANGE,-11,1.0,"wood creaking","ergue",0.7)),
 c("e vai","esc75.mp4",1.75,[.4,.5],[1.1,1.2],"INÍCIO","tensão","REAL: entrando por baixo, com os braços pra cima","AÇÃO: a pessoa entrando embaixo (centro = a pessoa)"),
 c("Mas teve","lisa_escorrega.mp4",0.35,[.4,.52],[1.0,1.08],"MEIO","susto","REAL: a escada escorrega e desce em cima da pessoa (ÁPICE VISÍVEL: sim)","AÇÃO: a escada descendo (centro = a escada)",_choque="perigo",
   sfx_cena=s(RANGE,-6,1.4,"wood creaking","escorregava,",0.9)),
 c("e ele","lisa_30s.mp4",0.05,[.42,.62],[1.12,1.2],"MEIO","aflição","REAL: acelerado, meio minuto embaixo da escada, só as pernas de fora","AÇÃO: as pernas se mexendo embaixo (centro = as pernas)",_choque="perigo"),
 c("E quando","esc50.mp4",13.1,[.55,.45],[1.0,1.12],"MEIO","alívio","REAL: a ponta entra no buraco do teto","AÇÃO: a escada encaixando (centro = o topo da escada)",
   sfx_cena=s(BATE,-7,.8,"heavy thud","teto,",13.9)),
 c("ainda tira","esc99.mp4",19.2,[.72,.62],[1.35,1.5],"MEIO","riso","REAL: de braço forte pra câmera","ROSTO: a pose (centro = o rosto)",legenda_y=1230),
 c("Se você","sofa.mp4",1.9,[.45,.5],[1.0,1.1],"CTA","identificação","APOIO: a mesma pegada, só que no sofá da sala","AÇÃO: a pessoa erguendo a ponta do sofá (centro = as mãos)",_sujeito=False,_choque="contraste",revisao="manual",
   sfx_cena=s(RANGE,-12,1.0,"wood creaking","sofreu",2.4)),
 c("se inscreve","esc19.mp4",32.6,[.32,.62],[1.1,1.2],"CTA","respeito","REAL: a pose embaixo da escada gigante já de pé","AÇÃO: a pessoa e a escada (centro = a pessoa)"),
 c("porque","esc50.mp4",0.0,[.35,.6],[1.1,1.18],"FINAL","expectativa","REAL: indo buscar a próxima escada, emenda no gancho","AÇÃO: a pessoa chegando na escada (centro = a pessoa)",
   sfx_cena=s(PASSO,-9,.6,"footsteps on concrete","porque",0.05)),
]
cfg={
 "formato":"cena_real",
 "fonte_viral":{"link":"https://www.tiktok.com/@mattmanofficial/video/7697542357129907488","views":9900000},
 "impacto_em":["Mas teve"],
 "destaques":["escada","sozinho","guincho","chão","ponta","escorregava","minuto","teto","sofá"],
 "musica":"jogo_antigo/animado_humor/c64_animado_skrjablin.mp3",
 "cta":{"em":"se inscreve","texto":"🔔 SE INSCREVE"},"cta_tipo":"elogio","video_anterior":"vd057_rede_pesca",
 "sujeito":{"nome":"o instalador de escadas Matt (@mattmanofficial)","tipo":"pessoa"},
 "sujeito_real_fonte":"vídeos virais crus do TikTok do próprio autor (crédito na descrição)",
 "bruto_livre":["esc99.mp4","esc75.mp4","esc50.mp4","esc19.mp4","esc09.mp4","esc02.mp4","esc03.mp4","esc03b.mp4","lisa_escorrega.mp4","lisa_30s.mp4"],
 "_nota_resolucao":"lisa_escorrega e lisa_30s: o TikTok só entrega este vídeo em 576x1024; ampliado para 1080x1920 (Lanczos). É a única filmagem do escorregão.",
 "sem_3d":"formato cena_real (repaginada, dono 29/12): só imagem real",
 "revisao_pt_ok":"revisor de português (Gemini) 29/12: 0 graves",
 "creditos_descricao":"Imagens (TikTok): @mattmanofficial. Apoio (Pexels): RDNE Stock project. Música: Skrjablin (CC0). Sons: ElevenLabs. Fatos: manual de montagem De Vries Trappen; OpenStax (alavanca).",
 "excecao_dono":{"bruto_de_terceiro":"BÍBLIA §0j ampliada 20/12: brutos virais crus do TikTok, transformados; áudio original desligado; crédito na descrição"},
 "visual_v2":True,"estetica":"exagero_limpo",
 "baloes":[{"tipo":"fato","em":"mínimo duas","dur":1.6,"data":"MANUAL DE MONTAGEM","titulo":"no mínimo 2","y":1290,"legenda_y":560},
           {"tipo":"fato","em":"aguentou meio","dur":1.2,"data":"EMBAIXO DELA","titulo":"30 segundos","y":1330,"legenda_y":560}],
 "som_v2":{"musica_alvo_db":-11,"whoosh_em":["Mas teve","Se você"],"sfx_passa_baixa":6500,"sfx_manter":[],"sfx_3d":[],"sfx_db":2,
           "transicao":{"sons":["pop_macio","clique_seco"],"repete":3,"db":-11}},
 "cenas":cenas}
json.dump(cfg,open("projetos/vd078/cenas.json","w"),ensure_ascii=False,indent=1)
