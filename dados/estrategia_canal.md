# Estratégia de profissionalização do canal — auditoria de 15/12/2026 (+ rotinas recorrentes)

**Desde 29/12 vale a repaginada (`dados/repaginada/LEIA.md`, BÍBLIA §0k): um formato só, 1 vídeo por dia. O rodízio e o teste de formatos abaixo são HISTÓRICO.**


Fontes: YouTube Analytics do canal (via vidIQ, 15/12), lista dos 80+ Shorts publicados (12/10–15/12), canais parecidos e estouros do vidIQ. Número só dessas fontes; o que é hipótese está marcado como HIPÓTESE.

## 1. Achado principal: o desempenho caiu quando o formato mudou
| Fase | Vídeos | Mediana de views | Vídeos ≥ 10 mil | Cara do vídeo |
|---|---|---|---|---|
| A — 12/10 a 05/11 (edição do dono) | 24 | 13,6 mil | 14 de 24 (58%) | flagrante/inusitado, clipe real, 10–22 s, reação e humor, título curto com emoji |
| B — 16/11 a 15/12 (pipeline atual) | 31 | 3,3 mil | 7 de 31 (23%) | explicação "motivo oculto", 3D brinquedo + clipes livres, 17–46 s |
- Exceção da fase B: Stuka 121 mil (único > 30 mil), cadeira 28,7 mil, bombeiro 10,6 mil, Terra 8,7 mil. Sem o Stuka a média da B é 5,6 mil.
- HIPÓTESE (não provada): a queda vem de uma mistura de (a) formato/estilo, (b) tema (flagrante de apelo amplo × engenharia de nicho), (c) clipes de terceiros da fase A (alcance maior, mas risco de direitos), (d) vídeos de 40+ s (os 4 de 36–46 s ficaram abaixo da mediana), (e) o algoritmo ter esfriado o canal. Uma amostra só não separa isso → por isso o teste controlado.
- Inscrito por 1.000 views: A tem casos fortes (joia na chuva 13, ovo 7, lagarto 5); B ficou em ~1 (Stuka 0,5). Views sem inscrito não constroem canal.

## 2. Outros achados
- 95% das views vêm do feed de Shorts → o que decide é o 1º quadro + 1ª frase (já era regra) e a retenção. Busca 3,6% (+38%).
- Público 25–44 anos 47% e 13–17 anos 22%; 68% homens; horário de atividade dos inscritos: domingo/segunda 18h–21h (amostra pequena).
- Canais PT de engenharia/"como funciona" que estouram (vidIQ, 3 meses, < 100 mil inscritos): quase todos com 1:00 a 2:30 min, série "Você construiu um…", gancho de pergunta/“segredo”. HIPÓTESE: Short de explicação mais longo (45–70 s) pode render mais que 20 s nesse nicho. Contraponto do nosso canal: os 4 vídeos de 36–46 s da fase B foram fracos (mas eram o formato antigo e sem o gancho atual).
- Concorrentes: 12 canais parecidos agora rastreados no vidIQ (IGOR CURIOSO, Korvashi, Biel Labs, Que Loucura, Injeção de Curiosidades, Matths Shorts, Mattos, Feijoca, Nicko, ARQUIVO 47, Fafas98, MK Shorts). São generalistas de curiosidade (crescem 100–490% em 30 dias com 1–7 mil inscritos); nenhum é "engenharia explicada em 3D". Para a nossa linha, olhar também os de engenharia do vidIQ (ex.: M Curiosidade, Vini Dalcantoni, Além do concreto).

## 3. Experimento de formatos (PROPOSTA — depende do "pode" do dono; muda o fluxo, vai ao /conselho antes de valer)
Regra de ouro: 1 variável por vez, mínimo 3 vídeos por formato, tema "nota UAU" parecida, mesmo horário. Comparar por mediana de views em 7 dias, retenção média (% visto), inscritos por 1.000 views e compartilhamentos.
- F1 (controle): explicação 3D "motivo oculto", ~20 s (o que fazemos hoje).
- F2: flagrante real livre (Pexels/Pixabay/Commons), 10–15 s, narração humorada, sem 3D (resgata a fase A sem clipe de terceiro).
- F3: história de pessoa 20–25 s (Aikins, Belenko, Roy Sullivan, Onoda).
- F4: explicação longa 45–60 s ("Você construiu um…" / passo a passo), mesmo 3D.
Rodízio: 4 formatos × 3 vídeos = 12 dias. Decisão ao fim: manter, trocar ou mesclar. Registrar em `dados/experimentos.md`.

## 3b. A RÉGUA (25/12): como o projeto sabe o que é bom e ruim
Pedido do dono: "falta um viés… algo maleável, preenchido durante o workflow, que nunca esqueça". O ciclo:
1. **Tema → roteiro → cenas:** o Claude responde a ficha do vídeo (`python3 -m viitu.regua responder …`). Sem ela a montagem barra (R24).
2. **Vídeo pronto:** nota de som no arquivo final (`viitu/nota_som.py`), dentro da entrega. Reprovou, não sai.
3. **O dono ouviu:** o que ele disse entra na ficha (`regua ouvido`), aprovando ou reclamando.
4. **3 dias no ar:** `viitu.placar` + `viitu.regua aprender` põem o resultado na ficha, sobem ou derrubam critérios e cobram a lição.
5. **O próximo vídeo** já nasce com a régua nova. Folha para ler: `dados/regua.md`.
Julgar qualquer vídeo: `python3 -m viitu.regua julgar <id>`, sempre na mesma ordem. Nicho: `python3 -m viitu.nicho`.

## 4. Rotinas recorrentes (agendadas aqui no projeto; usam os créditos do vidIQ)
1. **Pulso semanal** (segunda 08:43 Brasília, ~30 créditos): top vídeos dos últimos 7 dias contra a mediana, inscritos/1.000 views, retenção dos vídeos de 3–9 dias, novidade do YouTube/Shorts (busca na web), atualizar `dados/experimentos.md`, listar 3 decisões (manter/parar/mudar). **Placar (dono 24/12):** chamar as 3 consultas do cabeçalho de `viitu/placar.py` (15 créditos) e rodar `python3 -m viitu.placar`; dizer ao dono quem está em "Pedem continuação" e propor o tema. **Régua (25/12):** logo depois, `python3 -m viitu.regua aprender`, escrever a lição de cada ficha que ele cobrar, julgar os vídeos de 3 a 9 dias com `regua julgar` (para o mais fraco e o mais forte, pedir a curva: elapsedVideoTimeRatio × audienceWatchRatio) e contar ao dono, em 3 linhas, o que a régua mudou.
2. **Revisão mensal no reset dos créditos** (dia 15, 13:17 Brasília, ~120 créditos): auditoria completa, concorrentes e estouros do nicho, títulos e capas (nota e A/B), horário, progresso da parceria (YPP), balanço do formato, **base do nicho** (`vidiq_channel_videos` de 6 a 8 concorrentes, 5 créditos cada, e `python3 -m viitu.nicho`), apostas da régua que venceram, orçamento do mês, `/conselho --faxina` se houver contradição.
3. **Alertas de data**: 25/01/2027 (YPP muda em 01/02: 8 mil horas ou 20 milhões de views) e 31/12 (virada para 2 vídeos/dia a partir de 01/01).
Cada rotina termina avisando o dono em linguagem simples, com decisão pedida e próximo comando; mudança de regra só com o "sim" dele.

## 5. Dúvida do dono sobre os temas (1–2 mil de média)
Diagnóstico: o problema não parece ser a qualidade do tema (temas validados lá fora com milhões de views), e sim (i) formato, (ii) apelo amplo do tema/abordagem (flagrante > engenharia de nicho para o feed), (iii) conversão em inscrito. O experimento da seção 3 separa isso. Até lá, escolher temas com nota UAU alta E gente em risco/reação nos 2 primeiros segundos (como bombeiro, cadeira, Stuka).

## 6. Rotinas criadas em 15/12 (ids)
- Pulso semanal (segundas 08:43 Brasília): trig_01XigxtQLzu27S3YwMR1RPFY — 1ª vez 21/12.
- Revisão mensal no reset dos créditos (dia 15, 13:17 Brasília, jan–nov; a de dez/2027 recriar): trig_01AjReKeBADyPatTMVrkqhzT — 1ª vez 15/01/2027. A de hoje foi esta auditoria.
- Alerta parceria 25/01/2027: trig_01SmmtRt9H8tFY6KvcAYw2bV · Virada para 2 vídeos/dia 31/12: trig_01XYu8fzuN3Ju8aJaTB7tGKr.

## Fila de trabalho (dono, 02/01/2027)
1. **Viitu Shorts programado até 15/01** (volta do crédito do vidIQ; a voz volta em 14/01): faltam 8 vídeos, 08 a 15/01, um por dia, 06h. O /tema que estava marcado para segunda 04/01 foi adiantado para hoje.
2. **Fulano:** reserva de vídeos prontos (voz: cabem uns 3 até 14/01, depois de separar ~3.100 letras para os 8 do Viitu).
3. **Canal do Bichos da Vó:** nome novo + modelar só o Say3D (`canal_novo/LEIA.md`).
