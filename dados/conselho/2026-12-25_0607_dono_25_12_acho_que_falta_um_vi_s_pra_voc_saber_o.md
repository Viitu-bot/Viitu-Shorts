# Conselho do canal — 25/12/2026 06:07

**Proposta do dono:** Dono 25/12: 'acho que falta um viés pra você saber o que é ruim ou bom… estudar o algoritmo do YouTube e o meu nicho nesse algoritmo… algo maleável, preenchido durante o workflow, que nunca esqueça… os vídeos devem sempre ter a qualidade melhor mixada'. E: 'o Abraham fala que o canal dele tem uma estética, de maneira técnica (exagero limpo)… atribuir isso ao canal, parecido com o clima'. PROPOSTA: (1) RÉGUA DO CANAL: arquivo vivo dados/regua.json com faixas bom/médio/ruim calculadas dos 63 vídeos (% assistido >=105%: 15 de 20 passaram de 10 mil views; <85%: 0 de 14) e critérios por etapa, cada um com nível de certeza (dado do canal, indício, aposta) que sobe ou cai conforme os resultados. (2) FICHA por vídeo (projetos/<p>/ficha.json) preenchida em cada etapa do fluxo; sem ela a prévia e o render não rodam. (3) NOTA DE SOM no vídeo pronto: volume -14 LUFS, pico, palavras entendidas por um reconhecedor de fala simulando alto-falante de celular, altura da música no celular; barra a entrega. Medido: volume sozinho NÃO separa vídeo reclamado de aprovado; o ouvido do dono é registrado e calibra. (4) A mixagem que o dono elogiou (som_v2, música constante -11 dB, usada só em 3 vídeos longos) vira o padrão de todo vídeo novo. (5) ESTÉTICA TÉCNICA: 'situação exagerada, imagem de verdade' (exagero no acontecimento, nunca na física), imagem clara sem borda escura, cor de assinatura, mesma legenda, câmera e som em todo vídeo. O que manter, cortar ou ajustar?

# DECISÃO DO PRESIDENTE

(sem resposta: todos os modelos falharam)

---
# Opiniões (anônimas na revisão)

## A — OLHEIRO DO NICHO
[respondido por gemini-3-flash-preview, reserva]
**1. VEREDITO**
Aprovar com ajuste. A proposta profissionaliza o "feeling" do dono e alinha o canal aos líderes do nicho (*A vida é uma maravilha* e *General TV*).

**2. O QUE A PROPOSTA CONTRADIZ OU DUPLICA**
*   **Duplica:** A Nota UAU do `/tema` (BÍBLIA §0h) e as travas R0-R19 da `viitu.montagem` (reclamacoes.md). A `regua.json` deve ser a evolução dessas travas, não algo novo em paralelo.
*   **Contradiz:** A mixagem atual da `especificacao.json` (música a -16 dB). A nova regra de -11 dB (som_v2) passará a ser o padrão absoluto.

**3. BASE**
*   **Retenção:** "4 vídeos > 20 mil views tinham > 105% de visualização média" (BÍBLIA §0c). Isso valida o uso da métrica de 105% na `regua.json`.
*   **Som:** Reclamação #47 (dono 20/12) e #48 (dono 21/12) provam que a mixagem técnica falhou onde o "ouvido" do nicho acerta.
*   **Nicho:** *A vida é uma maravilha* usa música constante ~6-7 dB abaixo da voz (reclamacoes.md #48) e foley tátil alto (avidamaravilha_edicao.md), o que valida a estética de "exagero limpo" e a mixagem `som_v2`.
*   **Estética:** O uso de "situação exagerada + imagem real" já é o sucesso de ganchos como "Piscou o olho, perdeu o dedo" (identidade.md §1).

**4. RISCO PARA O CANAL**
*   **Métrica Fria:** O validador de LUFS/pico pode aprovar um som "tecnicamente correto" que soe como "zoeira de fundo" (Reclamação #47), se não houver a classificação do que o som *parece* (Earshot).
*   **Perda de Identidade:** O "exagero limpo" do Abraham (SEM BASE NO CANAL) não pode apagar o "Especialista de Boteco" (BÍBLIA §0e). O Viitu é malandro, não um documentário asséptico.

**5. COMO FARIA (O AJUSTE CONCRETO)**
1.  **Regra de Ouro:** Criar `dados/regua.json` com o gatilho: se Retenção 2s < 70% ou Total < 85%, o molde do roteiro é bloqueado para o próximo vídeo (BÍBLIA §0b).
2.  **Mixagem:** Atualizar `especificacao.json` para música fixa em -11 dB e Ambiência em -26 dB (Reclamação #47).
3.  **Ficha Obrigatória:** O comando `/editar` só libera o render se a `ficha.json` der "OK" para: Sujeito na tela ≥ 40% (BÍBLIA §0i) e Choque na cena 1 (storyboard §3).
4.  **Som:** Manter o `viitu.ouvir` (Earshot) para barrar sons que não soem como o pedido (BÍBLIA §4), usando a IA para conferir se a voz está "abafada" pela música de -11 dB.
5.  **Estética:** No `/direcao`, exigir sempre um "Momento Choque" visual (storyboard §3) que seja um exagero da realidade (ex: a trena frouxa, o porco deitado), mantendo a imagem limpa e saturada (especificacao.json).

Próximo comando: **`/tema`** (para aplicar a nova régua no próximo lote).

## B — ANALISTA DE RETENÇÃO
(sem resposta: todos os modelos falharam)

## C — GUARDIÃO DO DNA
(sem resposta: todos os modelos falharam)

## D — ESTRATEGISTA DO YOUTUBE
[respondido por gemini-3-flash-preview, reserva]
1. **VEREDITO**: Aprovar com ajuste. A padronização resolve as reclamações de mixagem (#47, #48), mas a "Nota de Som" automática não pode ignorar o ouvido do dono (BÍBLIA §6).

2. **O QUE A PROPOSTA CONTRADIZ OU DUPLICA**:
   - **Duplica**: O `dados/desempenho.md` já registra métricas de sucesso (BÍBLIA §0h). A `regua.json` deve ser alimentada por ele.
   - **Contradiz**: A música a -11 dB no `som_v2` contradiz o valor de -16 dB da `edicao/especificacao.json`. Se mudar, a regra oficial precisa ser atualizada.
   - **Duplica**: A "Estética Técnica" já existe em parte na BÍBLIA §0f (3D bonito) e §0i (sujeito na tela).

3. **BASE**:
   - **Dados do canal**: 15 de 20 vídeos com retenção ≥105% passaram de 10 mil views; abaixo de 85% nenhum passou (Dado citado na sua proposta, baseado em `dados/desempenho.md`).
   - **Preferência do dono**: "Gostou: o cartão de notícia e a mixagem da música/voz" (Reclamação #49, sobre o `som_v2`).
   - **YouTube Oficial**: O algoritmo prioriza "Quantos escolheram assistir" e a retenção para recomendar no feed (`edicao/conhecimento_youtube.md`).
   - **YouTube Oficial**: "Originalidade substancial" (narração, edição, explicação) protege contra a política de conteúdo reutilizado (`edicao/conhecimento_youtube.md`).

4. **RISCO PARA O CANAL**:
   - **Baixo**: Padronizar o `som_v2` elimina o risco de "zoeira de fundo" (Reclamação #47) e "filme mudo" (Reclamação #26).
   - **Médio**: Se a "Estética Técnica" for aplicada de forma robótica, o canal pode cair na política de "Conteúdo Inautêntico" (produção em massa sem alma), mas o roteiro de "Especialista de Boteco" (BÍBLIA §0e) protege contra isso.
   - **Nulo**: O risco de Content ID é controlado usando música pelo app ou da biblioteca licenciada (`edicao/conhecimento_youtube.md`).

5. **COMO FARIA**:
   - **Ajuste na Mixagem**: Atualizar `edicao/especificacao.json` para música em -11 dB (padrão `som_v2`) e ambiência em -26 dB (Reclamação #47).
   - **Trava de Qualidade**: Criar a skill `/ficha` que gera o `projetos/<p>/ficha.json`. O comando `/editar` só libera o render se a ficha tiver "OK" em: Sujeito na Tela (BÍBLIA §0i), Choque na Cena 1 (storyboard §3) e Mixagem som_v2.
   - **Régua Viva**: O comando `/analisar` deve atualizar automaticamente a `dados/regua.json` comparando o vídeo novo com a média do canal.
   - **Estética**: Fixar a legenda branca quicando (Visual v2) e o cartão de notícia como padrão em `edicao/identidade.md`.

Próximo passo sugerido: `/tema` para o primeiro vídeo de janeiro com as novas regras.

## E — CAÇADOR DE CONTRADIÇÕES
(sem resposta: todos os modelos falharam)

---
# Revisões

## ANALISTA DE RETENÇÃO
[respondido por gemini-3-flash-preview, reserva]
**VEREDITO**: Aprovar a proposta. A criação da `regua.json` é urgente, pois os dados do canal provam que vídeos com retenção abaixo de 85% têm 0% de chance de passar de 10 mil views (Dados do Canal), enquanto 75% dos que superam 105% de retenção batem essa meta.

**ANÁLISE DA RESPOSTA A**
*   **Pontos Fortes**: Identificou com precisão a contradição entre a nova mixagem (-11 dB) e a antiga `especificacao.json` (-16 dB). Foi perspicaz ao notar que a "Nota de Som" automática pode falhar onde o ouvido humano detectou erros antes (Reclamação #47).
*   **Base**: Citou corretamente a BÍBLIA §0c (retenção), Reclamações #47 e #48 (som) e a identidade do canal na BÍBLIA §0e.
*   **Contribuição**: A sugestão de usar o `viitu.ouvir` (Earshot) para validar se a voz não foi abafada pela música de -11 dB é essencial para a retenção.

**ANÁLISE DA RESPOSTA D**
*   **Pontos Fortes**: Trouxe uma visão de segurança jurídica e de plataforma ao citar "Originalidade Substancial" (`edicao/conhecimento_youtube.md`), o que protege o canal de punições por conteúdo reutilizado (SEM BASE NO CANAL).
*   **Base**: Citou os dados de desempenho (15 de 20 vídeos) e a Reclamação #49 sobre a preferência do dono pelo `som_v2`.
*   **Contribuição**: A ideia de automatizar a atualização da `regua.json` via comando `/analisar` economiza tempo operacional do dono leigo.

**RANKING: A > D**

**RESPOSTA A**: É a mais técnica e focada em retenção, protegendo o "feeling" do canal (BÍBLIA §0e) contra uma automação robótica que poderia estragar o áudio.
**RESPOSTA D**: É eficiente em termos de fluxo de trabalho e segurança de diretrizes, mas menos detalhista na aplicação da estética técnica pedida pelo dono.

## GUARDIÃO DO DNA
[respondido por gemini-3-flash-preview, reserva]
**RESPOSTA A:** É a mais precisa ao identificar que a `regua.json` deve evoluir das travas de `reclamacoes.md` e ao proteger o DNA de "Especialista de Boteco" (BÍBLIA §0e) contra uma estética puramente documental.

**RESPOSTA D:** É tecnicamente sólida ao validar o `som_v2` com a Reclamação #49 e ao alinhar a "Estética Técnica" com as políticas de originalidade do YouTube (`conhecimento_youtube.md`).

**RANKING: A > D**

## CAÇADOR DE CONTRADIÇÕES
(sem resposta: todos os modelos falharam)

## ESTRATEGISTA DO YOUTUBE
(sem resposta: todos os modelos falharam)

## OLHEIRO DO NICHO
[respondido por gemini-3-flash-preview, reserva]
Abaixo está a avaliação da única resposta disponível (D), visto que as outras falharam tecnicamente.

**Avaliação da RESPOSTA D:**
A resposta está fortemente embasada nos arquivos do canal. Ela identificou com precisão a contradição técnica entre a nova proposta de mixagem (-11 dB) e a regra atual no arquivo `edicao/especificacao.json` (-16 dB). O uso dos dados de retenção (105% vs 85%) para validar a "Régua" é o ponto mais forte, pois conecta a métrica ao resultado de visualizações (10 mil views). A sugestão de automatizar a trava de renderização via comando `/ficha` é prática para um dono que opera pelo celular. A menção ao risco de "Conteúdo Inautêntico" mostra visão estratégica de nicho (SEM BASE NO CANAL, mas citando a proteção do roteiro §0e).

**Avaliação das RESPOSTAS B, C e E:**
Não houve conteúdo para avaliar; os modelos falharam na geração.

---

**RANKING: D > B = C = E**

**D:** Única resposta válida, precisa ao identificar conflitos de decibéis e excelente ao transformar dados de retenção em regras práticas de workflow.
**B:** Falhou ao não apresentar resposta.
**C:** Falhou ao não apresentar resposta.
**E:** Falhou ao não apresentar resposta.