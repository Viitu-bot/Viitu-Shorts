# Conhecimento de YouTube Shorts (base do /conselho — 28/11/2026)
Separado por grau de confiança. **OFICIAL** = página de ajuda/blog do YouTube ou fala de funcionário do YouTube
reportada por veículo sério. **TERCEIROS** = blogs de ferramentas (vidIQ, Buffer…), útil mas sem confirmação. Ao usar
algo daqui no conselho, citar o grau. Atualizar quando sair mudança (data + fonte).

## 1. Como o Shorts distribui (o algoritmo)
- **OFICIAL (TechCrunch 2023):** o feed de Shorts é diferente do vídeo longo: a pessoa não escolhe clicar, o vídeo aparece e ela decide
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

## 2. Como as views contam
- **OFICIAL:** desde 31/03/2025 a view de Short conta quando ele começa ou repete, sem tempo mínimo; a métrica antiga
  virou **"visualizações engajadas"**. Monetização (YPP) e elegibilidade continuam pelas engajadas. Para comparar com vídeos
  antes de 31/03/2025, usar engajadas. (TechCrunch 26/03/2025; blog.youtube "engaged views explained".)
- **OFICIAL (reconferido 08/12, answer/12220281):** views contam quando o vídeo começa a tocar; a página cita mudança "a partir de nov/2026" (co-views nas views públicas); YPP segue por engajadas. A data "24/08/2026" anterior NÃO foi confirmada.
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

## 6. Normas: conteúdo perigoso (06/12) — trava `viitu.normas` (roteiro_lint + pacote)
OFICIAL (support.google.com/youtube/answer/2801964 · /6345162 · /6162278, lido 06/12):
- Proibido o que INCENTIVA atividade perigosa com risco real de ferimento grave (desafios, pegadinhas, acrobacias).
- Exceção educativa/documental/científica (EDSA): o contexto tem de estar NA IMAGEM ou NO ÁUDIO; título/descrição
  sozinhos não bastam; "não tente em casa" sozinho não é contexto (tem de explicar o risco ou o preparo).
- Menor de idade em risco (acrobacia, desafio, pegadinha): proibido, sem exceção educativa.
- Anúncio: acrobacia leve em ambiente PROFISSIONAL e controlado = anúncio pleno; amadora/descontrolada = limitado.
CANAL (hipótese, falta confirmar "Restrições" no Studio): vd024 "Pulou do caminhão a 80 km/h" 26 views em 27 h, 92% do
tempo de inscritos; vd021 "Ele enfiou o dedo na serra ligada" ~0–1 view em 3 h. Profissional em ambiente controlado
passou bem: "7.600 m sem paraquedas" 15,7 mil, "meio milhão de volts" 12,6 mil (API 06/12).
→ Regra prática: título e gancho contam o MECANISMO/SEGURANÇA (o porquê), nunca a façanha imitável; parte do corpo em
risco + verbo de ação = barra.

## 7. Análise de canal/vídeo e retenção
Ver `edicao/conhecimento_analise.md` (definições oficiais, protocolo de diagnóstico, lacunas). Correção 08/12: título não é alavanca comprovada do "ficaram para assistir" em Short.

## 8. Tags, hashtags, categoria e playlists (11/12)
OFICIAL (YouTube Help, lido 11/12: support.google.com/youtube/answer/146402 · /6390658 · /16559650):
- Tags: «tags play a minimal role in your video's discovery»; título, miniatura e descrição pesam mais. Única utilidade
  citada: palavra que as pessoas escrevem errado. Não há menção a Shorts nem a recomendação nas páginas de tags.
- Hashtags (título e/ou descrição): até 3 aparecem acima do título (as mais engajadoras, escolhidas entre as da
  descrição); com mais de 60 hashtags o YouTube ignora TODAS; excesso pode tirar o vídeo da busca/uploads.
- Categoria do vídeo e playlists: as 3 páginas NÃO falam disso (sem base oficial de que ajudem a recomendar).
TERCEIROS (hipótese, não testado): playlist de 3–10 vídeos do mesmo tema segura espectador que busca; "15 hashtags" é
número de blog, NÃO confirmado.
CANAL (API 11/12): 1 de 54 títulos tem «#»; 0 de 54 vídeos têm tags cadastradas.
→ Decisão do dono 11/12: manter categoria como está. Tags/hashtags/playlists = baixo impacto esperado; teste barato, não regra.
