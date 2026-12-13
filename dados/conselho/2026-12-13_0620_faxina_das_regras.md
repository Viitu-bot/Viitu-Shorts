# Faxina das regras — 13/12/2026 06:20

[respondido por gemini-3-flash-preview, reserva]
Aqui está a consolidação das auditorias do conselho para o canal @viitushorts, eliminando redundâncias e priorizando as definições mais recentes.

### 1. Duração e Volume de Palavras
*   **Contradição:** Alvo de 12–18s (`edicao/BIBLIA.md` §0c) vs. Alvo de 20–25s (`edicao/BIBLIA.md` §0e).
*   **Recomendação:** Fixar em **20–25 segundos** com **55–75 palavras**. O tempo maior é necessário para acomodar o novo modelo de CTA.
*   **Decisão do dono:** NÃO (Já definido em 28/11).

### 2. Modelo de CTA (Chamada para Ação)
*   **Contradição:** Proibido CTA no fim (`edicao/BIBLIA.md` §0) vs. Uso de CTA-Ponte (`edicao/BIBLIA.md` §0e).
*   **Recomendação:** Aplicar o **CTA-Ponte entre 75% e 90%** da duração do vídeo (pergunta ou elogio), garantindo que a prova visual ainda esteja na tela. Proibido encerrar com "se inscreva".
*   **Decisão do dono:** NÃO (Já definido em 28/11).

### 3. Ritmo de Corte e Cenas Longas
*   **Contradição:** Corte obrigatório a cada 3s (`CLAUDE.md`) vs. Permissão de 4,5s para ações contínuas (`edicao/retencao_storyboard.md` §0c).
*   **Recomendação:** Manter cortes em **3s**, mas permitir até **4,5s** exclusivamente quando houver a marcação `acao_continua` no roteiro.
*   **Decisão do dono:** NÃO (Já definido em 28/11).

### 4. Frequência de Efeitos Sonoros (Whoosh)
*   **Contradição:** Limite de 1 efeito a cada 3s (`edicao/BIBLIA.md` §0) vs. Whoosh em toda troca de cena (`edicao/especificacao.json`).
*   **Recomendação:** Usar **Whoosh em TODA troca de cena**. O limite de "1 a cada 3s" aplica-se apenas a sons de impacto, foley ou ação.
*   **Decisão do dono:** NÃO (Já definido em 27/11).

### 5. Mixagem de Áudio (Volumes)
*   **Contradição:** Múltiplos valores de dB em testes antigos (`edicao/fontes_das_regras.md`) vs. Valores fixos (`edicao/especificacao.json`).
*   **Recomendação:** Adotar o `especificacao.json` como única fonte: **Música em -16dB** sob a voz e **Efeitos entre -10dB e -5dB**.
*   **Decisão do dono:** NÃO (Consolidado após testes em 24/11).

### 6. Estética do Loop Visual
*   **Contradição:** Loop com o mesmo quadro exato do início (`edicao/reclamacoes.md` - Estrutura) vs. Evitar repetição visual cansativa (`edicao/reclamacoes.md` #41).
*   **Recomendação:** O loop deve ser **narrativo** (frase final emenda no gancho). A imagem final não deve ser idêntica à primeira por muito tempo; priorize a fluidez visual.
*   **Decisão do dono:** NÃO (Baseado na reclamação #41 de 13/12).

### 7. Origem da Música de Fundo
*   **Contradição:** Adicionar música pelo App do YouTube (`edicao/BIBLIA.md` §4) vs. Música embutida no arquivo (`assets/musica/jogo_antigo/LEIA.md`).
*   **Recomendação:** O vídeo deve ser exportado **COM a música** (estilo 8-bit/16-bit da biblioteca interna). Uso do App do YouTube é apenas exceção rara.
*   **Decisão do dono:** NÃO (Definido em 27/11).

### 8. Identidade da Voz
*   **Contradição:** Uso de clone da voz do dono (`identidade.md` §0) vs. Voz Otto (`CLAUDE.md`).
*   **Recomendação:** Usar exclusivamente a voz **OTTO (ElevenLabs)** com velocidade ≥ 3,0 pal/s.
*   **Decisão do dono:** NÃO (Clone descartado por erro técnico em 28/11).

### 9. Estilo do Personagem 3D
*   **Contradição:** Uso de bonecos genéricos/cápsula (`edicao/reclamacoes.md` #35) vs. Personagem oficial (`edicao/BIBLIA.md` §0f).
*   **Recomendação:** Proibido bonecos de cápsula. Usar o **personagem oficial** (cabelo cacheado, barba, roupa preta, lua no peito).
*   **Decisão do dono:** NÃO (Definido em 29/11).

---
**Nota do Conselho:** Para manter a organização, o arquivo `edicao/BIBLIA.md` deve ser limpo de menções a "12-18s" e "proibido CTA" para não confundir a IA (SEM BASE NO CANAL - recomendação de boas práticas de gestão de prompt).

---
## Auditoria 1
[respondido por gemini-3.5-flash, reserva]
Aqui está a **Faxina das Regras**, organizada da contradição que mais afeta a produção do vídeo (roteiro e montagem) para a que menos afeta (detalhes técnicos de áudio).

---

### 1. DURAÇÃO DO VÍDEO E QUANTIDADE DE PALAVRAS
* **ASSUNTO:** Tempo total do vídeo e contagem de palavras do roteiro.
* **arquivo A → trecho:** `edicao/BIBLIA.md` (§0c — 26/11): `"Duração ágil: alvo 12–18 s. O teto de 30 s (0b) só quando o tema realmente exige..."`
* **arquivo B → trecho:** `CLAUDE.md` e `edicao/BIBLIA.md` (§0e — 28/11): `"DURAÇÃO (dono 28/11): alvo ~20 s, máximo 25 s (substitui o 12–18 s/teto 30 s do §0c), ~55–75 palavras a ≥ 3,0 pal/s."`
* **qual parece mais recente/vigente:** **28/11** (`BIBLIA.md` §0e e `CLAUDE.md`).
* **o que fazer:** Atualizar o texto de `edicao/BIBLIA.md` §0c e `edicao/fontes_das_regras.md` limpando a menção de "12–18 s" para evitar que o Claude gere roteiros curtos demais de 12 segundos. A regra cravada é **20 a 25 segundos (55–75 palavras)**.

---

### 2. REPETIÇÃO DA CENA INICIAL NO FINAL (LOOP VISUAL)
* **ASSUNTO:** Usar obrigatoriamente a mesma imagem do gancho na cena final do vídeo.
* **arquivo A → trecho:** `edicao/reclamacoes.md` (Estrutura de montagem padrão): `"LOOP = mesmo quadro do gancho"`
* **arquivo B → trecho:** `edicao/reclamacoes.md` (#41 — 13/12): `"Último clipe longo + começo com a MESMA cena = tempo demais na mesma imagem; e a cena era fraca para gancho. (Contradiz a 'Estrutura de montagem padrão' deste arquivo: 'LOOP = mesmo quadro do gancho'.)"`
* **qual parece mais recente/vigente:** **13/12** (`reclamacoes.md` #41).
* **o que fazer:** Apagar/corrigir a instrução "LOOP = mesmo quadro do gancho" na "Estrutura de montagem padrão" de `edicao/reclamacoes.md`. O loop deve ser **narrativo** (a frase final emenda no gancho), mas a imagem não precisa repetir a 1ª cena se isso deixar o visual cansativo.

---

### 3. PRESENÇA E POSIÇÃO DO CTA (Chamada para Ação)
* **ASSUNTO:** Se o vídeo tem ou não CTA e onde ele entra.
* **arquivo A → trecho:** `edicao/BIBLIA.md` (§0 — 24/11) e §1: `"O CTA de inscrição/like no fim sai... PROIBIDO CTA no fim; loop no lugar"`. Também em `edicao/especificacao.json`: `"cta": "nenhum explícito na maioria (19/35); loop no lugar"`.
* **arquivo B → trecho:** `CLAUDE.md` e `edicao/BIBLIA.md` (§0e — 28/11): `"CTA-PONTE (substitui o 'proibido CTA no fim' de 24/11 a partir do vd024): ... entra ENQUANTO a prova ainda está na tela (75–90% do vídeo) e EMENDA no gancho"`.
* **qual parece mais recente/vigente:** **28/11** (`BIBLIA.md` §0e e `CLAUDE.md`).
* **o que fazer:** Atualizar a tabela da BÍBLIA §1 e o `especificacao.json`. Fica liberado o **CTA-Ponte entre 75% e 90% do vídeo** (alternando Pergunta × Elogio), proibindo apenas CTA no último segundo (despedida/moral).

---

### 4. DURAÇÃO MÁXIMA DE UMA CENA (Cenas de Ação Contínua)
* **ASSUNTO:** Tempo limite que uma mesma cena pode ficar na tela.
* **arquivo A → trecho:** `CLAUDE.md` e `edicao/BIBLIA.md` (§0 — 24/11): `"corte a cada 2–3 s"` / `"corte ≤ 3 s"`.
* **arquivo B → trecho:** `edicao/especificacao.json` (`_max_cena_28_11`) e `edicao/retencao_storyboard.md` (§0c — 28/11): `"o tempo da cena segue a AÇÃO — cena comum até 3,0 s, ação que precisa terminar até 4,5 s ('acao_continua')..."`
* **qual parece mais recente/vigente:** **28/11** (`especificacao.json` e `retencao_storyboard.md`).
* **o que fazer:** Uniformizar em `CLAUDE.md` e `edicao/BIBLIA.md` que a regra geral é **corte ≤ 3 s**, porém com exceção formal para **até 4,5 s** quando a cena tiver a marcação `"acao_continua"`.

---

### 5. FREQUÊNCIA DO EFEITO WHOOSH (Troca de Cena)
* **ASSUNTO:** Regra de aplicação do efeito de transição (Whoosh) em relação à regra de 1 efeito a cada 3s.
* **arquivo A → trecho:** `edicao/BIBLIA.md` (§0 — 24/11) e `biblioteca_sfx/LEIA.md`: `"máx. 1 efeito de AÇÃO a cada 3 s..."`
* **arquivo B → trecho:** `CLAUDE.md` e `edicao/especificacao.json` (`_whoosh_27_11` — 27/11): `"whoosh em TODA troca, alternando suave/rápido/grave... só pula se um efeito cair a menos de 0,3 s do corte."`
* **qual parece mais recente/vigente:** **27/11** (`especificacao.json` e `CLAUDE.md`).
* **o que fazer:** Esclarecer o texto em `biblioteca_sfx/LEIA.md` e `edicao/BIBLIA.md`: o limite de "1 efeito a cada 3 s" aplica-se **apenas a efeitos de AÇÃO/impacto**. Transições (Whoosh) entram em **toda troca de cena**, exceto se houver outro efeito a menos de 0,3 s.

---

### 6. MIXAGEM DE ÁUDIO E VOLUMES EM dB (Música e Efeitos)
* **ASSUNTO:** Valores exatos de volume para mixagem da música e dos efeitos sob a voz.
* **arquivo A → trecho:** `edicao/fontes_das_regras.md`: Cita múltiplos testes passados no mesmo arquivo (`"música −20 sob a voz"`, `"SFX −12 a −18"`, `"efeitos −8 a −3"`).
* **arquivo B → trecho:** `CLAUDE.md`, `edicao/BIBLIA.md` (§0 — 24/11) e `edicao/especificacao.json`: `"música −16 na mixagem (audível sob a voz contínua) · efeitos −10 a −5 dB"`.
* **qual parece mais recente/vigente:** **24/11** (`edicao/especificacao.json` no bloco `mix_db`).
* **o que fazer:** Declarar o arquivo `edicao/especificacao.json` como a **única fonte da verdade** para números de dB da mixagem. Adicionar um aviso em `edicao/fontes_das_regras.md` esclarecendo que os valores antigos da tabela de testes foram superados pelo `especificacao.json`.

---

### 7. ORIGEM DA TRILHA SONORA (Arquivo do Vídeo vs App do YouTube)
* **ASSUNTO:** Se o arquivo de vídeo final deve ser exportado com ou sem música de fundo.
* **arquivo A → trecho:** `edicao/BIBLIA.md` (§4 — texto antigo mantido): `"Música conhecida do nicho (com direitos) = adicionada pelo dono no app do YouTube; nesse caso o arquivo vai sem trilha..."`
* **arquivo B → trecho:** `CLAUDE.md`, `edicao/BIBLIA.md` (§4 — nota de 20/11 e 27/11) e `edicao/reclamacoes.md` (#18): `"A música SEMPRE vai dentro do arquivo (trilha própria licenciada...)"` / `"trilha SEMPRE dentro do arquivo, da biblioteca de JOGO ANTIGO livre..."`.
* **qual parece mais recente/vigente:** **27/11** (`assets/musica/jogo_antigo/LEIA.md` e `CLAUDE.md`).
* **o que fazer:** Limpar a frase antiga do §4 da `edicao/BIBLIA.md`. Ficou decidido que todo vídeo sai renderizado **COM a música 8-bit/16-bit da biblioteca interna**. Músicas de terceiros pelo app do YouTube (como "sans.") são apenas exceções opcionais indicadas pelo dono.

## Auditoria 2
Aqui está a faxina das regras do canal, organizada da maior para a menor prioridade de impacto no vídeo:

### 1. DURAÇÃO DO VÍDEO
*   **Arquivo A:** `BIBLIA.md` (§0c, 26/11) → "Duração ágil: alvo 12–18 s."
*   **Arquivo B:** `BIBLIA.md` (§0e, 28/11) → "DURAÇÃO (dono 28/11): alvo ~20 s, máximo 25 s."
*   **Vigente:** **28/11 (Arquivo B)**. O dono subiu o tempo para acomodar o CTA-ponte.
*   **O que fazer:** Ignorar os alvos de 12–18 s e 30 s. Mirar em **20–25 segundos**.

### 2. USO DO CTA (Call to Action)
*   **Arquivo A:** `BIBLIA.md` (§0, 24/11) → "O CTA de inscrição/like no fim sai... proibido resumo/moral."
*   **Arquivo B:** `BIBLIA.md` (§0e, 28/11) → "CTA-PONTE (substitui o 'proibido CTA'...): o CTA nasce do que o vídeo mostrou... entra com a prova ainda na tela (75–90%) e EMENDA no loop."
*   **Vigente:** **28/11 (Arquivo B)**. O dono sentiu o vídeo "interrompido" sem o CTA.
*   **O que fazer:** Usar o **CTA-PONTE** entre 75% e 90% do vídeo, alternando entre pergunta e elogio (modelo martim-pescador).

### 3. RITMO DE CORTE E DURAÇÃO DA CENA
*   **Arquivo A:** `especificacao.json` ("visual") → "max_cena: 3.0".
*   **Arquivo B:** `retencao_storyboard.md` (§0c, 28/11) → "AÇÃO que precisa terminar na tela... até 4,5 s ('acao_continua')."
*   **Vigente:** **28/11 (Arquivo B)**. O dono percebeu que cortes fixos em 2s quebravam a compreensão da ação.
*   **O que fazer:** Manter média de 1,5–2,5s, mas permitir cenas de até **4,5s** se a ação for contínua e satisfatória.

### 4. FREQUÊNCIA DE EFEITOS SONOROS (WHOOSH)
*   **Arquivo A:** `BIBLIA.md` (§0, 24/11) → "máx. 1 efeito de AÇÃO a cada 3 s + whoosh suave em toda troca."
*   **Arquivo B:** `reclamacoes.md` (#28, 24/11) → "regra '1 efeito a cada 3 s' cortava quase todos os whooshes... whoosh suave em toda troca."
*   **Vigente:** **24/11 (Arquivo B)**. O whoosh não conta no limite de "efeitos de ação".
*   **O que fazer:** Colocar **whoosh em TODA troca de cena**. O limite de 1 efeito a cada 3s vale apenas para impactos, foley e sons de "ação".

### 5. VOLUME DA MÚSICA
*   **Arquivo A:** `BIBLIA.md` (§4) → "−10 a −12 dB sob a voz".
*   **Arquivo B:** `especificacao.json` ("mix_db") → "musica_fala: -16".
*   **Vigente:** **24/11 (Arquivo B)**. O dono ajustou após testes A/B/C (BÍBLIA §0).
*   **O que fazer:** Fixar música em **-16 dB** durante a fala.

### 6. IMAGEM DO LOOP FINAL
*   **Arquivo A:** `reclamacoes.md` (Estrutura de montagem padrão) → "LOOP = mesmo quadro do gancho".
*   **Arquivo B:** `reclamacoes.md` (#41, 13/12) → "último clipe longo + começo com a MESMA cena = tempo demais na mesma imagem".
*   **Vigente:** **13/12 (Arquivo B)**. É a reclamação mais recente sobre a estética do loop.
*   **O que fazer:** O loop deve ser narrativo (a frase emenda), mas o **último quadro não deve ser idêntico ao primeiro** por muito tempo para não cansar o olho.

### 7. VOZ DO NARRADOR
*   **Arquivo A:** `CLAUDE.md` (DNA) → "Voz: OTTO na ElevenLabs".
*   **Arquivo B:** `identidade.md` (§0) → "O clone 'Minha voz' tinha eco... Voz atual: Otto".
*   **Vigente:** **28/11 (Otto)**. O clone do dono foi descartado por baixa qualidade técnica.
*   **O que fazer:** Usar sempre o **OTTO** com ritmo de ≥ 3,0 palavras/s.

### 8. ESTILO DO PERSONAGEM 3D
*   **Arquivo A:** `BIBLIA.md` (§0f, 29/11) → "Gente = PERSONAGEM DO CANAL... caricato low poly de cabeção".
*   **Arquivo B:** `reclamacoes.md` (#35, 29/11) → "reprovou o 3D do vd024 (boneco de cápsulas)".
*   **Vigente:** **29/11 (Arquivo A)**.
*   **O que fazer:** Proibido usar bonecos de cápsula ou primitivos. Usar o **personagem oficial** (cabelo cacheado, barba, roupa preta, lua no peito).

---
**PRÓXIMO COMANDO:** `/tema` (para iniciar um novo projeto com as regras limpas).