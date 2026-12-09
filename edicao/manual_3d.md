# Manual do 3D do Viitu (dono 01/12: "pegou a maneira profissional de fazer, foi aperfeiçoando… a gente faz com 3D")

Como a edição, o 3D tem um jeito PROFISSIONAL fixo, que a gente melhora vídeo a vídeo. Regras do dono: BÍBLIA §0f
(3D bonito, personagem do canal, 3D com vida) · trava R19 (`viitu.montagem`). Código: `remotion/src/animacoes/`
(`comum3d.tsx` = céu, câmera, modelos; `Personagem3D.tsx` = personagem). Base: os 12 princípios de animação da Disney
(Thomas & Johnston, "The Illusion of Life", 1981) e a linguagem de câmera do cinema, ADAPTADOS ao canal adulto/realista.
Cada vez que o dono aprovar ou reclamar de um 3D, a lição entra no fim deste arquivo ("Diário").

## 1. Os 12 princípios de animação — o que usamos e como
| # | Princípio | No Viitu | Exemplo |
|---|---|---|---|
| 1 | Comprimir e esticar (squash & stretch) | ❌ **VETADO** em objeto (conselho + dono 01/12: parece desenho infantil). Só no personagem, bem leve (respirar) | — |
| 2 | Antecipação | ✅ SEMPRE antes da ação principal: um pequeno movimento contrário avisa o olho | o porco abaixa a cabeça antes de tentar levantar; o carro afunda a traseira antes de arrancar |
| 3 | Encenação (staging) | ✅ UMA ideia por quadro, o sujeito no centro do terço útil (fora da área que o YouTube cobre: embaixo > 72%, direita > 85%) | o pescoço do porco sozinho e iluminado no raio-X |
| 4 | Direto × pose a pose | usar POSE A POSE: definir as poses-chave nos eventos (palavras) e interpolar | `interpolate(f, [tA, tB], …)` amarrado ao `eventos` |
| 5 | Continuidade e sobreposição (follow-through) | ✅ o que está preso continua mexendo depois que o corpo para | orelha do porco balança depois da trava; carro balança na suspensão depois de parar |
| 6 | Aceleração e desaceleração (ease in/out) | ✅ NADA anda em velocidade constante, exceto máquina girando | `Easing.inOut(Easing.cubic)`; impacto = entra rápido e para seco |
| 7 | Arcos | ✅ tudo que é vivo ou lançado anda em ARCO, não em reta | a cabeça do porco sobe em arco; bala/torre voando em parábola com gravidade real |
| 8 | Ação secundária | ✅ um detalhe pequeno que reforça a principal | poeira na fuçada, rabinho do porco mexendo, fumaça saindo |
| 9 | Tempo (timing) | ✅ peso = tempo: coisa pesada demora para começar e para parar | tanque/navio lentos; porco médio; mosca rápida |
| 10 | Exagero | ⚠️ SÓ no tempo e na câmera (pausa dramática, close), NUNCA na física do objeto | congelar 0,3 s no clímax; câmera lenta no impacto |
| 11 | Volume sólido | ✅ modelo real (Sketchfab/Poly Haven) — nunca cápsula/caixa (R19) | — |
| 12 | Apelo | ✅ o personagem do canal é sempre o mesmo (BÍBLIA §0f); cor e luz guiam o olho | olhos grandes, roupa do tema |

## 2. Peso e física real (o que deixa vivo sem virar desenho)
- **Gravidade de verdade:** queda `y = y0 + v·t − 4,9·t²` (1 unidade = 1 m). Nada flutua.
- **Inércia e suspensão:** veículo freia → a frente MERGULHA e quica de volta 2–3 vezes, cada vez menor
  (`amortecida = A·e^(−4t)·sin(12t)`); arranca → afunda a traseira.
- **Reação em cadeia:** quando uma coisa empurra a outra, a segunda reage com ATRASO (efeito dominó) e a onda fica visível
  (ex.: engarrafamento — cada carro de trás mergulha um pouco depois do da frente).
- **Contato:** o que bate no chão faz poeira/partícula e um tremor curto da câmera (−0,03 m, 6 quadros).
- **Escala:** sempre algo de tamanho conhecido no quadro (o personagem, um carro, uma porta) para o cérebro medir.

## 3. Câmera = personagem (linguagem de cinema)
- **Nunca parada olhando de longe.** Em cada vista (fase), a câmera faz UM movimento com intenção:
  - *travelling* (anda junto com a ação: corre ao lado do carro, sobe com a cabeça do porco);
  - *órbita* (gira em volta do objeto para mostrar o volume — devagar, 10–25° por vista);
  - *dolly in / push-in* (aproxima até o detalhe que a frase cita — o clímax termina em CLOSE);
  - *chicote* (whip pan rápido de um ponto ao próximo, com whoosh — liga duas ideias);
  - *câmera na mão leve* em ação/explosão (tremor pequeno, nunca enjoativo).
- **Ângulos:** de BAIXO = grande/ameaçador (tanque, navio, avião); de CIMA = mostrar o mecanismo/mapa; na ALTURA do olho =
  personagem/emoção. Trocar de ângulo entre vistas vizinhas (perto ↔ longe, baixo ↔ alto) — igual ao R10 da edição.
- **Regra dos terços e área segura:** o ponto de interesse termina perto do centro (vertical 9:16), nunca embaixo (> 72%)
  nem à direita (> 85%), onde ficam o nome, a descrição e os botões do YouTube.
- **Lente:** fov 35–45 no geral; 25–30 para close de detalhe (achata e valoriza); 55+ só para sensação de velocidade.
- **Um corte de câmera a cada 2–3,5 s** (R9), e o corte cai NO movimento (match on action), não com tudo parado.
- **O 1º quadro do bloco 3D já está em movimento** (nada de "abrir parado e depois começar").

## 4. Luz, cor e cenário
- Céu HDRI real (`ceu_nuvens_hdri`) como luz e fundo + 1 luz direcional (sol) com sombra + luz de preenchimento fria.
- Textura real no chão (asfalto/terra/grama/concreto, `rep()` para repetir) — nunca chão liso de uma cor.
- Destaque por COR: o que a frase cita acende (vermelho = problema/força, verde = protegido/certo, amarelo = atenção),
  o resto fica neutro. Raio-X = casco com opacidade 0,15–0,25 e o mecanismo opaco por dentro.
- Interior (dentro de máquina) = CORTE limpo (piso, parede, peça) em vez de casco transparente por cima de tudo (vd025).

## 4b. AMBIENTAÇÃO do lugar (dono 01/12, #36 — vd026: "ao invés de estarem num chiqueiro dentro de uma fazenda… a animação não é rica")
- O 3D acontece no LUGAR REAL do tema: porco → chiqueiro dentro da fazenda (cerca de madeira, palha, cocho, lama, celeiro e
  árvores ao fundo); tanque → campo de treino; carro → estrada com faixas, guard-rail e tráfego; serra → bancada de oficina.
- **3 a 6 elementos**, escolhidos pelo que a frase cita; os outros ficam FORA de foco (profundidade de campo/neblina). Detalhe
  demais cansa; cenário nenhum (só céu e chão) parece maquete vazia.
- Modelos de cenário: Sketchfab (CC BY)/Poly Haven (CC0), carregados só na cena que usa. Crédito na descrição.
- **Riqueza de ação:** um bloco 3D tem ≥ 5 ações/ângulos DIFERENTES (ex.: focinho chegando à lente · tentativa · raio-X ·
  reação do personagem · virada · close no clímax). Repetir o mesmo movimento ("só vira de cabeça pra baixo") = reprovado.

## 5. Personagem do canal no 3D (BÍBLIA §0f)
- Sempre o mesmo (rosto, olhos grandes, barba, pele, cachos); a ROUPA muda com o tema (`usePersonagem(…, roupa)`:
  'padrao', 'soldado'; criar nova roupa quando o tema pedir: fazendeiro, operário, piloto…).
- **Assinatura (dono 06/12, BÍBLIA §0f):** todo personagem 3D leva "VIITU SHORTS" na frente do capacete/boné (preto, contorno azul) — `useAssinatura()` + `faixaCapacete()` de `Assinatura.tsx`, filho da cúpula; esperar a textura antes do `Liberar`.
- Usos: operador da máquina, escala humana, tripulação, REAÇÃO forte depois de uma resposta (§0d do storyboard).
- Câmera: de LADO/3⁄4 e um pouco de cima, para o cabeção não tampar a ação (lição do vd025); ele à esquerda, a ação à direita.
- Poses pelo esqueleto (`posar`): braço do chibi abaixa no eixo z; nunca dancinha; gestos de adulto (apontar, mão no
  pescoço, cruzar braço, joinha).

## 6. Técnica (para não travar o render)
- Cada cena carrega SÓ os modelos que usa (`useModelo('')` desliga); `Liberar` só com TUDO carregado (vd025).
- Modelos ≤ 15 MB; texturas 1k; partículas ≤ 60.
- Conferir SEMPRE em stills antes do bloco inteiro (`npx remotion still … Teste3D`): 3–4 quadros por fase
  (início, antecipação, ápice, follow-through) e olhar: câmera mexendo? sujeito no centro? ápice visível? peso real?

## 7. Checklist do 3D (antes de liberar o /editar)
- [ ] Modelo real + céu HDRI + chão com textura (R19)
- [ ] Toda ação tem ANTECIPAÇÃO, ease e FOLLOW-THROUGH; nada em velocidade constante sem motivo
- [ ] Nada deformando (sem squash & stretch em objeto); gravidade e escala reais
- [ ] Reação em cadeia visível quando o mecanismo tem cadeia
- [ ] Cada vista tem UM movimento de câmera com intenção; ângulo muda entre vistas; clímax em close
- [ ] Câmera INDEPENDENTE: se move o tempo todo enquanto a ação acontece sozinha (recuo que revela a escala ou mergulho no detalhe, por cena) — BÍBLIA §0f, dono 07/12
- [ ] Sujeito no centro, fora da área do YouTube; 1º quadro já em movimento
- [ ] Personagem com a roupa do tema, sem tampar a ação
- [ ] Som em cada evento (R8) e o ápice cai na palavra
- [ ] Objeto preso a outro aparece com o "pai" no quadro (lança com a cauda do tanque) e a consequência que a voz conta ACONTECE antes do corte (cair → bater no chão) — #42, vd035

## Diário (lições de cada vídeo)
- vd018 Stuka (padrão): modelo real + HDRI + câmera de filme → 90 mil views em 48 h.
- vd024: boneco de cápsulas e caixas = "feio" (reclamação #35) → R19 e personagem do canal.
- vd025: casco transparente por cima de tudo confunde → interior em corte limpo; cabeção tapa a ação → câmera de lado;
  modelos carregando depois da foto → `Liberar` com tudo carregado; cada cena só com os modelos dela.
- 01/12 (dono): "falta vida" + câmera parada → §1–§3 deste manual (princípios, peso real, câmera personagem).
- vd027 (dono 02/12): a 1ª versão saiu com carros REALISTAS e o dono "tinha visualizado de outra maneira": estilo que combine com o PERSONAGEM (brinquedo fofo), cenário com mais detalhe e MOTIONS na tela (balões/etiquetas) para explicar. Lição: no storyboard, perguntar/mostrar o ESTILO (realista × brinquedo) e os MOTIONS (balões, setas, contadores) ANTES de construir o 3D, e fazer 1 quadro de teste do estilo. Componente: `TransitoToy3D.tsx` (carro de brinquedo pintável, casas/prédios de desenho, árvores/nuvens/sol procedurais, balões projetados sobre os carros).
- vd027: carro atravessando o da frente = todo carro da fila precisa frear (checar a folga entre pára-choques > 0 em TODAS as fases com conta numérica antes do render).
- vd027 (dono 02/12, depois de ver a versão brinquedo): "Gostei do 3D, gostei do estilo." → o estilo BRINQUEDO (carros/objetos de desenho pintáveis, cenário detalhado de desenho, personagem do canal, BALÕES e etiquetas na tela amarrados às palavras) é o padrão para vídeos de EXPLICAÇÃO de processo/mecanismo. Realista (Stuka) fica para tema de guerra/máquina real. Receita: `TransitoToy3D.tsx` (carro de brinquedo, balões projetados, órbita/dolly, pulinho da suspensão).

- vd035 (dono 07/12): lança "conectada no nada" (câmera de baixo cortou o tanque) e bombas que só caíam → câmera de lado com a cauda no quadro; bombas caem até a costa com explosões em terra, respingo no mar e vilarejo ao fundo, no tempo da mesma cena. "Gostei do vídeo", faltou criatividade no fim da ação.

### Diário 02/12 (vd029 v3) — vida, roupa, gota, nota
- Medidas do chibi (unidades do .glb, altura 1,126): quadril y .236 · pescoço .465 · cabeça .533 · ombro x ±.142; origem do personagem no CENTRO do corpo (some `alt/2`). Roupa em tubos acolchoados (Lathe) presos nos ossos; cabelo afro não aceita gorro (usar protetor de orelha).
- Eixos: braço x− = para a frente, z = abre; antebraço x− = dobra; cabeça x/y/z = acena/vira/pende; `Spine1`, `Head 05`, `LeftLeg ` (com espaço) para não girar ossos extras.
- Gota: presa na cabeça, superfície do rosto elipsoide (centro y .78, raios .33/.31/.30).
- Filtro `viitu.animacao_nota` (≈5 min) antes do render.

### Diário 04/12 (vd030 bombeiro — ladder bail)
- Corte lateral de prédio (piso, parede com janela, teto) funciona: o "vão" da janela tem que ficar ABERTO no lado da câmera (peça da parede na frente do personagem escondeu as pernas).
- Corpo girando no plano: grupo externo no QUADRIL (posição + rotação z), grupo interno com rotY π/2 (personagem de perfil) e deslocado pelo quadril; rz=0 em pé, +0,9 senta de costas no peitoril, −1,5 deitado de cabeça p/ a janela, −2,75…−2,88 de cabeça descendo a escada a 75°.
- Capacete do personagem precisa ser MAIOR que o cabelo cacheado (cúpula .45/.34/.46 em unidades do modelo) e farda pelos mesmos tubos do `RoupaFrio` (`RoupaBombeiro.tsx`).
- Renders de teste em paralelo (4+) travam o `wait`: usar `run2.sh` sequencial com `timeout 120`.

### Diário 05/12 (vd031 Belenko MiG-25 — desmontagem, interceptador, conta)
- Modelo real de caça (`mig25.glb`, 434 nós) já vem em peças nomeadas (ROKET_*, soplo_*, vozd_dvig_*, kabina_*): dá para "desmontar" movendo nós pelo nome. Deslocamento em MUNDO → local: `dm.applyQuaternion(paiQuat.invert()).divide(paiEscala)`.
- Nariz do modelo aponta para −x: girar o grupo em π. Peça fina e comprida (`kabina_vn`/`kab_`) sozinha parece agulha flutuando: não entra na desmontagem.
- Retrato 9:16 estreito: a 15 de distância só cabem ~6 unidades; navio+cais+bandeira cabem comprimindo o cenário (navio escala 0,62) e a câmera panorâmica entre as ações. Técnico precisa seguir a câmera (x = câmera − 0,6) ou fica cortado.
- Personagem sobre cais/plataforma: somar a altura do piso no y (senão só a cabeça aparece).

### Diário — vd032 (05/12) trena
- `TrenaToy3D.tsx`: vista lateral em corte (esquemática) para "folga = grossura do gancho"; modelo real da trena só na fase `zero`. Câmera perto demais e placa do gancho gigante deixavam ilegível: ESC 0.075, personagem em z=1.5 e x ±1.0–1.25.
- Fases em bloco contínuo: folga → casos (por fora/por dentro) → zero. Conferido em stills antes do cenas.json.

### Diário — vd033 (06/12) marcha do carro
- `MarchaToy3D.tsx`: engrenagens desenhadas em código (dentes reais, malha encaixada: fase do dente = π/N, ângulos opostos na razão Ns/Nb); fases primeira/forca/terceira/morreu. Retrato 9:16 pede engrenagens EMPILHADAS (pequena em cima, grande embaixo), não lado a lado.
- Peso (caixa) pendurado por corda em um tambor no eixo da engrenagem grande mostra força × velocidade sem texto; na 3ª o peso quase não sobe e treme.
- Personagem: origem no meio do corpo; em fase de engrenagem coloquei abaixo/ao lado da engrenagem (y≈-1.6 a -2.2, z=1.6) para não cortar na borda. Carro: modelo toy_car rotacionado -90° em Y para subir a ladeira (+x), pitch pelo grupo externo.

### Diário — vd034 (06/12) escalador de torre
- `TorreToy3D.tsx`: torre REAL (`torre_telecom.glb`) em escala UNIFORME (88 m; esticar só na altura entorta as antenas). Personagem DENTRO da torre, de frente pra câmera: de costas o cabeção tapa tudo (só cabelo na tela).
- Braço do chibi alcança ~1 m do pé: o que ele segura/prende fica na altura do PEITO, na frente do corpo, nunca acima da cabeça.
- Objeto na mão = posição do osso da mão no mundo (`mundo()`: grupo do personagem × matriz relativa da cena); o gancho mistura âncora ↔ mão.
- Capacete por cima do cabelo cacheado: cúpula .52/.40/.54 em y 1.0 (unidades do modelo).
- `remotion/public` precisa de `tex/` e `modelos/` para o still (`viitu.editar` copia; no teste manual copiar antes, senão trava em delayRender "personagem").

### Diário — vd040 pedra no gelo (09/12)
- Multidão de personagens do canal: um `usePersonagem` + `cloneEsqueleto` (SkeletonUtils) depois de vestir/assinar; cada clone ganha pose própria com `posar`. 28 clones renderizam sem problema.
- Câmera NUNCA atravessa a multidão: traçar o caminho por fora (x fora das colunas) e conferir em stills; em vídeo vertical, filmar a fila ao longo da profundidade (comboio andando para a câmera), não de lado.
- Gelo precisa de cor própria (azul #93cdee) e neve sem textura de areia, senão neve e gelo se confundem. Gorro azul com a assinatura: dome ≤ 0,47×0,33×0,49.
