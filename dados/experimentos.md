# Experimento de formatos — INICIADO 15/12/2026 (dono: "Pode começar o teste de formatos")

**ENCERRADO em 29/12: o teste de formatos acabou com a repaginada (BÍBLIA §0k). Próximo experimento = 20 vídeos `cena_real`, meta 5,5 mil views. O texto abaixo é histórico.**

Detalhe e hipóteses: `dados/estrategia_canal.md` §1–3. Conselho: `dados/conselho/2026-12-15_1528_teste_de_formatos_dono_15_12_rod_zio_de_4_formatos.md`
(o presidente e 5 conselheiros falharam por erro de modelo; só os revisores reserva responderam: estrutura válida, 3 vídeos por formato é o mínimo e 5 o ideal, F4 passa dos 25 s e F2 não tem 3D = exceções do dono por vídeo, loop e CTA-ponte iguais em todos os formatos para o teste ser puro).

## Regras do teste (valem só para os vídeos marcados; BÍBLIA não muda)
- Cada vídeo do teste leva em `cenas.json` a chave `"excecao_dono": {"teste_formatos": "F2|F3|F4 — dono 15/12"}` (libera duração do F4 e a falta de 3D do F2).
- Constantes em todos: gancho nos 2 s, loop no 1º quadro, CTA-ponte (pergunta × elogio alternando), voz Otto, legenda, trilha, horário 06:00, só imagem livre (Pexels/Pixabay/Commons/domínio público/3D nosso).
- F1 (controle) = os vídeos que já fizemos, vd043–vd050 (mesmo período, mesmo pipeline). Não produzir mais F1 na 1ª rodada.
- 1ª rodada = 9 vídeos (3 de cada F2, F3, F4). Ao fim: comparar com o F1; se a diferença for grande, repetir até 5 por formato antes de mudar o padrão.
- Métricas (a rotina semanal preenche, 7 dias depois de cada post): mediana de views, % visto médio, inscritos/1.000 views, compartilhamentos.

## Definição dos formatos
- F2 flagrante real livre: 10–15 s, clipe real em 100% do vídeo (sem 3D), narração humorada, fecho em loop.
- F3 história de pessoa: 20–25 s, fotos/clipes reais da pessoa/lugar, 3D só se faltar imagem.
- F4 explicação longa: 45–60 s, mesma linha do 3D explicativo, com mais degraus de informação (nunca enrolar: cada frase um fato novo).

## Encaixe no lote 27–31/12 (mantém os temas já aprovados em 13/12; troca só a ordem)
| Dia | Vídeo | Tema | Formato do teste |
|---|---|---|---|
| 27/12 | vd051 | Roy Sullivan, 7 raios | F3 |
| 28/12 | vd052 | Ejetor do caça deixa mais baixo | F4 |
| 29/12 | vd053 | Hiroo Onoda | F3 |
| 19/12 18:00 | vd054 | Cabo do elevador (adiantado pelo dono; horário fora do padrão 06:00 e 2º vídeo do dia: comparar com cuidado) | F4 |
| 31/12 | vd055 | Corrente de retorno (NOAA real) | F2 |
| 01–04/01 | vd056–vd059 | a definir no /tema: 2×F2, 1×F3, 1×F4 | completam a 1ª rodada |

## Resultados
| Formato | Vídeos | Mediana views 7 d | % visto | Inscritos/1.000 views | Compart. | Conclusão |
|---|---|---|---|---|---|---|
| F1 controle (vd043–vd050) | 8 | — | — | — | — | — |
| F2 | — | — | — | — | — | — |
| F3 | — | — | — | — | — | — |
| F4 | — | — | — | — | — | — |


## Nota 16/12 (dono: formato "vídeo bruto + edição")
O dono apontou (Short da estátua "Karma", Polaco sem Polônia, 37 mil views — `analises_concorrencia/2026-12-16_polaco_sem_polonia_estatua.md`) que o formato dos canais grandes é achar o vídeo BRUTO do sujeito e editar por cima, como ele fazia antes (fase A, mediana 13,6 mil). Isso é o F2 ampliado: vale para qualquer tema em que exista filmagem real do sujeito. Prioridade de produção: tema com filmagem real licenciável → F2; sem filmagem → F3 com personagem 3D. Bloqueio: fonte legal de filmagem (ver `dados/fontes_de_imagem.md`).

## Rodada 2 — formatos d'A Vida é uma Maravilha (dono 20/12)
Estudo: `analises_concorrencia/2026-12-20_avida_formatos.md`. Foram 161 vídeos assistidos pelo Gemini; as views vêm da API.
Mediana d'A Vida de 01/10 a 13/12: processo 1,67 mi (n=41) · top N 5,07 mi (n=4) · achado temático 414 mil (n=50).
Nossa queda: fase A (dono editando clipes reais) 13,6 mil → fase 3D ~2,5 mil.

| Formato | O que é | Fonte da imagem | Duração |
|---|---|---|---|
| **F5 PROCESSO** | 1 bruto com 5–7 etapas de como algo é feito; a voz acompanha cada etapa e diz o PORQUÊ dela | 1 bruto do TikTok (`bruto_cronologico`) + até 3 clipes de apoio | 60–90 s |
| **F6 TOP 3** | 3 itens; a mesma frase-molde abre cada item; o mais forte vai por último | 1 bruto do TikTok por item (`bruto_livre`) | 60–90 s |
| **F7 ACHADO TEMÁTICO** | tema UAU + corrente de fatos surpreendentes | 8–12 clipes (TikTok cru + Pexels/Pixabay/Commons) | 60–90 s |

**Decisões do dono 20/12 (AskUserQuestion):**
- Duração 60–90 s, igual A Vida, SÓ nesses 3 testes; a regra geral de 25 s continua. A trava `roteiro_lint` aceita "Formato do teste: F5|F6|F7" com 185–285 palavras.
- Loop e CTA-ponte CONTINUAM (A Vida termina em corte seco; aqui o teste muda só o formato).
- VÁRIOS brutos do TikTok no mesmo vídeo, com as regras da exceção de 17/12: cru, neutro, áudio original desligado, crédito de cada autor na descrição. O dono assume o risco. Vale para F5–F7 (`excecao_dono.teste_formatos` = "F5|F6|F7 — dono 20/12").
- Fica o DNA: voz Otto, legenda amarela, seta vermelha, música de jogo antigo, ding, humor de boteco.
- Sem 3D quando houver imagem real (A Vida não usa 3D); `excecao_dono.sem_3d` com o motivo.
- Medida: mediana de views em 7 dias contra o F1 e a fase A. Com 1 vídeo por formato, é só pista; se algum passar de 13,6 mil, faz mais 2 do mesmo formato.
- **Conselho 20/12** (`dados/conselho/2026-12-20_0548_…`): aprovou com ajustes. 2 dos 5 conselheiros não responderam (erro de modelo).
  1. Começar pelo F5 PROCESSO (a maior aposta).
  2. No F6, abrir como papo de bar ("3 coisas absurdas que têm motivo genial"), nunca uma lista fria do tipo "número 3…". Personagem 3D só se encaixar.
  3. No F7, o conselho pediu 4–6 clipes para baixar o risco. Fica 6–12 fontes, porque A Vida usa 12 e a trava R1 limita cada fonte a 2 cenas. Clipe fraco sai.
  4. Ding, música de jogo antigo, legenda amarela, loop e CTA-ponte em todos.
- **Entregues 20–21/12 (todos com ENTREGA LIBERADA e o som novo da #47):** F5 vd059 ouro do lixo eletrônico (67 s) · F6 vd060 pontes que dão medo (75 s) · F7 vd061 rua do trem em Hanói (73 s). Datas: esperando o dono.

## Pulso 21/12 (rotina semanal; Analytics 01/10–21/12 + Data API)
| Fase (data do vídeo) | n | views (mediana) | passou do começo | % assistido (mediana) | duração | inscritos/1.000 |
|---|---|---|---|---|---|---|
| A 12–31/10 (edição do dono, clipe real) | 17 | 16.573 | 52% | 108% | 17 s | 1,4 |
| C 16/11–03/12 | 18 | 6.308 | 52% | 90% | 25 s | 1,0 |
| D 04–12/12 | 9 | 2.086 | 52% | 94% | 22 s | 1,8 |
| E 13–19/12 | 8 | 2.232 | 53% | 85% | 23 s | 1,4 |
- "Passou do começo" = visualizações engajadas ÷ views (proxy). Ficou igual: o que caiu foi o quanto assistem e revêem.
- Views do feed de Shorts por dia: ~16,7 mil (20–29/10) · ~4,9 mil (04–12/12) · ~2,6 mil (13–19/12).
- F2/F3/F4 ainda sem vídeo com 7 dias no ar (os do teste saem de 27/12 em diante). Sem conclusão de formato ainda.

## Pulso 28/12 (rotina semanal; Analytics fechado até 25/12 + contador público de 28/12 14:10 UTC)
| Semana | views/dia | inscritos ganhos | inscritos perdidos | saldo |
|---|---|---|---|---|
| 12–18/12 | 3,3 mil | 25 | 14 | +11 |
| 19–25/12 | 3,3 mil | 40 | 10 | +30 |

| Formato | Vídeos medidos | Views (mediana, contador) | % assistido | Inscritos/1.000 | Leitura |
|---|---|---|---|---|---|
| F1 controle (vd043–vd050) | 8 (7 com % assistido) | 1,5 mil (116 a 8,1 mil) | 87% | 1,4 | é o piso |
| F4 explicação longa (vd054 elevador, 54 s) | 1 | 1,9 mil | **95% de 54 s** | **4,2** | melhor em inscrito e em tempo; falta repetir |
| F5 processo (vd059 ouro, 68 s) | 1, com 3 dias | 1,4 mil | 51% (≈ 35 s) | 3,4 | cedo |
| F6 top 3 (vd060 pontes, 76 s) | 1, com 4 dias | 2,2 mil | 62% (≈ 47 s) | 1,4 | cedo |
| F7 achado (vd061 trem, 74 s) | 1, com 2 dias | 1,7 mil | sem dado | sem dado | cedo |
- **Mais forte da semana:** vd045 soro do cavalo, 8,1 mil (3,7x o normal), 93% assistido, 152% no primeiro segundo. **Mais fracos:** vd048 trégua de Natal, 116 views (só 33% passaram do começo), e vd047 micro-ondas, 1,2 mil.
- **Queda medida (vd045 × vd046):** o soro cai 21 pontos já no primeiro segundo e meio; o submarino perde do 4º ao 7º segundo e no corte final. A curva mostra ONDE a pessoa sai, não o motivo.
- **YouTube:** nenhuma mudança oficial do Shorts em dezembro. Continua valendo a de 01/10 (canal que PRINCIPALMENTE reenvia vídeo dos outros perde alcance; só narrar o que aparece não conta como original): ver `edicao/conhecimento_youtube.md` §1b.
- **Decisões propostas ao dono:** MANTER o teste CENA REAL (hoje, 18h, até 31/12) e o exagero limpo · PARAR máquina parada sem gente em risco (guindaste 1,5 mil, trem na curva 1,4 mil) · MUDAR nada antes de ver o Ejetor (F4, 29/12): se repetir perto de 4 inscritos por mil, a semana de 08/01 ganha 2 explicações longas.
- **1ª rodada fechada em datas:** F2 = vd056, vd055, vd058 · F3 = vd051, vd053, vd062 · F4 = vd054, vd052, vd066.
- **Semana 28/12–03/01:** cheia, menos vd063 (02/01 18h) e vd064 (03/01 06h), que esperam o "pode" do roteiro. Falta o /tema de 08/01 em diante.

## Teste CENA REAL 12–18 s (dono 25/12: "pode")
- **Pergunta:** vídeo curto, só com cena real de gente em ação, volta a prender como em outubro (108% assistido)?
- **Vídeos:** vd074 piso de abelhas (28/12) · vd075 aço em brasa (29/12) · vd076 descer do navio (30/12) · vd077 piloto vermelho (31/12), sempre às 18h.
- **O que é igual nos 4:** 17,2 a 17,5 s, 0% de 3D, brutos crus do TikTok com crédito, exagero limpo, som da ponte, legenda branca, CTA-ponte alternado e final que emenda.
- **Conferir em 02/01/2027:** mediana dos 4 contra os 10 anteriores (2,1 mil) e o % assistido contra 85%. Com 4 vídeos é INDÍCIO no máximo, não DADO.
- Dúvida aberta: o horário também muda (18h), então comparar com os outros vídeos das 18h antes de dar o mérito ao formato.
- **RESULTADO (02/01/2027, 17h UTC, API do YouTube):** abelhas 1.901 · aço 17.372 · navio 9.698 · piloto 2.404. Mediana **6.051 × 2,1 mil** dos 10 anteriores; 2 dos 4 passaram de 5,5 mil. Assistido: 87%, 112%, 104% (piloto ainda não saiu) × 85%.
- **Foi o horário?** Não parece: os 4 das 18h antes do teste (19, 24, 25 e 26/12) ficaram entre 1,4 e 2,2 mil. Eles eram mais longos (54 a 76 s), então a comparação não é perfeita.
- **Veredito: INDÍCIO forte a favor. Manter cena real curta**, com o filtro do 1º quadro (`dados/repaginada/o_que_estourou_2027-01-02.md`). Tema de onda não volta: decisão de 29/12.
- **De olho:** vd079 escavadeira (02/01 06h, geVUJGV7nVY) com 9 views em 8 h. Público, processado, sem restrição visível pela API. O YouTube ainda não testou o vídeo; não dá para julgar a cena. Conferir "Restrições" no Studio e ler de novo em 03/01.
