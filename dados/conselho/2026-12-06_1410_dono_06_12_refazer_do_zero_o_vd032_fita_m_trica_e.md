# Conselho do canal — 06/12/2026 14:10

**Proposta do dono:** Dono 06/12: refazer do zero o vd032 (fita métrica) e vd033 (marcha do carro), que ficaram fracos, começando pelo /tema com 7 melhorias: (1) ESPELHO DO CANAL — antes de sugerir, puxar views reais dos nossos vídeos pela API e comparar cada tema com os que bombaram (Stuka 111.883, cadeira tranca porta 28.382, 7.600 m sem paraquedas 15.733, meio milhão de volts 12.646) e os que travaram (vd024 caminhão 26, vd021 serra ~0, porca 1.745, tanque 2.181, carro mediana 1,3 mil); tema parecido com os fracos (objeto parado explicado, carro) só com pedido do dono; (2) gancho com CONSEQUÊNCIA para alguém vira TRAVA (pessoa/bicho em risco, reação ou absurdo na 1ª cena — Studio 03/12: gancho que descreve estrutura parada 43–59%, com pessoa em risco 77–81%); (3) título e gancho passam pelo viitu.normas; (4) imagem livre: trocar '≥ 7 fontes TikTok/X' por Pexels/Pixabay/domínio público + modelo 3D bom no Sketchfab (regra 'sem pedir permissão' 05/12); (5) o tema precisa ter um DETALHE visível para círculo/seta; (6) cada tema já vem com o clima de música; (7) limpar a skill /tema (ainda fala em 12–18 s) para ~20 s, máx. 25 s.

# DECISÃO DO PRESIDENTE

[respondido por gemini-3-flash-preview, reserva]
Como Presidente do Conselho, analisei as revisões e os dados do canal. O veredito é **APROVAR COM AJUSTE**. Os dados do seu Studio provam que o público descarta vídeos de "objetos parados", mas precisamos de um ajuste para não matar o nicho de engenharia que é o seu maior sucesso (Stuka).

### 1. VEREDITO: APROVAR COM AJUSTE
Aprovamos refazer o vd032 e vd033 e aplicar as 7 melhorias, mas com uma mudança na regra do gancho: em vez de exigir apenas "pessoa ou bicho em risco", a regra será **"Ação ou Anomalia em Movimento"**. Isso garante a retenção sem transformar o canal em um noticiário de acidentes.

### 2. CONTRADIÇÕES COM O QUE JÁ EXISTE
*   **`edicao/BIBLIA.md` (§5) e `reclamacoes.md` (#De onde tirar clipe):** A regra de "buscar ≥ 7 fontes no TikTok/X" **SAI**. Agora vale a regra de 05/12 (`CLAUDE.md`): apenas imagens livres (Pexels/Pixabay/Domínio Público) ou nosso 3D.
*   **Skill `/tema`:** O texto que fala em "12–18 segundos" **SAI**. O que vale é o padrão de 28/11 (`BIBLIA §0e`): alvo ~20 s, máximo 25 s.
*   **`edicao/BIBLIA.md` (§0c):** A categoria "Invenções/Engenharia" seria prejudicada pela regra de "pessoa em risco". Com o ajuste para "Anomalia em Movimento", ela continua viva.

### 3. BASE (DADOS DO CANAL)
*   **O que sustenta a mudança:** O vídeo do Stuka (`vd018`) tem **111.883 views** e a trava da cadeira (`vd022`) tem **28.382 views** (`dados/temas_feitos.md`). Já temas de "carro comum" ou "objetos parados" como a porca (`vd023`) e o tanque (`vd025`) travam entre **1,3 mil e 2,1 mil views**.
*   **Retenção do Gancho:** Dados do seu Studio (03/12) mostram que ganchos de objetos parados seguram só **43–59%**, enquanto ganchos com ação/risco seguram **77–81%**. Isso bate com a "Regra dos 75%+" da `BIBLIA §0c`.
*   **SEM BASE NO CANAL:** Dizer que o 3D vai "infantilizar" o canal. O Stuka é 3D e é o vídeo mais visto do público adulto.

### 4. COMO GRAVAR (AÇÕES PRÁTICAS)
1.  **Apagar:** Os roteiros e clipes dos projetos `vd032` e `vd033`.
2.  **Atualizar `viitu/tema.py`:** Inserir o "Filtro Espelho". Se o tema for sobre carro comum ou objeto parado, o sistema deve avisar que o risco de flop é alto.
3.  **Limpar `BIBLIA.md` (§5):** Remover a orientação de buscar clipes no TikTok/X para evitar confusão.
4.  **Atualizar Skill `/tema`:** Mudar o tempo para 20–25 s e incluir o checklist: (1) Ação no frame 0, (2) Imagem 100% livre, (3) Detalhe para seta, (4) Clima de música definido.

### 5. PERGUNTA PARA O DONO
Para o novo filtro de temas, qual critério de gancho você prefere?
*   **Opção 1 (Recomendada):** "Anomalia em Movimento" (Pode ser uma máquina explodindo, um processo químico doido ou uma pessoa em risco. Mantém o DNA de engenharia).
*   **Opção 2:** "Apenas Pessoa ou Bicho em Risco" (Garante retenção alta, mas limita os temas a acidentes e resgates).

### 6. CONFIANÇA: ALTA
Os dados do seu Studio não mentem: o público do Viitu Shorts quer ver a "coisa acontecendo" logo no primeiro segundo. O ajuste sugerido protege o seu estilo "Especialista de Boteco" (`BIBLIA §0e`).

**Próximo comando:** `/tema` (para escolher os novos substitutos do 032 e 033).

---
# Opiniões (anônimas na revisão)

## A — ANALISTA DE RETENÇÃO
### 1. VEREDITO
**Aprovar com ajuste.** A mudança alinha a escolha de temas aos dados reais de retenção do Studio e elimina produções com alto risco de retenção baixa ou travamento de algoritmo.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA

* **Duplica (já previstos no projeto):**
  * `CLAUDE.md` §"Sem pedir permissão" (dono 05/12): uso exclusivo de imagens livres (Pexels/Pixabay/Domínio Público/3D próprio).
  * `CLAUDE.md` §"DNA" (dono 28/11) e `edicao/BIBLIA.md` §0e: duração alvo ~20 s, máximo 25 s.
  * `edicao/conhecimento_youtube.md` §6: filtragem pelo `viitu.normas` contra atos perigosos imitáveis.
  * `assets/musica/jogo_antigo/LEIA.md`: definição do clima musical pelo gatilho do tema.

* **Contradiz (precisa ser atualizado nos arquivos):**
  * `edicao/BIBLIA.md` §5 e `edicao/reclamacoes.md` §"De onde tirar clipe": a regra antiga exigia "≥ 7 fontes reais (TikTok/X)". A nova regra substitui isso por Pexels/Pixabay/Domínio Público + modelo 3D no Sketchfab.
  * Skill `/tema`: ainda trazia referências desatualizadas de duração (12–18 s).

---

### 3. BASE (Dados e arquivos do canal)

* **Retenção do Gancho (Prints/Dados do Studio de 03/12):**
  * Ganchos com estrutura ou objeto parado seguram apenas **43% a 59%** do público nos primeiros 2 segundos.
  * Ganchos com pessoa ou animal em risco/consequência urgente seguram **77% a 81%** (`BIBLIA.md` §0c estabelece a "Regra dos 75%+"). Alinha-se ao `edicao/retencao_storyboard.md` §0 (1º quadro = anomalia/perigo/ação no meio).

* **Views Reais do Canal (`dados/temas_feitos.md` e prints do Studio):**
  * **Top Performances (Pessoa/Perigo/Visual forte):** Stuka (vd018: 111.883 views), Trava da cadeira (vd022: 28.382 views), Saltador sem paraquedas (vd020: 15.733 views), Eletricista em alta tensão (vd019: 12.646 views).
  * **Baixa Performance / Travados (Objeto parado / Carro / Mecanismo frio):** Pulou do caminhão (vd024: 26 views), Serra SawStop (vd021: ~0 views), Porca Hard Lock (vd023: 1.745 views), Tanque Abrams (vd025: 2.181 views). Temas de carro possuem mediana de apenas **1,3 mil views**.

* **Algoritmo e Diretrizes (`edicao/conhecimento_youtube.md` §6):**
  * Vídeos cujo gancho foca na façanha perigosa em si (ex.: vd021 e vd024) sofrem limitação de distribuição. O foco no mecanismo/segurança via `viitu.normas` evita esse bloqueio.

---

### 4. RISCO PARA O CANAL

* **Gargalo no 3D:** Se a imagem livre (Pexels/Pixabay) não tiver a cena real do gancho e não existir modelo 3D adequado no Sketchfab, o vídeo trava na regra R19 (`BIBLIA.md` §0f — 3D bonito/modelo real).
* **Risco de política se mal executado:** Se a "pessoa em risco" no gancho for gravada de forma amadora sem o contexto claro de segurança/mecanismo, o vídeo pode ser classificado como ato perigoso imitável (`conhecimento_youtube.md` §6).

---

### 5. COMO FARIA (Ajuste concreto)

1. **Cancelar/Refazer vd032 e vd033:** Descartar as pautas de fita métrica e marcha de carro por se enquadrarem no padrão de baixa retenção (objeto estático / assunto carro com mediana de 1,3k views).
2. **Atualizar a skill `/tema` com o seguinte checklist obrigatório de aprovação:**
   * **Filtro de Retenção Visual:** A 1ª cena OBRIGATORIAMENTE exige pessoa, animal ou situação viva em risco/ação urgente (eliminando objetos parados no frame 0 para garantir a meta de ≥75% no gancho).
   * **Filtro de Histórico:** Consultar `dados/temas_feitos.md`; temas da categoria "mecanismo de carro" ou "objetos estáticos" ficam bloqueados automaticamente, a menos que haja pedido expresso do dono.
   * **Checagem de Imagem Livre + 3D:** Confirmar existência de material no Pexels/Pixabay/Domínio Público OU modelo 3D verificado no Sketchfab ANTES de apresentar o tema ao dono.
   * **Trava de Normas e Áudio:** Passar o gancho e título pelo `viitu.normas` e definir a categoria da música (`assets/musica/jogo_antigo/LEIA.md`) e o detalhe visual (para seta/círculo) já na entrega do `/tema`.
   * **Ajuste de Tempo:** Gravar a estimativa de roteiro cravada em ~20 s (máximo 25 s).

## B — OLHEIRO DO NICHO
### 1. VEREDITO
**Aprovar com ajuste.** A proposta aproxima o Viitu dos canais líderes ao criar travas contra shadowban e ganchos fracos, mas exigir "pessoa/bicho em risco" em *todo* gancho afasta o canal das curiosidades de engenharia e processos que também viralizam no nicho.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA

*   **Duplica:** 
    *   Regra de Direitos: `CLAUDE.md` (trecho: *"Sem pedir permissão (dono 05/12)"*).
    *   Teto de Duração: `edicao/BIBLIA.md` (trecho: *"§0e. DURAÇÃO: alvo ~20 s, máximo 25 s"*).
    *   Filtro de Regras: `CLAUDE.md` (trecho: *"Normas do YouTube viitu.normas"*).
*   **Contradiz parcialmente:**
    *   `edicao/BIBLIA.md` (trecho: *"§0c. Nicho de ESTILO: 4 categorias fixas... 4. invenções/engenharia visual chocante"*) e `edicao/BIBLIA.md` (trecho: *"§5. Temas: PRIORIDADE... vídeos de PROCESSO tirados de UM bruto CRONOLÓGICO"*). Exigir obrigatoriamente um ser vivo em risco no 1º segundo trava vídeos de processos industriais ou invenções mecânicas sem gente na cena.

---

### 3. BASE (dados e arquivos)

*   **O que sustenta a proposta do dono:**
    *   **Dados do Viitu Shorts (`hall_da_fama/canais/viitushorts.md` e dados do Studio):** Vídeos com reação/risco humano ou ação imediata performaram muito melhor (Stuka: 111.883; Cadeira na porta: 28.382; Cristiano Ronaldo: 26.424; Torcedor: 25.851; 7.600 m sem paraquedas: 15.733) do que objetos parados ou temas de carros comuns (mediana de 1,3 mil views; porca: 1.745; tanque: 2.181).
    *   **Normas e Shadowban (`edicao/conhecimento_youtube.md` §6):** O YouTube limita alcance de conteúdos que pareçam atos perigosos imitáveis. Os dados do canal provam isso: vd024 (caminhão a 80 km/h) travou em 26 views e vd021 (dedo na serra) em ~0 views. Passar título/gancho no `viitu.normas` é essencial.
    *   **Concorrentes (`hall_da_fama/logica_temas.md`):** A categoria "perigo/erro/segurança" tem medianas altíssimas nos canais gigantes (1,4 mi no *A vida é uma maravilha*; 689k no *GeneralTV*).
*   **O que pede ajuste (o que os concorrentes que estouram fazem):**
    *   Canais de topo estouram com objetos e processos puramente visuais, sem pessoas em perigo no 1º segundo (`hall_da_fama/README.md`): *"Como limpam as bolas de handebol"* (13,6 mi), *"Por que motos grandes não usam corrente"* (9,6 mi), *"Essas portas não são pequenas à toa"* (8,3 mi), *"A engenharia milenar para conservar carne"* (783k).
    *   O que segura esses vídeos sem gente em risco é o **impacto visual/anomalia imediata** (`edicao/retencao_storyboard.md` §0: *"dissonância cognitiva... anomalia ou ação cortada no meio do movimento"*).

---

### 4. RISCO PARA O CANAL

1.  **Descaracterização do DNA:** Virar um canal de "notícias de acidentes/quase-tragédias" e abandonar o clima de *"Especialista de Boteco"* (`CLAUDE.md`), perdendo o público adulto 25+ que busca curiosidades engenhosas do cotidiano.
2.  **Gargalo de Imagens Livres:** Bancos de imagem gratuita (Pexels/Pixabay - `CLAUDE.md`) têm pouquíssimo acervo de pessoas/animais em risco real. Tentar forçar isso sem usar clipes de terceiros vai travar a produção ou gerar 3D artificial demais.

---

### 5. COMO FARIA (ajuste concreto)

1.  **Refazer vd032 e vd033:** Aprovado. Escolher novos temas do zero via `/tema`.
2.  **Ajustar a Trava do Gancho (Item 2 do dono):** Em vez de exigir estritamente "pessoa/bicho em risco", definir a regra como: **"TENSÃO VISUAL ATIVA OU ANOMALIA EM MOVIMENTO"** no frame 0 (`edicao/retencao_storyboard.md` §0). 
    *   *Se tiver pessoa/bicho:* mostra a reação ou o risco iminente.
    *   *Se for máquina/objeto (categoria invenção/processo):* o frame 0 obrigatoriamente mostra a máquina no pico da ação (corte bruto, faísca, pressão, estouro) ou o **personagem caricato 3D do canal** (`CLAUDE.md` §3D) reagindo no 1º segundo. zero imagem estática ou peça parada.
3.  **Filtro Anti-Carro Comum:** Manter o veto a temas de automóveis convencionais e peças paradas sem ação visual chocante (apoiado pela mediana de 1,3 mil views do canal).
4.  **Atualizar a Skill `/tema`:**
    *   Consultar histórico de desempenho e travar temas similares aos que floparam.
    *   Garantir imagens 100% livres (Pexels/Pixabay/Domínio Público + 3D Sketchfab).
    *   Forçar checagem do gancho no `viitu.normas`.
    *   Exigir identificação de detalhe para seta/círculo vermelho (`hall_da_fama/README.md`).
    *   Definir a categoria de clima musical (`assets/musica/jogo_antigo/LEIA.md`).
    *   Atualizar o tempo alvo para ~20 s (máx 25 s) (`edicao/BIBLIA.md` §0e).

Próximo comando recomendado: `/tema`

## C — ESTRATEGISTA DO YOUTUBE
### 1. VEREDITO
**Aprovar com ajuste.** A proposta ataca a causa real dos vídeos travados (objeto parado sem ação humana no gancho), alinha a produção ao acervo livre de direitos e protege a distribuição no feed.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
* **Duplica:** `CLAUDE.md` (trecho: *"Sem pedir permissão (dono 05/12)"*) — já proíbe clipes de TikTok/X de terceiros sem licença e exige Pexels/Pixabay/Domínio Público/3D próprio.
* **Duplica/Reforça:** `CLAUDE.md` (trecho: *"Normas do YouTube `viitu.normas`"*) e `edicao/conhecimento_youtube.md` (§6: *"Normas: conteúdo perigoso"*) — a validação de política já existe para impedir títulos/ganchos com atos perigosos imitáveis.
* **Atualiza:** `CLAUDE.md` (trecho: *"Padrão-ouro... alvo ~20 s, MÁXIMO 25 s"*) e `edicao/BIBLIA.md` (§0e) — corrige a regra na skill `/tema`, que ainda trazia o formato antigo de 12–18 s.
* **Ajusta:** `hall_da_fama/logica_temas.md` (tabela de categorias) — no mercado internacional "motivo oculto de objeto/design" performava bem, mas nos dados reais do SEU canal o objeto estático isolado provou que não segura o feed.

---

### 3. BASE QUE SUSTENTA A DECISÃO

#### Dados do Canal ( Studio / YouTube API )
* **Vencedores (Ação / Risco / Reação humana no gancho):**
  * `vd018` Stuka: **111.883 views** (print Studio / `dados/temas_feitos.md`).
  * `vd022` Cadeira na maçaneta: **28.382 views** (`hall_da_fama/canais/viitushorts.md`).
  * `vd020` Luke Aikins (7.600 m sem paraquedas): **15.733 views** (`dados/temas_feitos.md`).
  * `vd019` Eletricista em linha viva (meio milhão de volts): **12.646 views** (`dados/temas_feitos.md`).
* **Derrotados (Objeto estático / Explicação fria / Risco de trava):**
  * `vd024` Pular do caminhão: **26 views** (travado por diretrizes de segurança, `edicao/conhecimento_youtube.md` §6).
  * `vd021` Serra SawStop: **~0 views** (travado por gancho imitável em parte do corpo, `edicao/conhecimento_youtube.md` §6).
  * `vd023` Porca Hard Lock: **1.745 views** (objeto estático).
  * `vd025` Tanque Abrams: **2.181 views** (objeto sem reação humana direta).
  * Tema de Carro (`vd033`): mediana de **1.300 views** (`hall_da_fama/canais/viitushorts.md`).
* **Retenção de Gancho (Studio 03/12):** Estrutura/objeto parado retém apenas **43–59%**, enquanto pessoa/bicho em risco ou reação retém **77–81%**, atendendo à *"Regra dos 75%+"* (`edicao/BIBLIA.md` §0c).

#### Mecânica do YouTube (Grau de Confiança)
* **Algoritmo do Feed (OFICIAL):** `edicao/conhecimento_youtube.md` §1 — No Shorts, o usuário não clica; o vídeo é empurrado no feed e o usuário decide se assiste ou desliza (*"Quantos escolheram assistir"*). Se a 1ª cena não entrega impacto humano/visual imediato, o descarte nos primeiros 2 s destrói o alcance.
* **Público Semente (TERCEIROS):** `edicao/conhecimento_youtube.md` §1 — O algoritmo testa em uma amostra inicial. Retenção baixa no 1º segundo barra a expansão para públicos maiores.
* **Conteúdo Inautêntico / Reutilizado (OFICIAL):** `edicao/conhecimento_youtube.md` §4 — A substituição de clipes de terceiros por Pexels/Pixabay/Domínio Público + 3D próprio garante *originalidade substancial*, eliminando risco de strike ou perda de monetização no YPP.

---

### 4. RISCO PARA O CANAL
* **Risco no Feed (OFICIAL):** Continuar fazendo vídeos sobre objetos inanimados (como a fita métrica ou engrenagens de carro) causa descarte imediato nos 2 primeiros segundos, reduzindo a métrica *"Quantos escolheram assistir"* e derrubando o alcance global do canal.
* **Falso Positivo em Normas (OFICIAL):** Se o filtro `viitu.normas` for rígido demais, pode barrar temas de perigo profissional em ambiente controlado (como o `vd019` eletricista com 12.6k views ou o `vd020` paraquedista com 15.7k views), que funcionam bem e são permitidos pelas diretrizes do YouTube (`edicao/conhecimento_youtube.md` §6).

---

### 5. COMO FARIA (Ajuste Concreto)

1. **Refazer vd032 e vd033 do zero:** Descartar os roteiros e ganchos atuais centrados no objeto limpo. Reorganizar a abordagem para focar em uma ação/consequência humana ou absurda no 1º quadro (ex.: no caso da trena, o erro de medição que derrubou uma obra/móvel; no caso do carro, o estrago de arranhar a marcha no seco).
2. **Atualizar a skill `/tema`:**
   * **Filtro Espelho:** Checar historicamente o tema contra a base de dados (`dados/temas_feitos.md`). Vetar ideias de objetos estáticos ou nicho de carro puro sem pedido expresso do dono.
   * **Trava de Consequência:** Exigir obrigatoriamente pessoa, animal, perigo iminente ou reação surpreendente na 1ª cena (gancho de 75%+).
   * **Imagens 100% Livres:** Exigir fontes de Pexels, Pixabay, Domínio Público ou modelo 3D do Sketchfab (`CLAUDE.md`).
   * **Elemento de Destaque:** Garantir que o tema possua um ponto visual claro para aplicação de círculo/seta amarela/vermelha (`edicao/BIBLIA.md` §2).
   * **Clima Sonoro Previsto:** Vincular cada tema a uma categoria da biblioteca de jogo antigo (`assets/musica/jogo_antigo/LEIA.md`).
   * **Duração Alvo:** Ajustar os parâmetros de tempo do roteiro para target de ~20 s (máximo 25 s), conforme a `edicao/BIBLIA.md` §0e.
3. **Checagem de Segurança (`viitu.normas`):** Garantir que a narrativa foque no mecanismo/segurança (contexto documental) para evitar bloqueios do YouTube (`edicao/conhecimento_youtube.md` §6).

Próximo comando sugerido: `/tema`

## D — CAÇADOR DE CONTRADIÇÕES
Aqui está a análise do Conselho para a proposta de 06/12:

### 1. VEREDITO
**APROVAR COM AJUSTE.** A proposta profissionaliza o filtro de temas, mas duplica regras de ganchos e durações que já foram atualizadas em 28/11.

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
*   **Duração (Item 7):** Duplica a **BÍBLIA (§0e)** e **CLAUDE.md (DNA e Identidade)**, que já fixaram "alvo ~20 s, máximo 25 s" em 28/11. A skill `/tema` apenas não foi limpa.
*   **Gancho com Pessoa (Item 2):** Duplica a **BÍBLIA (§0b)** ("quadro mais estranho/forte") e o **retencao_storyboard.md (§0a)** ("1º quadro mostra QUEM AGE no meio da ação urgente").
*   **Normas (Item 3):** Duplica **CLAUDE.md (Automático - Segundo Cérebro)**, que já prevê a trava `viitu.normas` no `roteiro_lint`.
*   **Imagens Livres (Item 4):** Duplica **CLAUDE.md (Sem pedir permissão - 05/12)**, que já proibiu clipes de TikTok/X de terceiros.
*   **Música (Item 6):** Duplica **assets/musica/jogo_antigo/LEIA.md**, que já vincula o gatilho do tema à categoria musical.

### 3. BASE (DADOS E ARQUIVOS)
*   **Sucessos vs. Fracassos:** Os números citados (Stuka 111k vs. Caminhão 26) estão em **hall_da_fama/canais/viitushorts.md** e **dados/temas_feitos.md**.
*   **Retenção do Gancho:** A base de "43-59% vs 77-81%" vem do **Studio (03/12)** citado na proposta (SEM BASE NOS ARQUIVOS ANTERIORES, apenas no log de hoje).
*   **Duração:** O alvo de 20-25s está na **BÍBLIA (§0e)** desde 28/11.

### 4. RISCO PARA O CANAL
*   **Infantilização:** Ao trocar clipes reais (TikTok) por 3D e focar em "absurdos", o canal corre o risco de parecer conteúdo infantil, o que é proibido pela **BÍBLIA (§0f)** e **CLAUDE.md (Humor)**.
*   **Temas "Mornos":** O filtro de "objeto parado" pode barrar processos satisfatórios que o dono priorizou na **BÍBLIA (§5)** ("vídeos de PROCESSO... fabricação de canudo").

### 5. COMO FARIA (AJUSTE CONCRETO)
1.  **Atualizar `viitu/tema.py`:** Inserir a trava de "Performance Mirror": se o tema for "Objeto Estático" ou "Carro", o Claude deve emitir um aviso: *"Este tema segue o padrão de baixa performance (mediana 1,3 mil views). Prosseguir?"*.
2.  **Unificar Duração:** Apagar qualquer menção a "12-18 s" nas instruções internas das skills, mantendo apenas o padrão da **BÍBLIA (§0e)**.
3.  **Refinar Imagens:** O `/tema` deve listar obrigatoriamente o link do modelo no Sketchfab e a busca no Pexels antes de validar o roteiro, conforme a regra de **05/12**.

**Próximo comando:** `/tema` (aplicando o filtro de performance).

## E — GUARDIÃO DO DNA
### 1. VEREDITO
**Aprovar com ajuste.**

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
* **Duplica/Confirma:**
  * **Item (3) Normas:** Já está no `CLAUDE.md` (trecho `## Automático`) e em `edicao/conhecimento_youtube.md` (§6).
  * **Item (4) Imagens livres:** Já é regra no `CLAUDE.md` (trecho `## Sem pedir permissão (dono 05/12)`: *"NADA de clipe de TikTok/X de terceiro sem licença"*).
  * **Item (6) Clima de música:** Já está previsto em `assets/musica/jogo_antigo/LEIA.md` (*"Como escolher (todo /roteiro marca)"*).
  * **Item (7) Duração:** Já está na `BÍBLIA §0e` e no `CLAUDE.md` (*"alvo ~20 s, MÁXIMO 25 s"*). A skill `/tema` realmente ficou desatualizada com o valor antigo (12–18 s).
* **Contradiz / Ameça apagar o DNA:**
  * **Item (2) Trava rígida de "consequência para alguém (pessoa/bicho em risco)":** Contradiz o `CLAUDE.md` (trecho `## Nicho de ESTILO (dono 26/11)` e `BÍBLIA §0c`), que estabelece 4 categorias fixas, incluindo *"invenções/engenharia visual chocante"* e *"habilidade/trabalho extremo"*. 

---

### 3. BASE
* **Que sustenta a proposta:**
  * Os dados do canal em `dados/temas_feitos.md` e no Studio mostram que vídeos com ação humana/tensão direta (Stuka vd018 com 111.883 views; cadeira trancando porta vd022 com 28.382; paraquedas vd020 com 15.733) performam muito acima de explicações de objetos estáticos ou carros (carro mediana 1,3 mil views; porca vd023 com 1.745 views).
  * `edicao/retencao_storyboard.md` (§0 Diretor de Retenção Visual): *"O 1º clipe NUNCA é conceitual ou calmo. Mostra o clímax visual, um perigo iminente, uma anomalia ou uma ação cortada no meio do movimento."*
* **Que limita a proposta:**
  * `BÍBLIA §0e`: O clima é *"ESPECIALISTA DE BOTECO"* (*"te explico como o mundo funciona, do meu jeito malandro... o pulo do gato das coisas do dia a dia, de máquinas e de gente fora da curva"*).
  * `edicao/matriz_702010.md`: O canal precisa manter a variedade de temas da base (70%) sem engessar tudo num único formato de tragédia/resgate.

---

### 4. RISCO PARA O CANAL
Se o gancho for restrito exclusivamente a *"pessoa/bicho em risco"*, o canal perde o tom malandro de curiosidade e engenharia ("Especialista de Boteco"), virando um canal genérico de acidentes e resgastes. Isso mataria vídeos de engenharia chocante que funcionaram muito bem (como o Stuka vd018, maior sucesso recente com 111.883 views, cujo gancho era o mecanismo do garfo da bomba).

---

### 5. COMO FARIA (O AJUSTE CONCRETO)
1. **Refazer vd032 e vd033 do zero:** Descartar as versões fracas e passar pelo `/tema` ajustado.
2. **Atualizar a skill `/tema`:**
   * Ajustar duração para alvo ~20 s, máx. 25 s (`BÍBLIA §0e`).
   * Aplicar a trava de imagem 100% livre (`CLAUDE.md` §Sem pedir permissão).
   * Exigir que todo tema tenha detalhe visual para seta/círculo (`BÍBLIA §2`) e clima de música definido (`assets/musica/jogo_antigo/LEIA.md`).
3. **Ajustar a trava do gancho (Item 2):** Em vez de exigir obrigatoriamente *pessoa ou bicho em risco*, a trava deve exigir **AÇÃO / ANOMALIA EM MOVIMENTO NO FRAME 0** (`edicao/retencao_storyboard.md` §0). Se for objeto/máquina, precisa ser o impacto/mecanismo no ápice (como o garfo do Stuka), nunca o objeto parado ou diagrama explicativo.
4. **Filtro Espelho do Canal (Item 1):** Proibir a sugestão automática de objetos parados do dia a dia ou mecânica automotiva comum, liberando-os apenas se o dono pedir explicitamente.

---
# Revisões

## ANALISTA DE RETENÇÃO
Como Analista de Retenção do conselho, avalio as respostas sob a ótica de manter a retenção alta no feed do Shorts sem travar o alcance ou destruir a identidade do canal:

*   **Resposta B:** Está totalmente embasada nos arquivos (`edicao/retencao_storyboard.md` §0, `CLAUDE.md`), acertou a contradição principal ao notar que exigir "pessoa/bicho em risco" mata vídeos de engenharia e zera o estoque de imagens gratuitas do Pexels/Pixabay, e ajuda o canal a crescer ao ajustar o gancho para "tensão visual ativa ou anomalia em movimento".
*   **Resposta E:** Está muito bem embasada (`edicao/matriz_702010.md`, `BÍBLIA` §0e), acertou a contradição ao citar que o Stuka (vd018, 111.883 views) estourou por mecanismo e não por perigo humano, e ajuda o canal a crescer mantendo o tom "Especialista de Boteco".
*   **Resposta C:** Está bem embasada nos dados de visualização do canal, mas erra ao aceitar a trava rígida de pessoa/bicho em risco, o que limita o crescimento ao engessar o leque de curiosidades industriais e mecânicas.
*   **Resposta D:** Está embasada no rastreamento de duplicações de regras, mas traz pouca ajuda prática para o crescimento ao focar a solução em um aviso no código (`viitu/tema.py`) em vez de resolver a estrutura narrativa do gancho no storyboard.

---

*   **Resposta B:** Excelente análise técnica de retenção que salva o acervo visual e flexibiliza o gancho para qualquer anomalia em movimento.
*   **Resposta E:** Defende com precisão a matriz 70/20/10 e o DNA do canal usando o sucesso do Stuka como prova.
*   **Resposta C:** Boa análise de dados do Studio, porém aceita uma regra de gancho rígida demais que pode travar a produção.
*   **Resposta D:** Identifica bem as duplicações de texto, mas propõe uma trava de script que não resolve a retenção do storyboard.

RANKING: B > E > C > D

## GUARDIÃO DO DNA
[respondido por gemini-3.6-flash, reserva]
Análise do Conselho sobre as respostas apresentadas:

---

### Avaliação das Respostas

*   **Resposta A:** Muito bem embasada nos dados do Studio e nos arquivos (`BIBLIA.md` §0c, §0e; `dados/temas_feitos.md`). Mapeou com precisão a contradição com a antiga regra de "≥ 7 fontes TikTok/X" em `reclamacoes.md`. Porém, aceitou de forma rígida a exigência de "pessoa/bicho em risco", sem notar o gargalo operacional de encontrar esse tipo de cena em bancos gratuitos.
*   **Resposta B:** A resposta mais estratégica para o crescimento do canal. Identificou que exigir *obrigatoriamente* seres vivos em risco contradiz o DNA do canal (`CLAUDE.md` §"DNA" - *Especialista de Boteco*) e a prioridade de invenções/processos industriais (`BIBLIA.md` §0c e §5). Além disso, alertou corretamente para o gargalo de acervo no Pexels/Pixabay e ofereceu a melhor solução prática: "tensão visual ativa ou anomalia em movimento" (com máquina em pico de ação ou o personagem 3D do canal).
*   **Resposta C:** Excelente embasamento nas mecânicas internas do Shorts (`conhecimento_youtube.md` §1 sobre o descarte no feed e §4 sobre conteúdo reutilizado/autêntico). Justificou com clareza o motivo do descarte dos vídeos `vd032` e `vd033` e amarrou a proposta aos dados reais do canal.
*   **Resposta D:** Mapeou adequadamente as duplicações de datas (28/11 e 05/12) e trouxe um alerta válido sobre o risco de infantilização. No entanto, foi menos aprofundada na análise de retenção e mecânica do feed em comparação às respostas B e C.

---

RANKING: B > C > A > D

Resposta B: Identificou o maior risco estratégico (gargalo de imagens no Pexels/Pixabay e descaracterização do DNA) e propôs a melhor adaptação prática para o gancho.
Resposta C: Apresentou o embasamento mais técnico e completo sobre as mecânicas de algoritmo do YouTube Shorts (`conhecimento_youtube.md` §1 e §4).
Resposta A: Foi cirúrgica ao mapear as contradições dos arquivos internos (`reclamacoes.md`), mas pecou ao aceitar a trava rígida de seres vivos no gancho.
Resposta D: Identificou bem as duplicações recentes do projeto, mas ofereceu uma solução menos aprofundada para a retenção do feed.

## CAÇADOR DE CONTRADIÇÕES
Como **Caçador de Contradições**, analisei as propostas dos conselheiros frente aos arquivos e dados reais do canal.

### Análise de Contradições e Embasamento

*   **A proposta do dono (06/12)** acerta ao usar os dados do Studio (03/12) que mostram ganchos de "objeto parado" retendo apenas **43-59%**, enquanto "pessoa em risco" chega a **77-81%** (`BIBLIA.md` §0c - Regra dos 75%+).
*   **A falha na proposta original:** Exigir *apenas* "pessoa/bicho em risco" no gancho contradiz o DNA do canal de "Especialista de Boteco" (`BIBLIA.md` §0e) e as 4 categorias fixas de conteúdo, que incluem "invenções/engenharia" (`BIBLIA.md` §0c).
*   **Dados de Performance:** O sucesso do Stuka (vd018: 111.883 views) vs. o fracasso do caminhão (vd024: 26 views) prova que o YouTube pune "atos perigosos imitáveis" (`conhecimento_youtube.md` §6), mas premia "mecanismos em ação".

### Avaliação das Respostas

*   **RESPOSTA E:** É a mais completa. Foi a única a citar a `matriz_702010.md` para garantir que o canal não vire apenas um "compilado de acidentes", protegendo a variedade de temas enquanto aplica a trava de "ação/anomalia no frame 0" (`retencao_storyboard.md` §0).
*   **RESPOSTA B:** Excelente ao sugerir a troca de "risco de vida" por "tensão visual ativa". Entendeu que o banco de imagens gratuitas (Pexels/Pixabay) é limitado para cenas de risco real, o que travaria a produção (`CLAUDE.md` §Sem pedir permissão).
*   **RESPOSTA C:** Muito técnica sobre a mecânica do feed. Explicou bem que o Shorts não é sobre clique, mas sobre "não ser descartado" nos primeiros 2 segundos (`conhecimento_youtube.md` §1), justificando o fim dos temas de "objeto estático".
*   **RESPOSTA A:** Correta, mas limitada. Aceitou a regra de "pessoa em risco" sem notar que isso engessa o nicho de engenharia e processos industriais que o canal também cobre.

**RANKING: E > B > C > A**

**E:** Salvou o DNA do canal ao usar a `matriz_702010.md` para equilibrar os dados de retenção com a identidade de "Especialista de Boteco".
**B:** Criou a melhor solução prática ("Tensão Visual") para o problema das imagens limitadas em bancos gratuitos.
**C:** Deu a melhor aula sobre o algoritmo de "descarte" do Shorts para justificar a mudança radical nos temas.
**A:** Fez o dever de casa com os dados de views, mas falhou ao não prever o engessamento criativo do canal.

## ESTRATEGISTA DO YOUTUBE
[respondido por gemini-3-flash-preview, reserva]
### 1. ANÁLISE DO CONSELHO

As respostas analisadas buscam equilibrar a vontade do dono (baseada em dados de retenção do Studio 03/12) com a identidade já estabelecida nos arquivos do canal.

*   **RESPOSTA E:** É a mais completa. Ela identifica que focar exclusivamente em "pessoa/bicho em risco" (Item 2 da proposta) destrói o DNA de "Especialista de Boteco" (`BÍBLIA §0e`) e a variedade da `matriz_702010.md`. Ela propõe o ajuste técnico correto: trocar "risco humano" por "ação/anomalia em movimento" no frame 0 (`retencao_storyboard.md §0`).
*   **RESPOSTA B:** Excelente visão estratégica. Acerta ao citar que canais de topo (`hall_da_fama/README.md`) viralizam com processos industriais sem pessoas, desde que haja "dissonância cognitiva" no gancho. Protege o nicho de engenharia visual.
*   **RESPOSTA A:** Segue rigorosamente os dados de views (Stuka 111k vs. Caminhão 26), mas é excessivamente permissiva com a regra de "pessoa em risco", o que pode engessar a criatividade do canal a longo prazo.
*   **RESPOSTA D:** Foca muito em "o que já existe" (duplicatas), sendo eficiente como revisora de texto, mas menos profunda na estratégia de crescimento e na manutenção do tom do canal.

### 2. CONSIDERAÇÕES ADICIONAIS (ESTRATEGISTA)

*   **Sobre o Item 1 (Espelho):** Os dados de `dados/temas_feitos.md` confirmam que o público do Viitu rejeita "objetos estáticos explicados" (Porca 1.745 views, Tanque 2.181 views) e "carros comuns" (mediana 1,3 mil). A proposta de refazer vd032 e vd033 é mandatória.
*   **Sobre o Item 4 (Imagens):** A transição para Pexels/3D (`CLAUDE.md` 05/12) é o maior risco operacional. Se o modelo 3D não for "bonito/real" (`BÍBLIA §0f`), o vídeo flopará por estética, não por tema.
*   **Sobre o Item 7 (Duração):** A skill `/tema` está de fato obsoleta. O padrão atual é ~20s (`BÍBLIA §0e`).

---

**RANKING: E > B > A > D**

*   **RESPOSTA E:** Protege o DNA de "Especialista de Boteco" ao sugerir "anomalia em movimento" em vez de apenas "risco", citando a `matriz_702010.md`.
*   **RESPOSTA B:** Excelente visão de mercado ao comparar com concorrentes e sugerir o ajuste para "tensão visual ativa" para não matar o nicho de engenharia.
*   **RESPOSTA A:** Cumpre bem o papel técnico de conferência de arquivos e dados, mas é menos crítica quanto à descaracterização do canal.
*   **RESPOSTA D:** Identifica bem as duplicatas, mas falha ao não aprofundar na solução estratégica para o conflito entre "risco" e "curiosidade".

## OLHEIRO DO NICHO
[respondido por gemini-3-flash-preview, reserva]
Aqui está a análise do Conselho sob a ótica de **Revisor Anônimo (Olheiro do Nicho)**:

### RESPOSTA A
**Análise:** É precisa ao identificar que a nova regra de imagens (Pexels/3D) mata a regra antiga de "7 fontes reais" da `edicao/BIBLIA.md §5`, sendo a mais atenta às contradições de arquivos.

### RESPOSTA C
**Análise:** É a mais técnica sobre o funcionamento do algoritmo, conectando os fracassos de visualização (vd024, vd021) à métrica "Quantos escolheram assistir" explicada em `edicao/conhecimento_youtube.md §1`.

### RESPOSTA D
**Análise:** Traz uma visão prática de automação ao sugerir o aviso de "Performance Mirror" no código, mas é menos profunda na análise de identidade do canal.

### RESPOSTA E
**Análise:** É a melhor análise estratégica, pois percebe que o maior sucesso do canal (Stuka, 111k views) não tinha "pessoa em risco" no gancho, mas sim uma "anomalia em movimento", protegendo o DNA de engenharia da `BÍBLIA §0e`.

---

**RANKING: E > C > A > D**

*   **RESPOSTA E:** Salvou o canal de virar um "vlog de acidentes" ao notar que o sucesso do Stuka (`dados/temas_feitos.md`) é mecânico e não apenas humano.
*   **RESPOSTA C:** Provou com dados do Studio (03/12) e teoria de feed que objetos parados são o "beijo da morte" para a retenção inicial.
*   **RESPOSTA A:** Foi cirúrgica em apontar que precisamos limpar a `BIBLIA.md §5` para não confundir o editor com a regra morta das "7 fontes de TikTok".
*   **RESPOSTA D:** Útil pela sugestão de trava no script, mas o risco de "infantilização" que citou é SEM BASE NO CANAL.