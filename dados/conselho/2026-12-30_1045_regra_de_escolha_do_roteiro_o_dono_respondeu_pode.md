# Conselho do canal — 30/12/2026 10:45

**Proposta do dono:** Regra de escolha do roteiro (o dono respondeu "pode" em 30/12). O formato continua um só (cena_real, 15 a 25 s, pessoa e ação no 1º quadro). Muda só o esqueleto do texto, escolhido pela pergunta que a cena crua causa quando assistida sem som: "como ele consegue?" = SEGREDO (padrão: pessoa e absurdo, truque em 2 ou 3 frases, "Mas", piada e CTA, loop); "e agora, vai dar certo?" = HISTÓRIA (quem é e o que quer, o que deu errado, desfecho só no fim); "opa, deu outro problema" com 3 ou mais problemas filmados = CORRENTE; "o que isso vai virar?" = PASSO A PASSO; nenhuma pergunta = não vira vídeo. Na dúvida, segredo; nunca forçar corrente. Base: 126 Shorts de 18 canais do nicho, em que nenhum tipo de roteiro ganhou sozinho (dados/repaginada/roteiros.md). Anotar o tipo em cada vídeo e comparar os 20 no fim. Existe contradição com regra já gravada? Como gravar em um lugar só?

# DECISÃO DO PRESIDENTE

[respondido por gemini-3-flash-preview, reserva]
Olá, patrão. Como **Presidente do Conselho**, juntei as opiniões dos especialistas e aqui está a nossa decisão sobre os novos modelos de roteiro.

## Veredito
**APROVAR COM AJUSTE.** A ideia é ótima para resolver a **Reclamação #36** (entregar a solução rápido demais), mas não podemos deixar o vídeo virar um documentário sério. O "pulo do gato" e o jeito malandro de falar têm que continuar em todos os modelos.

## Contradições com o que já existe
*   **CLAUDE.md (§ Bíblia §0k):** A regra atual proíbe o "rodízio de formatos". Para não confundir o algoritmo nesta fase de teste, vamos tratar esses 4 modelos como **variações de texto** dentro do mesmo formato `cena_real`, e não como formatos novos.
*   **BÍBLIA.md (§1):** A tabela antiga de "5 partes fixas" fica mais flexível agora, mas a trava de **15 a 25 segundos** (**BÍBLIA §0e**) continua valendo para todos, porque você edita pelo celular.

## Base
*   **DADO DO CANAL (BÍBLIA §0c):** Nossos 4 vídeos que passaram de 20 mil views tinham menos de 16 segundos. Isso prova que o modelo **SEGREDO** (rápido) deve ser o seu padrão.
*   **RECLAMAÇÃO #36:** Você sentiu que estávamos entregando a resposta rápido demais. Os modelos **HISTÓRIA** e **CORRENTE** resolvem isso ao segurar o final.
*   **SEM BASE NO CANAL:** A afirmação de que "nenhum roteiro ganhou sozinho" vem do arquivo `dados/repaginada/roteiros.md` (126 vídeos de outros canais), pois o nosso canal ainda não terminou o teste dos 20 vídeos novos.

## Como gravar
1.  **Criar arquivo:** `edicao/molde_roteiro.md` com as regras dos 4 esqueletos (Segredo, História, Corrente, Passo a Passo).
2.  **Atualizar CLAUDE.md (§ Bíblia §0k):** Apagar o trecho que proíbe "rodízio de formatos" e colocar: *"O esqueleto do roteiro (Segredo, História, Corrente ou Passo a Passo) é escolhido pela pergunta visual da cena, conforme `edicao/molde_roteiro.md`"*.
3.  **Manter a Trava:** Todo roteiro, não importa o modelo, deve terminar com: **Piada de Boteco + CTA-Ponte + Loop** (**BÍBLIA §0k**).

## Pergunta para o dono
Os modelos **HISTÓRIA** e **CORRENTE** costumam ficar mais longos. Qual sua preferência?
1.  **Recomendada:** Manter o limite de **25 segundos** mesmo nesses modelos (força a gente a ser mais criativo e rápido).
2.  **Opcional:** Liberar até **35 segundos** apenas para o modelo "História" (risco de queda na retenção, como vimos no **vd017**).

## Confiança
**ALTA.** O conselho foi unânime em aprovar, desde que a "malandragem" do Otto e a explicação técnica (pulo do gato) não sumam no meio da história.

**Próximo comando sugerido:** `/tema` (para escolhermos a próxima cena viral já pensando em qual pergunta ela faz).

---
# Opiniões (anônimas na revisão)

## A — ANALISTA DE RETENÇÃO
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: Aprovar com ajuste.

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**: 
   * **Duplica**: A **BÍBLIA §0k** (Repaginada) já diz que "a frase e o gatilho do gancho variam". Sua proposta apenas detalha *como* eles variam.
   * **Contradiz**: Nada. Ela respeita o tempo (15-25s) e o formato (`cena_real`) travados na **BÍBLIA §0k**.

3. **BASE**:
   * **BÍBLIA §0k**: Define o formato único de 20 vídeos para testar a meta de 5,5 mil views.
   * **BÍBLIA §0e**: Define o clima "Especialista de Boteco". Qualquer esqueleto novo precisa passar por esse filtro (ter o "pulo do gato").
   * **Reclamação #7**: O dono odeia "CTA engessado" e fórmulas repetitivas. Variar o esqueleto ataca esse problema.
   * **Reclamação #36**: O dono reclamou que o vídeo "entrega a solução rápido demais". Os esqueletos "História" e "Corrente" resolvem isso ao segurar o desfecho.

4. **RISCO PARA O CANAL**:
   * O maior risco é o esqueleto "**Passo a Passo**" ou "**História**" ficar sério ou documental demais, matando o DNA de "**Especialista de Boteco**" (**BÍBLIA §0e**). Se o roteiro virar apenas uma lista de fatos sem a "malandragem" do Otto, a retenção pode cair como no **vd017** (Reclamação #27).

5. **COMO FARIA**:
   * **Onde gravar**: Criar o arquivo `edicao/esqueletos_roteiro.md` com as 4 definições.
   * **No processo**: Adicionar a chave `"esqueleto": "segredo|historia|corrente|passo"` no `cenas.json` de cada projeto.
   * **Trava**: No comando `/roteiro`, o Claude deve obrigatoriamente identificar qual pergunta a cena crua gera antes de escrever.
   * **Ajuste de Ouro**: Todo esqueleto, mesmo o "Passo a Passo", deve terminar com a piada de boteco e o CTA-ponte (**BÍBLIA §0k** e **§0e**) para não perder a identidade.

Próximo comando: `/tema` (para aplicar a nova lógica na escolha do próximo vídeo).

## B — ESTRATEGISTA DO YOUTUBE
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: Aprovar com ajuste.

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
   * **Contradiz**: `CLAUDE.md` (BÍBLIA §0k) que proíbe o "rodízio de formatos". Para ser aprovado, os novos esqueletos (História, Corrente, Passo a Passo) devem ser tratados como **variações de roteiro** dentro do formato único `cena_real`, mantendo a mesma estética e duração.
   * **Duplica**: A lógica de "pergunta visual" já existe em `edicao/retencao_storyboard.md` (§0), que exige que o 1º quadro faça o cérebro perguntar "o que está acontecendo?".

3. **BASE**:
   * **Duração**: `CLAUDE.md` (§0k) fixa 15 a 25 s. Moldes longos como "Passo a Passo" correm o risco de estourar esse tempo.
   * **Psicologia**: `edicao/retencao_storyboard.md` (§0) sustenta que o clipe inicial deve gerar dissonância cognitiva, o que valida a escolha do roteiro pela "pergunta que a cena causa".
   * **Estrutura**: `edicao/BIBLIA.md` (§0e) exige o clima "Especialista de Boteco" e o "CTA-Ponte". Qualquer molde novo precisa obrigatoriamente incluir esses dois elementos.

4. **RISCO PARA O CANAL**:
   * **Conteúdo Inautêntico**: Se o molde "Corrente" ou "Passo a Passo" focar demais na imagem e pouco na explicação malandra, cai no risco de "originalidade substancial" insuficiente (`edicao/conhecimento_youtube.md` §4).
   * **Complexidade**: O dono opera pelo celular (`CLAUDE.md`). Muitos moldes podem confundir a operação manual se não houver um guia visual simples.

5. **COMO FARIA**:
   * Grave as variações em um novo arquivo: `edicao/moldes_repaginada.md`.
   * **Ajuste concreto**: Force todos os moldes a terminarem com a estrutura: `[PIADA DE BOTECO]` + `[CTA-PONTE]` + `[LOOP]`.
   * **Regra de Ouro**: O molde "CORRENTE" só pode ser usado se as cenas forem da mesma fonte ou assunto, para não violar a regra de "unidade da cena" do formato `cena_real` (`CLAUDE.md` §0k).
   * **Próximo passo**: `/roteiro` agora deve começar perguntando: "Qual pergunta essa cena faz sem som?".

**Próximo comando**: `/roteiro` (aplicando a nova lógica de escolha).

## C — CAÇADOR DE CONTRADIÇÕES
1. **VEREDITO**: Aprovar com ajuste.

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
*   **Contradiz CLAUDE.md (§ Bíblia §0k)**: "um formato só (`formato: cena_real`) ... O formato se repete; a frase e o gatilho do gancho variam". A proposta de criar esqueletos diferentes (História, Corrente) contradiz a ordem fixa estabelecida: "Pessoa/Absurdo → Truque → Piada → CTA → Loop".
*   **Contradiz BÍBLIA.md (§0k)**: "Sai: ... rodízio de formatos e 'não repetir o mesmo molde'". Mudar o esqueleto narrativo é, tecnicamente, criar um rodízio de moldes.
*   **Duplica BÍBLIA.md (§5)**: "PRIORIDADE ... vídeos de PROCESSO tirados de UM bruto CRONOLÓGICO". O tipo "Passo a Passo" já existe sob esta regra.

3. **BASE**:
*   **CLAUDE.md (§ Bíblia §0k)**: Define a estrutura rígida para os 20 vídeos da repaginada.
*   **BÍBLIA.md (§0k)**: Proíbe explicitamente a volta do rodízio de formatos nesta fase.
*   **edicao/ganchos_gatilhos.md**: Já prevê a variação de ganchos (Gatilhos 1 a 10) sem precisar mudar a estrutura do roteiro.
*   **SEM BASE NO CANAL**: A afirmação de que "nenhum tipo de roteiro ganhou sozinho" (o canal ainda não testou os 20 vídeos do novo formato para gerar esse dado).

4. **RISCO PARA O CANAL**:
Quebrar a consistência da "Repaginada" antes de validar o formato único. O algoritmo e o público precisam de repetição para identificar o canal como o "Especialista de Boteco" (**BÍBLIA.md §0e**). Estruturas como "História" (desfecho só no fim) podem ferir a retenção se o "ouro" demorar a aparecer, violando o **edicao/retencao_storyboard.md (§2)**.

5. **COMO FARIA**:
Aprovaria o uso das perguntas ("como ele consegue?", etc.) apenas como critério de seleção do **Gatilho do Gancho** (**edicao/ganchos_gatilhos.md**), mas manteria a estrutura técnica de blocos da **BÍBLIA.md (§1)** e **§0k** intocada:
1.  **Gancho**: Pergunta visual (Segredo, História ou Corrente).
2.  **Desenvolvimento**: O "Truque" (sempre rápido, 2-3 frases).
3.  **Clímax**: A piada de boteco ou virada.
4.  **Loop**: Conjunção suspensa.

Dessa forma, você varia o *tema* e o *tom*, mas mantém o *molde* que a trava **R26** exige. Grave essa regra em **edicao/molde_roteiro.md** como "Variações de Gatilho por Pergunta Visual".

## D — OLHEIRO DO NICHO
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: Aprovar com ajuste (foco total em manter o clima de "Boteco" mesmo mudando a estrutura).

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
   - **Duplica**: O trecho "O tema nasce da CENA" (`CLAUDE.md`, § A REPAGINADA).
   - **Contradiz**: A regra de "truque em 2 ou 3 frases" (`BÍBLIA §0k`). Estruturas de "História" ou "Corrente" tendem a gastar mais tempo narrando fatos do que explicando o "pulo do gato", o que pode diluir a promessa do canal.

3. **BASE**:
   - **Concorrência**: *A vida é uma maravilha* usa muito o "PASSO A PASSO" (ex: "Como fazem o buraco da agulha", 1.4M views - `hall_da_fama/README.md`). Já o *KSO Descobre* foca no "SEGREDO" (ex: "Essas portas não são pequenas à toa", 8.3M views).
   - **Dados do Canal**: Os vídeos de maior sucesso do Viitu (< 16s, `BÍBLIA §0c`) são todos do tipo "SEGREDO" (piso molhado, Cristiano Ronaldo, piscou o olho perdeu o dedo).
   - **Conhecimento de Nicho**: Canais que estouram no Brasil hoje (como *General TV*) usam a "HISTÓRIA" para segurar retenção em vídeos mais longos, mas o Viitu opera melhor na agilidade (15-25s).

4. **RISCO PARA O CANAL**:
   - **Perda de Identidade**: O Viitu é o "Especialista de Boteco" (`BÍBLIA §0e`). Se o roteiro de "HISTÓRIA" ficar muito sério ou documental, ele vira uma cópia piorada do *A vida é uma maravilha*.
   - **Risco de Retenção**: Roteiros de "CORRENTE" ou "HISTÓRIA" podem ultrapassar os 25s (`BÍBLIA §0k`), o que historicamente derruba as views do canal (mediana de views cai em vídeos longos, `hall_da_fama/canais/viitushorts.md`).

5. **COMO FARIA (Ajuste Concreto)**:
   - **Gravação**: Unificar tudo na `BÍBLIA §0k` sob o título "Matriz de Roteiro por Gatilho Visual".
   - **Filtro de Boteco**: Independentemente do tipo (Segredo, História, etc.), a narração DEVE manter as gírias e comparações exageradas ("mini Godzilla", "tiozinho", `edicao/identidade.md`).
   - **Prioridade**: O "SEGREDO" continua sendo o padrão (default). Só use "HISTÓRIA" se a pessoa na cena for muito carismática ou o erro for bizarro.
   - **Trava**: Adicionar no `roteiro_lint` que, mesmo em "CORRENTE", o limite de 25s é inegociável para garantir que o dono consiga editar rápido pelo celular.

**Próximo comando**: `/tema` (para aplicar a nova lógica na escolha da próxima cena viral).

## E — GUARDIÃO DO DNA
1. **VEREDITO:** Aprovar com ajuste.

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA:**
   - **Duplica/Flexibiliza:** `edicao/BIBLIA.md` (§1 - Tabela de Roteiro), que fixa a ordem em 5 partes engessadas (Gancho -> Início -> Meio -> Final -> CTA -> Loop).
   - **Contradição potencial:** `CLAUDE.md` (A REPAGINADA / BÍBLIA §0k), que define como padrão único: *"1ª frase apresenta a PESSOA e o absurdo... truque em 2 ou 3 frases · piada de boteco · CTA-ponte · loop"*. Se a variação de texto tirar o truque técnico, fere a promessa.

3. **BASE:**
   - `CLAUDE.md` (A REPAGINADA / BÍBLIA §0k): A promessa do canal é *"Gente de verdade fazendo o que parece impossível, e o truque por trás"*, no formato `cena_real` de 15 a 25 s.
   - `CLAUDE.md` (DNA e Identidade): O clima obrigatório é *"ESPECIALISTA DE BOTECO"* (*"te explico como o mundo funciona, do meu jeito malandro"*, `edicao/BIBLIA.md` §0e).
   - `edicao/reclamacoes.md` (#6): Excesso de informação em roteiros longos gera *"nem entendi a explicação e já acabou"*.
   - `dados/repaginada/roteiros.md` (mencionado no seu pedido): Base dos 126 Shorts de 18 canais onde nenhum esqueleto venceu sozinho.

4. **RISCO PARA O CANAL:**
   - **Perder o DNA:** Os esqueletos de HISTÓRIA ou CORRENTE correrem o risco de virar apenas narração de fatos (tipo canal de notícia), esquecendo de explicar o "pulo do gato" técnico em linguagem de rua.
   - **Estourar o tempo:** Tentar colocar 3+ problemas (CORRENTE) ou várias etapas (PASSO A PASSO) e ultrapassar o teto rigoroso de 25 segundos (`CLAUDE.md` e `edicao/BIBLIA.md` §0e).

5. **COMO FARIA:**
   - **Onde gravar (lugar único):** Registrar a regra no arquivo `edicao/molde_roteiro.md` e colocar apenas a chamada de uma linha no `CLAUDE.md` (na seção A REPAGINADA).
   - **Trava de Proteção do DNA:** Deixar expresso que, não importa o esqueleto escolhido (SEGREDO, HISTÓRIA, CORRENTE ou PASSO A PASSO), **todos** devem obrigatoriamente ter:
     1. O "pulo do gato" / explicação técnica de boteco (`CLAUDE.md` DNA).
     2. Duração máxima de 15 a 25 segundos (`edicao/BIBLIA.md` §0e).
     3. CTA-ponte + Loop narrativo sem ponto final (`CLAUDE.md` DNA).
   - Manter a regra de ouro: na dúvida, usa o padrão **SEGREDO**.

---
# Revisões

## ANALISTA DE RETENÇÃO
[respondido por gemini-3-flash-preview, reserva]
Como **ANALISTA DE RETENÇÃO**, avaliei as respostas com foco na manutenção do DNA do canal e na viabilidade técnica para operação via celular.

1.  **RESPOSTA E**: É a mais completa pois protege o "pulo do gato" (promessa do canal em `CLAUDE.md`) e usa corretamente a base de dados de 126 shorts fornecida no comando.
2.  **RESPOSTA D**: Excelente uso de dados comparativos do `hall_da_fama` e métricas internas de tempo (<16s) para justificar a escolha dos moldes.
3.  **RESPOSTA B**: Identifica bem a contradição com a "Bíblia", mas é menos incisiva em como manter a malandragem do "Especialista de Boteco".
4.  **RESPOSTA C**: Errou ao afirmar que os dados dos 126 shorts não tinham base (estavam no prompt) e propõe uma rigidez que ignora a intenção de evolução do dono.

**RANKING: E > D > B > C**

*   **E**: Garante que a variação de roteiro não mate a explicação técnica ("pulo do gato"), que é o coração do canal (`CLAUDE.md`).
*   **D**: Valida os tipos de roteiro usando o sucesso de concorrentes e a performance histórica do Viitu em vídeos curtos (`hall_da_fama`).
*   **B**: Propõe uma organização técnica correta em novos arquivos, mas foca pouco no risco de perda de identidade.
*   **C**: Ignora os dados fornecidos sobre os 126 shorts e limita a inovação ao reduzir a proposta apenas ao gancho.

## GUARDIÃO DO DNA
[respondido por gemini-3-flash-preview, reserva]
As respostas mostram um bom entendimento do canal, mas variam no rigor técnico sobre as regras da "Repaginada".

**Avaliação das Respostas:**

*   **RESPOSTA C**: É a mais precisa como "Guardião do DNA". Ela identifica que mudar o esqueleto agora viola a regra de "formato único" para os 20 vídeos de teste (**BÍBLIA §0k**). Ela salva a ideia do dono ao sugerir que as perguntas mudem apenas o *gatilho* do gancho, mantendo a estrutura técnica intacta. Corretamente apontou "SEM BASE NO CANAL" para os dados de 126 Shorts (que são externos).
*   **RESPOSTA B**: Muito boa ao focar na operação pelo celular e no risco de "originalidade substancial" (**conhecimento_youtube.md §4**). Identifica a contradição com o "rodízio de formatos" e propõe travas de segurança para manter a identidade de boteco.
*   **RESPOSTA D**: Traz contexto externo valioso sobre concorrentes e reforça que o sucesso histórico do Viitu está em vídeos curtos (**BÍBLIA §0c**). É prática, mas menos rigorosa com a estrutura da fase atual do que a C.
*   **RESPOSTA A**: Útil por conectar as "Reclamações #7 e #36" do dono à solução, mas é a mais fraca por dizer que a proposta "não contradiz nada", ignorando a trava de molde único da **BÍBLIA §0k**.

---

**RANKING: C > B > D > A**

*   **RESPOSTA C**: A mais fiel ao papel de Guardião, pois impede a quebra da regra de "formato único" da Repaginada (**BÍBLIA §0k**) ao adaptar a ideia apenas aos gatilhos.
*   **RESPOSTA B**: Foca corretamente na limitação técnica do dono (celular) e no risco de originalidade (**conhecimento_youtube.md §4**), mantendo a trava obrigatória de Piada/CTA/Loop.
*   **RESPOSTA D**: Traz dados externos relevantes e reforça a métrica de sucesso do canal em vídeos curtos (**BÍBLIA §0c**), garantindo que a agilidade não se perca.
*   **RESPOSTA A**: Identifica bem as dores do dono (Reclamações #7 e #36), mas falha ao não ver a contradição direta com a proibição de rodízio de moldes (**BÍBLIA §0k**).

## CAÇADOR DE CONTRADIÇÕES
Como **Caçador de Contradições**, analisei a proposta e as respostas. A proposta é válida porque ataca a **Reclamação #36** (entrega a solução rápido demais), mas cria um conflito direto com a rigidez atual do canal.

### Análise de Contradições e Base
1.  **A Grande Contradição**: A proposta contradiz a **BÍBLIA §1 (Tabela de Roteiro)**, que fixa uma ordem imutável de 5 partes, e a **BÍBLIA §0k**, que exige o "truque em 2 ou 3 frases". Os novos esqueletos (História/Corrente) exigem mais tempo de narração, o que pode atropelar a explicação técnica (DNA do canal).
2.  **Onde Gravar**: Deve-se criar o arquivo `edicao/moldes_roteiro.md`. No `CLAUDE.md` (A REPAGINADA), substitui-se a descrição do roteiro fixo por um link para este novo arquivo, mantendo apenas a trava de tempo (15-25s).
3.  **Risco Operacional**: O dono opera pelo celular (**CLAUDE.md**, topo). Esqueletos complexos como "Corrente" (3+ problemas) são difíceis de editar no celular sem perder o ritmo (SEM BASE NO CANAL, experiência de edição mobile).

### Avaliação das Respostas
*   **RESPOSTA E**: A mais técnica. Identificou com precisão a contradição com a "Tabela de 5 partes" da **BÍBLIA §1** e focou na manutenção do "pulo do gato".
*   **RESPOSTA D**: A melhor em dados. Usou o **hall_da_fama/README.md** para validar os modelos e lembrou que os sucessos do Viitu são curtos (<16s, **BÍBLIA §0c**), o que freia o uso de "Passo a Passo" longos.
*   **RESPOSTA A**: Ótima conexão com as dores do dono. Citou as **Reclamações #7 e #36** e sugeriu uma implementação prática no `cenas.json`.
*   **RESPOSTA B**: Alerta importante sobre a "Originalidade Substancial" (**conhecimento_youtube.md §4**), mas confundiu "esqueleto de texto" com "rodízio de formato".

---
**RANKING: E > D > A > B**

*   **E**: Identificou a contradição exata com a tabela engessada da BÍBLIA e protegeu o DNA técnico.
*   **D**: Provou com dados que o modelo "Segredo" deve ser o padrão por causa do histórico de vídeos curtos do canal.
*   **A**: Foi prática ao sugerir como automatizar a escolha no processo de roteirização via JSON e ganchos.
*   **B**: Trouxe um bom alerta sobre a dificuldade de operar múltiplos moldes pelo celular, mas foi menos precisa nos arquivos.

## ESTRATEGISTA DO YOUTUBE
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: A proposta do dono é excelente para dar variedade, mas precisa ser aplicada como **variação de gancho**, não de estrutura, para não quebrar o teste atual de 20 vídeos.

2. **ANÁLISE DAS RESPOSTAS**:

*   **RESPOSTA C**: É a mais estratégica. Identificou com precisão a contradição com a **BÍBLIA §0k** e **CLAUDE.md**, que proíbem o "rodízio de formatos" nesta fase de repaginada. A solução de usar as perguntas apenas para definir o **Gatilho do Gancho** protege o teste de consistência do algoritmo.
*   **RESPOSTA E**: Muito sólida ao focar na manutenção do "pulo do gato" (DNA do canal). Acertou ao citar a **Reclamação #6** sobre excesso de informação, alertando que esqueletos complexos podem estourar o tempo de 25s.
*   **RESPOSTA A**: Boa visão técnica de implementação (`cenas.json`), mas foi permissiva demais com a quebra da regra de "formato único" da repaginada.
*   **RESPOSTA D**: Trouxe bons dados comparativos do **hall_da_fama**, mas falhou levemente ao não ser tão rigorosa com a trava de "não repetir o mesmo molde" que o canal está tentando validar agora.

3. **BASE E CONTRADIÇÕES**:
*   **Contradição Real**: A proposta de mudar o "esqueleto" (ex: História com desfecho só no fim) fere a **BÍBLIA §0k**, que exige a estrutura: "Pessoa/Absurdo → Truque → Piada → CTA".
*   **Risco de Retenção**: Mudar para "História" ou "Corrente" pode diluir o "pulo do gato" técnico, que é o que define o **Especialista de Boteco (BÍBLIA §0e)**.
*   **Onde gravar**: O local ideal é **edicao/molde_roteiro.md**, servindo como um guia de "Gatilhos Visuais" para o gancho, mantendo a estrutura técnica de blocos intacta.

**RANKING: C > E > A > D**

*   **C**: Foi a única que priorizou a blindagem do teste de 20 vídeos contra a volta do "rodízio de formatos" proibido na Bíblia.
*   **E**: Garante que a identidade de "Especialista de Boteco" e o limite de 25s não se percam em roteiros mais longos.
*   **A**: Oferece a melhor estrutura de organização de arquivos e automação para o dono que opera pelo celular.
*   **D**: Usa bem as referências externas de sucesso, mas é a que menos protege a estrutura rígida necessária nesta fase.

## OLHEIRO DO NICHO
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: As respostas são consistentes, mas a **E** é a mais completa por unir os dados externos fornecidos com as travas de segurança do canal.

2. **ANÁLISE DAS RESPOSTAS**:
*   **RESPOSTA E**: É a melhor porque protege o "pulo do gato" (DNA do canal) e usa os dados dos 126 shorts citados no seu pedido para validar a mudança, sem esquecer o limite de 25s (**BÍBLIA §0e**).
*   **RESPOSTA A**: Excelente ao conectar a proposta com a **Reclamação #36** (solução rápida demais), provando que a mudança resolve um problema real do dono.
*   **RESPOSTA C**: É a mais rigorosa com a fase de "Repaginada" (**BÍBLIA §0k**), alertando que mudar o esqueleto agora pode confundir o algoritmo, mas ignora que o dono já autorizou.
*   **RESPOSTA B**: Traz um ponto crucial de conhecimento externo ("Originalidade Substancial" do YouTube), mas é menos específica sobre como aplicar isso no celular.

3. **BASE E CONTRADIÇÕES**:
*   **Contradição**: A proposta altera a estrutura fixa da **BÍBLIA §0k** ("Pessoa/Absurdo → Truque → Piada → CTA → Loop"). Para não quebrar a regra, os novos esqueletos devem ser lidos como "Variações de Gatilho", mantendo os blocos técnicos obrigatórios.
*   **Onde gravar**: O consenso aponta para a criação do arquivo `edicao/molde_roteiro.md` (ou `esqueletos_roteiro.md`), mantendo o `CLAUDE.md` apenas com a regra mestre.
*   **Dados**: A afirmação de que "nenhum roteiro ganhou sozinho" tem base no arquivo `dados/repaginada/roteiros.md` (conforme citado no pedido), mas é **SEM BASE NO CANAL** @viitushorts, pois o teste de 20 vídeos ainda não acabou.

4. **RISCO**:
O maior risco é o vídeo de "HISTÓRIA" ou "CORRENTE" ficar longo e chato, perdendo o tom de "Especialista de Boteco" (**BÍBLIA §0e**) e violando a retenção (**retencao_storyboard.md §2**).

**RANKING: E > A > C > B**

*   **E**: Foca no DNA "Especialista de Boteco" e no limite de tempo, essencial para o dono que opera pelo celular.
*   **A**: Conecta a proposta com a solução de reclamações antigas do dono, mostrando visão estratégica.
*   **C**: Protege a consistência estatística da fase de "Repaginada" contra mudanças precipitadas.
*   **B**: Alerta corretamente sobre as regras de originalidade do YouTube e a simplicidade da operação manual.