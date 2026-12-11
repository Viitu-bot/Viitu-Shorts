# BÍBLIA DO VIITU SHORTS — as regras DO DONO (fonte única)
> **O Claude NÃO muda nada deste arquivo sem o dono autorizar por escrito no chat.** Reclamação do dono não é licença
> para inventar regra nova: "CTA engessado" pedia CTA melhor, não tirar o CTA (erro do Claude, 18/11).
> Todo outro arquivo (formato.md, skills, logica_editor.md) obedece a este. Em conflito, vale ESTE.
> Origem: protocolo HISA escrito pelo dono (início do projeto) + HISA 2.0 + correções do dono até 19/11/2026.


## 0. ATUALIZAÇÃO DO DONO — 24/11/2026 (autorizada por ele no chat; vale sobre o que conflitar abaixo)
- **Padrão-ouro = vd004 bombeiros** (90,8% de retenção média): duração alvo ~20 s, máx. 25 s (§0e, dono 28/11), ritmo de ~1,8 s por cena, narração
  adulta (25+), legenda grande (30% assiste na TV).
- **Gancho:** sem introdução; a 1ª frase abre o loop de curiosidade em 1,5–2 s, no quadro mais chamativo.
- **Final:** termina na última palavra da revelação ou emenda no gancho. **O CTA de inscrição/like no fim sai** (substitui
  o "CTA obrigatório" do §1); proibido resumo/moral. Corte seco no último som da voz.
- **Som:** sem efeito de desenho/meme/boing/buzina/risada/pop agudo; máx. 1 efeito de AÇÃO a cada 3 s + whoosh suave em toda troca (dono 24/11, vd017: "cortes no seco"); efeitos −10 a −5 dB e
  música −16 na mixagem, audível sob a voz (dono 24/11: B de ouvido; vd017 "não deu nem pra ouvir"); trilha sempre
  dentro do arquivo. Voz na frente, tratamento leve e ≥ 3,0 palavras/s. Cada imagem UMA vez, corte ≤ 3 s.

## 0b. ATUALIZAÇÃO DO DONO — 26/11/2026 (autorizada por ele no chat; vale sobre o 24/11 e o resto)
Motivo: a retenção caiu de 76–80% para 58%.
- **Duração: alvo ~20 s, máx. 25 s (§0e, dono 28/11).** Quem decide é o tema: se dá para explicar rápido, explica rápido.
- **Gancho nos primeiros 2 s** e psicologia da retenção no vídeo INTEIRO (micro-gancho a cada corte, ouro parcelado,
  payoff no terço final) — método em `edicao/retencao_storyboard.md`.
- **Loop narrativo:** a última frase não precisa ser a mesma palavra da primeira, mas tem que fazer SENTIDO ao emendar
  no começo (o fim leva a história de volta ao gancho). Nunca ponto final na última palavra.
- **B-roll só com o método do dono:** storyboard por frase (função psicológica, ação no ápice, corte na ação, Kuleshov,
  1,5–3 s) ANTES de buscar; o storyboard é mostrado ao dono antes de baixar/montar.
- **Tema (método do dono):** validado lá fora (Short dos últimos 30–90 dias com views desproporcionais aos inscritos do
  canal) e ainda sem força no Brasil — **não precisa ser 100% inédito**: tema que já existe em PT entra se tiver ângulo ou
  ritmo diferente. Filtro dos 3 pilares: (1) curiosidade imediata/loop aberto na 1ª frase, (2) impacto visual forte que
  funciona sem áudio no 1º quadro, (3) assunto universal (segurança, esporte, dinheiro, invenção engenhosa).
  Estilos que já seguraram o público: curiosidade urbana/cotidiana (perigo oculto), invenção visual chocante, história
  intensa de bastidores.
- **Sons só das bibliotecas que o dono montou** (`biblioteca_sfx/`, abertura de 2 toques com eco) e sempre pelas
  atualizações mais recentes dele.

## 0c. ATUALIZAÇÃO DO DONO — 26/11/2026, 2ª (autorizada no chat; vale sobre o 0b no que conflitar)
Base: Studio do dono — os 4 vídeos acima de 20 mil views tinham MENOS de 16 s e mais de 105% de visualização média:
piso molhado (28.193) · Cristiano Ronaldo nos bastidores (26.425) · "Piscou o olho, perdeu o dedo" (25.851) ·
torcedor entregou o invasor (24.870). O que eles têm em comum é a DINÂMICA do formato, não o assunto.
- **Nicho de ESTILO, não de assunto:** nada de micronicho ("só invenções", "só frutas"). 3–4 categorias fixas dentro de
  curiosidades e acontecimentos visuais impressionantes:
  1. flagrantes e situações inusitadas do cotidiano (piso molhado, torcedor);
  2. habilidades e trabalhos extremos (profissional rápido, máquina perigosa, corte preciso);
  3. histórias curtas de pessoas e personalidades (superação, atitude, tensão nos bastidores);
  4. invenções/engenharia visual chocante (o que já fazíamos), quando passar na regra dos 75%.
- **Duração: alvo ~20 s, máx. 25 s (§0e, dono 28/11).** O teto de 30 s (0b) só quando o tema realmente exige; se precisa de muita explicação
  prévia, o tema fica guardado.
- **Regra dos 75%+:** o tema só entra se a 1ª cena e a 1ª fala, sozinhas, seguram 75% sem deslizar (reação imediata:
  tensão, surpresa, riso ou indignação).
- **Assinatura fixa em qualquer assunto:** mesma voz, mesmo ritmo acelerado, mesma abertura e trilha reconhecíveis.

## 0d. ATUALIZAÇÃO DO DONO — 26/11/2026, 3ª (autorizada no chat): ORDEM QUE NÃO GASTA CRÉDITO
- **Voz (ElevenLabs) só depois que o dono aprovar o roteiro FINAL** (ganchos → roteiro → storyboard → "aprovado"). Nada de
  gerar voz para mostrar roteiro: no vd018 a troca "caboclo → cara" pagou a voz duas vezes.
- **Render completo é o ÚLTIMO processo.** Tudo é conferido antes: cor (R12), faixa preta/tarja (R13), nitidez, recorte,
  decupagem + ouvido, partes em baixa resolução, som medido no plano. Achar defeito DEPOIS do render = erro de processo.
- **Som também é revisado antes do render** (dono 26/11): roteiro falado, efeitos, transições e música mixados e medidos
  na PRÉVIA (`python3 -m viitu.som_final <p> --previa` = partes em baixa + som final) — o vídeo inteiro é conferido nela.
- Retrabalho caro (voz, render, geração de som) só com a etapa anterior aprovada.

## 1. Roteiro — em partes, sempre nesta ordem (dono: "eu montava parte por parte")
| Parte | O que faz | Regra |
|---|---|---|
| **1. GANCHO** (0–3 s) | quebra a expectativa / abre a lacuna (pattern interrupt) | ≤ 3 s; nunca entrega a resposta; nomeia o objeto |
| **2. INÍCIO DO DESENVOLVIMENTO** | desmistificação: "a maioria acha X, mas o motivo real é Y" | fato com fonte; nada [INCERTO] |
| **3. MEIO DO DESENVOLVIMENTO** | OURO PARCELADO: a explicação aos poucos enquanto a ação acontece; aqui entra "mas tem um porém…" (2º problema/virada) | 1 ideia por frase; é o trecho do 3D |
| **4. FINAL DO DESENVOLVIMENTO** | eureka / clímax: a recompensa cognitiva | o som original do clipe SOBE aqui |
| **5. CTA INTERATIVO** — **SUPERADO a partir do vd042 (§0g, dono 11/12)** | (vd024–vd041: CTA-PONTE, §0e) | **Fase 2: NÃO há parte 5 falada.** O vídeo termina no LOOP; pedido de comentário/inscrição/like em frase falada é PROIBIDO (trava R0/lint). Vídeos anteriores ao vd042 mantêm o que já foi gravado. |
| **LOOP** | termina em conjunção suspensa ("…porque quando", "…vendo que") que emenda na 1ª palavra. **Entonação de COMEÇO de frase (dono 07/12, teste C3 aprovado):** a voz gera o fim JUNTO com o gancho ("…se inscreve, porque… esse caça…") e corta no último som do "porque" (`viitu/voz.py`, automático) — sem tom de pergunta, sem pedaço do gancho, sem buraco | nunca ponto final |
Formatos: todos dentro de alvo ~20 s, máx. 25 s (§0e, dono 28/11), ~55–75 palavras a ≥ 3,0 pal/s (re-hook perto dos 6 s).
O roteiro.md marca cada parte com o rótulo `[GANCHO]`, `[INÍCIO]`, `[MEIO]`, `[FINAL]` (e `[CTA]` só até o vd041; fase 2 = sem `[CTA]`) (a trava confere).
**Dívidas do roteiro (dono 09/12, vd040, depois do /conselho; detalhe em `edicao/estrutura_roteiro.md`):** as 5 partes continuam e passam a PAGAR 3 dívidas — **CONTEXTO** (toda coisa/nome citado ganha identidade em ≤ 1 batida e aparece na tela; no [GANCHO]/[INÍCIO]), **PROPÓSITO** («pra quê», quem quer o quê, dito até 40%; no [INÍCIO]/[MEIO]) e **PROMESSA** (a pergunta do gancho paga no [FINAL] com número/consequência). Livro-caixa de dúvidas: cada frase abre/fecha uma dúvida, ≤ 2 abertas juntas, só a do loop fica aberta no fim. Teto de duração inalterado: 25 s.

## 2. Identidade (o que faz reconhecer o canal) — sempre, em todo vídeo
- **Frame 0: FLASH TRANSPARENTE branco→amarelo (0,2 s, no máx. 55% por cima da imagem — dono 06/12, `dados/conselho/2026-12-06_2146_*`: o branco opaco escondia o gancho e quebrava o loop) + DING** — o ding tem que ser OUVIDO (nível da voz, fora do abaixamento).
  **Desde 20/11 (escolha do dono, opção D):** o ding toca em DOIS toques colados (0,12 s) com eco estéreo que atravessa
  a cabeça e some em ~1,3 s (`assets/sfx/abertura_viitu.wav`; o áudio final sai em estéreo). Só em vídeos NOVOS.
  É a nossa marca, como o estalo de dedos + piscar branco da "A vida é uma maravilha".
- Legenda 1 palavra, amarelo ouro #FFD700, contorno preto forte + anel azul #2f8fff por fora (dono 06/12, `dados/conselho/2026-12-06_1924_*`: azul = marca; amarelo/vermelho = atenção), terço superior. Zero fisheye. Seta no frame 0.
- Voz do Otto no máximo, silêncios cortados (auto-cut), começando no 0,0 s.

## 3. Edição (o que os canais analisados fazem — logica_editor.md)
- A imagem mostra EXATAMENTE o que a voz diz naquele segundo (sincronia semântica). **(dono 08/12, vd039)** vale para o OBJETO-CHAVE: se a voz diz "calça", a tela mostra a calça (clipe, foto, 3D ou IA); a emoção escolhe só o ângulo e o instante. Trava: `viitu.diretor`.
- **Tomada que prende fica** (dono, 19/11): se a ação é satisfatória/hipnotizante (processo, máquina, ASMR), NÃO trocar a
  imagem só por tempo — ela é o que segura a pessoa. Corte seco quando a ideia ou a etapa muda; a média de 1,5–2 s dos
  canais é descrição, não obrigação por tomada.
- **Whoosh na maioria dos cortes** (29/30 nos canais) — não tirar.
- Punch-in nas palavras-chave; pop nos círculos/setas; riser → vácuo → boom na virada.
- 3D no trecho explicativo (um bloco); clipe real no gancho e como prova.
- Clipes reais de qualidade, sem repetir, sem logo/texto de terceiro (reclamacoes.md).

## 4. Som (imersão — dono: "o vídeo não é imersivo")
- **[superado 20/11 e 27/11 → trilha SEMPRE dentro do arquivo, da biblioteca de JOGO ANTIGO livre (`assets/musica/jogo_antigo/`), −16 na mixagem; música de terceiro ("sans.") só pelo app]** ~~Música = a que os canais do nicho usam~~ (dono, 19/11): faixa conhecida da pesquisa (`formatos.json` → `musica_app`), adicionada pelo
  dono no app do YouTube ao postar (é licenciada para Shorts; embutir dá Content ID). O arquivo sai sem trilha e com a faixa indicada.
- Quando for trilha própria (exceção): **SEMPRE audível**, constante desde o frame 0: ~~−10 a −12 dB sob a voz~~ [superado 24/11 → −16 na mixagem, `especificacao.json`] (no celular, −17 some), sobe nas pausas,
  cresce na virada e no fim (loop). Categoria pela pesquisa (biblioteca_sons.md). Música conhecida do nicho
  (com direitos) = adicionada pelo dono no app do YouTube; nesse caso o arquivo vai sem trilha e o dono sabe.
- Som original do clipe (quando livre) sobe no clímax; de terceiro, foley próprio no lugar.
- Efeitos: whoosh nos cortes, impacto na virada, som da ação principal quando ele EXISTE na cena (não enfeite genérico).
- **Ambiência só escolhida**, nunca adivinhada pela imagem (vd011: a adivinhação pôs galo cantando numa fábrica).
- **Ação contínua não se picota** em cortes do mesmo clipe: a troca de cena vem de etapas/clipes diferentes (dono, 19/11).

## 5. Temas (não travar e acertar)
- **PRIORIDADE (dono, 19/11): vídeos de PROCESSO tirados de UM bruto CRONOLÓGICO** (ex.: fabricação de canudo; ref. "Como
  fazem o buraco da agulha?", A vida é uma maravilha, 1,4 mi). O processo já tem começo, meio e fim: o roteiro segue a
  ordem das etapas do bruto, cada cena é uma etapa nova (não é repetição), e é muito mais rápido de produzir.
- Fonte: o que já viralizou lá fora (≥ 1M, prova pelo `viitu.provar`) e não existe em PT-BR (lacuna em 3 buscas) +
  assunto quente da semana. Radar 1x por dia (cache), vidIQ só para tema (crédito mensal).
- Tema só entra se tiver IMAGEM real provável (≥ 7 fontes) e fato que vale HOJE.

## 6. Entrega
Nada vai para o dono sem `viitu.entrega` LIBERADA + o Claude olhar a prancha. O dono é o ouvido final: se ele disser
que o som não encaixa, o som não encaixa.

## §0e. CLIMA DO CANAL + CTA-PONTE (dono 28/11, decidido no chat depois do /conselho)
> **ATENÇÃO (11/12): a parte CTA-PONTE e a DURAÇÃO deste §0e foram SUBSTITUÍDAS pelo §0g (fase 2, do vd042 em diante). O CLIMA "Especialista de Boteco" continua valendo.**
**Clima = "ESPECIALISTA DE BOTECO".** Promessa: *"te explico como o mundo funciona, do meu jeito malandro"* — o pulo do gato
das coisas do dia a dia, de máquinas e de gente fora da curva, explicado como o amigo que manja conta no bar: gíria leve,
comparação pop exagerada, humor adulto, e o 3D mostrando o truque por dentro. Vale para QUALQUER tema (é o filtro do /tema:
tema que não tem "pulo do gato" para contar fica guardado). Diferencia o Viitu dos concorrentes sérios/limpos (A vida é uma
maravilha, GeneralTV). Base: 4 dos 5 conselheiros (`dados/conselho/2026-11-28_2034_*`).
**DURAÇÃO (dono 28/11):** alvo ~20 s, **máximo 25 s** (substitui o 12–18 s/teto 30 s do §0c), ~55–75 palavras a ≥ 3,0 pal/s.
**CTA-PONTE** (substitui o "proibido CTA no fim" de 24/11 a partir do vd024): o dono sentiu os vídeos "interrompidos".
- O CTA nasce do que o vídeo acabou de mostrar/falar, entra ENQUANTO a prova ainda está na tela (75–90% do vídeo) e EMENDA
  no gancho — nunca é despedida (proibido "tchau", "até a próxima", resumo, moral). Os últimos 2–3 s são da frase de loop.
- **Alterna vídeo a vídeo** (`"cta_tipo"` no cenas.json, trava R0): **pergunta** provocativa que pede comentário ("Você
  confiaria nisso ou ia de arame? Comenta aí, porque…") × **elogio** do martim-pescador ("…igual você, inscrito do canal; se
  não é, já se inscreve pra ver se…" — ~200 inscritos em 10 mil views no canal). O dono compara pelos prints do Studio.

## §0f. 3D BONITO + PERSONAGEM DO CANAL (dono 29/11, autorizado no chat depois do /conselho)
O dono reprovou o 3D do vd024 (boneco de cápsulas com "os braços no meio do corpo", cenário de caixas, física
simplificada) e apontou o vd018 Stuka como o padrão (modelo real do Sketchfab + céu HDRI + texturas reais; 20 mil views
em 5 h, print do dono no Studio). Base: `dados/conselho/2026-11-29_1435_*` (aprovado com ajuste, confiança alta).
- **"Simples e bem feito"** (dono): não precisa ser 3D de estúdio, mas não pode derrubar a retenção por falta de qualidade.
- **Veículo/objeto/máquina = modelo real** (Sketchfab CC BY / Poly Haven / NASA), crédito do autor na descrição.
- **Gente = PERSONAGEM DO CANAL**, sempre o mesmo (identidade visual reconhecível), **baseado no LOGO do canal** (dono
  29/11, `assets/identidade/logo_canal.png`) e **CARICATO** (dono 01/12: "mais caricata… voltada para personagem… low
  poly"): boneco low-poly de CABEÇÃO ("Mini Chibi Kid", joaobaltieri, Sketchfab CC BY) com esqueleto, cabelo
  CACHEADO preto, barba preta curta SEM bigode, pele morena clara, OLHOS GRANDES e marcados (dono 01/12), moletom/jaqueta PRETO, corrente PRATEADA grossa, lua crescente com
  nuvens no peito, tênis branco — `usePersonagem()` + `posar()` em `remotion/src/animacoes/Personagem3D.tsx`.
- **ASSINATURA DO CANAL (dono 06/12, autorizado no chat depois do /conselho `dados/conselho/2026-12-06_1831_*`):** em TODO
  3D com o personagem, "VIITU SHORTS" na FRENTE do capacete/boné (ou da roupa, quando não houver chapéu), letra preta
  Anton com contorno AZUL — escolha do dono (o conselho sugeriu discreto/lateral; o dono preferiu legível na frente).
  Código: `remotion/src/animacoes/Assinatura.tsx` (`useAssinatura` + `faixaCapacete`).
- **/conselho 01/12** (`dados/conselho/2026-12-01_1045_*`): 5 de 5 aprovaram o personagem caricato com ajuste — alerta de
  que "infantilizado" encosta no "nunca infantil" (risco de parecer conteúdo para criança); sugeriram atitude malandra e
  cenário sempre realista. **Dono decidiu manter o visual como está** (sem sobrancelha/sorriso); o cenário realista (R19)
  e o uso funcional (operador da máquina, tripulação, escala humana, reação nos degraus) seguem valendo.
- **3D COM VIDA (dono 01/12, /conselho `dados/conselho/2026-12-01_1123_*`):** a CÂMERA é personagem — acompanha a ação
  enquanto ela acontece (travelling, órbita, chicote para o próximo ponto, close no clímax, ângulos baixo/alto), nunca
  parada olhando de longe; REAÇÃO EM CADEIA visível (ex.: engarrafamento: um carro freia e os de trás mergulham a frente e
  quicam na SUSPENSÃO, um depois do outro, formando uma onda); PESO REAL (inércia, suspensão, balanço ao parar).
  Vetado (conselho + dono): deformar objetos (squash & stretch, carro de borracha) — parece desenho infantil.
- **CÂMERA INDEPENDENTE (dono 07/12, /conselho `dados/conselho/2026-12-07_1025_*`):** a câmera se MOVE enquanto a ação
  acontece sozinha (ex.: vd034, o recuo que subia mostrando a altura da torre enquanto o boneco se desequilibrava e caía) —
  a cena parece viva, acontecendo sem depender de quem filma. Movimento escolhido CENA A CENA (detalhe → recua revelando a
  escala, ou escala → mergulha no detalhe), mas a câmera NUNCA fica parada esperando a ação, do começo ao fim da cena; o
  alvo continua no que a voz explica e fora da zona morta (§0a). Trava: `viitu.animacao_nota` viés CÂMERA (muda nas duas metades).
- **Cenário:** céu HDRI real + texturas reais (asfalto, grama, concreto). Nada de chão liso nem caixa no lugar de objeto.
- **Física em escala real** (metros, velocidade e tempo coerentes; o que cai não flutua, o que rola gira pelo centro).
- **Trava R19** (`viitu.montagem`, vd025+): barra 3D sem modelo real, sem céu HDRI ou com gente de cápsula.
  Sem modelo bom disponível → o Claude PERGUNTA no chat; com o "ok" do dono: `"3d_primitivo_autorizado": "<motivo>"`.

## §0g. FASE 2 — ABERTURA, FINAL E FORMATOS (dono 11/12, autorizado no chat depois do /conselho `dados/conselho/2026-12-11_0319_*`; foco em VIEWS)
**Decisão do dono:** manter vídeos CURTOS (teto 25 s; os longos já foram testados no canal e não deram certo) e reescrever abertura, final e
formatos com as estatísticas reais do canal e dos canais de comparação. **Foco: VIEWS** (loop seco, sem gesto de curtir/inscrever no final).
**Base (graus):** CANAL — fases curtas com ação e final em loop (A e C) mediana ~14 mil × fases de explicação (B e D) 1,3–5,7 mil; final sem pedido
mediana 14 mil (4 de 6 acima de 10 mil) × com CTA-ponte 1,5 mil (0 de 7) — **mas os com CTA também eram mais longos (20–23 × 16,5–18,4 s)**; início da curva
(gente que assiste de novo) × views Spearman 0,81 (n=8); maior queda isolada = frase do CTA do porco (−41 pts em 1,3 s); sem degrau em 45–70%; 0–2 s
perde 22–39 pts em 6 de 8 (também nos bons). OUTROS (Hall, n=17, raio-X do Gemini pode errar) — 12 de 17 sem CTA explícito (9 de 12 acima de 1 mi);
seta no frame 0 em 12/16; DragonShortsBR 25 s 1,9 mi (aposta "fim do mundo", 1,7 s/cena, CTA = gag visual de 2 s). Tudo em `dados/desempenho.md`.
**Vale do vd042 em diante** (ou antes com `"regras_11_12": true` no cenas.json); vd034–vd041 já estão prontos/postados e não mudam.
- **ABERTURA (0–2 s):** (1) quadro 0 = pessoa/bicho/máquina FAZENDO a coisa, PERTO e já no meio da ação (nunca plano aberto, nunca objeto parado) com
  seta/círculo no frame 0; (2) 1ª frase com risco/absurdo/aposta, meta ≤ 8 palavras e o objeto nomeado em ≤ 4 s; (3) **ÂNGULO escolhido antes do
  roteiro** (`/tema`): 5–8 Shorts do assunto, ângulo de cada um, só canais pequenos que estouraram. Travas: `viitu.diretor` (`_quadro0`, 1ª frase,
  objeto cedo) e `roteiro_lint` — por ora AVISOS (metas novas sem medida própria); viram ❌ depois de 3 vídeos medidos.
- **FINAL:** payoff até ~75–80% e a última frase já É o loop (conectivo "que/porque…"); o vídeo corta no último som. **PROIBIDO pedido falado**
  (comentar, inscrever, curtir, seguir) e despedida; `cta_tipo` = "nenhum" (trava R0 ❌ com pergunta/elogio, exceção só com "excecao_dono"); evitar
  "você" nos últimos 30% (aviso). Gesto visual de like ≤ 2 s: NÃO agora (nunca testado; só como teste depois).
- **DURAÇÃO:** alvo 17–22 s (~51–66 palavras a 3,0 pal/s), teto 25 s.
- **FORMATOS** (cartões em `edicao/formatos_25s.md`): pessoa/máquina em risco com truque · motivo oculto com aposta alta · defeito de propósito ·
  "o que acontece se" · lista curta de 3 itens (10%, teste). Complementam o nicho de estilo do §0c.
- **TESTE E VOLTA ATRÁS:** a fase 2 roda nos próximos 8–10 vídeos; revisão em 25/12 com a curva do Studio (início da curva, queda nos últimos 30%) e views
  de 48 h. Se a mediana de views dos primeiros 8 vídeos da fase 2 não passar a da fase D (1,3 mil) E o início da curva não subir, o conselho decide se volta
  o CTA-ponte. Registrar cada vídeo da fase 2 em `dados/desempenho.md`.
