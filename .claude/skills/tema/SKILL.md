---
name: tema
description: Pesquisa e recomenda 3 temas de vídeo para o Viitu Shorts com números reais da YouTube Data API, para o dia da semana pedido. Use quando o usuário digitar /tema, pedir "tema de hoje", "tema para sexta" etc.
---

# /tema <dia>

Entrega **3 temas** verificados, curtos de ler no celular. O dono escolhe um → `/roteiro`.
Versão 06/12 (dono: "a qualidade tava só descendo, vamos refazer do /tema"). Regras do dono: `edicao/BIBLIA.md` (manda
em tudo). Começar por `edicao/reclamacoes.md`.

## TRAVA 0 — JÁ FIZEMOS ISSO? (dono 08/12: o vd038 repetiu o vd019; automática, roda ANTES de tudo)
`python3 -m viitu.jafeito "<tema em português + título + gancho>"` compara com TUDO que o canal já fez (`dados/temas_feitos.md` +
título/roteiro de cada `projetos/vdNNN/`), com sinônimos de assunto (`edicao/assuntos_equivalentes.json`: eletricista = linha viva =
fio de alta tensão = traje de metal…). ❌ = mesmo assunto → o tema SAI da lista, **mesmo com ângulo novo** (só volta se o dono pedir:
`viitu.espelho tema … --dono-pediu`). ⚠️ = parecido → mostrar ao dono o vídeo antigo e dizer em 1 linha o que muda.
- Rodar em CADA candidato antes de mostrar (o radar já barra sozinho e lista os barrados no fim do `_radar.md`; o `espelho tema` e o
  `roteiro_lint` rodam a trava de novo, como segunda e terceira rede).
- Todo tema escolhido entra no `temas_feitos.md` com o número `vdNNN` e as palavras do assunto; assunto novo que as palavras não pegam →
  acrescentar em `assuntos_equivalentes.json` (`forte: true` = repetir é ❌).
- No começo do /tema, olhar o que o canal JÁ cobriu (`python3 -m viitu.jafeito --mapa`) para procurar assunto NOVO, não variar o antigo.

## As 7 travas do tema (todas precisam passar; ❌ em qualquer uma = tema guardado)
1. **ESPELHO DO CANAL** — `python3 -m viitu.espelho canal` no começo (views reais da API). Cada candidato é comparado com
   os que bombaram (Stuka 111 mil, cadeira 28 mil, piso molhado 28 mil, "piscou perdeu o dedo" 25 mil, paraquedas 15,7 mil,
   volts 12,6 mil) e os que travaram. Parecido com o que travou (carro/caminhão/marcha — mediana 1,3 mil; objeto PARADO
   explicado: trena, porca, estrada, barragem) → só se o dono pedir.
2. **GANCHO = AÇÃO OU ABSURDO EM MOVIMENTO, COM CONSEQUÊNCIA** (medido 08/12 no Studio: Stuka 70,6% continuaram assistindo = 117 mil views; porca 57,1% e porco 59,1% = 1–2 mil. O título + a 1ª frase têm que ganhar o deslize; título vago como «Ele enfiou o dedo» ou «80 km/h e caiu em pé» não diz quem corre risco) (Studio 03/12: estrutura parada 43–59% × pessoa/bicho em
   risco 77–81%; conselho 06/12 ajustou para não matar os temas de máquina — o Stuka é máquina): a 1ª cena mostra a coisa
   ACONTECENDO (pessoa/bicho em risco ou reagindo, máquina explodindo/ejetando/caindo, absurdo em ação), em clipe REAL e em
   movimento — NUNCA objeto parado sendo explicado; a 1ª frase (≤ 8 palavras) é afirmação de risco/absurdo com consequência. Teste do gancho, precisa de 4 "sim" em 5: objeto/trabalho que todo
   brasileiro reconhece · ação/perigo/absurdo sem áudio · frase curta de risco · quem não sabe nada sente medo/espanto em
   2 s · a explicação não cabe no 1º quadro (lacuna aberta).
3. **NORMAS DO YOUTUBE** — título e gancho passam no `viitu.normas` (nada de ato perigoso imitável contado como façanha;
   profissional em ambiente controlado pode; o porquê vai na voz/imagem).
4. **IMAGEM LIVRE + LITERAL** (dono 05/12 e 08/12: a imagem LITERAL do objeto-chave de cada frase tem de existir — clipe, foto, 3D ou IA; sem ela o tema é guardado) (sem pedir permissão) — ≥ 7 clipes/fotos livres (Pexels, Pixabay, Commons/domínio
   público, NASA, forças armadas) e/ou modelo 3D bom e baixável no Sketchfab. TikTok/X de terceiro NÃO conta.
   Travas 1, 3 e 4 de uma vez: `python3 -m viitu.espelho tema "<tema PT>" --en "<busca EN>" [--en …] --titulo "…" --gancho "…"`.
5. **DETALHE PARA CÍRCULO/SETA** — o tema tem uma peça/ponto visível que a voz cita e o círculo/seta marca (a trava, a
   lingueta, o sensor). Sem detalhe marcável o vídeo sai sem acabamento (dono 06/12: "parece amador").
6. **CLIMA DO CANAL** — "Especialista de Boteco": tem PULO DO GATO para contar (`edicao/clima_temas.md`, 4 "sim" em 5).
   Tipo 1 defeito de propósito · 2 como esse cara não se ferra · 3 truque dentro da máquina · 4 motivo que ninguém conta;
   não repete o tipo do vídeo anterior (`dados/temas_feitos.md`, últimos 5; matriz 70/20/10 em `edicao/matriz_702010.md`).
7. **CABE EM 17–22 s, MÁX. 25 s** (~51–66 palavras a ≥ 3,0 pal/s; fase 2 de 11/12 — sem CTA falado no final) e passa na regra dos 75% (1ª cena + 1ª fala seguram
   sozinhas). Precisa de explicação longa → guardar.

8. **FORMATO + ÂNGULO ANTES DO ASSUNTO (dono 11/12, BÍBLIA §0g; cartões em `edicao/formatos_25s.md`)** — cada candidato diz o FORMATO (pessoa/máquina em risco · motivo oculto com aposta · defeito de propósito · o que acontece se · lista de 3, teste) e o ÂNGULO vencedor: listar 5–8 Shorts do assunto com views reais, marcar o ângulo de cada um (aposta/superlativo, perigo, pergunta ao espectador, lista, mecanismo, pessoa) e usar só os canais PEQUENOS (< ~50 mil inscritos) que estouraram. Mostrar «Ângulo: … (provas: …)» na resposta. Quadro 0 em ação e perto, sem plano aberto.

## De onde vêm os candidatos (08/12: radar BARATO por padrão, ~100 unidades/dia em vez de ~5,5 mil; sem vidIQ, sem tema guardado)
1. **Garimpo + radar (padrão):** `python3 -m viitu.radar --top 6`. Por dentro ele roda `viitu.garimpo`: lê a playlist SÓ DE SHORTS
   (UUSH…, 1 unidade cada) de ~43 canais bons (`dados/canais_garimpo.json`, editável), guarda tudo na base local
   `dados/base_shorts.json` e separa os que subiram sobre a mediana do próprio canal (fresco ≤ 14 dias / validado ≤ 120).
   Sem Gemini: o radar sai com código 2 → o Claude classifica `dados/pesquisas/<hoje>_candidatos.json` em
   `<hoje>_classificacao.json` (`{"itens": [...]}`; só entram os que servem ao canal, o resto fica fora) e roda de novo (0 cota extra).
   A Trava 0 (JÁ FIZEMOS) barra os repetidos dentro do radar. Lacuna PT-BR sai da BASE LOCAL (canais BR da lista) + demanda do
   autocompletar (0 cota); fica marcada "⚠ CONFIRMAR o finalista".
2. **Demanda BR (0 cota):** `python3 -m viitu.buscas_yt` e `python3 -m viitu.garimpo --demanda` (o que o Brasil digita agora, sem o que
   já fizemos); `python3 -m viitu.buscas_yt <assunto>` dá a nota de busca de um assunto.
3. **Quente agora (0 cota):** `python3 -m viitu.quente` e `python3 -m viitu.tendencias` (Trends BR; desempate, não prova).
4. **Só para o FINALISTA (gasta cota, 1 vez):** confirmar a lacuna em PT com `python3 -m viitu.tema lacuna "<frase>"` (~100 cada) e a prova
   com `viitu.provar` (1 unidade). Nunca rodar lacuna paga nos 6 candidatos.
5. **Reservas caras, só se o padrão falhar:** `python3 -m viitu.radar --busca-api` (coleta por search.list, ~2,4 mil) / `--lacuna-api`;
   vidIQ (150 créditos/mês, renova dia 17: `vidiq_outliers`, `vidiq_trending_videos`) — opcional, nunca necessário.
6. **Lista de canais:** `python3 -m viitu.garimpo --semear` remonta a lista; acrescentar canal bom = pôr o id (UC…) em
   `dados/canais_garimpo.json` (BR com `"idioma": "pt"` alimenta a lacuna). Canal que só traz lixo → tirar da lista.
7. **Lacuna/ângulo PT-BR já existente:** `python3 -m viitu.tema angulo "<tema>" "<busca PT>"` (só no finalista).

Descartar: temas que a TRAVA 0 barrou (já feitos, qualquer ângulo), sem porquê, que dependem de idioma falado, datas de outros países.
Preferir (625 vídeos BR, `hall_da_fama/logica_temas.md`): motivo oculto de objeto · recorde/escala · perigo/erro/segurança.
Fracos: animal sem porquê, comida, corpo/saúde, "olha isso", título com pergunta vaga.

## Nota 0–12 (0 a 2 por critério; só com ≥ 9)
Objeto do dia a dia · pergunta concreta · resposta não aparece na imagem · resposta surpreendente · afeta quem assiste ·
imagem forte (com consequência para alguém) no frame 0.

## Resposta ao dono (curta, sem tabela larga)
```
📅 <Dia>

1️⃣ <TEMA EM UMA FRASE> — nota X/12 · tipo N
• Gancho: «<frase ≤ 8 palavras>» em cima de <quadro 0: quem está em risco/reagindo>
• Prova: <views conferidas> em <canal> — <link> (viitu.provar)
• Busca BR: «<frase real>» <nota>/100 · Em PT-BR: não existe / fraco / forte
• Pulo do gato: <o truque em 1 linha>
• Imagem: Pexels X · Pixabay Y · Commons Z · 3D <sim/não> · Círculo/seta em: <detalhe>
• Música: <pasta/estilo — ex.: estilo_jogos/militar_metal_slug>
• Espelho: parece com <vídeo que bombou> (<views>)
• Título: <4–8 palavras, 1 emoji> (normas ✅)

2️⃣ … 3️⃣ …
👉 Qual você quer? (1, 2 ou 3)
```
Quando o dono escolher: registrar em `dados/temas_feitos.md` com a data de postagem, commit e push. Próximo comando: `/roteiro`.

## Regras
- Todo número vem de script (API/print do dono). Antes de mostrar vídeo: `python3 -m viitu.provar <link> --papel validacao`.
- Chave com erro: NÃO pedir no chat — dono põe nos secrets do ambiente. Cota acabou → radar pelo vidIQ (`dados/plano_b.md`).
- O vídeo gringo é prova de demanda e fonte de informação; a imagem vem de fonte livre (`/clipes`).
