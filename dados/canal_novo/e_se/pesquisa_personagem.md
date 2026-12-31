# Como a Disney e a Pixar fazem personagem, e se o nosso deve ser neutro (dono, 31/12/2026)
**Pergunta do dono:** "a gente está fazendo algo mais brasileiro, enquanto o personagem do cara é mais neutro, muito neutro. Isso tá me incomodando porque o meu não é neutro. Não sei se isso tem alguma coisa a ver."

## Resposta curta
Tem a ver com o FORMATO ("e se VOCÊ…"), não com Disney/Pixar. Elas fazem o contrário de neutro: gente bem específica com emoção que todo mundo entende. O que elas têm em comum com o TOI é a forma SIMPLES. O nosso errava nisso: detalhe demais.

## Critérios achados (com o que foi lido de verdade)
| Critério | Fonte | Li a página? |
|---|---|---|
| Silhueta que dá para lembrar conta parte da história | renderman.pixar.com/stories/stylization-at-pixar | sim |
| Cara complicada ou difícil de ler perde o encanto; evitar os dois lados do corpo iguais | en.wikipedia.org/wiki/Twelve_basic_principles_of_animation (resume o livro da Disney, "The Illusion of Life") | sim |
| "Simplexity": reduzir ao essencial e esconder a complexidade numa forma simples | awn.com/animationworld/going-simplexity | não abriu; só o trecho da busca |
| Forma passa personalidade (Sully é retângulo, a diretora Hardscrabble é feita de triângulos) | khanacademy.org, Pixar in a Box, "Introduction to visual language" | não abriu; só o trecho da busca |
| Ser específico ajuda a ver o que é universal (codiretor de Soul) | syfy.com, entrevista de Pete Docter e Kemp Powers | sim |
| Personagem com quem se identifica, e história que só podia acontecer ali (diretor de Coco) | slashfilm.com/pixar-coco-set-visit | sim |

**Neutro faz a pessoa se ver no boneco?** É a ideia do quadrinista Scott McCloud. Não achei experimento que prove; um texto da área diz que a evidência é "anedótica" (cognitionandculture.net, Olivier Morin). Tratar como aposta.

## O que os números dizem (35 canais "e se" em português, API de 31/12)
Classifiquei o herói olhando capa e 3 quadros do vídeo mais visto de cada canal (`heroi` em `../onda_e_se_canais.json`). Neutro = cabeça branca ou preta, sem cor de pele. Gente = tem cor de pele.
| Herói | Canais | Acima de 10 mil views por vídeo (mediana do canal) | Abaixo de mil | Mediana do grupo |
|---|---|---|---|---|
| Neutro | 20 | 8 (40%) | 6 (30%) | 5.427 |
| Gente | 15 | 4 (27%) | 10 (67%) | 195 |

Amostra pequena e sem prova de causa: neutro também é o que mais copia o TOI. E o 2º melhor canal da lista (Guerra no Telhado, 104 mil) é gente e é o mais brasileiro de todos.

## O que mudou no boneco
Cabelo numa forma só, com UM cacho na testa (a marca) · olho maior · sem cinto, costura, botão, bolso, bochecha riscada · barra branca da regata separando os dois pretos · cadarço em 3 riscos.
- **1 · Gente:** o mesmo menino, simplificado.
- **2 · Neutro:** pele amarela, a cor "de ninguém" dos emojis (Unicode TR51 sugere #FFCC22 como tom não realista). Branco e preto já são de 20 canais; amarelo não vi em nenhum herói.
- Imagens: `heroi_comparacao.jpg`, `heroi_pastel_1.jpg`, `heroi_pastel_2.jpg`. Código: `cinema3d/heroi.py`, `cinema3d/heroi_folha.py`.

## Recomendação
**[SUPERADO em 31/12: o canal modelo que o dono mandou tem herói gente e 7,1 milhões; ver `modelo_cara_inteligente.md`]** 2 · Neutro, com o Brasil na HISTÓRIA (feira, pastel, vó, chinelo) e não na pele do herói. Riscos: lembrar Simpsons/Lego; e não há prova de que o neutro cause mais views. Se escolher o 2, os figurantes também ficam da mesma família de cores.
