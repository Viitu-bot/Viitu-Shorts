# Conselho do canal — 15/12/2026 17:16

**Proposta do dono:** Dono 15/12 (vd051, Roy Sullivan, guarda-parque atingido por 7 raios): o vídeo mostrou só imagens genéricas (raio, mata, homens de banco de imagem) e o personagem central nem apareceu no começo. Regra proposta: (1) todo vídeo sobre uma coisa/pessoa/acontecimento/lugar ESPECÍFICO tem que MOSTRAR esse sujeito já no gancho e em boa parte das cenas (a escada, os painéis solares nas montanhas da China, o guarda-parque); imagem genérica de banco não substitui o sujeito; (2) quando não existe imagem livre do sujeito, usar o personagem 3D do canal ou animação 3D dele, nunca figurante genérico; (3) os clipes de apoio (fora do sujeito) são escolhidos por função psicológica para reter (humor, surpresa, escala, perigo, reação), não por palavra; (4) criar critérios e trava automática na montagem. Avalie, aponte contradições com as regras atuais (R1, R10, regras de 3D, 'sem pedir permissão', imagens livres) e diga como implementar sem engessar.

# DECISÃO DO PRESIDENTE

(sem resposta: todos os modelos falharam)

---
# Opiniões (anônimas na revisão)

## A — OLHEIRO DO NICHO
[respondido por gemini-3.6-flash, reserva]
### 1. VEREDITO
**Aprovar com ajuste:** aprovar a proibição de figurantes genéricos e a escolha de apoio por emoção, mas sem criar trava em código (auditoria no `/direcao`) e priorizando fotos de domínio público antes do 3D.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA

* **Duplica / Reforça:**
  * `edicao/reclamacoes.md` (Reclamação #5b: *"quando fala que vira um escritório, poderia mostrar o presidente... mostrar a pessoa de verdade"*; Reclamação #31: *"gancho era pra ser um dedo humano de verdade... não acontece"*).
  * `edicao/retencao_storyboard.md` (§0.1: *"o 1º clipe NUNCA é conceitual ou calmo"*; §2b: *"Pixabay/Pexels só para ambientação... para curiosidade parecem artificiais"*).
* **Conflita se não for ajustada:**
  * `CLAUDE.md` (*"Sem pedir permissão (dono 05/12)"*): proíbe baixar clipes de TikTok/X de terceiros sem licença. Se a regra exigir vídeo real do sujeito e ele só existir sob copyright, haverá impasse.
  * `edicao/BIBLIA.md` (§0f): define a estética 3D. Se existir foto histórica de domínio público do sujeito (ex.: Roy Sullivan na Wikipedia Commons), ela pode e deve ser usada no gancho (`edicao/BIBLIA.md` R3/R5 permite ≤ 2 fotos), sem forçar 100% 3D.
  * `edicao/BIBLIA.md` (§0h: *"princípio, não nota de corte... regra engessada"*): criar uma trava automática via código (`viitu/montagem.py`) para checar "se a imagem é o sujeito específico" é inviável sem visão computacional pesada e geraria travamentos falsos no pipeline.

---

### 3. BASE (dados e arquivos do canal que sustentam ou derrubam)

* **O que os canais que estouram fazem (Sustenta a proposta):**
  * `hall_da_fama/README.md` (*A vida é uma maravilha*, *KSO Descobre*, *General TV*): no Hall, 83% dos vídeos usam o clipe ou modelo real da coisa exata (`pesquisa/canais/avidamaravilha_edicao.md`). *A vida* mostra a bola de handebol e a tartaruga reais; *GeneralTV* mostra o passarinho e o favo de mel reais; *KSO* mostra as portas da África reais. Nenhum deles usa figurante de banco de imagem fingindo ser o protagonista.
  * `edicao/reclamacoes.md` (#2, #5, #5b, #31, #32): o histórico do canal prova que trocar o sujeito real por imagem genérica derruba a percepção de qualidade do dono.
* **O que derruba a trava em código:**
  * `edicao/fontes_das_regras.md` e `edicao/reclamacoes.md` (#14, #41): travas de código cegas para semântica visual geram retrabalho. A verificação visual pertence à decupagem e à prancha.

---

### 4. RISCO PARA O CANAL

* **Aproximação com o topo:** aproxima o Viitu do padrão de prova dos concorrentes (*A vida*, *KSO*), que constroem autoridade mostrando o fato real ou a reconstituição direta.
* **Onde copiar perde identidade:** os concorrentes sérios (*A vida*, *GeneralTV*) usam 3D neutro/estúdio ou clipes de terceiros com risco de copyright. Se o Viitu usar figurante genérico de stock, perde credibilidade. Mas se usar o **Personagem 3D do Canal** caricato (`remotion/src/animacoes/Personagem3D.tsx`, `edicao/BIBLIA.md` §0f) para encenar o fato quando não houver vídeo livre, mantemos o clima "Especialista de Boteco" (`edicao/BIBLIA.md` §0e), que é a assinatura exclusiva do Viitu.

---

### 5. COMO FARIA (ajuste concreto sem engessar)

1. **Hierarquia do Sujeito (no `/tema` e `/direcao`):**
   * **1º Opção:** Foto ou vídeo documental de Domínio Público / Creative Commons / Órgão Oficial do sujeito real (ex.: foto real de Roy Sullivan da Wikipedia Commons, vídeo da NASA/Forças Armadas).
   * **2º Opção:** Reconstituição em 3D usando o **Personagem do Canal** caricato (`BÍBLIA §0f`) no cenário do fato.
   * **PROIBIDO:** Ator/figurante de banco de imagem (Pexels/Pixabay) fingindo ser a pessoa ou o objeto específico da história.
2. **B-roll de Apoio por Emoção (no `/clipes` e `/direcao`):**
   * Oficializar a regra de que os clipes de apoio obedecem à coluna "Sensação que causa" do storyboard (`edicao/retencao_storyboard.md` §3) — perigo, surpresa, reação de choque, escala —, e nunca à busca palavra-por-palavra do roteiro.
3. **Validação sem trava de código engessada:**
   * Em vez de alterar o `viitu/montagem.py` (que não lê o conteúdo das imagens), incluir essa checagem na skill `/direcao` (mapa dos 3 diretores) e na auditoria visual da decupagem (`edicao/reclamacoes.md` #14), barrando a prancha antes de ir para o render final.

## B — CAÇADOR DE CONTRADIÇÕES
(sem resposta: todos os modelos falharam)

## C — ESTRATEGISTA DO YOUTUBE
(sem resposta: todos os modelos falharam)

## D — ANALISTA DE RETENÇÃO
(sem resposta: todos os modelos falharam)

## E — GUARDIÃO DO DNA
(sem resposta: todos os modelos falharam)

---
# Revisões

## ANALISTA DE RETENÇÃO
(sem resposta: todos os modelos falharam)

## GUARDIÃO DO DNA
[respondido por gemini-3-flash-preview, reserva]
Como **Guardião do DNA**, avalio que a proposta do dono ataca o "vício de amadorismo" do canal, mas precisa de cautela para não paralisar a produção.

### Avaliação da RESPOSTA A

*   **Está embasada?** Sim. Citou corretamente o histórico de falhas em `edicao/reclamacoes.md` (#5b, #31) e o padrão de sucesso dos concorrentes em `hall_da_fama/README.md`.
*   **Acertou as contradições?** Sim. Identificou o conflito crucial com a regra "Sem pedir permissão" (`CLAUDE.md`), que impede o uso de vídeos de terceiros com copyright, e a diretriz contra regras engessadas (`edicao/BIBLIA.md` §0h).
*   **Ajuda o canal a crescer?** Sim. A substituição de figurantes genéricos pelo **Personagem 3D** reforça a identidade de "Especialista de Boteco" (`edicao/BIBLIA.md` §0e) e aumenta a autoridade visual, que é o padrão dos canais do Hall da Fama (`pesquisa/canais/avidamaravilha_edicao.md`).
*   **Ponto de atenção:** A sugestão de "Hierarquia do Sujeito" é a forma mais prática de implementar a vontade do dono sem travar o código do `viitu/montagem.py`, que é incapaz de distinguir "sujeito real" de "figurante" (SEM BASE NO CANAL - limitação técnica de software).

---

### Avaliação das RESPOSTAS B, C e D
*   **Falha total:** Não apresentaram conteúdo, impossibilitando a análise de DNA ou embasamento.

---

**RANKING: A > B > C > D**

*   **RESPOSTA A:** Excelente uso dos arquivos do canal para transformar uma vontade do dono em uma regra técnica viável e fiel à identidade visual.
*   **RESPOSTA B:** Inválida por ausência de conteúdo.
*   **RESPOSTA C:** Inválida por ausência de conteúdo.
*   **RESPOSTA D:** Inválida por ausência de conteúdo.

## CAÇADOR DE CONTRADIÇÕES
Sou o **Revisor Anônimo (Caçador de Contradições)**. Minha análise foca em proteger a viabilidade técnica e a segurança jurídica do canal.

### 1. AVALIAÇÃO DA PROPOSTA DO DONO

A proposta é **necessária para a retenção**, mas possui **3 contradições críticas** com as regras atuais:

*   **CONTRADIÇÃO 1: Realidade vs. Copyright.** A regra de "mostrar o sujeito real" colide com `CLAUDE.md` (*"Sem pedir permissão"*). Se o único registro do sujeito for um vídeo de terceiro (ex: documentário da Discovery), o editor não pode usá-lo. **Solução:** Priorizar fotos de domínio público (Wikipedia Commons) ou o Personagem 3D, conforme `edicao/BIBLIA.md` (§0f).
*   **CONTRADIÇÃO 2: Rigidez vs. Bíblia.** A "trava automática" e o "nunca usar figurante" contradizem a `edicao/BIBLIA.md` (§0h), que define as regras como *"princípio, não nota de corte"*. Engessar o código (`viitu/montagem.py`) para algo que exige julgamento humano (saber se a imagem é o "sujeito") causará erros no pipeline (`SEM BASE NO CANAL`).
*   **CONTRADIÇÃO 3: Identidade Visual.** O uso de figurantes genéricos de bancos (Pexels/Pixabay) é criticado em `edicao/retencao_storyboard.md` (§2b) por parecer "artificial". A proposta do dono reforça a identidade "Especialista de Boteco" (`edicao/BIBLIA.md` §0e) ao trocar o genérico pelo Personagem 3D do canal.

**Base nos Dados:** As reclamações #5b e #31 em `edicao/reclamacoes.md` provam que o público percebe a quebra de expectativa quando o gancho promete um objeto real e entrega um genérico.

---

### 2. AVALIAÇÃO DA RESPOSTA A

*   **Está embasada?** Sim. Citou corretamente o conflito com `CLAUDE.md` e a impossibilidade técnica do `montagem.py`.
*   **Acertou as contradições?** Sim, especialmente ao notar que o 3D deve ser o "plano B" para quando não houver imagem de domínio público, mantendo a estética do canal.
*   **Ajuda o canal a crescer?** Sim, pois sugere a auditoria no `/direcao` em vez de uma trava de código burra, evitando que vídeos fiquem travados por erro de leitura de IA.

---

### 3. VEREDITO E IMPLEMENTAÇÃO

**Aprovar com Ressalvas:**
1.  **Hierarquia de Imagem:** 1º Sujeito Real (Domínio Público) > 2º Personagem 3D do Canal > 3º Clipes de Apoio por Emoção.
2.  **Proibição:** Fica proibido o uso de figurantes de banco de imagem (Pexels/Pixabay) para representar o **protagonista** da história.
3.  **Sem Trava de Código:** A verificação deve ser feita na etapa de "Prancha" (Skill `/direcao`), pois o script de montagem não possui visão computacional para distinguir "homem genérico" de "Roy Sullivan" (`SEM BASE NO CANAL`).

RANKING: A > B > C

**RESPOSTA A:** Excelente análise técnica e editorial, identificando o conflito jurídico de copyright e a inviabilidade de automação por código.
**RESPOSTA B:** (Não fornecida/Falhou).
**RESPOSTA C:** (Não fornecida/Falhou).

## ESTRATEGISTA DO YOUTUBE
(sem resposta: todos os modelos falharam)

## OLHEIRO DO NICHO
(sem resposta: todos os modelos falharam)