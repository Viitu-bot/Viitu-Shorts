# Faxina das regras — 06/12/2026 12:49

[respondido por gemini-3.5-flash, reserva]
Aqui está a lista única e unificada de todas as contradições encontradas nos arquivos do canal, combinando as duas auditorias sem repetições. Todos os itens mantêm exclusivamente as citações extraídas das auditorias.

---

### 1. Duração do Vídeo (Alvo e Teto Maximum)
* **Trechos / Arquivos:**
  * `CLAUDE.md` → *"Duração (dono 28/11): alvo ~20 s, MÁXIMO 25 s (antes: 12–18 s…)"*
  * `edicao/BIBLIA.md` (§0e, dono 28/11) → *"alvo ~20 s, máximo 25 s (substitui o 12–18 s/teto 30 s do §0c)"*
  * `edicao/BIBLIA.md` (§0, 24/11) → *"alvo 35–45 s"*
  * `edicao/BIBLIA.md` (§1, Tabela de Formatos) → *"Bastidor 20–28 s (com CTA até ~30 s/72 palavras)"*
  * `edicao/fontes_das_regras.md` → *"alvo 12–18 s, teto 30 s (dono 26/11)"*
* **Recomendação:** Padronizar todos os arquivos (`BIBLIA.md` §0 e §1, e `fontes_das_regras.md`) para o teto vigente de 28/11: **alvo em ~20 s e máximo cravado em 25 s** (aprox. 55–75 palavras).
* **Precisa de decisão do dono?** **NÃO** (o dono já definiu em 28/11).

---

### 2. Regra do CTA (Proibido vs. CTA-Ponte Obrigatório)
* **Trechos / Arquivos:**
  * `CLAUDE.md` → *"CTA-PONTE (dono 28/11, BÍBLIA §0e, do vd024 em diante): o CTA nasce do que o vídeo mostrou, entra com a prova ainda na tela (75–90%) e EMENDA no loop; alterna pergunta (comentário) × elogio (inscrição)"*
  * `edicao/BIBLIA.md` (§0e, dono 28/11) → *"CTA-PONTE (substitui o 'proibido CTA no fim' de 24/11 a partir do vd024)"*
  * `edicao/BIBLIA.md` (§0, 24/11) → *"O CTA de inscrição/like no fim sai... PROIBIDO CTA no fim"*
  * `edicao/especificacao.json` → `"cta": "nenhum explícito na maioria (19/35); loop no lugar"`
  * `edicao/reclamacoes.md` (#7) → *"sem CTA por padrão; quando houver, elogio contextual (Martim-pescador)"*
* **Recomendação:** Atualizar `especificacao.json`, `reclamacoes.md` (#7) e `BIBLIA.md` (§0) para remover "sem CTA por padrão" e fixar o **CTA-ponte obrigatório** (entra em 75–90% do vídeo alternando pergunta e elogio antes do loop).
* **Precisa de decisão do dono?** **NÃO** (o dono já alterou a regra em 28/11 a partir do vd024).

---

### 3. Volume da Trilha Sonora (Mixagem em dB)
* **Trechos / Arquivos:**
  * `CLAUDE.md` → *"música −16 na mixagem (audível sob a voz contínua)"*
  * `edicao/BIBLIA.md` (§0, dono 24/11) → *"efeitos −10 a −5 dB e música −16 na mixagem, audível sob a voz"*
  * `edicao/especificacao.json` → `"musica_fala": -16` (com ducking/abaixamento de 2.5)
  * `edicao/fontes_das_regras.md` → *"música −20 sob a voz (v3)"* e em outro trecho *"trilha −22 a −26 dB"*
* **Recomendação:** Apagar as referências antigas ("−20 dB" e "−22 a −26 dB") em `fontes_das_regras.md` e fixar **−16 dB na mixagem** sob a voz.
* **Precisa de decisão do dono?** **NÃO** (parâmetro fixado pelo dono em 24/11 e mantido no `especificacao.json`).

---

### 4. Embutimento e Fonte da Música (No Arquivo vs. App do YouTube)
* **Trechos / Arquivos:**
  * `CLAUDE.md` → *"Música 'sans.' (Toby Fox) em 7/12 (só pelo app). No arquivo: biblioteca de música de JOGO ANTIGO livre (`assets/musica/jogo_antigo/`)"*
  * `edicao/BIBLIA.md` (§4) → *"~~[superado 20/11 e 27/11 → trilha SEMPRE dentro do arquivo, da biblioteca de JOGO ANTIGO livre… música de terceiro ('sans.') só pelo app]~~"*
  * `edicao/identidade.md` (§1) → *"Direitos: usar pelo app do YouTube (Adicionar som → 'sans.' Toby Fox…), nunca embutida no arquivo (Content ID)"*
  * `assets/musica/jogo_antigo/LEIA.md` → *"trilha no arquivo sempre"*
* **Recomendação:** Corrigir `identidade.md` (§1) para esclarecer que a proibição de embutir aplica-se **apenas a músicas com direitos autorais (como "sans.")**. A trilha 8-bit/16-bit livre vai **sempre embutida no arquivo exportado**.
* **Precisa de decisão do dono?** **NÃO** (regra unificada em 27/11 e 07/12).

---

### 5. Volume do DING de Abertura
* **Trechos / Arquivos:**
  * `CLAUDE.md` → *"abertura no nível da voz (identidade)"*
  * `edicao/BIBLIA.md` (§2) → *"ding tem que ser OUVIDO (nível da voz, fora do abaixamento)"*
  * `edicao/especificacao.json` → `"ding": -8`
* **Recomendação:** Corrigir o parâmetro em `edicao/especificacao.json` mudando a chave de `"ding": -8` para `"ding": 0` (nível da voz).
* **Precisa de decisão do dono?** **NÃO** (regra estabelecida em 24/11).

---

### 6. Duração de Cena e Exceção de Ação Contínua
* **Trechos / Arquivos:**
  * `CLAUDE.md` → *"corte a cada 2–3 s"*
  * `edicao/BIBLIA.md` (§0) → *"corte ≤ 3 s"*
  * `edicao/especificacao.json` (`_max_cena_28_11`) → *"cena comum até 3,0 s, ação que precisa terminar até 4,5 s ('acao_continua'), média do vídeo 1,5–2,5 s"*
  * `edicao/retencao_storyboard.md` (§0c, dono 28/11) → *"AÇÃO que precisa terminar na tela… o tempo da ação, até 4,5 s ('acao_continua')… A MÉDIA do vídeo fica em 1,5–2,5 s"*
* **Recomendação:** Atualizar `CLAUDE.md` e `BIBLIA.md` (§0) para documentar a exceção: corte padrão de 1,5 a 3,0 s, permitindo **até 4,5 s se rotulado como `acao_continua`**.
* **Precisa de decisão do dono?** **NÃO** (exceção criada pelo dono em 28/11).

---

### 7. Limitação e Contagem de Efeitos Sonoros (SFX)
* **Trechos / Arquivos:**
  * `CLAUDE.md` → *"Máx. 1 efeito de AÇÃO a cada 3 s; whoosh (−14) em TODA troca"*
  * `biblioteca_sfx/LEIA.md` → *"máx. 1 efeito de AÇÃO a cada 3 s (whoosh, ambiência e foley não contam)"*
  * `edicao/fontes_das_regras.md` → *"Máx. 1 efeito a cada 3 s | 3 s"*
* **Recomendação:** Especificar em `edicao/fontes_das_regras.md` que a trava de 3 segundos aplica-se **exclusivamente a efeitos de AÇÃO**, liberando whoosh, foley e ambiência dessa contagem.
* **Precisa de decisão do dono?** **NÃO** (detalhado em 27/11 em `biblioteca_sfx/LEIA.md`).

---

### 8. Estilo Visual do 3D
* **Trechos / Arquivos:**
  * `edicao/reclamacoes.md` (#3) → *"3D básico... avião de ré"* (18/11)
  * `CLAUDE.md` → *"Personagem do canal caricato low poly... modelo real... céu HDRI... Trava R19"* (29/11)
  * `edicao/BIBLIA.md` (§0f) → *"Personagem do canal caricato low poly... modelo real... céu HDRI... Trava R19"* (29/11)
* **Recomendação:** Marcar a reclamação antiga #3 em `reclamacoes.md` como superada pela Trava R19 (29/11). É proibido usar cenários/bonecos básicos; usar o Personagem do Canal (cabelo cacheado, moletom preto, lua no peito) e modelos reais com céu HDRI (padrão vd018 Stuka).
* **Precisa de decisão do dono?** **NÃO** (padrão fixado pelo dono em 29/11).

---

### 9. Voz do Narrador
* **Trechos / Arquivos:**
  * `CLAUDE.md` → *"Voz: OTTO na ElevenLabs"* (28/11)
  * `edicao/identidade.md` → *"O clone 'Minha voz' saiu por eco... volta ao Otto"* (28/11)
* **Recomendação:** Padronizar em todos os arquivos de orientação que a voz oficial é **exclusivamente o OTTO da ElevenLabs**, descartando o clone da voz do dono.
* **Precisa de decisão do dono?** **NÃO** (decidido em 28/11 devido a problemas de eco no clone).

---
## Auditoria 1
Aqui está o relatório completo da **FAXINA DAS REGRAS**, com as contradições e duplicações encontradas nos arquivos do canal. As divergências foram ordenadas da que **mais afeta a montagem/edição do vídeo** para a que menos afeta.

---

### 1. DURAÇÃO DO VÍDEO (TETO E ALVO)
* **arquivo A → trecho:** `CLAUDE.md` → *"Duração (dono 28/11): alvo ~20 s, MÁXIMO 25 s (antes: 12–18 s…)"*
* **arquivo B → trecho:** `edicao/BIBLIA.md` (§0e, dono 28/11) → *"alvo ~20 s, máximo 25 s (substitui o 12–18 s/teto 30 s do §0c)"*
* **arquivo C → trecho:** `edicao/BIBLIA.md` (§1, Tabela de Formatos) → *"Bastidor 20–28 s (com CTA até ~30 s/72 palavras)"*
* **arquivo D → trecho:** `edicao/fontes_das_regras.md` → *"alvo 12–18 s, teto 30 s (dono 26/11)"*
* **Qual parece mais recente/vigente:** **28/11/2026** (`CLAUDE.md` e `BIBLIA.md` §0e). O alvo vigente é **~20 s com teto máximo cravado em 25 s**.
* **O que fazer:** Atualizar a tabela do §1 da `BIBLIA.md` (remover a menção a "30 s") e a tabela em `edicao/fontes_das_regras.md` para refletir o teto de 25 s estabelecido em 28/11.

---

### 2. REGRA DO CTA (PROIBIDO vs. OBRIGATÓRIO ALTERNADO)
* **arquivo A → trecho:** `CLAUDE.md` → *"CTA-PONTE (dono 28/11, BÍBLIA §0e, do vd024 em diante): o CTA nasce do que o vídeo mostrou, entra com a prova ainda na tela (75–90%) e EMENDA no loop; alterna pergunta (comentário) × elogio (inscrição)"*
* **arquivo B → trecho:** `edicao/BIBLIA.md` (§0e, dono 28/11) → *"CTA-PONTE (substitui o 'proibido CTA no fim' de 24/11 a partir do vd024)"*
* **arquivo C → trecho:** `edicao/especificacao.json` → `"cta": "nenhum explícito na maioria (19/35); loop no lugar"`
* **arquivo D → trecho:** `edicao/reclamacoes.md` (#7) → *"sem CTA por padrão; quando houver, elogio contextual (Martim-pescador)"*
* **Qual parece mais recente/vigente:** **28/11/2026** (`CLAUDE.md` e `BIBLIA.md` §0e). O CTA-ponte é obrigatório a partir do vd024 e alterna entre pergunta e elogio.
* **O que fazer:** Atualizar o campo `"cta"` em `edicao/especificacao.json` e a regra #7 de `edicao/reclamacoes.md` para remover "sem CTA por padrão" e fixar o CTA-ponte obrigatório.

---

### 3. VOLUME DA TRILHA SONORA (MIXAGEM EM dB)
* **arquivo A → trecho:** `CLAUDE.md` → *"música −16 na mixagem (audível sob a voz contínua)"*
* **arquivo B → trecho:** `edicao/BIBLIA.md` (§0, dono 24/11) → *"efeitos −10 a −5 dB e música −16 na mixagem, audível sob a voz"*
* **arquivo C → trecho:** `edicao/especificacao.json` → `"musica_fala": -16`
* **arquivo D → trecho:** `edicao/fontes_das_regras.md` → *"música −20 sob a voz (v3)"* e em outro trecho *"trilha −22 a −26 dB"*
* **Qual parece mais recente/vigente:** **24/11/2026** (vd017, mantido em `CLAUDE.md` e `especificacao.json`). O valor correto é **−16 dB na mixagem**.
* **O que fazer:** Apagar os textos antigos de testes superados ("−20 dB" e "−22 a −26 dB") no arquivo `edicao/fontes_das_regras.md`.

---

### 4. EMBUTIMENTO DA MÚSICA (DENTRO DO ARQUIVO vs. APP DO YOUTUBE)
* **arquivo A → trecho:** `CLAUDE.md` → *"Música 'sans.' (Toby Fox) em 7/12 (só pelo app). No arquivo: biblioteca de música de JOGO ANTIGO livre (`assets/musica/jogo_antigo/`)"*
* **arquivo B → trecho:** `edicao/BIBLIA.md` (§4) → *"~~[superado 20/11 e 27/11 → trilha SEMPRE dentro do arquivo, da biblioteca de JOGO ANTIGO livre… música de terceiro ('sans.') só pelo app]~~"*
* **arquivo C → trecho:** `edicao/identidade.md` (§1) → *"Direitos: usar pelo app do YouTube (Adicionar som → 'sans.' Toby Fox…), nunca embutida no arquivo (Content ID)"*
* **Qual parece mais recente/vigente:** **27/11/2026** (`CLAUDE.md` e `BIBLIA.md` §4). O render exportado leva SEMPRE a trilha 8-bit livre embutida. Músicas com direitos ("sans.") só entram pelo app se o dono pedir.
* **O que fazer:** Ajustar `edicao/identidade.md` para esclarecer que a proibição de embutir aplica-se apenas a músicas protegidas por direitos autorais (como "sans."), enquanto a trilha oficial 8-bit do canal vai sempre dentro do arquivo.

---

### 5. VOLUME DO DING DE ABERTURA
* **arquivo A → trecho:** `CLAUDE.md` → *"abertura no nível da voz (identidade)"*
* **arquivo B → trecho:** `edicao/BIBLIA.md` (§2) → *"ding tem que ser OUVIDO (nível da voz, fora do abaixamento)"*
* **arquivo C → trecho:** `edicao/especificacao.json` → `"ding": -8` (na chave `mix_db` onde `"voz": 0`)
* **Qual parece mais recente/vigente:** **24/11/2026** (`CLAUDE.md` e `BIBLIA.md` §2). O DING de abertura deve ser emitido no **nível da voz (0 dB)**.
* **O que fazer:** Corrigir a chave `"ding": -8` para `"ding": 0` no arquivo `edicao/especificacao.json`.

---

### 6. DURAÇÃO DE CENA E EXCEÇÃO DE AÇÃO CONTINUA
* **arquivo A → trecho:** `CLAUDE.md` → *"corte a cada 2–3 s"*
* **arquivo B → trecho:** `edicao/BIBLIA.md` (§0) → *"corte ≤ 3 s"*
* **arquivo C → trecho:** `edicao/especificacao.json` (`_max_cena_28_11`) → *"cena comum até 3,0 s, ação que precisa terminar até 4,5 s ('acao_continua'), média do vídeo 1,5–2,5 s"*
* **arquivo D → trecho:** `edicao/retencao_storyboard.md` (§0c, dono 28/11) → *"AÇÃO que precisa terminar na tela… o tempo da ação, até 4,5 s ('acao_continua')… A MÉDIA do vídeo fica em 1,5–2,5 s"*
* **Qual parece mais recente/vigente:** **28/11/2026** (`retencao_storyboard.md` e `especificacao.json`). Corte padrão até 3,0 s, permitindo até 4,5 s se rotulado com `"acao_continua"`.
* **O que fazer:** Adicionar explicitamente a exceção de 4,5 s para `acao_continua` no resumo do `CLAUDE.md` e na `BIBLIA.md` §0.

---

### 7. LIMITAÇÃO E CONTAGEM DE EFEITOS SONOROS (SFX)
* **arquivo A → trecho:** `CLAUDE.md` → *"Máx. 1 efeito de AÇÃO a cada 3 s; whoosh (−14) em TODA troca"*
* **arquivo B → trecho:** `biblioteca_sfx/LEIA.md` → *"máx. 1 efeito de AÇÃO a cada 3 s (whoosh, ambiência e foley não contam)"*
* **arquivo C → trecho:** `edicao/fontes_das_regras.md` → *"Máx. 1 efeito a cada 3 s | 3 s"*
* **Qual parece mais recente/vigente:** **27/11/2026** (`CLAUDE.md` e `biblioteca_sfx/LEIA.md`). A restrição de 3 s aplica-se **apenas a efeitos de ação/impacto**, ignorando ambiência, foley e whooshes.
* **O que fazer:** Especificar em `edicao/fontes_das_regras.md` que a trava de 3 s se refere a "efeito de AÇÃO" para evitar ambiguidade.

---

*(Nota de integridade: Todas as citações acima foram extraídas diretamente dos arquivos fornecidos. Nenhuma regra ou número foi inventado).*

## Auditoria 2
Aqui está a **Faxina das Regras** do canal @viitushorts. Identifiquei as contradições e duplicações, priorizando o que mais impacta a produção do vídeo.

### 1. DURAÇÃO DO VÍDEO (Impacto: Altíssimo - Roteiro e Ritmo)
*   **Arquivo A:** `BIBLIA.md` (§0) → "alvo 35–45 s" (24/11).
*   **Arquivo B:** `CLAUDE.md` (Padrão-ouro) e `BIBLIA.md` (§0e) → "alvo ~20 s, MÁXIMO 25 s" (28/11).
*   **Vigente:** **28/11** (O dono reduziu o teto após analisar que vídeos curtos de <16s performaram melhor).
*   **O que fazer:** Ignorar qualquer menção a vídeos de 30s ou 45s. Travar o roteiro em **20–25 segundos** (aprox. 55–75 palavras).

### 2. CTA - CHAMADA PARA AÇÃO (Impacto: Altíssimo - Retenção e Loop)
*   **Arquivo A:** `BIBLIA.md` (§0) → "O CTA de inscrição/like no fim sai... PROIBIDO CTA no fim" (24/11).
*   **Arquivo B:** `CLAUDE.md` (Final) e `BIBLIA.md` (§0e) → "CTA-PONTE... entra com a prova ainda na tela (75–90%) e EMENDA no loop" (28/11).
*   **Vigente:** **28/11** (O dono sentiu o vídeo "interrompido" e criou o CTA-Ponte).
*   **O que fazer:** Nunca terminar o vídeo com CTA. O CTA deve ser uma frase curta (pergunta ou elogio) dita **antes** da frase final de loop, enquanto a imagem de prova ainda passa.

### 3. MIXAGEM DE SOM - VOLUME DA MÚSICA (Impacto: Alto - Imersão e Clareza)
*   **Arquivo A:** `fontes_das_regras.md` (v3) → "música −20 sob a voz" (24/11).
*   **Arquivo B:** `CLAUDE.md` (Som) e `especificacao.json` (`mix_db`) → "música −16 na mixagem" (24/11, ajuste 'd').
*   **Vigente:** **24/11 (ajuste 'd')**. O dono reclamou que em -20dB a música era inaudível no celular.
*   **O que fazer:** Fixar a música em **-16dB** em relação à voz. Se a narração for contínua, usar abaixamento (ducking) de **2.5** (conforme `especificacao.json`).

### 4. DURAÇÃO DAS CENAS E CORTES (Impacto: Médio - Dinâmica Visual)
*   **Arquivo A:** `CLAUDE.md` (Visual) → "corte a cada 2–3 s".
*   **Arquivo B:** `especificacao.json` (`visual`) e `retencao_storyboard.md` (§0c) → "média 1,5–2,5 s... ação que precisa terminar até 4,5 s".
*   **Vigente:** **28/11**. O dono percebeu que cortes fixos em 2s quebravam a compreensão de ações complexas.
*   **O que fazer:** Manter a média do vídeo rápida (perto de 2s), mas permitir cenas de até **4,5s** se houver uma "ação contínua" (ex: uma peça encaixando).

### 5. ESTILO E QUALIDADE DO 3D (Impacto: Médio - Identidade Visual)
*   **Arquivo A:** `reclamacoes.md` (#3) → "3D básico... avião de ré" (18/11).
*   **Arquivo B:** `CLAUDE.md` (3D) e `BIBLIA.md` (§0f) → "Personagem do canal caricato low poly... modelo real... céu HDRI... Trava R19" (29/11).
*   **Vigente:** **29/11**. O padrão agora é o "vd018 Stuka".
*   **O que fazer:** Proibido usar bonecos de "cápsula" ou cenários de "caixas". Usar sempre o **Personagem do Canal** (cabelo cacheado, moletom preto, lua no peito) e modelos reais do Sketchfab.

### 6. FONTE DA MÚSICA (Impacto: Médio - Direitos Autorais)
*   **Arquivo A:** `identidade.md` (§1) → "Música 'sans.' (Toby Fox) em 7/12... usar pelo app do YouTube".
*   **Arquivo B:** `CLAUDE.md` (Som) e `assets/musica/jogo_antigo/LEIA.md` → "biblioteca de música de JOGO ANTIGO livre... trilha no arquivo sempre" (27/11).
*   **Vigente:** **27/11**.
*   **O que fazer:** Para músicas famosas (Undertale/sans), o arquivo vai sem som e o dono põe no app. Para os vídeos padrão, usar a biblioteca **8-bit/16-bit licenciada** (Kevin MacLeod/CC0) embutida no arquivo em -16dB.

### 7. VOZ DO NARRADOR (Impacto: Baixo - Consistência)
*   **Arquivo A:** `CLAUDE.md` (Voz) → "Voz: OTTO na ElevenLabs" (28/11).
*   **Arquivo B:** `identidade.md` (Voz atual) → "O clone 'Minha voz' saiu por eco... volta ao Otto" (28/11).
*   **Vigente:** **28/11**.
*   **O que fazer:** Usar apenas o **OTTO**. O clone da voz do dono está descartado por falta de qualidade técnica.

---
**Próximo comando sugerido:** `/conselho` (para validar o próximo tema com base nestas regras limpas).