# Teste de 1 minuto "E se você…": 3 ideias e 3 bonecos (31/12/2026)
Pedido do dono: "pode, manda as 3 ideias e os 3 bonecos". É TESTE: nada de canal novo nem publicação sem o "pode". Estudo do estilo: `../onda_e_se.md`.
Tudo desenhado no nosso 3D (`cinema3d/traco.py` = kit de traço; `cinema3d/esevoce_opcoes.py` = bonecos e cenas; `cinema3d/esevoce_folhas.py` = letreiros). A qualidade mostrada é a que sai no vídeo.

## Bonecos (`bonecos.jpg`)
| Nº | Nome | Marca única | A favor | Contra |
|---|---|---|---|---|
| 1 | Pãozinho | cabeça de pão de queijo saindo fumaça | muito brasileiro, fofo | cabeça redonda + moletom: o mais perto dos canais que já existem |
| 2 | Chuvisco (indicado) | cabeça de TV de tubo com palha de aço na antena | ninguém dos 35 canais novos tem parecido; o rosto é a tela (muda de expressão fácil, pode mostrar imagem) | menos "gente" |
| 3 | Garfinho | black power gigante com o pente garfo espetado | o mais humano, silhueta forte | rosto mais trabalhoso de animar |

## Ideias (qualquer boneco serve em qualquer ideia)
| Letra | Título | Regra impossível | Escada | O que já existe em português (API, 31/12) |
|---|---|---|---|---|
| A (indicada) | E se você herdasse o chinelo da sua mãe? | ele nunca erra e sempre volta | barata no teto → bola no telhado do vizinho → a cidade pede ajuda → o chinelo escolhe o alvo sozinho → vira para você | só curtinhos de "chinelo nunca errasse" (27.013, 2.162); longo parecido: "E se você NUNCA errasse?" (571) |
| B | E se cada ré no Fusca do seu avô voltasse um ano? | cada metro de ré = menos 1 ano | baliza → 1998 → conhece o avô jovem → erra a ré → dinossauro → a gasolina acaba | nada igual na busca |
| C | E se o tempo parasse toda vez que você morde um pastel? | tudo congela enquanto você mastiga | prova → pênalti → vira herói do bairro → você envelhece e os outros não → sobra o último pastel | nada igual na busca |

Descartadas porque já existem: mentira que vira verdade, frase de mãe que vira verdade, cidade sem gravidade à noite (274.638 em curto), chuva diferente todo dia (10,3 mi em curto).

## Medida de produção (1920×1080, 4 núcleos)
Quadro sozinho: ~10 s; dois juntos: ~20 s cada (mesmo ritmo). 1 min a 12 desenhos por segundo = 720 desenhos ≈ 2 h de máquina, sem contar roteiro, voz e montagem. Medir de verdade no teste.

## Próximo passo
Dono escolhe letra + número → roteiro de 1 min mostrado ANTES da voz → voz → animação → montagem → mostrar ao dono com o tempo gasto.

## Resposta do dono (31/12): "Eu gostei da ideia do pastel, mas não gostei de nenhum desses personagens. É tudo feio."
- **Ideia escolhida: C, o pastel.** Os bonecos 1, 2 e 3 acima estão DESCARTADOS (e a cabeça de objeto também).
- **O que deixava feio** (comparado com o canal que o dono mandou): corpo de bebê, mão de bolinha, olho arregalado, sombra borrada de brinquedo, cabeça de objeto.
- **2ª leva** (`bonecos2.jpg`, `pastel_1.jpg` a `pastel_3.jpg`), esperando a escolha:
  1. **Tico:** boné amarelo virado com o topete saindo, cara de quem apronta.
  2. **Nina:** dois coques altos e jardineira, a mais expressiva.
  3. **Zeca:** capivara com uma laranja na cabeça, que não se abala com nada.
- Código: `cinema3d/cel.py` (kit: sombra recortada, corpo de adolescente, mão com dedos, rosto desenhado) · `cinema3d/pastel_elenco.py` (personagens e a feira parada) · `cinema3d/pastel_folhas.py` (números).
- Tempo medido: ~5 a 6 s por imagem de 1920×1080 na cena cheia (duas ao mesmo tempo, 10 a 12 s cada). 1 min a 12 desenhos por segundo ≈ 1h10 de máquina.

## Personagem pedido pelo dono (31/12), no lugar da 2ª leva
- **Pedido, nas palavras dele:** "um personagem moreno com um cabelo meio cacheado, meio crespo. O cabelo dele pode ser um castanho meio ruivo. E a roupa dele eu quero que seja com uma bermuda jeans com um all-star no pé e uma blusa regata branca e um cinto" · "isso eu quero, exatamente isso".
- **Feito:** `menino_corpo.jpg` (corpo inteiro), `menino_caras.jpg` (3 caras), `menino_pastel.jpg` (na cena). Código: `cinema3d/menino.py`.
- Tênis de lona vermelho de cano alto SEM a marca (sem estrela nem nome).
- Ainda não modelado: costas da regata (só aparece se ele virar de costas).
- Esperando: ok do dono no desenho e o nome. Depois: texto de 1 minuto, mostrado antes da voz.

### Ajustes do dono (31/12, 2ª rodada)
- **Pedido:** "a pele dele um pouco mais clara, quero olhos verdes, o all-star preto, o short troca o jeans pelo tetel preto, a blusa mantém, só que coloca uma outra peça de roupa por cima, preta".
- **Feito** (as 3 imagens `menino_*.jpg` foram trocadas): tudo o que ele pediu; a peça de cima é uma camisa preta de botão, manga curta, usada aberta. O cinto ficou, porque ele pediu antes e não mandou tirar. O vivo branco na lateral do short foi escolha nossa.
- O preto das roupas é um cinza bem escuro de propósito: no preto puro o contorno some.

### Pesquisa Disney/Pixar e herói neutro (31/12)
Pedido do dono depois da 2ª rodada. Tudo em `pesquisa_personagem.md`. Duas versões novas esperando a escolha: 1 gente simplificada, 2 neutro (amarelo). O cinto saiu das duas pela regra da forma simples; volta se ele pedir.

### Novo modelo e traço seco (31/12, noite)
O dono mandou o canal O Cara Mais Inteligente do Mundo e quer esse estilo. Ver `modelo_cara_inteligente.md`. O menino foi refeito nesse traço (gente, não neutro). Próximo passo depois do "gostei": texto de 1 minuto do pastel, em pé, antes da voz.

### Neutro como o TOI, no traço seco (31/12, noite)
- **Pedido:** boneco "mais neutro como Toy, mas com o estilo do segundo"; tirar a listra branca do short; talvez nem ter nome; estudar o TOI inteiro (`../estudo_toi.md`).
- **Feito:** listra fora de todas as versões. `neutro_versoes.jpg`: 1 moreno, 2 neutro com cabelo (indicado), 3 neutro liso. Na cena: `neutro_1.jpg` a `neutro_3.jpg` (versão 2). No mundo neutro ninguém tem cor de pele: muda o cabelo e a roupa. Uso: `cinema3d/seco.py q1:pb` (`moreno`, `pb`, `careca`).
- **Por que a 2:** é neutra como a do TOI e continua sendo só nossa; a 3 fica perto da bola branca que vários canais já usam.
- **Nome:** nenhum. O narrador chama de "você".
- **Próximo passo:** com o ok, texto de 60 a 90 s do pastel com o roteiro do TOI, mostrado antes da voz.

### Escolha do dono (31/12): "quero o neutro liso, pode escrever o texto do pastel"
- **Herói fechado: versão 3, neutro liso.** Sem nome. É o padrão do `cinema3d/seco.py`; `neutro_1` a `neutro_3.jpg` agora são com ele.
- **Beto, o melhor amigo:** ficou com o cabelo cacheado que o dono tinha pedido, com roupa colorida (`dupla.jpg`).
- **Texto:** `roteiro_pastel.md`, esperando o "pode". Depois: escolher a voz (amostras curtas), animar, montar.

### Nome do canal (criado em 01/01/2027): **Fulano** · @fulanoshorts · `UCFIuBzg4rm9GSicOAbbltIA`
Dono passou por Fulano → Fulo → Fulano (o Fulano deu certo na hora de criar) (`projetos/es001/canal/LEIA.md`). O herói continua sem nome dentro da história: o narrador chama de "você".
