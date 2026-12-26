# Personagens do canal novo (dono 26/12, depois de ver o piloto: "no demais eu gostei bastante do vídeo")

**Pedido do dono:** escolher a aparência de cada um, "seguindo uma lógica… aqueles 3 pilares do Abraham, só que aplicado ao personagem". E: "avalie o que eu te pedi para que você não aprove nada que vá prejudicar o canal".

## Os 3 pilares, virados para personagem
| Pilar | Pergunta para cada personagem | Reprova se |
|---|---|---|
| **Atrai** (faz parar) | tem um contraste que se lê em 1 segundo, só pela silhueta? | parece boneco comum |
| **Fica** (estética) | tem UMA marca só dele, igual em todo vídeo, que dá para desenhar de memória? | tem cinco enfeites e nenhum manda |
| **Espalha** (conceito) | a pessoa pensa "eu tenho um desses na família" e manda para ele? | ninguém conhece alguém assim |

Mais duas travas nossas: **os olhos sempre aparecem** (a reação é o que o público mais elogia) e **a marca tem que ser entendida no celular** (se precisa explicar, sai).

## Decisões
| Quem | Pedido do dono | Avaliação | Estado |
|---|---|---|---|
| Cachorro | chamar Biscoito; não entendeu se é dente ou baba | ✅ nome bom. ⚠️ "cachorro caramelo" é 100/100 na busca do YouTube (`viitu.buscas_yt`, 26/12): **CARAMELO continua no título**, Biscoito é o nome na placa e na fala. ❌ o dente saiu: mesmo maior e mais branco continuou parecendo baba no teste | esperando o dono: sem nada × língua de fora |
| Vó | igual à avó dele, por foto, "adaptando pro máximo" | ✅ traço de gente de verdade foge do clichê bobe + óculos de gatinho. Cuidado: ela tem que parecer vó em 1 segundo; exagerar só 2 ou 3 traços; ela saber e topar | esperando foto |
| Gato | ser o gato dele, por foto | ✅ gato é dos temas mais fortes do estudo (8,0 e 5,2 mi). Entra como dono do próprio vídeo, não espremido no do cachorro | esperando foto |
| Juninho | nome e tipo genéricos; quer bem caricato | ✅ trocar. Proposta: vira o GENRO da vó (sogra × genro é briga que todo mundo conhece; briga de família rendeu 2× no estudo) | esperando escolha |
| Voz | sair do Otto | ✅ dois canais com a mesma voz viram "o mesmo canal". Não usar voz batida (Keren, Will, Amandoca: mais de 1 bilhão de letras/ano) | esperando escolha |
| Fim → começo | o último quadro não emenda no primeiro | ✅ erro nosso. O último pedaço (0,75 s) agora é o quintal do começo com a casinha já caindo; o último quadro é o instante antes do primeiro. O conselho vetou "repetir a imagem do começo", mas a #41 era de clipe LONGO e parado; aqui é menos de 1 s e em movimento | feito em `cinema3d` (cena 70) |

## Foto de gente da família
- A foto serve só para olhar os traços. Não vai para o GitHub, nem para o vídeo, nem para serviço de fora.
- O boneco é caricatura carinhosa: nada que humilhe. O nome dela não aparece sem ela querer.
- Quem faz papel de quem erra (o genro) NÃO deve ser parecido com alguém real sem a pessoa topar.

Conselho: `dados/conselho/2026-12-26_1134_*`. Opções desenhadas por `cinema3d/elenco.py`.

## Vozes testadas em 26/12 (mesma frase do vídeo, ElevenLabs, modelo eleven_v4)
| Nº no vídeo de escolha | Voz | voice_id | Ritmo | Nota do ouvido (natural + calor + humor, 2 escutas, máx. 30) |
|---|---|---|---|---|
| 1 | Lax, homem debochado | tS45q0QcrDHqHoaWdCDR | 3,2 palavras/s | 23 e 15 |
| **2** | **Victor Pinho, homem animado** | LuQ9eaWO9yCQrR73VQFa | 2,7 | **25 e 25** (a mais estável; indicada) |
| 3 | Ale Garcia, homem tranquilo | kd1lRcSdRGIfyKxQKjmH | 2,7 | 16 e 21 |
| 4 | Luana, mulher seca | rthJ5Dw4ng8Orz8mYafh | 2,8 | 20 e 18 |
| 5 | Malu, mulher contando caso | fhtZMBwha5du5OxuvexO | 2,6 | 24 e 22 |
| 6 | Sergio, homem mais velho | rnJZLKxtlBZt77uIED10 | 2,7 | 18 e 27 (variou muito) |

Todas leram a frase certa (conferido por transcrição). A nota é do Gemini, serve de pista; quem decide é o ouvido do dono.

## Emenda (vale para todo vídeo do canal)
- Último plano = o mesmo cenário e câmera do primeiro, no instante ANTES dele, em movimento, por menos de 1 s (`c70` em `cinema3d/caramelo.py`: a função do primeiro plano rodando com tempo negativo).
- A música também emenda: o último trecho da `upbeat_brincalhao` termina num compasso em que ela ainda soa (28,125 s da faixa), sem o sumiço de volume do fim (`fade_fim`).
