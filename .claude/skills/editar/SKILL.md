---
name: editar
description: Edita o Short do Viitu do roteiro aprovado até o mp4 final (voz, cenas, animação, sound design, Remotion) e passa por TODAS as verificações antes de entregar ao dono. Use quando o usuário digitar /editar, pedir para gerar/renderizar/refazer o vídeo.
---

> **RÉGUA E SOM (25/12):** do vd063 em diante a montagem barra sem a ficha respondida (R24) e sem `som_v2`, `visual_v2` e `"estetica": "exagero_limpo"` (R25). Cena em 3D: escolher os sons em `sfx_3d` ("fase:evento"); cena real em `sfx_manter` ("nome@1,7" = só nas cenas 1 e 7). A entrega roda a NOTA DE SOM no
> arquivo pronto (`python3 -m viitu.nota_som <p>`). O que o dono disser do som vai para a ficha: `python3 -m viitu.regua ouvido <p> <aprovou|reclamou> "…"`.

# /editar: do roteiro aprovado ao mp4 conferido

> **ENQUADRAMENTO (dono 02/01/2027, #58, trava R27):** depois da prévia, `python3 -m viitu.enquadramento <p>`, olhar TODAS as folhas (começo, meio e fim de cada cena com a tela do YouTube por cima), responder as 5 perguntas do arquivo, arrumar o que falhar e gravar o veredito (`--gravar v.json`). Sem isso o render não começa.

**AUTOMÁTICO (28/11):** depois do cenas.json pronto, `python3 -m viitu.pipeline previa <p>` roda triagem → montagem → decupagem+ouvido → editor → partes → som final → faixa preta e PARA no 1º ❌. O Claude olha as pranchas que ele lista; aprovado → `python3 -m viitu.pipeline final <p> "TÍTULO DA CAPA" [--cena N --t T]` (render → entrega → capa → cópia). Os passos abaixo explicam cada etapa.

**Dono 28/11 (vd022):** toda cena real com `"alvo": [x, y]` MEDIDO no quadro (onde o olho deve estar: mão, maçaneta, rosto) e `"zoom": [a, b]` com b−a ≥ 0,12 (câmera que anda até o alvo, como os keyframes do dono) — trava R16. Todo vídeo tem bloco 3D do mecanismo (`/animacao`) — trava R17.

**Dono 27/11 (vd021):** som com IMERSÃO em 3 camadas em todo vídeo — ambiência `"foley": "<arquivo de biblioteca_sfx/05_ambiencia>"` em ≥ 70% das cenas · foley do que aparece (motor, batida, freio…) em TODA cena real com ação · whoosh de `02_transicoes_sutis` em toda troca (ver biblioteca_sfx/LEIA.md "Imersão"). Música da biblioteca de jogo antigo. Clipe com quadro repetido (R15 TRAVADO) não entra. Terminar a resposta com o próximo comando (`/publicar`).

> **Regras do dono:** `edicao/BIBLIA.md` (manda em tudo; não alterar sem autorização) · planta técnica: `edicao/formato.md`.
> **Formato:** `"formato": "<chave>"` no cenas.json (trava RF). Elementos por acontecimento (formatos.md §2): `"marca_erro": "x"|"certo"` (+ `"marca_em"`), `"contador": {"ate": N, "sufixo": " mil", "em": "palavra"}`, `"cta": {"em": "se inscreve"}`, `impacto_em`, `destaques`, seta/círculo.

Valores fixos (volumes, ritmo, cor): `edicao/especificacao.json` — nunca número solto no código.
Quando usar cada efeito: `edicao/logica_editor.md`. Técnicas: `edicao/manual_edicao.md`. Sons: `edicao/biblioteca_sons.md`.

## REGRA DO DONO 26/11 — render é o ÚLTIMO passo
Voz só com o roteiro final aprovado. Antes do `npm run render`: montagem sem ❌ (inclui R12 cor e R13 tarja nos clipes),
decupagem + ouvido, partes conferidas, mixagem sem voz coberta, e a PRÉVIA COMPLETA com o som final
(`python3 -m viitu.som_final <p> --previa` → `saida/previa.mp4`: o Claude confere roteiro falado, efeitos, transições e
música nela, com o SOM MEDIDO aprovado) — só então `npm run render`. A entrega pós-render só CONFIRMA; se ela achar algo que a
montagem podia ter achado, a trava da montagem está faltando — criar a trava.

## 0. Antes de montar
`edicao/reclamacoes.md` + `python3 -m viitu.montagem <p>` (o editor também roda e PARA se houver ❌; `--forcar` só com
aval do dono). Não renderizar planta reprovada.

## 1. Montagem
1. Voz: `python3 -m viitu.voz <p>` (Otto, eleven_v4; lê o "TEXTO FINAL PARA A VOZ" do roteiro.md) →
   `voz.mp3` + `palavras.json`. Antes de refazer, guarde a anterior (`voz_vNN.mp3`).
2. Triagem dos clipes novos: `python3 -m viitu.triagem <p>`.
3. `cenas.json`: `"em"` (trecho onde a cena começa), `"clipe"`, `"inicio"`; animação 3D com
   `"animacao": {...}, "manter": true, "revisao": "manual"`; `"musica"` pelo clima; `"impacto_em"` (virada);
   `"destaques"`; `"creditos_descricao"`; `"permissoes"`.
4. **DECUPAGEM (cérebro de editor, obrigatória):** `python3 -m viitu.decupagem <p>` → `saida/decupagem.jpg`. O Claude
   ABRE a folha e confere linha por linha ANTES do render: a imagem mostra o que a frase diz? a tomada é a certa? o som
   listado é do contexto (nada de galo, inseto, golfe)? alguma cena repetida/fraca? a AÇÃO que a frase descreve aparece
   inteira (começo→fim, nada pulado entre duas cenas)? cada som tem `"no_clipe"` = o segundo do clipe em que a ação
   acontece (prancha fina de 0,1 s), e não a palavra? Errou → corrige o cenas.json e
   gera de novo. A entrega reprova se a decupagem não existir ou for mais velha que o cenas.json.
   A decupagem ESCUTA cada efeito (`viitu.ouvir`, earshot): som que não soa como o pedido barra. Para trocar: gerar 2–4
   candidatos (`foley._gerar_elevenlabs` / Sonniss) e escolher com `earshot rank "<o que deve soar>" <arquivos>`;
   marcar `"desc"` no efeito com a descrição do que ele deve soar. Instalação (1x por sessão):
   `uv tool install "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot" && earshot doctor --fetch`.
5. **PARTE POR PARTE (dono, 20/11):** `python3 -m viitu.editar <p> --remotion` → `python3 -m viitu.partes <p> GANCHO`
   (~20 s, baixa resolução, com voz e efeitos) → o Claude ABRE `saida/partes/1_GANCHO.jpg` (0,2 em 0,2 s, palavra
   falada, corte em vermelho, SOM no instante) e confere: imagem = palavra? ação inteira? som na ação? nada repetido?
   Errou → corrige o cenas.json → `editar` → `partes <p> GANCHO` de novo. Só passa para INÍCIO, MEIO, FINAL, CTA e LOOP
   com a anterior certa. Tomada curta que a triagem não lista e foi olhada quadro a quadro: `"trecho_conferido": "<motivo>"`.
   A entrega reprova se alguma parte faltar ou for mais velha que o cenas.json.
   **Números na tela (dono 24/11):** SÓ quando o roteiro tem um número que impressiona (medida, tempo, ano, quantidade);
   sem número no roteiro, sem número na tela (nada de cota fixa) — `"contador": {"ate": N, "sufixo": " m", "em":
   "<palavra do número>", "ate_palavra": "<unidade>"}` (ano: `"de": 1950`). Com o número na tela a legenda some sozinha.
   **Seta/círculo:** `"seta": [x, y, r]` = centro e RAIO do alvo na tela 1080x1920, MEDIDO no quadro (nunca no chute);
   na prancha a mira verde tem que cair em cima do objeto e a ponta da seta encostar nela (reclamação 22).
6. Render completo: `cd remotion && npm run render` →
   `cp out/short_remotion.mp4 out/<p>.mp4`. Antes do render completo, confira quadros soltos de animações novas
   (`npx remotion still src/index.ts Short <arq>.png --frame=N --scale=0.3`).

## 2. Identidade e efeitos (o editor já faz; não reinventar)
| Momento | Visual | Som |
|---|---|---|
| Frame 0 | a ação já acontecendo + seta vermelha (sem clarão desde 29/12) | ding próprio |
| Corte | corte SECO | kit `whoosh_corte` (alterna 3) |
| Virada (`impacto_em`) | zoom blur + RGB + flash + tremida | riser → vácuo → boom |
| Palavra-chave (`destaques`) | punch 4,5% + legenda branca maior | — |
| Detalhe | círculo vermelho que se desenha e segue o objeto | pop |
- **Legenda:** 1 palavra, Anton, BRANCA quicando com contorno preto (dono 25/12); longe do sujeito (y 1180 ou 420), nunca abaixo de 1400.
- **Som:** ambiência da biblioteca própria (`biblioteca_sfx/05_ambiencia`, entra primeiro) e, se faltar, foley em 2 camadas (Sonniss: ambiência + ASMR de perto; conferir nomes novos em
  `assets/sonniss/escolhas.json`); áudio original de terceiro desligado; corte J/L e pan automáticos.
- **Som de função** (buzzer, acerto, ding, moeda) só com gráfico correspondente na tela e na pausa. Na dúvida, não.
- Sem CTA explícito por padrão (os canais usam o loop); sem sons de meme.

## 2b. Regras de montagem (cobradas pelo dono)
- **Loop (dono 13/12, #41):** o loop é da FALA (a última frase emenda no gancho); a imagem do fim NÃO repete o quadro do começo (dono 13/12, #41: "demora demais na mesma imagem") — mostra outro momento/ângulo que puxa o gancho. Trava R6 barra o quadro idêntico.
- **No máximo 2 cenas por arquivo de clipe, curto ou longo** (trava R1). Faltou imagem? Buscar outra fonte (/clipes 0b).
- **Clipe reaproveitado** (mesmo clipe em 2 cenas): na 2ª vez `"reverso": true` (toca ao contrário = continuação).
- **Cena longa que o editor divide** (> 2 s) com movimento cíclico (hélice, roda, água): `"bumerangue": true` — a 2ª
  parte começa no último quadro da 1ª e toca ao contrário (sem o pulo de "copiar e colar"). Não usar com gente andando.
- **Seta do gancho:** conferir no quadro 10 se ela aponta para o sujeito. Se o detector errar (pegou outro objeto,
  fora do quadro), use posição fixa `"seta": [x, y, r]` (pixels da tela 1080x1920).
- **Apontar detalhe em foto/cena sem rastreio:** `"seta": [x, y, r]` funciona em QUALQUER cena; `"marca"` fixa não
  aparece no Remotion e o `marca_auto` pode errar o objeto (vd007 pegou o corpo em vez da base) — conferir no quadro.
- **Palavra de ação = ação acontecendo nela:** "decolagem" → rodas saindo do chão NESSE instante; "pouso" → avião
  tocando a pista. Calcule o `inicio` para o momento da ação cair na palavra.
- Cena que não existe em vídeo mas tem cenário real (ex.: pássaros vistos da janela): clipe real + 3D sobreposto
  com fundo transparente (modelo `remotion/src/animacoes/PassarosJanela3D.tsx`).

## 2b-som. Sound design é PLANTA, não enfeite (trava R8, dono 18/11)
- Todo bloco 3D: `"animacao": {..., "sfx": [{"busca": "wind gust whoosh"}, {"evento": "<cada evento>", "busca": ...}]}`.
- Cada cena real: `"sfx_cena": [{"em": "<palavra>", "busca": "<o som do que aparece, em inglês>", "db": -8, "dur": 1.5}]`
  (o editor acha na Sonniss pelo CLAP). Gancho obrigatório; ≥ 60% das cenas reais.
- Sem isso o `viitu.montagem` reprova e o editor não monta.

## 2c. Sound design à prova de voz (desde 18/11 — dono: "efeito por cima da voz não pode acontecer")
- `viitu/mixagem.py` roda sozinho no fim do `editar --remotion`: simula a mixagem inteira, aplica SIDECHAIN em TODAS
  as camadas não-voz (`plano.duck`; música/foley/ambiente recebem o duck GRAVADO no arquivo `*_d.m4a`, sons curtos
  multiplicam por `D(plano, f)` no Short.tsx — volume por quadro em faixa longa estoura o ffmpeg) para o fundo ficar ≥ 10 dB
  abaixo da voz, e recorta 2–4 kHz da música/foley/ambiente (espaço da inteligibilidade).
- Ler as 2 linhas que ele imprime: **DEPOIS** precisa de pior ≥ 0 dB e quase nada abaixo de 10 dB. Se a culpa for
  sempre a mesma camada, baixar o nível base dela em `edicao/especificacao.json` (não só confiar no ducking).
- Regras embutidas: boom termina antes da próxima palavra; sem whoosh na emenda do loop; música só sobe depois da
  última fala. Medir sem mudar nada: `python3 -m viitu.mixagem --medir`.

## 2d. Encadear SEMPRE com falha que para (vd010, 19/11)
`set -o pipefail; montagem && editar && render && entrega` — nunca `;` nem filtrar a saída do editor só por ❌:
o editor falhou em silêncio, o render usou o plano antigo. A entrega agora bloqueia vídeo mais velho que o cenas.json.
Cena 3D: o clipe "base" escondido precisa ter trecho aprovado ≥ duração do bloco 3D (use o clipe mais longo).

## 3. TRAVA DE ENTREGA (obrigatória, um comando só)
`python3 -m viitu.entrega <p>` → roda montagem R1–R8, revisar, direitos, auditoria, a **PÓS-PRODUÇÃO DE SOM**
(`viitu.som_final`: o áudio do mp4 é refeito depois do render — voz/leito/efeitos com sidechain real, −14 LUFS) e o
**SOM MEDIDO** (música −8 a −20 dB sob a voz, respira ≥ 3 dB nas pausas, ≥ 70% dos efeitos audíveis, impacto da virada
≥ −6 dB, nada acima da voz), e gera `saida/prancha.jpg`. Ajuste de som = mexer em `viitu/som_final.py` e rodar de
novo (segundos, sem novo render). Gemini fora do fluxo: só com `--gemini` (2ª opinião, não bloqueia).
**BLOQUEADA = não mandar ao dono.** LIBERADA = olhar a prancha com a lista de conferência e só então enviar.

### Detalhe de cada verificação (o `viitu.entrega` já roda todas)
1. `python3 -m viitu.revisar <p>` → abrir `saida/revisao.jpg` (cena de animação é ignorada na repetição).
2. `python3 -m viitu.auditoria <p> remotion/out/<p>.mp4` (a entrega já roda com `--sem-gemini`): loudness −14,
   efeitos sobre a fala, cenas escuras, ritmo, loop.
3. `python3 -m viitu.direitos <p>` → sem ❌.
4. Prancha 1 quadro/s: `ffmpeg -i <mp4> -vf "fps=1,scale=144:-1,tile=14x4" -frames:v 1 prancha.png` e OLHAR:
   cena que não combina com a frase, mesma imagem por muito tempo, escuro, logo, 3D com erro de lógica
   (ex.: mato verde onde o fogo já passou).
5. Commit + push, enviar ao dono com o que mudou e o que ele deve olhar.

## ENTREGA AO DONO (vd026, 01/12)
Mandar SEMPRE juntos: o mp4, a `capa.jpg` (olhada antes: precisa mostrar o sujeito) e o `kit_publicacao.txt`. Render longo: ficar na mesma vez
acompanhando (a máquina reinicia quando eu fico parado e mata o render em segundo plano). Cena real nova: medir o rosto no arquivo ORIGINAL antes de `foco`/`alvo`.

## PACOTE DE ENTREGA (dono 02/12)
Antes de mandar qualquer vídeo ao dono: `python3 -m viitu.pacote <p>` e enviar SEMPRE os 3 arquivos juntos (vídeo + capa.jpg + kit_publicacao.txt) numa só chamada de SendUserFile. Faltou algum = não entregar.
