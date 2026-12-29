# Teste "desenho 3D" (dono 29/12: "pode tudo") — 10 s sem voz, só para ver se a gente chega na qualidade do Say3D. NÃO publicar.
**História:** shiba sai do banho e se sacode → a sala enche de água → quadrinho "pelo duplo" explica → vira "cachorro-sushi" e o hashi leva.
**Nada copiado:** cenário (sala japonesa), personagem, piada, letreiro e quadrinho são nossos. Da referência veio só a linguagem: cor chapada, traço preto, casa aberta, letreiro 3D amarelo, painel que explica.

**Como é feito:** `cena.js` (cena e movimento) + `traco.js` (cor chapada e contorno) → `filmar.js` grava os quadros → `montar.sh` põe música e efeitos. Roda no navegador que já existe na nuvem, sem Blender.
- Quadros: `node filmar.js <pasta com shiba.glb e chapada.png> <saida> 2 0:2` e, junto, `1:2` (duas metades ao mesmo tempo).
- Tempo medido: ~2,6 s por quadro em cada metade. 10 s de vídeo ≈ 6 a 10 min; 1 min ≈ 40 min a 1 h.

**Créditos:** cachorro "Animated Dog, Shiba Inu", de quander (Sketchfab, CC BY 4.0, repintado): https://sketchfab.com/3d-models/9abfce885a834399b2c3ccaed51cd474 · música "aventura_feliz_tinyworlds" (ver `assets/musica/jogo_antigo/LEIA.md`) · letra Lilita One (livre).
O modelo e a pintura não ficam no repositório (10 MB); a pintura sai da original: laranja #F0A04B, creme #FFF3DF, preto #2E1C18, olho de bolinha por cima.

**Dono (29/12):** gostou da arte, da animação e dos sons; pediu o letreiro fora da parte coberta pelo nome do canal (feito, com trava na gravação).

**O que falta se virar canal:** pessoas no mesmo traço, casa inteira em corte, 2 ou 3 bichos, voz e legenda.
