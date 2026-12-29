---
name: tema
description: Acha e recomenda 3 cenas reais virais para os próximos vídeos do Viitu Shorts, com números lidos na fonte. Use quando o usuário digitar /tema, pedir "tema de hoje", "tema para sexta" etc.
---

# /tema — a cena vem primeiro (repaginada, dono 29/12, BÍBLIA §0k)
Ler antes: `CLAUDE.md` (A REPAGINADA) · `dados/regua.md` · `dados/onda/LEIA.md` · os últimos 10 de `dados/temas_feitos.md`.
O canal conta **gente de verdade fazendo o que parece impossível, e o truque por trás**. O tema não é um assunto: é um CLIPE.

## Passos
1. **Irmãos primeiro.** Algum vídeo nosso passou de 5,5 mil views (3× o normal)? Os próximos 5 são irmãos dele: outra pessoa, outra
   proeza do mesmo tipo. Ver `dados/desempenho.md` e `python3 -m viitu.regua julgar <id>`.
   **Faixa rápida (teste de 5 vídeos, até 2 por semana — BÍBLIA §0k):** `python3 -m viitu.faixa_rapida` mostra quem estourou no Brasil nos últimos 3 dias.
   Só conta cena real narrada com uma pessoa fazendo o que parece impossível. Achou → buscar OUTRA cena do mesmo tipo de proeza no passo 2, produzir em até
   3 dias e registrar: `python3 -m viitu.faixa_rapida usar <projeto> <link>`. Nada serviu → seguir normal, sem forçar.
2. **Garimpar a cena no TikTok** (`vidiq_instagram_tiktok_outlier_search`, 5 créditos cada; no máximo 2 por dia): termos em inglês e espanhol de
   ofício, força, equilíbrio, conserto, obra, mar, fazenda, fogo, altura. Fica o que tem **≥ 3 milhões** e é CRU (sem narração, montagem ou texto
   grande de outro criador). Baixar com `yt-dlp` em pasta própria do projeto e OLHAR quadro a quadro.
3. **Prova de cena** (precisa dos 5 "sim"; escrever a resposta de cada uma):
   1. dá para entender em 1 segundo, sem som, que uma PESSOA está fazendo algo absurdo?
   2. a ação acontece no 1º quadro que eu vou usar?
   3. dá vontade de falar "mentira!" e mandar para alguém?
   4. existe um TRUQUE por trás, com fonte para confirmar?
   5. sobram ≥ 8 momentos diferentes (a mesma cena ou outras da mesma pessoa/proeza) para 15 a 25 s?
4. **Já existe no Brasil?** 3 buscas em português. A MESMA cena já postada por canal brasileiro com ≥ 300 mil → sai. (Copiar o assunto que já
   estourou aqui não rendeu: 16% passaram de 3×, contra 19% dos vídeos comuns.)
5. **Provar e contar:** `python3 -m viitu.provar <link> --papel bruto` e copiar a linha. Fatos com página aberta e lida.
6. **Época só desempata** (verão, praia, chuva, Carnaval). Fora: famoso, fofoca, esporte do momento, notícia de um dia.

## Resposta (curta, para celular)
```
1️⃣ <A PESSOA + o absurdo, em uma frase>
• Cena: <views lidas> no TikTok — <link>
• Truque: <1 linha>
• No Brasil: ninguém postou / fraco
• 1ª frase do vídeo: "<…>"
2️⃣ …  3️⃣ …
👉 Vou de 1. Se preferir outra, fala o número.
```
Registrar a escolhida em `dados/temas_feitos.md`, abrir a ficha (`python3 -m viitu.regua responder <p> gente 2 "por quê"`), commit e push.
Próximo comando: `/roteiro`.

## Regras que continuam
- Nunca inventar número: todo número sai do script ou da página lida.
- 1 vídeo por dia. Título = a pessoa e o absurdo ("O cara que…", "Ele levantou… sozinho"), nunca "Por que…" como padrão.
- Continuação de quem estourou: sem chamada de "parte 2"; o `cenas.json` leva `"continuacao_de": "<id>"`.
