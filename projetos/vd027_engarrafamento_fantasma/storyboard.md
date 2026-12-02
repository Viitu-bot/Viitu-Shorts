# vd027 — Storyboard v1 (molde Stuka + corrente de SENSAÇÕES + ENQUADRAMENTO + 3D COM VIDA) · voz de 20,3 s · mostrar ao dono ANTES de buscar/baixar
Pedido do dono 02/12: animação muito bem trabalhada (ângulos, o carro dando o "pulinho" ao frear e parando, ambientação), música combinando, mixagem certa,
clipes numa ordem pensada para retenção, com os efeitos psicológicos. Gancho em afirmação; a pergunta buscada ("engarrafamento fantasma") vai no TÍTULO.

| # | Tempo | Voz | Imagem (ação no ápice) | SENSAÇÃO | ENQUADRAMENTO (centro do 9:16) | Fonte | Som |
|---|---|---|---|---|---|---|---|
| 1 | 0,0–2,1 | Esse engarrafamento não tem culpado nenhum. | VISTA DE DRONE da rodovia ao pôr do sol: fila enorme de luzes de freio, câmera avançando sobre ela, nenhum acidente à vista | estranheza | ação: a fila de luzes vermelhas no centro | real (drone) | DING + ambiência de rodovia |
| 2 | 2,2–3,9 | Não teve batida, nem obra, | CLOSE no rosto do motorista parado no volante, olhando pra frente sem entender (o espectador se vê) | identificação | rosto/olhos do motorista | real | motor em marcha lenta |
| 3 | 3,9–5,9 | e mesmo assim a pista toda parou. | 3D: câmera ALTA em perspectiva, pista livre à frente e fila de carros parando um a um, sem obstáculo | incômodo | ação: a fila parando, pista vazia à frente | 3D (rodovia) | whoosh + freio suave |
| 4 | 5,9–7,4 | Um motorista freou de leve. | 3D: CÂMERA BAIXA colada na lanterna de um carro; a luz de freio acende e o carro dá o PULINHO (traseira sobe, frente mergulha, quica 2x e assenta) | "ué, só isso?" | close da lanterna/traseira, ação do pulinho | 3D | tlec seco + borracha leve |
| 5 | 7,5–8,9 | O de trás freou mais, | 3D: LATERAL em travelling; o carro de trás freia MAIS forte: mergulho maior, quique maior, luz mais viva | tensão | ação: o 2º carro mergulhando mais fundo | 3D | pneu leve + tick |
| 6 | 8,9–10,4 | e lá atrás parou tudo. | REAL: luzes de freio acendendo em cascata na fila (ou drone da fila parada) | impacto | ação: onda de luzes vermelhas | real | pausa de música + hit curto |
| 7 | 10,5–11,6 | Mas o primeiro já foi, | 3D (degrau colado, ≤ 0,5 s): o 1º carro ACELERA e sai livre; no retrovisor o PERSONAGEM DO CANAL (motorista) dá de ombros: "quem, eu?" | surpresa + humor | reação: rosto do personagem no retrovisor | 3D (personagem) | riser curto → whoosh |
| 8 | 11,6–13,3 | e a freada segue pra trás. | 3D: câmera VOA PARA TRÁS ao longo da fila, junto com a onda vermelha que anda contra o fluxo (travelling reverso, carros pulando em sequência) | espanto | ação: a onda de freadas passando por cada carro | 3D | whoosh grave + ticks em cadeia |
| 9 | 13,4–15,2 | Num teste, um carro dirigindo suave | REAL: o experimento japonês (22 carros em pista circular, vista de cima) — se não achar, 3D do anel | credibilidade ("não é teoria") | ação: carros no anel, onda se formando | real (ou 3D) | ambiência leve |
| 10 | 15,2–16,5 | amorteceu a onda. | 3D: o ANEL de cima, câmera em órbita; um carro VERDE com o personagem dando joinha anda suave e a onda vermelha se desmancha | "ah, faz sentido" + alívio | ação: onda vermelha sumindo ao redor do carro verde | 3D (personagem) | acorde suave + whoosh |
| 11 | 16,5–18,7 | Quem dirige suave destrava o trânsito. | REAL: drone numa rodovia FLUINDO ao pôr do sol, carros deslizando (botão SE INSCREVE entra aqui, a 85%) | relaxamento + espanto | POV/ação: estrada livre e dourada no centro | real | ambiência aberta + vento |
| 12 | 18,7–20,3 | Quem se inscreve lembra que | volta à fila de luzes de freio da cena 1 (loop) | curiosidade (loop) | = cena 1 | = cena 1 | sem whoosh na emenda |

**Cadeia de sensações (nunca a mesma em duas seguidas):** estranheza → identificação → incômodo → "ué, só isso?" → tensão → impacto → surpresa+humor → espanto → credibilidade → alívio → relaxamento+espanto → curiosidade.
**Degrau colado (§0d):** "tudo." termina em 10,4 s e o "Mas" começa em 10,5 s; o segundo seguinte (cena 7) tem a reação do personagem.
**Retenção:** 12 cenas em 20,3 s (1,7 s cada); real × 3D intercalados (molde Stuka); perto/longe alternados (drone → rosto → alto → lanterna → lateral → cascata → retrovisor → voo → anel → órbita → drone); último quadro = primeiro (loop).

## 3D COM VIDA e AMBIENTAÇÃO (manual_3d §3, §4b)
- **Lugar real:** rodovia ao pôr do sol: asfalto com faixas pintadas, guard-rail, postes, árvores/morro ao fundo, céu HDRI (luz quente). ≤ 6 elementos, os de fundo em neblina.
- **Modelo real de carro** (R19, Sketchfab CC BY, leve, em 3 cores: vermelho, cinza, branco; o VERDE é o do personagem) + `pers_chibi` com roupa de motorista. Sem cápsulas/caixas.
- **O PULINHO (peso real, sem squash):** ao frear, a frente mergulha (rotação em x), a traseira sobe e quica amortecida `A·e^(−4t)·sin(12t)`; cada carro de trás reage com ATRASO (tempo de reação ~0,5 s) e MAIS forte → a onda fica visível; luz de freio acende no quadro da freada.
- **7 ângulos diferentes:** drone alto · lanterna rente ao chão · lateral em travelling · retrovisor (personagem) · voo reverso junto da onda · órbita do anel · crane que sobe. Câmera sempre com movimento, 1º quadro já em movimento, ápice na palavra.
- **Cor guia o olho:** vermelho = freada/onda · verde = suave/solução · resto neutro. Acabamento de cinema (vinheta, grão, névoa) como no vd026.
- Teste em SEQUÊNCIA (`remotion render --frames`) de cada fase antes do bloco inteiro (lição do vd026).

## Música e mixagem
- Trilha: `jogo_antigo/misterio/masmorra_kevin_macleod.mp3` (108 bpm, constante como carro rodando; gatilho do gancho = paradoxo/lacuna; CC BY → crédito na descrição). Não repete a polka do vd026. O ouvido do dono é o juiz: se não gostar, troco por `pesadelo_spiderdave`.
- 3 camadas de som: ambiência de rodovia (`rua_cidade`) + foley (motor em marcha lenta, freio/borracha leve, ticks) + whoosh em TODA troca (alternando suave/rápido/grave) e riser antes do "Mas". Proibido buzina/meme. Máx. 1 efeito de ação a cada 3 s.
- Mixagem automática: voz na frente, música −16, efeitos −10 a −5, ducking; conferida no ouvido (earshot) e medida; **`som_original: false` em TODA cena (trava R22)**.

## Regra de busca (só depois do ok)
1) Real: drone de fila de luzes de freio ao pôr do sol (cenas 1/12) · rosto de motorista no trânsito (2) · luzes de freio em cascata (6) · experimento do anel japonês em TikTok/X (9) · drone de rodovia fluindo (11). Pixabay/Pexels são só ambientação; clipe de terceiro com crédito do @.
2) 3D: modelo de carro + rodovia (Sketchfab CC BY/Poly Haven CC0).
3) Cada recorte conferido em 4 quadros NO ARQUIVO ORIGINAL e escrito por cena (sensação ✔/✘ · centro rosto/ação/corpo · nota); sem rosto/ação no centro = reprovado.
