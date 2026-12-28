# Conhecimento de YouTube Shorts (base do /conselho — 28/11/2026)
Separado por grau de confiança. **OFICIAL** = página de ajuda/blog do YouTube ou fala de funcionário do YouTube
reportada por veículo sério. **TERCEIROS** = blogs de ferramentas (vidIQ, Buffer…), útil mas sem confirmação. Ao usar
algo daqui no conselho, citar o grau. Atualizar quando sair mudança (data + fonte).

## 1. Como o Shorts distribui (o algoritmo)
- **OFICIAL:** o feed de Shorts é diferente do vídeo longo: a pessoa não escolhe clicar, o vídeo aparece e ela decide
  assistir ou passar. O YouTube Studio mostra **"Mostrado no feed"** e **"Quantos escolheram assistir"** (% que viu × % que
  passou). O YouTube NÃO publica limites/pesos para não ser "burlado". (TechCrunch 25/08/2023, entrevista com o time de
  Shorts; ajuda do YouTube Studio.)
- **OFICIAL:** a recomendação tenta normalizar pela duração — um Short de 15 s não perde automaticamente para um de 60 s
  (funcionário do YouTube, TechCrunch 2023).
- **TERCEIROS:** teste em "público semente": se os primeiros espectadores assistem, o vídeo ganha mais tráfego; se
  passam, o tráfego cai. Descrição comum, sem números oficiais. Relatos de que Shorts antigos perdem força = observação de
  analistas, não confirmada.
- **No canal (dado do dono, BÍBLIA §0c):** os 4 vídeos > 20 mil views tinham < 16 s e > 105% de visualização → casa com
  "quantos escolheram assistir" + rever (loop).

### Atualização de 25/12/2026 (estudo pedido pelo dono)
- **OFICIAL:** o feed é personalizado e usa histórico, inscrições, curtidas, "não gostei", "não tenho interesse", "não
  recomendar o canal" e **pesquisas de satisfação** ("entender satisfação, não só tempo assistido"). A página não cita "viu × passou" nem
  compartilhamento como sinal, e diz que vídeo com IA pode ser recomendado igual. (support.google.com/youtube/answer/16089387)
- **NÃO CONFIRMADO:** "70 a 90% têm que escolher assistir" e "poste na hora X". São de blog (Buffer, 04/09/2023, sem fonte nomeada).
  "Quantos escolheram assistir" existe no Studio como medida; o YouTube não disse que é regra de entrega nem deu número.
- **Mudança confirmada de 2026 na entrega de Shorts: uma só**, a de originalidade (01/10, §1b). Não achei mudança em dezembro (busca refeita em 28/12: nada novo).
  (outlierkit.com/resources/youtube-algorithm-updates, atualizada em 03/11, e socialmediatoday.com 01/10)
- **Parceria (YPP) a partir de 01/02/2027:** 8 mil horas em 365 dias ou 20 milhões de views de Shorts em 90 dias. (mesma lista, cita o blog do YouTube)
- **No canal (72 vídeos, 25/12), comparando com vídeos da mesma época:** o que separa forte de fraco é o **% assistido** (105%+ rende
  ~2,7x os de menos de 85%). Gente no tema e pouco 3D ajudam um pouco. **Duração quase não separa** quando se tira o efeito da época,
  o que bate com a fala do YouTube de que a entrega leva a duração em conta. "Passou do começo" (engajadas ÷ views) não separa.
- **No nicho (326 vídeos de 7 canais, `dados/nicho.json`):** gente no título em 49% dos 70 mais fortes e 13% dos 70 mais fracos;
  família 1,8x o normal do canal; bicho 0,7x. O assunto foi lido pelo título, então é indício, não prova.
- **Som (TERCEIROS):** o YouTube toca em torno de −14 LUFS e só abaixa o que passa disso; pico até −1 dBTP. (sweetwater.com,
  en.wikipedia.org/wiki/Audio_normalization) Já é o nosso alvo; a nota de som confere no arquivo pronto.

## 1b. Conteúdo original no Shorts (out/2026) — vale para o nosso formato BRUTO+EDIÇÃO
- **OFICIAL (TeamYouTube, post "Prioritizing original content on Shorts", ~1–2/10/2026):** o sistema de recomendação reduz o
  alcance de vídeo re-enviado de outro criador **sem acrescentar nada seu**; conta como valor acrescentado comentário
  próprio, edição única e história. "Ajustes técnicos pequenos" não contam.
  (https://support.google.com/youtube/thread/470890423 — título conferido na página oficial; o texto citado vem de
  Android Authority 02/10/2026 e Dexerto 05/10/2026, porque a página oficial não abre por aqui.)
- Consequência para nós (leitura nossa, não oficial): clipe cru do TikTok precisa de roteiro, voz, cortes, zoom, seta,
  legenda e, de preferência, mistura de fontes. Edição fraca em cima de clipe de terceiro é o risco.

## 2. Como as views contam
- **OFICIAL:** desde 31/03/2025 a view de Short conta quando ele começa ou repete, sem tempo mínimo; a métrica antiga
  virou **"visualizações engajadas"**. Monetização (YPP) e elegibilidade continuam pelas engajadas. Para comparar com vídeos
  antes de 31/03/2025, usar engajadas. (TechCrunch 26/03/2025; blog.youtube "engaged views explained".)
- **OFICIAL:** desde 24/08/2026 todas as views (Shorts, longos, lives) contam a partir do 1º quadro; **sem mudança na
  recomendação nem no YPP** (blog do YouTube, 2026).
- Consequência prática: view alta com engajada baixa = gente passando rápido → o gancho falhou.

## 3. Duração e música / direitos
- **OFICIAL:** vídeo vertical ou quadrado de até **3 minutos** é Short (canais comuns desde 15/10/2024).
  (support.google.com/youtube/answer/15424877)
- **OFICIAL:** Short de **1 a 3 min com qualquer reivindicação de Content ID ativa é BLOQUEADO no mundo todo**. Short
  < 1 min com claim não é bloqueado por isso. Claim não é strike. (support.google.com/youtube/answer/6013276)
  → Para o canal: alvo 12–18 s já fica longe disso; música de terceiro ("sans.") só pelo app, nunca no arquivo.
- **OFICIAL:** música da Biblioteca de Áudio do YouTube não recebe Content ID; pelas ferramentas de Shorts dá para usar
  até ~90 s de música em Short de 3 min, dependendo da faixa. (answer/13486873)

## 4. Monetização e conteúdo "inautêntico"
- **OFICIAL (15/07/2025):** a regra "conteúdo repetitivo" virou **"conteúdo inautêntico"**: canal com vídeos
  produzidos em massa, narrações com diferenças superficiais, slideshows com a mesma narração pode perder o YPP. Vale para
  o CANAL inteiro. A política de **conteúdo reutilizado** não mudou: remix/clipe de terceiro é aceito se houver
  **originalidade substancial** (narração própria, edição, explicação). (Rene Ritchie/YouTube; Search Engine Journal,
  Social Media Today 07/2025.)
  → Para o canal: roteiro próprio, voz, cortes, 3D próprio e o DNA (humor, comparação pop) são exatamente a
  "originalidade substancial"; NUNCA repetir molde de roteiro em série (matriz 70/20/10 protege isso).

## 5. O que o conselho NÃO sabe (e precisa de dado)
- Métricas do próprio canal no Studio (retenção, "escolheram assistir", origem do tráfego): só com print do dono.
- YouTube Data API sem chave neste ambiente; vidIQ sem crédito até 17/12.

Fontes: TechCrunch (2023/08/25 "YouTube demystifies the Shorts algorithm"; 2025/03/26 "changing how Shorts views are
counted"); blog.youtube "Engaged views explained"; ajuda do YouTube 15424877, 6013276, 13486873; Search Engine Journal e
Social Media Today (07/2025, inauthentic content); vidIQ/Buffer (terceiros).
