# Conselho do canal — 29/11/2026 14:35

**Proposta do dono:** Dono 29/11: o 3D do vd024 (pular do caminhão) ficou feio — boneco de cápsulas com os braços saindo do meio do corpo, cenário de caixas, física simplificada. O bom exemplo é o vd018 Stuka (20 mil views em 5 h, print do dono no YouTube Studio), onde usamos modelo 3D real do Sketchfab (CC BY), céu HDRI e texturas reais. Proposta: daqui pra frente todo 3D usa modelo real (Sketchfab, crédito na descrição) para veículo/objeto e PERSONAGEM humano com proporções reais (braços nos ombros, articulações), cenário com HDRI + texturas PBR, física com escala real em metros; nova trava R19 na montagem barra 3D feito só de formas primitivas (sem useModelo e sem céu HDRI), salvo exceção marcada pelo dono.

# DECISÃO DO PRESIDENTE

## Veredito
**APROVAR COM AJUSTE.** 
Aprovar a exigência de modelos 3D reais (Sketchfab), cenários com HDRI/PBR e proporções humanas reais, criando a trava R19. O ajuste é incluir uma "válvula de escape" (`"3D_primitivo_autorizado": "motivo"`) e um limite de peso de arquivo (15 MB) para o pipeline não travar a operação pelo celular caso não exista asset disponível.

---

## Contradições com o que já existe
*   **`edicao/reclamacoes.md` (itens #3 e #11):** Reclamações antigas de "3D básico" e "3D lavado (casco transparente, fogo de bolas)". A proposta resolve essa insatisfação histórica em definitivo.
*   **`edicao/logica_editor.md` (§6 e §9) e `edicao/manual_edicao.md` (§9):** Contradiz o trecho que autorizava *"modelos low-poly feitos em código (árvores, chamas, casas, pessoas)"* e que dizia que o canal não precisava de *"qualidade de estúdio"*. **O que sai:** a autorização de criar humanos/cenários com cápsulas e caixas via código. **O que fica:** o 3D continuando como um bloco explicativo único e contínuo (`edicao/reclamacoes.md` #3).
*   **`CLAUDE.md` ("Regras que nunca quebram", item 3):** Exige `viitu.direitos` sem ❌ e crédito de terceiros. **O que entra:** a obrigação de incluir os créditos das licenças CC BY do Sketchfab no `kit_publicacao.txt`.

---

## Base
*   **DADO DO CANAL:** vd018 (Stuka) feito com modelo real do Sketchfab e HDRI atingiu 20 mil views em 5 horas (`PROPOSTA DO DONO 29/11` e `dados/temas_feitos.md`).
*   **DADO DO CANAL:** vd024 (caminhão) foi reprovado pelo dono por usar "boneco de cápsulas" e "física simplificada" (`PROPOSTA DO DONO 29/11`).
*   **DADO DO CANAL:** Reclamações #3 e #11 em `edicao/reclamacoes.md` comprovam que 3D genérico/primitivo já gerou insatisfação antes.
*   **DADO DO CANAL:** `edicao/manual_edicao.md` (§9) registra que o render 3D no Remotion leva de 3 a 5 vezes mais tempo; isso fundamenta a trava de teto de 15 MB para proteger o render no celular.
*   **SEM BASE NO CANAL:** A afirmação de que misturar modelos 3D de autores diferentes gera poluição visual se não houver color grading unificado.

---

## Como gravar
1.  **Criar Trava R19 em `viitu/montagem.py`:** Bloquear renders cujas cenas 3D não declarem `useModelo` (ou `modelo_url`) e `ambiente_hdri`. O script deve barrar modelos feitos de formas primitivas (`BoxGeometry`/`CapsuleGeometry`), exceto se houver a flag `"3D_primitivo_autorizado": "motivo"` ou `"sem_3d": "motivo"` no `cenas.json`. Adicionar verificação para barrar arquivos `.gltf`/`.glb` maiores que 15 MB.
2.  **Atualizar `edicao/logica_editor.md` e `edicao/manual_edicao.md`:** Deletar os trechos que sugerem construir bonecos ou cenários com formas primitivas via código. Substituir pela regra: veículos/objetos reais do Sketchfab (CC BY), personagens com articulações e proporções humanas reais, e iluminação via HDRI.
3.  **Atualizar `viitu/entrega.py` e `/publicar`:** Automatizar a extração dos links dos autores do Sketchfab usados no projeto para que entrem direto no `kit_publicacao.txt`.
4.  **Atualizar `CLAUDE.md` e `edicao/BIBLIA.md`:** Incluir a trava R19 no conjunto de regras fixas de montagem.

---

## Pergunta para o dono
Qual fluxo você prefere quando **não houver** um modelo 3D realista disponível no Sketchfab para determinado tema?

*   **Opção A (Recomendada):** Permitir o uso da flag `"3D_primitivo_autorizado"` no `cenas.json` mediante justificativa no chat, evitando que a produção pare.
*   **Opção B:** Bloquear o tema imediatamente na fase do `/tema` e descartar qualquer assunto que não possua asset 3D realista pronto.

---

## Confiança
**ALTA.** A decisão fundamenta-se nos dados do próprio Studio do canal (vd018 com 20k views em 5 h contra a reprovação do vd024), contando com consenso unânime entre as revisões do conselho.

---
# Opiniões (anônimas na revisão)

## A — ANALISTA DE RETENÇÃO
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: Aprovar com ajuste.

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
   * **Contradiz**: `edicao/logica_editor.md` (§6), que dizia para não migrar para 3D total por falta de "qualidade de estúdio". O sucesso do vd018 prova que essa limitação foi superada.
   * **Duplica**: `edicao/reclamacoes.md` (#3), que já proibia "3D básico" e exigia que o 3D fosse um bloco contínuo de explicação.

3. **BASE**:
   * **vd018 (Stuka)**: Citado como sucesso pelo dono (20 mil views em 5h). No arquivo `dados/temas_feitos.md`, ele consta como "3D realista autorizado" e teve prova de 4,1 mi views internacionalmente.
   * **Retenção**: A regra dos 75% (`CLAUDE.md`, Nicho de ESTILO) exige impacto visual forte. O 3D "tosco" do vd024 (boneco de cápsula) reduz a percepção de "Especialista de Boteco" (`CLAUDE.md` §0e) e aproxima o canal de conteúdo infantil, o que é proibido.
   * **Histórico**: A reclamação #3 em `edicao/reclamacoes.md` já apontava que o 3D básico era um problema recorrente.

4. **RISCO PARA O CANAL**:
   * **Tempo de Produção**: Segundo `edicao/logica_editor.md` (§6), o render 3D sem GPU é 3 a 5 vezes mais lento. Modelos reais e texturas PBR aumentam o tempo de entrega, podendo derrubar a média de postagem atual de 0,82 vídeos/dia (`hall_da_fama/canais/viitushorts.md`).
   * **Content ID**: O uso de modelos do Sketchfab exige crédito obrigatório. Esquecer o crédito pode gerar problemas futuros, embora não seja strike imediato (`edicao/conhecimento_youtube.md` §3).

5. **COMO FARIA**:
   * Criar a trava **R19** no script `viitu/montagem.py` que verifica no `cenas.json` se o bloco de animação contém as chaves `modelo_externo: true` e `ambiente_hdri: true`.
   * Atualizar o `edicao/retencao_storyboard.md` (§0b) para exigir que o "Ápice Visível" em 3D use obrigatoriamente modelos com proporções reais.
   * Manter a regra de "3D apenas para o que não existe em vídeo real" (`edicao/logica_editor.md` §0b) para não sobrecarregar o render sem necessidade.

Próximo comando: **/tema** (para aplicar o novo padrão 3D no próximo projeto).

## B — ESTRATEGISTA DO YOUTUBE
[respondido por gemini-3-flash-preview, reserva]
**1. VEREDITO**
Aprovar. O desempenho do vd018 (20 mil views em 5h) prova que o público do canal responde melhor ao 3D realista do que ao simplificado.

**2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA**
*   **Duplica e expande:** `manual_edicao.md` (§9.9) já pedia 3D realista, mas a proposta torna obrigatórios os requisitos técnicos (HDRI, PBR, Sketchfab).
*   **Nada contradiz:** A BÍBLIA (§0e) define o 3D como a ferramenta para mostrar o "truque", e a proposta apenas aumenta a qualidade dessa ferramenta.

**3. BASE**
*   **vd018 (Stuka):** 20 mil views em 5 horas (Dono, 29/11). É o melhor início de tração registrado no canal.
*   **vd024 (Caminhão):** Reclamação do dono (29/11) sobre o "boneco de cápsulas" e "física simplificada".
*   **Originalidade:** O uso de 3D próprio com modelos licenciados reforça a "originalidade substancial" exigida pelo YouTube para monetização (`conhecimento_youtube.md` §4).

**4. RISCO PARA O CANAL**
*   **Tempo de Render:** O 3D realista é pesado. O `manual_edicao.md` (§9.9) já avisa que o render leva de 3 a 5 vezes mais tempo. Modelos complexos e texturas PBR podem travar o pipeline se o hardware for limitado.
*   **Direitos Autorais:** Modelos do Sketchfab (CC BY) exigem crédito obrigatório. Esquecer o crédito na descrição pode gerar problemas de direitos (`BÍBLIA` §4).
*   **Conteúdo Inautêntico:** Se o 3D for muito genérico ou "comprado" sem edição, o YouTube pode sinalizar como conteúdo de massa (`conhecimento_youtube.md` §4). **SEM BASE NO CANAL:** O algoritmo prioriza retenção visual; 3D feio derruba o vídeo nos primeiros segundos.

**5. COMO FARIA**
1.  **Trava R19:** Adicionar em `viitu/montagem.py` o bloqueio de cenas 3D que não contenham as chaves `"modelo_real": true` e `"ambiente_hdri": true` no `cenas.json`.
2.  **Crédito Automático:** Atualizar o `viitu.entrega` para incluir automaticamente o link do autor do Sketchfab no `kit_publicacao.txt`.
3.  **Ajuste no Manual:** Atualizar `manual_edicao.md` (§9.9) para proibir formas primitivas (cápsulas/caixas) em representações humanas ou cenários principais.

Próximo comando: **/tema** (para aplicar o novo padrão 3D no próximo roteiro).

## C — OLHEIRO DO NICHO
[respondido por gemini-3-flash-preview, reserva]
Como **Olheiro do Nicho**, analisei sua proposta comparando-a com os "tubarões" do setor (A vida é uma maravilha, General TV e Zack D. Films) e os dados internos do canal.

### 1. VEREDITO
**APROVAR COM AJUSTE.** O 3D realista é o que separa os canais de 1 milhão de views dos canais de 10 mil, mas o cenário precisa continuar simples para não virar um "filme" e perder o foco na explicação do "boteco".

### 2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA
*   **Duplica/Refina:** `edicao/manual_edicao.md` (§9), que já previa o uso de `@remotion/three`, mas sugeria "modelos low-poly feitos em código". Sua proposta sobe o nível para "modelos reais".
*   **Contradiz:** `edicao/logica_editor.md` (§6), que dizia que o 3D não precisava de "qualidade de estúdio". O sucesso do vd018 provou que o público do Viitu exige essa qualidade.

### 3. BASE (Dados e Arquivos)
*   **Sucesso Interno:** O vd018 (Stuka) com modelo real atingiu **20 mil views em 5 horas** (`Proposta do Dono 29/11`), superando a mediana do canal de 7k (`hall_da_fama/canais/viitushorts.md`).
*   **Padrão do Nicho:** O canal *A vida é uma maravilha* usa **3D realista (Blender)** em 13% das cenas para explicar mecanismos (`pesquisa/canais/avidamaravilha_edicao.md`).
*   **Engenharia Reversa:** Canais que usam 3D de alta qualidade como *Zack D. Films* e *Professor Of How* têm medianas de **7,6 mi e 5,9 mi de views**, respectivamente (`edicao/logica_editor.md` §6). O 3D "feio" (boneco de cápsula) afasta o público adulto 25+ que o canal busca.

### 4. RISCO PARA O CANAL
*   **Tempo de Render:** O `manual_edicao.md` (§9) avisa que o 3D realista demora **3 a 5 vezes mais** para renderizar. Como você opera pelo celular, isso pode travar seu fluxo se o projeto for longo.
*   **Perda de Identidade:** O perigo é o vídeo parecer um documentário do Discovery Channel. O 3D deve ser o "quadro negro" do **Especialista de Boteco** (`CLAUDE.md` §DNA): o modelo é realista, mas a gíria e a malandragem na narração precisam continuar para não virar um canal de ciência comum.

### 5. COMO FARIA (O ajuste concreto)
1.  **Trava R19 (Montagem):** Implementar no `viitu/montagem.py` o bloqueio de cenas 3D que usem apenas `BoxGeometry` ou `SphereGeometry` para humanos. Exigir o componente `useModelo` (GLTF/GLB).
2.  **Cenário "Estúdio de Boteco":** Em vez de cenários complexos que pesam o render, use o **Céu HDRI** + um **chão com textura PBR** (concreto ou madeira) e fundo infinito. Isso mantém o foco no objeto explicado.
3.  **Créditos Automáticos:** Como modelos do Sketchfab exigem atribuição (CC BY), o comando `/publicar` deve incluir automaticamente o link do autor no `kit_publicacao.txt`.

**Próximo passo:** Criar o primeiro roteiro com a nova regra R19. Digite `/tema`.

## D — GUARDIÃO DO DNA
[respondido por gemini-3.6-flash, reserva]
**1. VEREDITO**
Aprovar com ajuste.

**2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA**
* **Duplica/Reforça:** `edicao/reclamacoes.md` (item #3: *"3D básico"* e item #11: *"3D lavado... fogo de bolas"*), onde o dono já havia reprovado visual primitivo.
* **Ajusta:** `edicao/manual_edicao.md` (§9.9: *"modelos low-poly feitos em código"*), atualizando o padrão de qualidade técnica da animação para modelos 3D reais e iluminação HDRI.
* **Não contradiz o DNA:** Preserva o pilar *"o 3D mostrando o truque por dentro"* (`CLAUDE.md` § DNA e `edicao/BIBLIA.md` §0e).

**3. BASE**
* **Desempenho do canal:** Print do Studio do dono no vd018 (Stuka) com 20 mil views em 5 h usando modelo real do Sketchfab + HDRI (`dados/temas_feitos.md` e relato do dono).
* **Concorrência:** `hall_da_fama/canais/avidamaravilha_edicao.md` mostra que o 3D dos vídeos virais do nicho é no estilo *"realista (Blender / stock 3D)"*, e não de blocos/cápsulas.
* **Direitos:** `CLAUDE.md` ("Regras que nunca quebram", item 3) exige `viitu.direitos` sem ❌ e crédito obrigatório de terceiros.

**4. RISCO PARA O CANAL**
* **Tempo de render e travamento:** Modelos GLTF muito pesados ou texturas 4K podem fazer o render do Remotion falhar ou demorar demais sem GPU (`edicao/manual_edicao.md` §9.9 nota que 3D já leva 3–5x o tempo normal).
* **Falta de modelo para tema específico:** Se não houver modelo CC BY disponível para um determinado tema e a trava R19 for 100% rígida, o pipeline trava no meio do processo.
* **Infração de direitos:** Baixar modelo CC BY e esquecer de incluir a atribuição no kit de publicação derruba a regra de direitos.

**5. COMO FARIA (O AJUSTE CONCRETO)**
1. **Trava R19 em `viitu/montagem.py`:** Bloquear renders cujas cenas 3D não declarem `useModelo` e HDRI, mas manter a flag de exceção no `cenas.json` (`"3D_primitivo_autorizado": "motivo"` ou `"sem_3d": "motivo"`) para não travar temas sem asset disponível.
2. **Automação de Créditos:** Fazer a busca/download de modelos do Sketchfab salvar a atribuição do autor direto em `projetos/<p>/kit_publicacao.txt` para garantir cumprimento de `CLAUDE.md` (Regra 3).
3. **Trava de Peso de Asset:** Limitar arquivos GLTF/GLB a no máximo 15 MB para proteger o render do Remotion contra estouro de memória.

## E — CAÇADOR DE CONTRADIÇÕES
**1. VEREDITO**
Aprovar. O padrão visual do 3D precisa subir para acompanhar o sucesso do vd018.

**2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA**
*   **CONTRADIZ:** `edicao/logica_editor.md` (§9, item 9) e `edicao/manual_edicao.md` (§9, item 9): "modelos low-poly feitos em código (árvores, chamas, casas, pessoas)". **Ação:** Apagar o trecho que sugere fazer pessoas/objetos com código (formas primitivas) e substituir por "uso obrigatório de modelos reais".
*   **DUPLICA/AJUSTA:** `edicao/logica_editor.md` (§6): "modelos/texturas CC0 do Poly Haven". **Ação:** Manter Poly Haven para texturas, mas incluir Sketchfab (CC BY) como fonte primária de modelos, reforçando a regra de créditos de `CLAUDE.md` (§4, item 3).
*   **CONTRADIZ:** `edicao/reclamacoes.md` (item 11, vd010 v2): "3D lavado (casco transparente, fogo de bolas)". A proposta resolve essa reclamação antiga de forma definitiva com a trava R19.

**3. BASE**
*   **DADO DO CANAL:** vd018 (Stuka) com modelo real e HDRI atingiu 20 mil views em 5 horas (Dono, 29/11).
*   **RECLAMAÇÃO DO DONO:** vd024 (caminhão) classificado como "feio" por usar boneco de cápsulas e física simplificada (Dono, 29/11).
*   **ARQUIVO:** `edicao/reclamacoes.md` (item 3): "3D básico" já era uma queixa no vd009.
*   **ARQUIVO:** `edicao/logica_editor.md` (§6): "Não migrar o canal inteiro para 3D (exige qualidade de estúdio que ainda não temos)". A proposta do dono foca em resolver essa qualidade.

**4. RISCO PARA O CANAL**
*   **TEMPO DE RENDER:** Modelos reais e texturas PBR aumentam o tempo de processamento. `edicao/manual_edicao.md` (§9, item 9) já alerta: "lento: ~3–5x o tempo normal". Isso pode atrasar a entrega pelo celular.
*   **CRÉDITOS:** O uso de modelos CC BY do Sketchfab exige rigor nos créditos para evitar problemas de direitos (`CLAUDE.md` §4, item 3).
*   **ESTÉTICA:** SEM BASE NO CANAL, mas modelos realistas de fontes diferentes podem destoar se não houver ajuste de cor (grade) unificado.

**5. COMO FARIA**
1.  **Criar Trava R19** em `viitu/montagem.py`: Bloquear render se o `cenas.json` não contiver os campos `modelo_url` e `ambiente_hdri` no bloco 3D.
2.  **Atualizar `edicao/logica_editor.md` (§6):** Inserir "Obrigatório: Personagens com proporções reais, texturas PBR e iluminação HDRI. Proibido: Bonecos de cápsula ou cenários de caixas primitivas".
3.  **Ajustar `projetos/<p>/kit_publicacao.txt`:** Automatizar a inclusão do link do autor do Sketchfab na descrição para cumprir a licença CC BY.

---
# Revisões

## ANALISTA DE RETENÇÃO
Como **ANALISTA DE RETENÇÃO**, avaliei as propostas com foco no impacto visual na retenção do espectador e na estabilidade do pipeline de entrega pelo celular:

---

### AVALIAÇÃO DAS RESPOSTAS

*   **Resposta D:** É a melhor proposta sob a ótica de retenção e execução. Citou corretamente as reclamações de baixa retenção visual por 3D básico (`edicao/reclamacoes.md` itens #3 e #11). O grande diferencial foi prever o risco de queda de retenção por atraso ou travamento de render, propondo a trava de 15 MB para arquivos GLTF e a flag de exceção no `cenas.json`.
*   **Resposta E:** Mapeou com precisão cirúrgica as contradições no `edicao/manual_edicao.md` (§9.9) e `edicao/logica_editor.md` (§9), mostrando que o 3D primitivo já gerou queixas de qualidade no vd010 v2 (`edicao/reclamacoes.md` item #11). Marcou corretamente onde faltava base no canal.
*   **Resposta C:** Trouxe excelentes dados de retenção do nicho, como a presença de 13% de 3D nos vídeos virais do *A vida é uma maravilha* (`hall_da_fama/canais/avidamaravilha_edicao.md`) e a comparação com *Zack D. Films* (`edicao/logica_editor.md` §6). No entanto, errou a persona (assumiu o papel de Olheiro do Nicho).
*   **Resposta B:** Resposta correta e alinhada com os dados do vd018 (20 mil views em 5 h, relato do dono), identificando o risco de direitos autorais (`conhecimento_youtube.md` §4). Porém, apresentou soluções de automação menos completas que D.

---

RANKING: D > E > C > B

- Resposta D: Apresentou a solução mais prática para manter a retenção e evitar travamentos no celular com o limite de 15 MB e a flag de exceção.
- Resposta E: Fez o melhor levantamento de contradições nos manuais do canal e no histórico de reclamações visuais.
- Resposta C: Embasou muito bem o impacto do 3D realista na retenção usando dados dos concorrentes, mas errou o papel atribuído.
- Resposta B: Foi precisa e usou a marcação de conhecimento geral corretamente, mas ofereceu uma prevenção técnica menos robusta para o pipeline.

## GUARDIÃO DO DNA
[respondido por gemini-3-flash-preview, reserva]
Como **Guardião do DNA**, analisei as respostas focando na preservação da identidade do canal e na precisão técnica dos arquivos.

**RESPOSTA E**: É a mais completa para um revisor, pois foi a única que mapeou exatamente quais parágrafos dos manuais (`logica_editor.md` e `manual_edicao.md`) tornaram-se obsoletos e precisam ser **apagados** para evitar confusão do editor.

**RESPOSTA C**: Excelente visão de nicho; ela entende que o 3D realista serve para elevar o canal ao nível dos "tubarões" (Zack D. Films), mas alerta corretamente para não perder a essência de "Especialista de Boteco" (`CLAUDE.md`).

**RESPOSTA A**: Muito sólida tecnicamente, especialmente ao sugerir que a regra de "Ápice Visível" no `retencao_storyboard.md` seja atualizada para exigir as novas proporções reais.

**RESPOSTA B**: Está correta e bem embasada, mas é a menos propositiva em termos de "limpeza" dos arquivos antigos em comparação com a E.

RANKING: E > C > A > B

**E**: A mais precisa ao mapear exatamente quais parágrafos dos manuais devem ser deletados para evitar contradições futuras.
**C**: Fundamental por equilibrar o avanço técnico com a manutenção da identidade de "Especialista de Boteco" do canal.
**A**: Traz ótimas sugestões técnicas para a trava R19 e para a atualização dos critérios de "Ápice Visível".
**B**: Entrega o necessário com base sólida, mas sem o detalhamento de revisão de arquivos das anteriores.

## CAÇADOR DE CONTRADIÇÕES
Como **Caçador de Contradições**, analisei as respostas focando na viabilidade técnica para um dono que opera pelo celular e na precisão dos arquivos citados.

### Análise do Conselho

*   **RESPOSTA A**: Identifica bem a contradição com a `logica_editor.md` (§6) sobre "qualidade de estúdio" e faz uma conexão importante entre o 3D tosco e o risco de o canal parecer infantil (o que afasta o público 25+ do DNA).
*   **RESPOSTA B**: É a mais simples, mas acerta ao citar a "originalidade substancial" (`conhecimento_youtube.md` §4) como justificativa para fugir de modelos genéricos, garantindo a monetização.
*   **RESPOSTA C**: Excelente visão de mercado. Usa dados de concorrentes (Zack D. Films) para validar a mudança e propõe o "Estúdio de Boteco" (chão PBR + HDRI), que é visualmente rico, mas tecnicamente leve para o render.
*   **RESPOSTA D**: A mais técnica e precavida. Foi a única que encontrou a reclamação #11 (`reclamacoes.md`) sobre o "fogo de bolas" e propôs uma "válvula de escape" na trava R19 para o pipeline não travar caso não exista um modelo real disponível.

### Veredito de Contradições e Riscos

1.  **A grande contradição**: O `manual_edicao.md` (§9.9) e a `logica_editor.md` (§6) defendiam o 3D "low-poly" e diziam que não precisávamos de qualidade de estúdio. O sucesso do vd018 (20k views/5h) **anula** essas regras antigas.
2.  **O risco do celular**: O render 3D realista é 3 a 5 vezes mais lento (`manual_edicao.md` §9.9). Sem uma trava de peso de arquivo (sugerida na Resposta D), o celular do dono pode não aguentar o render do Remotion.
3.  **A duplicação**: A proibição de "3D básico" já existia na reclamação #3, mas era ignorada por falta de uma trava técnica (R19).

**RANKING: D > C > A > B**

*   **RESPOSTA D**: É a melhor por criar uma trava com exceção e limite de 15MB, protegendo o celular do dono de travamentos fatais no render.
*   **RESPOSTA C**: Oferece a melhor estratégia visual (Estúdio de Boteco) para manter o DNA de "Especialista" sem pesar o processamento.
*   **RESPOSTA A**: Conecta corretamente a qualidade visual à retenção de 75% exigida no `CLAUDE.md` para o nicho de curiosidades.
*   **RESPOSTA B**: Valida a proposta com foco em direitos autorais e monetização, mas traz menos soluções práticas para o fluxo de trabalho.

## ESTRATEGISTA DO YOUTUBE
[respondido por gemini-3-flash-preview, reserva]
Aqui está a análise das propostas dos conselheiros:

### Avaliação das Respostas

**RESPOSTA A:**
*   **Base:** Cita corretamente o sucesso do vd018 e a regra de retenção de 75% (`CLAUDE.md`).
*   **Ponto Forte:** Identifica que o 3D "tosco" fere o DNA de "Especialista de Boteco" (`CLAUDE.md` §0e), aproximando o canal de conteúdo infantil (proibido).
*   **Risco:** Alerta corretamente sobre o tempo de render sem GPU (`edicao/logica_editor.md` §6).

**RESPOSTA C:**
*   **Base:** Usa dados de concorrência (`pesquisa/canais/avidamaravilha_edicao.md`) e a mediana do canal (`hall_da_fama`).
*   **Ponto Forte:** Sugere o cenário "Estúdio de Boteco" (HDRI + Chão PBR) para manter o foco e economizar render, preservando a identidade visual.
*   **Risco:** Cita números de canais externos (Zack D. Films) que, embora úteis, dependem da veracidade do arquivo `edicao/logica_editor.md` §6.

**RESPOSTA D:**
*   **Base:** Cita as reclamações #3 e #11 de `edicao/reclamacoes.md` sobre "3D lavado" e "fogo de bolas".
*   **Ponto Forte:** É a mais técnica e prática para quem opera pelo celular, sugerindo um limite de 15MB para assets e uma "flag de exceção" na trava R19 para não travar o canal caso não exista modelo disponível.
*   **Risco:** Foca muito na parte técnica da automação.

**RESPOSTA E:**
*   **Base:** Muito precisa ao citar `edicao/logica_editor.md` (§9) e `edicao/manual_edicao.md` (§9).
*   **Ponto Forte:** É a melhor em termos de organização do conselho, pois indica exatamente quais trechos dos arquivos devem ser **apagados** e substituídos para evitar duplicidade de regras.
*   **Risco:** Identifica que a estética unificada de modelos diferentes é SEM BASE NO CANAL.

---

### Veredito do Revisor

As respostas concordam que o 3D realista é essencial para o crescimento, baseando-se no sucesso do vd018 (20k views em 5h). A **Resposta E** é a mais eficiente para a organização dos documentos, enquanto a **Resposta D** oferece a melhor solução de engenharia para evitar que o dono (leigo no celular) trave o render ou a produção.

**RANKING: E > D > A > C**

*   **RESPOSTA E:** É a mais cirúrgica ao indicar quais parágrafos obsoletos dos manuais devem ser deletados para manter a organização.
*   **RESPOSTA D:** Oferece a melhor segurança técnica ao sugerir limite de peso de arquivo e flag de exceção para o pipeline não travar.
*   **RESPOSTA A:** Conecta muito bem a qualidade visual ao pilar psicológico de "Especialista" contra o "Infantil" definido no DNA do canal.
*   **RESPOSTA C:** Contribui com a ideia criativa do "Cenário de Boteco" para equilibrar realismo com simplicidade de renderização.

## OLHEIRO DO NICHO
### AVALIAÇÃO DOS CONSELHEIROS

* **RESPOSTA D**: A mais precisa do grupo. Acertou ao citar a referência técnica do nicho em `hall_da_fama/canais/avidamaravilha_edicao.md` (3D realista em Blender/stock) e foi a única que aplicou fielmente a proposta do dono ao prever a flag de exceção (`3D_primitivo_autorizado`) na trava R19 para evitar o travamento do pipeline quando não houver asset.
* **RESPOSTA E**: Excelente análise documental. Identificou a contradição direta em `edicao/logica_editor.md` (§9, item 9) e `edicao/manual_edicao.md` (§9, item 9), que permitiam expressamente "modelos low-poly feitos em código (pessoas, casas)", apontando exatamente o que precisa ser apagado.
* **RESPOSTA A**: Muito bem embasada em retenção (`CLAUDE.md`) e no histórico de reclamações (`edicao/reclamacoes.md` #3), mas falhou no plano prático ao propor uma trava R19 100% rígida, sem a flag de exceção solicitada pelo dono.
* **RESPOSTA B**: Válida no uso dos dados de visualização (vd018 e vd024), mas pecou por propor uma solução superficial e não detalhar a exceção da trava R19 no `viitu/montagem.py`.

---

RESPOSTA D: Destacou-se ao utilizar a referência de mercado (`hall_da_fama/canais/avidamaravilha_edicao.md`) e prever a flag de exceção da trava R19 para não bloquear a produção.
RESPOSTA E: Maapeou com precisão cirúrgica o trecho a ser removido em `edicao/logica_editor.md` (§9) que autorizava formas primitivas via código.
RESPOSTA A: Fez boa associação com as regras de retenção do canal, mas esqueceu de implementar a exceção no código da trava R19.
RESPOSTA B: Apresentou um plano de execução genérico e não tratou os cenários de exceção do pipeline.

RANKING: D > E > A > B