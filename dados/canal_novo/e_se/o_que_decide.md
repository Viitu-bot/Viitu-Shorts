# O que decide se um vídeo vai bem? (pergunta do dono, 01/01/2027)
Base: amostra por sorteio, canais novos de "e se" em português (15/09 a 28/12/2026), 6.624 vídeos de 223 canais. Scripts: `viitu/o_que_separa.py` (números), `viitu/o_que_separa_assiste.py` e `viitu/o_que_separa_ver.py` (vídeos assistidos às cegas pelo Gemini, sem saber as views). 126 vídeos assistidos.

## O que o YouTube diz (oficial)
- Conta se a pessoa escolhe assistir e se fica; duração média e % assistida são sinais; satisfação vem de curtidas e pesquisas; concorrência, interesse pelo assunto e época também pesam (support.google.com/youtube/answer/11914225).
- Cada vídeo é avaliado sozinho; um fraco não pune o canal; testar não confunde o sistema (answer/16559651).

## O que eu medi
1. **Tema quase não separa.** 49% da diferença de views vem de qual é o canal. Do resto, o tipo de tema explica 0,4%. Duração, tamanho do título e curtidas por view: nada.
2. **A mesma ideia dá resultado oposto.** Foi bem num canal não prevê ir bem no outro: correlação 0,03 (3.724 pares). Exemplo: "força dobrasse todo dia", 940 mil (`E_xbFbnzqDk`) × 1,2 a 1,9 mil (`GJF0m2KUlz0`, `FA4lfP4xEfY`, `4rd_oTVhc4U`, `pQbssfvUkEM`).
3. **Canal forte × canal fraco, vídeo típico de cada um (19 × 15):** piadas 3,0 × 1,3 · algo que o brasileiro vive 84% × 47% · primeira coisa absurda na tela aos 9 s × 26 s · imagens nos 10 primeiros segundos 6,1 × 4,9 · alguém querendo algo 76% × 40%. INDÍCIO: testei 19 coisas, amostra pequena, anotação por máquina.
4. **Dentro do mesmo canal, nada separou o que estourou do vizinho (44 pares).** Qual vídeo estoura não deu para prever.
5. **Até quem acerta erra muito:** 40 de 191 canais tiveram um de 100 mil; neles, 6,6% dos vídeos chegaram lá (1 em 15).
6. **No Viitu (régua):** assistido ≥ 105% → 15 de 20 passaram de 10 mil; < 85% → 0 de 21.

## O 940 mil × os de mil (mesma ideia)
O de 940 mil é uma família: arranca a maçaneta e a mãe cobra → empurra o carro do pai → o pai abre uma transportadora → demole o prédio errado e perde tudo → a mãe manda limpar o quintal. Cada coisa causa a próxima, com piada. Dois dos outros são lista de pesos. Desenho simples nos dois lados. **Não é garantia:** outro do mesmo canal, com a mesma receita, fez 3,5 mil (`F6GEi3Ca594`), e um dos de mil também tem história.

## O que muda para nós
- Tema é filtro. O esforço vai para a história: um absurdo na tela no 1º segundo, alguém querendo algo, cada coisa causando a próxima, piada a cada degrau, coisa de bairro.
- **Antes de escrever, assistir aos parecidos, não só ler o título** (erro de 01/01: a 1ª versão da sombra repetia o motor de um vídeo de 984 mil).
- Julgar o canal por 15 vídeos, não por 1. Revisar com os nossos números aos 8 a 10.
