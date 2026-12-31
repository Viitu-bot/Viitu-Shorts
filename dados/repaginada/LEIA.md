# REPAGINADA DO VIITU SHORTS — estudo de 29/12/2026
Pedido do dono: "tem muita coisa misturada… eu preciso de uma repaginada… quero entender o que eu tô fazendo de errado… olha os canais que eu quero me basear, eu quero modelar esses canais". **Estado: APROVADA pelo dono em 29/12 ("gostei e aprovo as mudanças do viitu shorts, nao deixa perder a qualidade da edicao e mixagem") e APLICADA no projeto no mesmo dia.**
Fonte: YouTube Data API lida em 29/12 (853 canais, 33.115 vídeos; 215 canais PT-BR de curiosidade com até 100 mil inscritos, 7.259 Shorts de 01/11 a 25/12) + YouTube Analytics do canal pelo vidIQ (12/10 a 28/12) + imagens públicas dos vídeos.

## 1. O que aconteceu com o canal
| Vídeos | Período | O que era | Mediana | Passaram de 10 mil |
|---|---|---|---|---|
| 1 a 27 | 12/10–12/11 | cortes de gente/bicho de verdade em cena, editados pelo dono | 10.681 | 14 |
| 28 a 54 | 16/11–11/12 | explicação de coisa ("por que…"), 3D entra | 3.824 | 7 |
| 55 a 76 | 12/12–28/12 | 8 formatos misturados, boneco 3D na maioria | 1.810 | 0 |
- Os 20 primeiros vídeos (mediana 15.780) foram MELHORES que os 20 primeiros da A Vida é uma Maravilha (11.094) e do KSO Descobre (1.346).
- **Quanto do vídeo a pessoa assiste:** 108% → 90% → 84% (mediana). Acima de 100% (viu de novo): 15 de 21 → 6 de 28 → 2 de 18. **Quem fica no começo quase não mudou:** 55% → 53% → 52% (visualização engajada ÷ visualização).
- Só vídeos de até 30 s: 108% → 95% → 86%. A queda não é por duração.
- Dezembro NÃO foi fraco para o nicho (índice semanal 1,00 · 1,06 · 1,06 · 1,32). A queda é nossa.
- Canais novos do nicho com histórico completo (61): os últimos 15 vídeos rendem 1,25× os 15 primeiros. Viitu: 0,10×.

## 2. As três mudanças que entraram juntas em 16/11
1. **Saiu a pessoa, entrou a explicação de coisa.** Vídeos 1–24: 18 de gente em cena real, mediana 15.780. Vídeos 25–54: 4 de gente = 6.999; 22 de "por que/como" = 2.830. Vídeos 55–74: 13 de "por que/como" = 2.180; histórias contadas = 1.344 (4).
2. **Entrou o boneco 3D.** 19 vídeos com ele na capa, nenhum passou de 10 mil (melhor: 9 mil). Os 3 grandes com 3D (Stuka 121 mil, cadeira 29 mil, sem paraquedas 16 mil) eram MÁQUINA/OBJETO, sem boneco.
3. **O 1º quadro virou um clarão branco.** `FlashIdentidade` (Short.tsx) deixa o quadro 0 liso, 253/255 de branco, e a imagem só aparece no quadro 4–5 (≈ 0,15 s). O `frame0.jpg` do YouTube dos vídeos 28 a 77 é branco ou apagado em TODOS; dos 27 primeiros, em nenhum. Nos outros canais: A Vida 1 de 65, KSO 0 de 65, 50 campeões do nicho 0, 60 canais pequenos 4 de 240.
Ressalva honesta: entraram juntas, então o dado não separa qual pesou mais. O clarão não explica sozinho (o Stuka tinha e fez 121 mil, e a parcela que fica no começo quase não caiu).
4. Depois disso, **8 formatos em um mês** (3D 20 s, flagrante, história, explicação longa, processo, top 3, achado, cena real) e uma regra nossa que OBRIGA a variar ("não repetir o mesmo molde seguido", rodízio de formatos).

## 3. O que separa quem estoura de quem fica nos mil (140 canais PT com até 12 mil inscritos, olhados um a um)
| O que aparece na tela | Canais | Mediana | Mediana acima de 5 mil |
|---|---|---|---|
| **Clipe real narrado** | 24 | 8.896 | **71%** |
| Filme/jogo/famoso | 15 | 4.132 | 47% |
| Desenho contando história de pessoa | 10 | 3.404 | 40% |
| **Boneco/3D/gráfico explicando** | 57 | 1.293 | **19%** |
| Rosto falando/react | 13 | 1.387 | 15% |
| Foto/banco/IA | 18 | 1.178 | 6% |
- Só canais de até 3 mil inscritos (o nosso tamanho): clipe real 12 de 17 (71%) × boneco/3D 2 de 45 (**4%**).
- 35 dos 57 canais de boneco/3D estão com mediana entre 800 e 2.000 = exatamente onde estamos. Dezenas nasceram em nov/dez de 2026: o visual que era diferente virou multidão.
- Classificação feita a olho por mim, já sabendo a mediana (risco de viés); em 76 canais o Gemini classificou separado e bateu em 15 de 15 "clipe real" e 26 de 29 "boneco/3D".
- Título: em canais de até 3 mil, "ele/ela/esse homem…" mediana 5.047 × "por que/como/você sabia" 1.250. Acima de 12 mil inscritos a explicação empata ou ganha: explicar funciona para quem já é grande.
- O canal explica 66% da diferença de views; hora, duração e tamanho do título, quase nada (0,98 a 1,05× o normal).
- Sucesso vem em sequência: depois de um vídeo 5× acima do normal, os 5 seguintes repetem em 23% × 11%.
- O muro dos mil existe: 19% dos Shorts param entre 1.000 e 1.778.

## 4. Os canais que o dono quer modelar
- **KSO Descobre = a nossa história com final feliz.** 14 vídeos de tudo: mediana 1.178, nenhum acima de 100 mil. Em 01/12/2025 escolheu UM formato (cena real de lugar estranho + o motivo; 118 dos 119 seguintes): mediana 31.518, 34 acima de 100 mil, 14 acima de 1 milhão, com ~2,3 vídeos por SEMANA.
- **A Vida é uma Maravilha:** cena real estranha + o porquê, sem 3D; 24–40 s quando era pequeno. Os blocos de 20 ficaram em 11 mil → 35 mil por uns 100 vídeos antes de explodir: constância no mesmo formato.
- **Decifra+** (1.350 inscritos, mediana 48.602): "Essa garota mostrou o segredo por trás do truque de engolir espadas." 1 cena só, 21 s, círculo vermelho no rosto no 1º segundo.
- **Tijubina** (39 mil, 104 mil de mediana): "Esse fazendeiro descobriu um jeito de criar galinhas e peixes no mesmo lugar, gastando quase nada."
- **HenriShorts** (31 mil, 77 mil): "Nenhuma máquina vai conseguir roubar o trabalho desse homem." Estudo dos 42 vídeos (31/12): `dados/repaginada/henrishorts.md` (esporte com motivo escondido é o que mais andou: procurar 1 cena assim no /tema).
- Molde comum: **a 1ª frase apresenta uma PESSOA e o absurdo que ela faz, com a cena já acontecendo** → 2 ou 3 frases do truque → virada ou reação. 14 a 28 s, seta/círculo vermelho, legenda branca ou amarela no meio.

## 5. O Viitu novo (aprovado)
- **Promessa em 1 frase:** "Gente de verdade fazendo o que parece impossível, e o truque por trás."
- **1 formato só por 20 vídeos:** cena real · 15 a 25 s · 1ª frase com a pessoa ("Esse cara…", "Essa mulher…", "Esses malucos…") · ação nítida no 1º quadro, entendida sem som · truque em 2 ou 3 frases · piada de boteco · loop.
- **Fica:** voz Otto, humor, legenda branca de 1 palavra, seta/círculo, ding (som), música de jogo, som_v2, loop e CTA-ponte.
- **Sai:** clarão branco, boneco 3D, massinha, história sem imagem real, lista de 60–90 s, "Por que…" como padrão de título, rodízio de formatos, regra de não repetir molde. 3D só como inserção de 2–4 s para mostrar o lado de dentro.
- **Tema nasce da CENA, não do assunto:** primeiro o clipe cru e viral (TikTok ≥ 3 mi), depois o porquê com fonte. Sem clipe forte, não tem vídeo.
- **Ritmo:** 1 por dia (os campeões pequenos fazem 0,3 a 0,9 por dia; o KSO fez 2,3 por semana).
- **Régua:** normal de hoje ≈ 1.800. Sucesso = passar de 3× (≈ 5.500). Passou → os próximos 5 iguais a ele. 20 vídeos sem nenhum passar → trocar a IDEIA, nunca o horário.
- **Risco de direitos:** hoje o TikTok é exceção (§0j); aqui vira a fonte principal. É o que esses canais fazem, mas o autor pode pedir a retirada, 3 avisos de direitos em 90 dias derrubam o canal, e desde 01/10/2026 o YouTube reduz o alcance de clipe reenviado sem nada novo. Por isso: roteiro, voz, cortes e crédito sempre; imagem livre quando houver.

- **Conselho (29/12, `dados/conselho/2026-12-29_1143_…`): aprovar com ajuste.** Ajuste aceito: não prender os 20 vídeos à mesma frase ("Esse cara…"); o que se repete é o FORMATO (pessoa real, ação no 1º quadro, truque), o gancho varia de gatilho. O que o conselho lembrou: máquina/processo com gente dentro (bombeiros, linha viva) continua valendo. (Rodou com os modelos menores do Gemini: a cota do dia acabou.)

## 6. O que já está agendado
- **Cabem (6), trocando só a abertura branca:** vd075 aço em brasa 29/12 18h · vd076 prático do navio 30/12 18h · vd055 corrente de retorno 31/12 06h · vd077 piloto vermelho 31/12 18h · vd058 arraia 01/01 06h · vd057 rede de pesca 01/01 18h.
- **Não cabem (7), guardar sem apagar:** vd053 Onoda 30/12 06h · vd062 duas bombas 02/01 · vd065 botijão 03/01 · vd066 soldados na ponte 04/01 · vd069 alpinista 05/01 · vd070 água no óleo 06/01 · vd073 celular 07/01.

## 7. Primeiras cenas achadas (TikTok, lidas na fonte em 29/12)
| Cena | Views | Link |
|---|---|---|
| Esse cara levanta uma escada inteira sozinho | 9,9 mi | https://www.tiktok.com/@mattmanofficial/video/7697542357129907488 |
| Escavadeira do tamanho de um prédio cavando o fundo do mar | 10,6 mi | https://www.tiktok.com/@theirishfiforockstar/video/7711938845096365334 |
| O cara que dirige uma escavadeira no telhado de um prédio | 3,8 mi | https://www.tiktok.com/@mr.demonyc/video/7703203994696535327 |
| O buraco no chão que é um forno de tijolo aceso | 4,2 mi | https://www.tiktok.com/@thebrickinferno/video/7696495083343858958 |
| Pendurado na boca de uma torre eólica | 3,2 mi | https://www.tiktok.com/@hearn_man/video/7714497629438102797 |
| Ele racha a tora no ar, antes de cair | 3,8 mi | https://www.tiktok.com/@tetonjuggler/video/7712855201836731661 |

## 8. O que NÃO está provado
- Tudo aqui é comparação, não experimento: canal de clipe real pode ter outras vantagens.
- Os vídeos recentes de cena real ainda não decolaram (7 raios 1,2 mil; onda 1,4 mil; abelha 1,6 mil com menos de 1 dia). No 7 raios não havia a cena real do fato; na onda, o 1º quadro mostra mar calmo. Os 20 vídeos servem para tirar essa dúvida.

## 9. A abertura sem clarão (feita nos 6 que cabiam)
`tirar_clarao.py`: desfaz a conta do clarão nos quadros 5 e 6, cobre os quadros 0 a 4 com o quadro 5 limpo + leve aproximação (5% → 0) e deixa o resto igual. Conferido nos 6: mesmo
número de quadros, som idêntico ao aprovado (cópia bit a bit), imagem do resto ≥ 0,995 de semelhança. Vídeo novo: o clarão saiu do `Short.tsx`; o ding ficou.
