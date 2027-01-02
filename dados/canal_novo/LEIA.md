# Canal novo — plano (25/12/2026)

> **ENCERRADO em 29/12 (dono: "não gostei desse bichos da vó, não me agrada"; "pode tudo").** O gato sai em 29/12 e a lagartixa em 31/12 porque já estavam prontos; depois disso nada mais é
> produzido nem agendado. Tudo fica guardado, nada foi apagado. Lição: misturar 3 modelos e mudar várias coisas ao mesmo tempo não é modelar. O próximo canal segue `dados/modelagem/LEIA.md`
> (um modelo só, molde inteiro, uma mudança só).

**Estado (26/12):** piloto pronto e aprovado pelo dono (voz, música e animação "perfeitas"), já sem o "fim" no meio: `projetos/bv001_caramelo/biscoito_piloto.mp4`. Kit das contas em `kit_canal.md` + `arte/`. O dono vai montar YouTube, TikTok e Facebook. **Falta:** contas criadas e ligadas ao vidIQ, segundo vídeo (`/bichos`) e o "pode" para postar.
**2º vídeo (27/12):** `projetos/bv002_gato_agua` (o Petisco e a pia). Cenas em `cinema3d/gato_agua.py` + peças em `pecas_agua.py`, sons e música em `plano_gato.py`. **Pronto e entregue ao dono em 27/12** (2min27, som 8,0 liberado, capa "NO POTE? JAMAIS" em `cinema3d/capa_gato.py`, textos em `kit_tres_redes.txt`). Só entra no ar com o "pode". Nada de cruz vermelha na tela (símbolo protegido): veterinário = placa com patinha.

Pedido do dono (25/12): "não quero seguir a mesma formula errada… modelar um outro canal ainda no nicho de curiosidades… pesquisa técnica
e profunda pra entrar em uma massa de gente… a gente pega 3 canais de exemplo depois de definir o nicho… sem ficar fazendo varios teates".
Substitui a sugestão do canal em espanhol (`dados/segundo_canal_2026-12-25.md`). Nada é criado, agendado ou publicado sem o "pode".

- **Página do dono:** `estrategia.html` (gerada por `gera.py` a partir de `molde.html` + `temas.json` + `roteiro_piloto.txt`).
- **Nicho:** bicho de casa/quintal explicado em 3D pela ESCALADA (solução boba → problema → "então você…" → apelido → próximo problema), 2:20–2:50.
- **Nome proposto:** Bichos da Vó (`@bichosdavo`, livre em 25/12). Turma fixa (dono 26/12, `personagens.md`): vó, Biscoito (o caramelo), Juninho (o neto), Petisco (o gato), gambá. Uma casa só.
- **Modelos:** say3D `UC6eaaIeN_X1i39vRQDlMu_g` · Anima HTML `UCxjprVj7SrQI7uHPi9gVKzw` · Desmontando o Mundo `UCoy58MTz5TS66V5VGk0pTew`.
- **Primeiro passo depois do "pode":** piloto fora do ar (tema 1). 3D abaixo do nível dos modelos = não abre o canal.

## Evidências (YouTube Data API, 25/12/2026; "mediana" = vídeo do meio da lista)
| Medida | Resultado |
|---|---|
| Duração (1.578 vídeos, 33 canais do formato) | ≤ 60 s 14–19 mil · 61–110 s 20–27 mil · 111–140 s 80 mil · 141–165 s 250 mil · 166–180 s 339 mil |
| Mesmo canal, longo (> 110 s) × curto | longo ganha em 8 de 8 |
| Anima HTML, virada em 07/12 | 8,8 mil (35) → 2,65 mi (16, até 22/12); bicho 3,04 mi (11) × outros assuntos 311 mil (5) |
| Bernardo Andréia, virada em ~03/12 | 102 mil → 1,11 mi |
| Tema dentro do formato (× o normal do canal) | conflito de família 2,02 · bicho 1,98 · quintal 1,87 · obra/como funciona 0,90 · "você inventou" 0,84 |
| Mesmo tema, execução diferente | coelho 9,1 mi (say3D) × 0,7 mi (japensou) · poleiro 3,7 × 0,5 mi |
| Título nos longos de bicho (116) | cena 1,2 mi (n=4) · "por que" 762 mil (6) · "não é" 553 mil (24) · "como" 472 mil (22) · "NUNCA" 178 mil (33) |
| 23 canais com 5+ longos | 100 mil até o 5º vídeo: 18 · 1 mi até o 10º: 15 · mediana ≥ 100 mil: 13 · < 30 mil: 6 |
| Semana de publicação, % ≥ 100 mil | 39% (20/10) · 22–33% (nov) · 30–37% (início de dez) · 42% (15/12); canais ativos 11 → 30 |

Limites: canais achados por busca (quem fracassou aparece menos); amostras pequenas por bicho e por título; assunto lido pelo título.

## Oficial do YouTube (lido em 25/12)
- Vídeo fraco não pune o canal; formato novo não confunde o sistema; pesa o MESMO espectador parar de assistir: support.google.com/youtube/answer/16559651
- Bicho/animação não vira "para crianças" sozinho: answer/9528076 · efeitos de marcar infantil: answer/9527654
- Short > 1 min com reclamação de Content ID é bloqueado → só música nossa: answer/15424877

## Capacidade (medido)
- Render: 0,39 s por quadro em 1080×1920 (cena simples) → ~30 min para 150 s. Voz: ~2.300–2.500 letras por vídeo; plano da ElevenLabs 30.671/mês.
- Viitu 1/dia + canal novo 2/semana ≈ 30 mil (no limite). Viitu 2/dia + 2/semana ≈ 39 mil (não cabe; plano seguinte US$ 22/mês, 121 mil).

## Decisão com número (cada vídeo julgado depois de 7 dias)
- Vídeo 5 sem nenhum ≥ 100 mil → parar e refazer os 5 primeiros segundos; não mudar de assunto.
- Vídeo 10: mediana ≥ 100 mil → 3/semana · 30–100 mil → 2/semana, mexer só no começo/título · < 30 mil sem estouro → pausar.

## Fatos do roteiro-piloto (páginas abertas e lidas em 25/12)
| Degrau | Situação | Fonte |
|---|---|---|
| Casinha quente, sombra, ar passando | ✅ "more openings… helps heat escape"; sem abertura "can trap hot air and become even warmer than the temperature outside"; madeira mais fresca que plástico/metal | lovet.com/blog/dog-house-heat-safety · vetmed.tamu.edu/news/pet-talk/building-the-ideal-dog-house |
| "vão embaixo do telhado" | ajustar: a fonte fala em abrir respiros/janelinhas, não em vão no telhado | idem |
| Piso levantado do chão | ✅ | tamu (acima) · winnipeghumanesociety.ca |
| Tamanho: entra, dá uma volta e deita | ✅ "just enough room for your dog to make a complete turn" | tamu · ottawahumane.ca |
| Porta no canto, cama seca | ✅ | winnipeghumanesociety.ca · princegeorgescountymd.gov |
| "pano segura a água: ele ia dormir no molhado" | ✅ "Blankets, towels and cloth pet beds attract and retain moisture" (guia de gatos de rua; vale para o pano, não falar "cachorro" na descrição) | humanepro.org/magazine/articles/fact-sheet-straw-outdoor-paws |
| Dorme pior longe do dono | ✅ com cuidado: "considerably less time in deep sleep… when their owner was absent" (9 cães, em laboratório) → dizer "um estudo pequeno viu", não "a ciência provou" | pmc.ncbi.nlm.nih.gov/articles/PMC12608857 |
| Pano preferido dele dentro, petisco, nunca empurrar | ✅ (texto é de caixa de transporte, mesmo princípio) "put your dog's favorite blanket inside… Never force a dog into the crate" | bestfriends.org/node/547009 |
| Quer ficar com a família (no lugar de "bicho de grupo") | ✅ "Dogs are social animals… need to have the company of their family members"; "sleeps indoors at night" | spca.org/?p=1206 |

## Como cada rede é postada (27/12/2026)
- **Facebook:** ligado ao vidIQ; o Claude sobe o vídeo, mostra o texto e posta com o "pode". A página aparece como "bixos da vó" (o dono arruma o nome; não dá para mudar daqui).
- **YouTube:** o plano atual do vidIQ não aceita um segundo canal. NÃO desligar o Viitu Shorts para abrir vaga. O dono posta pelo aplicativo com o arquivo original e os textos do kit.
- **TikTok:** o link de ligação do vidIQ dá erro `client_key` (3 tentativas em 26 e 27/12): defeito do lado do vidIQ. O dono posta pelo celular, com "conteúdo gerado por IA" ligado.
- **Sem CapCut e sem 2K:** o vídeo é desenhado em 1080 × 1920; aumentar depois não cria detalhe e passa por mais uma compressão. Postar o arquivo original.

### Ordem de estreia (o dono lembrou em 27/12: o do Biscoito vem primeiro)
1. `bv001_caramelo` (apresenta a vó, o Juninho e o Biscoito): **no ar em 27/12**. YouTube CNYWrAe8ixA às 13h22 (o dono ia programar e postou na hora; ficou) · Facebook reel 1798969591170829 · TikTok: à mão, falta confirmar. Medir em 03/01.
2. `bv002_gato_agua` (estreia do Petisco): terça 29/12 às 11h. Facebook já agendado; YouTube programado pelo dono (disse "programei" em 27/12); TikTok à mão.
3. `bv003_lagartixa` (estreia da Jurema): pronto em 27/12 (136 s, som 10/10). Dono mandou programar em 27/12 à noite: quinta 31/12 às 11h. Rascunho do Facebook no vidIQ: postId 8cac262c-2a92-4778-af2f-742e15914774 agendado para 31/12 11h. YouTube e TikTok à mão. A mão dela tinha buracos entre os dedos; consertado em `cinema3d/pecas_lagartixa.py` (`dedos`), refeito em 38 cenas. Lição: olhar mão e pé em tamanho cheio ANTES de desenhar tudo.
4. `bv004_coelho` (o coelho que rói tudo): pronto e entregue em 28/12 (120,7 s, som 10/10). Espera o "pode" para sábado 02/01 às 11h.
5. `bv005_galinha` (a galinha que come ovo): segunda 04/01. Desenhando na noite de 28/12.
6. `bv006_peixe` (o aquário limpo demais): quarta 06/01. Cenas conferidas, na fila do desenho.
7. `bv007_beija_flor` (o beija-flor que amanheceu duro): sexta 08/01. Cenas conferidas, na fila do desenho.
8. `bv008_gato_relatorio` (o caderninho do Petisco): domingo 10/01. Cenas em conferência.
9. `bv009_hamster` (o hamster que fugiu de novo, estreia do Farofa): terça 12/01. Cenas em conferência.

## Estreia: primeiras 9 horas (dono 27/12 à noite, medido 28/12 01:11 UTC)
- Biscoito: YouTube 0 a 1 view (API), TikTok e Facebook "190 e poucas" (dono). Público, processado, abre como Short: nada bloqueado que a API mostre.
- **Falha oficial do YouTube** com Shorts em 0 views, reconhecida em 21/12/2026 e marcada como corrigida, com relatos até 25/12: https://support.google.com/youtube/thread/482113939 . Não dá para saber se é o nosso caso ou só canal novo.
- **Idioma errado:** título e áudio estão como pt-PT; os canais modelo usam pt ou pt-BR. O dono troca no Studio (o vidIQ não troca idioma). No Viitu vários de dezembro estão com áudio en-US (o de 121 mil também estava, então não é prova de estrago).
- **Título fora do padrão do nicho (erro nosso):** 42 dos 48 vídeos de say3D, O Bicho Tem Razão e Pet Wise Brasil começam com "NUNCA". Os nossos três não. O dono trocou o do Biscoito em 27/12 à noite; kits do gato e da lagartixa já com o novo: "NUNCA deixe a casinha do seu CACHORRO no sol 🐶" · "NUNCA brigue com o GATO que bebe água na pia 🐱" · "NUNCA mate a LAGARTIXA da sua parede 🦎". É aposta: vídeos com NUNCA também ficam em 5 mil.
- Não apagar nem repostar. Decidir na terça 29/12 à noite, com o gato no ar: se os dois ficarem em ~0, o problema é do canal, não do vídeo.
- Comparação: no Viitu, o 3º e o 4º vídeo têm 115 e 65 views e o 5º tem 24.897.
- **O gato pegou tração (dono 30/12, lido na API 30/12 09:38 UTC):** `lGtjZRfDM0g` 2.277 views, 51 curtidas, 0 comentários em 19,6 h (canal com 6 inscritos); o Biscoito `CNYWrAe8ixA` segue com 8 views em 65 h. O canal NÃO está travado. Um vídeo só não prova: comparar com a lagartixa (31/12) antes de falar em parar ou continuar. Retenção só pelo print do Studio.
- Página do Facebook fica "bixos da vó" (com X): o Facebook recusou a troca e o dono decidiu deixar (27/12).
- Ritmo combinado (27/12): dia sim, dia não, 11h. Próximo depois da lagartixa: sábado 02/01. Voz ElevenLabs: sobram 16,6 mil letras até 14/01 (≈ 7 vídeos deste canal, dividindo com o Viitu).

**A máquina dorme sozinha (29/12):** na noite de 28 para 29/12 o desenho parou às 22h25 (Brasília) e só voltou às 8h10, porque a tarefa que vigiava o desenho chegou ao limite de 2 h e a sessão ficou sem nada em andamento. Enquanto houver desenho rodando, tem que haver um vigia aberto, e um novo é criado assim que o anterior termina. `cinema3d/desenhar.sh` pula o que já existe, então religar não perde nada.
- **O gato parou perto de 2,3 mil (API, 30/12 12:43 UTC, 22,7 h no ar):** 2.301 views, 52 curtidas (2,3%), 0 comentários; só +24 views em 3 h. O canal segue com 6 inscritos. Leitura: o canal NÃO está travado e a 1ª leva do YouTube foi boa para um canal vazio, mas a 2ª leva não veio. Um vídeo não decide: comparar com a lagartixa (31/12 11h) e pedir o print de "continuaram assistindo" e duração média.

## DECISÃO DO DONO (02/01/2027): o canal muda de NOME e passa a seguir UM modelo só, o Say3D
"O Bichos da Avó eu vou mudar o nome… quero deixar igual [Say3D]. Igual não, a gente vai modelar a estética dele e o jeito de contar a história… em vez de modelar 3 canais, a gente modela um, igual a gente está fazendo com o Fulano."
- Modelar = estética, jeito de contar, tipo de tema. Nunca copiar personagem, história ou texto.
- Não abrir nada antes de: (1) Viitu programado até 15/01 e (2) uma reserva de vídeos prontos do Fulano. Foi a ordem que o dono pediu.
- O nome novo é ele quem escolhe (mostrar opções com a arte, como no Fulano).
