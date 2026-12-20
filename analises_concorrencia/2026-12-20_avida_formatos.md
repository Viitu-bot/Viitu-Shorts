# Formatos d'A Vida é uma Maravilha — varredura 20/12/2026 (pedido do dono)

Pedido (dono 20/12): "deixar o formato dos vídeos mais parecido com o do canal A Vida é uma Maravilha… top 3… como são feitas as coisas (processo industrial, um vídeo bruto com vários processos, corta e explica)… tema muito forte que é um achado de vários clipes… A média do canal caiu bastante."

## Como foi medido
- **Views, duração e data:** YouTube Data API. Canal UCRZkFVV_U5ZclyClf9oux7Q: 564 mil inscritos, 480 vídeos, todos baixados em 20/12.
- **Formato de cada vídeo:** o Gemini assistiu 161 vídeos (`viitu.assistir`, prompt em `2026-12-20_avida_formatos/`) e devolveu formato, nº de fontes, nº de itens/etapas, gancho, estrutura com tempos, final, CTA, voz e corte médio.
  - Amostra: todos os 141 vídeos de 01/10 a 20/12, mais os 20 maiores de antes.
  - Dados brutos: `2026-12-20_avida_formatos/raiox_161_videos.json`.
- **Limites:**
  - A classificação é do Gemini, sem revisão humana vídeo a vídeo.
  - Lista e história de pessoa têm poucos vídeos (n=4 cada no período).
  - É correlação dentro de um canal grande, não prova de que o formato sozinho faz a view.

## 1. O que eles postam hoje (01/10–13/12: 133 vídeos com 7+ dias no ar)
| Formato | Vídeos | Mediana de views | ≥ 1 mi | Fontes por vídeo (mediana) | Duração (mediana) |
|---|---|---|---|---|---|
| **Processo de um bruto** | 41 | **1,67 mi** | 61% | 6 (1 bruto principal + apoio) | 72 s |
| **Achado temático (vários clipes)** | 50 | 414 mil | 36% | 12 | 68 s |
| Explicação de um clipe | 34 | 679 mil | 35% | 7 | 64 s |
| **Lista / top N** | 4 | **5,07 mi** | 75% | 13 | 101 s |
| História de pessoa | 4 | 4,08 mi | 75% | 7 | 64 s |

### Duração
- Desde outubro eles pararam de fazer vídeo curto: **todos os 133 têm mais de 45 s**.
  - 115 têm entre 61 e 90 s (mediana 723 mil).
  - 11 têm entre 91 e 180 s (mediana 2,59 mi).
- A duração mediana por mês subiu: 40 s em setembro, 69 s em outubro, 66 s em novembro, 78 s em dezembro. A mediana de views foi de 94 mil em setembro para 1,68 mi em outubro.
- Na amostra antiga (mai–nov, `hall_da_fama/canais/avidamaravilha.md`), os vídeos de 0–20 s tinham mediana de 24 mil, e os de 21–30 s, de 73 mil.

### Outros padrões
- **Final:** 100 de 141 terminam em corte seco logo depois do último fato. Nenhum termina em loop. 21 terminam com pergunta ao espectador.
- **CTA de inscrição/comentário:** só 13 de 141.
- **Voz:** de IA em 102 de 141, em tom de documentário rápido, quase sem gíria.
- **Seta/círculo vermelho no 1º quadro:** 62 de 141.
- **Corte médio:** cerca de 3 s por plano (nós usamos 1,5–2 s).
- **Postagem:** 2 por dia, às 12h e às 18h. As medianas são iguais (774 mil × 797 mil).
- **Descrição:** um parágrafo longo de fatos (nome técnico, ano, números), bom para a busca. Quase nunca dão crédito da imagem: só 6 de 141.

## 2. As receitas dos 3 formatos que o dono pediu

### A) PROCESSO DE UM BRUTO ("como é feito") — o melhor formato regular deles
- **Fonte:** UM vídeo bruto de um artesão, fábrica ou fazenda (muito da China e do Japão) que mostra o processo inteiro, cortado em 5–8 etapas, às vezes com 1–3 clipes de apoio.
- **Gancho:** a afirmação estranha mais o resultado.
  - "Esse cara descobriu um truque incomum para alimentar os patos de graça" (12,6 mi)
  - "Alguns dos bebês que você vê em filmes nunca foram reais, e é assim que eles são feitos" (13,8 mi)
  - "É assim que jogadores de handebol limpam as bolas" (14,6 mi)
- **Meio:** a narração ACOMPANHA cada etapa no tempo em que ela aparece e diz o PORQUÊ de cada uma, não só o que se vê. Uma etapa a cada 3–6 s.
- **Fim:** o produto pronto mais um porquê final de impacto ("Ração de graça, zero desperdício e um ciclo infinito"). Corte seco.
- **Exemplos recentes:**
  - «Esse doce é fino como papel 📜» 5,5 mi, 68 s
  - «O alimento mais duro do mundo é um peixe 🐟» 5,3 mi, 79 s
  - «Qual mancha sobrevive à lavanderia? 👕» 9,6 mi, 145 s
- **Para nós:** cabe direto na exceção BRUTO + EDIÇÃO (dono 17/12: 1 bruto viral e neutro do TikTok, áudio desligado, crédito). É o que o vd057 (rede de pesca) já começou a fazer, só que em 21 s.

### B) LISTA / TOP N ("top 3")
- **Fonte:** 1 clipe por item, de origens diferentes, com 12–25 fontes no total.
- **Gancho:** promete o conjunto e já mostra o item mais forte.
  - "Conheça as cinco montanhas da China que tiram a marra de qualquer um" (4,5 mi)
  - "Posso nadar aqui?" (10,4 mi)
- **Molde repetido em cada item:** a mesma frase-molde abre cada item, depois vem o porquê do item, de 7 a 18 s cada.
  - Exemplo: "Posso nadar aqui? Nunca!", seguido do perigo escondido daquele lugar.
- **Fim:** o último item é o mais forte, e o vídeo fecha em corte seco ou com uma pergunta ("Você usaria isso no seu quarto?").
- **Duração:** 71–180 s. Com 3 itens, dá cerca de 45–60 s.
- **Exemplos:**
  - «Posso nadar aqui? Nunca! ⚠️» 10,4 mi, 71 s
  - «4 gadgets japoneses que mudam sua vida 🇯🇵» 5,6 mi, 81 s
  - «Você subiria essas montanhas chinesas? 🧗» 4,5 mi, 122 s

### C) ACHADO TEMÁTICO (tema forte + vários clipes) — o que eles mais postam
- **Fonte:** 8–16 clipes de origens diferentes sobre UM assunto forte: drone, arquivo, TV, celular.
- **Gancho:** o número ou a consequência absurda.
  - "Desligar essa máquina é tão caro que os engenheiros deixam ela ligada pra sempre" (13,8 mi)
  - "Em 2007, Travis Pastrana pulou de um avião sem paraquedas" (23,2 mi)
- **Meio:** uma corrente de fatos surpreendentes (tamanho → consumo → custo), ou problema → solução antiga → solução nova.
- **Fim:** o último dado e corte seco.
- **Atenção:** é o formato que eles mais fazem, mas a MEDIANA é a mais baixa (414 mil). Quando o tema é fraco, fica em 45–64 mil ("A lente que gruda nos óculos só com água", "Essa lenha caseira é feita de jornal"). O sucesso depende de o tema ser UAU, que é o nosso `/tema`.
- **Exemplos:**
  - «O homem que pulou de avião sem paraquedas 🪂» 23,2 mi, 81 s
  - «Professores aprendem truque de segurança 🔒» 15,0 mi, 76 s
  - «Essa máquina nunca é desligada ⛏️» 13,8 mi, 69 s

## 3. A queda do nosso canal (YouTube Data API, 20/12)
| Fase | Vídeos | Mediana de views |
|---|---|---|
| A — dono editava clipes reais (12/10–05/11) | 24 | **13,6 mil** |
| B1 — 3D, 09/11–30/11 | 18 | 5,7 mil |
| B2 — 01/12–10/12 | 11 | 2,1 mil |
| B3 — 11/12–18/12 | 8 | 2,5 mil |

- Os 3 formatos fortes d'A Vida são de imagem REAL, sem 3D, como a fase A do dono.

## 4. Onde batem com regras do dono (a BÍBLIA só muda com o "sim" dele)
| A Vida faz | Nossa regra hoje | Fonte da regra |
|---|---|---|
| 61–90 s (até 180 s) | alvo ~20 s, máximo 25 s | dono 28/11, CLAUDE.md. O teste F4 já libera 45–60 s |
| final em corte seco, sem loop | loop narrativo obrigatório | dono 26/11 |
| quase sem CTA | CTA-ponte obrigatório | dono 28/11, BÍBLIA §0e |
| 6–25 fontes de terceiros, sem crédito | só imagem livre, ou 1 bruto viral do TikTok com crédito (exceção 17/12) | dono 05/12 e 17/12 |
| corte a cada ~3 s | corte a cada 2–3 s, com trocas de 1,5–2 s | travas R1/R9/R10 |

## 5. Proposta de teste (esperando o dono)
- **3 vídeos, 1 de cada formato:**
  1. PROCESSO (1 bruto do TikTok com 5–7 etapas)
  2. TOP 3 (3 itens, molde repetido)
  3. ACHADO TEMÁTICO (tema UAU + 8–12 clipes)
- **Fica o DNA:** voz Otto, legenda amarela, seta vermelha, música de jogo antigo, ding e humor de boteco.
- **Decisões do dono:** duração, final (loop/CTA ou corte seco) e uso de vários brutos do TikTok no mesmo vídeo.
- Depois do "sim": `/conselho` e registro em `dados/experimentos.md` (entram como F5 processo, F6 top 3 e F7 achado).
