---
name: escada
description: Escreve E REVISA o roteiro em escada do Viitu Shorts — cada batida traz um fato novo ou uma virada, ritmo rápido, sem enchimento, com a resposta do gancho só depois de o espectador ficar com a curiosidade apertada, o "Mas" colado e o Mapa do espectador. Use SEMPRE que for escrever, reescrever ou revisar um roteiro (dentro do /roteiro) ou quando o dono reclamar do texto.
---

# /escada — como escrever (e revisar) o roteiro do Viitu

## REGRA DO DONO 09/12 (vd040, /conselho) — CONTEXTO, PROPÓSITO, PROMESSA: ler `edicao/estrutura_roteiro.md` ANTES de escrever
- vd040 abriu 5 dúvidas ("que pedra? que cidade? por quê? pra quê?") e fechou 1. **A escada é um livro-caixa de dúvidas:** cada frase ABRE ou FECHA uma dúvida; ≤ 2 abertas juntas; só a do loop fica aberta no fim.
- **Nenhuma coisa entra sem identidade** (irmã de "ninguém entra sem apresentação"): nome próprio/termo raro ganha identidade em ≤ 1 batida e aparece na tela, ou sai do texto («o palácio do imperador», não «Cidade Proibida» solto).
- **Propósito:** o roteiro diz PRA QUÊ (quem quer o quê) até 40%. Fato "pra quê" sem fonte → pesquisar ou guardar o tema (nunca inventar).
- **Promessa:** a pergunta do gancho é paga no PAYOFF, com número/consequência.
- Processo novo: fatos (com quem/pra quê/onde/limite) → cartão do espectador (ele não sabe NADA) → livro-caixa → texto → teste do estranho → `roteiro_lint` (as seções `## Entidades`, `Propósito: … · chave: …` e `## Livro-caixa de dúvidas` são obrigatórias do vd040 em diante). Teto continua 25 s; as 5 partes da BÍBLIA continuam.

## REGRAS DO DONO 05/12 (vd031) — valem sobre tudo abaixo
- **É UMA HISTÓRIA** com início, meio e fim, uma corrente de causa → efeito. Ninguém entra sem apresentação ("a mulher DELE", nunca "a mulher" solta); cada frase responde "e daí?" da anterior; toda ligação de fato tem que estar no texto (ex.: o avião foi pro Japão → o Japão DEIXOU os americanos desmontarem). Linguagem de bar, não de jornal ("entregou o caça", não "pediu asilo").
- **Escrever PARA o tempo final** (~20–25 s, 56–75 palavras): o roteiro já nasce desse tamanho, coeso. NUNCA escrever um roteiro de 1 minuto e espremer/cortar até caber (foi o erro do vd031). Se a história não cabe com início, meio e fim, o tema é guardado ou o recorte muda ANTES de escrever.
- **O roteiro nasce dividido em CENAS:** cada trecho de frase é uma cena, com a emoção que ela precisa causar (ver `/clipes`). Escrever o texto já pensando na imagem de cada cena.
- **Não ser engessado:** as regras servem à história; se uma regra atrapalha a história ficar clara, mostrar ao dono e perguntar, em vez de entregar um texto quebrado.
- **Teste do bar:** ler como quem conta pro amigo. Se ele perguntar "quem?", "como assim?" ou "e daí?", reescrever.

> **ANTES DE TUDO: ler `edicao/molde_roteiro.md`** (o molde medido no Stuka/vd004/vd016/vd017: gancho em AFIRMAÇÃO, explicação só a partir de 25%,
> "Mas tem um porém" colado entre 48–68%, fim num conectivo que o gancho completa). Todo roteiro novo parte do esqueleto dele.
> Depois de escrever: `python3 -m viitu.roteiro_lint <p>` (0 ❌) e `python3 -m viitu.roteiro_lint --calibrar` (✅ tudo) quando mexer no verificador.

Dono 01/12 (vd026): "não parece bem escrito… 'ele tenta, levanta e trava' é encher linguiça. Nosso ritmo é rápido." Este é o
método. Ele só termina quando `python3 -m viitu.roteiro_lint <p>` der **0 ❌** (e é a trava R20 da montagem, vd026 em diante).

## 1. A régua (o que um roteiro bom do canal tem — medido no vd018 Stuka, 90 mil views)
- **56–70 palavras** (~18–22 s a 3,15 palavras/s), máximo 75. **Cortar informação, nunca encher.**
- **Cada BATIDA (linha do texto) traz 1 fato novo ou 1 virada.** Nada de frase que só "prepara" ou "narra".
- **Frase ≤ 16 palavras**; gancho ≤ 10 palavras. Verbo de ação, número, objeto concreto. Linguagem de rua.
- **A imagem mostra, a voz interpreta.** Proibido narrar o que a tela já mostra ("ele levanta, levanta e trava").
  A voz diz o SENTIDO ("a cabeça trava: o pescoço é feito pra fuçar").
- **Zero muleta**: "até", "olha só", "pois é", "ou seja", "na verdade", "basicamente", "né". **Zero repetição** de palavra.
- **Suspense vem do corte e da pergunta aberta, NÃO de palavra a mais.** Quer prender? Abra uma pergunta nova, não estique a frase.
- **Comparação pop ("igual tiozinho com torcicolo") só se for MAIS CURTA que a explicação que ela substitui** e vier colada
  no fato. Comparação solta entre a resposta e o "Mas" derruba retenção (vd018: "tipo estilingue", 108%→100%).

## 2. A escada (ordem das batidas)
`GANCHO → APOSTA → RESPOSTA → MAS → PAYOFF → (TWIST) → loop` (fase 2, vd042+: SEM CTA-ponte falado; até o vd041: … → CTA-ponte → loop)
| Batida | Função | Regra de tempo |
|---|---|---|
| GANCHO | pergunta/paradoxo na 1ª frase | ≤ 10 palavras (≤ 3 s) |
| APOSTA | aumenta o que está em jogo SEM responder (mito, risco, "dizem que…", número assustador) | mantém o gancho aberto |
| RESPOSTA | a explicação (o porquê / o mecanismo) | **só depois de 25%** do texto — antes disso o espectador entende tudo e sai |
| MAS | a virada, **COLADA** na resposta (batida seguinte, sem enchimento) | começa entre 40% e 85% do texto |
| PAYOFF | o truque / a revelação que o espectador esperava | **só depois de 50%** |
| TWIST | um 3º degrau curto que muda o olhar (opcional, ≤ 8 palavras) | logo antes do CTA |
| ~~CTA-ponte~~ (superado 11/12, BÍBLIA §0g) | fase 2: nenhum pedido falado; `cta_tipo` "nenhum" | o loop é o fecho (suspenso no conectivo) |

**O erro do vd026 v1:** o GANCHO foi respondido em 2,4 s (a voz já dava o porquê) e o resto só confirmava. Se uma batida
responde TUDO, o vídeo acabou ali. Cada resposta tem que **abrir a próxima pergunta** (Mapa do espectador, abaixo).

## 2b. FIO CONDUTOR e CTA com nexo (dono 01/12, vd026 v2: "o texto não tem nexo")
- **Um fio só do começo ao fim** (no porco: o CÉU). Toda batida decorre da anterior ("e daí? então?"). Batida nova que não se
  liga ao fio (ex.: "sinal de confiança" num vídeo sobre olhar pro céu) = cortar. **Não inventar degrau só para ter degrau.**
- **Fato [INCERTO] (fonte fraca) NÃO entra no texto** — sai ou vira pergunta ao dono ANTES de escrever em volta dele.
- **CTA inteligente = a pessoa interage SEM perceber que o vídeo acabou, e o fim emenda no começo:**
  1. a pergunta do CTA é sobre o MESMO fio do vídeo e fácil de responder em 1 palavra (no porco: "quando olhou pro céu pela
     última vez?");
  2. o CTA entra com a prova ainda na tela (nunca despedida, resumo ou moral);
  3. a ÚLTIMA frase termina suspensa e é a que o GANCHO completa (ex.: "…porque o porco não consegue…" → "Por que o porco
     não consegue olhar pro céu?"). Ler o fim + o começo em voz alta: tem que soar uma frase só.
- **Teste final:** leia só as 3 últimas batidas + o gancho. Se alguém perguntar "o que uma coisa tem a ver com a outra?", reprovou.

## 2c. PORTUGUÊS FALADO e LOOP sem eco (dono 01/12, vd026 v3: "pescoço curto e todo músculo… tá gramaticalmente errado… o fim repete o começo")
- **Toda frase tem sujeito + verbo** e soa natural FALADA. Frase nominal só se for resposta curtíssima e óbvia. Cuidado com
  concordância e palavras inexistentes: "todo músculo" ✘ → "musculoso"; "curto e todo músculo" ✘ → "curto e musculoso".
- **Frase de ligação:** entre uma batida e a seguinte tem que haver ponte lógica ("Em pé, não tem jeito:" liga o mito à explicação).
- **LOOP SEM ECO:** o fim é um LEAD-IN do gancho, nunca uma repetição dele. Ler FIM + COMEÇO em voz alta: tem que ser UMA frase
  gramatical e nova. ✘ «…porque o porco não consegue…» + «Por que o porco não consegue…?» (eco). ✔ «…Agora me diz aí nos
  comentários…» + «Por que o porco não consegue olhar pro céu?» (o gancho vira a pergunta do quiz). O verificador barra eco.
- **Revisor independente:** `python3 -m viitu.revisor_pt <p>` (Gemini lê como português falado e acha frase quebrada, falta de
  ligação, loop com eco, CTA ruim) → corrigir todo GRAVE. Se o Gemini estiver SEM COTA, mostrar ao dono o texto + a emenda do
  loop lida inteira e, com o "ok" dele, gravar `"revisao_pt_ok": "dono aprovou o texto em <data>"` no cenas.json.

## 3. Processo (fazer nesta ordem; mostrar ao dono só no fim)
1. **Fatos** com fonte (`[CONFIRMADO]`/`[INCERTO]`); o que for só observação de site fraco vira texto cauteloso ou sai.
2. **Rascunhar as batidas** como tabela: GANCHO / APOSTA / RESPOSTA / MAS / PAYOFF / TWIST / CTA, 1 fato por batida.
3. **Escrever o texto** (1 batida = 1 linha; português falado; a pontuação guia a entonação; o loop termina suspenso).
4. **Teste do corte:** apague cada frase; se o vídeo continua fazendo sentido, a frase é enchimento → cortar.
5. **Teste do espectador:** leia como quem está passando o feed — em qual palavra eu sairia? Corrigir esse ponto.
5b. **(09/12) Teste do estranho + livro-caixa:** ler como quem nunca ouviu falar do tema; toda palavra/coisa sem identidade ganha identidade ou sai; preencher `## Entidades` e `## Livro-caixa de dúvidas` (modelo: `edicao/fixtures_roteiro/bom_stuka_estrutura.md`).
6. **Mapa do espectador** (tabela no roteiro.md, uma linha por linha do texto):
   `| # | Batida (resumo) | O espectador fica sabendo | Pergunta que fica aberta | Tipo | Liga com a anterior porque |`
   Nenhuma linha (menos a última) pode ter "—" em "pergunta aberta", e TODA linha (menos a 1ª) precisa dizer por que liga com a anterior. Tipos: GANCHO, APOSTA, RESPOSTA, MAS, PAYOFF, TWIST, CTA
   (pode juntar: `MAS/PAYOFF`).
7. `python3 -m viitu.roteiro_lint <p>` → corrigir até **0 ❌**; ⚠️ explicar ou corrigir.
8. **Mostrar ao dono:** o texto, o Mapa (resumido em 1 linha por degrau) e o que cada degrau faz o espectador SENTIR.
   Não gerar voz antes do "ok".

## 4. Modelos do canal
- ✅ **vd018 Stuka:** "Esse avião quase se matava com a própria bomba. / Mergulhava na vertical com a sirene gritando. Soltou
  ali, a bomba pegava na hélice. / O segredo é esse garfo: ele arremessa a bomba pra longe. Mas no puxão pra subir, o piloto
  podia apagar. Então o avião subia sozinho, e o cara nem sabia que" — 3 batidas, todas com fato novo, "Mas" colado, payoff a 64%.
- ❌ **Enchimento:** "Ele até tenta: levanta, levanta… e trava." (7 palavras, 0 fato novo, a imagem já mostra).
- ❌ **Resposta cedo:** "Por que o porco não consegue olhar pro céu? O pescoço dele é curto…" (porquê em 2,4 s).
- ✅ **Mesmo tema, escada:** hook → "Dizem que ele nunca viu o céu na vida." (aposta) → "A culpa é do pescoço: curto e todo
  músculo, feito pra fuçar." (resposta, a 28%) → "Mas ele dá um jeito: deita de barriga pra cima." (MAS/PAYOFF) → "E é sinal de
  confiança." (twist) → CTA.

## 5. Entregar
`projetos/<p>/roteiro.md` com: texto final (1 batida por linha) · Partes · **Mapa do espectador** · Marcações · Fatos.
Terminar com o próximo comando (`/clipes`).
