# Conselho do canal — 09/12/2026 11:30

**Proposta do dono:** Dono 09/12: os roteiros dos Shorts curtos 'parecem faltar muita coisa' (vd040: 'que cidade proibida, que pedra, por que levaram uma pedra?' abre muitas perguntas e não sana). Ele quer uma ESTRUTURA FLEXÍVEL de roteiro, uma escada onde as dúvidas são abertas e sanadas aos poucos, com sentido, propósito e objetivo cumprido, com viés e critérios para sempre montar bons roteiros. PROPOSTA (arquivo edicao/estrutura_roteiro.md): (1) Dívida de contexto: toda coisa/nome citado ganha identidade em até 1 batida e aparece na tela; (2) livro-caixa de dúvidas: cada frase abre/fecha dúvida, no máximo 2 abertas ao mesmo tempo, só a do loop fica aberta no fim; (3) 3 dívidas a pagar: CONTEXTO, PROPÓSITO (pra quê, até 40%) e PROMESSA (gancho respondido com número/consequência); (4) espinha de 7 módulos: Absurdo, Quem e pra quê, Problema, Truque, Limite, Resultado, CTA-ponte+loop, flexível (módulos 1+2 podem fundir); (5) nota C1–C9 (passa com 14/18 e nenhum zero); (6) processo: fatos incluindo 'pra quê' confirmado, cartão do espectador, teste do estranho; (7) novos checks no roteiro_lint (entidades sem identidade, propósito, livro-caixa) calibrados com vd040 v1 reprovando e Stuka/vd004/vd016/vd017 passando. PERGUNTA EXTRA: manter o teto de 25 s (7 módulos de até 16 palavras = 56–75 palavras) ou liberar ~30 s para temas de história? Avalie lacunas, contradições com molde_roteiro.md/escada/BIBLIA e o que é sem base.

# DECISÃO DO PRESIDENTE

## Veredito
**Aprovar com ajustes.**

Aprovamos a lógica das **3 Dívidas** (Contexto, Propósito e Promessa) e o **Livro-Caixa de Dúvidas** para eliminar o "vácuo de informação" criticado no vd040.

**Ajustes obrigatórios do Conselho:**
1. **Manter o teto em 25 s (alvo ~20 s, máximo 25 s)** para todos os vídeos. Se um tema de história exige mais de 25 s só para dar contexto básico, ele viola a regra de seleção de temas e deve ser descartado no garimpo (`edicao/BIBLIA.md` §0c).
2. **Manter as 5 partes oficiais** (`edicao/BIBLIA.md` §1) em vez de criar 7 módulos novos. As 3 dívidas entram como regras dentro dessas 5 partes.
3. **Validação 100% automática:** a nota C1–C9 não será calculada manualmente no chat (o que atrasa a operação pelo celular, `CLAUDE.md`); ela vira checagem automática dentro do `viitu.roteiro_lint`.

---

## Contradições com o que já existe

* **Liberar ~30 s para vídeos de história:** CONTRADIZ `edicao/BIBLIA.md` (§0e: *"alvo ~20 s, máximo 25 s"*) e `edicao/BIBLIA.md` (§0c: *"se precisa de muita explicação prévia, o tema fica guardado"*). Fica valendo o teto rígido de 25 s.
* **Substituir o molde por 7 módulos:** CONTRADIZ a estrutura em 5 partes de `edicao/BIBLIA.md` (§1). Mantemos as 5 partes (`[GANCHO]`, `[INÍCIO]`, `[MEIO]`, `[FINAL]`, `[CTA-PONTE/LOOP]`) e encaixamos as dívidas dentro delas.
* **Pontuação manual C1–C9 no chat:** CONTRADIZ a diretriz de simplicidade de `CLAUDE.md` (*"dono leigo que opera pelo celular, simples e direto"*). A validação será feita pelo código do linter.

---

## Base

* **Vídeos curtos retêm mais no canal:** Em `edicao/BIBLIA.md` (§0c), os 4 vídeos mais vistos do canal (> 20 mil views) tinham **menos de 16 s** (*piso molhado* 28,1k, *Cristiano Ronaldo* 26,4k, *piscou perdeu o dedo* 25,8k, *torcedor* 24,8k). O vd018 Stuka bateu 20 mil views em 5 h com 17,6 s (`dados/temas_feitos.md`).
* **Excesso de texto desacelera a narração:** Em `edicao/reclamacoes.md` (#21), o dono reprovou a narração a 2,74 pal/s (*"ficou lento"*) e fixou o piso em ≥ 3,0 pal/s. Tentar contar mais história em tempo limitado desacelera o ritmo.
* **Dívida de contexto corrige falha antiga:** Em `edicao/reclamacoes.md` (#6), a reclamação *"nem entendi a explicação e já acabou"* tem como causa a falta de 1 ideia por frase e contexto solto.
* **Liberar 30 s para história melhora a retenção:** **SEM BASE NO CANAL.** Os maiores sucessos narrativos/históricos recentes do canal rodaram abaixo de 25 s (vd018 Stuka em 17,6 s e vd031 Belenko em 22 s, em `dados/temas_feitos.md`).

---

## Como gravar

1. **Atualizar `edicao/BIBLIA.md` (§1):** Manter a tabela de 5 partes, adicionando a obrigação de quitar a **Dívida de Contexto** (dar identidade a qualquer nome/objeto citado) no `[INÍCIO]` e a **Dívida de Propósito** ("pra quê") até 40% do tempo no `[MEIO]`.
2. **Atualizar `edicao/molde_roteiro.md`:** Registrar a regra do Livro-Caixa de Dúvidas (no máximo 2 dúvidas abertas ao mesmo tempo; apenas a dúvida do loop permanece aberta no final).
3. **Atualizar `viitu/roteiro_lint.py`:** Adicionar as travas automáticas:
   * Nome/entidade citado sem explicação imediata = ❌.
   * Ausência do "pra quê" (propósito) até 40% do texto = ❌.
   * Roteiro com mais de 75 palavras ou estimado acima de 25 s = ❌.
4. **Remover rascunhos de 7 módulos:** Garantir que nenhum arquivo `edicao/` exija a estrutura de 7 blocos soltos.

---

## Pergunta para o dono

1. **Aplicar esta validação de Dívidas (Contexto e Propósito) imediatamente no roteiro do vd040 (mantendo em até 25 s)?** *(Opção recomendada: Sim, refazer o vd040 com contexto claro em 22–24 s)*.

---

## Confiança
**Alta.** Decisão baseada em métricas reais do Studio (`edicao/BIBLIA.md` §0c, §0e), nas reclamações gravadas do dono (`edicao/reclamacoes.md` #6 e #21) e aprovada por unanimidade no ranking de revisões do Conselho.

---
# Opiniões (anônimas na revisão)

## A — OLHEIRO DO NICHO
[respondido por gemini-3.6-flash, reserva]
### 1. VEREDITO
**Aprovar com ajuste:** aprovar a nova estrutura de roteiro (livro-caixa e os 7 módulos), mas ajustar a duração liberando **até 30 s APENAS para a categoria de História/Motivo Histórico**, mantendo 20–25 s para flagrantes e invenções visuais.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
*   **Duplica e substitui:** `edicao/BIBLIA.md` (§1 - Tabela de 5 partes do roteiro) e `edicao/molde_roteiro.md` (skill `/escada`, trava R20). A nova espinha de 7 módulos (Absurdo, Quem/Pra quê, Problema, Truque, Limite, Resultado, CTA+Loop) refatora a estrutura antiga.
*   **Contradiz o teto atual:** `edicao/BIBLIA.md` (§0e e §0c) e `edicao/fontes_das_regras.md` definem "alvo ~20 s, MÁXIMO 25 s". Tentar encaixar 7 módulos com contexto histórico em 25 s gera o problema do vd040 (informação cortada e confusa).

---

### 3. BASE (DADOS DOS CONCORRENTES E DO CANAL)

*   **O que os concorrentes que estouram fazem (Hall da Fama):**
    *   `hall_da_fama/canais/avidamaravilha.md`: Os vídeos de 31–45 s (mediana de **744k views**) e 46–60 s (mediana de **859k views**) performam muito melhor do que vídeos de 0–20 s (mediana de **24k views**). As histórias narrativas longas precisam de tempo de tela para situar o espectador (ex: *Homem que pulou sem paraquedas*, 10,1 mi em 81 s).
    *   `hall_da_fama/canais/ivangeneraltv.md`: A faixa de 31–45 s (mediana **317k views**) supera a faixa de 21–30 s (mediana **261k views**).
    *   `hall_da_fama/canais/ksodescobre.md`: Vídeos de 31–45 s têm mediana de **53k views** vs **28k views** nos de 21–30 s.
*   **O que o Viitu Shorts tem registrado:**
    *   `edicao/BIBLIA.md` (§0c): Os 4 maiores vídeos do Viitu (>20k views) tinham <16 s (*piso molhado* 28k, *Cristiano* 26k, *piscou perdeu o dedo* 25k, *torcedor* 24k). **Porém**, todos eram *flagrantes ou atitudes de bastidor* que dispensavam contexto.
    *   Quando o Viitu tenta contar uma *História/Processo complexo* (como o vd040 da pedra de Pequim ou vd031 do MiG-25) em 20–25 s, a trava de tempo estrangula o contexto ("pra quê/quem") e o roteiro falha.

---

### 4. RISCO PARA O CANAL
*   **Perder a identidade do "Especialista de Boteco" (`edicao/BIBLIA.md` §0e):** Se o contexto ("Dívida de contexto / Quem e pra quê") for entregue como uma aula formal e didática, o Viitu se afasta do seu DNA malandro e vira uma cópia genérica do *A vida é uma maravilha* ou *GeneralTV*. O nicho aceita vídeos mais longos (SEM BASE NO CANAL: público tolera mais tempo se houver narrativa), mas o Viitu precisa dar o contexto com a linguagem de rua do canal.
*   **Inflar vídeos simples sem necessidade:** Aplicar 30 s ou explicar "contexto demais" em flagrantes cotidianos ou invenções rápidas vai derrubar a retenção do canal, que provou funcionar melhor abaixo de 16 s nestes casos (`edicao/BIBLIA.md` §0c).

---

### 5. COMO FARIA (O AJUSTE CONCRETO)

1.  **Duração Seletiva por Categoria (`edicao/BIBLIA.md` §0c):**
    *   *Categoria 1 e 2 (Flagrante/Cotidiano e Habilidade/Trabalho Extremo):* Manter alvo ~20 s, **máximo 25 s** (55–70 palavras).
    *   *Categoria 3 e 4 (História Curta e Invenção/Motivo Histórico, ex: vd040, vd031):* Liberar o teto para **até 30 s** (~75–88 palavras a ≥3,0 pal/s), dando folga para quitar a "Dívida de Contexto" e o "Propósito" sem atropelar a fala.
2.  **Atualizar a `edicao/BIBLIA.md` (§1) e `edicao/molde_roteiro.md`:** Substituir a antiga tabela de 5 partes pela nova espinha de 7 módulos e implementar a validação C1–C9 no `roteiro_lint`.
3.  **Regra do Contexto de Boteco:** O módulo "Quem e pra quê" deve ser quitado em **no máximo 1 frase** usando comparação pop ou gíria leve (ex: em vez de *"No século XVI na China durante a Dinastia Ming..."*, usar: *"Os caras precisavam levar um bloco de 100 toneladas pro palácio do imperador sem nenhum guindaste..."*).

## B — ESTRATEGISTA DO YOUTUBE
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: Aprovar com ajuste. A estrutura resolve o "vácuo de informação", mas os 7 módulos estouram o tempo do canal.

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
   - **Contradiz BÍBLIA §0e**: O teto de 25s é inegociável para o padrão-ouro. 7 módulos de 16 palavras somam 112 palavras; a 3,0 pal/s (regra da BÍBLIA §0), o vídeo teria 37 segundos, o que mata a retenção de quem assiste no celular (BÍBLIA §0c: vídeos >20k views tinham <16s).
   - **Duplica BÍBLIA §1**: Já temos uma estrutura de 5 partes. Os 7 módulos são apenas um detalhamento técnico do que já deveria estar no "Início/Meio/Final".

3. **BASE**:
   - **BÍBLIA §0c**: Os maiores sucessos (piso molhado, Cristiano Ronaldo) são curtos e diretos.
   - **BÍBLIA §0e**: "Alvo ~20s, máximo 25s".
   - **edicao/reclamacoes.md (#6)**: O dono já reclamou de "nem entendi e já acabou". A "Dívida de Contexto" resolve isso sem precisar de mais tempo, apenas de melhor escolha de palavras.
   - **SEM BASE NO CANAL**: A ideia de "livro-caixa de dúvidas" é uma técnica de roteiro externa (storytelling), mas útil para evitar que o espectador se perca.

4. **RISCO PARA O CANAL**:
   - **Retenção**: Liberar 30s para temas de história é perigoso. O YouTube Shorts pune vídeos longos que não sustentam o "Especialista de Boteco" (ritmo rápido). Se o roteiro ficar denso demais, o dono (leigo) terá dificuldade de editar pelo celular (BÍBLIA §0).
   - **Conteúdo Inautêntico**: Roteiros muito engessados em 7 módulos podem soar repetitivos para o algoritmo (edicao/conhecimento_youtube.md §4).

5. **COMO FARIA (O AJUSTE CONCRETO)**:
   - **Não mude o teto**: Mantenha **25 segundos** como regra absoluta. Se o tema de história não couber em 25s com a "Dívida de Contexto" paga, o tema é ruim para o canal e deve ser guardado (BÍBLIA §0c).
   - **Fusão de Módulos**: Em vez de 7 módulos novos, aplique as regras de "Dívida" dentro das 5 partes que o dono já conhece (BÍBLIA §1):
     1. **GANCHO**: Abre a dúvida (Dívida de Promessa).
     2. **INÍCIO**: Paga o Contexto (Quem/Onde) em 1 frase.
     3. **MEIO**: Paga o Propósito (Pra quê) enquanto o 3D mostra o Truque.
     4. **FINAL**: Paga a Promessa (Resultado).
     5. **CTA/LOOP**: Fecha o livro-caixa.
   - **Ação**: Rode o `roteiro_lint` com o check de "Entidades sem Identidade" (citou nome? tem que dizer o que é na hora).

Próximo comando: `/roteiro` (aplicando a escada de contexto sem estourar os 25s).

## C — CAÇADOR DE CONTRADIÇÕES
1. **VEREDITO**: Aprovar com ajuste (a estrutura resolve a confusão, mas o teto de 25s é inegociável).

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
   - **Contradiz Duração**: `BÍBLIA.md (§0e)` e `CLAUDE.md (DNA)` definem "máximo 25 s". Liberar 30s quebra a regra de 28/11 que substituiu o teto antigo.
   - **Duplica Estrutura**: `BÍBLIA.md (§1)` já define 5 partes (Gancho, Início, Meio, Final, CTA). Os "7 módulos" duplicam isso com nomes novos, gerando confusão no `roteiro_lint`.
   - **Contradiz Estilo**: `BÍBLIA.md (§0e)` define "Especialista de Boteco". 7 módulos podem tornar o vídeo didático/longo demais, perdendo a malandragem de "explicar rápido no bar".

3. **BASE**:
   - **Duração**: `BÍBLIA.md (§0c)` mostra que os vídeos de maior sucesso (Piso molhado 28k, Cristiano 26k) tinham menos de 16s.
   - **Reclamação**: `edicao/reclamacoes.md (#6)` confirma que o dono odeia "nem entendi e já acabou", mas a `BÍBLIA.md (§0e)` fixou 25s para resolver isso sem perder a dinâmica.
   - **SEM BASE NO CANAL**: Não há dados no canal provando que vídeos de 30s retêm mais que os de 25s; a tendência medida é o contrário.

4. **RISCO PARA O CANAL**:
   - **Queda de Retenção**: Vídeos de 30s em canais pequenos de curiosidades tendem a derrubar a métrica "Escolheram assistir" (Conhecimento YouTube §1).
   - **Engessamento**: Criar 7 módulos obrigatórios para um vídeo de 20s resultará em frases picotadas de 3 segundos, impedindo a "Ação Contínua" de até 4,5s (`especificacao.json`).

5. **COMO FARIA**:
   - **Manter as 5 partes** da `BÍBLIA.md (§1)` para não quebrar o código atual.
   - **Integrar as "3 Dívidas"** (Contexto, Propósito, Promessa) como critérios de aprovação dentro dessas 5 partes.
   - **Teto Rígido**: Manter 25s. Se o tema (ex: Cidade Proibida) não couber em 25s com clareza, ele deve ser cortado ou simplificado, conforme `CLAUDE.md`: "cortar informação, nunca encher".
   - **Ajuste no Linter**: O `roteiro_lint` deve barrar "entidades sem identidade" (ex: citar 'Cidade Proibida' sem mostrar/explicar o que é em 1 s), resolvendo a queixa do dono no vd040.

**Próximo comando**: `/roteiro` (aplicando as 3 dívidas no molde de 5 partes).

## D — ANALISTA DE RETENÇÃO
[respondido por gemini-3.5-flash, reserva]
### 1. VEREDITO
**Aprovar com ajuste.** A inclusão da "dívida de propósito" e do "livro-caixa de dúvidas" resolve a falta de clareza sem precisar esticar a duração do vídeo.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
* **Contradiz a BÍBLIA §0e (`edicao/BIBLIA.md` e `CLAUDE.md` §Duração):** A proposta de liberar ~30 s para vídeos de história viola a decisão do dono de 28/11, que fixou **alvo ~20 s, MÁXIMO 25 s** (~55–75 palavras a ≥ 3,0 palavras/s).
* **Duplica a BÍBLIA §1 (`edicao/BIBLIA.md` §1):** A estrutura atual já exige 5 partes (`[GANCHO]`, `[INÍCIO]`, `[MEIO]`, `[FINAL]`, `[CTA-PONTE/LOOP]`). Desmembrar em 7 módulos reorganiza as mesmas 55–75 palavras sem mudar o tempo disponível.

---

### 3. BASE
* **Curto prende mais no Studio (`edicao/BIBLIA.md` §0c):** Os 4 vídeos mais vistos do canal (> 20 mil views) tinham **menos de 16 s** e mais de **105% de visualização média** (*Piso molhado* 28,1k, *Cristiano Ronaldo* 26,4k, *Piscou o olho* 25,8k, *Torcedor* 24,8k).
* **Voz lenta derruba retenção (`edicao/reclamacoes.md` #21):** No vd016, a narração abaixo da velocidade mínima (2,74 pal/s contra o padrão de ≥ 3,0 pal/s) deixou o vídeo lento e derrubou a retenção. Tentar contar mais história em 25–30 s sem cortar texto força a voz a desacelerar.
* **Queda de retenção por vídeos longos (`edicao/BIBLIA.md` §0b):** Em 26/11, o dono registrou que a retenção média do canal caiu de **76–80% para 58%** quando os vídeos começaram a acumular explicação longa e sem método visual.
* **Dado sobre história em 30 s:** **SEM BASE NO CANAL.** Não existe dado no Studio provando que vídeos de história de 30 s retêm mais do que os de 20–25 s no @viitushorts. O vd031 (história do piloto soviético) foi fechado com 22 s.

---

### 4. RISCO PARA O CANAL
Subir o teto para 30 s em vídeos de história aumenta a taxa de rejeição nos primeiros segundos se o gancho e o propósito demorarem para se pagar. Se a retenção cair para próximo de 58%, o algoritmo do Shorts reduz o volume "Mostrado no feed" (`edicao/conhecimento_youtube.md` §1), diminuindo o alcance global do canal.

---

### 5. COMO FARIA (AJUSTE CONCRETO)
1. **Manter o teto em 25 s cravados (BÍBLIA §0e):** Manter o limite de ~55–75 palavras a ≥ 3,0 pal/s para todos os temas, incluindo histórias.
2. **Aplicar a Dívida de Propósito até 40% do vídeo:** Adicionar a regra no `[INÍCIO]` do roteiro: se o texto citar um objeto/pessoa (*ex.: pedra de 100 toneladas*), obrigatoriamente deve dizer **o que é e para onde vai** na mesma frase ou na seguinte (*ex.: "para construir a Cidade Proibida"*), antes de entrar na explicação técnica (3D).
3. **Trava no `roteiro_lint`:** Integrar o check automático no linter para barrar termos soltos sem o "para quê" declarado no bloco `[INÍCIO]`, mantendo o fluxo do script travado em até 25 s.

## E — GUARDIÃO DO DNA
### 1. VEREDITO
**Aprovar com ajuste.**

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
* **Duplica a estrutura vigente:** Em `BIBLIA.md` (§1 - "Roteiro em partes"), a estrutura oficial já tem 5 partes mapeadas (`[GANCHO]`, `[INÍCIO]`, `[MEIO]`, `[FINAL]`, `[CTA]` + `LOOP`). Criar "7 módulos" cria concorrência de regras com `edicao/molde_roteiro.md`.
* **Contradiz o filtro de seleção de temas:** Em `BIBLIA.md` (§0c), está cravado: *"se precisa de muita explicação prévia, o tema fica guardado."* Subir o teto para 30 s por falta de contexto contraria esta instrução.

---

### 3. BASE
* **Retenção e Duração:** `BIBLIA.md` (§0e) define *"DURAÇÃO: alvo ~20 s, máximo 25 s"*. `BIBLIA.md` (§0c) registra que os 4 vídeos com mais de 20 mil views tinham menos de 16 s (piso molhado 28k, Cristiano 26k, piscou perdeu o dedo 25k, torcedor 25k). O vd018 Stuka (20k em 5h) tinha 17,6 s.
* **Falta de clareza prévia:** Em `edicao/reclamacoes.md` (#6), o dono já reclamou *"nem entendi a explicação e já acabou"*, cuja regra definida foi *"ouro parcelado: 1 ideia por frase; 1 conceito do roteiro = 1 bloco"*.
* **Dúvida sobre liberar 30 s:** Liberar 30 s para "temas de história" é **SEM BASE MEDIDA NO CANAL** (os vídeos longos do canal de 39s a 45s ficaram historicamente entre as piores audiências no `hall_da_fama/canais/viitushorts.md`, como o vd004 antigo e vídeos de 5k-11k views).

---

### 4. RISCO PARA O CANAL
* **Perda do DNA "Especialista de Boteco":** Encher o roteiro com 7 módulos rígidos e checagem burocrática (nota C1–C9) corre o risco de transformar o narrador em um "professor de história de enciclopédia", apagando o tom malandro adulto (`CLAUDE.md` — DNA: *"te explico como o mundo funciona, do meu jeito malandro"*).
* **Barrigar o ritmo:** Forçar 30 s para caber todo o contexto histórico derruba a retenção inicial, que depende da regra dos 75%+ (`BIBLIA.md` §0c) e do gancho urgente em ≤ 2 s.

---

### 5. COMO FARIA (O AJUSTE CONCRETO)

1. **Manter o teto de 25 s (NÃO liberar 30 s):** Seguir estritamente a `BIBLIA.md` (§0c e §0e). Se uma história precisa de mais de 25 s só para explicar quem é o personagem ou onde fica a cidade, o tema não passa na Trava 0 de temas e deve ser guardado.
2. **Integrar os conceitos nas 5 partes da BÍBLIA (sem inventar 7 módulos):**
   * **No `[INÍCIO]` (0–5 s):** Cobrir a **Dívida de Contexto** ("Quem" e "O quê") em 1 frase rápida, usando comparações pop do DNA (ex: em vez de aula sobre a China do séc. XV, usar *"Os imperadores chineses..."*).
   * **No `[MEIO]` (5–15 s):** Cobrir a **Dívida de Propósito** ("Pra quê") com o *pulo do gato de boteco* (a sacada técnica em linguagem de rua).
   * **No `[FINAL]` (15–20 s):** Cobrir a **Promessa** (o resultado/payoff visual).
3. **Validação simples no `roteiro_lint`:** Implementar as checagens no script (se cita um sujeito/objeto, a frase seguinte precisa dizer o "pra quê" dele), sem criar pontuação burocrática C1–C9 no chat, mantendo o processo simples para quem opera pelo celular.

Proximo comando sugerido: `/roteiro`

---
# Revisões

## ANALISTA DE RETENÇÃO
[respondido por gemini-3.5-flash, reserva]
### Avaliação da Proposta (Analista de Retenção)

1. **Veredito da Proposta**: **Aprovar com ajustes rígidos.** A lógica do "livro-caixa" e o pagamento imediato da "dívida de contexto" resolvem diretamente a falha do vd040 (`edicao/reclamacoes.md` #6 e nota de 09/12). Porém, **o teto de 25 segundos não deve ser alterado para 30 segundos**.
2. **Contradições e Duplicações**:
   - **Duplicação de Estrutura**: Criar "7 módulos" duplica e conflita com a estrutura oficial de 5 partes de `edicao/BIBLIA.md` (§1). O correto é injetar as "3 dívidas" (Contexto, Propósito, Promessa) dentro das 5 partes já existentes (`[GANCHO]`, `[INÍCIO]`, `[MEIO]`, `[FINAL]`, `[CTA]/LOOP`).
   - **Contradição com Filtro de Temas**: Elevar o teto para 30 s para "explicar histórias" viola `edicao/BIBLIA.md` (§0c: *"se precisa de muita explicação prévia, o tema fica guardado"*). Se um tema exige 30 s só para contextualizar, é o tema que deve ser descartado na Trava 0, não a regra do canal que deve ser afrouxada.
3. **Análise de Duração e Dados**:
   - Em `edicao/BIBLIA.md` (§0c), os 4 maiores sucessos do canal (*piso molhado* 28k, *Cristiano* 26k, *piscou perdeu o dedo* 25k, *torcedor* 24k) tinham todos **menos de 16 segundos**. Em `hall_da_fama/canais/viitushorts.md`, os vídeos antigos do canal com mais de 35 s estagnaram com retenção baixa.
   - Embora concorrentes maiores (`hall_da_fama/canais/avidamaravilha.md`) performem bem na faixa de 31–45 s, no estágio do @viitushorts o teto de 25 s (`edicao/BIBLIA.md` §0e) preserva a métrica "Escolheram assistir" e evita edições pesadas no celular.

---

### Avaliação das Respostas dos Conselheiros

- **Resposta E**: Identificou com precisão a trava de seleção de temas de `edicao/BIBLIA.md` (§0c), citou o histórico de vídeos longos em `hall_da_fama/canais/viitushorts.md` e defendeu a simplicidade de operação mobile sem burocracia de notas C1–C9.
- **Resposta C**: Teve excelente visão de retenção ao citar o limite de ação contínua de `especificacao.json`, mantendo a rigidez dos 25 s e integrando as dívidas na estrutura de 5 partes existente.
- **Resposta B**: Acertou ao defender os 25 s e a integração no linter, mas errou o cálculo de palavras da proposta ao multiplicar 7 × 16 = 112 palavras (a proposta previa 56–75 palavras no total).
- **Resposta A**: Fez uma excelente pesquisa de dados dos concorrentes (`avidamaravilha.md`), mas errou estrategicamente ao sugerir a liberação de 30 s, contrariando o filtro interno do canal (`edicao/BIBLIA.md` §0c).

---

RANKING: E > C > B > A

- **Resposta E**: Foi a mais precisa ao apontar que temas que exigem 30 s devem ser descartados no filtro (`BIBLIA.md` §0c) e ao vetar burocracias no celular.
- **Resposta C**: Manteve o foco correto em retenção e citou a trava técnica de ação contínua em `especificacao.json`.
- **Resposta B**: Defendeu bem a regra de 25 s, mas cometeu uma pequena falha na matemática do volume de palavras.
- **Resposta A**: Trouxe ótimos dados de concorrentes, mas errou ao recomendar a flexibilização do teto para 30 s.

## GUARDIÃO DO DNA
### Avaliação da Resposta A
* **Embasamento:** Muito forte ao usar dados reais dos concorrentes (`hall_da_fama/canais/avidamaravilha.md`, `ivangeneraltv.md`, `ksodescobre.md`) e do próprio canal (`edicao/BIBLIA.md` §0c). Identificou corretamente como SEM BASE NO CANAL a ideia de que o público aceita vídeos mais longos.
* **Contradições:** Mapeou com precisão a duplicidade com a estrutura de 5 partes (`edicao/BIBLIA.md` §1) e a contradição com o teto de 25 s (`edicao/BIBLIA.md` §0e).
* **Utilidade para o canal:** Liberar 30 s para histórias tem respaldo nos concorrentes do Hall da Fama, mas traz risco real de derrubar a retenção em um canal operado pelo celular.

### Avaliação da Resposta B
* **Embasamento:** Usou `edicao/BIBLIA.md` (§0c, §0e) e `edicao/reclamacoes.md` (#6), marcando a técnica de storytelling como SEM BASE NO CANAL.
* **Contradições:** Acertou ao apontar a duplicidade com as 5 partes e a violação do teto rígido de 25 s.
* **Utilidade para o canal:** Defende bem o teto de 25 s, mas cometeu um erro matemático de leitura: 7 módulos de *até* 16 palavras somam entre 56–75 palavras no total do roteiro, e não 112 palavras fixas.

### Avaliação da Resposta C
* **Embasamento:** Embasada em `edicao/BIBLIA.md` (§0c, §0e), `edicao/reclamacoes.md` (#6) e `CLAUDE.md`, marcando a retenção em 30 s como SEM BASE NO CANAL.
* **Contradições:** Acertou ao mostrar que 7 módulos engessados contradizem o tom "Especialista de Boteco" (`edicao/BIBLIA.md` §0e) e a diretriz de "cortar informação" (`CLAUDE.md`).
* **Utilidade para o canal:** Excelente proposta de manter as 5 partes originais e apenas incluir as "3 dívidas" no `roteiro_lint`, preservando a operação simples do dono.

### Avaliação da Resposta D
* **Embasamento:** A mais completa em dados internos: citou `edicao/BIBLIA.md` (§0b, §0c, §0e), `edicao/reclamacoes.md` (#21 - narração lenta derrubando retenção) e `edicao/conhecimento_youtube.md` (§1).
* **Contradições:** Mapeou a violação direta da decisão de 28/11 e a duplicidade com o molde de 5 partes.
* **Utilidade para o canal:** Provou com dados do próprio canal que tentar explicar mais história força a desaceleração da voz, reduzindo a retenção média e a distribuição do algoritmo.

---

RANKING: D > C > A > B

* **Resposta D:** Campeã por usar métricas internas do canal (`reclamacoes.md` #21 e `BIBLIA.md` §0b) para demonstrar que esticar o vídeo desacelera a fala e prejudica a retenção.
* **Resposta C:** Segunda colocada por proteger o DNA de "Especialista de Boteco" e propor a integração das 3 dívidas na estrutura de 5 partes sem inflar o código.
* **Resposta A:** Terceira colocada por trazer uma ótima análise comparativa do Hall da Fama, embora assuma o risco de estourar a regra de 25 s.
* **Resposta B:** Quarta colocada por defender a retenção correta de 25 s, mas falhar ao errar o cálculo de palavras da proposta.

## CAÇADOR DE CONTRADIÇÕES
Como **CAÇADOR DE CONTRADIÇÕES**, analisei a proposta do dono e as respostas dos conselheiros frente aos arquivos oficiais (`BIBLIA.md`, `molde_roteiro.md`, `reclamacoes.md`).

### 1. ANÁLISE DA PROPOSTA DO DONO (09/12)

*   **A Contradição Matemática:** A proposta sugere 7 módulos de até 16 palavras cada. Total: **112 palavras**. Seguindo a regra de locução do canal de ≥ 3,0 pal/s (`BIBLIA.md` §0), o vídeo teria **37 segundos**. Isso viola frontalmente o "MÁXIMO 25 s" definido em `BIBLIA.md` (§0e) e a decisão de 28/11.
*   **A Contradição de Processo:** O canal é operado por um "dono leigo pelo celular" (Contexto). Uma nota de C1–C9 e 7 módulos técnicos tornam o processo burocrático e lento, colidindo com a necessidade de simplicidade para edição mobile.
*   **O Acerto (Dívida de Contexto):** A falha do vd040 ("que cidade proibida?") é real. Em `reclamacoes.md` (#6), o dono já admitiu que o espectador se perde. A ideia de "quitar a dívida" de quem/onde/pra quê é a solução para o "vácuo de informação", mas ela deve caber na estrutura de 5 partes já existente (`BIBLIA.md` §1).
*   **Veredito sobre os 30 segundos:** **NÃO LIBERAR.** A base de dados do canal em `BIBLIA.md` (§0c) prova que os vídeos que estouraram (>20k views) têm **menos de 16 segundos**. Liberar 30 s para história é "SEM BASE NO CANAL" e ignora que o vd004 (longo) foi um fracasso de audiência.

---

### 2. AVALIAÇÃO DAS RESPOSTAS

*   **RESPOSTA D:** É a mais técnica e fiel aos dados. Identificou com precisão que a proposta de 30 s viola a decisão de 28/11 e usou o dado de retenção (queda para 58%) de `BIBLIA.md` (§0b) para barrar o aumento de tempo.
*   **RESPOSTA E:** Excelente ao citar a "Trava 0" de temas (`BIBLIA.md` §0c). Se um tema exige 30 s para ser explicado, ele não é um tema para o Viitu Shorts; é um tema ruim para o formato do canal. Protege bem o DNA de "Especialista de Boteco".
*   **RESPOSTA B:** Correta ao notar que 112 palavras matariam a retenção, mas menos detalhada que a D nas bases de dados.
*   **RESPOSTA A:** É a mais perigosa. Baseia-se em dados de **concorrentes** (A Vida é uma Maravilha) para sugerir 30-60 s, ignorando que o Viitu Shorts tem um DNA e um histórico de retenção diferentes. O que funciona para um canal de documentário não se aplica ao "Especialista de Boteco" que opera pelo celular.

---

### 3. CONCLUSÃO DO REVISOR

A estrutura de "Dívidas" (Contexto, Propósito, Promessa) deve ser aprovada como um **filtro de qualidade de texto**, não como uma nova minutagem. O erro do vd040 não foi o tempo curto, foi gastar palavras com detalhes inúteis e esquecer de dizer "o que era a pedra".

**Ajuste sugerido:** Manter as 5 partes da `BIBLIA.md` (§1), mas incluir no `roteiro_lint` que o `[INÍCIO]` deve obrigatoriamente quitar a "Dívida de Contexto" (Quem/O quê) e o `[MEIO]` a "Dívida de Propósito" (Pra quê).

**RANKING: D > E > B > A**

*   **D:** Melhor uso de datas e métricas de retenção para barrar o aumento de tempo.
*   **E:** Melhor defesa do DNA do canal e da regra de seleção de temas (Trava 0).
*   **B:** Identificou bem a contradição matemática das 112 palavras.
*   **A:** Errou ao priorizar dados externos (concorrentes) sobre o histórico real de fracassos longos do canal.

## ESTRATEGISTA DO YOUTUBE
### AVALIAÇÃO DAS RESPOSTAS DOS CONSELHEIROS

*   **RESPOSTA A:** **Incorreta no veredito de duração.** Usou corretamente os dados dos concorrentes (`hall_da_fama/canais/avidamaravilha.md` e `ksodescobre.md`), mas errou ao propor liberar 30 s para História, contrariando a trava de 25 s (`edicao/BIBLIA.md` §0e) e o fato de que no Viitu Shorts vídeos longos perdem retenção (`edicao/BIBLIA.md` §0b).
*   **RESPOSTA C:** **Boa, mas rasa em dados internos.** Acertou ao manter o teto de 25 s e integrar as 3 dívidas nas 5 partes da `edicao/BIBLIA.md` (§1), mas citou poucas métricas específicas do canal em comparação com D e E.
*   **RESPOSTA D:** **Muito bem embasada.** Identificou o impacto do ritmo de narração (`edicao/reclamacoes.md` #21) e da queda de retenção para 58% (`edicao/BIBLIA.md` §0b), provando com dados do Studio (`edicao/BIBLIA.md` §0c) que esticar a duração para 30 s prejudica o canal.
*   **RESPOSTA E:** **Excelente visão de projeto.** Trouxe um ponto crucial esquecido pelos outros: a regra da `edicao/BIBLIA.md` (§0c) que exige guardar o tema se ele precisar de explicação prévia demais, além de citar o histórico de vídeos longos no próprio canal (`hall_da_fama/canais/viitushorts.md`).

---

### MINHA AVALIAÇÃO DA PROPOSTA DO DONO

1.  **Dívidas e Livro-Caixa:** Aprovar a lógica de **Dívida de Contexto e Propósito** (pagar até 40% do vídeo). Isso resolve diretamente a queixa do vd040 (`edicao/reclamacoes.md` #6).
2.  **Módulos (7 vs 5 partes):** **NÃO criar 7 módulos novos.** A estrutura oficial de 5 partes (`edicao/BIBLIA.md` §1) deve ser mantida para não engessar quem opera pelo celular; as dívidas entram como *critérios de validação* dentro dessas 5 partes.
3.  **Duração (25 s vs 30 s):** **MANTER O TETO EM 25 S.** Se uma história precisa de 30 s para fazer sentido, ela falha na Trava 0 de seleção de temas (`edicao/BIBLIA.md` §0c: *"se precisa de muita explicação prévia, o tema fica guardado"*). Liberar 30 s para temas narrativos sem teste prévio no canal é **SEM BASE MEDIDA NO CANAL**.

---

RANKING: E > D > C > A

## OLHEIRO DO NICHO
### Avaliação dos Conselheiros

* **RESPOSTA B**: Acertou ao defender o teto de 25 s (`BIBLIA.md` §0e) e identificar a falta de base para vídeos de história de 30 s, mas errou a matemática ao assumir 112 palavras (o enunciado limitou o total a 56–75 palavras).
* **RESPOSTA C**: Muito boa ao alertar que trocar as 5 partes (`BIBLIA.md` §1) por 7 módulos gera duplicidade desnecessária e ameaça a diretriz do `CLAUDE.md` ("cortar informação, nunca encher").
* **RESPOSTA D**: Extremamente precisa em dados, trazendo o impacto da narração lenta (`reclamacoes.md` #21), a queda de retenção histórica para 58% (`BIBLIA.md` §0b) e a prova de que histórias curtas funcionam (vd031 com 22 s em `BIBLIA.md` §0c).
* **RESPOSTA E**: A melhor resposta por cruzar dados históricos de vídeos de 39–45 s no `hall_da_fama/canais/viitushorts.md`, usar o sucesso do vd018 Stuka (17,6 s) e proteger o tom do canal registrado em `CLAUDE.md` (Especialista de Boteco).

---

RANKING: E > D > C > B