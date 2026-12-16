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
