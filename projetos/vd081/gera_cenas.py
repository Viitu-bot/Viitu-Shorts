import json
F="biblioteca_sfx/03_foley_textura/"
FOGO=F+"gen_flames_igniting_with_a_sudden_fire_whoosh.mp3"
TORA=F+"batida_seca_madeira.mp3"
CREPITA=F+"gen_fire_crackling_and_roaring_inside_a_room.mp3"
RASPA=F+"gen_steel_strip_dragged_scraping_on_concrete_floor.mp3"
CHIA=F+"gen_heated_metal_press_sizzling_soft_hiss_of_hot_rubbe.mp3"
def c(em,clipe,inicio,alvo,zoom,parte,sens,func,enq,**k):
    d={"em":em,"clipe":clipe,"inicio":inicio,"alvo":alvo,"zoom":zoom,"_parte":parte,"_sensacao":sens,"_funcao":func,"_enquadramento":enq,
       "foley":"vento_calmo","som_original":False,"revisao":"manual","_sujeito":True,
       "trecho_conferido":"cortes de cada clipe medidos quadro a quadro 29/12 (azul 1,03/2,97/5,2 · chinelo 3,47/5,0/6,47/7,63 · tora 1,17/3,33 · brasa 1,8 · dentro 0,87); cada trecho cai inteiro numa tomada só"}
    d.update(k); d["zoom"]=[zoom[0],round(max(zoom[1],zoom[0]+.13),2)]; return d
def s(arq,db,dur,desc,em,no): return [{"arquivo":arq,"db":db,"dur":dur,"desc":desc,"em":em,"no_clipe":no}]
cenas=[
 c("Esse cara","azul.mp4",3.0,[.55,.55],[1.0,1.13],"GANCHO","espanto","REAL: de chinelo, ele joga um pedaço de tronco enorme no buraco em brasa aberto no chão (ÁPICE VISÍVEL: sim)","AÇÃO: a pessoa, a tora e o buraco em chamas (centro = a tora)",_choque="contraste",
   sfx_cena=s(TORA,-8,.8,"heavy thud","trabalha",3.85)),
 c("cima do","chinelo.mp4",6.52,[.34,.62],[1.25,1.38],"GANCHO","absurdo","REAL: o pé de chinelo a um palmo do buraco pegando fogo","CLOSE: o chinelo do lado do fogo (centro = o chinelo)",_choque="contradição",seta=[200,1495,60],legenda_y=520),
 c("Embaixo","azul.mp4",0.0,[.55,.45],[1.12,1.25],"INÍCIO","susto","REAL: a labareda sobe do chão do lado da perna dele","AÇÃO: a pessoa e a labareda (centro = o fogo)",_choque="perigo",
   sfx_cena=s(FOGO,-9,.9,"flames igniting","dele",0.3)),
 c("um forno","dentro.mp4",0.95,[.5,.45],[1.0,1.13],"INÍCIO","curiosidade","REAL: por dentro do buraco, a câmara do forno cheia de fogo","AÇÃO: o fogo lá dentro (centro = as chamas)",_sujeito=False,_choque="perigo",
   sfx_cena=s(CREPITA,-14,1.2,"fire crackling","forno",1.1)),
 c("a mais","branco.mp4",0.1,[.45,.55],[1.25,1.38],"INÍCIO","tensão","REAL: de perto, o buraco quase branco de tão quente","CLOSE: o buraco branco de calor (centro = o buraco)",_sujeito=False,_choque="perigo"),
 c("Ele abre","abre.mp4",0.95,[.5,.6],[1.3,1.43],"INÍCIO","curiosidade","REAL: o gancho puxa o tijolo e o fogo aparece no chão","CLOSE: o tijolo saindo do lugar (centro = o buraco abrindo)",
   sfx_cena=s(RASPA,-11,.8,"metal scraping on concrete","abre",1.2)),
 c("uma tora","chinelo.mp4",3.5,[.5,.5],[1.05,1.18],"INÍCIO","adrenalina","REAL: ele enfia a tora inteira de pé no buraco e ela some no fogo (ÁPICE VISÍVEL: sim)","AÇÃO: a pessoa e a tora entrando (centro = a tora)",_choque="perigo",
   sfx_cena=s(TORA,-7,.8,"heavy thud","tora",4.05)),
 c("Só uma","tampa.mp4",8.7,[.5,.5],[1.15,1.28],"INÍCIO","descoberta","REAL: os tijolos fecham o buraco, um por um (ÁPICE VISÍVEL: sim)","CLOSE: o tijolo tampando o fogo, na ação (centro = os tijolos)",_sujeito=False,_choque="contraste",seta=[640,1110,70],seta_auto={"atraso":.5}),
 c("separa","tora.mp4",3.38,[.42,.62],[1.12,1.25],"INÍCIO","aflição","REAL: o chinelo encostado na tora que ele empurra pro fogo","CLOSE: o pé de chinelo e a tora (centro = o pé)"),
 c("Mas a","brasa.mp4",1.95,[.55,.45],[1.0,1.13],"MEIO","espanto","REAL: os tijolos da tampa com o fogo vazando pelas frestas","CLOSE: a fresta em brasa entre os tijolos (centro = a brasa)",_sujeito=False,_choque="contradição",
   sfx_cena=s(CHIA,-11,1.0,"sizzling","esquenta.",3.1)),
 c("Na Índia,","india.mp4",0.3,[.55,.45],[1.0,1.13],"MEIO","respeito","APOIO: trabalhador de olaria na Índia sobe a pilha de tijolos com o cesto na cabeça","AÇÃO: a pessoa subindo a escada (centro = a pessoa)",legenda_y=1150,_sujeito=False,_choque="contraste"),
 c("chinelo de","tamanco.mp4",0.2,[.5,.7],[1.0,1.13],"MEIO","riso","APOIO: o tamanco de madeira balançando no pé","CLOSE: o tamanco e a sola de madeira (centro = o tamanco)",_sujeito=False,_choque="contradição",
   suave_ok="tamanco liso e vermelho, em foco no olho em 540x960; pouca textura, não é borrado"),
 c("Tu aguenta","areia.mp4",0.1,[.45,.62],[1.0,1.13],"CTA","identificação","APOIO: pés descalços na areia quente da praia","AÇÃO: os pés pisando na areia (centro = os pés)",_sujeito=False,_choque="contraste",
   suave_ok="areia lisa, pés em foco no olho; pouca textura, não é borrado"),
 c("Comenta","anda.mp4",0.0,[.5,.5],[1.1,1.23],"FINAL","expectativa","REAL: outro trabalhador segura a tora em pé em cima do buraco e solta; emenda no gancho","AÇÃO: a pessoa soltando a tora (centro = a tora)",
   sfx_cena=s(TORA,-10,.7,"heavy thud","porque",0.85)),
]
cfg={
 "formato":"cena_real",
 "fonte_viral":{"link":"https://www.tiktok.com/@thebrickinferno/video/7696495083343858958","views":4200000},
 "impacto_em":["Mas a tampa"],
 "destaques":["chinelo","fogo","forno","mil","tora","tampa","esquenta","madeira","areia"],
 "musica":"jogo_antigo/tensao_perigo/complexo_mecanico_hydrogene.mp3",
 "cta":{"em":"praia","texto":"💬 COMENTA"},"cta_tipo":"pergunta","video_anterior":"vd080",
 "sujeito":{"nome":"os foguistas do forno de tijolo (@thebrickinferno)","tipo":"pessoa"},
 "sujeito_real_fonte":"vídeos virais crus do TikTok (crédito na descrição)",
 "bruto_livre":["azul.mp4","chinelo.mp4","dentro.mp4","branco.mp4","abre.mp4","tampa.mp4","tora.mp4","brasa.mp4","anda.mp4"],
 "sem_3d":"formato cena_real (repaginada, dono 29/12): só imagem real",
 "revisao_pt_ok":"revisor de português (Gemini) 29/12: 0 graves",
 "creditos_descricao":"Imagens (TikTok): @thebrickinferno. Apoio (Pexels): tejinder ladi photography, Kindel Media, Pixabay. Música: complexo mecânico, HydroGene (CC0). Sons: ElevenLabs.",
 "excecao_dono":{"bruto_de_terceiro":"BÍBLIA §0j ampliada 20/12: brutos virais crus do TikTok, transformados; áudio original desligado; crédito na descrição"},
 "visual_v2":True,"estetica":"exagero_limpo",
 "area_livre_ok":[{"de":9.0,"ate":10.8,"motivo":"marca gravada no tijolo da filmagem, olhada em 29/12; não é letreiro nosso"}],
 "baloes":[],
 "som_v2":{"musica_alvo_db":-11,"whoosh_em":["Mas a","Tu aguenta"],"sfx_passa_baixa":6500,"sfx_manter":["batida_seca_madeira@1,7","flames_igniting@3"],"sfx_3d":[],"sfx_db":2,
           "transicao":{"sons":["pop_macio","clique_seco"],"repete":3,"db":-11}},
 "cenas":cenas}
json.dump(cfg,open("projetos/vd081/cenas.json","w"),ensure_ascii=False,indent=1)
