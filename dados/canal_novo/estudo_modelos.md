# Estudo a fundo dos canais modelo (dono 25/12: "descobrir como eles trabalham, onde eles pesquisam o tema, que é o mais importante")
Dados: YouTube Data API em 25/12/2026 (views do dia), 12.230 comentários lidos, legendas de 6 vídeos, páginas e descrições dos próprios canais.
Script da cadeia e tabelas: refazer com `python3 -m viitu.radar_bichos`.

## 1. De onde sai o tema
**Eles não inventam o tema. Vigiam um grupo pequeno de canais e refazem o que já estourou.** 26 temas casados com data e hora:

| Tema | Lá fora primeiro | Aqui depois |
|---|---|---|
| Barra na caixa dos filhotes | bru3D 24/11 · 34,3 mi | japensou +1 dia 1,5 mi · Anima HTML +14 dias **17,3 mi** |
| Água do gato longe da comida | bru3D 22/11 · 10,6 mi | japensou +3 dias 47 mil · say3D +9 dias **3,5 mi** |
| Filhote de hamster, não encoste | codebruh 02/12 · 6,8 mi | Anima +11 dias **13,9 mi** · Pet Wise +20 dias 9 mil |
| Poleiro liso do periquito | codebruh 29/11 · 2,9 mi | say3D +20 dias **3,8 mi** (japensou já tinha feito em 22/11, 481 mil) |
| Gatinhos sozinhos | codebruh 05/12 · 6,3 mi | Anima +4 dias 1,8 mi |
| Humano de estimação | codebruh 04/12 · 16,8 mi | Anima +7 dias 4,2 mi |
| Pintinho em caixa sem canto | bru3D 20/11 · 10,3 mi | japensou no mesmo dia 3,1 mi |
| Churrasqueira com 2 respiros | codebruh 10/12 · 10,2 mi | japensou +9 dias 0,76 mi |
| Bunker dos fogos | Furhitect 20/12 · 20 mil | O Bicho Tem Razão +3 dias 0,76 mi |

- **Tempo entre o de fora e o daqui (vídeo do meio):** Anima HTML 8 dias (12 temas) · say3D 18 dias (5 temas) · japensou no mesmo dia (18 temas).
- **Chegar primeiro não ganha; fazer melhor ganha.** japensou costuma ser o primeiro daqui e fica com ~15% das views do de fora; say3D chega 18 dias depois e passa o original (1,3×).
- **Não é só o tema, é o roteiro.** say3D "água do gato" segue o vídeo do bru3D degrau por degrau, na mesma ordem (areia → areia longe → arranhador → caça antes de comer → visita e prateleira → janela e tela → água longe). Anima "hamster" segue o codebruh (não encoste → não troque o forro → quarto calmo → ovo cozido → tirar o pai → 14 dias → roda → 28 dias → cada um na sua). **Nós não fazemos isso:** tema validado sim, roteiro nosso (regra 3 do CLAUDE.md). O público também cobra: "copia de um canal gringo, é literalmente o mesmo roteiro".
- **A mão é dupla:** japensou publicou hamster, tartaruga e axolote 1 a 4 dias ANTES dos de fora, e o Furhitect refez o "fazenda de patos" da Anima 4 dias depois. É uma roda de canais se copiando. Quem teve a ideia primeiro em cada caso não dá para provar.
- **Correção (o que eu tinha dito ao dono em 25/12):** falei que o "feno do coelho" do Grunt Tales "virou" vídeo do japensou. As datas batem, mas em outros temas o japensou veio antes do Grunt Tales. Os dois podem estar olhando a mesma fonte.
- **Fato vem de associação veterinária**, e isso está na descrição: AAFP, ASPCA, RSPCA, PDSA, Cornell, MSD/Merck, VCA, Purdue, AKC.

## 2. Como cada um trabalha
| Canal | Ferramenta (dito por eles) | Rotina | O que segura |
|---|---|---|---|
| Desmontando o Mundo (632 mil inscritos) | vende curso de R$ 297: "Configurar o Claude e o kit", render na nuvem, roteiro e ajustes à mão; voz do criador | 1 a 2 por semana hoje | personagem fixo (Zé Parafuso) e as falas dele, comentário com 1.016 curtidas |
| say3D (64 mil, 9 vídeos, 35,8 mi) | modelos livres do Sketchfab repintados + som livre, tudo creditado | 1 a cada 2–3 dias, 00h de Brasília | casa aberta em corte, 28 planos de 5,4 s, fontes na descrição |
| Anima HTML (152 mil) | o nome diz: animação em HTML | 1 por dia, 17h30 de Brasília | trocou o "NUNCA" por título de cena; versões de 7–8 min morreram (3–4 mil) |
| O Bicho Tem Razão (3,9 mil) | "animação em código próprio, voz gerada com IA" | 2 a 5 por dia | 68 planos de 1,8 s, apelido em cada degrau, careta e objeto bobo; caiu de 755 mil para menos de 10 mil repetindo fogos |
| Pet Wise (2,2 mil) | — | 1 por dia, 12h | responde quase todo comentário |

**A ferramenta é a mesma que a nossa.** O que separa é gosto: personagem, ritmo, acabamento e a escolha do tema.

## 3. O que está gasto e o que ninguém ocupa
- Gasto: título "NUNCA…", contorno preto fino, parede bege, casa de filme americano, voz sem personagem, os mesmos 25 temas.
- Vazio: casa brasileira de verdade, turma fixa com jeito próprio, material com cara de feito à mão, história que continua de um vídeo para o outro.
- Atenção: a Anima usou uma avó e piso de ladrilho no vídeo da gata (22/12). Se virar rotina dela, a nossa diferença tem que estar no material (massinha) e no humor, não só em "ter uma avó".

## 4. Limites deste estudo
Canais que fracassaram aparecem menos na busca. Os casamentos foram feitos lendo os títulos (e a legenda inteira em 2 pares). "Vigiam" é a leitura das datas e da semelhança; nenhum deles declarou isso.
