# Curto ou longo no canal "E se você…"? (pergunta do dono, 31/12/2026 à noite)
Dono viu o teste do pastel (1min23, em pé): "Eu gostei de tudo, achei que ficou muito bom. A única coisa é que o canal que eu tinha mostrado são vídeos longos… Eu quero fazer vídeos longos também."
Números: YouTube Data API, 01/01/2027 ~00h20 UTC, 35 canais brasileiros de `onda_e_se_canais.json` + TOI + O Cara Mais Inteligente do Mundo. Para repetir: `python3 viitu/curto_longo.py saida.json`.

## O que foi medido
- **TOI:** 42 longos, 0 curtos, 16 min no meio, mediana 4,82 mi.
- **O Cara Mais Inteligente do Mundo:** 6 curtos (mediana 511 mil, maior 7.418.064) e 4 longos de ~7 min (mediana 11,6 mil, maior 28.343). O curto estourou e quase ninguém foi para o longo.
- **Os 10 maiores brasileiros:** de 87% a 100% das views vêm do longo.
- **Jubileu:** 47 curtos com mediana 12.650; 10 longos com mediana 228.
- **Curtos em canal fraco** seguram 1 a 5 mil views; longo em canal fraco fica em ~100.
- **Duração do longo** (canais com mediana acima de 5 mil): 6–8 min 24,6 mil · 10–13 min 21,8 mil · 13–17 min 32,2 mil. A diferença é pequena: não precisa de 16 min.
- **Quem estoura, estoura cedo:** 17 dos 35 tiveram algum longo acima de 100 mil; 9 no 1º longo e 13 até o 3º. Os outros 18, nunca.
- **"Parar o tempo" em longo já existe:** 117 mil (Quase Possível), 51 mil (Mundo Curioso), 4,8 mil e 695. O tema puro não garante; a graça tem que ser o pastel, as 5 mordidas e o Beto.
Limite: é correlação, e a lista foi achada pela busca, que mostra mais quem deu certo.

## Dinheiro (páginas oficiais do YouTube, lidas em 31/12)
- Hoje: 1.000 inscritos + 4.000 horas de longo em 12 meses, ou 10 mi de views de curto em 90 dias. **De 01/02/2027 em diante: 8.000 horas ou 20 mi** (answer/12843009). Views de curto não contam nas horas (answer/72851).
- Anúncio no meio do vídeo só a partir de 8 min (answer/6175006).

## O que cabe na nossa produção (medido no pastel: 1.380 letras e 1.003 desenhos em 83 s, ~12 desenhos por minuto)
| | 8 min |
|---|---|
| Voz | ~8.100 letras |
| Desenhos | ~5.760, ~8 h de máquina |
Voz do plano atual: ~30 mil letras por mês; o Viitu usa ~11,5 mil (1 por dia, ~380 cada). Sobram 2 longos por mês. Até 14/01 restam 8.445 letras, contando as do Viitu.

## Proposta de 31/12 (REVISTA em 01/01, ver a última seção: o curto também funciona sozinho)
1. Canal novo = longo, deitado, ~8 min. Curto só como chamada, recortado de cada longo.
2. 1º longo = a história inteira do pastel, com os mesmos bonecos e lugares.
3. Teste de 3 longos. Se nenhum passar de 10 mil views em 7 dias, parar e rever.
4. Viitu Shorts continua igual, separado.

---
# Em que outra língua? (pergunta do dono, 31/12 à noite)
"em qual outro idioma podemos fazer e adaptar o conteúdo". Medido com `python3 viitu/e_se_linguas.py saida.json` (01/01 ~01h UTC): mesma busca em 14 línguas, só vídeo longo, só canal nascido de 15/08/2026 para cá com 40% ou mais de títulos "e se". A busca mostra mais quem deu certo; serve para comparar línguas, não para prever.

| Língua | Canais novos | Mediana > 50 mil | Com vídeo > 1 mi | Maior |
|---|---|---|---|---|
| Português | 8 | 2 | 4 | 1,99 mi |
| **Espanhol** | 15 | 5 | **6** | 3,35 mi |
| Inglês | 15 | 5 | 4 | 6,65 mi |
| Indonésio | 9 | **6** | 2 | 1,29 mi |
| Árabe | 9 | 3 | 1 | 1,44 mi |
| Turco | 13 | 2 | 0 | 747 mil |
| Coreano | 8 | 1 | 0 | 324 mil |
| Russo | 2 | 1 | 1 | 1,22 mi |
| Francês 5 · Polonês 9 | | 0 | 0 | |
| Alemão, italiano, híndi, japonês | | 0 | 0 | quase ninguém, não prova vaga |

- O vídeo de 47 mi do TOI tem título em 15 línguas, espanhol e português entre elas.
- **Pago por país:** só achei número confiável para Shorts (AIR): México 0,040, Brasil 0,045, Indonésia 0,012, EUA 0,328 dólar por mil. Para vídeo longo, não achei tabela confiável.
- **Regras (YouTube):** dublagem automática de vídeo em português sai só em inglês e espanhol, sem edição (answer/15569972). Voz própria em outra língua no MESMO vídeo precisa dos recursos avançados (answer/13338784), que abrem com documento ou vídeo do rosto, ou com ~30 dias de canal ativo (answer/9891124). O YouTube diz que quem põe voz própria tem em média 25% do tempo assistido vindo da outra língua (blog, número deles).

**Recomendação: espanhol, como segunda voz no mesmo canal.** A história já serve: pastel vira empanada (mesmo desenho), Beto é apelido também em espanhol, final do bairro, prova e mudança são iguais. Adaptar a piada, não traduzir.
Para isso, o longo nasce com pouca palavra escrita no cenário. Voz em duas línguas = ~16 mil letras por vídeo de 8 min: no plano atual, 1 longo por mês junto com o Viitu; o plano de US$ 22 (121 mil letras) cobre uns 6.
Nada decidido; esperando o dono.

---
# CORREÇÃO 01/01/2027: curto funciona, sim (dono: "Tem conteúdo desse em vídeo curto?")
**Erro meu de 31/12:** a lista de 35 canais foi montada só com canais que têm vídeo LONGO; por isso o curto parecia fraco. Medido de novo procurando direto por curto: `python3 viitu/e_se_curtos.py saida.json` (01/01 18h UTC, Shorts em português desde 15/10).
- **46 canais** nascidos de 15/09/2026 para cá com 5 ou mais curtos "e se" (últimos 50 vídeos de cada): 10 já tiveram um acima de 1 mi; 22 com mediana acima de 10 mil; 16 abaixo de 5 mil. A busca mostra mais quem deu certo.
- **Maiores:** O cria curioso (criado 28/10, 126 mil inscritos, mediana 390 mil, maior 10.269.672, 113 s) · Fora do Tempo (criado 08/12, mediana 80 mil, maior 2.220.226) · Juvenal Tranquilo (mediana 51 mil, maior 1.391.951) · Ese Fosse Vc? (criado 15/12, mediana 24 mil, maior 784.896; boneco de contorno preto, o mais parecido com o nosso traço).
- **Duração (mediana):** até 45 s 5,9 mil · 45–75 s 9,4 mil · 75–105 s 13,5 mil · 105–180 s 27,5 mil (esta puxada pelo O cria curioso). Os 83 s do pastel cabem.
- **"Parar o tempo" em curto está cheio:** 64 achados, mediana 8,4 mil, 2 acima de 100 mil (maior 2.702.397, Ciência Arrombada, 66 s). Com gatilho do dia a dia ("toda vez que você…"): 41.746 ("mano"), 38.513 (abraço), 22.631 ("já vou"). O pastel tem que vir na frente do título.
- **O que cabe até 14/01:** sobram 8.445 letras; 7 do Viitu (08–14/01) usam ~2.700; restam ~5.700 = 4 curtos novos, além do pastel, que já está pronto.

**Proposta nova (esperando o "pode"):** começar já pelo curto, com o pastel de 1min23 como 1º vídeo, e seguir com até 4 curtos do mesmo boneco até 14/01. O longo do pastel (`projetos/es002/roteiro.md`) fica guardado e entra depois da renovação da voz.

---
# Canal recém-criado precisa "aquecer"? (dono, 01/01/2027 à noite: "não faz mais sentido eu aquecer o canal?")
Medido com `python3 viitu/estreia.py <saida do e_se_curtos.json>` nos 46 canais novos de "e se" em português (todos os vídeos de cada um). Conta criação do canal → 1º vídeo que ainda está no ar; vídeo apagado não aparece; a busca mostra mais quem deu certo.
| Esperou entre criar e postar | Canais | Views do 1º vídeo (mediana) | 2º | 3º |
|---|---|---|---|---|
| até 24 h | 35 | 2.495 | 3.217 | 2.207 |
| 2 a 5 dias | 8 | 13.945 | 12.965 | 16.845 |
| mais de 7 dias | 3 | 1.480 | 1.570 | 4.004 |
- A diferença de 2–5 dias é fraca (8 canais; Mann-Whitney p = 0,11, não prova) e pode ser só gente mais preparada. Esperar poucos dias não atrapalha; esperar muito não ajudou.
- **Só 5 dos 46 estrearam com menos de 1.000 views.** O 1º vídeo fica abaixo do normal do canal em 31 de 46, e isso não impede os seguintes: 2 desses 5 passaram de 100 mil depois.
- **Bichos da Vó (API 01/01):** 1º 8 views, 2º 2.459, 3º 1.420. O 1º fraco não travou o 2º.
- **YouTube:** "An individual video's underperformance does not penalize a channel overall" (answer/16559651). Nada sobre aquecer canal novo, nem sobre o dono se inscrever ou assistir canais parecidos (16559651, 16533387, 141805, 11914225).
**Recomendação:** estrear com fila, não com "aquecimento": pastel programado para segunda 04/01 18h e o 2º curto pronto para 2 dias depois. Esperando o dono.

---
# CORREÇÃO (01/01, 21h20 UTC): a tabela de estreia acima estava viciada
O dono desconfiou: "você filtrou só os canais que estouraram vídeos depois, né?" e pediu: criação do canal, 1º vídeo, views, e **só quem bombou depois**. Tinha razão: a lista vinha da busca por mais vistos. Refeito com amostra pela DATA de postagem, em 16 momentos de 16/10 a 24/12, sem olhar views: 722 vídeos → 467 canais com "e se" no título → **243 canais** nascidos de 15/09 a 28/12 (`viitu/estreia.py sorteio` e `viitu/estreia_bombou.py`).
**Bombou = um vídeo com 100 mil ou mais: 42 de 243 (17%); acima de 1 mi: 11. Nunca passaram de 10 mil: 144.** Tirando 4 que bombaram já no 1º, sobram 38 que bombaram DEPOIS:
| Espera entre criar e postar | Canais | Bombaram depois |
|---|---|---|
| até 24 h | 172 | 23 (13%) |
| 1 a 2 dias | 18 | 3 (17%) |
| **2 a 7 dias** | 18 | **6 (33%)** |
| mais de 7 dias | 31 | 6 (19%) |
- 2–7 dias × até 24 h: Fisher p = 0,04 (só canal com metade ou mais de "e se": 4 de 9 × 12 de 107, p = 0,02). Sinal a favor de esperar, com grupo pequeno; faixas escolhidas depois de ver os dados. Não dá para saber se foi "aquecer" ou preparo. A espera NÃO muda as views do 1º vídeo (1.367 × 1.407 × 1.212).
- **1º vídeo abaixo de mil não é raro: 65 de 243 (27%)**, 34 deles com menos de 100. Dos 34 com menos de 100, nenhum bombou; de 100 a 999, 3 de 31; de 1 a 10 mil, 23 de 155; acima de 10 mil, 16 de 23. Views de hoje, então o 1º pode ter subido de carona.
- **Quem bombou, bombou em qual vídeo:** mediana 8º, 7 dias depois da estreia; 25 de 42 até o 10º vídeo.
- Vídeos na 1ª semana: 8 (bombou) × 9 (não bombou). Postar mais não separou os dois grupos.
**Para o Fulano (criado 01/01 17h41):** estreia segunda 04/01 18h = 3 dias de espera, dentro da melhor faixa. Não julgar o canal antes do 8º a 10º vídeo.
