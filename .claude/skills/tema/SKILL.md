---
name: tema
description: Pesquisa e recomenda 3 temas de vídeo para o Viitu Shorts com números reais da YouTube Data API, para o dia da semana pedido. Use quando o usuário digitar /tema, pedir "tema de hoje", "tema para sexta" etc.
---

# /tema <dia>

> **ANALISTA DE TEMA PRIMEIRO (dono 13/12, BÍBLIA §0h — "é um guindaste, porra"):** antes de prova gringa, busca BR e
> nota 0–12, cada candidato passa pela **NOTA UAU** e o `/tema` MOSTRA as 5 respostas: (1) alguém diz "mentira!"/"sério?" na
> 1ª frase? (2) gente em jogo nos 2 s (vida, corpo, dinheiro, vergonha)? (3) perto da vida de quem assiste ou absurdo de
> ver? (4) vontade de mandar pra alguém? (5) o assunto vai bem no NOSSO canal (`dados/studio_diagnostico_2026-12-03.md`:
> pessoa no limite > natureza > objeto de casa > guerra/avião > obra/engenharia > carro)? Máquina/estrutura sozinha
> (guindaste, estrada, navio parado) vai pro fim da fila mesmo validada; só volta com PESSOA em risco. Prova vinda de canal
> de animação 3D prova o formato, não o assunto. Princípio com porquê, sem nota de corte fixa. Calendário: 1/dia até 31/12,
> **2/dia a partir de 01/01/2027** (2º horário a decidir).

> **GANCHO FORTE (dono 03/12 — dados do Studio, `dados/studio_diagnostico_2026-12-03.md`):** o alcance do Short é decidido pelo 1º quadro + 1ª frase no teste do Feed, não só pela retenção (cadeira 63% ficaram → 28,9 mil views; canhão 70,6% → 1,8 mil). Nenhum vídeo chegou à meta de 78%. Todo tema recomendado ganha, junto da nota 0–12, o **TESTE DO GANCHO** (precisa de 4 "sim" de 5): (1) o 1º quadro mostra um OBJETO/trabalho que qualquer brasileiro reconhece (cadeira, porta, moto, caminhão), não coisa técnica distante; (2) o 1º quadro tem ação, perigo ou absurdo SEM áudio; (3) a 1ª frase é afirmação de risco/absurdo com ≤ 8 palavras ("feito pra explodir", "sem paraquedas", "tranca melhor que a chave"); (4) quem não sabe nada do assunto sente medo ou espanto em 2 s; (5) a explicação não cabe no 1º quadro (a lacuna fica aberta). Cada tema mostra o gancho proposto (frase + quadro 0). Dados do Studio 03/12: gancho que DESCREVE uma estrutura parada («Isso é um navio…», «Repara nas rodas…», «Essa estrada passa…») fica com 43–59% e o que põe uma PESSOA/bicho em risco ou reação («devia ser um acidente fatal», «arriscou tudo», «feito pra explodir») fica com 77–81%: o gancho tem que ter CONSEQUÊNCIA PARA ALGUÉM nos 2 primeiros segundos. Carro/caminhão foi o pior assunto (mediana 1,3 mil, n=3): só 1 vídeo-teste. Gancho e loop sempre em clipe REAL (nunca IA). Postagem: só 06:00 até 31/12 — o teste é de gancho (1 variável por vez); a partir de 01/01/2027 são 2 por dia (BÍBLIA §0h).

> **RADAR DO BRASIL PRIMEIRO (dono 01/12: "já pesquisar sabendo do que está sendo mais falado/pesquisado, tipo avião, e
> recomendar com a maneira que a gente já faz: conteúdo gringo do mesmo nível ainda não postado no Brasil").** Antes de
> escolher os 3 temas, montar a lista de ASSUNTOS QUENTES no Brasil e cruzar com os gringos validados:
> 0. **BUSCA DO YOUTUBE BR (dono 01/12, o ponto principal):** `python3 -m viitu.buscas_yt` → as perguntas de curiosidade
>    que o Brasil MAIS digita agora na busca do YouTube (autocompletar, posição 1 = mais buscada) e
>    `python3 -m viitu.buscas_yt <assunto> …` → nota de busca 0–100 de cada candidato + as buscas reais. O tema escolhido
>    casa com uma BUSCA REAL (ex.: "como funciona a fita métrica"), e o TÍTULO e a descrição usam essa frase exata
>    (foi assim que o vd018 apareceu para quem buscou "avião"). **A busca SOMA, não substitui (dono 01/12):** o tema
>    continua tendo que passar em TUDO o que já define um bom tema (clima/pulo do gato, tipo sem repetir o anterior,
>    prova gringa com views da API, nota ≥ 9, lacuna ou ângulo em PT-BR, imagem); entre os aprovados, preferir os que
>    casam com o que o Brasil está buscando. Não é para repetir o assunto do último viral.
> 1. `python3 -m viitu.tendencias` (Google Trends "em alta agora" BR, RSS — funciona na nuvem; o Explore/interesse 12 meses
>    costuma dar 429 daqui) → separar só o que vira OBJETO/MÁQUINA/PROFISSÃO/LUGAR com pulo do gato (ex.: "navio",
>    "jeep renegade" → carro/navio; ignorar loteria, política, fofoca).
> 2. Termos de pesquisa do próprio canal (print do Studio: no vd018 o termo "avião" trouxe 16,5% da busca) e notícias da
>    semana (WebSearch) ligadas a aviação, carros, guerra/forças armadas, obras, trens, navios, profissões extremas.
> 3. `python3 -m viitu.quente` quando a chave da API do YouTube voltar (hoje sem permissão → dados/plano_b.md).
> 4. Para cada assunto quente: achar o Short GRINGO validado do mesmo assunto (dados/provas.jsonl, vidIQ outliers,
>    WebSearch TikTok/X) sem versão forte em PT-BR → esse vira tema 🔥. Cada tema mostra: assunto quente + motivo
>    (manchete/termo) + prova gringa + pulo do gato. Pelo menos 1 dos 3 temas sai do radar; os outros podem ser evergreen.
> 5. Ressalva honesta: assunto quente ajuda, mas não é prova — no vd018 a busca foi só 2,6% das views (96% veio do feed).

> **CLIMA DO CANAL (dono 28/11, BÍBLIA §0e): "Especialista de Boteco"** — só entra tema que tem um PULO DO GATO para contar ("te explico como funciona, do meu jeito malandro"). Cada tema recomendado diz em 1 linha qual é o pulo do gato. **Filtro primeiro, views depois:** usar `edicao/clima_temas.md` (os 4 tipos de vídeo do canal + checklist de 5 perguntas, precisa de 4 "sim" + a fila de temas já medidos que passam no clima). Cada tema mostra o TIPO (1 defeito de propósito · 2 como esse cara não se ferra · 3 truque dentro da máquina · 4 motivo que ninguém conta) e não repete o tipo do vídeo anterior.

> **NICHO DE ESTILO (dono 26/11, BÍBLIA §0c):** os 3 temas vêm das categorias fixas (flagrante do cotidiano · habilidade/
> trabalho extremo · história curta de pessoa/personalidade · invenção visual chocante), não da "família do dia" do
> calendário (que vira só sugestão). Cada tema diz se cabe em **12–18 s** e passa na **regra dos 75%+** (1ª cena + 1ª fala
> seguram sozinhas). Precisa de explicação prévia longa → guardar.
> **MÉTODO DO DONO 26/11 (vale sobre o resto):** lacuna PT-BR NÃO é obrigatória — tema que já existe em PT entra com
> ângulo/ritmo diferente. Prova = Short gringo de 30–90 dias com views desproporcionais aos inscritos. Todo tema passa nos
> 3 pilares (curiosidade imediata na 1ª frase · impacto visual sem áudio no 1º quadro · assunto universal) e é marcado
> com o estilo: urbano/cotidiano (perigo oculto) · invenção visual chocante · história intensa de bastidores. Fontes
> extras: comunidades de curiosidades/notícias incomuns (histórias estouram lá antes de virar vídeo).

> **Regras do dono:** `edicao/BIBLIA.md` (manda em tudo; não alterar sem autorização) · planta técnica: `edicao/formato.md`.
> **Formato do dia:** cada tema recomendado vem com o FORMATO (`edicao/formatos.md`: processo, motivo_oculto, por_dentro, erro_perigo, invencao, recorde_historia, tiro_curto). Siga o rodízio de `formatos.json` (nunca o mesmo formato 2 dias seguidos; processo de bruto cronológico tem prioridade).

> Tema bom também precisa de IMAGEM: antes de recomendar, confira que existem ≥ 7 fontes reais prováveis
> (busca web TikTok/X/Instagram, contas oficiais) e que o fato ainda vale hoje. Ver `edicao/reclamacoes.md`.

Objetivo: entregar **3 temas** verificados com números reais, curtos de ler no celular.
O usuário escolhe um e seguimos para `/clipes` e `/roteiro`.

## Antes de tudo: quem estourou pede continuação (dono 24/12)
Ler a seção **"Pedem continuação"** de `dados/desempenho.md`. Havendo fila, 1 dos 3 temas sugeridos é a continuação
(outro ângulo do mesmo universo, formato visual diferente, sem "parte 2" — `edicao/matriz_702010.md`). Ela passa pelos
mesmos filtros (nota UAU, imagem livre) e não precisa de prova gringa: a prova é o nosso próprio vídeo.

## Passos

1. **Dia:** use o dia que o usuário disse (o dia em que o vídeo será POSTADO). Sem dia, use amanhã.
   Leia `calendario.json` para saber a família do dia.

2. **Chave:** se `python3 -m viitu.tema ...` der erro de chave/permissão, NÃO peça a chave no chat:
   diga ao dono para colocá-la nos secrets do ambiente (ou no `.env`, fora do git) e pare aqui.

3. **Candidatos:**
   ```
   python3 -m viitu.tema candidatos <dia>
   ```
   Se quiser, acrescente buscas com `--extra "termo"` (em inglês/espanhol) para variar.

0a. **Classificação sem Gemini (padrão desde 18/11):** `python3 -m viitu.radar` coleta (cota de busca, guardada em
   cache do dia) e sai com código 2 pedindo classificação. O Claude lê `dados/pesquisas/<hoje>_candidatos.json`,
   classifica cada título com os campos da instrução (categoria, gatilho, tema_pt, buscas_pt, porque, cara_do_canal,
   descartar), grava `dados/pesquisas/<hoje>_classificacao.json` como `{"itens": [...]}` e roda o radar de novo
   (não gasta cota de busca). Gemini só com `--gemini`.
0. **RADAR (pesquisa conjunta, sempre primeiro):** antes, salve os IDs dos outliers/trending do vidIQ em
   `dados/pesquisas/<hoje>_vidiq.json` (lista de IDs). Depois `python3 -m viitu.radar --top 6`: junta Shorts do nicho
   dos últimos 10 dias (views/hora) + 90 dias (validação) + vidIQ + Google Trends, classifica e dá nota 0–100
   (frescor 25 · força 25 · categoria 20 · lacuna PT com 3 buscas 20 · cara do canal 10). Gasta ~5 mil da cota da API
   (10 mil/dia): rode o radar ANTES de outras buscas. Os passos abaixo só refinam os 3 melhores do radar.

   **Cota da API do YouTube acabou? O projeto NÃO para** — radar pelo vidIQ (cota própria): `vidiq_trending_videos`
   (sortBy recentVphEngaged, últimos 10 dias) + `vidiq_outliers` (publishedWithin thisMonth, sort vph) + lacuna com
   `vidiq_youtube_search` (regionCode BR, 2 frases) + `vidiq_instagram_tiktok_outlier_search` (tema em 2+ plataformas =
   hype confirmado). Views continuam pelo `viitu.provar` (videos.list não gasta a cota de busca).

3. **O que está quente AGORA (primeiro passo, sempre — dono: "vídeo que até minha avó já viu não serve"):**
   `python3 -m viitu.quente` → Shorts do nicho publicados nos últimos 7 dias ordenados por views/hora (API do YouTube,
   EN e PT) + Google Trends em alta no BR/EUA. Depois de ter os 3 candidatos: `python3 -m viitu.tendencias "<tema 1>" "<tema 2>"
   "<tema 3>"` (interesse de busca no YouTube BR, 0–100, mesma escala) — desempate, não prova. Tema fresco com porquê forte entra como 🔥 (vale mais que o validado antigo).

3a. **vidIQ (preferência do dono, sempre):**
   - **Base = gringo validado sem versão no Brasil:** `vidiq_outliers` com `contentType: short`,
     `language: en` (e às vezes `es`), keyword da família do dia, `minViews: 1000000`. Breakout ≥ 3x = prova forte.
   - **Tema quente (hype):** `vidiq_trending_videos` e `vidiq_keyword_research` `mode: rising` `period: week`
     (niche "curiosidades"/"engineering"). Se um assunto do momento encaixar no canal (tem "porquê" para
     explicar), ele entra como uma das 3 opções, marcado 🔥, mesmo sem a validação de 2 anos — hype não espera.
   - Cada chamada gasta 5 créditos (150 POR MÊS, renova dia 17: ~20 por semana para tema). Views do vidIQ são pista; o número mostrado ao dono
     sai do `viitu.provar`.

3b. **Pesos de categoria/gatilho já estão na pontuação** (ver "Lógica de escolha" abaixo).
   Priorize: motivo oculto de objeto, recorde/"mais caro", perigo/erro, mito desmentido.
   Evite como tema principal: animal estranho sem "porquê", comida, corpo/saúde, truque, "olha isso".

4. **Agrupe por TEMA**, não por vídeo: o mesmo tema em vários canais = demanda comprovada (bom sinal).
   Descarte:
   - temas em `dados/temas_feitos.md`;
   - datas comemorativas de outros países (ex.: Diwali), temas sem "porquê" a explicar,
     conteúdo que dependa de idioma falado.

5. **Nota 0–12** (critérios abaixo). Fique com os ~6 melhores com nota ≥ 9.

6. **Lacuna PT-BR** para cada um dos ~6:
   ```
   python3 -m viitu.tema lacuna "<tema em português, como um brasileiro buscaria>"
   ```
   **Rode 3 frases diferentes** (o assunto, o objeto + "por que não", o ângulo da pergunta). No vd005 ("pássaro x avião")
   a lacuna deu vazia, mas a A vida é uma maravilha tinha 2,6 mi com "Por que não colocam tela no motor do avião?".
   ATENÇÃO: o veredito do script olha só views. **Leia os títulos em PT** e julgue se são
   o MESMO tema e o MESMO ângulo. Vídeo PT de assunto diferente não conta como concorrência.

7. **Escolha 3**: maior nota + lacuna real + demanda em 2+ canais. Prefira variedade entre os 3.

8. **Responda neste formato** (curto, para celular), sem tabelas largas:

```
📅 <Dia> — <Família>

1️⃣ <TEMA EM UMA FRASE> — nota X/12
• Prova: <views> em <canal> (<N>x a média do canal) — <link>
• Outros canais com o tema: <N> (até <maior views>)
• Em PT-BR: não existe / fraco / forte (<motivo em 5 palavras>)
• Ângulo Viitu: <a pergunta oculta que a narração responde>
• Título: <sugestão, 4–8 palavras, 1 emoji>

2️⃣ ...
3️⃣ ...

👉 Qual você quer? (responde 1, 2 ou 3)
```

9. Registre a pesquisa: os JSON ficam em `dados/pesquisas/` (já salvos pelo script).
   Quando o usuário escolher, adicione o tema em `dados/temas_feitos.md` com a data prevista de postagem,
   faça commit e push.

## Regras
- Antes de mostrar qualquer vídeo ao dono: `python3 -m viitu.provar <link> --papel validacao|bruto` e copiar a linha (rótulo + views conferidas + link).
- **Nunca invente números.** Todo número vem da saída do script.
- Cota: cada `candidatos` gasta ~600 unidades, cada `lacuna` ~100. Limite diário grátis: 10.000.
- O vídeo estrangeiro é **prova de demanda e fonte de informação**; a imagem do nosso vídeo
  vem de outra fonte (ver `/clipes`).


## Lógica de escolha (625 vídeos de 3 canais BR — `hall_da_fama/logica_temas.md`)
1. Fonte = temas evergreen que já viralizaram lá fora (em média 1,5 a 2 anos antes). Pré-validação é
   obrigatória, mas não separa sucesso de fracasso.
2. O que separa é CATEGORIA + GATILHO (mediana de views):
   🥇 motivo oculto de objeto/design (A vida 2,5M · GeneralTV 930k · KSO 2,7M) · 🥈 recorde/escala/"mais caro"
   (2,0M · 1,9M) · 🥉 perigo/erro/segurança (1,4M · 979k). Gatilhos fortes: dinheiro/escala, mito desmentido,
   motivo oculto, perigo/medo, processo revelado. Fracos: animal estranho, comida, corpo/saúde, truque,
   lugar/cultura, "olha isso" sem explicação; título com pergunta direta ("Você conseguiria…?") ou vago.
3. `viitu/tema.py` aplica PESO_CATEGORIA e PESO_GATILHO, busca temas de até 2 anos com ≥ 2M views.
4. Bônus: tema cujo mecanismo dá uma boa ANIMAÇÃO 3D (o canal explica o "porquê" desenhado).

## Nota 0–12 (0 a 2 por critério; produzir só com ≥ 9)
Objeto do dia a dia · pergunta concreta (Por que / Como / O que acontece se) · resposta não aparece na imagem ·
resposta surpreendente · afeta a vida de quem assiste · imagem forte para o frame 0.
Validação: Short em outro idioma com views ≥ 3× a mediana do próprio canal e sem versão forte em PT-BR.

## Tema que já existe em PT-BR: outro ÂNGULO
Se a lacuna mostrar vídeos em português do mesmo tema (mesmo fracos):
`python3 -m viitu.tema angulo "<tema>" "<busca em PT>"` e escolha um ângulo que nenhum usou (outro porquê,
consequência, conexão com o Brasil, mito desmentido, número surpreendente).

## TESTE DO SUJEITO + ENCAIXE DE FORMATO (dono 15/12, BÍBLIA §0i)
Cada tema recomendado ganha 2 linhas: **Sujeito:** quem/o quê aparece e de onde vem a imagem (real livre · licenciada · personagem 3D · não dá → guardar o tema). Tema cujo sujeito não tem imagem real nem cabe no 3D é descartado. **Formato que encaixa:** F2 flagrante real (existe filmagem livre/licenciada forte do sujeito, 10–15 s) · F3 história de pessoa (sem filmagem: personagem 3D + raio/cenário real de apoio, 20–25 s) · F4 explicação longa (mecanismo que precisa de passos, 45–60 s) · F1 3D ~20 s. O formato sai do TEMA, equilibrando o teste (`dados/experimentos.md`) pela semana, não de uma tabela fixa.
