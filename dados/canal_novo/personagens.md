# Personagens do canal novo (dono 26/12, depois de ver o piloto: "no demais eu gostei bastante do vídeo")

**Pedido do dono:** escolher a aparência de cada um, "seguindo uma lógica… aqueles 3 pilares do Abraham, só que aplicado ao personagem". E: "avalie o que eu te pedi para que você não aprove nada que vá prejudicar o canal".

## Os 3 pilares, virados para personagem
| Pilar | Pergunta para cada personagem | Reprova se |
|---|---|---|
| **Atrai** (faz parar) | tem um contraste que se lê em 1 segundo, só pela silhueta? | parece boneco comum |
| **Fica** (estética) | tem UMA marca só dele, igual em todo vídeo, que dá para desenhar de memória? | tem cinco enfeites e nenhum manda |
| **Espalha** (conceito) | a pessoa pensa "eu tenho um desses na família" e manda para ele? | ninguém conhece alguém assim |

Mais duas travas nossas: **os olhos sempre aparecem** (a reação é o que o público mais elogia) e **a marca tem que ser entendida no celular** (se precisa explicar, sai).

## Decisões (dono 26/12: "neto, 1, voz 1")
| Quem | Marca principal (uma só) | Apoio | Os 3 pilares |
|---|---|---|---|
| **Vó** | conjuntinho verde-limão de manga bufante + raiz branca no cabelo escuro cacheado | óculos vinho retangular, unha e relógio vermelhos, cordão, pano de prato no ombro. **Arma secreta:** óculos escuro vermelho, só na hora da sentença (`vo(sol=True)`) | atrai: verde contra a parede azul, óculos vermelho · fica: raiz branca + sentença de óculos · espalha: "é igual à minha vó" |
| **Biscoito** (cachorro) | uma orelha em pé, outra dobrada, cara séria | medalha de biscoito, placa BISCOITO na casinha. Nada na boca (opção 1 do dono; o dente parecia baba) | "cachorro caramelo" é 100/100 na busca: CARAMELO fica no título |
| **Juninho, o neto** (opção B, rosto e cabelo escolhidos pelo dono em 26/12) | cachos loiros descoloridos, bem definidos, com a raiz e as laterais escuras | sobrancelha grossa, olhar sossegado de lado, argola de prata, corrente de elos, camisa preta com nuvens vermelhas de contorno branco, lembrando a Akatsuki (dono 26/12; `CAMISA=nuvem`), celular na mão. Sem óculos na testa: escondia o cabelo, que é a marca | o que "viu num vídeo" e faz errado |
| **Petisco, o gato** | focinho preto, de quem enfiou a cara no café | máscara marrom com risco branco, pinta preta na pata esquerda, orelhão pontudo, olho meio fechado de quem julga, pote roxo de orelhinha | estreia num vídeo de gato, não no do Biscoito |
| **Gambá** | mora na casinha dos outros | barriga de pera, rabo rosa | piada fixa |
| **Voz** | voz 1 (Lax, homem debochado), `python3 -m viitu.voz <p> --voz tS45q0QcrDHqHoaWdCDR` | sai do Otto | canal separado do Viitu |

Código: `vo()`, `gato()`, `potinho()`, `caramelo()` em `cinema3d/personagens.py`; `gente('neto')` em `cinema3d/pecas.py`.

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

## Voz nova: o que conferir sempre (26/12)
- **Transcrever a narração inteira antes de desenhar.** A Lax falou "tatete" no lugar de "tapete" na frase da chamada; só apareceu na conferência palavra por palavra. Conserto: regravar só a frase (com a frase de antes e a de depois no pedido, para o tom sair igual) e encaixar nos silêncios.
- Trocar a voz não refaz cena: `cinema3d/ritmo.py` estica ou aperta o relógio das cenas, dos sons e da câmera pelas palavras (`palavras_v1.json` = voz em que as cenas foram animadas).

## Estampa de roupa (dono 26/12, sobre a camisa laranja com o kanji: "parece um disco reto na barriga e o desenho no original não fica ali")
- Estampa segue a **curva do corpo** e dá a volta (frente, lados, costas e manga). Nunca um disco chapado colado na barriga.
- Referência de anime ou filme: olhar **onde** o desenho fica no original antes de colocar. A forma é nossa, modelada do zero; não copiar logo, nome nem personagem.
- Colar e cordão dão a volta no pescoço (`volta()` na vó, `no_pescoco()` + `elos()` no Juninho): saem da nuca, passam por cima da gola e caem no peito. Nunca abrem no ombro nem terminam no peito (dono reclamou 2 vezes).
