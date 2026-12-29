---
name: bichos
description: Fluxo automático do canal novo (Bichos da Vó, massinha em 3D) — do radar de tema até o vídeo pronto para o dono assistir. Use quando o dono falar do canal novo, do caramelo, da vó, pedir tema/roteiro/vídeo desse canal ou digitar /bichos.
---
# /bichos — fluxo do canal novo
> **PARADO desde 29/12 (decisão do dono).** Não produzir nem agendar mais nada; as peças ficam guardadas. Ver `dados/canal_novo/LEIA.md`.
Ler antes: `dados/canal_novo/LEIA.md` (plano) · `estetica.md` (visual) · `estudo_modelos.md` (de onde vem o tema). As regras de voz, som, direitos e "pode" do CLAUDE.md valem aqui. Nada vai para o YouTube sem o "pode".

1. **Tema** — `python3 -m viitu.radar_bichos` (≈ 50 unidades da API). Ler os 12 primeiros e escolher por esta ordem: cabe na casa da vó → já provado lá fora (≥ 1 mi) → livre ou fraco aqui (abrir a busca e conferir, o radar só lê título) → dá uma piada impossível. Conferir o escolhido com `python3 -m viitu.provar <link> --papel validacao`. Não repetir bicho dos 2 últimos vídeos.
2. **Fatos** — 3 a 5 páginas de associação veterinária (RSPCA, PDSA, ASPCA, Cornell, MSD, VCA, AAFP, universidades) ABERTAS e lidas; uma fonte por degrau. Degrau sem fonte sai.
3. **Roteiro** — nosso, nunca tradução: não ler a legenda do vídeo de fora antes de escrever o primeiro rascunho. Escada de 6 a 8 degraus (solução → problema novo → "então…" → "esse é o [apelido]"), virada no fim, 2:20–2:50, ~2.300 letras. Depois comparar com o de fora: se a ordem dos degraus for a mesma, refazer.
   - **Nada que avise "acabou" antes da hora (dono 26/12):** sem a palavra "fim", sem letreiro FIM, sem tela parada nem silêncio longo no meio. O falso final vira pista de que vem mais: a luz apaga e, no escuro, o Biscoito abre um olho (`caramelo.py`, cena 47).
4. **Mapa de cenas** — por degrau: 1 cena do problema, 1 piada impossível, 1 reação, 1 letreiro. 1,8–2,5 s cada.
5. **Voz** — Lax, a voz deste canal (`python3 -m viitu.voz <p> --voz tS45q0QcrDHqHoaWdCDR`), só com o roteiro fechado; depois transcrever tudo e comparar com o texto ANTES de desenhar (26/12: ela falou "tatete") (plano: ~30 mil letras/mês somando o Viitu). Os tempos das cenas saem do `palavras.json`.
6. **Massinha** — `bash cinema3d/preparar.sh` (Blender, ~10 s, uma vez por sessão). Cada plano é uma função com `pose(t)` (modelo: `cinema3d/anim_teste.py`). Modelo mais novo e mais fácil de copiar: `cinema3d/gato_agua.py` (`@cena('nome', começo)`), com `pecas_agua.py` e `plano_gato.py`. Primeiro 2 imagens pequenas por plano e olhar todas; só depois o desenho inteiro com `cinema3d/desenhar.sh <modulo> <pasta>` (2 cenas juntas, 3 amostras: 3x mais rápido que antes, medido em `cinema3d/VELOCIDADE.md`), solto do terminal. Prévia só com a fila parada por instantes, sempre retomando no mesmo passo.
7. **Montagem** — `cinema3d/montar.py` (legenda, voz, música nossa, efeitos). Conferir: `viitu.ouvir` nos efeitos, folha de quadros, volume.
8. **Entrega** — vídeo + título no padrão do nicho ("NUNCA [ação] o [BICHO] que [problema]" + 1 emoji, dono 27/12) + descrição com fontes e créditos + capa, mostrados ao dono. Esperar o "pode".
9. **Depois de 7 dias no ar** — anotar o resultado e comparar com a nota que o radar deu; acertar os pesos do radar.
