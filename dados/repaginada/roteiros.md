# Qual roteiro o nicho pede? (30/12, pergunta do dono: "corrente, escada ou como A Vida é uma Maravilha?")

**Resposta curta: nenhum tipo de roteiro ganha sozinho. Quem escolhe o roteiro é a CENA.** O padrão do canal é o **segredo** (pessoa + absurdo → truque → virada), que é o que os 7 vídeos vd078–vd084 já usam.

## O que foi medido
126 Shorts narrados em português, de 18 canais (16 pequenos e médios de clipe real, @ksodescobre, @avidamaravilha e o nosso). De cada canal: os que mais passaram e os que menos passaram do normal **dele mesmo** (63 altos × 63 baixos). O Gemini assistiu e transcreveu; a classificação do tipo foi feita lendo as falas **sem ver canal nem views**. Dados: `roteiros_126.json`.

| Tipo | Altos | Baixos | Parte que foi bem |
|---|---|---|---|
| História com desfecho (alguém faz, algo acontece, termina) | 25 | 19 | 57% |
| Segredo (por que / como ele consegue) | 21 | 22 | 49% |
| Ficha de fatos | 13 | 14 | 48% |
| Passo a passo | 4 | 6 | 40% |
| Lista | 0 | 2 | — |

- Se o tipo decidisse, uma linha ficaria longe de 50%. Nenhuma fica (a maior diferença, história, pode ser sorte: p = 0,35). O mesmo canal, com o mesmo tipo, tem vídeo que estoura e vídeo que morre.
- **Corrente (2 ou mais problemas em sequência):** 6 dos 126 (2 altos, 4 baixos). Nos 161 vídeos medidos d'A Vida, só 3 têm 2 ou mais problemas descritos na estrutura (busca por palavra: pode ter escapado algum). É rara no nicho, não proibida: o maior vídeo dos 126 (salto sem paraquedas, 25,2 mi) usa.
- **A Vida é uma Maravilha:** o que muda lá é a imagem, não o texto. Mediana de 01/10 a 13/12: um clipe cru acompanhado do começo ao fim 1,67 mi (41 vídeos) · explicação de um clipe 679 mil (34) · vários clipes juntados por tema 414 mil (50). 100 de 141 terminam em corte seco no último fato.
- Também não separaram: duração (23 s nos altos, 24 s nos baixos), segundo em que a resposta aparece (14 s nos dois) e número de viradas (2 nos dois).

**Limites:** amostra pequena por tipo (só acusaria diferença grande, de uns 25 pontos); 12 vídeos ficaram sem assistir; views não mostram o motivo.

## Regra para escolher (APROVADA pelo dono em 30/12: "pode, faz os 6 vídeos")
Assistir ao clipe cru **sem som** e ver qual pergunta vem na cabeça:

| A pergunta que a cena causa | Roteiro | Desenho |
|---|---|---|
| "Como ele consegue?" | **Segredo** (padrão) | pessoa + absurdo → truque em 2 ou 3 frases → "Mas…" → piada/CTA → loop |
| "E agora, vai dar certo?" | **História** | quem é e o que quer → o que deu errado → desfecho só no fim |
| "Opa, deu outro problema!" (3 ou mais filmados) | **Corrente** | problema → aparece dando errado → conserto → próximo problema |
| "O que isso vai virar?" | **Passo a passo** | o estranho primeiro → etapas → resultado só no fim |
| Nenhuma | não vira vídeo | |

- Na dúvida, segredo. Nunca forçar corrente em cena que só tem um problema.
- **Nos quatro:** o pulo do gato, a piada de boteco, o CTA-ponte e o loop continuam, e o limite de 25 s também (conselho de 30/12, `dados/conselho/2026-12-30_1045_*`). Isto NÃO é rodízio de formatos.
- O formato continua um só (`cena_real`, 15–25 s, pessoa no 1º quadro). Muda só o esqueleto do texto.
- Anotar o tipo em `projetos/<p>/notas.md` ("tipo de roteiro") e comparar os 20 no fim. Os primeiros com a regra: vd085 a vd090 (4 segredos, 2 histórias).

## Aposta anotada em 30/12 (dono: a escada "começa entregando o ouro já, não?")
Medido nas vozes prontas, em que ponto do texto a resposta aparece: **vd078 escada 7 s (1/3 do vídeo)**, vd087 chaminé 7 s (1/3), as outras 11 entre 46% e 85%. Na amostra do nicho a resposta sai em 14 s, mas isso não separou alto de baixo. Os dois passam na trava (mínimo 25%).
- Na escada a 1ª frase também conta que deu certo ("levanta… sozinho"). Sobra só "como?", e ela é respondida logo depois.
- **31/12, 09:49 UTC: a escada tem 14.203 views em 25 h**, quase 7 vezes o normal do canal (2.087 em 2 dias) e acima da meta de 5,5 mil. Contar o truque cedo não impediu o vídeo de andar. O aço (vd075) está com 13.361.
- **Decisão:** não mexer no molde por palpite. Os próximos 5 temas são irmãos da escada (regra dos 20).
- **Prova que falta:** curva do vd078 entre 6 e 9 s (em 31/12 o YouTube ainda não tinha soltado). Só com queda forte ali o truque passa para a metade em diante. Ver no /tema de 04/01, antes da chaminé sair (06/01 06h).

## Pista para o /tema de 04/01 (canal HenriShorts, estudado em 31/12: `henrishorts.md`)
- Nas 2 vagas livres, procurar 1 cena de **esporte com o motivo escondido**: pessoa comum do bastidor (quem solta o portão, quem conserta, quem segura), que todo mundo já viu e ninguém sabe por quê. Lá, os 4 vídeos de esporte ficaram entre os 10 maiores de 42. Não é notícia de esporte nem jogo da semana, que continuam fora.
- As 5 irmãs da escada continuam na frente. O molde da 1ª frase com a pessoa também continua.

## Estrutura do HenriShorts (dono 31/12: "eu gostei foi da estrutura do roteiro dele"; a piada do like "é o de menos", não entra)
**É TESTE, não padrão (dono 31/12: "não é também assim de pode seguir fazendo essa estrutura. Não, a gente testa").** Dos 7 vídeos de 08 a 14/01, **3 usam a estrutura dele e 4 ficam na nossa**, em dias alternados; marcar em `notas.md` ("estrutura: henri" ou "estrutura: nossa") e comparar as views com 48 h. Com tão poucos vídeos só vale diferença grande. Nada vira regra sem o dono ver o resultado.

Nos 3 do teste, dentro do esqueleto **segredo** (conselho de 31/12: aprovar com ajuste, `dados/conselho/2026-12-31_1535_*`; os textos vão ao dono antes da voz):
1. **Ameaça, pergunta ou exagero** em cima da cena, até 2 s, com a pessoa no quadro.
2. **"Parece X, mas…"**: fala o que quem assiste acabou de pensar e derruba (26 dos 42 vídeos dele têm essa virada, contado por palavra).
3. **UMA ideia só**, explicada em 2 ou 3 frases de rua. Diferença para os nossos: vd085 a vd090 empilham 4 a 6 fatos.
4. **Fecho que nasce da ação** → no lugar do like entra o nosso CTA-ponte → loop.
- Continuam: pessoa e ação no 1º quadro, piada de boteco, 15 a 25 s, voz e som de sempre.
- **Ajustes do conselho:** (a) a 1ª frase cita a PESSOA ("esse cara…"), nunca pergunta genérica; (b) a virada troca de palavras a cada vídeo ("parece…, mas", "olhando de fora…", "todo mundo jura que…, só que"), nunca a mesma em dois seguidos; (c) não é formato novo, é o nosso segredo com UMA ideia só.
- **Ressalva:** ele usa a mesma estrutura nos vídeos de 4 milhões e nos de mil. Ela organiza, quem faz estourar é a cena.

## Wan 2.2 e canal de documentário (pergunta do dono, 31/12; nada decidido)
- Modelo aberto (Apache 2.0), clipes de ~5 s, sem som. O leve pede placa de 24 GB, o grande 80 GB (GitHub Wan-Video/Wan2.2). A nuvem daqui não tem placa de vídeo: não roda aqui.
- Oficial: até 9 min por clipe de 5 s em 720p numa placa boa de casa. 10 min de vídeo = 120 clipes ≈ 18 h, sem contar repetição.
- Kaggle: ~30 h de placa por semana, 16 GB, pede telefone; só cabe versão comprimida. Tempo não medido. Replicate (tabela de jul/2025): US$ 0,10 por clipe rápido em 720p.
- vidIQ: 70 créditos por clipe de 5 s (cotado em 31/12, saldo 48).
- YouTube: IA pode; molde genérico em massa e clipes de IA soltos não ganham dinheiro (answer/1311392); cena realista que não aconteceu precisa ser avisada (answer/14328491).
