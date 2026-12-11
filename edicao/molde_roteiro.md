# MOLDE DO ROTEIRO DO VIITU (dono 01/12: "o roteiro é a coisa mais importante… vamos estruturar direito para não errar")
Extraído dos roteiros do canal COM o tempo real da voz (`projetos/*/palavras.json`). **Todo roteiro novo parte deste molde.**
**Contexto, propósito e promessa (dono 09/12, vd040): `edicao/estrutura_roteiro.md`** — este molde é dono do RITMO; aquele, do que cada batida PAGA.
Método de escrita: `.claude/skills/escada/SKILL.md` · verificador: `python3 -m viitu.roteiro_lint` (trava R20) · teste fixo:
`python3 -m viitu.roteiro_lint --calibrar`.

## 1. Prova (o que foi medido)
- **vd018 Stuka (17,8 s, 56 palavras): 90.796 views em 48 h** (96% feed de Shorts), duração média 0:19 num vídeo de 0:18 (assistido de
  novo), curva > 100% até ~0:12 e ~93% no fim, 70,2% continuaram assistindo (prints do dono 01/12). Recorde do canal.
- **vd004 bombeiros (45,6 s, 130 palavras): 90,8% de retenção média**, linha reta até 40 s (print do dono) — padrão-ouro.
- vd016 banheiro do trem e vd017 canhão que some: mesma família de roteiro (sem números de desempenho registrados aqui).

| Roteiro | palavras / s | Gancho | 1ª explicação | 1º "Mas/porém" | Virada final | Como o fim emenda no gancho |
|---|---|---|---|---|---|---|
| vd018 Stuka | 56 / 17,8 | 9 p, AFIRMAÇÃO paradoxal (0 s) | 29–41% ("a bomba pegava na hélice", "o segredo é o garfo") | 64% (11,8 s) | "Então o avião subia sozinho" 80% | "…e o cara nem sabia que" + «Esse avião quase se matava…» |
| vd004 bombeiros | 130 / 45,6 | 7 p + "de propósito", AFIRMAÇÃO | 25% ("é com mais fogo") | 13% (mito) e **"Mas tem um porém" 48%** | "Só que, se o vento virar…" 75% | termina em ponto (vídeo longo) |
| vd016 trem | 112 / 35,6 | "Olha pra baixo:" IMPERATIVO | 12–18% | **"Mas tem um porém:" 60%** | "Só que na Inglaterra…" 84% | "Então, antes de apertar a descarga," + «Olha pra baixo…» |
| vd017 canhão | 134 / 42,5 | 8 p + "De propósito." AFIRMAÇÃO | 21% ("O segredo é o coice") | **"Mas tem um porém:" 68%** | "O avião chegou…" 77% | "…ninguém mais se assusta quando" + «Esse canhão atirava e sumia…» |

**O que se repete (a fórmula):**
1. **Gancho = AFIRMAÇÃO/paradoxo/imperativo (≤ 10 palavras). NENHUM dos 4 é pergunta.** A pergunta que o Brasil busca vai no TÍTULO.
2. **O fim termina num CONECTIVO (que / quando / porque / antes de) e o gancho COMPLETA a frase** → o loop vira uma frase só.
3. **A explicação NÃO sai no começo:** só entre 20% e 45% do texto, depois de uma cena/aposta que mantém o gancho aberto.
4. **A virada ("Mas tem um porém") entra entre 48% e 68%, colada na resposta**, e traz um problema NOVO (não repete a resposta).
5. **Uma 2ª virada curta perto de 75–85%** ("Só que…", "Então…") fecha com a revelação final.
6. **~3,15 palavras/s, uma ideia nova a cada 2–3 s.** Zero enchimento: cada frase traz fato novo.

## 2. O ESQUELETO (preencha com os fatos do tema)
| # | Batida | Janela (do texto) | Palavras | O que entra | Stuka (modelo) |
|---|---|---|---|---|---|
| 1 | GANCHO | 0–3 s | ≤ 10 | afirmação paradoxal ou imperativo; "de propósito"; o absurdo já acontecendo | "Esse avião quase se matava com a própria bomba." |
| 2 | CENA / APOSTA | 10–25% | 7–11 | mostra a coisa em ação ou sobe a aposta (mito, risco, número) SEM responder | "Mergulhava na vertical com a sirene gritando." |
| 3 | RESPOSTA | 25–45% | 7–14 (1–2 batidas) | o porquê / o mecanismo, com fato concreto | "Soltou ali, a bomba pegava na hélice. O segredo é esse garfo: ele arremessa a bomba pra longe." |
| 4 | MAS / PORÉM | 48–68%, COLADO | 8–10 | problema novo que vira a mesa ("Mas tem um porém:") | "Mas no puxão pra subir, o piloto podia apagar." |
| 5 | TWIST / PAYOFF | 70–85% | 6–12 | revelação final que fecha o assunto (e liga ao espectador) | "Então o avião subia sozinho," |
| 6 | LOOP (fase 2, vd042+; antes: CTA-ponte) | 85–100% | 4–8 | **SEM pedido falado** (dono 11/12): a história continua com a consequência final e termina num CONECTIVO que o gancho completa; o payoff (5) já deve ter vindo até ~80% | "…e o cara nem sabia que" |

**O que cada batida paga (09/12):** 1 gancho abre a PROMESSA (coisa na tela) · 2 identidade (quem/o quê) + PROPÓSITO (pra quê, até 40%) · 3 problema do jeito óbvio · 4 truque · 5 limite · 6 resultado fecha a PROMESSA com número/consequência · 7 loop (única dúvida que sobra; sem CTA falado a partir do vd042). **Livro-caixa:** cada frase abre/fecha dúvida, ≤ 2 abertas juntas.
**Teste de substituição:** tire o tema, deixe o esqueleto, ponha o fato novo — se uma batida ficar sem fato novo, o tema não tem
material para 3 viradas e deve ser guardado.

## 3. Biblioteca (padrões que funcionam)
- **Ganchos (afirmação):** "Esse [coisa] [faz algo absurdo]." · "[Sujeito] está [fazendo X] de propósito." · "Olha pra baixo: [coisa]
  dá direto em [lugar]." · "Dizem que [mito absurdo]." (mito como paradoxo — a pergunta buscada fica no título)
- **Viradas:** "Mas tem um porém:" · "Mas no [momento], [problema novo]." · "Só que [consequência]." · "Mas ele dá um jeito:"
- **Pares fim → gancho (UMA frase):** "…nem sabia que | esse avião quase se matava" · "…ninguém mais se assusta quando | esse
  canhão atirava e sumia" · "…se inscreve, porque | esse tanque foi feito pra explodir" · "…Comenta aí, porque | dizem que o porco
  nunca viu o céu".
- **CTA-ponte (SUPERADO em 11/12 — só vd024–vd041; fase 2 não usa, BÍBLIA §0g):** PERGUNTA = "E você, [pergunta do mesmo fio, 1 palavra de resposta]? Comenta aí, porque…" · ELOGIO = "[qualidade
  do que o vídeo mostrou], igual você, inscrito do canal. Se não é, se inscreve, porque…". Alternar (`cta_tipo`).

## 4. Erros reais que o molde e o verificador barram (vd026, 01/12)
| Erro | Por que quebra | Como o molde corrige |
|---|---|---|
| "Ele até tenta: levanta, levanta… e trava." | 7 palavras narrando o que a imagem já mostra | cada frase traz fato novo; a voz interpreta, a imagem mostra |
| gancho respondido em 2,4 s ("o pescoço é curto…") | o espectador entende tudo e sai | explicação só a partir de 25%, depois de cena/aposta |
| "Pescoço curto e todo músculo" | gramática errada ("musculoso"), frase sem sujeito/verbo | toda frase tem sujeito+verbo; lista de erros de português do verificador; revisor externo |
| "…porque o porco não consegue…" + "Por que o porco não consegue…?" | o fim repete o começo (eco) | o fim é LEAD-IN do gancho (conectivo), gancho em afirmação |
| "E é sinal de confiança" + CTA sobre "confiança" | fato fraco e fora do fio (o céu) | fio condutor + coluna "liga com a anterior porque" no Mapa |

## 5. Checklist final (marcar TUDO antes de mostrar ao dono)
- [ ] gancho = afirmação/imperativo ≤ 10 palavras (a pergunta buscada vai no título)
- [ ] 56–70 palavras, ~18–22 s; frases ≤ 16 palavras; zero muleta/repetição/narração de imagem
- [ ] 1ª resposta a partir de 25%; "Mas" colado entre 48% e 68%; twist curto até ~85%
- [ ] fio condutor único; Mapa do espectador com "liga porque" em toda batida
- [ ] fim termina em CONECTIVO e lido + gancho = UMA frase nova, sem eco
- [ ] fato [INCERTO] fora do texto; português falado correto (sujeito+verbo, concordância)
- [ ] **(09/12)** toda coisa/nome tem identidade em ≤ 1 batida e aparece na tela · «pra quê» (propósito) dito até 40% · promessa do gancho paga no PAYOFF · só a dúvida do loop fica aberta (`## Entidades`, `Propósito:`, `## Livro-caixa de dúvidas`)
- [ ] `roteiro_lint` 0 ❌ · `--calibrar` ✅ · revisor de português (ou "ok" do dono quando o Gemini estiver sem cota)
