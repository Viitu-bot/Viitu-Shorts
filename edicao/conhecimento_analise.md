# Como analisar canal, vídeo e retenção — base validada (08/12/2026)
Regra: toda resposta sobre "por que o vídeo foi bem/mal" cita o GRAU abaixo. Sem grau = é achismo e tem que ser dito.
**OFICIAL** = página de ajuda/blog do YouTube lida em 08/12 · **PESQUISA** = artigo científico · **TERCEIROS** = veículo/ferramenta ·
**CANAL** = dado nosso (API/print do dono) · **NÃO SABEMOS** = ninguém publicou.

## 1. Definições oficiais (support.google.com/youtube/answer/12220281, lido 08/12)
- **"Stayed to watch" (Quantos ficaram):** "% de vezes que os espectadores ficaram para assistir além dos segundos iniciais de um Short." O YouTube NÃO diz quantos segundos. OFICIAL.
- **Engaged views:** vezes que ficaram além dos segundos iniciais, sem contar loops. Média de duração e % média assistida são calculadas SÓ sobre quem ficou. OFICIAL.
- **Views:** contam quando o vídeo começa a tocar. A página diz que "a partir de nov/2026" as views públicas incorporam co-views; YPP segue por "engaged views". OFICIAL. (Corrige o item "24/08/2026" antigo, que não foi confirmado.)
- Os termos "Viewed vs swiped away" / "Mostrado no feed" NÃO aparecem nessa página; aparecem no Studio e em matérias. Tratar como TERCEIROS.
- **Benchmarks:** NENHUM. O YouTube não diz o que é retenção boa. Qualquer "70% é bom" vem de TERCEIROS/CANAL.

## 2. Gráfico de retenção (answer/9314415 e /12942217, lido 08/12) — OFICIAL
- Linha plana = assistiram aquele trecho inteiro. Descida suave = perdendo interesse. **Pico** = trecho revisto/compartilhado. **Queda** = pulado ou abandonado.
- **"Retenção típica"** = média dos seus últimos 10 vídeos de duração parecida. Use para comparar com o seu próprio padrão, não com os outros.
- **"Intro"** = % que ainda assistia aos 30 s. Em Short de 20 s não se aplica.
- Picos/quedas e momentos-chave só aparecem em vídeo ≥ 60 s e ≥ 100 views → no nosso Short de ~20 s a página NÃO ajuda; ler a curva crua.
- Dados de retenção levam 1–2 dias para processar.
- "Se produz vários formatos, compare vídeos do MESMO tipo; o público se comporta diferente por formato." Comparar Short só com Short.
- A ajuda oficial diz, para vídeo longo: "melhore miniatura e título para refletir o conteúdo" e "edite os primeiros 30 s". **Não há orientação oficial de que o TÍTULO mude o "ficaram para assistir" de um Short.** No feed de Shorts a pessoa decide ao ver o 1º quadro/ouvir a 1ª frase; o título quase não é visto. → A correção da minha afirmação de 07/12: título/capa afetam CLIQUE (aba Shorts/busca/inscritos), não retenção do feed. Para subir "ficaram assistir", mexer em 1º quadro, 1ª frase e áudio de abertura. (Isso é inferência da estrutura do feed — grau PLAUSÍVEL, não testada no canal.)

## 3. Como o YouTube recomenda (answer/16089387 e blog.youtube 15/09/2021, lidos 08/12) — OFICIAL
- Sinais principais: histórico de visualização, de busca, inscrições, curtidas, descurtidas, "Não tenho interesse", "Não recomendar canal", pesquisas de satisfação. Mais de 80 bilhões de sinais.
- "Valued watchtime": só conta tempo de vídeos que o espectador avalia com 4–5 estrelas na pesquisa. Compartilhar/curtir indica mais satisfação (blog 2021). Cliques sozinhos não valem (aprendido em 2011).
- O peso de cada sinal depende da pessoa. Vídeo feito com IA pode ser recomendado igual.
- Shorts: a página só diz "o feed de Shorts é personalizado". Sem lista de sinais específica. NÃO SABEMOS os pesos.
- TechCrunch 25/08/2023 (Todd Sherman, YouTube): o algoritmo "pode achar uma audiência semente… pode ganhar muito tráfego ou diminuir"; o feed de Shorts prioriza diversidade; nem todo deslize conta como view; o limiar de view não é publicado; não existe duração que favoreça. Não dá tamanho da amostra. TERCEIROS-qualificado (fala de funcionário em veículo sério).
- **Paper Covington et al., RecSys 2016 (Google Research)**: recomendação em duas etapas (geração de candidatos + ranking) com redes neurais. O abstract lido não lista sinais; o objetivo (tempo assistido em vez de clique) é o conhecido da literatura mas NÃO foi confirmado no texto lido hoje.

## 4. Comportamento de pular em vídeo curto — PESQUISA (resultados de busca; abstracts, não lidos por inteiro)
- arXiv 2504.03107 (AAAI 2025, Kuaishou/KuaiRand): a maioria dos pulos acontece nos primeiros 5 s; pulo rápido é sinal negativo forte.
- arXiv 2508.12665: pulos rápidos criam concentração enorme em tempos de assistência curtíssimos.
→ Base para dizer "a decisão acontece nos primeiros segundos" em plataforma de feed. Não é dado do YouTube; grau PESQUISA/indireto.

## 5. Protocolo de diagnóstico de um vídeo (usar sempre antes de opinar)
1. Pedir/ler do Studio (aba Shorts do vídeo): **ficaram para assistir %**, % média assistida, views por origem (feed Shorts × busca × inscritos × externo), curva de retenção.
2. Separar: (a) **entrega** (quantas vezes mostrou — origem do tráfego) de (b) **retenção** (ficaram % e curva) de (c) **conversão** (inscritos/views).
3. Comparar com os 10 últimos Shorts do canal (retenção típica) e não com número "bom" de fora.
4. Curva: queda brusca nos 1–2 s = 1º quadro/1ª frase; queda no meio = enchimento; pico no fim = loop funcionando; >100% = rever (normal em loop).
5. Só chamar de causa o que tem grau OFICIAL/PESQUISA/CANAL repetido em ≥ 3 vídeos. Hipótese de 1 vídeo = rotular "hipótese".
6. Resposta ao dono: o que sabemos (grau), o que NÃO sabemos, e o que testar no próximo vídeo (UMA variável).

## 6. Análise de canal
- Números só da API/print (regra 1). Comparar medianas por fase (dados/desempenho.md), nunca a média (um viral distorce).
- Queda de views com tema/estilo parecido pode ser entrega (fase do canal/audiência), não só qualidade — o YouTube não publica pesos; tratar como NÃO SABEMOS e testar.

## 7. Lacunas (o que falta e como fechar)
- % "ficaram para assistir" por vídeo do canal: só com prints do dono (últimos ~25 Shorts).
- Quantos segundos é "além dos segundos iniciais": NÃO SABEMOS.
- Efeito de título/capa em Short: NÃO SABEMOS; testar só se o dono usar o teste de miniatura do Studio.
- Pendente: pesquisa de fontes para edição, animação e pesquisa de tema (próximas rodadas, mesmo formato).

## 8. Guia vazado do MrBeast ("How to Succeed in MrBeast Production", set/2024) — TERCEIROS, não verificado
Fonte lida 08/12: alexanderjarvis.com (texto, parte resumida por IA) e tubefilter.com 17/09/2024. Nenhuma das duas confirma que é autêntico; Tubefilter diz "parece ter escrito". É para vídeo LONGO (média 13 min 37 s), não Short.
- 1º minuto = "o minuto mais importante"; é onde mais gente sai ("go look" no gráfico). "Pare de dizer o que vão ver e comece a mostrar."
- Título e miniatura criam a expectativa; o vídeo precisa entregar o que prometeram, senão saem (exemplo do castelo vermelho × amarelo).
- Mede CTR, duração média e % média assistida; olha o gráfico de retenção segundo a segundo; cena que cai vira lição.
- Muitas trocas rápidas, "sem momentos mortos", re-engajar a cada ~6 min, finais abruptos, nunca anunciar o fim.
- "Se a primeira metade é vista, há alta chance de ir até o fim."
Uso no canal: só o PRINCÍPIO (mostrar em vez de contar; promessa do 1º quadro = entrega; olhar a curva por segundo; sem sinalizar o fim — já é o loop). Números e prazos (1º minuto, 6 min) NÃO se aplicam a Short de 20 s.

## 9. Referência externa @avidamaravilha (09/12/2026) — CANAL-externo, API
250 Shorts (mai–dez/2026), 534 mil inscritos, mediana 646 mil. Duração × mediana: 0–20 s 24 k (n=4) · 21–30 s 73 k · 31–45 s 744 k · 46–60 s 859 k · 61–90 s 827 k. Há ≤ 30 s com 4–10 M. Correlação de UM canal grande, sem controlar tema/idade; NÃO prova que 40 s funcione para nós (715 inscritos). Detalhe: `analises_concorrencia/2026-12-09_ponte_redonda/analise.md`. Teste sugerido (precisa /conselho): 1 vídeo ~35–40 s com a escada completa.
A "IA do YouTube" (resposta colada pelo dono em 09/12) deu benchmarks (70–75%, 15–27 s) sem fonte e contra a página oficial (§1: sem benchmark) e contra estes dados → tratar como TERCEIROS/palpite.
