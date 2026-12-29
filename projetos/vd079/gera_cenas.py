import json
F="biblioteca_sfx/03_foley_textura/"
RANGE=F+"gen_a_metal_suspension_bridge_creaking_and_rattling_in_stro.mp3"
HIDRA=F+"hidraulico_grande.mp3"
ARRASTA=F+"gen_metal_brake_shoes_grinding_hard_against_a_steel_rail_w.mp3"
BATE=F+"trava_metal_solta.mp3"
def c(em,clipe,inicio,alvo,zoom,parte,sens,func,enq,**k):
    d={"em":em,"clipe":clipe,"inicio":inicio,"alvo":alvo,"zoom":zoom,"_parte":parte,"_sensacao":sens,"_funcao":func,"_enquadramento":enq,
       "foley":"vento_calmo","som_original":False,"revisao":"manual","_sujeito":True}
    d.update(k); d["zoom"]=[zoom[0],round(max(zoom[1],zoom[0]+.13),2)]; return d
def s(arq,db,dur,desc,em,no): return [{"arquivo":arq,"db":db,"dur":dur,"desc":desc,"em":em,"no_clipe":no}]
cenas=[
 c("Esse maluco","tel_ext.mp4",5.45,[.4,.42],[1.0,1.13],"GANCHO","espanto","REAL: a escavadeira inclinada em cima das vigas, no alto do prédio (ÁPICE VISÍVEL: sim)","AÇÃO: a máquina e o operador (centro = a máquina)",_choque="contraste",
   trecho_conferido="olhado quadro a quadro 29/12: sem corte, é a câmera chegando perto depressa",
   sfx_cena=s(RANGE,-9,1.4,"metal bridge creaking","sobe",6.1)),
 c("dirigindo","tel_lado.mp4",4.0,[.25,.5],[1.35,1.45],"GANCHO","absurdo","REAL: de óculos escuros, dirigindo com a máquina empinada","AÇÃO: o operador e a cabine (centro = o operador)",_choque="contraste",legenda_y=300,
   sfx_cena=s(HIDRA,-14,1.2,"a big hydraulic piston pushing","escavadeira.",5.1)),
 c("São quase","tel_ext.mp4",1.5,[.33,.31],[1.55,1.68],"INÍCIO","respeito","REAL: vista da rua, a máquina inteira pendurada entre o chão e o telhado","AÇÃO: a máquina lá em cima, em cima das vigas (centro = a máquina)"),
 c("em cima","conv_pov.mp4",11.6,[.5,.45],[1.0,1.1],"INÍCIO","vertigem","REAL: do banco do operador, só as duas vigas e o buraco","AÇÃO: as duas vigas (centro = o vão entre elas)",_choque="perigo",
   sfx_cena=s(RANGE,-11,1.3,"metal bridge creaking","duas",12.1)),
 c("Se a","tel_lado.mp4",6.55,[.3,.6],[1.75,1.85],"INÍCIO","tensão","REAL: de perto, a esteira rodando em cima da viga","CLOSE: a esteira na viga (centro = a esteira)",seta=[560,1090,60],
   sfx_cena=s(ARRASTA,-12,1.0,"metal grinding screech","patinar,",6.8)),
 c("é ladeira","conv_ext.mp4",10.2,[.42,.5],[1.1,1.22],"INÍCIO","medo","REAL: a mesma máquina pendurada numa rampa de vigas, com o buraco embaixo","AÇÃO: a máquina na ladeira (centro = a máquina)",_choque="perigo",
   trecho_conferido="olhado quadro a quadro 29/12: sem corte, é a câmera virando"),
 c("O truque","tel_lado.mp4",12.4,[.5,.28],[1.3,1.4],"INÍCIO","curiosidade","REAL: o braço da máquina esticado por cima da beirada","AÇÃO: o braço (centro = o braço)",
   sfx_cena=s(HIDRA,-10,1.3,"a big hydraulic piston pushing","braço:",13.0)),
 c("ele passa","tel_lado.mp4",9.05,[.615,.385],[1.3,1.43],"INÍCIO","descoberta","REAL: a ponta do braço passa da beirada, dobra por cima do cano e segura no telhado (ÁPICE VISÍVEL: sim)","CLOSE: a ponta do braço enganchando, na ação (centro = a ponta)",seta=[800,740,70],seta_auto={"atraso":1.1},
   sfx_cena=s(BATE,-8,.7,"a heavy metal clunk","engancha",10.2)),
 c("e puxa","tel_lado.mp4",15.3,[.42,.5],[1.05,1.15],"INÍCIO","força","REAL: a máquina subindo a viga, puxada pelo próprio braço","AÇÃO: a máquina inteira subindo (centro = a cabine)",legenda_y=300,
   sfx_cena=s(HIDRA,-11,1.1,"a big hydraulic piston pushing","puxa",15.6)),
 c("Mas subir","tel_fim.mp4",5.2,[.5,.55],[1.0,1.12],"MEIO","alívio","REAL: do banco, chegando no telhado","AÇÃO: o braço apoiado no telhado (centro = o telhado)"),
 c("Teve dia","rol_pov.mp4",3.6,[.5,.5],[1.0,1.12],"MEIO","susto","REAL: de dentro da cabine, olhando pra baixo","AÇÃO: a cabine apontada pro buraco (centro = o braço)",_choque="perigo",
   sfx_cena=s(RANGE,-9,1.2,"metal bridge creaking","desceu",4.3)),
 c("escada rolante.","rol_ext.mp4",9.2,[.5,.42],[1.75,1.95],"MEIO","absurdo","REAL: a escavadeira descendo a escada rolante (ÁPICE VISÍVEL: sim)","AÇÃO: a máquina na escada rolante (centro = a máquina)",legenda_y=300,_choque="contradição",
   sfx_cena=s(BATE,-6,.8,"a heavy metal clunk","rolante.",9.7)),
 c("Por quanto","tel_pov.mp4",2.4,[.5,.6],[1.0,1.13],"CTA","identificação","REAL: no lugar do operador, com os pés pendurados","AÇÃO: as pernas e as alavancas (centro = as alavancas)",_choque="perigo"),
 c("Comenta","tel_ext.mp4",8.0,[.45,.42],[1.0,1.13],"FINAL","expectativa","REAL: a câmera abre e mostra a altura; emenda no gancho","AÇÃO: a máquina lá no alto do prédio (centro = a máquina)"),
]
cfg={
 "formato":"cena_real",
 "fonte_viral":{"link":"https://www.tiktok.com/@mr.demo.nyc/video/7703203994696535327","views":3800000},
 "impacto_em":["Mas subir"],
 "destaques":["telhado","escavadeira","toneladas","vigas","patinar","braço","engancha","puxa","rolante"],
 "musica":"jogo_antigo/animado_humor/polka_pixel_kevin_macleod.mp3",
 "cta":{"em":"pilotava","texto":"💬 COMENTA"},"cta_tipo":"pergunta","video_anterior":"vd078",
 "sujeito":{"nome":"o operador de demolição Mr. Demo (@mr.demo.nyc)","tipo":"pessoa"},
 "sujeito_real_fonte":"vídeos virais crus do TikTok do próprio autor (crédito na descrição)",
 "bruto_livre":["tel_ext.mp4","tel_lado.mp4","tel_pov.mp4","tel_fim.mp4","conv_pov.mp4","conv_ext.mp4","rol_pov.mp4","rol_ext.mp4"],
 "sem_3d":"formato cena_real (repaginada, dono 29/12): só imagem real",
 "revisao_pt_ok":"revisor de português (Gemini) 29/12: 0 graves",
 "creditos_descricao":"Imagens (TikTok): @mr.demo.nyc. Música: Pixel Peeker Polka – faster, Kevin MacLeod (incompetech.com, CC BY 4.0). Sons: ElevenLabs. Fatos: ficha técnica e manual da Takeuchi (TB216, TB014/TB016).",
 "excecao_dono":{"bruto_de_terceiro":"BÍBLIA §0j ampliada 20/12: brutos virais crus do TikTok, transformados; áudio original desligado; crédito na descrição"},
 "visual_v2":True,"estetica":"exagero_limpo",
 "baloes":[],
 "som_v2":{"musica_alvo_db":-11,"whoosh_em":["Mas subir","Por quanto"],"sfx_passa_baixa":6500,"sfx_manter":["metal_suspension_bridge@1,11","trava_metal_solta@8"],"sfx_3d":[],"sfx_db":2,
           "transicao":{"sons":["pop_macio","clique_seco"],"repete":3,"db":-11}},
 "cenas":cenas}
json.dump(cfg,open("projetos/vd079/cenas.json","w"),ensure_ascii=False,indent=1)
