---
name: roteiro
description: Escreve o roteiro do Viitu Shorts (protocolo HISA) a partir do tema validado, com fatos verificados, gancho, virada e loop, já marcando onde entram animação, sons de função e impacto. Use quando o usuário digitar /roteiro ou pedir o texto/roteiro de um tema.
---

> **RÉGUA (25/12):** ler `dados/regua.md`. Antes de mostrar o roteiro, responder na ficha `resposta_tarde` (em que segundo sai a resposta) e `rever` (o que faz
> ver de novo). Exemplo do erro: o mergulhador deu a resposta entre 4 e 7 s de 24 e perdeu gente ali (113% → 91%).

## DONO 30/12 — QUAL ROTEIRO USAR (vem antes de tudo)
Assistir ao clipe cru **sem som**; a pergunta que ele causa escolhe o esqueleto: "como ele consegue?" → **segredo** (padrão) · "e agora, vai dar certo?" → **história**
(desfecho só no fim) · "opa, deu outro problema!" com 3 ou mais filmados → **corrente** · "o que isso vai virar?" → **passo a passo** · nenhuma pergunta → não vira vídeo.
Na dúvida, segredo; nunca forçar corrente. O formato não muda (`cena_real`, 15–25 s, pessoa no 1º quadro). Escrever o tipo no `notas.md` do vídeo.
Tabela e números: `dados/repaginada/roteiros.md`.

## DONO 22/12 (#49) — MOSTRAR A CONSEQUÊNCIA
Ler `edicao/manual_retencao.md`. No roteiro em corrente: problema → a imagem MOSTRA dar errado → volta a fita → conserto.
Nunca pular do aviso direto para o conserto (§6).

## DONO 24/12 — FRASE DE BOTECO E QUEM RECEBE (estudo ABRAhub + /conselho)
Todo roteiro novo anota duas linhas no `roteiro.md`: `Frase de boteco: "…"` (a comparação pop ou metáfora que a pessoa
repetiria, e que está no texto da voz) e `Quem recebe: …` (para quem ela mandaria o vídeo, e por quê). Sem resposta para
a segunda, o tema não está bom: voltar ao /tema. No storyboard, a cena 1 leva [Contraste], [Contradição] ou [Símbolo]
(`edicao/retencao_storyboard.md` §3).

## A REPAGINADA (dono 29/12, BÍBLIA §0k) — vale sobre TUDO abaixo
- Formato único `cena_real`: 15 a 25 s, 45 a 75 palavras. 1ª frase = a PESSOA + o absurdo que ela faz, com a cena já acontecendo ("Esse maluco levantou a escada inteira sozinho…").
- Depois: o truque em 2 ou 3 frases → "mas" com o risco ou a virada → piada de boteco ligada à cena → CTA-ponte → loop.
- Repete o FORMATO; muda a frase e o gatilho do gancho de um vídeo para o outro (não abrir dois seguidos com as mesmas 2 palavras).
- 3D só se a cena real não mostra o lado de dentro: 1 inserção de até 4 s. Boneco do canal, massinha e "Por que…" como abertura padrão saíram.

## MÉTODO OBRIGATÓRIO (dono 01/12, vd026 — "falta uma skill para construir isso direito")
Ler `edicao/molde_roteiro.md` (o molde oficial) e `.claude/skills/escada/SKILL.md` ANTES de escrever. O roteiro.md ganha a tabela **"## Mapa do espectador"** e só vai ao dono
depois de `python3 -m viitu.roteiro_lint <p>` dar **0 ❌** (é a trava R20 da montagem, vd026+). Sem enchimento, sem narrar o que
a imagem mostra, resposta do gancho só depois de 25%, payoff só depois de 50%, "Mas" colado, cada batida com fato novo.

## REGRA DO DONO 01/12 — DEGRAU COLADO (retencao_storyboard.md §0d)
- Depois de cada resposta/revelação, o próximo degrau ("Mas…", "Só que…") vem na frase seguinte, SEM frase de enchimento no meio (no vd018, "tipo estilingue" entre a resposta e o "Mas" derrubou a retenção de 108% para 100%).
- No storyboard, coluna "Degrau" + o segundo pós-resposta com a imagem mais forte (reação real engraçada ou personagem reagindo).

## REGRAS DO DONO 28/11 (2) — CLIMA + CTA-PONTE (BÍBLIA §0e)
- Clima "Especialista de Boteco": o texto conta o pulo do gato como o amigo que manja no bar (gíria leve, comparação pop, humor adulto).
- Partes: [GANCHO] [INÍCIO] [MEIO] [CTA] [FINAL]. O [CTA] liga no que acabou de aparecer, cai em 75–90% do vídeo e EMENDA no loop (ex.: "Você confiaria nessa porca ou ia de arame? Comenta aí, porque…"). Alternar `cta_tipo` pergunta × elogio com o vídeo anterior (ver o cenas.json dele). Duração (dono 28/11): alvo ~20 s, MÁXIMO 25 s (~55–75 palavras com o CTA).

## REGRAS DO DONO 28/11
- Voz = **Otto** (padrão do `viitu.voz`). Escrever pensando na ENTONAÇÃO: vírgula onde a voz respira, "…" onde suspende; o loop final termina em suspensão para soar como frase que continua no gancho (vd021: "e pra provar o maluco do inventor" soou como "vou provar o inventor").
- Storyboard marca a linha do CLÍMAX com "ÁPICE VISÍVEL: sim/não" (retencao_storyboard.md §0b): a ação principal aparece no instante em que acontece.

## REGRAS DO DONO 27/11
- **Música = biblioteca de JOGO ANTIGO** (`assets/musica/jogo_antigo/LEIA.md`): marcar `musica: jogo_antigo/<clima>/<faixa>.mp3` pelo gatilho do gancho, sem repetir a faixa do vídeo anterior.
- Gancho que promete pessoa/dedo/ação humana tem que ter esse quadro REAL no storyboard (vd021: prometeu dedo, mostrou salsicha).
- Terminar a resposta com o próximo comando (`/clipes`).

## REGRAS DO DONO 26/11 (valem sobre TUDO abaixo, inclusive o bloco de 24/11)
- **Alvo 12–18 s (~40–55 palavras); teto 30 s (~90) só se o tema exigir** (BÍBLIA §0c). Cortar informação, não acelerar.
- **Gancho nos primeiros 2 s** (≤ 6 palavras até a lacuna abrir) e retenção no vídeo todo: cada frase responde um pedaço
  e abre o próximo (micro-gancho), payoff no terço final (`edicao/retencao_storyboard.md`).
- **Loop narrativo:** a última frase volta para o gancho com sentido (não precisa ser a mesma palavra). Sem ponto final.
- **NÃO gerar voz aqui** (dono 26/11): a voz só sai depois do "aprovado" do roteiro final, no /editar.
- **PRIMEIRO 3 GANCHOS (dono 26/11):** antes do roteiro inteiro, mandar 3 variações do gancho (texto + quadro 0 +
  gatilho de `ganchos_gatilhos.md`) e esperar o dono escolher. Só depois escrever o resto.
- Junto do roteiro, entregar o **storyboard** (tabela do `retencao_storyboard.md` §3) para o dono aprovar antes do /clipes.

## REGRAS DO DONO 24/11 (o que não conflita com 26/11 continua valendo)
- **Padrão-ouro vd004 bombeiros:** 35–45 s, ~100–130 palavras (2,85/s), narração adulta, DNA do `CLAUDE.md` (humor
  malandro, comparação pop, gíria leve, pergunta direta ao espectador).
- **Gancho:** 1ª frase abre o loop de curiosidade em 1,5–2 s, sem introdução/contexto, casada com o quadro mais estranho.
  Modelos: "Piscou o olho, perdeu…", "Como sumir do mapa…", "Por que esses…", "Olha o que esse cara…". Escolher 1 dos 10
  gatilhos de `edicao/ganchos_gatilhos.md` e escrever qual no roteiro.md (variar entre vídeos).
- **Final:** termina na última palavra da revelação ou emenda no gancho (loop). PROIBIDO: CTA de inscrição/like no fim,
  resumo, moral, "da próxima vez…". Partes no roteiro.md: [GANCHO] [INÍCIO] [MEIO] [FINAL] (sem [CTA]).
- Pergunta ao espectador, se houver, vai no MEIO/FINAL como parte da história, nunca como encerramento.

# /roteiro: roteiro HISA que já nasce editável

> **Regras do dono:** `edicao/BIBLIA.md` (manda em tudo; não alterar sem autorização) · planta técnica: `edicao/formato.md`.
> **Formato:** as 5 partes da BÍBLIA viram as batidas do formato escolhido (`edicao/formatos.md` §1). Marque no roteiro.md: `Formato: <chave>`.

Pré-requisito: tema validado por `/tema` (prova ≥ 1M, lacuna PT-BR, categoria/gatilho fortes).

## 0. Antes de escrever (reclamações do dono — `edicao/reclamacoes.md`)
- **Explicação que dá para entender:** 1 ideia por frase; o trecho do mecanismo precisa caber num bloco 3D de 6–10 s
  (Bastidor). Ler em voz alta: se a explicação "acaba antes de começar", cortar informação, não acelerar.
- **Fato vivo:** o que o roteiro afirma no presente ainda é verdade HOJE? Buscar notícia recente do assunto
  (vd009: o avião "atual" já tinha sido trocado em julho; o texto teve de virar "o antigo avião conseguia").
- **Cada frase pede uma imagem que existe:** quem é citado (presidente, piloto, operário) aparece de verdade;
  marque `[PESSOA: ...]` para o /clipes buscar.
- **[SUPERADO 24/11 — sem CTA no fim; loop no lugar]** CTA INTERATIVO (BÍBLIA §1, antigo): ligado a um acontecimento do vídeo (o elogio/comparação nasce do que
  acabou de acontecer) e nunca igual ao de outro vídeo. "Engessado" = frase de carimbo, NÃO "sem CTA".
- **Roteiro marcado por partes:** `[GANCHO]`, `[INÍCIO]`, `[MEIO]`, `[FINAL]` no roteiro.md (sem [CTA]) (a trava R0 confere).

## 1. Formato (HISA 2.0 do dono — escolha pelo bruto/tema)
- **Tiro Curto 12–15 s = 30–38 palavras.** Curiosidade rápida, física bizarra, susto, gambiarra instantânea.
  **Re-hook cravado aos ~6 s** (palavra ~15): uma nova pergunta rápida ou virada de expectativa.
- **Bastidor 20–28 s = 50–65 palavras.** Engenharia, processo industrial, máquina pesada, trabalho manual:
  risco/problema → macete técnico real → **momento eureka** no fim.
- Voz: palavras ÷ 2,6 ≈ segundos (Otto, eleven_v4, com auto-cut). Contar antes de entregar.
- Tom adulto (25+), sem linguagem infantil; duplo sentido só se a cena entregar a oportunidade.

## 2. Estrutura (HISA)
1. **Gancho (≤ 3 s):** quebra de expectativa, objeto nomeado em ≤ 8 palavras + lacuna. Voz em 0,0 s. Nunca entrega a resposta.
   **Ouro parcelado:** depois do gancho, a explicação vem em pedaços enquanto a ação acontece (nunca tudo de uma vez).
2. **Desmistificação:** "A maioria acha X, mas…" → motivo real.
3. **Mecanismo:** o "porquê" que vira ANIMAÇÃO 3D (`/animacao`) no meio do vídeo — escreva frases curtas e visuais
   (cada frase = um passo que dá para desenhar).
4. **Virada:** "Mas tem um porém…" ou o re-hook → `impacto_em`.
5. **Conexão/consequência** (Brasil, vida de quem assiste) — opcional, só se for forte.
6. **Loop narrativo (sem CTA desde 24/11 — o texto abaixo é histórico).** Adaptar ao acontecimento do vídeo e variar a frase de vídeo para vídeo (referência do martim-pescador, ~200 inscritos em 10 mil views):
   "[sujeito] é [qualidade rara/admirável]… **igual você, inscrito do canal. Se não é, já se inscreve** pra [ver/saber]…"
   — o elogio liga o espectador ao tema e a frase suspensa emenda no gancho (loop). Ex.: "…uma engenharia genial,
   igual você, inscrito do canal. Se não é, já se inscreve pra ver se…". Na tela: "SE INSCREVE" + rosto/gesto positivo.
   (Dado do dono vale mais que a média dos canais de referência, que quase não usam CTA.)

## 2b. Fórmulas que funcionam (Hall da Fama — conferidas em 2+ vídeos de canais grandes)
**Gancho (escolha 1):**
- **A pergunta que o espectador faria:** "Por que não colocam tela no motor do avião?" / "Por que tampa tem anel que arrebenta?"
- **Alerta/proibição:** "Nunca faça isso…", "Não cometa o erro de…" + ação física já acontecendo (tartaruga, van do Japão).
- **Afirmação impossível:** "carne crua fora da geladeira por meses", "massa viva há 90 anos", "doce sem açúcar".
- **Hipótese comum derrubada:** "Você acha que é X… mas" (terremoto no Japão → espelho falso).
- **Ação estranha no frame 0** (alguém fazendo algo desconfortável/sem sentido) e a narração explica.
**Meio:**
- **Analogia do dia a dia** para o conceito difícil ("é queratina, igual sua unha"; "válvula de mão única").
- **Duas camadas de motivo** (ex.: clima + segurança) para sustentar até o fim; a 2ª camada é a virada.
- **História concreta > conceito** (o pão feito com a mesma massa desde 1932, não "fermentação").
- Narração SEM pausa longa: cada segundo traz informação nova (o auto-cut ajuda; o texto também).
**Fim:**
- **Guardar a cena mais satisfatória/reveladora para o terço final** ("lado de dentro" do espelho, o fatiamento,
  o resultado limpo) — é o que segura até o loop.
- Prova real (teste, câmera oficial) depois da explicação.

## 3. Evidências
Todo fato com [CONFIRMADO] + fonte ou [INCERTO]. Nada [INCERTO] no texto final.

## 4. Marcações para a edição (entregar junto)
- `impacto_em`: a frase da virada (1, no máx. 2).
- `destaques`: 6–10 palavras-chave (punch + legenda branca maior).
- `animacao`: quais frases viram animação e o que ela mostra (1 ideia por animação).
- `sfx_em`: só onde houver um GRÁFICO correspondente na tela (X no mito, ✓ na resposta, contador no número).
  Sem gráfico, não marque (som de função sem imagem soa aleatório e atropela a narração).
- `musica`: [superado 27/11 → `jogo_antigo/<clima>/<faixa>.mp3`, ver REGRAS DO DONO 27/11 no topo; trava R18] ~~escolher pela tabela "Trilhas por categoria" (`edicao/biblioteca_sons.md`)~~ a partir do GATILHO do roteiro
  (perigo → suspense rítmico; segredo → mistério; processo/máquina → phonk; dia a dia calmo → lo-fi; escala → épica;
  humor/bicho → brincalhona; virada humana → emocional; outro país → cultural gerada na hora).
- Título e descrição: ver `/publicar`.

## 5. Entregar ao dono
Texto final para a voz (em `projetos/<p>/roteiro.md`, seção "✅ TEXTO FINAL PARA A VOZ") + marcações +
duração estimada. Esperar "ok".
