# Conselho do canal — 11/12/2026 14:18

**Proposta do dono:** Dono (vd042, 11/12): o vídeo dos pombos saiu com gancho fraco (pombo parado), 3D mal enquadrado, balões longe da legenda, cenário ruim e boné do personagem liso. Proposta: (1) separar em etapa própria, com revisão, a ESCOLHA DO ÂNGULO/tema, estudando o tema a fundo antes do roteiro; (2) criar antes de animar um ROTEIRO DE CÂMERA (storyboard 3D) por cena: o que a câmera faz (recuar, ir para outro objeto, zoom, desfoque) acompanhando a frase, com a consequência que a voz conta acontecendo na tela e as coisas no MESMO cenário, simultâneas, como na porta giratória; (3) balões 3D sempre colados na legenda (mesma região da tela, com efeito de entrada), nunca soltos; (4) gancho = clipe real de alguém/bicho FAZENDO algo incomum, nunca bicho parado.

# DECISÃO DO PRESIDENTE

## Veredito
**APROVAR COM AJUSTE.** 

Sua proposta acerta em cheio nos erros de execução do vd042 (gancho parado, 3D sem movimento/consequência e boné sem marca). Porém, 3 dos 4 pontos **já são regras escritas na BÍBLIA do canal** e não foram cumpridas por falha do robô/processo. Não vamos criar etapas manuais no chat para não travar você que opera pelo celular; em vez disso, vamos colocar **travas automáticas no código** que barram o vídeo se o robô errar de novo. O único ajuste necessário é no balão 3D: ele não pode ficar no mesmo lugar da legenda amarela para não cobrir o texto.

---

## Contradições com o que já existe

*   **Duplicação — Escolha do ângulo antes do roteiro:**
    *   *Arquivo:* `edicao/BIBLIA.md` (§0g: *"ÂNGULO escolhido antes do roteiro (/tema): 5–8 Shorts do assunto"*) e `CLAUDE.md` (Fase 2).
    *   *Decisão:* Já é regra obrigatória. O comando `/tema` passará a exigir a lista dos concorrentes na tela antes de liberar a escrita do roteiro.
*   **Duplicação — Gancho em ação (bicho/pessoa em movimento):**
    *   *Arquivo:* `edicao/BIBLIA.md` (§0g: *"quadro 0 = pessoa/bicho/máquina FAZENDO a coisa, PERTO, no meio da ação (nunca plano aberto nem objeto parado)"*) e `CLAUDE.md`.
    *   *Decisão:* Já é regra. O robô errou no vd042 ao usar imagem parada. A trava `viitu.diretor` vai barrar a prévia se o frame 0 não tiver movimento.
*   **Duplicação — Roteiro de câmera e consequência na tela:**
    *   *Arquivo:* `edicao/BIBLIA.md` (§0f: *"CÂMERA INDEPENDENTE"*), `edicao/retencao_storyboard.md` (§3, coluna *"Movimento de câmera no 3D"*) e `edicao/reclamacoes.md` (#42: *"a consequência que a voz conta ACONTECE na tela antes do corte"*).
    *   *Decisão:* Já existia no storyboard. Tornaremos essa coluna preenchimento obrigatório para gerar a animação.
*   **Duplicação — Boné do personagem com a marca:**
    *   *Arquivo:* `edicao/BIBLIA.md` (§0f: *"ASSINATURA DO CANAL... VIITU SHORTS na FRENTE do capacete/boné... em todo 3D"*) e `CLAUDE.md`.
    *   *Decisão:* Regra descumprida no vd042. O script `Assinatura.tsx` será travado como obrigatório na nota do 3D (`viitu.animacao_nota`).
*   **Contradição Visual — Balão 3D colado na legenda:**
    *   *Arquivo:* `edicao/especificacao.json` (`"legenda_y": 560`) e `CLAUDE.md` (Visual).
    *   *Conflito:* A legenda amarela principal do canal é fixa na posição `Y: 560`. Colocar o balão 3D nessa mesma altura faz um texto cobrir o outro na tela do celular.
    *   *Decisão:* A legenda amarela continua em `Y: 560`. O balão 3D ficará na faixa de **`Y: 380 a 480` (logo acima da legenda)**, com animação de escala (pop) e som amarrado (`b1`/`b2`, `reclamacoes.md` #39).

---

## Base

*   **Queda nos primeiros 2 segundos (Gancho parado):** Dados reais do seu canal em `dados/desempenho.md` e `edicao/BIBLIA.md` (§0g) mostram que 6 de 8 vídeos medidos perderam de 22 a 39 pontos percentuais de retenção no frame 0 por falta de ação imediata. Há uma correlação direta (Spearman 0,81 em `BIBLIA.md` §0g) entre a retenção inicial e o total de views do vídeo.
*   **Dinamismo do 3D:** Em `edicao/BIBLIA.md` (§0f), o vd018 (Stuka), feito com 3D realista e movimentado, bateu 20 mil views em 5 h. Já o 3D estático/sem ambiente derrubou a retenção nos vd024, vd026 e vd034 (`edicao/reclamacoes.md` #35, #36 e #41).
*   **Padrão de virais (Fora do canal):** No arquivo `hall_da_fama/README.md`, 76% dos virais de curiosidades (13 de 17) usam ação no frame 0. Os canais *Zack D. Films* (`edicao/logica_editor.md` §6) e *Desmontando o Mundo* (`hall_da_fama/canais/desmontandoomundo.md`) usam câmera navegando em cenário contínuo.
*   **Regras do YouTube:** O algoritmo mede quantos escolheram assistir nos primeiros 2 segundos (`edicao/conhecimento_youtube.md` §1 e §2). Imagem parada aumenta a taxa de pessoas deslizando para o próximo vídeo.

---

## Como gravar

1.  **No comando `/tema`:** Exibir obrigatoriamente a comparação de 5 a 8 Shorts concorrentes e a escolha do ângulo antes de aprovar a ideia (`edicao/BIBLIA.md` §0g).
2.  **No `/roteiro` e `/clipes`:** Manter o storyboard de retenção em `projetos/<vd>/storyboard.md` (`edicao/retencao_storyboard.md` §3), obrigando o preenchimento da coluna `Movimento de Câmera 3D + Consequência Visual` por cena.
3.  **No 3D (`/animacao`):** Fixar a posição Y dos balões de fala em `Y: 380–480` no código do Remotion (acima da legenda amarela em `Y: 560`).
4.  **Nas travas automáticas (`viitu.diretor` e `viitu.animacao_nota`):** 
    *   Dar **❌ BARRA RENDER** se o frame 0 for um bicho/pessoa parado ou plano aberto.
    *   Dar **❌ BARRA RENDER** se o boné do personagem não contiver o componente `Assinatura.tsx` (`edicao/BIBLIA.md` §0f).

---

## Pergunta para o dono

1.  **Opção 1 (Recomendada):** Mantemos a legenda amarela no topo (`Y: 560`) e colocamos os balões de fala 3D um pouco acima dela (`Y: 380–480`), piscando com som pontual `pop`?
2.  **Opção 2:** Prefere que a legenda amarela desça para a parte inferior da tela nos vídeos que tiverem balão de fala 3D? *(Nota: pode encostar na área dos botões do Shorts).*

---

## Confiança
**ALTA.** A solução corrige as falhas reais apontadas no vd042 sem inventar burocracia manual, protege a retenção nos primeiros 2 segundos e respeita 100% o histórico de regras da BÍBLIA e os dados do Studio.

---
# Opiniões (anônimas na revisão)

## A — CAÇADOR DE CONTRADIÇÕES
[respondido por gemini-3.6-flash, reserva]
1. VEREDITO
**Aprovar com ajuste.** A proposta ataca erros reais de execução do vd042, mas 3 das 4 sugestões **já são regras escritas no canal** e foram desrespeitadas na produção. O ajuste é automatizar a checagem no código sem burocratizar o fluxo do celular.

---

2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA

- **Ângulo antes do roteiro (DUPLICAÇÃO):**
  - **Trecho duplicado:** `CLAUDE.md` ("ÂNGULO escolhido antes do roteiro olhando 5–8 Shorts do assunto") e `edicao/BIBLIA.md` (§0g: "ÂNGULO escolhido antes do roteiro (/tema): 5–8 Shorts do assunto, ângulo de cada um").
  - **Decisão:** Manter `BIBLIA §0g`. Não criar etapa manual nova; o script `/tema` deve exigir os links de referência antes de gerar o texto.

- **Gancho em ação / bicho em movimento (DUPLICAÇÃO):**
  - **Trecho duplicado:** `CLAUDE.md` ("quadro 0 = pessoa/bicho/máquina FAZENDO a coisa, PERTO, no meio da ação (nunca plano aberto nem objeto parado)") e `edicao/BIBLIA.md` (§0g: "(1) quadro 0 = pessoa/bicho/máquina FAZENDO a coisa... (nunca plano aberto, nunca objeto parado)").
  - **Decisão:** Manter `BIBLIA §0g`. No vd042 a regra foi violada pelo processo, não por falta de regra.

- **Roteiro de câmera / 3D simultâneo / Consequência (DUPLICAÇÃO):**
  - **Trecho duplicado:** `CLAUDE.md` ("Câmera independente (dono 07/12)... recua revelando a escala ou mergulha no detalhe"), `edicao/BIBLIA.md` (§0f: "CÂMERA INDEPENDENTE"), `edicao/retencao_storyboard.md` (§3, coluna "Movimento de câmera no 3D") e `edicao/reclamacoes.md` (#42: "a consequência que a voz conta ACONTECE na tela antes do corte").
  - **Decisão:** Manter `retencao_storyboard.md §3` e `BIBLIA §0f`. O storyboard já tem a coluna de câmera; ela só precisa ser preenchida obrigatoriamente.

- **Balões colados na legenda (CONTRADIÇÃO DE VISUAL):**
  - **Trecho que contradiz:** `CLAUDE.md` e `edicao/especificacao.json` ("legenda... terço superior (legenda_y: 560)") e `edicao/reclamacoes.md` (#34: zona morta do YouTube no rodapé).
  - **Conflito:** Colar o balão 3D exatamente na mesma região da legenda (`legenda_y: 560`) faz um texto cobrir o outro.
  - **Decisão (qual fica):** Fica a legenda principal amarela no terço superior (`y: 560`). O balão 3D deve entrar no **terço médio (logo abaixo da legenda, entre `y: 650` e `y: 850`)**, com animação de escala/entrada e som preso ao evento (`reclamacoes.md #39, #40`).

- **Boné sem logo no 3D (DESCUMPRIMENTO DE REGRA):**
  - **Trecho desrespeitado:** `CLAUDE.md` ("ASSINATURA (dono 06/12): 'VIITU SHORTS' na frente do capacete/boné... em todo 3D") e `edicao/BIBLIA.md` (§0f: "ASSINATURA DO CANAL... em TODO 3D com o personagem").
  - **Decisão:** Manter `BIBLIA §0f`. O código `Assinatura.tsx` falhou ou foi ignorado no render do vd042.

---

3. BASE

- `edicao/BIBLIA.md` (§0f e §0g): regram 3D bonito, assinatura no boné, câmera independente e gancho em ação no quadro 0.
- `edicao/reclamacoes.md` (#34, #41, #42): exigem zona útil livre, corte na consequência e câmera em movimento afiado.
- `edicao/retencao_storyboard.md` (§3): define a tabela do storyboard com a coluna de movimento de câmera no 3D.
- `edicao/especificacao.json`: fixa a posição vertical da legenda amarela em `y: 560`.

---

4. RISCO PARA O CANAL

- **Burocracia operacional:** Criar mais etapas manuais de conversa deixa a produção lenta no celular, quando o problema real foi o script não aplicar as travas que já existem.
- **Poluição visual:** Balão 3D colocado na mesma coordenada Y da legenda amarela deixa a leitura impossível no celular.

---

5. COMO FARIA

1. **Travar o `/tema`:** O comando só avança para `/roteiro` se o arquivo indicar a lista de 3 a 5 Shorts de referência e o ângulo escolhido (`BIBLIA §0g`).
2. **Exigir a coluna de câmera no `/animacao`:** Bloquear a geração do 3D se a coluna `Movimento de câmera no 3D` em `storyboard.md` estiver vazia.
3. **Ajustar posicionamento de balão 3D:** Fixar no Remotion que todo balão de fala 3D é renderizado em `y: 700` (abaixo da legenda das palavras e acima do centro da ação).
4. **Travar assinatura e movimento no lint:** Adicionar no `viitu.animacao_nota` um teste de presença da `Assinatura.tsx` (boné/capacete) no render final; se ausente, nota 0 e barra o render.

## B — ANALISTA DE RETENÇÃO
1. VEREDITO:
**Aprovar com ajuste** (as medidas combatem a queda de retenção no gancho e no bloco 3D, mas 3 dos 4 pontos já existem nas regras da Fase 2 e só precisam virar travas impeditivas antes de gerar áudio e render).

2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA:
- **Duplica** `CLAUDE.md` ("Ângulo escolhido antes do roteiro") e `BIBLIA.md` (§0g: "ÂNGULO escolhido antes do roteiro (/tema): 5–8 Shorts do assunto").
- **Duplica** `CLAUDE.md` e `BIBLIA.md` (§0g: "quadro 0 = pessoa/bicho/máquina FAZENDO a coisa, PERTO, no meio da ação (nunca plano aberto nem objeto parado)").
- **Duplica** `BIBLIA.md` (§0f: "CÂMERA INDEPENDENTE... Movimento escolhido CENA A CENA"), `retencao_storyboard.md` (§3: coluna "Movimento de câmera no 3D") e `reclamacoes.md` (#42: "a consequência que a voz conta ACONTECE na tela antes do corte").
- **Contradiz parcialmente** a posição da legenda em `especificacao.json` ("legenda_y": 560, terço superior). Colar o balão 3D grudado na legenda sem calcular o espaço pode cobrir a ação do personagem ou gerar alerta no `viitu.diretor` ("balão fora da cena ou sem tempo de leitura", `CLAUDE.md`).

3. BASE:
- **Queda no início (0–2 s):** `BIBLIA.md` (§0g) e `dados/desempenho.md` mostram que 6 de 8 vídeos medidos perdem de 22 a 39 pontos percentuais nos primeiros 2 segundos quando não há ação imediata no frame 0.
- **Início da curva vs. Views:** `BIBLIA.md` (§0g) aponta correlação Spearman de 0,81 (n=8) entre a retenção inicial do vídeo e o total de visualizações.
- **Qualidade e dinamismo do 3D:** `BIBLIA.md` (§0f) registra que o 3D bem-feito do vd018 (Stuka) alcançou 20 mil views em 5 h (print do Studio), enquanto 3D estático ou mal enquadrado derrubou a retenção nos vd024, vd026 e vd034 (`reclamacoes.md` #35, #36 e #41).
- **Assinatura do boné:** `CLAUDE.md` ("Assinatura: VIITU SHORTS na frente do capacete/boné... Assinatura.tsx") e `BIBLIA.md` (§0f, trava R19). Boné liso é falha de execução de código existente.

4. RISCO PARA O CANAL:
- **Perda de tráfego inicial:** Iniciar o Short com animal ou objeto parado faz o espectador deslizar no feed, acionando a queda de até 39 pontos na retenção (`BIBLIA.md` §0g).
- **Abandono no meio:** 3D sem rotação de câmera ou sem a consequência visual da frase faz o espectador perder o interesse cognitivo durante os 6–10 s de explicação (`reclamacoes.md` #3, #35 e #42).
- **Poluição visual:** Balão 3D posicionado em cima da legenda amarela de 1 palavra inviabiliza a leitura na TV (30% do público, `CLAUDE.md`).

5. COMO FARIA (ajuste concreto):
- **Ângulo antes do roteiro:** Travar a execução do `/roteiro` exigindo o bloco `## Ângulos concorrentes` (5 a 8 Shorts analisados) vindo do `/tema` (`BIBLIA.md` §0g).
- **Roteiro de câmera 3D:** Na tabela do `storyboard.md` (`retencao_storyboard.md` §3), tornar obrigatório o preenchimento das colunas "Movimento de Câmera 3D" e "Consequência na Tela" antes de liberar o comando `/animacao`.
- **Assinatura automática:** Garantir que o script `Assinatura.tsx` seja chamado no componente do personagem sem opção de bypass manual (trava R19, `BIBLIA.md` §0f).
- **Balões 3D:** Fixar o balão 3D na camada imediatamente acima da legenda (y entre 380 e 480, `especificacao.json`), surgindo com animação de escala (0,15 s) e som pontual amarrado à fala (`reclamacoes.md` #39).

## C — ESTRATEGISTA DO YOUTUBE
### 1. VEREDITO
**Aprovar com ajuste:** incorporar o roteiro de câmera 3D e a trava de balão colado à legenda dentro dos comandos já existentes (`/tema`, `/animacao` e `viitu.diretor`), sem criar mensagens extras de aprovação para não travar o dono que opera pelo celular.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA

* **DUPLICA:**
  * **Estudo de ângulo antes do roteiro:** Já exigido na Fase 2 em `edicao/BIBLIA.md` (§0g) e `CLAUDE.md` (*"ÂNGULO escolhido antes do roteiro olhando 5–8 Shorts do assunto"*).
  * **Gancho em ação (sem bicho/objeto parado):** Já exigido em `edicao/BIBLIA.md` (§0g, *"quadro 0 = pessoa/bicho/máquina FAZENDO a coisa, PERTO... nunca objeto parado"*) e `CLAUDE.md`.
  * **Câmera 3D viva e consequência na tela:** Já exigido em `edicao/BIBLIA.md` (§0f, *"Câmera independente"*) e `edicao/reclamacoes.md` (#42, *"a consequência que a voz conta ACONTECE na tela antes do corte"*).

* **CONTRADIZ / AJUSTA:**
  * **Posição dos balões 3D:** A legenda do canal fica fixa no terço superior (`legenda_y: 560`, `edicao/especificacao.json`). Colar o balão 3D na legenda exige que ele fique nessa mesma região superior sem cobrir o texto nem invadir a zona morta da interface do YouTube (`edicao/retencao_storyboard.md` §0a, rodapé >72% e lateral direita >85%).

---

### 3. BASE

* **DADOS DO CANAL:** No Studio (`edicao/BIBLIA.md` §0g e `dados/desempenho.md`), 6 de 8 vídeos perderam de 22 a 39 pontos de retenção nos primeiros 2 segundos por falta de ação imediata perto da tela. No vd034 (`edicao/reclamacoes.md` #41), drone parado teve que ser substituído por imagem de aflição em movimento.
* **ESTRATÉGIA DO YOUTUBE (OFICIAL):** No Shorts, o usuário não clica: o vídeo é entregue no feed e ele decide em < 2 s se assiste ou desliza (`edicao/conhecimento_youtube.md` §1, fonte *TechCrunch/YouTube*). A métrica *"Quantos escolheram assistir"* cai quando o frame 0 tem elementos parados, reduzindo as visualizações engajadas (`edicao/conhecimento_youtube.md` §2).
* **PESQUISA / Hall da Fama (TERCEIROS):** 76% dos virais analisados usam ação imediata + marcação no frame 0 (`hall_da_fama/README.md`).

---

### 4. RISCO PARA O CANAL

* **Alcance no Feed:** **ALTO BENEFÍCIO.** Tirar bichos/objetos parados do frame 0 reduz o deslize inicial (swipe away) e eleva a taxa *"Quantos escolheram assistir"* (`edicao/conhecimento_youtube.md` §1, OFICIAL).
* **Risco de Política / Monetização:** **ZERO RISCO.** 3D próprio com cenário único e narração autoral reforça a "originalidade substancial" exigida pela política de Conteúdo Inautêntico/Reutilizado (`edicao/conhecimento_youtube.md` §4, OFICIAL).
* **Risco Operacional (Dono no celular):** **MÉDIO (se mal implementado).** Se a criação do roteiro de câmera exigir trocas manuais de mensagem no chat antes de animar, viola a regra de fluxo rápido pelo celular (`CLAUDE.md`, *"sem pedir permissão / um passo por vez"*).

---

### 5. COMO FARIA (AJUSTE CONCRETO)

1. **No `/tema` (Ângulo):** A saída do `/tema` passa a exibir obrigatoriamente o bloco "Ângulo Escolhido" comparando os 5–8 Shorts concorrentes antes de gerar o roteiro (`edicao/BIBLIA.md` §0g).
2. **No `/animacao` (Roteiro de Câmera 3D):** Antes de compor a cena 3D, o script gera o quadro de câmera no `storyboard.md` (`edicao/retencao_storyboard.md` §3), definindo:
   * Cenário único contínuo (objetos simultâneos na mesma cena).
   * Movimento de câmera por cena (ex.: recuo revelando a escala ou mergulho no detalhe).
   * Consequência visual disparada antes do corte (ex.: bomba atingindo o chão, trava disparando).
3. **Balões 3D:** Posicioná-los sempre no terço superior (alinhados em $y \approx 560$), com entrada animada (pop/escala + efeito sonoro `pop_marca`, `edicao/reclamacoes.md` #39) e permanência mínima de 1,2 s.
4. **Trava Automática (`viitu.diretor` / `viitu.retencao`):** Adicionar checagem automática que barra o render (❌) se o frame 0 contiver imagem/modelo estático sem vetor de movimento ou se o balão 3D estiver fora do terço superior / cobrindo a legenda.

## D — OLHEIRO DO NICHO
### 1. VEREDITO
**Aprovar com ajuste.** A proposta alinha o Viitu diretamente com os canais que mais faturam views no nicho (*Zack D. Films* e *GeneralTV*), mas precisa de trava técnica para não colidir o balão 3D com a legenda da marca.

---

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
* **NADA CONTRADIZ.**
* **DUPLICA 3 REGRAS QUE JÁ EXISTIAM E FORAM DESCUMPRIDAS NO vd042:**
  1. **Gancho com clipe real em ação:** Duplica a BÍBLIA §0g (*"quadro 0 = pessoa/bicho/máquina FAZENDO a coisa, PERTO, no meio da ação (nunca plano aberto nem objeto parado)"*).
  2. **Ângulo antes do roteiro:** Duplica a BÍBLIA §0g (*"ÂNGULO escolhido antes do roteiro olhando 5–8 Shorts do assunto..."*).
  3. **Câmera e consequência na tela:** Duplica a BÍBLIA §0f (*"CÂMERA INDEPENDENTE"*, *"3D COM VIDA"*) e o arquivo `edicao/reclamacoes.md` (#42 — *"a consequência que a voz conta ACONTECE na tela antes do corte"*).

---

### 3. BASE (O Olheiro do Nicho)
* **O que os canais que estouram fazem:**
  * **Gancho em ação pura (0s):** 76% (13 de 17) dos vídeos do Hall da Fama usam seta e ação imediata no frame 0 (`hall_da_fama/README.md`). O *KSO Descobre* (8,3 mi views, `hall_da_fama/README.md`) e *A vida é uma maravilha* (13,5 mi views) só usam ganchos de ação visual imediata, nunca bicho/objeto parado.
  * **3D continuo no mesmo cenário:** *Desmontando o Mundo* (mediana de 3,6 mi views, `hall_da_fama/canais/desmontandoomundo.md`) e *Zack D. Films* (mediana de 7,6 mi views, `edicao/logica_editor.md` §6) mantêm a câmera navegando dentro de um único cenário realista com múltiplos elementos acontecendo ao mesmo tempo.
  * **Foco do olho (Balão/Legenda):** 16 de 17 vídeos do Hall usam legendas e textos concentrados em uma única zona visual para não dispersar a atenção (`hall_da_fama/README.md`).
* **Aproximação vs. Perda de Identidade:** A proposta aproxima o Viitu dos canais globais de topo (*Zack D. Films*). Aonde copiar seria **perder identidade**: se o 3D virar uma aula técnica "fria" e bonitinha igual o *Desmontando o Mundo*, apagando o tom **"Especialista de Boteco"** (humor adulto, comparações pop exageradas; BÍBLIA §0e).

---

### 4. RISCO PARA O CANAL
1. **Poluição Visual:** Se o balão 3D for para a mesma região da legenda sem gabarito, vai cobrir a legenda amarela com anel azul (paleta da marca, `edicao/especificacao.json`, `legenda_y`: 560).
2. **Gargalo de Produção:** Escrever código 3D do zero para cada câmera sem usar os moldes já validados (`remotion/src/animacoes/`) pode travar o fluxo rápido operacional pelo celular (CLAUDE.md).

---

### 5. COMO FARIA (O Ajuste Concreto)
1. **Trava de Ângulo e Quadro 0 (`/tema`):** O `/tema` só avança se listar 3 opções de clipes reais de ação para o frame 0 (provando que o bicho/pessoa está *fazendo* a coisa).
2. **Storyboard de Câmera 3D (`/roteiro`):** Incluir obrigatoriamente a coluna `"Movimento de Câmera 3D"` na tabela de storyboard (`edicao/retencao_storyboard.md` §3), definindo antes de codar: (a) trajeto da câmera, (b) evento que acontece na tela, (c) elementos simultâneos no mesmo cenário.
3. **Zona Segura dos Balões (`/animacao`):** Travar a posição Y dos balões 3D no terço médio superior (Y: 350px a 450px), mantendo-os colados visualmente à narração, mas exatamente **acima** da legenda de 1 palavra (Y: 560px em `especificacao.json`), garantindo leitura sem poluição.

## E — GUARDIÃO DO DNA
**1. VEREDITO:**
Aprovar com ajuste. A proposta corrige desvios do vd042 e reforça o DNA, mas a criação de uma "nova etapa" deve ser integrada ao fluxo atual para não gerar burocracia.

---

**2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA:**
* **Duplica (já é regra, foi descumprida no vd042):**
  * *Ângulo antes do roteiro:* `CLAUDE.md` (FASE 2) e `edicao/BIBLIA.md` (§0g: "ÂNGULO escolhido antes do roteiro olhando 5–8 Shorts do assunto").
  * *Gancho em ação (nunca bicho parado):* `CLAUDE.md` (FASE 2) e `edicao/BIBLIA.md` (§0g: "quadro 0 = pessoa/bicho/máquina FAZENDO a coisa, PERTO, no meio da ação (nunca plano aberto nem objeto parado)").
  * *Consequência na tela:* `edicao/reclamacoes.md` (#42: "a consequência que a voz conta ACONTECE na tela antes do corte").
  * *Boné/capacete assinado:* `edicao/BIBLIA.md` (§0f: "VIITU SHORTS na FRENTE do capacete/boné... em todo 3D").
* **Contradiz parcialmente:**
  * Travar balões 3D "sempre colados na legenda" pode poluir o visual se a legenda estiver no terço superior (`edicao/especificacao.json`, `legenda_y: 560`), cobrindo o rosto do personagem ou a ação central.

---

**3. BASE:**
* **Gancho vivo:** `CLAUDE.md` e `edicao/BIBLIA.md` (§0g) exigem o frame 0 em ação curta e perto.
* **Câmera 3D e Cenário:** `edicao/BIBLIA.md` (§0f: "CÂMERA INDEPENDENTE", "REAÇÃO EM CADEIA") e `edicao/retencao_storyboard.md` (§3, coluna de movimento de câmera no 3D).
* **Consequência da narração:** `edicao/reclamacoes.md` (#42, caso vd035 das bombas).
* **Balões 3D:** `edicao/reclamacoes.md` (#39 e #40: balões precisam de tempo ≥ 1,2 s e som amarrado `b1`, `b2`).
* **Assinatura do personagem:** `edicao/BIBLIA.md` (§0f, `Assinatura.tsx`).

---

**4. RISCO PARA O CANAL:**
* **Perda de velocidade:** Criar um "roteiro de câmera" como etapa separada em texto pode travar a operação simples pelo celular (`CLAUDE.md`).
* **Poluição visual:** Balões colados na legenda amarela com anel azul (`CLAUDE.md`, Visual) podem disputar a atenção do espectador e esconder a ação principal do 3D.

---

**5. COMO FARIA:**
1. **Ângulo no `/tema`:** Manter a trava no `/tema` obrigando a listar os 5–8 vídeos de concorrentes e o ângulo antes de gerar a primeira linha do roteiro (`edicao/BIBLIA.md` §0g).
2. **Storyboard 3D Integrado:** Em vez de uma etapa nova, estender a tabela do `storyboard.md` (`edicao/retencao_storyboard.md` §3) na skill `/clipes` e `/animacao`, incluindo a coluna obrigatória: `[Ângulo de Câmera + Ação/Consequência em Tela]`.
3. **Balões de 3D:** Posicionar os balões 3D na faixa intermediária (logo abaixo da legenda, sem cobrir o personagem), com efeito de escala (pop) + som `b1` sincronizado (`edicao/reclamacoes.md` #39/#40).
4. **Trava Automática:** O script `viitu.animacao_nota` e a prévia (`viitu.diretor`) devem dar **❌ BARRA RENDER** se o gancho tiver imagem estática ou se o 3D não carregar o `Assinatura.tsx` no boné/capacete (`edicao/BIBLIA.md` §0f).

Próximo comando sugerido pelo fluxo: `/tema` (ou `/roteiro` para o próximo vídeo).

---
# Revisões

## ANALISTA DE RETENÇÃO
Aqui está a avaliação técnica das 4 respostas sob a ótica de **Análise de Retenção e Operação Mobile**:

---

### AVALIAÇÃO DAS RESPOSTAS

* **RESPOSTA A:**
  * **Embasamento:** Excelente e 100% ancorado nos arquivos (`BIBLIA.md` §0f/§0g, `CLAUDE.md`, `reclamacoes.md` #34/#39-#42, `especificacao.json`).
  * **Análise de retenção e fluxo:** Acertou ao identificar que 3 das 4 propostas do dono já eram regras existentes e que o problema foi falha de execução/processo. Detectou com precisão cirúrgica a sobreposição de layout no canvas (legenda em `y: 560` vs. balão no mesmo ponto) e propôs solução automatizada no código/lint sem criar burocracia manual no celular.

* **RESPOSTA C:**
  * **Embasamento:** Muito forte, fundamentado em dados do Studio (`BIBLIA.md` §0g, `dados/desempenho.md`), regras oficiais do Shorts (`conhecimento_youtube.md` §1, §2, §4) e benchmarks (`hall_da_fama/README.md`).
  * **Análise de retenção e fluxo:** Trouxe ótima justificativa de retenção (queda nos primeiros 2s), mas errou no ajuste técnico ao propor posicionar o balão 3D em $y \approx 560$, exatamente sobre a legenda fixa amarela (`especificacao.json`).

* **RESPOSTA D:**
  * **Embasamento:** Forte no olheiro de nicho e benchmarks externos (`hall_da_fama/README.md`, `hall_da_fama/canais/desmontandoomundo.md`, `logica_editor.md` §6), ressaltando o cuidado de não perder o tom "Especialista de Boteco" (`BIBLIA.md` §0e).
  * **Análise de retenção e fluxo:** Afirmou que "nada contradiz" na premissa, o que é um deslize técnico, mas corrigiu no item 4 e 5 propondo balões em Y: 350-450 (acima da legenda em `y: 560`), garantindo boa visualização.

* **RESPOSTA E:**
  * **Embasamento:** Totalmente embasada nos arquivos do canal (`CLAUDE.md`, `BIBLIA.md` §0f/§0g, `reclamacoes.md` #39/#40/#42, `retencao_storyboard.md` §3).
  * **Análise de retenção e fluxo:** Identificou com clareza as duplicações de regra, alertou para o risco de poluição visual e perda de velocidade operacional, propondo ajustar a tabela do storyboard existente sem criar passos extras.

---

RANKING: A > E > D > C

* **Resposta A:** A mais precisa tecnicamente, mapeou todas as duplicações e resolveu o conflito de layout (balão vs. legenda em `y: 560`) com travas automáticas por código.
* **Resposta E:** Identificou perfeitamente os riscos operacionais no celular e ajustou as regras existentes na estrutura do storyboard sem criar burocracia.
* **Resposta D:** Trouxe excelentes referências do Hall da Fama e combateu a perda de identidade do canal, ajustando o balão para a faixa superior (Y: 350-450).
* **Resposta C:** Apresentou a melhor base de retenção e dados de YouTube, mas falhou ao sugerir posicionar o balão 3D na mesma coordenada Y da legenda amarela (`y: 560`).

## GUARDIÃO DO DNA
Aqui está a avaliação das respostas como Guardião do DNA do canal:

---

### Avaliação das Respostas

* **RESPOSTA A:** 
  * **Embasamento:** Bom uso do `CLAUDE.md`, `BIBLIA.md` (§0f, §0g), `especificacao.json` e `reclamacoes.md` (#34, #39, #40, #42).
  * **Erros/Acertos:** Acertou ao identificar que 3 dos 4 pontos já eram regras existentes. Porém, errou a matemática espacial do Remotion ao sugerir posicionar o balão 3D em $Y: 650\text{--}850$ (`especificacao.json`), pois isso coloca o balão no centro exato da tela (onde ocorrem as animações 3D dos personagens), além de violar a zona de respiro.

* **RESPOSTA B:** 
  * **Embasamento:** Excelente sustentação com dados reais do canal (`BIBLIA.md` §0g com correlação Spearman 0,81 e queda de 22–39% em 6/8 vídeos; `dados/desempenho.md`; case do vd018 Stuka; falhas dos vd024, vd026, vd034 em `reclamacoes.md` #35, #36, #41; Trava R19 em `BIBLIA.md` §0f).
  * **Erros/Acertos:** Mapeou com precisão as duplicações e acertou a correção visual do balão 3D (fixar em $Y: 380\text{--}480$, ficando exatamente no terço superior acima da legenda amarela que está em $Y: 560$, `especificacao.json`), sem cobrir o texto nem a ação 3D.

* **RESPOSTA C:** 
  * **Embasamento:** Bom embasamento em dados oficiais do YouTube (`conhecimento_youtube.md` §1, §2, §4) e retenção inicial (`BIBLIA.md` §0g).
  * **Erros/Acertos:** Errou criticamente ao propor colocar o balão 3D alinhado em $Y \approx 560$ (`especificacao.json`). Como a legenda amarela do canal já é fixa em $Y: 560$, a proposta da Resposta C causaria sobreposição direta e ilegibilidade na tela.

* **RESPOSTA D:** 
  * **Embasamento:** Forte base comparativa de mercado usando o `hall_da_fama/README.md` (76% de ação no frame 0), *Desmontando o Mundo* (`hall_da_fama/canais/desmontandoomundo.md`) e *Zack D. Films* (`logica_editor.md` §6), além de proteger a identidade "Especialista de Boteco" (`BIBLIA.md` §0e).
  * **Erros/Acertos:** Acertou na zona segura dos balões ($Y: 350\text{--}450$), mas errou ao afirmar que "NADA CONTRADIZ", ignorando que a proposta original do dono de colar o balão na mesma região da legenda gera colisão direta com o gabarito visual de `especificacao.json`.

---

RANKING: B > D > A > C

* **A Resposta B é a melhor** porque usa os dados estatísticos reais do canal (`BIBLIA.md` §0g, Spearman 0,81) e resolve a posição do balão 3D em $Y: 380\text{--}480$ sem gerar colisão visual com a legenda em $Y: 560$ (`especificacao.json`).
* **A Resposta D fica em 2º** porque traz excelente contexto de mercado do Hall da Fama e protege o tom de voz "Especialista de Boteco" (`BIBLIA.md` §0e), mas falhou ao dizer que a proposta do dono não tinha contradição visual.
* **A Resposta A fica em 3º** porque identificou bem as regras duplicadas, mas errou a posição do balão 3D ($Y: 650\text{--}850$), poluinto o centro da cena 3D.
* **A Resposta C fica em 4º** porque cometeu um erro técnico impeditivo ao sugerir renderizar o balão 3D exatamente em cima da legenda ($Y \approx 560$, `especificacao.json`).

## CAÇADOR DE CONTRADIÇÕES
Aqui está a avaliação das respostas sob a ótica de **Caçador de Contradições**:

### Avaliação das Respostas

*   **RESPOSTA B:** É a mais precisa tecnicamente. Identificou corretamente que 3 das 4 propostas do dono já são regras vigentes (`BIBLIA.md` §0g e §0f) que foram apenas descumpridas. Foi a única a citar o dado estatístico de correlação de Spearman (0,81) e a queda de retenção (22-39%) presente em `BIBLIA.md` §0g para justificar o gancho.
*   **RESPOSTA E:** Excelente foco em automação. Acertou ao apontar que criar uma "nova etapa" manual fere a regra de operação ágil pelo celular (`CLAUDE.md`) e sugeriu integrar a trava no script `viitu.diretor`. Mandou bem ao citar os efeitos sonoros específicos (`b1`, `b2`) de `reclamacoes.md` #39.
*   **RESPOSTA D:** Melhor visão de mercado e marca. Trouxe dados do `hall_da_fama` para validar a proposta e defendeu a identidade "Especialista de Boteco" (`BIBLIA.md` §0e). Porém, cometeu um erro lógico ao dizer "NADA CONTRADIZ" e, logo abaixo, listar duplicatas (redundância é uma contradição de eficiência no fluxo).
*   **RESPOSTA C:** Correta e segura, mas genérica. Identificou as duplicidades e o risco da zona morta do Shorts (`retencao_storyboard.md` §0a), mas não trouxe o nível de detalhamento técnico de coordenadas ou dados estatísticos que as respostas B e E apresentaram.

**RANKING: B > E > D > C**

*   **B:** A mais precisa, pois usa dados estatísticos do canal e prova que o dono está pedindo regras que ele já possui, mas ignora.
*   **E:** Ótima visão prática, sugerindo travas automáticas no código para evitar que o dono erre novamente operando pelo celular.
*   **D:** Forte na análise comparativa com virais, mas falhou logicamente ao não classificar redundâncias como falhas de processo.
*   **C:** Resposta sólida e direta, porém é a que menos aprofunda nos dados numéricos e arquivos de configuração do canal.

## ESTRATEGISTA DO YOUTUBE
### Avaliação das Respostas (Estrategista do YouTube)

---

#### **RESPOSTA A**
* **Embasada no projeto?** **SIM.** Cita corretamente `CLAUDE.md`, `edicao/BIBLIA.md` (§0f, §0g), `edicao/reclamacoes.md` (#34, #39, #40, #41, #42), `edicao/retencao_storyboard.md` (§3) e `edicao/especificacao.json` (`legenda_y: 560`).
* **Acertou contradições/duplicações?** **SIM.** Mostrou que ângulo, gancho e câmera são duplicações de regras existentes e que colar o balão na legenda gera sobreposição visual com `legenda_y: 560`.
* **Ajuda o canal a crescer?** **SIM.** Foca em automação por código (`viitu.animacao_nota`), evitando gargalos manuais na operação por celular (`CLAUDE.md`).

---

#### **RESPOSTA B**
* **Embasada no projeto?** **SIM (EXCELENTE).** Cita dados quantitativos precisos: correlação de Spearman de 0,81 (n=8) entre retenção inicial e views (`edicao/BIBLIA.md` §0g), queda de 22 a 39 pontos percentuais nos primeiros 2s sem ação (`edicao/BIBLIA.md` §0g), vd018 Stuka atingindo 20 mil views em 5 h (`edicao/BIBLIA.md` §0f) e falhas do vd024, vd026 e vd034 (`edicao/reclamacoes.md` #35, #36, #41).
* **Acertou contradições/duplicações?** **SIM.** Identificou todas as 3 duplicações e a contradição visual com `legenda_y: 560` em `edicao/especificacao.json`.
* **Ajuda o canal a crescer?** **SIM.** Liga a correção diretamente à retenção dos primeiros 2 segundos e à performance do algoritmo do YouTube.

---

#### **RESPOSTA D**
* **Embasada no projeto?** **SIM (EXCELENTE).** Cita dados do benchmark global: 76% (13/17) do Hall da Fama usam ação no frame 0 (`hall_da_fama/README.md`), KSO Descobre (8,3 mi views), A vida é uma maravilha (13,5 mi views), Desmontando o Mundo (mediana de 3,6 mi views, `hall_da_fama/canais/desmontandoomundo.md`), Zack D. Films (mediana de 7,6 mi views, `edicao/logica_editor.md` §6) e o tom "Especialista de Boteco" (`edicao/BIBLIA.md` §0e).
* **Acertou contradições/duplicações?** **PARCIALMENTE.** Identificou perfeitamente as duplicações, mas afirmou que "nada contradiz" na seção 2, deslocando o conflito do balão 3D com `legenda_y: 560` para a seção de riscos.
* **Ajuda o canal a crescer?** **SIM.** Protege a identidade narrativa do canal e traz padrões validados dos concorrentes de maior audiência do mundo.

---

#### **RESPOSTA E**
* **Embasada no projeto?** **SIM.** Cita `CLAUDE.md`, `edicao/BIBLIA.md` (§0e, §0f, §0g), `edicao/reclamacoes.md` (#39, #40, #42) e `edicao/especificacao.json`.
* **Acertou contradições/duplicações?** **SIM.** Mapeou corretamente as 4 duplicações de regras descumpridas no vd042 e o choque visual com `legenda_y: 560`.
* **Ajuda o canal a crescer?** **SIM.** Evita burocracia no fluxo pelo celular e foca em travas impeditivas no `viitu.diretor` e `viitu.animacao_nota`.

---

RANKING: B > D > A > E

* **RESPOSTA B:** É a mais completa estratégicamente por embasar a necessidade de retenção inicial em dados reais de desempenho e correlação interna do canal (`BIBLIA.md` §0g).
* **RESPOSTA D:** Traz o melhor embasamento de mercado do Hall da Fama e Zack D. Films, falhando levemente apenas ao mover a contradição visual da legenda para o bloco de riscos.
* **RESPOSTA A:** É extremamente precisa na arquitetura de código e resolução de layout, mas traz menos dados de retenção e audiência que B e D.
* **RESPOSTA E:** É correta e bem estruturada em todos os pontos, porém menos profunda na citação de dados métricos e benchmarks do que B e D.

## OLHEIRO DO NICHO
Como **Olheiro do Nicho** (revisor anônimo), avaliei a coerência com as regras do projeto, o embasamento nos arquivos do canal e o impacto real na retenção e crescimento no feed do YouTube Shorts.

---

### Avaliação da RESPOSTA A
* **Embasamento:** Excelente. Citou corretamente `CLAUDE.md`, `edicao/BIBLIA.md` (§0f, §0g), `edicao/reclamacoes.md` (#34, #39, #40, #41, #42), `edicao/retencao_storyboard.md` (§3) e `edicao/especificacao.json` (`legenda_y: 560`).
* **Contradições/Duplicações:** Mapeou com precisão que gancho em ação, escolha de ângulo e movimento de câmera 3D já são regras ativas descumpridas por falha de processo, e notou que posicionar o balão 3D no mesmo Y da legenda gera sobreposição.
* **Impacto no Crescimento:** Muito alto. Evita burocracia manual propondo automação de código (lints no Remotion/scripts), o que protege o fluxo ágil pelo celular (`CLAUDE.md`).

---

### Avaliação da RESPOSTA B
* **Embasamento:** Excelente e quantitativo. Citou a queda de retenção inicial de 22 a 39 pontos percentuais nos primeiros 2s (`dados/desempenho.md` / `BIBLIA.md` §0g), a correlação de Spearman de 0,81 entre início da curva e views, o caso do Stuka vd018 (`BIBLIA.md` §0f) e os 30% de audiência em TV (`CLAUDE.md`).
* **Contradições/Duplicações:** Acertou ao identificar as duplicações de regras e o conflito de layout entre o balão 3D e a legenda em `y: 560`.
* **Impacto no Crescimento:** Muito alto. O embasamento estatístico reforça a urgência de travar o gancho estático para impedir a perda no feed.

---

### Avaliação da RESPOSTA C
* **Embasamento:** Excepcional e completo. Além dos arquivos internos (`BIBLIA.md` §0f/§0g, `reclamacoes.md` #41/#42), conectou a proposta à documentação oficial do algoritmo (`edicao/conhecimento_youtube.md` §1, §2, §4 - taxa "escolheram assistir" e originalidade) e ao estudo do `hall_da_fama/README.md` (76% dos virais).
* **Contradições/Duplicações:** Pegou perfeitamente as regras duplicadas da Fase 2 e o ajuste visual necessário para os balões 3D.
* **Impacto no Crescimento:** Máximo. Explica o porquê algorítmico da mudança (evitar o swipe away em < 2s) sem criar etapas manuais que travem o dono no celular.

---

### Avaliação da RESPOSTA E
* **Embasamento:** Bom. Citou `CLAUDE.md`, `BIBLIA.md` (§0f, §0g), `reclamacoes.md` (#39, #40, #42) e `retencao_storyboard.md` (§3).
* **Contradições/Duplicações:** Mapeou corretamente as 3 duplicações de regras e o risco de poluição visual do balão 3D com a legenda amarela.
* **Impacto no Crescimento:** Alto. Propôs integração de colunas no `storyboard.md` e travas no `viitu.diretor`, embora tenha sido menos detalhada em dados quantitativos de desempenho do que B ou C.

---

RANKING: C > B > A > E

- **Resposta C:** É a melhor por integrar dados do Studio, benchmarks do Hall da Fama e a mecânica oficial do algoritmo do YouTube Shorts sem burocratizar a operação mobile.
- **Resposta B:** Fica em segundo por fundamentar o veredito com métricas exatas do canal (correlação Spearman 0,81 e perdas de retenção no frame 0).
- **Resposta A:** Fica em terceiro por focar em soluções práticas de código/Remotion, mas com embasamento algorítmico ligeiramente inferior a C e B.
- **Resposta E:** Fica em quarto porque, embora esteja corretíssima e alinhada às regras, trouxe menor profundidade em dados de desempenho do que as demais.