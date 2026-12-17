# Formato "vídeo bruto + edição em cima" (dono 16/12) — estrutura do teste
Referência: Short da estátua "Karma" (37 mil views) · análise em `analises_concorrencia/2026-12-16_polaco_sem_polonia_estatua.md`.
Como o dono fazia na fase A (12/10–05/11, mediana 13,6 mil views): achava o bruto (Reddit/TikTok), editava à mão, postava.

## Passo a passo do formato
1. **ACHAR o bruto (radar):** Reddit (r/oddlysatisfying, r/nextfuckinglevel, r/interestingasfuck, r/Damnthatsinteresting…), TikTok, X. Critério: movimento forte no 1º segundo, sujeito claro, 10–25 s, vertical ou que aceite corte vertical.
2. **ENTRAR no canal (pasta "brutos" do Drive):** o dono joga o arquivo/link; `/brutos` puxa e analisa; `viitu.provar <link> --papel bruto` registra a fonte.
3. **ROTEIRO curto em cima do bruto (10–15 s, 30–40 palavras):** a história do que aparece, gancho em 1,5 s, loop no fim. Fato conferido (nada de achismo).
4. **EDIÇÃO (já pronta no pipeline):** o MESMO bruto em várias janelas (cortes a cada 1,5–2 s, zoom/pan), legenda de 1 palavra amarela, seta/círculo vermelho no detalhe, voz Otto, música de jogo antigo, whoosh nas trocas. Sem 3D (é o formato F2).
5. **PRÉVIA → conferir → render → kit → "pode".**

## ONDE pegar o bruto (por risco)
| Fonte | Licença | Risco | Serve hoje? |
|---|---|---|---|
| NASA/NOAA/forças armadas/Commons/Internet Archive | livre | nenhum | sim, mas acervo pequeno |
| Jukin Media (licença paga por clipe, ~US$ 49 — conferir) | comprada | nenhum | só se o dono pagar |
| Reddit/TikTok/X escolhido pelo dono, com crédito do @ e sem o áudio original | de terceiro, sem licença | pode dar reivindicação de direitos ou aviso (strike) | sim — decisão do dono; contraria a regra de 05/12 |
| Pedir permissão ao autor | permissão | baixo | o dono não quer pedir (05/12) |

## Regras do teste (valem só pra este formato)
- `excecao_dono.teste_formatos = "F2-bruto"`; 1 única fonte repetida (R1 liberado para janelas diferentes do mesmo bruto).
- Áudio original desligado (R22), crédito do autor na descrição, `viitu.direitos` sem ❌ (exceto o item "licença de terceiro", que o dono assume).
- Medir: views, retenção e se houve reivindicação de direitos, comparando com a mediana da fase A (13,6 mil) e da fase B (3,3 mil).

## O que a nuvem alcança (testado 16/12)
- **TikTok:** `yt-dlp` lista perfis e BAIXA vídeo por link daqui (testado com um vídeo público da NASA). OK.
- **X (Twitter):** `yt-dlp` por link de post com vídeo — a testar com um link real (o teste com id falso só deu "sem vídeo").
- **Reddit:** BLOQUEADO daqui (403; o yt-dlp pede login). Caminho: o dono manda o link ou salva o vídeo no Drive (pasta "brutos").
- **Internet Archive:** API aberta, funciona (acervo livre: NASA, domínio público).
- **vidIQ (já conectado):** `vidiq_instagram_tiktok_outlier_search` (5 créditos/chamada, acha Reels/TikTok que estouraram, por tema ou por perfil) e `vidiq_x_trending_post_search` (5 créditos, posts de X com vídeo e views). Servem de RADAR, não de licença.
- **Falta:** (1) a decisão do dono sobre o risco de licença; (2) para Reddit, chave de API/login (não vale: o dono acha os brutos pelo celular); (3) opcional: conta Jukin para o caminho 100% legal.

## Radar de 17/12 (vidIQ, 10 créditos: 1 busca TikTok + 1 busca YouTube Shorts) — números do vidIQ, conferir antes de citar
- Os canais que garimpam bruto (Douyin etc.) existem: ex. "China Trends" (293 mil inscritos), "Xiaoying Ying" (112 mil), "Developing World" (9 mil inscritos, 1,7 mi views).
- YouTube (só radar: a nuvem NÃO baixa do YouTube; o bruto vem do arquivo do dono ou do mesmo clipe no TikTok):
  1. Caminhão-guindaste "presença opressiva" · 19 s · ~1 mi em 1 semana · https://youtube.com/shorts/K46u4nUUhgY
  2. Ponte sem pilares com caminhões de 45 t (China) · 1:15 · 3,4 mi · https://youtube.com/shorts/sM6MmUCq1_w
  3. Construção gigante na China · 23 s · 1,7 mi · https://youtube.com/shorts/4ojMVJgg8DA
- TikTok (baixável daqui): Ford GT chega ao posto e para todo mundo (@rootcars, BR, 28 s, 1,5 mi) https://www.tiktok.com/@rootcars/video/7711478834020781364
- A busca do TikTok veio fraca pro nosso nicho (jogos, carros, memes); o YouTube achou mais coisa de "máquina/obra".

## DECISÃO (dono 17/12): sem garimpo manual
O dono NÃO vai procurar, baixar nem mandar bruto pro Drive. "Se não der pra fazer no formato que a gente quer, a gente não faz." Prazo: terminar os vídeos até 31/12.
Caminho automático que sobra: (1) acervo livre achado pela nuvem (NASA/NOAA/Marinha/Archive/Commons) = F2 sem risco, usado nos slots F2 (vd055 corrente de retorno e os F2 de 01–04/01); (2) TikTok de terceiro baixado pelo yt-dlp SÓ se o dono disser "assumo o risco" (ainda não disse); (3) YouTube e Reddit ficam fora (a nuvem não baixa). Sem (2), o formato "bruto viral de terceiro" fica de fora e os slots seguem o plano de formatos já registrado.
