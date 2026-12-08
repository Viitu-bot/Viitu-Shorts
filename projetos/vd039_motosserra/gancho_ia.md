# Gancho com IA — vd039 (pedido do dono, 08/12)

**Ideia do dono:** abrir com um lenhador serrando uma árvore GIGANTE, de calça de proteção; a seta aponta para a calça. O gancho visual é a árvore desproporcional.
**Por que IA:** não existe clipe livre assim. (Clipes livres achados: lenhador de calça comum, sem proteção; só fotos da calça verdadeira no Commons.)

## Situação em 08/12 (medida hoje, não suposta)
- vidIQ: **0 crédito**; renova em **17/12 21:23 UTC** (150 créditos/mês). Dia 17 à noite ainda dá tempo: o vd039 vai ao ar em 18/12 06:00.
- Gemini (chave grátis do ambiente): vídeo (gemini-omni-*) e imagem (gemini-*-image) devolvem **erro 429, cota 0** no plano grátis. Só funciona se o dono ativar cobrança no AI Studio.
- Preços do vidIQ para 4 s: MiniMax H3 = 24 créditos · Veo 3.1 Lite = 40 · Wan 3 = 40 · Gemini Omni Flash = 80 · Veo 3.1 Fast = 120 · Veo 3.1 = 320.

## Pedido (prompt) para gerar
Vertical 9:16, realista, 5–6 s, câmera baixa. Um lenhador minúsculo, de calça de proteção LARANJA vivo, capacete laranja com abafador e luvas, corta a base de uma sequoia ABSURDAMENTE gigante; o tronco tem centenas de metros de largura, sobe até sumir nas nuvens e o homem parece uma formiga. Serragem voando, luz de floresta com neblina, câmera na mão inclinando devagar para cima pelo tronco. Fotorrealista, sem texto, sem logo.
Enquadramento: o lenhador e a calça no terço de baixo (a seta cai na calça); o tronco enorme ocupa o resto.

## Como entra no vídeo (quando o clipe chegar)
1. Baixar o clipe para `clipes/ia_gancho.mp4` e registrar em `creditos.txt`: «Gancho gerado por IA (vidIQ/<modelo>)».
2. Cena 1 do `cenas.json` = `ia_gancho.mp4`, `em: "Essa"`, com `seta` na calça. Cena 1 deve cobrir "Essa calça faz a motosserra parar na hora" (~2,8 s); a foto do Hustvedt sai (a calça já aparece no clipe).
3. Cena de loop (última) = mesmo quadro da cena 1 (R-loop/L1).
4. Som: ambiência + motosserra pelo ouvido (earshot), como nas outras cenas; o áudio do clipe fica desligado.
5. No upload: marcar **“Uso de IA”** (YouTube exige para cena realista que não aconteceu — support.google.com/youtube/answer/14328491, lido 08/12). Na descrição: «Gancho gerado por IA».

## Não sabemos (sem base)
- Se o selo de IA muda views/retenção neste canal: NÃO SABEMOS — testar no vd039 e comparar.
- Se a árvore gigante realista segura mais que o clipe real: hipótese do dono; medir no Studio.

## Decisão do dono (08/12): opção A
Esperar os créditos do vidIQ (17/12 21:23 UTC) e gerar a árvore gigante. A IA só dá o clipe; texto/voz continuam do Claude (Otto), no estilo "Especialista de Boteco" (recomendação do conselho). Lembrete agendado para 17/12 22:00 UTC.
Junto: resolver a cena 8 (o `viitu.diretor` acusa que a calça de proteção não aparece) antes do re-render.
Plano B se os créditos falharem: publicar a v2 atual (já entregue) e marcar o vd039 como "sem gancho de IA".
