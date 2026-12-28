# Velocidade do desenho em massinha (medido em 28/12/2026, 4 núcleos, 1080×1920)

Motivo: o dono mandou o vídeo "OPUS 5.6 agora cria qualquer ESTILO de VÍDEO" (canal LABS, `bcSQOIU7Jrk`) e pediu para ver o que servia para nós.

| Jeito | Tempo de 1 imagem inteira | Observação |
|---|---|---|
| Antigo: 3 cenas juntas, 6 amostras | 65–72 s cada (≈ 23 s por imagem) | havia prévias rodando junto em parte da medida |
| 1 cena sozinha, 6 amostras | 12,5–14 s | as 3 juntas brigavam pela máquina |
| 1 cena sozinha, 3 amostras | 7,2–8,1 s | diferença média de 1 em 255; olhadas lado a lado, iguais |
| 2 cenas juntas, 3 amostras | 14 s cada (≈ 7 s por imagem) | mesmo ritmo, e aproveita as partes que usam 1 núcleo só |
| 720p com aumento para 1080p | 6,6 s | perde contorno por quase nada de ganho: não usar |

**Padrão novo:** `cinema3d/desenhar.sh` (2 cenas juntas, 3 amostras). Na fila real do bv004: de ~5 para ~15 imagens por minuto.
Tremor entre dois quadros iguais: 0,96 (6 amostras) × 1,20 (3 amostras) em 255: não aparece no celular.
Capa e arte parada continuam com 24 amostras.

## O que o vídeo ensina e a gente já faz
Ficha do estilo em números · biblioteca de personagens e objetos · piscar, olhar antes da cabeça, exagero · cenas de 2–3 s · tempo de cada palavra
· rascunho pequeno antes · várias imagens numa folha só · cada cena num arquivo separado · 24 quadros · tudo guardado num passo a passo (`/bichos`).

## O que não serve
O "19x mais rápido" dele compara um programa caseiro sem otimizar com o mesmo programa otimizado. O nosso desenhista (Blender) já vem otimizado.
Trocar para o desenho chapado em C++ seria mais leve, mas acaba com a massinha, que é a cara do canal.
