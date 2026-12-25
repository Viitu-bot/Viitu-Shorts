# Viitu Shorts — instruções para o Claude

Canal de Shorts de curiosidades em PT-BR (@viitushorts). O dono opera **pelo celular**. Fale em **português do Brasil**,
simples e direto, um passo por vez, sem termos técnicos.

## DNA e Identidade do Canal (INEGOCIÁVEL — nenhuma automação apaga ou contraria)
**CLIMA = "ESPECIALISTA DE BOTECO" (dono 28/11, BÍBLIA §0e):** "te explico como o mundo funciona, do meu jeito malandro" — o pulo do gato das coisas, contado como o amigo que manja no bar, com o 3D mostrando o truque. Filtro de todo tema: os 4 tipos de vídeo e o checklist em `edicao/clima_temas.md`.
Medido em 24/11 nos 12 vídeos que o dono editou antes da pausa (Drive "Minha edição", transcritos e ouvidos) — detalhe
em `edicao/identidade.md`.
- **Humor:** malandro e adulto, com duplo sentido pontual quando a cena entrega ("antes que ele corte a tua…", "quem não
  der like vai cair no cone"); comparação pop exagerada ("falha na Matrix", "mini Godzilla", "dinossauro aposentado",
  "transformou a moto num caça de guerra", "míssil teleguiado"). Nunca infantil.
- **Voz:** OTTO na ElevenLabs (`viitu/voz.py`, padrão de novo desde 28/11 — dono: o clone "Minha voz" tinha eco da gravação e pouca entonação). A pontuação do texto guia a entonação: o loop final termina em suspensão ("…e pra provar… o maluco do inventor…") para emendar no gancho.
- **Fala:** narrador que conversa com o espectador ("Olha o nó que esse cara deu…", "Esquece…", "Meu cachorro tá
  diferente"); gírias leves (maluco, tiozinho, caboclo, paradão, cara de sonso, a parada, todo santo dia); frases curtas,
  ritmo rápido; pergunta direta ao espectador ("Você pegou o truque de primeira ou também bugou?").
- **Estrutura:** gancho que joga você na cena → explicação técnica em linguagem de rua ("o segredo é…", "isso aqui é
  atrito extremo") → virada → fecho que emenda no começo (loop: "…vendo que", "…porque").
- **Som:** música "sans." (Toby Fox) em 7/12 (só pelo app). **No arquivo: biblioteca de música de JOGO ANTIGO livre** (`assets/musica/jogo_antigo/`, clima escolhido pelo gatilho — dono 27/11) · abertura = DING (hoje em 2 toques
  com eco estéreo) · whoosh nas trocas · riser antes da revelação.
- **3D (dono 29/11, BÍBLIA §0f):** "simples e bem feito" — modelo real (padrão vd018 Stuka), céu HDRI + texturas, física em escala real; gente = PERSONAGEM DO CANAL, o cara do LOGO em versão caricata low poly de cabeção (cabelo cacheado, barba, roupa preta, corrente prateada, lua no peito — `Personagem3D.tsx`, logo em `assets/identidade/`). Trava R19; sem modelo bom → perguntar ao dono.
- **Visual = EXAGERO LIMPO (dono 25/12, `edicao/estetica.md`, trava R25):** a história é exagerada, a imagem é clara (sem canto escuro) com uma coisa só para olhar; legenda de 1 palavra, branca quicando (era amarela), contorno preto forte, grande (30% assiste na TV);
  círculo/seta vermelha no detalhe; corte a cada 2–3 s; clipe real em movimento; cada fonte UMA vez,
  perto/longe intercalado (travas R1, R9, R10 da `viitu.montagem`).

## Padrão-ouro: vd004 bombeiros (90,8% de retenção média, linha reta até 40 s — print do dono)
45,7 s · 130 palavras (2,85/s, medida histórica do vd004 — a regra vigente é ≥ 3,0 palavras/s) · 26 cenas (1,76 s cada) · gancho "de propósito" → "a maioria acha" → mecanismo →
"mas tem um porém" → risco. **Duração (dono 28/11): alvo ~20 s, MÁXIMO 25 s** (antes: 12–18 s; o CTA-ponte somou ~8–12 palavras; os 4 vídeos > 20 mil tinham < 16 s, então cortar informação, nunca encher). Público adulto 25+.
- **Gancho (meta 78%+ continuaram assistindo):** sem introdução nem contexto; a 1ª frase abre o loop de curiosidade em
  1,5–2 s, em cima do quadro mais estranho/forte do vídeo. Modelos: "Piscou o olho, perdeu…", "Como sumir do mapa…",
  "Por que esses…".
- **Final:** loop NARRATIVO (dono 26/11): a última frase faz sentido ao emendar no gancho. **CTA-PONTE (dono 28/11, BÍBLIA §0e, do vd024 em diante):** o CTA nasce do que o vídeo mostrou, entra com a prova ainda na tela (75–90%) e EMENDA no loop; alterna **pergunta** (comentário) × **elogio** (inscrição, modelo martim-pescador) — `"cta_tipo"`, trava R0. PROIBIDO despedida, resumo, moral, "da próxima vez…". O vídeo corta
  no último som da voz, 0,3 s antes da margem antiga (`viitu/editar.py`).

## Nicho de ESTILO (dono 26/11)
3–4 categorias fixas, não assunto fixo: flagrante/inusitado do cotidiano · habilidade/trabalho extremo · história curta de
pessoa/personalidade · invenção visual chocante. **Regra dos 75%+:** 1ª cena + 1ª fala seguram 75% sozinhas, senão o tema
fica guardado. Assinatura (voz, ritmo, abertura, trilha) igual em qualquer assunto. Detalhe: BÍBLIA §0c.

## História e cenas (dono 05/12, vd031)
Roteiro = história com início, meio e fim, escrita JÁ para ~20–25 s (nunca um roteiro longo espremido), dividida em cenas; cada cena é escolhida pela EMOÇÃO que causa em quem assiste, não pela palavra. Sem projeto engessado: se a regra atrapalha a história, mostrar ao dono. Detalhe: skills `/escada`, `/clipes`.

## Direção criativa (dono 13/12, BÍBLIA §0g)
"Falta muito do diretor": depois do roteiro, 3 diretores (Cena · Arte de personagens · Arte de cenário e cena) pensam cada cena e entregam UM mapa (`/direcao`); depois da prévia, conferem a prancha antes do dono. São PRINCÍPIOS com porquê e exceção, não regras fixas. Estilo misto: o tema decide (real livre quando existe imagem boa, 3D na explicação, 100% 3D só sem imagem livre). O fim puxa o gancho pela fala e não repete a imagem do começo (R6).

## Sem pedir permissão (dono 05/12)
Daqui pra frente o dono NÃO manda mensagem pedindo nada a ninguém. Só entram imagens que dispensam permissão: Pexels/Pixabay, Commons/domínio público (NASA, forças armadas oficiais), CC com crédito, 3D nosso. NADA de clipe de TikTok/X de terceiro sem licença (o vd031 foi o último). Tema sem imagem livre boa vira 3D ou é guardado; `/tema` já checa isso.
**Exceção (dono 17/12, BÍBLIA §0j): formato BRUTO + EDIÇÃO** — a nuvem acha e baixa do TikTok um flagrante VIRAL e NEUTRO (filmagem crua, sem edição de outro criador), e o canal transforma: roteiro próprio, voz, cortes, zoom, legenda, seta, música, áudio original desligado, crédito do autor. O dono assume o risco de direitos. YouTube/Reddit fora (a nuvem não baixa). Detalhe: `dados/formato_bruto_editado.md`.

## Sujeito do tema na tela (dono 15/12, BÍBLIA §0i)
Tema específico (pessoa, coisa, lugar, acontecimento) → ele aparece no gancho e em ≥ 40% das cenas. Sem imagem real livre dele: personagem 3D do canal fazendo o papel (nunca figurante de banco). Apoio escolhido pela emoção, não pela palavra. Aviso R23 (não barra o vídeo; dono 16/12) + teste do sujeito no `/tema`. Reclamação #42.

## Teste de formatos (dono 15/12)
De vd051 em diante, 9 vídeos testam F2 flagrante real 10–15 s · F3 história de pessoa 20–25 s · F4 explicação longa 45–60 s contra o F1 (3D ~20 s, vd043–vd050). Cada vídeo do teste leva `excecao_dono.teste_formatos` no `cenas.json`; loop, CTA-ponte, voz, trilha e horário não mudam. Regras e resultados: `dados/experimentos.md`; estratégia e rotinas semanal/mensal com vidIQ: `dados/estrategia_canal.md`.

## Analista de tema + calendário (dono 13/12, BÍBLIA §0h)
Tema validado não basta: tem que ser UAU. O `/tema` passa cada candidato primeiro pela nota UAU (5 perguntas: "mentira!", gente em jogo, perto da vida/absurdo, vontade de mandar, assunto forte no canal) e só depois olha prova gringa e busca. 1 vídeo/dia até 31/12, 2/dia a partir de 01/01/2027. **Onda (dono 24/12):** o tema mira o que o feed está empurrando no Brasil — dos 2 do dia, 1 da onda e 1 do ano todo; nada de famoso, fofoca ou notícia de um dia (BÍBLIA §0h, `/tema`). Agendamento pelo vidIQ conectado aqui, sempre com o "pode" do dono.

## Régua do canal (dono 25/12 — "um viés pra saber o que é ruim ou bom… que nunca esqueça")
Antes de dizer que um vídeo, tema ou ideia é bom ou ruim: ler `dados/regua.md` e, para vídeo no ar, rodar `python3 -m viitu.regua julgar <id>`. Todo vídeo novo (vd063+) tem ficha (`projetos/<p>/ficha.json`) respondida a cada etapa pelo Claude, nunca pelo dono; sem ela a montagem barra (R24). Depois do placar: `python3 -m viitu.regua aprender`. A régua é maleável (critério novo entra como APOSTA e o nível muda com o resultado); a BÍBLIA não. **Decisão que o dono aprovou só está feita quando vira código ou trava** (o som da ponte foi aprovado em 23/12, ficou só escrito, e 7 vídeos saíram com o antigo).

## Retenção (dono 26/11 — caiu de 76–80% para 58%)
Gancho nos primeiros 2 s + psicologia da retenção em todo o vídeo. **B-roll nunca sem o storyboard** de
`edicao/retencao_storyboard.md` (§0 Diretor de Retenção Visual: 1º quadro = anomalia/perigo/ação no meio; quebra de
escala a cada 1,5–2 s; imagem indireta que antecipa a frase; tensão no meio; último clipe liga no primeiro), mostrado ao dono antes de baixar.
**Degrau colado (dono 01/12, §0d):** depois de cada resposta o "Mas…" entra em ≤ 0,5 s, sem frase de enchimento, e o segundo pós-resposta tem a imagem mais forte (reação real engraçada ou o personagem reagindo).

## Som (regras fixas — `biblioteca_sfx/LEIA.md`)
- Só sons de `biblioteca_sfx/` (4 pastas). PROIBIDO desenho animado, meme, "boing", buzina, risada, "pop" agudo.
- Máx. 1 efeito de AÇÃO a cada 3 s; whoosh (−14) em TODA troca, alternando suave/rápido/grave, só pula se um efeito cair a < 0,3 s do corte (dono 27/11); tremida leve nos impactos (tiro/explosão). O som apoia, não aparece mais que a história.
- Mixagem automática (`viitu/som_final.py`, `edicao/especificacao.json`): voz NA FRENTE com tratamento leve · música −16 na mixagem (audível sob a voz contínua) · efeitos −10 a −5 dB
  (dono 24/11: voz B escolhida de ouvido; música subiu no vd017; teste A/B só se ele pedir) · voz ≥ 3,0 palavras/s · abertura no nível da voz (identidade). Música SEMPRE dentro do arquivo (trilha própria licenciada).
- **Nota de som (dono 25/12, "sempre a melhor qualidade mixada"):** todo vídeo passa em `viitu/nota_som.py` no arquivo pronto (volume, pico, música e palavras no alto-falante do celular) e, do vd063 em diante, usa a mixagem da ponte (`som_v2`, R25). Nos vídeos com `som_v2` valem os níveis dele, não o −16/−14 acima.
- **Imersão (dono 27/11):** ambiência do lugar (`biblioteca_sfx/05_ambiencia`) + foley do que aparece + whoosh em toda troca — as 3 camadas em todo vídeo. **Ambiência = só o AR do lugar, calmo, a −26 (dono 20/12, #47 'zoeira de fundo'):** ferramenta/máquina/rajada/buzina nunca vira fundo; o ouvido barra.
- Todo efeito passa pelo OUVIDO (`viitu.ouvir`, earshot) na decupagem: som que não soa como o pedido barra o render.

## Aleatoriedade programada 70/20/10 (`edicao/matriz_702010.md`)
- **70%** base provada no canal (100% DNA) · **20%** variação vinda do `/espiar`, no estilo do dono · **10%** teste puro.
- Todo vídeo novo: ler os últimos 5 em `dados/temas_feitos.md`, não repetir o mesmo molde seguido e sugerir a faixa do dia.
- Todo `/espiar`: atualizar as opções de 20% e 10% da matriz.

## Regras que nunca quebram
1. Números só da YouTube Data API ou print do dono; todo vídeo citado passa por `python3 -m viitu.provar <link> --papel …`.
2. Chaves nunca no chat (`.env` / secrets). Dados pessoais do dono nunca vão para fora.
3. Direitos: roteiro próprio, áudio de terceiro desligado, crédito dos @, `viitu.direitos` sem ❌.
4. `edicao/BIBLIA.md` = regras do dono; só muda com autorização dele no chat. Sem achismo: número novo só com base em
   `edicao/fontes_das_regras.md`. Começar toda etapa por `edicao/reclamacoes.md`.

## Ordem que não gasta crédito (dono 26/11, BÍBLIA §0d)
Voz só depois do roteiro FINAL aprovado · render completo é o ÚLTIMO passo: cor, tarja, nitidez, decupagem, partes e o SOM
inteiro (voz, efeitos, transições, música) conferidos ANTES, na prévia `viitu.som_final --previa`. Defeito achado depois do render = erro de processo.

## Fluxo (cada etapa é uma skill — dono 27/11: os vídeos andam POR COMANDO; toda resposta termina dizendo o próximo comando, ex.: `/roteiro`, `/clipes`, `/editar`)
`/tema` → `/roteiro` → **`/direcao`** (3 diretores, 1 mapa — dono 13/12) → `/clipes` → `/animacao` → `/editar` (decupagem + ouvido → partes conferidas → render →
`viitu.entrega` LIBERADA → **pacote vídeo+capa+kit entregue aqui**) → `/publicar` (só REGISTRA no histórico, não reenvia; dono 05/12) · **kit obrigatório** `projetos/<p>/kit_publicacao.txt` mostrado no chat + **capa** `projetos/<p>/capa.jpg` (`viitu.capa`)
(título/descrição do gancho · comentário fixado provocativo · trivia da Comunidade com 4 opções e a correta).
`/analisar <link>` e `/espiar` (concorrência → `analises_concorrencia/`) viram conhecimento.

## Automático (auditoria 28/11)
`python3 -m viitu.pipeline previa <p>` (todas as etapas técnicas até a prévia, para no 1º ❌) → Claude olha as pranchas →
`python3 -m viitu.pipeline final <p> "TÍTULO"` (render → entrega → capa). Decisão nova do dono → `/conselho` antes de gravar.
Travas: R0–R25 em `viitu/montagem.py` (cada reclamação de `edicao/reclamacoes.md` aponta a sua). Ambiente: o script de
instalação do ambiente reinstala ffmpeg, torch, librosa, Remotion e o ouvido (earshot) a cada sessão nova.

## Mapa
BÍBLIA `edicao/BIBLIA.md` · retenção (o que prende e por quê) `edicao/manual_retencao.md` · **régua `dados/regua.md`** · nicho `dados/nicho.json` · estética `edicao/estetica.md` · **direção criativa `edicao/direcao_criativa.md`** (skill `/direcao`) · **molde do roteiro `edicao/molde_roteiro.md`** (skill `/escada`, trava R20) · manual do 3D `edicao/manual_3d.md` · identidade `edicao/identidade.md` · ganchos `edicao/ganchos_gatilhos.md` · nicho `edicao/biblioteca_nicho.md` · formatos
`edicao/formatos.json` · reclamações `edicao/reclamacoes.md` · base das regras `edicao/fontes_das_regras.md` · sons
`biblioteca_sfx/` · projetos `projetos/<vdNNN>/` · código `viitu/` e `remotion/src/`.

## Ambiente
Início de sessão: `python3 -m viitu.saude` (+ `vidiq_balance`; reserva em `dados/plano_b.md`). A nuvem não baixa nem
transcreve do YouTube: TikTok/X pelo `yt-dlp`, arquivos do dono pelo Drive. Ouvido: `uv tool install "earshot[mcp] @
git+https://github.com/Leonxlnx/earshot"` + `earshot doctor --fetch`. Gemini é opcional. Depois de publicar: apagar
`projetos/<p>/clipes`.
