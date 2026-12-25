# Análise do canal — 25/12/2026 (pedido do dono: "acho que ele está indo muito mal")

Fonte: YouTube Analytics e listas de vídeos pelo vidIQ, dados fechados até 22/12. Contas em 63 vídeos publicados (12/10 a 22/12).
Status: ANÁLISE. Nenhuma regra mudou; mudança só com o "sim" do dono.

## O tamanho da queda
- Últimos 14 dias (09–22/12): 60,9 mil views, contra 202,3 mil nos 14 anteriores (−70%). Inscritos: 98 contra 135 (−27%).
- O mês parece bom (+38% de views) só por causa do Stuka (121 mil) e da cadeira (29 mil).
- Vídeo típico (mediana): out–05/11 15,0 mil · 09–28/11 5,7 mil · 29/11–03/12 16,1 mil · 04–13/12 2,1 mil · 14–22/12 2,1 mil.
- 789 inscritos.

## Não foi o mercado (mesmas semanas, canais brasileiros pequenos)
| Canal | Inscritos | O que mostra | Vídeo típico 14–23/12 | Duração típica |
|---|---|---|---|---|
| Mattos | 3,4 mil | gente real fazendo a coisa que a voz conta | 30,8 mil | 16 s |
| MK Shorts | 15,8 mil | família real, emoção | 18,8 mil (era 1,5 mil em novembro, quando fazia GTA) | 28 s |
| Injeção de Curiosidades | 5,7 mil | processo real feito à mão | 7,9 mil (era 26,2 mil em novembro) | 22 s |
| Korvashi | 1,4 mil | "Por que essa máquina…" (explicação de máquina) | 1,7 mil | 40 s |
| **Viitu** | 789 | imagem de banco + 3D explicando | **2,1 mil** | 23 s |

## O que separa os vídeos que andam dos que param
- **Ser revisto.** Assistido ≥ 105%: 15 de 20 passaram de 10 mil. Abaixo de 85%: 0 de 14.
- Primeiro segundo da curva: cadeira 185%, dedo 179%, piso molhado 175% × cavalo 152%, submarino 138%, SEAL 127%.
- **Imagem.** Nos fortes, a imagem É a história (dá para entender sem som). Nos fracos de dezembro, a abertura é imagem de banco parada
  (avião no céu, vela, olho do cavalo, submarino de longe) e depois 3D explicando.
- 3D até 30% do vídeo: mediana 5,7 mil (n=11). Acima de 30%: 2,0 mil (n=11), com o Stuka (83% de 3D, 121 mil) de exceção.
- Pior queda do SEAL: 26 pontos entre 4,3 s e 6,3 s, em "da Marinha americana: quem se debate".

## O que NÃO explica sozinho
- Duração: depois de 09/11 não há relação entre duração e views (0,05), e concorrentes de 22–28 s vão bem.
- "Passou do começo" (proxy: engajadas ÷ views): 54% em outubro, 49% agora; relação fraca com views (0,08).
- Chamada no fim: a queda final existe também em vídeos sem chamada (cadeira, piso molhado).

## Defeito achado na nossa edição
- A imagem é escurecida DUAS vezes nas bordas (`viitu/editar.py` vignette + `remotion/src/Short.tsx` Acabamento).
  Medido em 13 vídeos, clipe original × vídeo pronto: bordas −56%, imagem inteira −30%, centro −3%.
- O Stuka e o "sem paraquedas" tiveram o escurecido desligado em parte das cenas. É pista, não prova de causa.

## Limites
- Falta o "ficaram × passaram direto" (só pelo Studio ou extensão no computador).
- Outubro usava clipe viral de terceiro, com mais risco de direitos; hoje isso só entra pela exceção §0j (TikTok, neutro, transformado, com crédito).
- É comparação entre vídeos, não teste controlado. As 24 h do vídeo das 3 pontes (F6) ainda não fecharam: 1.234 views em 8,7 h, 4º de 9.
- Trégua de Natal (24/12 06h): 113 views em 20,7 h, o pior do mês; pode ser também o feriado.

## Proposta (esperando o "sim")
1. Teste "cena real": 4 vídeos de 12–18 s às 18h de 28 a 31/12, contra os de 06h já agendados. A imagem inteira mostra o que a voz conta; 3D só se faltar 1 cena.
2. Tirar o escurecido das bordas nos vídeos novos.
3. Em 02/01 comparar; se a cena real ganhar, as 6 vagas livres de 02–07/01 seguem o mesmo molde.
