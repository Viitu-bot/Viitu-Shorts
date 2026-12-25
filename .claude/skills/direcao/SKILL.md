---
name: direcao
description: Sala de Direção do Viitu Shorts — 3 diretores (Cena; Arte de personagens; Arte de cenário e cena) pensam cada cena ANTES de qualquer clipe ou 3D e entregam UM mapa de direção para o dono aprovar; depois da prévia, os mesmos 3 conferem a prancha. Use depois do /roteiro aprovado, antes de /clipes e /animacao, quando o dono digitar /direcao, ou reclamar de cena, personagem, cenário ou "falta diretor".
---

> **RÉGUA (25/12):** responder na ficha `cena1` (a ação acontece sem som nem explicação?). Estética do canal: `edicao/estetica.md` (exagero limpo, aprovada): em cada cena, dizer qual é o ÚNICO sujeito e o que está exagerado na situação.

# /direcao: os 3 diretores (dono 13/12)

Fonte única dos princípios: `edicao/direcao_criativa.md` (ler inteiro). Decisão do dono: **3 diretores, 1 mapa** e
**estilo misto, o tema decide**. Princípios têm porquê, pergunta e quando quebrar; nada de número inventado.

## DONO 22/12 (#49) — RETENÇÃO
Cena neutra ou frase parada: perguntar "isto é imagem de banco genérica ou um detalhe de impacto do universo do tema?" (§5b, dono 23/12).
O Diretor de Cena usa `edicao/manual_retencao.md` §3 (ordem das sensações), §6 (mostrar o estrago, câmera criativa) e §7
(balões no meio, sem cobrir o que importa).

## Quando entra no fluxo
`/tema` → `/roteiro` (aprovado) → **`/direcao`** → `/clipes` e `/animacao` (seguem o mapa) → `/editar` (prévia) →
**`/direcao --prancha`** (os 3 conferem) → dono vê a prévia → render.

## Passo 1: preparar (Claude)
Ler: `projetos/<p>/roteiro` aprovado, `edicao/direcao_criativa.md`, `edicao/reclamacoes.md` (começar sempre por ele),
`edicao/manual_3d.md` §3–§5, `edicao/retencao_storyboard.md` §0, `edicao/clima_temas.md`. Dividir o roteiro em cenas
(fala + tempo aproximado).

## Passo 2: os 3 diretores, em paralelo (Agent, 3 chamadas na MESMA resposta)
Cada um recebe: o roteiro em cenas, o tema, o estilo provável, a SUA seção de `direcao_criativa.md`, as reclamações
#35–#41 e o pedido abaixo. Cada um devolve, por cena: **2–3 ideias**, a escolhida e o porquê (qual princípio), e os
**riscos** do seu olhar.
- **Diretor de Cena:** emoção e primeiro olhar de cada cena; ideia de imagem mais surpreendente/engraçada; gancho =
  quadro mais forte; planos que avançam; onde a ação cai na palavra; onde (se) entra marcação; texto na tela uma vez;
  como o fim puxa o gancho sem repetir a imagem.
- **Diretor de Arte (personagens):** quem aparece, cara de quem é (sátira/meme), pose, roupa e objeto do papel, apoio
  (onde pisa/senta), reação depois de cada resposta, acessórios que podem bugar e como conferir.
- **Diretor de Arte (cenário e cena):** o lugar real, 3–6 elementos, o que tem no fundo, escala, luz/cor, área segura,
  onde "Viitu Shorts" aparece com sentido, estilo (real livre × 3D brinquedo × 3D realista) e de onde vem cada imagem
  (só fonte livre: Pexels/Pixabay/Commons/3D nosso).

## Passo 3: juntar num mapa só (Claude)
Resolver conflitos entre os três (ex.: a cena pede close, o cenário pede plano aberto → escolher pela emoção da cena e
anotar). Salvar `projetos/<p>/direcao.md` com a tabela do `direcao_criativa.md` (cena · fala · emoção · o que se vê ·
personagem · lugar e fundo · câmera · texto na tela · marca) + **quebras** + **riscos**.

## Passo 4: mostrar ao dono (1 mensagem, pelo celular)
Lista curta por cena, em linguagem simples (sem a tabela técnica): "Cena 1 (0–2 s): [o que se vê] — sensação: [x]".
No fim: quebras de princípio e onde aparece o nome do canal. Pedir "ok" ou ajuste. Nada de buscar clipe nem fazer 3D
antes do ok. Terminar com o próximo comando: `/clipes` (e `/animacao` onde o mapa pede 3D).

## `/direcao --prancha` (depois da prévia, antes do dono)
Os 3 diretores (Agent, em paralelo) olham a prancha da prévia (`viitu.pipeline previa` → pranchas) e o `direcao.md`:
cada um responde por cena "✅" ou "❌ + o que corrigir" nos SEUS itens (cena: emoção/olhar/tempo/marcação/texto;
personagens: apoio/cara/acessório em movimento/reação; cenário: lugar/fundo/escala/marca/área segura). Corrigir os ❌,
gerar a prévia de novo e só então mostrar ao dono. Lição nova → Diário do `manual_3d.md` ou princípio novo via /conselho.

## REGRA DO DONO 15/12 (vd051, BÍBLIA §0i) — SUJEITO NA TELA
O mapa de direção abre com a linha **SUJEITO**: quem/o quê é, de onde vem a imagem dele (real livre · personagem 3D) e em quais cenas aparece (gancho obrigatório, ≥ 40%). Cena de apoio diz a EMOÇÃO que segura. O diretor de Cena barra o mapa que mostra o tema só por imagem genérica ou por figurante de banco.
