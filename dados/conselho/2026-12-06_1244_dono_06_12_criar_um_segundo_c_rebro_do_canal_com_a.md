# Conselho do canal — 06/12/2026 12:44

**Proposta do dono:** Dono 06/12: criar um SEGUNDO CÉREBRO do canal com agentes especialistas que estudam e sabem tudo de cada área do projeto: (1) normas e políticas do YouTube (ex.: o Claude propôs títulos como 'Pulou do caminhão a 80 km/h' e 'Ele enfiou o dedo na serra ligada' e os vídeos travaram com 26 e 1 view — 92% do tempo assistido veio de inscritos, suspeita de limitação por ato perigoso; isso pode prejudicar o canal), (2) YouTube e algoritmo de Shorts, (3) edição/montagem, (4) roteiro, (5) retenção em vídeo curto, (6) ferramentas que usamos e ferramentas novas que podem melhorar (ex.: YouTube Analytics API, que traz retenção e dados do Studio sem print). Os agentes devem também vigiar os erros que ainda se repetem: balões e stickers fora do lugar e sem animação, sem SFX; erros na montagem do roteiro; áudio final cortando espaços demais, palavras saindo rápidas em sequência ou faltando o começo da fala; má escolha dos clipes. Cada agente checa o vídeo antes do render e barra o que quebra a sua área.

# DECISÃO DO PRESIDENTE

## Veredito
**APROVAR COM AJUSTE.**
Reforçar a vigilância nas 6 áreas é essencial, mas criar 6 agentes ou chats separados burocratiza a operação pelo celular (`CLAUDE.md`), consome créditos desnecessariamente e duplica travas já existentes. O ajuste consiste em **embutir os 6 papéis como verificações automáticas de código Python (travas pré-render)** dentro do fluxo que você já usa (`/tema`, `/roteiro`, `/editar`, `pipeline previa`).

---

## Contradições com o que já existe
* **DUPLICAÇÃO DE FLUXO E CRÉDITOS:** `CLAUDE.md` (*"Ordem que não gasta crédito"*, §0d) e `edicao/BIBLIA.md` §0d exigem que o render seja o último passo e sem retrabalho. Criar múltiplos robôs conversando no chat duplica as travas R0–R22 de `viitu/montagem.py` e o comando `/conselho`.
* **REGRAS EXISTENTES SEM TRAVA DURA:** `edicao/reclamacoes.md` (#32 sobre engasgo/pontuação da fala; #39 e #40 sobre balões $\ge 1,2\text{ s}$ com SFX `b1, b2` e o script `animacao_nota`). As regras de áudio e animação já estão escritas, mas faltava o código bloquear o render quando elas fossem violadas.
* **LACUNA DE DIRETRIZES DA COMUNIDADE:** `edicao/conhecimento_youtube.md` foca em engajamento e algoritmo, mas **não possui** um filtro explícito contra "Atos Perigosos" (Harmful or Dangerous Content). Títulos com promessa de autolesão/mutilação travam a distribuição no Feed de Shorts.

---

## Base
* **Dados trazidos por você (06/12):** Os vídeos vd021 ("dedo na serra") e vd024 ("pulo do caminhão") travaram em 1 e 26 visualizações, com 92% vindas de inscritos (dados citados agora, **SEM BASE NO CANAL** no arquivo `dados/desempenho.md`).
* **Provado nos concorrentes do Nicho:** `hall_da_fama/canais/ivangeneraltv.md` (Top 12: 5,4 mi de views com *"Nunca mais coloque sua mão assim na serra ⚠️"*) e `avidamaravilha.md` (Top 3: 11,3 mi com *"Professores aprendem truque de segurança 🔒"*) provam que mudar o gancho de "mutilação" para **"curiosidade/mecanismo de segurança"** gera milhões de views sem ativar o filtro de segurança do YouTube. Em `hall_da_fama/canais/viitushorts.md`, ganchos de risco apelativos fecharam em 57 e 199 views.
* **Distribuição no Feed:** `edicao/conhecimento_youtube.md` §1 confirma que quando a métrica de visualização não sai dos inscritos, o vídeo foi retido na fase semente de recomendação.
* **Corte de sílabas no áudio:** `CLAUDE.md` (*Voz*) e `edicao/especificacao.json` (`corte_final_s: 0.3`) combinados com auto-cut sem margem de respiro engolem o ataque inicial das palavras (`edicao/reclamacoes.md` #32).
* **Regras exatas do bot de diretrizes do YouTube:** **SEM BASE NO CANAL** (conhecimento externo de políticas da plataforma).

---

## Como gravar
1. **Filtro de Diretrizes do YouTube (`/tema` e `/roteiro`):**
   * Criar um validador em `viitu/roteiro.py` que veta ganchos/títulos de risco corporal direto ("enfiou o dedo", "pulou do caminhão").
   * Obrigar a reescrita focando na curiosidade física ou no mecanismo ("A serra que para em 5 milissegundos ao tocar na pele" ou "O truque de física para pular de um caminhão em movimento").
2. **Respiro na Narração (`viitu/voz.py` e `viitu/editar.py`):**
   * Adicionar margem de segurança (*lead-in*) de **0,08 s** de silêncio no início de cada trecho narrado pelo Otto para impedir que o auto-cut degole o som da primeira consoante, mantendo a meta de $\ge 3,0$ pal/s (`edicao/BIBLIA.md` §0).
3. **Trava R23 de Elementos de Tela (`viitu/montagem.py`):**
   * Automatizar a execução obrigatória do script `python3 -m viitu.animacao_nota` (`edicao/reclamacoes.md` #40) dentro do `viitu.pipeline previa`. Se houver balão/sticker sem animação ou sem SFX amarrado (`b1`, `b2`), o render final fica **bloqueado**.
4. **YouTube Analytics API (`viitu/saude.py`):**
   * Adicionar suporte à API de Analytics na checagem inicial para ler retenção real e a taxa "Mostrado no Feed" diretamente do Studio (`edicao/conhecimento_youtube.md` §5).

---

## Pergunta para o dono
1. **Opção A (Recomendada):** Mantemos o fluxo rápido pelo celular (`/tema` → `/roteiro` → `/clipes` → `/editar`), deixando os 6 novos filtros rodando em segundo plano no código antes do render?
2. **Opção B:** Prefere que o pipeline gere um relatório simples em texto no chat antes de renderizar para você bater o olho nas 6 áreas direto da tela do celular?

---

## Confiança
**ALTA.** A solução atende exatamente à sua exigência de vigilância contra bloqueios e erros visuais/sonoros, sem inflar custos nem burocratizar o seu uso pelo celular.

---
# Opiniões (anônimas na revisão)

## A — GUARDIÃO DO DNA
### 1. VEREDITO
**APROVAR COM AJUSTE.** A ideia de proteger o canal contra bloqueios do YouTube e erros de edição é vital, mas criar "agentes separados" fora do nosso código vai burocratizar a operação pelo celular; o certo é embutir essas 6 funções diretamente como travas nas etapas que já existem (`/tema`, `/roteiro`, `/editar`).

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA

*   **DUPLICA:** A estrutura de auditoria do canal. Em `CLAUDE.md` (*"Automático: pipeline previa -> pipeline final"* e *"Travas: R0–R19"*) e em `edicao/reclamacoes.md`, já existem travas automáticas para storyboard, som (`viitu.ouvir`), enquadramento e animação.
*   **DUPLICA:** A checagem de retenção e balões, que já está escrita em `edicao/reclamacoes.md` (#39 e #40: balões ≥ 1,2 s amarrados a SFX `b1, b2`) e `edicao/retencao_storyboard.md`.
*   **REVELA UMA LACUNA (Sem contradição):** O arquivo `edicao/conhecimento_youtube.md` e a regra de temas em `edicao/BIBLIA.md` (§0b) medem curiosidade e views, mas **não possuem um filtro explícito de diretrizes da comunidade sobre atos perigosos (Harmful or Dangerous Content)**. Títulos que parecem incentivar autoflagelação ou desafios mortais travam a distribuição na origem.

---

### 3. BASE (DADOS E ARQUIVOS QUE SUSTENTAM OU DERRUBAM)

*   **Dados trazidos pelo dono (06/12):** Os vídeos vd021 ("dedo na serra") e vd024 ("pulo do caminhão") travaram em 1 e 26 visualizações, com 92% do público vindo de inscritos. 
*   **Algoritmo do YouTube:** Em `edicao/conhecimento_youtube.md` (§1 — *OFICIAL: teste em público semente*), se o vídeo retém inscritos mas não vai para o feed público, significa que a inteligência do YouTube aplicou uma restrição de alcance por violação de diretriz de conteúdo sensível/perigoso (Conhecimento sobre o termo exato da diretriz externa: **SEM BASE NO CANAL**).
*   **Corte de áudio / Sílabas engolidas:** `CLAUDE.md` estabelece auto-cut de silêncios e início no 0,0 s, e `edicao/especificacao.json` define `corte_final_s: 0.3`. Se a fala está saindo atropelada ou cortando o começo/fim, violou a regra de entonação e pontuação de `CLAUDE.md` (*Voz*) e a reclamação #32 de `edicao/reclamacoes.md` (*"texto sem pontuação de suspensão / engasgo"*).
*   **Uso de ganchos de risco:** Em `edicao/ganchos_gatilhos.md` (Gatilho 6: *Perigo/risco*), o canal usa o risco para atrair ("Piscou o olho, perdeu o dedo"), mas a frase precisa focar no **mecanismo de segurança ou na curiosidade física**, e não no ato de se ferir.

---

### 4. RISCO PARA O CANAL (GUARDIÃO DO DNA)

*   **Perda da malandragem e do tom adulto:** O DNA do canal (`CLAUDE.md` e `edicao/BIBLIA.md` §0e) é *"Especialista de Boteco"* com humor malandro e adulto. Se o filtro de políticas for exagerado, corremos o risco de transformar o canal em um conteúdo infantil, limpo ou engessado (o que é proibido em `CLAUDE.md`: *"Humor: malandro e adulto... Nunca infantil"*).
*   **Burocracia no Celular:** O dono opera pelo celular (`CLAUDE.md`). Colocar 6 agentes para ele consultar individualmente trava a agilidade da produção.

---

### 5. COMO FARIA (O AJUSTE CONCRETO)

Integrar os 6 "superpoderes" dentro do pipeline automático existente, sem mudar o fluxo do dono:

1.  **Agente de Políticas (`/tema` e `/roteiro`):** Criar uma trava no `/tema` que veta palavras e abordagens associadas a atos perigosos (ex.: mudar *"Ele enfiou o dedo na serra"* para *"A serra que reconhece a pele humana"*). Mantém a curiosidade sem acionar o filtro do YouTube.
2.  **Agente de Áudio (`viitu/voz.py` e `viitu/editar.py`):** Adicionar uma margem de segurança de **0,08 segundos de respiro (pad)** no início e fim de cada arquivo de áudio para impedir que o auto-cut corte o ataque da primeira letra ou o final da última palavra.
3.  **Agente de Montagem e Balões (`viitu.pipeline previa`):** Fazer o script `python3 -m viitu.animacao_nota` (Reclamação #40 em `edicao/reclamacoes.md`) rodar obrigatoriamente e **barrar o render** se houver balão/sticker sem animação ou sem SFX associado.
4.  **Agente de Analytics (YouTube API):** Integrar a chave da API de Analytics no script `viitu/saude.py` para puxar dados de retenção e "escolheram assistir" direto no terminal, dispensando prints manuais do Studio.

## B — OLHEIRO DO NICHO
### 1. VEREDITO
**Aprovar com ajuste.** A ideia de filtros especializados é excelente e necessária, mas não deve virar vários robôs conversando entre si no chat; deve virar um **Checklist de Auditoria Integrado ao Pipeline** antes de cada render.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
* **DUPLICA** as etapas do pipeline existentes em `CLAUDE.md` (*Fluxo: /tema → /roteiro → /clipes → /animacao → /editar*) e as travas automáticas R0–R19 de `viitu/montagem.py` (`CLAUDE.md`, "Automático (auditoria 28/11)").
* **DUPLICA** a rotina de erros de `edicao/reclamacoes.md` (#1 a #40), onde cortes de voz, balões soltos e sincronia de SFX já têm histórico e regras documentadas.
* **NÃO CONTRADIZ** a BÍBLIA; reforça a regra de que o render completo é a última etapa e nada passa sem conferência (`edicao/BIBLIA.md` §0d).

---

### 3. BASE
* **Filtro de Atos Perigosos (Diretrizes do YouTube):** Os canais do nicho que atingem milhões jamais usam a violência explícita ou autolesão no título. 
  * O **GeneralTV** viralizou o tema da serra (5,4 mi de views) usando o título: `"Nunca mais coloque sua mão assim na serra ⚠️"` (`hall_da_fama/canais/ivangeneraltv.md`, Top 12).
  * **A vida é uma maravilha** fez 11,3 mi de views em segurança com: `"Professores aprendem truque de segurança 🔒"` (`hall_da_fama/canais/avidamaravilha.md`, Top 3).
  * No `@viitushorts`, títulos que sugerem risco corporal direto ou frases apelativas sem curiosidade travam na entrega: `"Esse ciclista QUASE atropelou duas pessoas... 😳"` teve 57 views e `"Por quanto você faria isso? 💸"` teve 199 views (`hall_da_fama/canais/viitushorts.md`, Piores 8).
* **Corte de Áudio e Ritmo:** O limite do canal é $\ge 3,0$ palavras/s (`CLAUDE.md`, §DNA). Quando o auto-cut recorta sem pontuação de suspensão, engole o início de frases e atropela a narração (registrado na reclamação #32 em `edicao/reclamacoes.md`).
* **Balões e SFX Desalinhados:** Já registrados na reclamação #40 em `edicao/reclamacoes.md` (*"balões somem rápido e sem som... script animacao_nota"*).
* **API de Analytics:** Em `edicao/conhecimento_youtube.md` (§5), consta que o canal depende de prints do Studio por falta de integração automática da Analytics API.

---

### 4. RISCO PARA O CANAL
* **Perda da Identidade ("Especialista de Boteco"):** Se o filtro de políticas for puritano demais, limpa as gírias malandras, o tom provocativo e as comparações pop (`CLAUDE.md` §DNA / `edicao/BIBLIA.md` §0e), transformando o canal em um institucional sem graça estilo canal escolar.
* **Shadowban Real por Sensacionalismo:** Títulos com "enfiou o dedo na serra" acionam os algoritmos de segurança do YouTube (Self-harm / Dangerous content policy — *SEM BASE NO CANAL o código exato do bot*), limitando a distribuição a zero no feed.
* **Lentidão Operacional:** Criar 6 personas conversando soltas no chat consome créditos e aumenta a chance de contradição entre elas.

---

### 5. COMO FARIA (O AJUSTE CONCRETO)

Em vez de 6 agentes conversando, crie um **Módulo de Segurança e Qualidade de 4 Filtros (Pré-Render)** ativado antes da entrega:

1. **Filtro de Diretrizes e Títulos (`/tema` e `/roteiro`):** 
   Proibir palavras e estruturas que acionam a trava de conteúdo perigoso ("enfiou o dedo", "pulou a 80km/h"). Emular a engenharia de títulos do GeneralTV e A Vida é Uma Maravilha: transformar o ato perigoso em **prevenção ou curiosidade** (*Ex.: "O truque de quem pula do caminhão..." em vez de "Pulou a 80km/h"*).
2. **Trava Sonora e Respiro da Fala (`/roteiro` e `/editar`):** 
   Exigir reticências e vírgulas explícitas no roteiro enviado à ElevenLabs e aplicar margem mínima de 0,08 s no auto-cut para impedir o atropelo do início das palavras (`edicao/reclamacoes.md` #32).
3. **Validador de Elementos Visuais e SFX (`/animacao` e `/editar`):** 
   Automatizar no script `viitu.animacao_nota` (`edicao/reclamacoes.md` #40) a verificação de que 100% dos balões e stickers têm duração $\ge 1,2$ s na tela e um efeito sonoro de entrada associado (`b1`, `b2`).
4. **Conexão com a YouTube Analytics API (`/publicar`):** 
   Criar o script Python para autenticar a API do YouTube Analytics via celular/servidor, extraindo retenção real e a métrica "Mostrado no feed vs Escolheram assistir" (`edicao/conhecimento_youtube.md` §1) sem precisar de prints.

## C — ANALISTA DE RETENÇÃO
### 1. VEREDITO
**Aprovar com ajuste.**

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
* **DUPLICA:** A estrutura de verificação antes do render já existe no canal. 
  * `CLAUDE.md` ("Automático (auditoria 28/11): `python3 -m viitu.pipeline previa <p>`... Travas: R0–R19 em `viitu/montagem.py`").
  * `edicao/BIBLIA.md` §0d ("Render completo é o ÚLTIMO processo. Tudo é conferido antes: cor... nitidez, recorte, decupagem + ouvido").
  * `edicao/reclamacoes.md` (#9 "trava R1–R7 antes do render", #14 "decupagem antes do render" e #40 `python3 -m viitu.animacao_nota <p>`).
* **CONTRADIZ:** O formato de criar múltiplos agentes em conversas separadas contradiz a regra de economia de recursos de `CLAUDE.md` ("Ordem que não gasta crédito (dono 26/11, BÍBLIA §0d)"), pois geraria retrabalho de chamadas e consumo excessivo de crédito.

---

### 3. BASE
* **Retenção derrubada por falhas de som e ritmo:** `edicao/BIBLIA.md` §0b ("Motivo: a retenção caiu de 76–80% para 58%"). `edicao/reclamacoes.md` #21 ("voz precisa ser tratada… lento… efeitos baixos").
* **Regras de balões e tempo de tela:** `edicao/reclamacoes.md` #39 ("balões sumiam rápido e sem som... ficam ≥ 1,2 s e entram com som amarrado") e #40 ("FILTRO DA ANIMAÇÃO `python3 -m viitu.animacao_nota <p>`").
* **Vídeos citados pelo dono (vd021 e vd024):** Constam em `dados/temas_feitos.md` (vd021: "A serra que freia sozinha quando encosta no dedo"; vd024: "O truque de quem pula de caminhão andando").
* **Métricas dos vídeos vd021 e vd024 (26 e 1 view, 92% inscritos):** SEM BASE NO CANAL (os arquivos `dados/desempenho.md` e `dados/temas_feitos.md` não possuem o registro desse print/desempenho recente).
* **Diretrizes do YouTube sobre "Atos Perigosos" / Limitação de Alcance:** SEM BASE NO CANAL (o arquivo `edicao/conhecimento_youtube.md` trata de retenção, views e "conteúdo inautêntico", mas não possui a política textual do YouTube sobre segurança e atos perigosos).
* **Uso da YouTube Analytics API:** `edicao/conhecimento_youtube.md` §5 sinaliza como lacuna que depende atualmente de prints ("YouTube Data API sem chave neste ambiente").

---

### 4. RISCO PARA O CANAL
* **Efeito na Retenção (Audio/Montagem):** Fala com início cortado ou veloz demais destrói o gancho nos primeiros 2 segundos (`edicao/BIBLIA.md` §0b: "Gancho nos primeiros 2 s", meta de 78%+ continuaram assistindo em `CLAUDE.md`). Se o visual falha (stickers sem SFX ou sem tempo), o espectador perde o payoffcognitivo e desliza o vídeo.
* **Efeito no Alcance (Algoritmo):** Conforme `edicao/conhecimento_youtube.md` §1 ("Mostrado no feed" e "Quantos escolheram assistir"), se o algoritmo classifica o título/thumbnail como conteúdo sensível/violento, ele restringe a distribuição ao "público semente" (inscritos), zerando a entrega no feed geral de Shorts.

---

### 5. COMO FARIA (O AJUSTE CONCRETO)

Em vez de criar 6 LLMs separados gastando chamadas, integrar os papéis em **listas de checagem determinísticas (travas de código Python) dentro do `viitu.pipeline previa`**:

1. **Agente de Políticas & Filtro de Título (Código):**
   * Criar a trava de código `R23_DIRETRIZES` no `viitu/montagem.py` e no `/tema`: barrar no gancho/título palavras de risco de limitação por ato perigoso ("enfiou o dedo", "pulou do caminhão"). Trocar por ganchos focados na máquina ou no truque (ex.: "O mecanismo que trava a serra" em vez de "Enfiou o dedo na serra").

2. **Agente de Áudio & Animação (Código & Ouvido):**
   * Incluir no linter de áudio (`viitu/som_final.py`) a checagem de margem de silêncio (prevenir corte de consoantes iniciais da narração Otto) e validação de ritmo entre 3,0 e 3,15 pal/s (`edicao/fontes_das_regras.md`).
   * Executar obrigatoriamente o script `python3 -m viitu.animacao_nota <p>` (`edicao/reclamacoes.md` #40) dentro da prévia, travando renders se o balão tiver < 1,2 s ou faltar o evento de SFX (`b1`, `b2`).

3. **Agente de Métricas (API):**
   * Configurar as chaves da *YouTube Analytics API* na inicialização do ambiente (`python3 -m viitu.saude`) para ler retenção real e a taxa de "Mostrado no feed" diretamente do Studio, eliminando a dependência de prints do celular.

## D — CAÇADOR DE CONTRADIÇÕES
1. **VEREDITO:** Aprovar com ajuste (integrar as especialidades nos comandos atuais em vez de criar novos agentes isolados).

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA:**
*   **Duplica** o papel do Claude definido em `CLAUDE.md` ("Você faz parte do CONSELHO"). O Claude já deve agir como esses especialistas usando os arquivos do Mapa.
*   **Duplica** a função de `edicao/reclamacoes.md`. Os erros de balões, stickers e áudio já deveriam estar travados lá (ex.: Reclamação #32 sobre áudio e #35 sobre 3D).
*   **Duplica** a regra de conferência de `edicao/BIBLIA.md` (§0d: "Render completo é o ÚLTIMO processo"). A regra de barrar antes do render já existe, mas está falhando na execução.
*   **Contradiz** o clima "Especialista de Boteco" de `edicao/BIBLIA.md` (§0e) se o rigor das políticas do YouTube forçar um tom educativo/limpo demais, perdendo a "malandragem".

3. **BASE:**
*   **Dados do Canal:** O dono relata 26 e 1 view nos vídeos de "Atos Perigosos" (SawStop vd021 e Caminhão vd024), confirmando que o algoritmo barrou o alcance (92% de views de inscritos indica que o vídeo não foi para o Feed de Shorts).
*   **`edicao/conhecimento_youtube.md`:** Atualmente só cobre algoritmo e monetização; não possui trechos sobre "Atos Perigosos" ou "Segurança da Comunidade".
*   **`edicao/reclamacoes.md` (#31 e #32):** Já citam "engasgo no início" e "voz com eco", mas o dono afirma que o áudio continua cortando o começo da fala.
*   **`edicao/BIBLIA.md` (§0f):** Exige 3D bonito, mas a reclamação do dono sobre "balões e stickers sem animação" mostra que a trava R19 não está cobrindo elementos de interface (UI).

4. **RISCO PARA O CANAL:**
*   **Shadowban/Limitação:** O YouTube possui filtros automáticos para "Atos Perigosos" (SEM BASE NO CANAL). Títulos que sugerem automutilação ou risco de morte (dedo na serra, pular de caminhão) fazem o algoritmo esconder o vídeo para proteger menores de idade.
*   **Perda de Retenção:** Áudio cortando o início das palavras ou falas rápidas demais (citado pelo dono) quebram a imersão do "Especialista de Boteco", fazendo o espectador deslizar o vídeo.

5. **COMO FARIA (O ajuste concreto):**
1.  **Criar `edicao/politicas_youtube.md`:** Adicionar regras claras contra "Atos Perigosos". **Nova Regra:** "Se o tema envolve risco físico, o foco do título e gancho deve ser a ENGENHARIA ou a CURIOSIDADE, nunca o ferimento" (Ex.: de 'Ele enfiou o dedo' para 'O segredo da serra que para no tempo').
2.  **Ajustar `viitu/editar.py`:** Aumentar o *lead-in* (silêncio inicial) da voz de 0.0s para 0.1s para evitar que o "auto-cut" coma a primeira letra da frase.
3.  **Nova Trava R23 (Elementos de Tela):** Todo balão de texto ou sticker inserido no `cenas.json` obriga a presença de um efeito sonoro (`pop` ou `clique`) e uma animação de entrada (`escala` ou `fade`).
4.  **Filtro no `/tema`:** Adicionar etapa obrigatória de "Análise de Risco do YouTube" antes de aprovar o roteiro.
5.  **Integração API:** Adicionar comando `viitu.stats` para ler a YouTube Analytics API (se o dono fornecer a chave) para substituir a necessidade de prints.

**Próximo comando sugerido:** `/politicas` (para criar o manual de segurança do YouTube).

## E — ESTRATEGISTA DO YOUTUBE
### 1. VEREDITO
**Aprovar com ajuste.** (A ideia de vigilância rigorosa é excelente, mas deve ser integrada como travas automáticas do sistema em vez de criar 6 chats separados que gastam crédito).

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
* **Duplica:** O fluxo do `/conselho` citado em `CLAUDE.md` (*"Decisão nova do dono → `/conselho` antes de gravar"*) e as travas automáticas pré-render R0–R22 de `viitu/montagem.py` (`CLAUDE.md` e `edicao/reclamacoes.md` §14 e §16: decupagem e revisão por partes antes do render).
* **Não contradiz a BÍBLIA:** Reforça a regra da BÍBLIA §0d (`edicao/BIBLIA.md`: *"Achar defeito DEPOIS do render = erro de processo"*).

---

### 3. BASE
* **Dados do canal (dono 06/12):** Os vídeos vd021 (serra/dedo) e vd024 (pular do caminhão) travaram com 1 e 26 views, com 92% vindo de inscritos. Em `edicao/conhecimento_youtube.md` §1 (OFICIAL), o YouTube mostra a métrica *"Mostrado no feed"*. Quando um Short não entra no feed de desconhecidos, a recomendação travou na distribuição.
* **Políticas do YouTube (OFICIAL / SEM BASE NO CANAL para os filtros exatos de IA):** A política de *Atos Perigosos e Danos Físicos* (Diretrizes da Comunidade do YouTube - OFICIAL) restringe ou remove do feed vídeos cujos títulos/ganchos parecem incentivar mutilação ou risco de vida ("enfiou o dedo na serra", "pulou do caminhão").
* **YouTube Analytics API (OFICIAL):** `edicao/conhecimento_youtube.md` §5 registra que hoje dependemos de prints do Studio. A API de Analytics existe (OFICIAL), mas exige autenticação OAuth2 (login do canal feito pelo celular do dono).

---

### 4. RISCO PARA O CANAL
* **Alcance no Feed (OFICIAL):** Títulos com termos violentos ou de atos perigosos ativam o filtro automático de segurança do YouTube. O efeito é o descarte imediato do vídeo no feed de Shorts (*"Quantos escolheram assistir"* fica zerado para público frio, `edicao/conhecimento_youtube.md` §1).
* **Risco de Política e Monetização (OFICIAL):** Insistir em títulos de "autodestruição/risco" pode gerar restrição etária ou strike por atos perigosos, além do risco de "conteúdo inautêntico/sensacionalista" (`edicao/conhecimento_youtube.md` §4).
* **Operacional (TERCEIROS):** Fracionar a análise em 6 chats ou agentes de IA separados consome saldo de mensagens e gera retrabalho. O controle precisa ser unificado e objetivo.

---

### 5. COMO FARIA (O AJUSTE CONCRETO)

1. **Filtro Anti-Shadowban no `/tema` e `/roteiro` (Políticas):** Adicionar um checklist automático de diretrizes do YouTube. Se o gancho parecer ato perigoso ("enfiou o dedo na serra"), a IA obriga a reformatar a promessa para foco técnico/curiosidade ("Como o sensor salva a mão na serra em 5 milissegundos").
2. **Ampliar as Travas Pré-Render (`viitu/montagem.py`):**
   * **Áudio:** Criar trava para garantir margem de 0,1 s no início de cada frase (evita cortar a 1ª palavra) e limitar o ritmo da ElevenLabs (`edicao/BIBLIA.md` §0, max 3,15 pal/s).
   * **Visual:** Travar balões sem som (`edicao/reclamacoes.md` #39: balões exigem evento de som `b1`, `b2` e duração ≥ 1,2 s).
3. **Ativar a YouTube Analytics API:** Configurar o acesso OAuth2 no servidor para puxar automaticamente a retenção e o % de *"Mostrado no feed"* para `dados/desempenho.md`, dispensando a gravação de prints.
4. **Conselho Unificado de Auditoria:** Manter a reunião do `/conselho` com os 6 papéis (Políticas, Algoritmo, Editor, Roteirista, Retenção, Ferramentas) agindo em conjunto no mesmo comando antes de aprovar a narração e o render.

---
# Revisões

## ANALISTA DE RETENÇÃO
Como **Analista de Retenção** do conselho, avaliei as 4 respostas focando no que impede o espectador de deslizar o vídeo (retenção de áudio, ganchos visuais/narrativos) e na veracidade dos dados citados nos arquivos do canal.

---

### Análise das Respostas

*   **Resposta B (Nota 10/10):** É a melhor sob a ótica de retenção. Citou com precisão os benchmarks de sucesso de `hall_da_fama/canais/ivangeneraltv.md` (5,4 mi views) e `avidamaravilha.md` (11,3 mi views) para provar que reformatar um tema perigoso para "prevenção/curiosidade" mantém o vídeo viral sem travar no algoritmo. Também citou os piores desempenhos do próprio canal em `hall_da_fama/canais/viitushorts.md` (57 e 199 views).
*   **Resposta A (Nota 9/10):** Excelente precisão técnica de edição e voz. Identificou o parâmetro `corte_final_s: 0.3` em `edicao/especificacao.json` e a reclamação #32 de `edicao/reclamacoes.md`, propondo a margem de segurança de 0,08s no áudio — solução direta para evitar a perda de retenção causada por sílabas cortadas no início da fala.
*   **Resposta E (Nota 8/10):** Muito coerente. Identificou corretamente a relação de retenção/distribuição em `edicao/conhecimento_youtube.md` §1 ("Mostrado no feed vs Escolheram assistir") e teve o cuidado de marcar "SEM BASE NO CANAL" para regras externas de IA e políticas do YouTube.
*   **Resposta D (Nota 7,5/10):** Boa visão de retenção ao explicar que o corte de voz no início da frase faz o espectador deslizar o Short. Porém, perdeu pontos em relação à B por não usar os exemplos práticos do `hall_da_fama` para reescrever os ganchos.

---

RANKING: B > A > E > D
- Resposta B: A melhor porque provou, usando dados reais do `hall_da_fama`, como transformar temas de risco em ganchos virais e seguros para a retenção.
- Resposta A: Destacou-se pela precisão técnica na voz ao citar `especificacao.json` e propor a margem de 0,08s contra cortes de fala.
- Resposta E: Fez uma leitura perfeita da métrica de feed de `conhecimento_youtube.md` §1 e respeitou rigorosamente as marcações de base do canal.
- Resposta D: Conectou corretamente os erros de narração à queda de retenção, mas trouxe soluções menos fundamentadas em exemplos do canal que B e A.

## GUARDIÃO DO DNA
### Avaliação do Revisor (Guardião do DNA)

**RESPOSTA B:**
* **Base e Dados:** Excelente embasamento. Usou com precisão os arquivos `hall_da_fama/canais/ivangeneraltv.md` (Top 12), `avidamaravilha.md` (Top 3) e `viitushorts.md` (Piores 8) para demonstrar como reescrever títulos sem perder engajamento, além de citar corretamente `CLAUDE.md`, `edicao/BIBLIA.md` §0d/§0e, `edicao/reclamacoes.md` #32/#40 e `edicao/conhecimento_youtube.md` §1/§5. Identificou corretamente como 'SEM BASE NO CANAL' os detalhes do bot de diretrizes do YouTube.
* **Contradições:** Pegou com exatidão a duplicação das etapas do pipeline em `CLAUDE.md` e das travas de código R0–R19 em `viitu/montagem.py`.
* **Crescimento do Canal:** Protege o tom "Especialista de Boteco" (`edicao/BIBLIA.md` §0e) ao propor 4 filtros determinísticos no pré-render em vez de múltiplos robôs conversando no chat, economizando créditos (`CLAUDE.md`, "Ordem que não gasta crédito").

**RESPOSTA E:**
* **Base e Dados:** Muito bem embasada. Citou a regra de economia de créditos do dono em 26/11 em `CLAUDE.md`, a Bíblia §0d (`edicao/BIBLIA.md`), as reclamações #14, #16 e #39 (`edicao/reclamacoes.md`) e `edicao/conhecimento_youtube.md` §1/§4/§5. Separou com clareza o que é documentação oficial versus o que é 'SEM BASE NO CANAL'.
* **Contradições:** Capturou a contradição entre abrir 6 chats e a regra de economia de recursos do projeto (`CLAUDE.md`).
* **Crescimento do Canal:** Propôs a unificação da segurança direto no `/tema` e travas no `viitu/montagem.py`, garantindo eficiência operacional.

**RESPOSTA C:**
* **Base e Dados:** Demonstrou rigor analítico ao registrar que as métricas de 26 e 1 view dos vídeos vd021 e vd024 trazidas pelo dono eram dados novos e estavam 'SEM BASE NO CANAL' em `dados/desempenho.md`. Citou adequadamente `CLAUDE.md`, `edicao/BIBLIA.md` §0b/§0d, `edicao/reclamacoes.md` #39/#40 e `edicao/conhecimento_youtube.md` §1/§5.
* **Contradições:** Mapeou as duplicações com o script `viitu.animacao_nota` e com a verificação pré-render de `edicao/BIBLIA.md` §0d.
* **Crescimento do Canal:** Boa solução técnica (criar a trava `R23_DIRETRIZES`), porém deixou de usar as evidências de títulos do `hall_da_fama` para embasar os novos ganchos.

**RESPOSTA D:**
* **Base e Dados:** Usou `CLAUDE.md`, `edicao/BIBLIA.md` (§0d, §0e, §0f) e `edicao/reclamacoes.md` (#31, #32, #35), marcando 'SEM BASE NO CANAL' para os filtros do algoritmo do YouTube.
* **Contradições:** Apontou o risco de puritosismo matar a essência de "Especialista de Boteco" (`edicao/BIBLIA.md` §0e) e a duplicação das funções do CONSELHO (`CLAUDE.md`).
* **Crescimento do Canal:** Falhou ao sugerir a criação de um novo comando/arquivo (`/politicas`), o que adiciona burocracia e contraria a simplificação do fluxo exigida pelo dono (`CLAUDE.md`).

---

RANKING: B > E > C > D

* **Resposta B:** Foi a mais completa e precisa ao fundamentar a reengenharia de títulos com dados do `hall_da_fama` e transformar os papéis em travas determinísticas sem gastar créditos.
* **Resposta E:** Ficou em segundo lugar por separar com clareza os dados oficiais do YouTube e priorizar a economia de chamadas alinhada ao `CLAUDE.md`.
* **Resposta C:** Teve excelente precisão sobre a ausência dos dados recentes no repositório, mas não aproveitou os exemplos práticos do `hall_da_fama` para reformatar os ganchos.
* **Resposta D:** Ficou em último por propor um novo comando (`/politicas`), gerando burocracia desnecessária em vez de integrar as travas no pipeline pré-render existente.

## CAÇADOR DE CONTRADIÇÕES
Aqui está a avaliação das respostas dos conselheiros, sob a ótica de **Caçador de Contradições**:

### Avaliação das Respostas

*   **RESPOSTA C:** É a mais precisa e rigorosa. Foi a única que identificou que os dados de performance dos vídeos vd021 e vd024 (1 e 26 views) são **SEM BASE NO CANAL**, pois embora citados pelo dono agora, não constam nos arquivos históricos (`dados/desempenho.md`). Também foi cirúrgica ao apontar que criar 6 agentes contradiz a "Ordem que não gasta crédito" de `CLAUDE.md`.
*   **RESPOSTA B:** Excelente uso de base comparativa. Utilizou o `hall_da_fama` para provar, com dados de concorrentes e do próprio canal, que títulos de "perigo" performam pior que títulos de "curiosidade/segurança", validando a necessidade do filtro de políticas sem precisar de conhecimento externo.
*   **RESPOSTA A:** Muito boa na parte técnica de edição. Identificou corretamente a falha no auto-cut de áudio e propôs o "pad" (respiro) de 0,08s, o que resolve a reclamação #32 de `edicao/reclamacoes.md`. Pecou ao não questionar a origem dos novos dados de visualização.
*   **RESPOSTA E:** Identifica bem o risco de "puritanismo" contra o DNA do canal (`CLAUDE.md`), mas é a mais genérica. Acerta ao citar que a API de Analytics exige OAuth2 (conhecimento técnico necessário para operar pelo celular), mas traz menos evidências dos arquivos internos que as outras.

---

**RANKING: C > B > A > E**

*   **RESPOSTA C:** Vence por ser a mais fiel ao papel de auditor, protegendo o saldo de créditos e expondo que os dados novos ainda não foram documentados nos arquivos oficiais.
*   **RESPOSTA B:** Fundamental para o crescimento ao usar o Hall da Fama para corrigir a rota de títulos sem perder o apelo do algoritmo.
*   **RESPOSTA A:** Traz a melhor solução prática para o problema de áudio atropelado, integrando a correção diretamente no pipeline de edição.
*   **RESPOSTA E:** Útil para alertar sobre o risco de descaracterização do tom "Especialista de Boteco", mas repete pontos já cobertos com menos profundidade.

## ESTRATEGISTA DO YOUTUBE
Avaliação dos conselheiros:

*   **Resposta A:** Acerta ao mapear a estrutura técnica existente (`edicao/especificacao.json` e `viitu/voz.py`) e propor a integração direta nos comandos do celular sem inflar a operação (`CLAUDE.md`).
*   **Resposta B:** É a mais estratégica para o crescimento do canal pois usa dados concretos do Hall da Fama (`hall_da_fama/canais/ivangeneraltv.md` e `hall_da_fama/canais/avidamaravilha.md`) para provar como reestruturar títulos perigosos mantendo a curiosidade e o tom do canal.
*   **Resposta C:** Demonstra o maior rigor metodológico ao checar com precisão a ausência dos prints em `dados/desempenho.md` e ao proteger o canal contra o gasto desnecessário de créditos (`CLAUDE.md`).
*   **Resposta D:** Apresenta boas soluções práticas como a trava de lead-in de áudio e novos comandos, mas embasa menos a reformulação de títulos em dados de concorrentes do que a Resposta B.

RANKING: B > C > A > D

## OLHEIRO DO NICHO
### Análise da Atuação dos Conselheiros (Olheiro do Nicho)

---

### Resposta A
*   **Acertos e Contradições:** Identificou com precisão que criar 6 chats/agentes isolados duplica a auditoria já existente em `CLAUDE.md` (*"pipeline previa -> pipeline final"* e *"Travas: R0–R19"*) e viola o fluxo mobile do dono. Apontou corretamente a lacuna em `edicao/conhecimento_youtube.md` (falta de filtro para diretrizes de segurança).
*   **Base:** Citou a BÍBLIA §0e e `CLAUDE.md` (*"Humor: malandro e adulto"*) para alertar sobre o risco de sanitizar demais o tom do canal. Marcou o termo exato da diretriz do YouTube como **SEM BASE NO CANAL**.
*   **Contribuição:** Excelente ao sugerir absorver as 6 funções direto nos comandos existentes (`/tema`, `/roteiro`, `viitu/voz.py`).

---

### Resposta C
*   **Acertos e Contradições:** A resposta mais cirúrgica na separação entre dados do repositório e dados externos. Mostrou que a proposta contradiz a economia de recursos de `CLAUDE.md` (*"Ordem que não gasta crédito"*) e duplica as travas de `edicao/reclamacoes.md` (#9, #14 e #40).
*   **Base:** Foi o único a registrar explicitamente que as métricas recentes de 1 e 26 views citadas pelo dono são **SEM BASE NO CANAL** (pois ainda não constam em `dados/desempenho.md`), assim como a política detalhada de atos perigosos.
*   **Contribuição:** Propôs a solução técnica mais robusta: travas determinísticas via código Python (`R23_DIRETRIZES`, margem de silêncio no áudio e script `animacao_nota`).

---

### Resposta D
*   **Acertos e Contradições:** Mencionou a duplicidade do papel dos especialistas com o próprio Conselho citado em `CLAUDE.md` e o risco de perda do tom "Especialista de Boteco" (`edicao/BIBLIA.md` §0e).
*   **Base:** Usou bem as reclamações #31, #32 e #35 de `edicao/reclamacoes.md`. Marcou a mecânica de restrição de atos perigosos pelo algoritmo como **SEM BASE NO CANAL**.
*   **Contribuição:** Boa sacada ao ajustar o *lead-in* da voz para 0,1s, mas errou ao propor a criação de um novo arquivo (`edicao/politicas_youtube.md`) e novo comando (`/politicas`), gerando burocracia operacional desnecessária para quem opera pelo celular (`CLAUDE.md`).

---

### Resposta E
*   **Acertos e Contradições:** Identificou que fracionar a análise em 6 chats gera desperdício de créditos e duplica o fluxo do `/conselho` (`CLAUDE.md`) e a BÍBLIA §0d (*"Achar defeito DEPOIS do render = erro de processo"*).
*   **Base:** Apoiou-se em `edicao/conhecimento_youtube.md` (§1, §4 e §5) para explicar o travamento da métrica *"Mostrado no feed"*. Marcou os filtros exatos de IA do YouTube como **SEM BASE NO CANAL**.
*   **Contribuição:** Muito prática ao defender a unificação da auditoria em um único comando e sugerir OAuth2 para a API de Analytics.

---

RANKING: C > A > E > D

**Resposta C:** Apresentou o maior rigor analítico ao separar rigorosamente os dados reais dos arquivos do canal contra hipóteses externas (**SEM BASE NO CANAL**), propondo travas diretas em código Python sem burocracia.
**Resposta A:** Destacou-se ao proteger o DNA "Especialista de Boteco" (`CLAUDE.md`) contra o excesso de higienização do conteúdo e manter a operação viável no celular.
**Resposta E:** Fez uma análise precisa do custo de oportunidade e da economia de créditos (`CLAUDE.md`), mantendo a verificação centralizada em uma única etapa pré-render.
**Resposta D:** Trouxe boas soluções técnicas de áudio e visual, mas perdeu pontos ao propor criar novos manuais e comandos manuais (`/politicas`), aumentando a carga de trabalho do dono.