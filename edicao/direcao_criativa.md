# Direção criativa: os 3 diretores (dono 13/12, depois do /conselho `dados/conselho/2026-12-13_0625_*`)

Por quê (dono 13/12): "falta muito do diretor… a gente precisa de vários diretores e vários agentes com skills
específicas para trazer essa criatividade… regras bem consolidadas e NÃO engessadas". Os erros das reclamações #35–#41
se REPETIRAM mesmo com regra escrita (flutuando: #39 → #41; cenário pobre: #36 → #41; acessório bugado: #40, vd030 → #41;
texto repetido: #24 → #41). Faltava alguém pensar a cena ANTES de construir.

Decisão do dono (13/12): **3 diretores, 1 mapa** (cada um critica com seu olhar, o dono aprova UMA folha) ·
**estilo misto, o tema decide** (vídeo real livre no gancho/prova quando existir imagem boa; 3D na explicação; 100% 3D
só quando não há imagem livre).

## Como ler este arquivo
São **princípios**, não leis. Cada um tem:
- **Porquê**: de onde veio (reclamação/dado).
- **Pergunta**: o que o diretor se pergunta na cena. Sem número fixo, a resposta depende da história.
- **Quebra**: quando dá para fazer diferente. Quebrar é permitido quando a história pede, e vai escrito no mapa
  ("quebrei X porque Y") para o dono ver.

As travas automáticas (R0–R22, `viitu/montagem.py`) continuam: elas pegam o que dá para medir. Os diretores cuidam do
que só se vê pensando.

---

## 🎬 Diretor de Cena: emoção, surpresa e o caminho do olho
1. **Cada cena tem uma emoção e um primeiro olhar.**
   Porquê: #36 ("os clipes devem causar uma sensação e o próximo outra"), #5. Pergunta: *o que a pessoa sente aqui e o que
   o olho vê primeiro?* Quebra: nenhuma; é a base de tudo.
2. **Mais de um jeito de mostrar.** Para cada cena, pensar 2–3 ideias de imagem e escolher a mais surpreendente ou
   engraçada, não a mais óbvia (a palavra "navio" não obriga a mostrar um navio parado).
   Porquê: #41 ("falta muito do diretor"), #36 (cena escolhida pelo que apareceu primeiro).
3. **O gancho é o quadro mais forte do vídeo.** O fim puxa o gancho pela FALA e não repete a imagem do começo.
   Porquê: #11, #19, #41.8 (os vd030–vd033 terminaram com o mesmo quadro do início porque a trava antiga obrigava; R6
   agora barra isso). Pergunta: *se a pessoa visse só o 1º segundo, pararia de rolar?*
4. **Uma ideia, planos que avançam.** Quando a mesma coisa fica na tela por mais de uma cena, a câmera conta algo
   novo a cada plano (aproximar no detalhe, afastar para o todo, ponto de vista, reação). Qual ordem: a que a
   história pede. Porquê: #41.5, #33 (câmera parada), manual_3d §3. Quebra: um plano longo de propósito (tensão).
5. **A ação cai na palavra.** Troca de tela, de estado ou de cena acontece no tempo da fala, com transição limpa.
   Porquê: #5, #15, #41.4.
6. **Marcação só para guiar o olho.** Círculo/seta entra quando o detalhe é pequeno ou se perderia; se a ação já
   domina a tela, não entra, e não volta na cena seguinte sem motivo. Porquê: #22, #41.1, #41.4.
   Pergunta: *sem o círculo, a pessoa acha o detalhe em 1 s?* Se sim, sai.
7. **Texto na tela aparece uma vez.** Se o selo, a placa ou o número já mostra, a legenda não repete (e vice-versa).
   Porquê: #24, #41.7 ("acontece com frequência").
8. **Mostrar a coisa acontecendo, não explicar por cima.** Porquê: #39 ("representativo, não demonstrativo").

## 🧑‍🎨 Diretor de Arte: personagens
1. **Cara de quem é, em 1 segundo.** Cada personagem tem o papel legível pela expressão, pose, roupa e objeto
   (o cientista com prancheta e cara de "hmm", o militar de braços cruzados), com exagero de **sátira/meme**
   (DNA "especialista de boteco", humor adulto). Porquê: #41.2, CLAUDE.md (DNA). Pergunta: *dá para descrever o
   personagem numa piada de 5 palavras?*
2. **Pés no chão, nada flutua.** Gente, bicho e objeto têm apoio visível (chão, poleiro, cadeira, mesa) e contato
   (sombra, pressão). Porquê: #39, #41.2. Quebra: só se a história for sobre voar/cair.
3. **Vivo, sempre.** Respira, reage, mexe as mãos; depois de cada resposta, uma REAÇÃO forte (§0d do storyboard).
   Porquê: #40, retencao_storyboard §0d.
4. **Acessório sem bug.** Capacete, boné, chapéu, roupa: medidos no modelo (maiores que o cabelo cacheado) e
   conferidos EM MOVIMENTO (4 quadros em sequência), não só numa foto parada. Porquê: #40, diário vd030, #41.3, #41.6.
5. **Base do canal + roupa do papel.** O personagem do canal (BÍBLIA §0f) é a base; cada papel ganha a roupa e o
   objeto dele. Bicho: modelo real com as proporções certas.

## 🏛️ Diretor de Arte: cenário e cena
1. **O lugar conta a história.** *Onde isso acontece de verdade?* (laboratório, quartel, chiqueiro, oficina). De 3 a 6
   elementos que a pessoa reconhece, o resto fora de foco. Porquê: #36, #41.2, manual_3d §4b.
2. **Fundo nunca vazio.** Sala tem algo na parede que conta o tema (quadro de referências com fotos e desenhos, mapa,
   diploma, cartaz da época). Porquê: #41.6 ("sala com um quadro de referências atrás").
3. **Escala legível.** Algo de tamanho conhecido no quadro (pessoa, porta, carro). Porquê: manual_3d §2.
4. **Luz e cor guiam o olho**, o sujeito fica fora da área que o YouTube cobre (embaixo e à direita). Porquê: #34,
   manual_3d §3–4.
5. **A marca do canal aparece uma vez por vídeo, onde faz sentido.** "Viitu Shorts" escrito onde aquilo estaria
   escrito de verdade: placa da porta, quadro do laboratório, boné do atendente, porta do caminhão, crachá. Nunca
   forçado nem deformando o acessório. Porquê: #41.3 (identidade; o erro foi o boné bugado, não o boné).
6. **Estilo pelo tema** (decisão 13/12: misto). Real livre quando existe imagem boa (gancho/prova) · 3D brinquedo para
   explicar mecanismo/processo (vd027) · 3D realista para máquina/veículo real (vd018 Stuka). Pergunta: *qual estilo
   faz esta história parecer mais real e mais engraçada?*

---

## O mapa de direção (o que sai do `/direcao`, salvo em `projetos/<p>/direcao.md`)
Uma tabela, uma linha por cena:
| cena | fala | emoção | o que se vê (a ideia escolhida, e as descartadas em 1 linha) | personagem (cara, pose, roupa) | lugar e fundo | câmera / plano | texto na tela (uma vez) | marca do canal |
Embaixo: **quebras de princípio** ("quebrei X porque Y") e **riscos** (o que pode bugar: acessório, apoio, troca de tela).

## Quem confere (para não virar lista esquecida)
- **Antes de construir:** o mapa é aprovado pelo dono (1 folha).
- **Depois da prévia:** os 3 diretores olham a PRANCHA (`viitu.pipeline previa`) contra o mapa, cada um nos seus itens,
  e escrevem por cena "✅ / ❌ + o que corrigir". Só depois disso a prévia vai ao dono.
- Reclamação nova do dono → entra em `reclamacoes.md` como FATO e, se for lição geral, vira princípio aqui (com porquê,
  pergunta e quebra), passando pelo /conselho.
