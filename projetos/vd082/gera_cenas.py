import json
F="biblioteca_sfx/03_foley_textura/"
CAIXA=F+"gen_plastic_crate_stacked_dry_thunk.mp3"
GOLFE=F+"gen_golf_balls_rattling_in_a_wooden_tray.mp3"
CLANG=F+"gen_a_single_loud_heavy_iron_clang.mp3"
PESO=F+"gen_a_heavy_weight_slamming_down_with_a_deep_thud.mp3"
HIDRA=F+"hidraulico_grande.mp3"
def c(em,clipe,inicio,alvo,zoom,parte,sens,func,enq,**k):
    d={"em":em,"clipe":clipe,"inicio":inicio,"alvo":alvo,"zoom":zoom,"_parte":parte,"_sensacao":sens,"_funcao":func,"_enquadramento":enq,
       "foley":"vento_calmo","som_original":False,"revisao":"manual","_sujeito":True,
       "trecho_conferido":"cada clipe olhado quadro a quadro 29/12: tomada única, a câmera acompanha a máquina"}
    d.update(k); d["zoom"]=[zoom[0],round(max(zoom[1],zoom[0]+.13),2)]; return d
def s(arq,db,dur,desc,em,no): return [{"arquivo":arq,"db":db,"dur":dur,"desc":desc,"em":em,"no_clipe":no}]
cenas=[
 c("Tem gente","torre.mp4",25.6,[.45,.4],[1.0,1.13],"GANCHO","susto","REAL: a torre de engradados dobra e desaba do lado da empilhadeira, com o piloto na cabine (ÁPICE VISÍVEL: sim)","AÇÃO: a torre caindo e a pessoa na cabine (centro = o alto da torre)",_choque="contraste",
   sfx_cena=s(CAIXA,-8,.9,"plastic crate being stacked","gente",26.0)),
 c("Copa do","pista.mp4",18.9,[.5,.4],[1.0,1.13],"GANCHO","espanto","REAL: de perto, o piloto acelera com a arquibancada cheia atrás","AÇÃO: a pessoa dirigindo a empilhadeira (centro = o piloto)",_choque="contradição"),
 c("São mais","pista.mp4",25.75,[.45,.4],[1.0,1.13],"INÍCIO","alegria","REAL: o piloto sai correndo e pulando pra comemorar","AÇÃO: a pessoa comemorando (centro = o piloto)",legenda_y=1180),
 c("de onze","pista.mp4",0.1,[.45,.45],[1.0,1.13],"INÍCIO","respeito","REAL: a máquina sobe a rampa com o nome do campeonato mundial escrito","AÇÃO: a empilhadeira na rampa, no palco (centro = a máquina)",
   sfx_cena=s(HIDRA,-14,1.1,"a big hydraulic piston pushing","onze",0.4)),
 c("O cara","golfe.mp4",1.4,[.45,.5],[1.0,1.13],"INÍCIO","curiosidade","REAL: a empilhadeira vem de frente com a bandeja de bolinhas no garfo","AÇÃO: a máquina e a bandeja (centro = as bolinhas)",_choque="contraste",
   sfx_cena=s(HIDRA,-14,1.1,"a big hydraulic piston pushing","corre",1.7)),
 c("de golfe","bola.mp4",0.3,[.5,.35],[1.0,1.13],"INÍCIO","aflição","REAL: um tranco e as bolinhas pulam todas do pino (ÁPICE VISÍVEL: sim)","CLOSE: as bolinhas pulando (centro = as bolinhas)",_sujeito=False,_choque="contraste",legenda_y=1180,
   sfx_cena=s(GOLFE,-8,1.0,"marbles rattling","queda",1.78)),
 c("custa segundos.","juiz.mp4",0.7,[.5,.4],[1.0,1.13],"INÍCIO","tensão","REAL: o juiz levanta a bandeira vermelha e outro chega pra conferir","AÇÃO: as pessoas da arbitragem (centro = o juiz)",legenda_y=1180),
 c("Depois empilha","torre.mp4",0.2,[.4,.12],[1.45,1.58],"INÍCIO","curiosidade","REAL: o garfo encosta mais um engradado no topo","CLOSE: o engradado de cima entrando no lugar (centro = o engradado)",_sujeito=False,seta=[345,420,40],seta_ang=135,legenda_y=1180,
   sfx_cena=s(CAIXA,-9,.9,"plastic crate being stacked","empilha",0.6)),
 c("virar torre.","torre.mp4",5.0,[.5,.5],[1.0,1.13],"INÍCIO","vertigem","REAL: a câmera abre: a torre passa do teto da máquina, com o piloto olhando pra cima","AÇÃO: a torre inteira e a pessoa na cabine (centro = a torre)",_choque="contraste",
   sfx_cena=s(CAIXA,-12,.7,"a dry thunk","torre.",5.3)),
 c("Mas a","solta.mp4",1.99,[.45,.35],[1.0,1.13],"MEIO","susto","REAL: a barra escapa e o peso de 20 quilos despenca (ÁPICE VISÍVEL: sim)","AÇÃO: o peso caindo do lado do juiz (centro = o peso)",_choque="perigo",legenda_y=1180,
   sfx_cena=s(CLANG,-7,.9,"a heavy metal clang","derruba",2.55)),
 c("montar uma","barra.mp4",2.4,[.55,.35],[1.0,1.13],"MEIO","absurdo","REAL: a empilhadeira encaixa a anilha de 20 quilos na barra, com o piloto inclinado pra enxergar","AÇÃO: a pessoa mirando a anilha (centro = a anilha)",_choque="contradição",legenda_y=1180,
   sfx_cena=s(HIDRA,-12,1.1,"a big hydraulic piston pushing","barra",3.0)),
 c("Foi nela","queda.mp4",6.0,[.5,.4],[1.0,1.13],"MEIO","susto","REAL: na frente da torcedora alemã, a anilha solta e cai (ÁPICE VISÍVEL: sim)","AÇÃO: a anilha caindo e a pessoa de mãos na cabeça (centro = a anilha)",_choque="perigo",legenda_y=1180,
   sfx_cena=s(PESO,-6,1.0,"heavy thud","caiu,",7.35)),
 c("dentro de","queda.mp4",3.1,[.72,.7],[1.55,1.68],"MEIO","riso","REAL: a torcedora de costas, com as mãos na cabeça","CLOSE: a pessoa de mãos na cabeça (centro = as mãos na cabeça)",_choque="contraste",legenda_y=1180),
 c("Quem lembra","bandeira.mp4",0.75,[.6,.6],[1.0,1.13],"CTA","orgulho","REAL: a bandeira da Alemanha passa na frente do peso caído","AÇÃO: a bandeira e a barra torta (centro = a bandeira)",_choque="símbolo"),
 c("se inscreve","arrasado.mp4",1.0,[.5,.3],[1.0,1.13],"CTA","pena","REAL: o piloto parado na cabine, debaixo da luz vermelha de eliminado","AÇÃO: a pessoa sozinha na cabine (centro = o piloto)"),
 c("porque","campeao.mp4",2.6,[.5,.45],[1.0,1.13],"FINAL","euforia","REAL: um piloto levanta os braços no meio da fumaça do palco; emenda no gancho","AÇÃO: a pessoa comemorando (centro = o piloto)"),
]
cfg={
 "formato":"cena_real",
 "fonte_viral":{"link":"https://www.tiktok.com/@staplercupofficial/video/7700188928103435553","views":14000000},
 "impacto_em":["Mas a prova"],
 "destaques":["Copa","empilhadeira","onze","golfe","garfo","torre","barra","Alemanha","casa","sete"],
 "musica":"jogo_antigo/acao/fase2_subspaceaudio.mp3",
 "cta":{"em":"inscreve","texto":"🔔 SE INSCREVE"},"cta_tipo":"elogio","video_anterior":"vd081",
 "sujeito":{"nome":"os pilotos do campeonato mundial de empilhadeira (StaplerCup, @staplercupofficial)","tipo":"pessoa"},
 "sujeito_real_fonte":"vídeos virais do TikTok oficial do campeonato (crédito na descrição)",
 "bruto_livre":["torre.mp4","pista.mp4","golfe.mp4","bola.mp4","juiz.mp4","solta.mp4","barra.mp4","queda.mp4","bandeira.mp4","arrasado.mp4","campeao.mp4"],
 "sem_3d":"formato cena_real (repaginada, dono 29/12): só imagem real",
 "revisao_pt_ok":"revisor de português (Gemini) 29/12: 0 graves",
 "creditos_descricao":"Imagens (TikTok): @staplercupofficial. Música: 5 Action Chiptunes, Juhani Junkala (CC0). Sons: ElevenLabs. Fatos: staplercup.com (24/10/2026).",
 "excecao_dono":{"bruto_de_terceiro":"BÍBLIA §0j ampliada 20/12: brutos virais crus do TikTok, transformados; áudio original desligado; crédito na descrição"},
 "visual_v2":True,"estetica":"exagero_limpo",
 "area_livre_ok":[{"de":0,"ate":1.3,"motivo":"placas StaplerCup da pista, na filmagem; não é letreiro nosso"},
  {"de":12.9,"ate":14.1,"motivo":"placa StaplerCup da pista, na filmagem"},{"de":14.1,"ate":17.0,"motivo":"placa StaplerCup e número 30 pintado no chão, na filmagem"}],
 "baloes":[],
 "som_v2":{"musica_alvo_db":-11,"musica_grave_db":-8,"whoosh_em":["Mas a","Quem lembra"],"sfx_passa_baixa":6500,"sfx_manter":["plastic_crate@1,8","golf_balls@6","iron_clang@10","heavy_weight@12"],"sfx_3d":[],"sfx_db":2,
           "transicao":{"sons":["pop_macio","clique_seco"],"repete":3,"db":-11}},
 "cenas":cenas}
json.dump(cfg,open("projetos/vd082/cenas.json","w"),ensure_ascii=False,indent=1)
