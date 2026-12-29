#!/bin/bash
# montar.sh <pasta de quadros> <som da sacudida> <saida.mp4>  — junta os quadros com música e efeitos (sem voz)
cd "$(dirname "$0")/../../.."; T=biblioteca_sfx/02_transicoes_sutis; F=biblioteca_sfx/03_foley_textura
ffmpeg -v error -y -framerate 30 -i "$1/%04d.jpg" -i assets/musica/jogo_antigo/animado_humor/aventura_feliz_tinyworlds.mp3 -i "$2" -i $F/gen_agua_enchendo_travessa.mp3 -i $T/swish_pano.mp3 -i $T/pop_macio.mp3 -i $F/gota_agua.mp3 -i $T/whoosh_rapido.mp3 -i $T/clique_seco.mp3 -filter_complex "
[1:a]atrim=0:10,volume=-15dB,afade=t=in:d=0.05,afade=t=out:st=9.4:d=0.6[m];
[2:a]atrim=0:3.0,volume=-4dB,afade=t=out:st=2.7:d=0.3[a];
[3:a]atrim=0:3.3,volume=-15dB,afade=t=in:d=0.6,afade=t=out:st=2.8:d=0.5,adelay=300|300[b];
[4:a]asplit=3[p1][p2][p3];[p1]volume=-9dB,adelay=3400|3400[c1];[p2]volume=-5dB,adelay=6250|6250[c2];[p3]volume=-7dB,adelay=6430|6430[c3];
[5:a]asplit=3[q1][q2][q3];[q1]volume=-6dB,adelay=3780|3780[e1];[q2]volume=-6dB,adelay=6840|6840[e2];[q3]volume=-5dB,adelay=7020|7020[e3];
[6:a]asplit=4[g1][g2][g3][g4];[g1]volume=-8dB,adelay=4150|4150[h1];[g2]volume=-9dB,adelay=4550|4550[h2];[g3]volume=-8dB,adelay=5000|5000[h3];[g4]volume=-10dB,adelay=5500|5500[h4];
[7:a]asplit=2[w1][w2];[w1]volume=-10dB,adelay=8050|8050[i1];[w2]volume=-13dB,adelay=8950|8950[i2];
[8:a]volume=-8dB,adelay=8680|8680[k];
[m][a][b][c1][c2][c3][e1][e2][e3][h1][h2][h3][h4][i1][i2][k]amix=inputs=16:normalize=0:duration=longest,atrim=0:10,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[au]" \
 -map 0:v -map "[au]" -t 10 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$3"
