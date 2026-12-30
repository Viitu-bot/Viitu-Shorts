# Manual de retenção — por que alguém continua assistindo

Criado em 22/12 a pedido do dono (reclamação #49): "eu quero que você saiba o que é um vídeo com potencial de retenção".
**Quando usar:** no `/roteiro`, no `/direcao`, no `/clipes` e antes de mostrar qualquer prévia.
Marcação: **[pesquisa]** = tem estudo por trás (nenhum foi feito com Shorts em específico) · **[observado]** = visto em canal
de referência · **[canal]** = escolha nossa, ainda a testar. Nada aqui é garantia de views.

## 1. Os 5 motores que seguram a pessoa

1. **Mudança chama o olho, mas cada mudança precisa trazer informação.** O cérebro se volta sozinho para o que muda
   (corte, movimento, som novo) e tem capacidade limitada: mudança demais com informação demais faz a pessoa perder o que
   foi dito. [pesquisa: LC4MP, Annie Lang — https://en.wikipedia.org/wiki/LC4MP]
   → Corte/zoom/balão só quando acrescenta algo. No pico da explicação, menos efeito.
2. **Pergunta em aberto.** A pessoa fica para saber o fim. [pesquisa: "lacuna de informação", Loewenstein 1994]
   → Sempre existe uma pergunta sem resposta na tela ou na fala.
3. **Emoção que agita segura e faz mandar.** Espanto, riso, medo/tensão e indignação espalham mais que tristeza ou
   calmaria. [pesquisa: Berger & Milkman 2012 (compartilhamento) — https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf]
4. **Graça = algo dá errado sem ninguém se machucar.** [pesquisa: "violação benigna", McGraw e Warren —
   https://leeds-faculty.colorado.edu/mcgrawp/pdf/warren.mcgraw.2016a.pdf]
   → Tombo, susto, gambiarra, bicho folgado. Nunca ferimento, nunca criança em perigo.
5. **Variar a sensação** (o "biscoito recheado" do dono): o mesmo tipo de estímulo repetido vira piloto automático.
   [canal — nenhum estudo achado mede isso em vídeo curto; trava R21]

## 2. Cardápio de sensações (cada cena tem UMA, escrita em `_sensacao`)

| Sensação | O que precisa estar na tela | Exemplo nosso |
|---|---|---|
| Frio na barriga | altura, quase caiu, quase bateu, trem vindo na câmera | ponte no ápice do balanço |
| Espanto | tamanho, quantidade, algo "impossível" | pepita de 2 kg na mão |
| Riso | tombo inofensivo, reação exagerada, bicho | pessoa no celular voando por cima da vala |
| Curiosidade | objeto estranho de perto, ação pela metade | ovo de ouro + "saiu de onde?" |
| Satisfação | processo encaixando, limpando, derretendo, despejando | ouro virando líquido |
| Alívio | escapou, deu certo, sorriso | turista rindo depois do trem passar |
| Perigo | fogo, fumaça, ácido, máquina pesada | banho de ácido soltando vapor |
| Identificação | objeto/situação que todo brasileiro tem em casa | gaveta de celular velho |

## 3. Ordem das sensações (a "receita")

- **Gancho (0–2 s):** o quadro MAIS forte do vídeo inteiro. Procurar no bruto o instante de maior movimento/perigo e
  começar nele, mesmo que na história ele aconteça depois. (dono 21/12, ponte)
- Nunca duas cenas seguidas com a mesma sensação.
- Depois de **frio na barriga ou perigo**, vem **riso ou alívio**; depois de explicação, vem espanto ou satisfação. [canal]
- A cada 6–10 s um **re-gancho**: pergunta nova, balão, virada ("mas…"). [canal]
- O segundo maior momento fica perto do fim; o fim puxa o gancho pela fala.
- Sem clipe repetido. Se precisar repetir: **espelhado + outro movimento de câmera**. (dono 21/12)

## 4. Nota do clipe (dar antes de usar)

0, 1 ou 2 em cada item; total 10.
1. Entende em 1 segundo, sem som.
2. Algo está acontecendo ou prestes a acontecer (não é "cartão-postal").
3. Tem gente/bicho reagindo, ou mão fazendo.
4. Movimento forte ou mudança de escala (de perto × de longe).
5. Surpresa: não é a imagem óbvia da palavra.

**7–10** forte · **4–6** só com reforço (zoom no detalhe, seta, balão) · **0–3** trocar.
Gancho precisa de **8 ou mais**. Anotar em `_nota` no `cenas.json`.

## 5. Frase comum + imagem forte = gancho

Para cada frase: **"que imagem transforma isso numa surpresa ou numa piada?"** (dono 22/12)
- "Ninguém precisou cavar um buraco" → alguém distraído voando por cima de um buraco (não a pedreira parada).
- "Uma tonelada de celular" → montanha de celular sendo despejada (não um celular na mesa).
- "Não tenta isso em casa" → gambiarra dando errado sem ferir ninguém.
Busca: procurar também por **humor e reação** ("funny fail", "cai no buraco"), não só pelo objeto da frase.

## 5b. Método de caça (dono 23/12, #50: "falta criatividade na escolha dos clipes")

1. **Universo do tema, antes de qualquer frase:** listar o mundo do assunto em 5 gavetas: **desejo** (o objeto novo e caro,
   bem de perto) · **montanha** (quantidade exagerada de verdade) · **destruição/satisfação** (triturar, derreter,
   despejar) · **gente** (reação, mão fazendo, tombo) · **perigo** (fogo, explosão, máquina grande).
2. **Classificar cada frase do roteiro:**
   - **Forte** (tem ação própria): a versão mais intensa dela, de perto e em movimento.
   - **Número ou tamanho:** mostrar a quantidade literal e exagerada ("tonelada de celular" = mar de celular, nunca sucata genérica).
   - **Parada** (ligação ou explicação sem imagem própria): puxar a imagem de maior impacto do universo, de sensação
     diferente das vizinhas (ex.: "o tesouro mora nesses" = iPhone de última geração de perto).
3. **3 ideias por frase fraca, de gavetas diferentes**, e procurar as 3:
   `python3 -m viitu.cacar caca.json <pasta>` (dezenas de candidatos por frase no Pexels e Pixabay) + busca no TikTok.
4. **Escolher olhando a prancha**, nunca pelo título. Vence a de maior nota que também muda a sensação.
5. **Limites:** a imagem continua ligada à frase e ao assunto (sujeito em ≥ 40% das cenas, trava R23) · nada de gente de
   banco posando cara de reação (#44) · vídeo de terceiro só TikTok, viral e sem edição de outro (BÍBLIA §0j).

## 6. Roteiro em corrente, mostrando a consequência

Modelo observado no Desmontando o Mundo (vídeo do mirante de vidro) [observado]:
**problema → MOSTRA dar errado → volta a fita (◀◀ + som) → conserto aparecendo → próximo problema.**

- Nunca pular do aviso para o conserto: primeiro a pessoa VÊ o estrago.
- Câmera criativa no estrago: entra pela janela junto com a água, cai junto com o personagem, vê de dentro. (dono 22/12)
- Depois de voltar a fita, o conserto se constrói na tela enquanto a voz explica, com etiqueta no que foi colocado.
- O personagem do canal sofre e reage (é a graça).
- Ex.: "Até a maré subir… [câmera entra pela janela com o mar; sala alagada] [◀◀] Então levanta a casa… [pernas crescem]".
- **Guardado, não perder (dono 29/12: "não queria perder o roteiro de corrente").** 1º texto de teste, de 22/12 (casa na praia, sem voz, sem pessoa real: hoje não cabe no formato `cena_real`):
  > Quer construir uma casa na praia? A areia fofa engole a parede. Então crava estaca até o chão duro. Só que a maresia enferruja o ferro por dentro. Troca por ferro de fibra de vidro. Beleza… até a maré subir. Aí a casa vai pro alto. Mas o vento quer levar o telhado, então amarra com cinta de metal. Falta a tartaruga: luz branca confunde os filhotes, então vai luz amarela. Pronto! Comenta o que eu esqueci, se você ainda
- **Situação em 30/12:** medido em 126 vídeos do nicho (`dados/repaginada/roteiros.md`): corrente é rara (6 de 126) e nenhum tipo de roteiro ganha sozinho; a cena escolhe. Corrente só quando o clipe cru MOSTRA 3 ou mais problemas. Regra de escolha aprovada pelo dono em 30/12: a pergunta que a cena causa sem som.

## 7. Balões (notícia, número, pergunta)

- **Onde:** no meio da tela, sem cobrir rosto/ação nem a legenda; o editor escolhe entre 3 alturas do meio. (dono 22/12)
- **Como:** entra com mola + som, balança de leve enquanto está lá, sai com animação + som. 2,5–3,5 s.
- **Quando:** a fala cita um fato/notícia/número; ou o clipe é fraco (nota 4–6). Cerca de 1 a cada 10–15 s. [canal]
- Título escrito por nós, com a fonte; sem logo nem cópia do site.

## 8. Som que acompanha (dono 22/12)

- Troca de imagem: **pop 3 vezes, depois clique 3 vezes**, alternando. Whoosh só quando muda o assunto.
- Balão: som na entrada e na saída. Voltar a fita: som de fita.
- Pop macio e curto, nunca estridente; tudo abaixo da voz.

## 9. Antes de mostrar ao dono

- [ ] O 1º quadro é o momento mais forte do vídeo? Nota ≥ 8?
- [ ] Alguma cena com nota ≤ 3? Alguma 4–6 sem reforço?
- [ ] Duas sensações iguais seguidas?
- [ ] Cada frase "comum" tem uma imagem que a transforma?
- [ ] Todo "dá errado" falado aparece dando errado?
- [ ] Balões no meio, sem cobrir o que importa?

## 10. Como aprender mais
Depois de cada lote publicado: olhar no Studio (print do dono) o ponto em que a curva cai, achar a cena e anotar aqui o
que era (sensação, nota). É o único dado do NOSSO público; vale mais que os estudos acima.
