# Análise 09/12/2026 — "Por que construir uma ponte redonda?" (@avidamaravilha) — enviado pelo dono
Link: https://youtube.com/shorts/tCuSi8iJhVI · arquivo de vídeo NÃO disponível (a nuvem não baixa do YouTube; sem rea-video).
Fontes: API do YouTube (viitu.canal, 09/12) · raio-X do Gemini (descreve, pode errar) · pesquisa web da ponte.

## Números (CANAL-externo, API, 09/12 ~19h)
- 116.506 views · 4.158 likes (3,57%/view, percentil 81 do canal) · 111 comentários (0,095%/view, percentil 92; mediana do canal 0,022%) · 57 s · postado 12h.
- Canal: 534 mil inscritos, mediana 646 mil (250 Shorts), mediana desde 25/11 = 265 mil. Entre os 14 vídeos das 12h dos últimos 14 dias, a ponte está em 12º. → **para ESSE canal ela é mediana-baixa; "outlier" só para quem tem 715 inscritos.** A diferença principal é a base do canal, não o roteiro (efeito exato: NÃO SABEMOS).

## Escada de dúvidas (transcrição Gemini: 119 palavras ≈ 2,1 pal/s — hipótese, pode estar cortada)
| tempo | fala | abre | fecha |
|---|---|---|---|
| 0–8 | "Por que alguém gastaria dez milhões de dólares para construir uma ponte em círculo? Uma ponte reta teria sido muito mais curta e mais barata." (aérea da ponte + seta + linha amarela da rota reta) | D1 por que círculo? (a alternativa barata já está no gancho) | — |
| 8–17 | "Essa é a ponte da Laguna Garzón, no Uruguai. Antes dela, os carros atravessavam numa balsa minúscula…" (mapa + foto de arquivo) | D2 por que precisava de ponte? | identidade (onde) + propósito (substitui a balsa) em ≤ 1 batida |
| 17–27 | "Mas moradores e ambientalistas barraram a obra por anos, porque a lagoa é área protegida de cisnes de pescoço preto." (cisnes) | D3 como construir então? | — (o "Mas" cola) |
| 27–38 | "Então o arquiteto jogou a linha reta no lixo e um empresário pagou a maior parte dos 10 milhões…" | D4 por que o círculo ajuda? | D3; explica o preço do gancho |
| 38–52 | "Numa curva fechada ninguém consegue correr. Carros devagar fazem menos barulho e vibração." | — | D1 (payoff a ~67%) |
| 52–57 | "Genialidade ou um desperdício de dez milhões?" | L1 (opinião) | liga no "dez milhões" do gancho |
Contas: ≤ 2 dúvidas abertas juntas ✔ · identidade da coisa nomeada em ≤ 1 batida e na tela ✔ · propósito (balsa) até 28% ✔ · promessa paga a 67% (depois dos 40%, sem problema nesta estrutura longa) · só o loop fica aberto ✔. É a ESCADA que o dono descreveu, com 57 s.

## Fatos (pesquisa web, grau TERCEIROS)
- Projeto de Rafael Viñoly; o anel serve para reduzir a velocidade e dar vista da lagoa; substituiu balsa de 2 carros (Dezeen, Metalocus, site do escritório).
- US$ 10 mi, 80% pago por Eduardo Costantini: só Wikipedia/espelho (não primário). Cisnes: as fontes dizem "santuário de aves", não que o círculo foi escolhido por causa dos cisnes → o vídeo simplifica ("ninguém consegue correr" é o argumento do projetista, não medição).

## O que NÃO dá para dizer (NÃO SABEMOS)
Som (Gemini listou só 3 efeitos em 57 s — pouco confiável), loudness, música exata, cortes reais: precisa do ARQUIVO (dono manda pelo Drive → `rea-video decompose`).
Retenção/"continuaram assistindo" deste vídeo: só o dono vê o Studio dele, nós nunca vemos o do outro canal.

## Resposta da IA do YouTube ao dono — avaliação
- "15–27 s é o padrão dos outliers": contradito por ESTE vídeo (57 s) e pelo canal (n=250: 31–180 s medianas 744 k–2,3 M; 21–30 s 73 k; 0–20 s só 4 vídeos, 24 k; mas há ≤ 30 s fortes: 10,6 M, 4,3 M, 4,0 M → curto também funciona, só é menos frequente). Correlação, não causa.
- "70–75% continuaram assistindo é a meta": o YouTube diz que NÃO publica benchmark (conhecimento_analise §1, OFICIAL). Número sem fonte.
- "Título curto + gancho visual no 1º segundo": o gancho visual já fazemos; o título quase não é visto no feed (§2, PLAUSÍVEL). Nesse canal, título terminando em "?" 1,3× a mediana (57 vs 193 vídeos).
- Os números do Viitu que ela citou batem com o que já temos (Stuka 70,2% em 48 h). Não trouxe nada novo e não tem dados do outro canal (ela mesma disse).

## O que entra no Viitu (máx. 3 — nenhuma regra mudada; BÍBLIA intocada)
1. CTA = pergunta BINÁRIA que reusa o número do gancho ("Genialidade ou desperdício de 10 milhões?"): comentários 4× a mediana do canal (1 vídeo = hipótese; testar no próximo CTA-pergunta).
2. Gancho com a ALTERNATIVA ÓBVIA desenhada por cima da imagem real (linha amarela da rota reta vs ponte circular): cria a dúvida só pela comparação. Já temos seta/círculo; falta testar "linha de caminho".
3. Teste controlado de DURAÇÃO (~35–40 s com a escada completa, 1 variável) → só via /conselho, porque o teto de 25 s é decisão do dono (28/11).
