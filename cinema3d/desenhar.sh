#!/bin/bash
# Desenha todas as cenas de um vídeo, em ordem, sem parar. Uso (sempre solto do terminal):
#   setsid nohup bash cinema3d/desenhar.sh <modulo> <pasta> [cenas...] >/dev/null 2>&1 </dev/null &
# 2 cenas por vez e 3 amostras = medido em 28/12 (tabela em cinema3d/VELOCIDADE.md). Mudar: JUNTAS=1 AMOSTRAS=6.
C=$(cd "$(dirname "$0")" && pwd); PY=${PY_BLENDER:-/tmp/claude-0/s/679921025614/scratchpad/bl/v/bin/python}; M=$1; P=$2; shift 2; mkdir -p "$P"
[ $# -eq 0 ] && set -- $(grep -oE "^@cena\('[0-9]+[ab]?'" "$C/$M.py" | grep -oE "[0-9]+[ab]?")
printf '%s\n' "$@" | xargs -P "${JUNTAS:-2}" -I{} sh -c "nice -n 12 $PY $C/filmar.py $M $P {} 1080 1920 ${AMOSTRAS:-3} > $P/{}.log 2>&1; grep -hE '^({} (fim|pronta))|^[A-Za-z]*Error' $P/{}.log | grep -v CUEW" > "$P/geral.log"
echo TERMINOU >> "$P/geral.log"
