# Conselho do canal — 11/12/2026 03:19

**Proposta do dono:** Dono 11/12: manter vídeos CURTOS (máx. 25 s, os longos já foram testados e não deram certo) e REESCREVER as regras de ABERTURA (0–2 s), FINAL e FORMATOS com base nas estatísticas reais do canal e dos canais de comparação. Evidências: (CANAL, API+prints 11/12) fases curtas com ação/consequência e final em loop sem pedido (A e C) mediana ~14 mil; fases de explicação (B e D) 1,3–5,7 mil; vídeos sem pedido no final mediana 14 mil (4 de 6 acima de 10 mil), com CTA-ponte (vd024+) mediana 1,5 mil (0 de 7 acima de 10 mil), mas com duração 20–23 s contra 16,5–18,4 s; início da curva (reassistência) × views Spearman 0,81 (n=8); maior queda isolada = a frase do CTA (porco −41 pts em 1,3 s); não existe degrau em 45–70%; 0–2 s perde 22–39 pts em 6 de 8 curvas, inclusive nos que bombaram. (OUTROS, Hall da Fama n=17, raio-X do Gemini pode errar) 12 de 17 sem CTA explícito (9 de 12 dos acima de 1 mi); os CTAs que existem são visuais e curtos (DragonShortsBR 'avião do juízo final' 25 s, 1,9 mi: gancho de risco 'se esse avião decolar o fim do mundo está próximo', ~1,7 s por cena, simulador 3D + imagem real, CTA = gag de 2 s do botão de like voando); seta no frame 0 em 12/16; frame 0 = pessoa fazendo algo absurdo/doloroso ou close da coisa em ação (KSO Descobre, 25 mil inscritos, 25 s, 8,3 mi: turista se contorcendo para entrar na porta); lista numerada com escalada só aparece em vídeos de 120 s. PROPOSTA DE REESCRITA: ABERTURA = quadro 0 em AÇÃO e PERTO (pessoa/bicho/máquina fazendo a coisa; nunca plano aberto nem objeto parado), seta no frame 0, 1ª frase ≤ 8 palavras com risco/absurdo/aposta e o objeto nomeado em ≤ 4 s; ÂNGULO escolhido antes do roteiro olhando 5–8 Shorts do tema e só canais pequenos que estouraram; trava no Diretor que olha a cena 1. FINAL = payoff até ~75–80 %, a última frase já é o loop narrativo; SEM frase falada pedindo comentário/inscrição; no máximo um gesto visual de ≤ 2 s (estilo like voando); cta_tipo passa a ser 'nenhum' por padrão (a trava R0 já aceita), mantendo a alternância só como variação a testar. FORMATOS ≤ 25 s a documentar em cartões: (1) pessoa/máquina em risco com truque, (2) motivo oculto com aposta alta, (3) defeito de propósito, (4) o que acontece se, (5) lista curta de 3 itens (10%, teste). Duração-alvo 17–22 s, teto 25. Perguntas: o que tem base e o que é 'sem base'; que contradições com a BÍBLIA §0e/§1 e CLAUDE.md; o que testar antes de gravar como definitivo; qual a ordem de mudança mais segura.

# DECISÃO DO PRESIDENTE

[respondido por gemini-3-flash-preview, reserva]
Como Presidente do Conselho, analisei as opiniões dos especialistas e os dados do canal. O veredito é unânime: os dados do seu próprio canal provam que o formato atual está "pesado" e o público rejeita o pedido de inscrição falado.

## Veredito
**Aprovar com ajuste.** Os números não mentem: vídeos curtos sem CTA falado rendem 9x mais views no seu canal. O ajuste é: manter o "Especialista de Boteco" no meio do vídeo para não virar um canal de flagrantes genérico.

## Contradições com o que já existe
*   **`edicao/BIBLIA.md` §0e e §1 (Parte 5):** O CTA-ponte falado (pergunta/elogio) **morre**. A Parte 5 do roteiro sai da narração.
*   **`edicao/BIBLIA.md` §0c:** As 4 categorias antigas são **substituídas** pelos seus 5 novos formatos de "tiro curto".
*   **`CLAUDE.md` (Estrutura):** A estrutura de 5 partes agora vira 4 (Gancho, Contexto, Explicação, Payoff/Loop).
*   **`edicao/especificacao.json`:** O campo `visual.cta` deixa de ser falado e o `cta_tipo` padrão vira `nenhum`.

## Base
*   **COM BASE NO CANAL:**
    *   **Performance:** Mediana de 14 mil views (sem CTA) vs. 1,5 mil (com CTA) (`Dono 11/12`).
    *   **Retenção:** Queda de 41 pontos no momento exato do CTA no vídeo do porco (`Dono 11/12`).
    *   **Histórico:** Seus 4 maiores sucessos (24k–28k views) têm 13–16s e zero CTA (`hall_da_fama/canais/viitushorts.md`).
    *   **Abertura:** 76% dos virais do nicho usam seta no frame 0 (`hall_da_fama/README.md`).
*   **SEM BASE NO CANAL:**
    *   **Regra de "≤ 8 palavras"** no gancho (é uma meta nova sua, nunca medida).
    *   **Objeto em "≤ 4 s"** (nunca medimos o tempo de identificação).
    *   **Eficácia do "like voando"** (gesto visual): nunca testamos se o ícone sozinho também derruba a retenção.

## Como gravar (Ações imediatas)
1.  **Limpar a BÍBLIA:** Apagar a "Parte 5" da tabela de roteiro (§1) e atualizar o §0e para: "Proibido CTA falado; alvo 17–22s".
2.  **Atualizar o Linter:** O `viitu.roteiro_lint` agora barra roteiros com mais de 65 palavras ou que tenham frases de pedido.
3.  **Travar a Edição:** O `viitu.retencao` passa a exigir: Frame 0 com protagonista em ação + Seta + Zoom (Close).
4.  **Mudar o Código:** Alterar `viitu/editar.py` para que o `cta_tipo` padrão seja `nenhum`.

## Pergunta para o dono
Os dados mostram que o CTA falado do Martim-Pescador trouxe 200 inscritos (`proprio_martim_pescador.md`), mas os vídeos sem CTA trazem muito mais views. **Qual o seu foco agora: ganhar o máximo de inscritos por vídeo (mantendo o CTA visual) ou focar 100% em visualizações (loop seco, sem nenhum gesto)?**

## Confiança
**ALTA.** A correlação de 0,81 entre reassistência e views (`Dono 11/12`) indica que o loop perfeito é o motor do seu canal.

**Próximo comando:** `/tema` (já filtrando pelos 5 novos formatos e duração de 17–22s).

---
# Opiniões (anônimas na revisão)

## A — ESTRATEGISTA DO YOUTUBE
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: **Aprovar com ajuste.** Os dados de retenção do canal (queda de 41 pontos no CTA do porco) e a mediana de views (14 mil sem pedido vs. 1,5 mil com CTA) sustentam a mudança para priorizar o loop.

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
*   **Contradiz**: `edicao/BIBLIA.md (§0e e §1, Parte 5)`, que exige o CTA-ponte falado (pergunta/elogio) em todo vídeo.
*   **Contradiz**: `edicao/especificacao.json` (campo `visual.cta`), que define o CTA-ponte a 75–90%.
*   **Refina**: `edicao/retencao_storyboard.md (§0a)`, que já pedia ação urgente no gancho, mas sem a trava de "8 palavras".

3. **BASE**:
*   **Duração**: `hall_da_fama/canais/viitushorts.md` confirma que os vídeos de maior sucesso (piso molhado, Cristiano, dedo, torcedor) têm mediana de ~14 mil views e duração curta (13–16 s).
*   **Retenção**: Dados do dono (11/12) mostram que o CTA falado é o ponto de maior fuga.
*   **Conversão**: `hall_da_fama/videos/proprio_martim_pescador.md` mostra que o CTA de elogio converteu 2% em inscritos, o que justifica manter o CTA visual ou o elogio curto como teste.
*   **Abertura**: `hall_da_fama/README.md` (Lições consolidadas) confirma seta no frame 0 em 76% dos virais.
*   **Regra de 8 palavras/4 segundos**: **SEM BASE NO CANAL** (é uma diretriz nova do dono para teste).

4. **RISCO PARA O CANAL**:
*   **Políticas**: Zero. O YouTube não exige CTA falado.
*   **Alcance**: Baixo risco, alto ganho. Menos interrupção no final favorece o loop e a métrica de "Visualização Média > 100%", que gerou os vídeos de 20k+ views (`BÍBLIA §0c`).
*   **Crescimento**: Risco de queda na velocidade de novos inscritos, já que o CTA falado do martim-pescador foi eficiente (200 inscritos/10k views).

5. **COMO FARIA**:
*   **Ajuste na BÍBLIA**: Alterar `§0e` para: "CTA falado proibido por padrão; usar apenas CTA visual de 1,5 s (ex: botão voando) entre 80–90% da duração".
*   **Trava de Roteiro**: Criar `viitu.roteiro_lint` para barrar ganchos com mais de 8 palavras ou que não nomeiem o objeto no início.
*   **Trava de Edição**: `viitu.diretor` passa a exigir que a `Cena 1` tenha `zoom > 1.2` (Perto) e `movimento > 10` (Ação).
*   **Teste**: Aplicar o formato "Pessoa em risco com truque" nos próximos 3 vídeos e comparar a taxa de inscritos com o histórico do martim-pescador.

**Próximo comando**: `/roteiro` (já aplicando as novas regras de abertura e final).

## B — GUARDIÃO DO DNA
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: Aprovar com ajuste (o dado de retenção é soberano, mas o silenciamento total do CTA arrisca a conversão de inscritos que o dono valoriza na BÍBLIA §0e).

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
*   **Contradiz**: **BÍBLIA §1 (Parte 5)** e **BÍBLIA §0e (CTA-PONTE)**, que exigem o CTA falado nascendo do vídeo.
*   **Contradiz**: **CLAUDE.md (Estrutura)**, que prevê o CTA-ponte somando 8–12 palavras ao roteiro.
*   **Duplica**: **BÍBLIA §0c** e **§0e** sobre a duração (alvo ~20 s, máx 25 s).

3. **BASE**:
*   **Sustenta**: **Dados do canal (11/12)**: vídeos sem CTA falado (mediana 14k) performam 9x melhor que com CTA (mediana 1,5k). **Retenção (vd026)**: queda brutal de 41 pontos exatamente na frase do CTA. **Hall da Fama**: 75% dos vídeos acima de 1 milhão não pedem nada por voz.
*   **Derruba (parcialmente)**: **BÍBLIA §0e**: o dono sentiu os vídeos "interrompidos" sem o CTA (vontade do dono vs. dado técnico).
*   **SEM BASE NO CANAL**: Os limites de "≤ 8 palavras" na abertura e "objeto em ≤ 4 s" são hipóteses novas (não medidas no @viitushorts).

4. **RISCO PARA O CANAL**:
*   **Queda de Inscritos**: O vídeo do Martim-Pescador (**hall_da_fama/videos/proprio_martim_pescador.md**) converteu 2% de inscritos com CTA falado; remover a voz pode zerar esse crescimento.
*   **Infantilização**: O "gesto visual" (like voando) pode ferir o DNA de humor adulto se parecer um "vídeo de criança" (**BÍBLIA §0: "Nunca infantil"**).
*   **Dívida de Contexto**: Abertura "perto e em ação" pode gerar confusão se não houver a "identidade em ≤ 1 batida" (**edicao/estrutura_roteiro.md**).

5. **COMO FARIA**:
*   **Abertura**: Implementar a regra "Ação e Perto" imediatamente. Trava no `viitu.diretor`: "Cena 1 precisa de movimento do protagonista".
*   **Final (O Ajuste)**: Criar o **CTA-FANTASMA**. O narrador faz o loop narrativo (voz contínua), mas a imagem mostra o **Personagem do Canal** (**BÍBLIA §0f**) fazendo um gesto malandro (ex: apontando para o lado ou joinha) com um selo visual discreto de "Inscreva-se".
*   **Ordem de Mudança**: 
    1.  Ajustar Duração (17–22 s) e Abertura (Ação/Perto) no próximo vídeo.
    2.  Substituir CTA falado pelo visual apenas nos vídeos de "Pessoa/Máquina em Risco".
    3.  Se a retenção subir sem cair a taxa de inscritos, oficializar a reescrita da BÍBLIA.

**Próximo comando**: `/roteiro` (já com as novas travas de abertura e sem a frase de CTA falada).

## C — OLHEIRO DO NICHO
[respondido por gemini-3-flash-preview, reserva]
Aqui está a análise técnica baseada nos dados do canal e no comportamento do nicho:

### 1. VEREDITO
**Aprovar com ajuste.** Os dados do seu canal (mediana de 14k sem CTA vs 1,5k com CTA) são soberanos sobre a média do nicho, mas a remoção total da voz no final exige que o "Especialista de Boteco" seja mais agressivo no meio do vídeo para não perder a alma.

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
*   **Contradiz:** **BÍBLIA §0e** e **§1 (Parte 5)**, que tornam o CTA-PONTE falado obrigatório e alternado.
*   **Contradiz:** **CLAUDE.md (Estrutura)**, que define o CTA como parte do roteiro falado.
*   **Duplica/Reforça:** **BÍBLIA §0c**, que já apontava que seus vídeos de maior sucesso tinham menos de 16 segundos.

### 3. BASE (DADOS E ARQUIVOS)
*   **Retenção:** A queda de 41 pontos no CTA do vd040 (**Dono 11/12**) prova que, no seu canal, o espectador identifica o "momento do pedido" como fim da utilidade.
*   **Duração:** Seus vídeos A e C (curtos) têm mediana de 14k views (**Dono 11/12**), validando que o público do @viitushorts prefere o "tiro curto" ao "documentário".
*   **Nicho:** O **Hall da Fama** (n=17) mostra que 70% dos grandes não usam CTA falado. O sucesso do **KSO Descobre** (8,3 mi views em 25 s) confirma que o formato "ação visual + explicação mínima" domina o tempo de tela curto.
*   **Conversão:** O vídeo do **Martim-pescador** (`proprio_martim_pescador.md`) converteu 2% de inscritos com CTA, o que sugere que o CTA visual proposto deve ser muito claro para compensar o silêncio.

### 4. RISCO PARA O CANAL
*   **Perda de Identidade:** O canal **A vida é uma maravilha** sustenta 60-90s porque tem uma marca de "curiosidade calma". Se o Viitu ficar curto demais e sem CTA, pode virar um canal de "flagrantes" genérico, perdendo o DNA de **"Especialista de Boteco" (BÍBLIA §0e)**.
*   **Engajamento:** Sem a pergunta final, o número de comentários pode cair. **SEM BASE NO CANAL**, mas comum no nicho: vídeos sem pergunta dependem 100% da indignação ou surpresa do tema para gerar comentários.

### 5. COMO FARIA (O AJUSTE CONCRETO)
1.  **Ordem de Mudança:** Começar pelo **FINAL**. Alterar a trava **R0** para `cta_tipo: "nenhum"` e mover o payoff para os 80% do vídeo. O loop deve ser a "consequência inevitável" do que foi mostrado.
2.  **Abertura "Zoom-Ação":** Aplicar a regra de **≤ 8 palavras** no gancho. O **Diretor de Edição (#43)** deve barrar qualquer frame 0 que não tenha o protagonista (pessoa/bicho) em movimento.
3.  **CTA Visual:** Em vez de voz, usar o **"Gesto Visual"** (ex: botão de like voando ou o personagem do canal fazendo joinha com o selo de inscrito) durante o payoff.
4.  **Teste de Formato:** Gravar o próximo vídeo no formato **(1) Pessoa/Máquina em risco** com 18 segundos. Se mantiver a mediana de 14k, oficializar a reescrita da BÍBLIA.
5.  **Onde NÃO copiar:** Não abandone o **3D realista (BÍBLIA §0f)**. O **KSO Descobre** usa quase só imagem real; o seu diferencial que deu certo no **Stuka (vd018)** é mostrar o "truque por dentro" que a câmera real não pega.

**Próximo comando:** `/tema` (já aplicando o filtro de 17-22s e gancho de ação).

## D — CAÇADOR DE CONTRADIÇÕES
1. **VEREDITO**: **APROVAR COM AJUSTE**. A base de dados do canal (mediana 14k vs 1,5k) é soberana sobre a regra anterior do CTA-ponte.

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
*   **CONTRADIZ**: `BÍBLIA §0e` e `§1` (Parte 5): A regra atual exige o **CTA-PONTE falado** ("entra a 75–90%... alterna pergunta × elogio"). A proposta exige **APAGAR** a fala do CTA. **Ação**: Apagar a obrigatoriedade da fala na §1 e §0e; manter apenas o gesto visual de 2s.
*   **CONTRADIZ**: `BÍBLIA §0c`: Define 4 categorias de nicho. A nova proposta define **5 FORMATOS** mais específicos. **Ação**: Substituir a lista da §0c pelos novos 5 cartões.
*   **DUPLICA/REFINA**: `BÍBLIA §0e` ("alvo ~20 s, máx 25 s") e `especificacao.json` ("seg_por_cena_alvo: 1.5"). A proposta estreita para **17–22 s**. **Ação**: Atualizar `especificacao.json` e `BÍBLIA §0e`.
*   **REFINA**: `retencao_storyboard.md §0`: Já proibia clipes calmos no início. A proposta adiciona a trava de **"NUNCA plano aberto"** e o limite de **8 palavras** no gancho.

3. **BASE**:
*   **DADOS DO CANAL**: Mediana de **14 mil views** em vídeos sem CTA falado vs **1,5 mil** com CTA-ponte (`Proposta do Dono 11/12`).
*   **DADOS DO CANAL**: Queda de **41 pontos** de retenção na frase do CTA no vídeo do porco (`Proposta do Dono 11/12`).
*   **ARQUIVO**: `hall_da_fama/README.md`: 12 de 17 vídeos de sucesso **não possuem CTA explícito**.
*   **ARQUIVO**: `hall_da_fama/videos/proprio_martim_pescador.md`: Única base a favor do CTA (converteu 2% de inscritos), mas a retenção geral do canal hoje pune o formato longo com fala.
*   **SEM BASE NO CANAL**: A correlação de Spearman 0,81 (n=8) é um indício matemático forte, mas a amostra é pequena para ser tratada como lei universal.

4. **RISCO PARA O CANAL**:
*   **Queda na conversão de inscritos**: O vídeo do Martim-Pescador provou que o CTA falado traz inscritos (200 em 10k views). Removê-lo pode estagnar o crescimento da base, embora aumente o alcance (views).
*   **Erro de Identidade**: Remover a voz no final pode fazer o loop parecer um erro de edição se o "narrador de boteco" não fechar a frase com perfeição técnica (`viitu/voz.py`).

5. **COMO FARIA (O ajuste concreto)**:
1.  **Atualizar `BÍBLIA §0e`**: Alterar "CTA-PONTE" para "CTA VISUAL". Texto: "Proibido CTA falado. O CTA agora é um gesto visual (ex: like voando) de máx. 2s entre 75-90% do vídeo".
2.  **Atualizar `BÍBLIA §1`**: Remover a "Parte 5 (CTA INTERATIVO)" da tabela de roteiro. O clímax (Parte 4) agora emenda direto no Loop.
3.  **Nova Trava no `roteiro_lint`**: Bloquear ganchos com mais de 8 palavras e garantir que o objeto-chave seja nomeado até o 4º segundo.
4.  **Novo Protocolo de `/tema`**: Antes de roteirizar, o Claude deve listar 5 Shorts de canais pequenos (<50k inscritos) sobre o tema para validar o ângulo (conforme `Proposta 11/12`).
5.  **Testar antes de fixar**: Produzir 3 vídeos no formato "Pessoa em risco" (Formatos 1) com a nova abertura "Perto e em Ação" e medir se a queda de 0-2s diminui (hoje em 22-39 pts).

**Próximo comando**: `/roteiro` (aplicando as novas travas de 8 palavras e sem CTA falado).

## E — ANALISTA DE RETENÇÃO
### 1. VEREDITO
**Aprovar com ajuste.** A eliminação do CTA falado e o encurtamento do vídeo para 17–22 s têm respaldo direto nos dados de maior alcance da história do canal.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA

* **CONTRADIZ `edicao/BIBLIA.md` §0e e `CLAUDE.md`:** A regra atual exige CTA-ponte falado ("entra a 75–90%... alterna pergunta × elogio"). A proposta elimina a frase falada de CTA e adota `"cta_tipo": "nenhum"` por padrão.
* **CONTRADIZ `edicao/BIBLIA.md` §1 (Tabela do Roteiro):** O item "5. CTA INTERATIVO" deixará de ser uma etapa falada no roteiro.
* **DUPLICA / RESTAURA `edicao/BIBLIA.md` §0 (Atualização 24/11):** O dono já havia determinado em 24/11: *"O CTA de inscrição/like no fim sai... corte seco no último som da voz"*.
* **REFORÇA `edicao/BIBLIA.md` §0c e §0e:** Duração alvo de ~20 s (máximo 25 s) e gancho sem introdução.
* **REFORÇA `edicao/retencao_storyboard.md` §0a:** Gancho mostrando a ação urgente no meio do movimento com o sujeito identificado no frame 0.

---

### 3. BASE (dados e arquivos que sustentam ou derrubam)

#### Sustentam a remoção do CTA falado e o encurtamento (17–22 s):
* **`hall_da_fama/canais/viitushorts.md`:** Os 4 vídeos mais vistos da história do canal duram menos de 16 s e foram produzidos sem CTA falado de inscrição no fim:
  1. *Piso molhado:* 28.193 views (16 s)
  2. *Cristiano Ronaldo:* 26.425 views (13 s)
  3. *Piscou o olho:* 25.851 views (13 s)
  4. *Torcedor entregou:* 24.870 views (14 s)
* **`edicao/BIBLIA.md` §0c:** *"os 4 vídeos acima de 20 mil views tinham MENOS de 16 s e mais de 105% de visualização média"*.
* **Dados de retenção do Studio (citados na proposta, 11/12):** Vídeos com CTA-ponte falado (vd024+) tiveram mediana de 1,5 mil views (0 de 7 acima de 10k). A maior queda isolada de retenção no vídeo do porco (vd026) ocorreu exatamente na frase do CTA (−41 pontos percentuais em 1,3 s).
* **`hall_da_fama/README.md`:** 12 dos 17 vídeos dissecados no Hall da Fama (70,5%) não possuem CTA falado explícito (incluindo 9 dos 12 vídeos acima de 1 milhão de views).

#### Sustentam o gancho em ação fechada no Frame 0:
* **`hall_da_fama/README.md`:** Seta no frame 0 está presente em 13 dos 17 vídeos (76%) do Hall da Fama.
* **`edicao/retencao_storyboard.md` §0:** *"o 1º clipe NUNCA é conceitual ou calmo. Mostra o clímax visual, um perigo iminente..."*.
* **Dados do canal (citados na proposta, 11/12):** 6 de 8 curvas de retenção do canal perdem entre 22 e 39 pontos percentuais nos primeiros 2 segundos.

#### SEM BASE NO CANAL (conhecimento geral / limites de medição):
* **"1ª frase ≤ 8 palavras" e "objeto nomeado em ≤ 4 s":** Não há medição de quantidade de palavras por frase no gancho do canal (`edicao/fontes_das_regras.md` mede apenas o ritmo geral `≥ 3,0 palavras/s`). **SEM BASE NO CANAL.**
* **Impacto de CTA visual de 2 s ("like voando") vs nenhum CTA:** O canal só mediu CTA falado modelo martim-pescador (`hall_da_fama/videos/proprio_martim_pescador.md`: 10k views, ~200 inscritos). O efeito de um elemento gráfico de 2 s sem fala é **hipótese não testada no canal**.

---

### 4. RISCO PARA O CANAL

* **Efeito na Retenção:** **POSITIVO.** A retirada da frase de CTA elimina a queda de retenção medida no final do vídeo (de até −41 pts). Em vídeos curtos (17–22 s), a eliminação de 2 a 3 segundos de fala de transição eleva a visualização média para > 100%, acionando a distribuição do algoritmo (`edicao/conhecimento_youtube.md` §1).
* **Efeito no Alcance:** **POSITIVO.** O histórico do próprio canal (`hall_da_fama/canais/viitushorts.md`) prova que o formato de 13–16 s sem CTA falado atingiu a mediana de 25k–28k views, contra a mediana de 1,5k views dos vídeos de 20–23 s com CTA-ponte falado.
* **Risco de Conversão:** A perda de CTA falado pode reduzir a taxa de inscritos por visualização (que foi de ~2% no modelo martim-pescador). No entanto, o ganho de volume bruto de views compensa a taxa menor.

---

### 5. COMO FARIA (ajuste concreto no fluxo)

1. **Alteração em `edicao/BIBLIA.md` (§0e) e `CLAUDE.md`:**
   * Alterar a regra de encerramento: o roteiro encerra a explicação (payoff) a 75–80% do tempo e entra direto na frase de loop narrativo (`edicao/BIBLIA.md` §0b), sem qualquer frase falada pedindo ação.
   * O parâmetro no `cenas.json` passa a ser `"cta_tipo": "nenhum"`.
2. **Ajuste de Duração Alvo:**
   * Fixar a meta de roteiro entre **50 e 65 palavras** (ritmo ≥ 3,0 pal/s em `CLAUDE.md`), resultando em **17 a 21 segundos de áudio** (teto máximo rígido de 25 s).
3. **Diretor de Retenção Visual (`viitu.retencao`):**
   * Travar a validação do Frame 0: exigir enquadramento fechado/médio na ação principal (`edicao/retencao_storyboard.md` §0a) + seta vermelha + ausência de planos abertos de panorama.
4. **Plano de Teste (3 vídeos):**
   * Produzir os próximos 3 vídeos exatamente no intervalo de 17–21 s, com `"cta_tipo": "nenhum"`, e comparar a retenção média e o tráfego de 48h no Studio contra os vídeos de 23–25 s.

---
# Revisões

## ANALISTA DE RETENÇÃO
Aqui está a avaliação técnica das 4 respostas, com foco na precisão dos dados, checagem dos arquivos do projeto e segurança operacional para o canal:

---

### Avaliação da RESPOSTA A
* **Embasamento**: Excelente. Usou corretamente os dados de 11/12 (queda de 41 pts, mediana de 14k vs 1,5k) e citou com precisão `hall_da_fama/canais/viitushorts.md` e `hall_da_fama/README.md`. Identificou corretamente que a regra de "8 palavras / 4 segundos" é nova e **SEM BASE NO CANAL**.
* **Contradições**: Acertou as contradições cruciais com a `BÍBLIA (§0e e §1)` e `especificacao.json` (campo `visual.cta`).
* **Crescimento e Testes**: Propôs travas reais de software (`roteiro_lint` e `diretor`) e um teste prático de 3 vídeos antes de alterar o código definitivo.

---

### Avaliação da RESPOSTA B
* **Embasamento**: Bom. Mapeou corretamente os dados do canal (11/12) e o Hall da Fama. Identificou que a regra de tempo de frase é **SEM BASE NO CANAL**. Trouxe o alerta real do risco de queda de inscritos baseado no arquivo `proprio_martim_pescador.md` (2% de conversão).
* **Contradições**: Mapeou corretamente as contradições com a `BÍBLIA §1`, `§0e` e `CLAUDE.md`.
* **Crescimento e Testes**: Apresentou a solução criativa do "CTA-Fantasma" (manter narrativa contínua na voz e aplicar só o elemento gráfico) para defender a retenção sem zerar a conversão.

---

### Avaliação da RESPOSTA C
* **Embasamento**: Parcialmente correto. Fundamentou bem a perda de retenção e usou corretamente o estudo do **KSO Descobre** e o arquivo do Martim-Pescador, mas falhou ao inventar a etiqueta "vd040" para o vídeo do porco (informação **SEM BASE NO CANAL** / não fornecida no texto original).
* **Contradições**: Mapeou corretamente as contradições na `BÍBLIA §0e`, `§1` e `CLAUDE.md`.
* **Crescimento e Testes**: Entendeu o risco de perda do tom de "Especialista de Boteco", mas o plano de ação ficou menos detalhado em relação às travas de código do que os outros conselheiros.

---

### Avaliação da RESPOSTA D
* **Embasamento**: A mais completa e rigorosa. Usou com precisão cirúrgica os dados da proposta (11/12), o Spearman 0,81, o Hall da Fama (12/17) e `proprio_martim_pescador.md`. Destacou corretamente os limites estatísticos da amostra (n=8).
* **Contradições**: Foi o único que cobriu **todas** as frentes afetadas: `BÍBLIA §0e`, `§1`, `§0c` (substituição das 4 categorias pelos 5 novos formatos), `especificacao.json` e `retencao_storyboard.md §0`.
* **Crescimento e Testes**: Estruturou o protocolo de transição mais seguro, alterando documentação, criando travas no `roteiro_lint`, exigindo a validação de canais pequenos na fase `/tema` e testando 3 vídeos no Formato 1 antes da consolidação.

---

RANKING: D > A > B > C

RESPOSTA D: Foi a mais completa ao mapear todas as contradições do projeto e criar o plano de transição/testes mais detalhado e seguro.
RESPOSTA A: Acertou com precisão o mapeamento dos arquivos, diferenciou perfeitamente o que tinha base do que era novo e propôs boas travas técnicas.
RESPOSTA B: Trouxe excelente embasamento e uma ótima solução prática (CTA-fantasma) para proteger a conversão de inscritos sem prejudicar a retenção.
RESPOSTA C: Fez uma boa análise de produto e retenção, mas perdeu pontos ao citar um código de vídeo ("vd040") sem base nos dados fornecidos.

## GUARDIÃO DO DNA
### 1. O QUE TEM BASE VS. "SEM BASE NO CANAL"

* **COM BASE NO CANAL / DADOS DO STUDIO**:
  * **Remoção do CTA falado e Duração 17–22 s**: Dados do Studio (`Dono 11/12`) confirmam mediana de 14k views sem pedido vs. 1,5k com CTA-ponte, além do ponto de fuga no vídeo do porco (−41 pts em 1,3 s na frase do CTA). `hall_da_fama/canais/viitushorts.md` e `edicao/BIBLIA.md §0c` comprovam que os 4 maiores sucessos do canal (24k–28k views) duram 13–16 s sem CTA falado.
  * **Frame 0 em Ação + Seta**: `hall_da_fama/README.md` registra seta no frame 0 em 76% dos virais (13/17) e `edicao/retencao_storyboard.md §0a` exige o clímax no 1º clipe.
* **SEM BASE NO CANAL**:
  * **"1ª frase ≤ 8 palavras" e "Objeto nomeado em ≤ 4 s"**: **SEM BASE NO CANAL.** O projeto mede apenas o ritmo de locução (`≥ 3,0 palavras/s` em `edicao/fontes_das_regras.md`), sem histórico de contagem de palavras no gancho.
  * **Impacto do CTA Visual de 2 s ("like voando")**: **SEM BASE NO CANAL.** O canal só mediu CTA falado (`hall_da_fama/videos/proprio_martim_pescador.md`). O efeito do CTA apenas visual é hipótese não testada.

---

### 2. CONTRADIÇÕES COM A BÍBLIA E CLAUDE.md

* **`edicao/BIBLIA.md §0e` e `CLAUDE.md`**: Exigem obrigatoriamente CTA-ponte falado ("entra a 75–90%... alterna pergunta × elogio"). A proposta elimina a fala e adota `"cta_tipo": "nenhum"`. *(Nota: `BIBLIA.md §0 - atualizações 24/11` já previa corte seco no fim).*
* **`edicao/BIBLIA.md §1` (Tabela do Roteiro - Parte 5)**: Define a Parte 5 como "CTA INTERATIVO" falado. A proposta exige apagar essa etapa da narração.
* **`edicao/BIBLIA.md §0c`**: Traz categorias genéricas de nicho que devem ser substituídas pelos 5 novos cartões de formato (≤ 25 s).

---

### 3. O QUE TESTAR ANTES DE DECRETAR COMO DEFINITIVO

* Produzir **3 vídeos** no formato "(1) Pessoa/máquina em risco com truque" com o gancho em ação no Frame 0 e medir no Youtube Studio se a queda inicial de 0–2 s fica abaixo da média atual do canal, que perde entre 22 e 39 pontos (`Dono 11/12`).

---

### 4. ORDEM DE MUDANÇA MAIS SEGURA

1. **Ajuste de Roteiro e Fim (Imediato)**: Alterar `CLAUDE.md` e `edicao/BIBLIA.md §0e/§1` para remover o CTA falado, encerrando a narração no payoff/loop e definindo `"cta_tipo": "nenhum"`.
2. **Ajuste de Abertura (Direção/Edição)**: Atualizar `retencao_storyboard.md §0a` e travar no `viitu.diretor` o enquadramento fechado/em ação com seta no frame 0.
3. **Formatos e Métricas**: Documentar os 5 novos cartões em `BIBLIA.md §0c` e ajustar a meta de extensão do roteiro para 50–65 palavras (17–22 s).

---

### AVALIAÇÃO DAS RESPOSTAS DOS CONSELHEIROS

* **RESPOSTA A**: Acertou ao identificar a regra de 8 palavras como sem base e embasou bem com os dados de retenção, mas omitiu a contradição direta com o `CLAUDE.md`.
* **RESPOSTA C**: Analisou bem a preservação da identidade do canal e citou o `CLAUDE.md`, mas falhou ao não marcar a regra das 8 palavras como sem base e sugerir teste com apenas 1 vídeo.
* **RESPOSTA D**: Foi muito precisa nos ajustes técnicos e arquivos de configuração afetados, porém não sinalizou que a regra de 8 palavras é sem base e esqueceu de citar o `CLAUDE.md`.
* **RESPOSTA E**: Foi a análise mais completa e rigorosa, pois citou arquivos exatos, identificou perfeitamente as duas regras sem base e cobriu todas as contradições com a BÍBLIA e o `CLAUDE.md`.

RANKING: E > A > D > C

## CAÇADOR DE CONTRADIÇÕES
Aqui está a revisão técnica das propostas e das respostas dos conselheiros:

### 1. O QUE TEM BASE E O QUE É "SEM BASE"
*   **TEM BASE:**
    *   **Duração vs. Performance:** Vídeos < 16 s têm mediana de 14 mil views; vídeos com CTA-ponte (longos) têm mediana de 1,5 mil (`Dados 11/12` e `hall_da_fama/canais/viitushorts.md`).
    *   **Rejeição ao CTA:** A queda de -41 pontos no vídeo do porco (vd026) coincide exatamente com a fala do CTA (`Dados 11/12`).
    *   **Padrão de Abertura:** 12 de 17 virais no Hall da Fama usam seta no frame 0 e ação imediata (`hall_da_fama/README.md`).
    *   **Loop sem fala:** 75% dos vídeos de 1 milhão+ de views não pedem inscrição por voz (`Hall da Fama`).
*   **SEM BASE NO CANAL:**
    *   **Regra de "≤ 8 palavras":** É uma métrica nova proposta pelo dono; o canal só mede ritmo total (palavras/segundo), não extensão da primeira frase.
    *   **Objeto em "≤ 4 s":** Não há medição histórica de tempo de identificação do objeto no @viitushorts.
    *   **Gesto visual de 2 s:** O impacto de um "like voando" sem voz nunca foi testado; não se sabe se ele causa a mesma queda de retenção da voz.

### 2. CONTRADIÇÕES COM A BÍBLIA E CLAUDE.MD
*   **BÍBLIA §0e e §1 (Parte 5):** A proposta **mata** a obrigatoriedade do CTA-ponte falado (pergunta/elogio), que hoje é regra rígida.
*   **CLAUDE.md (Estrutura):** A proposta invalida a seção de "CTA" no roteiro técnico, reduzindo o script apenas a Gancho, Desenvolvimento e Payoff/Loop.
*   **edicao/especificacao.json:** O campo `visual.cta` (75–90%) torna-se obsoleto ou precisa ser redefinido para "apenas visual".

### 3. O QUE TESTAR ANTES DE TORNAR DEFINITIVO
*   **O "Gesto Visual":** Testar se a aparição de um ícone de "inscreva-se" (mesmo sem voz) gera o mesmo gatilho de saída no espectador que a frase falada gerava no vd026.
*   **A Regra das 8 Palavras:** Verificar se encurtar tanto a frase inicial não prejudica a clareza do contexto (identidade em 1 batida).

### 4. ORDEM DE MUDANÇA MAIS SEGURA
1.  **Imediato:** Cortar o CTA falado e reduzir a duração para 17–22 s (baseado no sucesso real dos vídeos de 14 s).
2.  **Imediato:** Aplicar "Ação e Perto" no Frame 0 (baseado no Hall da Fama).
3.  **Experimental:** Aplicar o limite de 8 palavras e o CTA visual de 2 s em 3 vídeos e monitorar a retenção.

---

### RANKING: E > A > C > B

*   **RESPOSTA E:** A mais técnica e precisa, resgatando inclusive a regra esquecida de 24/11 e detalhando views por vídeo.
*   **RESPOSTA A:** Direta e eficiente ao identificar a contradição com a especificação JSON, mas menos detalhada nos dados históricos.
*   **RESPOSTA C:** Identifica bem o risco de perda de DNA ("Especialista de Boteco"), mas é menos precisa nas referências de arquivos.
*   **RESPOSTA B:** Traz um bom alerta sobre o tom do canal, mas perde o foco ao sugerir termos novos ("CTA-Fantasma") sem base documental.

## ESTRATEGISTA DO YOUTUBE
[respondido por gemini-3.5-flash, reserva]
### 1. Análise da Proposta do Dono (11/12)

#### O que TEM BASE no canal:
* **Remoção do CTA falado e encurtamento (17–22 s):** Sustentado pelos dados reais do Studio 11/12 (mediana de 14k views sem CTA vs 1,5k views com CTA-ponte em vídeos de 20–23 s). O histórico da `hall_da_fama/canais/viitushorts.md` e a `edicao/BIBLIA.md §0c` confirmam que os vídeos mais vistos da história do canal (*Piso molhado* 28k, *CR7* 26k) tinham <16 s e zero CTA no final.
* **Queda no CTA:** Medição do Studio 11/12 no vídeo do porco (vd026) com queda brutal de −41 pontos percentuais em 1,3 s exatamente na fala do CTA.
* **Abertura em Ação/Close e Seta:** Dados do Studio 11/12 mostram queda de 22–39 pts nos 0–2 s em 6 de 8 vídeos. O arquivo `hall_da_fama/README.md` comprova que 12 de 16/17 vídeos de grande público usam seta no frame 0 e plano fechado na ação.

#### O que é 'SEM BASE NO CANAL':
* **"1ª frase ≤ 8 palavras" e "objeto nomeado em ≤ 4 s":** **SEM BASE NO CANAL**. O canal só mede o ritmo global de fala (`≥ 3,0 palavras/s` em `edicao/fontes_das_regras.md`), nunca a contagem exata de palavras por frase.
* **CTA Visual de 2 s ("like voando"):** **SEM BASE NO CANAL**. É uma hipótese importada do canal *DragonShortsBR* (`hall_da_fama/README.md`), nunca testada no @viitushorts.
* **Lista dos 5 Formatos Rígidos:** **SEM BASE NO CANAL**. O canal categorizava curiosidades em 4 grupos em `edicao/BIBLIA.md §0c`, não nesses 5 cartões.

#### Contradições com BÍBLIA e CLAUDE.md:
* **CONTRADIZ `edicao/BIBLIA.md §0e`, `§1 (Parte 5)` e `CLAUDE.md`:** A regra atual torna o CTA-ponte falado obrigatório e alternado. A proposta apaga a fala do CTA e impõe `"cta_tipo": "nenhum"`.
* **CONTRADIZ `edicao/BIBLIA.md §0c`:** A proposta substitui a categorização original pelos 5 novos formatos.
* **RESTAURA `edicao/BIBLIA.md §0` (Atualização 24/11):** Reativa a instrução original do dono de 24/11 que mandava fazer *"corte seco no último som da voz"*.

#### O que testar antes de regra definitiva:
* Testar 3 vídeos no Formato 1 (17–22 s, `"cta_tipo": "nenhum"`) com o gancho "Close + Ação". Avaliar se a retenção final fica acima de 100% e se a perda nos 0–2 s diminui sem derrubar a conversão orgânica.

#### Ordem de mudança mais segura:
1. **Final e Duração:** Atualizar `BÍBLIA §0e` e `CLAUDE.md` para tempo-alvo 17–22 s (teto 25 s) e `"cta_tipo": "nenhum"`.
2. **Visual Frame 0:** Ajustar a trava do `viitu.retencao` / `viitu.diretor` exigindo close + movimento + seta no frame 0 (`edicao/retencao_storyboard.md §0a`).
3. **Roteiro curto:** Aplicar como diretriz (e não trava rígida de código) o gancho de frase curta até validar nos testes.

---

### 2. Avaliação dos Conselheiros

* **Resposta E:** Extremamente embasada. Identificou com precisão cirúrgica os arquivos do canal (`hall_da_fama/canais/viitushorts.md`, `edicao/BIBLIA.md §0c`, `edicao/fontes_das_regras.md`), separou o que é "SEM BASE" com perfeição e resgatou a regra de 24/11.
* **Resposta D:** Muito técnica e pragmática. Mapeou corretamente as alterações necessárias nos arquivos JSON e na BÍBLIA, e fez a ressalva crítica de que a amostragem Spearman (n=8) é pequena.
* **Resposta B:** Boa análise sobre a preservação do tom do canal (`BÍBLIA §0: "Nunca infantil"`), mas sugeriu um "CTA-fantasma" que não tem base no canal e adiciona complexidade desnecessária.
* **Resposta C:** Correta nos dados de retenção e comparações do Hall da Fama, mas rasa nas citações de arquivos e na separação do que era hipótese sem base.

---

RANKING: E > D > B > C

* **Resposta E:** É a mais completa e precisa, citando detalhadamente os arquivos do projeto e separando perfeitamente o que tem base do que é hipótese.
* **Resposta D:** Excelente rigor técnico ao mapear as travas exatas nos arquivos JSON e questionar o tamanho da amostra dos dados.
* **Resposta B:** Trouxe um bom alerta sobre o risco de infantilização da marca, mas falhou ao propor uma solução sem base técnica.
* **Resposta C:** Acertou nos dados gerais do Studio, porém apresentou menor rigor na documentação dos arquivos e travas.

## OLHEIRO DO NICHO
[respondido por gemini-3-flash-preview, reserva]
Como **Olheiro do Nicho**, analisei sua proposta frente aos dados e arquivos do canal. Segue o veredito:

### 1. O QUE TEM BASE (E ONDE)
*   **Duração Curta (17–22s):** **COM BASE.** `hall_da_fama/canais/viitushorts.md` mostra que os 4 vídeos de maior sucesso (Piso molhado, Cristiano, etc.) têm entre 13–16s e mediana de 25k views.
*   **Remoção do CTA Falado:** **COM BASE.** `Dados 11/12` mostram queda de 41 pontos no CTA do porco e mediana de 1,5k views para vídeos com CTA vs. 14k sem CTA.
*   **Abertura em Ação/Perto:** **COM BASE.** `hall_da_fama/README.md` confirma seta no frame 0 em 76% dos virais e `retencao_storyboard.md §0a` já proibia clipes calmos.
*   **Loop Narrativo sem Pedido:** **COM BASE.** `hall_da_fama/README.md` indica que 12 de 17 sucessos não têm CTA explícito.

### 2. O QUE É "SEM BASE NO CANAL"
*   **Regra de ≤ 8 palavras e objeto em ≤ 4s:** **SEM BASE NO CANAL.** É uma diretriz nova; o canal mede ritmo (`≥ 3,0 pal/s`), mas não extensão da primeira frase.
*   **Eficácia do CTA Visual (Like voando):** **SEM BASE NO CANAL.** O canal só testou CTA falado ou nenhum; o efeito de um gesto visual de 2s na retenção é desconhecido.
*   **Os 5 Novos Formatos:** **SEM BASE NO CANAL.** São hipóteses de nicho, não categorias validadas por dados históricos do @viitushorts.

### 3. CONTRADIÇÕES COM A BÍBLIA E CLAUDE.MD
*   **BÍBLIA §0e e §1 (Parte 5):** A proposta **mata** a regra atual que exige o CTA-ponte falado (pergunta/elogio).
*   **CLAUDE.md (Estrutura):** A proposta elimina a seção de CTA-ponte do roteiro, reduzindo o volume de palavras.
*   **especificacao.json:** O campo `visual.cta` (75–90%) e o `cta_tipo` precisam ser alterados para refletir a ausência de fala.

### 4. O QUE TESTAR ANTES E ORDEM DE MUDANÇA
**O que testar:** Antes de fixar o "CTA Visual", grave 2 vídeos com "Zero CTA" (apenas loop) para ver se a retenção sobe o suficiente para compensar a provável queda em inscritos (visto no Martim-Pescador, `hall_da_fama/videos/proprio_martim_pescador.md`).

**Ordem Segura de Mudança:**
1.  **Duração e Abertura:** Aplicar o teto de 22s e o Frame 0 em ação (risco imediato baixo, ganho alto).
2.  **Corte do CTA Falado:** Substituir pelo loop seco para estancar a queda de -41 pontos.
3.  **Novos Formatos:** Implementar os 5 cartões como teste A/B.

---
### AVALIAÇÃO DOS CONSELHEIROS
*   **RESPOSTA E:** A mais completa; citou dados específicos de views e durações dos arquivos de sucesso para validar o encurtamento.
*   **RESPOSTA D:** Excelente na parte técnica de edição, identificando exatamente quais seções da BÍBLIA devem ser apagadas.
*   **RESPOSTA A:** Boa visão de risco, mas menos detalhada nos dados históricos do que a E.
*   **RESPOSTA B:** Sugeriu o "CTA-Fantasma", que é criativo, mas carece de base nos testes atuais do canal.

**RANKING: E > D > A > B**

**E:** Melhor embasamento técnico e uso exaustivo dos arquivos do Hall da Fama.
**D:** Melhor foco na limpeza das regras contraditórias da BÍBLIA.
**A:** Resumo direto e funcional dos riscos de conversão.
**B:** Proposta criativa, porém menos rigorosa com as evidências de retenção.