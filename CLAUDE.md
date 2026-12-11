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
- **Voz:** OTTO na ElevenLabs (`viitu/voz.py`, padrão de novo desde 28/11 — dono: o clone "Minha voz" tinha eco da gravação e pouca entonação). O loop final sai com entonação de COMEÇO de frase (dono 07/12): `viitu/voz.py` gera o fim junto com o gancho ("…porque… esse caça…") e corta no último som do "porque" — sem tom de pergunta nem buraco.
- **Fala:** narrador que conversa com o espectador ("Olha o nó que esse cara deu…", "Esquece…", "Meu cachorro tá
  diferente"); gírias leves (maluco, tiozinho, caboclo, paradão, cara de sonso, a parada, todo santo dia); frases curtas,
  ritmo rápido; pergunta direta ao espectador ("Você pegou o truque de primeira ou também bugou?").
- **Estrutura:** gancho que joga você na cena → explicação técnica em linguagem de rua ("o segredo é…", "isso aqui é
  atrito extremo") → virada → fecho que emenda no começo (loop: "…vendo que", "…porque").
- **Som:** música "sans." (Toby Fox) em 7/12 (só pelo app). **No arquivo: biblioteca de música de JOGO ANTIGO livre** (`assets/musica/jogo_antigo/`, clima escolhido pelo gatilho — dono 27/11) · abertura = DING (hoje em 2 toques
  com eco estéreo) · whoosh nas trocas · riser antes da revelação.
- **3D (dono 29/11, BÍBLIA §0f):** "simples e bem feito" — modelo real (padrão vd018 Stuka), céu HDRI + texturas, física em escala real; gente = PERSONAGEM DO CANAL, o cara do LOGO em versão caricata low poly de cabeção (cabelo cacheado, barba, roupa preta, corrente prateada, lua no peito — `Personagem3D.tsx`, logo em `assets/identidade/`). **Assinatura (dono 06/12):** "VIITU SHORTS" na frente do capacete/boné, preto com contorno azul, em todo 3D (`Assinatura.tsx`). **Câmera independente (dono 07/12):** a câmera se move o tempo todo enquanto a ação acontece sozinha (recua revelando a escala ou mergulha no detalhe, por cena). Trava R19; sem modelo bom → perguntar ao dono.
- **Visual:** legenda de 1 palavra, amarela, contorno preto forte + ANEL AZUL por fora (paleta do canal = azul do logo, dono 06/12 após /conselho), grande (30% assiste na TV); azul = cor da MARCA (assinatura, 3D, capa), seta/círculo seguem vermelhos;
  círculo/seta vermelha no detalhe; corte a cada 2–3 s (ação que precisa terminar: até 4,5 s com `acao_continua`); clipe real em movimento; cada fonte UMA vez,
  perto/longe intercalado (travas R1, R9, R10 da `viitu.montagem`).

## Padrão-ouro: vd004 bombeiros (90,8% de retenção média, linha reta até 40 s — print do dono)
45,7 s · 130 palavras (2,85/s, medida histórica do vd004 — a regra vigente é ≥ 3,0 palavras/s) · 26 cenas (1,76 s cada) · gancho "de propósito" → "a maioria acha" → mecanismo →
"mas tem um porém" → risco. **Duração (dono 28/11; FASE 2 de 11/12: alvo 17–22 s, teto 25 s — BÍBLIA §0g): alvo ~20 s, MÁXIMO 25 s** (antes: 12–18 s; o CTA-ponte somou ~8–12 palavras; os 4 vídeos > 20 mil tinham < 16 s, então cortar informação, nunca encher). Público adulto 25+.
- **Gancho (meta 78%+ continuaram assistindo):** sem introdução nem contexto; a 1ª frase abre o loop de curiosidade em
  1,5–2 s, em cima do quadro mais estranho/forte do vídeo. Modelos: "Piscou o olho, perdeu…", "Como sumir do mapa…",
  "Por que esses…". **ABERTURA — FASE 2 (dono 11/12, BÍBLIA §0g, do vd042 em diante):** quadro 0 = pessoa/bicho/máquina FAZENDO a coisa, PERTO, no meio da ação (nunca plano aberto nem objeto parado) + seta no frame 0; 1ª frase com risco/absurdo/aposta (meta ≤ 8 palavras, objeto nomeado em ≤ 4 s); **ÂNGULO escolhido antes do roteiro** olhando 5–8 Shorts do assunto, só canais pequenos que estouraram (`edicao/formatos_25s.md`). Trava: `viitu.diretor` (`_quadro0`, avisos) e `roteiro_lint`.
- **Final — FASE 2 (dono 11/12, foco em VIEWS, BÍBLIA §0g, do vd042 em diante):** loop NARRATIVO puro (dono 26/11): payoff até ~75–80% e a última frase JÁ é o loop ("…porque/que"), que faz sentido ao emendar no gancho. **PROIBIDO pedido falado** (comentar, inscrever, curtir, seguir), despedida, resumo, moral, "da próxima vez…"; `"cta_tipo": "nenhum"` (trava R0; exceção só com `"excecao_dono"`); evitar "você" nos últimos 30% (aviso). Base: final sem pedido mediana 14 mil × com CTA-ponte 1,5 mil (confundido com duração), queda de 41 pts na frase do CTA do porco. O CTA-PONTE do vd024–vd041 (BÍBLIA §0e) foi SUPERADO; os vídeos prontos (vd034–vd041) saem como estão. Revisão 25/12 com a curva do Studio. O vídeo corta
  no último som da voz, 0,3 s antes da margem antiga (`viitu/editar.py`).

## Nicho de ESTILO (dono 26/11)
3–4 categorias fixas, não assunto fixo: flagrante/inusitado do cotidiano · habilidade/trabalho extremo · história curta de
pessoa/personalidade · invenção visual chocante. **Regra dos 75%+:** 1ª cena + 1ª fala seguram 75% sozinhas, senão o tema
fica guardado. Assinatura (voz, ritmo, abertura, trilha) igual em qualquer assunto. Detalhe: BÍBLIA §0c.

## História e cenas (dono 05/12, vd031)
Roteiro = história com início, meio e fim, escrita JÁ para ~20–25 s (nunca um roteiro longo espremido), dividida em cenas; **IMAGEM LITERAL (dono 08/12, conselho `dados/conselho/2026-12-08_1801_*`, vd039 disse "essa calça" e não mostrou a calça):** o objeto-chave que a voz diz aparece LITERALMENTE na tela naquele momento (clipe, foto, 3D ou IA); a EMOÇÃO escolhe o ângulo/momento dessa imagem, nunca troca o objeto. Sem imagem literal livre → 3D/foto/IA ou o tema é guardado. Trava no `viitu.diretor` (`objeto_chave` + `_mostra`). Sem projeto engessado: se a regra atrapalha a história, mostrar ao dono. Detalhe: skills `/escada`, `/clipes`.
**Dívida de contexto (dono 09/12, vd040 — /conselho `dados/conselho/2026-12-09_1130_*`):** o roteiro é um LIVRO-CAIXA de dúvidas — toda coisa/nome citado ganha identidade em ≤ 1 batida e aparece na tela, o «pra quê» (propósito) é dito até 40%, a promessa do gancho é paga no payoff, ≤ 2 dúvidas abertas juntas e só a do loop fica aberta no fim. Teto segue 25 s e as 5 partes da BÍBLIA seguem. Regra completa e processo: `edicao/estrutura_roteiro.md`; trava no `viitu.roteiro_lint` (seções `## Entidades`, `Propósito:`, `## Livro-caixa de dúvidas`, do vd040 em diante).

## Sem pedir permissão (dono 05/12)
Daqui pra frente o dono NÃO manda mensagem pedindo nada a ninguém. Só entram imagens que dispensam permissão: Pexels/Pixabay, Commons/domínio público (NASA, forças armadas oficiais), CC com crédito, 3D nosso. NADA de clipe de TikTok/X de terceiro sem licença (o vd031 foi o último). Tema sem imagem livre boa vira 3D ou é guardado; `/tema` já checa isso.

## Retenção (dono 26/11 — caiu de 76–80% para 58%)
Gancho nos primeiros 2 s + psicologia da retenção em todo o vídeo. **B-roll nunca sem o storyboard** de
`edicao/retencao_storyboard.md` (§0 Diretor de Retenção Visual: 1º quadro = anomalia/perigo/ação no meio; quebra de
escala a cada 1,5–2 s; imagem indireta que antecipa a frase; tensão no meio; último clipe liga no primeiro), mostrado ao dono antes de baixar.
**Degrau colado (dono 01/12, §0d):** depois de cada resposta o "Mas…" entra em ≤ 0,5 s, sem frase de enchimento, e o segundo pós-resposta tem a imagem mais forte (reação real engraçada ou o personagem reagindo).

## Som (regras fixas — `biblioteca_sfx/LEIA.md`)
- Só sons de `biblioteca_sfx/` (4 pastas). PROIBIDO desenho animado, meme, "boing", buzina, risada, "pop" agudo.
- Máx. 1 efeito de AÇÃO a cada 3 s; whoosh (−8; era −14 e sumia sob a música −12,5 — dono 06/12: "falta whoosh, parece amador") em TODA troca, alternando suave/rápido/grave, só pula se um efeito cair a < 0,3 s do corte (dono 27/11); tremida leve nos impactos (tiro/explosão). O som apoia, não aparece mais que a história.
- Mixagem automática (`viitu/som_final.py`, `edicao/especificacao.json`): voz NA FRENTE com tratamento leve · música −16 na mixagem (audível sob a voz contínua) · efeitos −10 a −5 dB
  (dono 24/11: voz B escolhida de ouvido; música subiu no vd017; teste A/B só se ele pedir) · voz ≥ 3,0 palavras/s · abertura no nível da voz (identidade). Música SEMPRE dentro do arquivo (trilha própria licenciada).
- **Imersão (dono 27/11):** ambiência do lugar (`biblioteca_sfx/05_ambiencia`) + foley do que aparece + whoosh em toda troca — as 3 camadas em todo vídeo.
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
`/tema` → `/roteiro` → `/clipes` → `/animacao` → `/editar` (decupagem + ouvido → partes conferidas → render →
`viitu.entrega` LIBERADA → **pacote vídeo+capa+kit entregue aqui**) → `/publicar` (só REGISTRA no histórico, não reenvia; dono 05/12) · **kit obrigatório** `projetos/<p>/kit_publicacao.txt` mostrado no chat + **capa** `projetos/<p>/capa.jpg` (`viitu.capa`)
(título/descrição do gancho · comentário fixado provocativo · trivia da Comunidade com 4 opções e a correta).
**Radar barato do `/tema` (dono 08/12):** `viitu.garimpo` (playlist de Shorts de ~43 canais + base local + autocompletar BR) gasta ~100 unidades/dia, sem vidIQ e sem tema guardado; busca paga só no finalista.
**Trava 0 do `/tema` (dono 08/12, vd038 repetiu o vd019):** `viitu.jafeito` barra tema que o canal já fez (qualquer ângulo; radar, `espelho tema` e `roteiro_lint` rodam sozinhos; sinônimos em `edicao/assuntos_equivalentes.json`).
`/analisar <link>` e `/espiar` (concorrência → `analises_concorrencia/`) viram conhecimento.

## Automático (auditoria 28/11)
`python3 -m viitu.pipeline previa <p>` (todas as etapas técnicas até a prévia, para no 1º ❌) → Claude olha as pranchas →
`python3 -m viitu.pipeline final <p> "TÍTULO"` (render → entrega → capa).
**Segundo cérebro (dono 06/12):** especialistas que checam SOZINHOS e barram o render — **Diretor de Edição**
`viitu.diretor` (voz corrida/emendada/cortada, balão fora da cena ou sem tempo de leitura, cena muda, cena sem emoção;
dentro da prévia) · **Diretor de Retenção** `viitu.retencao` (loop de verdade: último quadro = primeiro · círculo/seta no lugar · clipe do CTA que se mexe; dono 06/12, prévia passo 4b) · **Normas do YouTube** `viitu.normas` (título/gancho de ato perigoso imitável; dentro do
`roteiro_lint` e do `pacote`; base em `edicao/conhecimento_youtube.md` §6) · roteiro `roteiro_lint` · montagem R0–R22 ·
3D `animacao_nota` · som `som_final`. Erro novo do dono → vira checagem num desses, nunca só texto. Decisão nova do dono → `/conselho` antes de gravar.
Travas: R0–R19 em `viitu/montagem.py` (cada reclamação de `edicao/reclamacoes.md` aponta a sua). Ambiente: o script de
instalação do ambiente reinstala ffmpeg, torch, librosa, Remotion e o ouvido (earshot) a cada sessão nova.

## Mapa
**Análise (dono 08/12):** antes de opinar sobre canal/vídeo/retenção, ler `edicao/conhecimento_analise.md` (protocolo + grau OFICIAL/PESQUISA/CANAL/NÃO SABEMOS); sem base = dizer "hipótese".
BÍBLIA `edicao/BIBLIA.md` · **estrutura do roteiro (contexto/propósito/promessa) `edicao/estrutura_roteiro.md`** · **molde do roteiro `edicao/molde_roteiro.md`** (skill `/escada`, trava R20) · manual do 3D `edicao/manual_3d.md` · identidade `edicao/identidade.md` · ganchos `edicao/ganchos_gatilhos.md` · nicho `edicao/biblioteca_nicho.md` · formatos
`edicao/formatos.json` · **formatos de até 25 s (cartões da fase 2, ângulo) `edicao/formatos_25s.md`** · reclamações `edicao/reclamacoes.md` · base das regras `edicao/fontes_das_regras.md` · sons
`biblioteca_sfx/` · projetos `projetos/<vdNNN>/` · código `viitu/` e `remotion/src/`.

## Ambiente
Início de sessão: `python3 -m viitu.saude` (+ `vidiq_balance`; reserva em `dados/plano_b.md`). A nuvem não baixa nem
transcreve do YouTube: TikTok/X pelo `yt-dlp`, arquivos do dono pelo Drive. Ouvido: `uv tool install "earshot[mcp] @
git+https://github.com/Leonxlnx/earshot"` + `earshot doctor --fetch`. Gemini é opcional. Depois de publicar: apagar
`projetos/<p>/clipes`.
