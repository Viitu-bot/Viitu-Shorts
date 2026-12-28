# Biblioteca de sons do Viitu (público adulto 25+) — organizada em 24/11
Os arquivos aqui são ATALHOS para `assets/` (o código continua lendo de lá; nada duplicado). Som novo baixado: salvar
na pasta certa daqui com nome em inglês descritivo (ex.: `sub_drop_short.mp3`) e conferir com
`earshot match <arquivo> "<o que deve soar>"` — só entra se der strong/plausible.

| pasta | para quê | quando | hoje |
|---|---|---|---|
| 01_gancho_impacto | riser curto, sub-drop, impacto cinematográfico sutil | SÓ nos 2 primeiros segundos ou na revelação | 5 |
| 02_transicoes_sutis | whoosh suave, corte de ar seco | TODA troca de cena, alternando suave/rápido/grave (dono 27/11) | 4 |
| 03_foley_textura | sons reais e táteis (clique, câmera, relógio, máquina, água, motor) | o que aparece na tela | 52 |
| 04_trilhas_fundo | instrumental leve de curiosidade/investigação/tensão moderada, sem batida pesada | (antiga; trilha atual = biblioteca de jogo antigo) o vídeo todo, −16 na mixagem | 6 |
| 05_ambiencia | SOM DO LUGAR em loop (oficina, fábrica, feira, rua, cozinha, escritório, obra, chuva, floresta, vento) — dono 27/11 | fundo de TODA cena (`"foley": "<nome do arquivo>"`), entra antes da biblioteca Sonniss | 10 |
| _proibidos | pop agudo, scratch de DJ, ukulele alegre, phonk/techno/lo-fi com batida, música infantil | nunca | 8 |

**Tempo do som (dono 26/11, vd018):** o som de algo que a narração NOMEIA (sirene, motor, tiro) entra NA palavra (ou
quando o objeto aparece), nunca antes — e nunca cobre a palavra anterior. Na dúvida, começar no ápice da imagem.

Regras: sem desenho animado, meme, boing, buzina, risada ou pop agudo · máx. 1 efeito de AÇÃO a cada 3 s (whoosh, ambiência e foley não contam) · efeitos −10 a −5 dB e trilha −16 na
mixagem (valores vigentes em `edicao/especificacao.json`; automático em `viitu/som_final.py`).

## LISTA DE GARIMPO (termos exatos em inglês — Freesound.org e Pixabay.com/sound-effects, licença CC0/Pixabay)
Faltam principalmente sons de gancho limpos e trilhas sem batida.
- **01_gancho_impacto:** `sub drop` · `cinematic sub boom` · `low impact hit cinematic` · `short riser 2 seconds` ·
  `reverse cymbal short` · `braam short` · `tension hit subtle` · `deep thud trailer`
- **02_transicoes_sutis:** `soft whoosh` · `subtle swish` · `air swipe short` · `transition whoosh soft` · `cloth swish` ·
  `paper swipe`
- **03_foley_textura:** `camera shutter dslr` · `metal click` · `mechanical switch click` · `clock ticking close` ·
  `page turn` · `paper rustle` · `keyboard typing mechanical` · `industrial machine hum` · `room tone office` ·
  `water drip close` · `zipper close` · `coin drop table`
- **04_trilhas_fundo:** `documentary curiosity ambient` · `investigation suspense underscore` · `mystery ambient pad` ·
  `light tension background no drums` · `minimal piano curious` · `science documentary background`
Filtro ao baixar: duração curta (efeito ≤ 2 s), sem voz, sem logo de marca d'água sonora.

## Sons CC0 (24/11) — `cc0_*`
45 sons CC0 do pacote do Barty-Bart/motion-graphics (Freesound/Kenney, CC0 = uso livre, sem crédito) em `assets/sfx/cc0/`;
só os 16 aprovados no ouvido (earshot "strong") entraram aqui com prefixo `cc0_`. Autor/fonte de cada um em
`assets/sfx/cc0/catalogo.json`. Licenças aceitas no canal: CC0 e Mixkit Free (nunca CC-BY-NC).
Timing (mesmo pacote): whoosh começa 2 quadros ANTES do corte; o riser TERMINA no impacto da revelação.

## Imersão (dono 27/11, vd021: "faltou atenção nos efeitos… o foley, a ambientação… toda aquela imersão")
Todo vídeo tem as 3 camadas, conferidas na decupagem:
1. **Ambiência** (05_ambiencia) em ≥ 70% das cenas — o lugar soa (oficina na serra, feira na demonstração…). **Só TOM DE LUGAR calmo e contínuo, a −26 sob a voz (reclamação #47, 20/12: a 'oficina' era uma furadeira e virou 'zoeira de fundo')** — ferramenta, máquina em ação, rajada, buzina ou carro passando é EFEITO pontual (03/01), nunca fundo; o `viitu.ouvir` barra ambiência que soa assim (`vento_alto`, `vento_gelado`, `rua_cidade`, `rodovia` estão barradas: usar `vento_calmo`, `feira`…).
2. **Foley do que aparece** (03_foley_textura) — a coisa na tela faz barulho NA palavra/no ápice: motor da serra ligada
   (`serra_ligada`), a lâmina afundando (`lamina_afunda_mesa`), batida seca (`batida_seca_madeira`), freio (`freio_serra_clack`).
3. **Transição** (02_transicoes_sutis) em TODA troca: `whoosh_rapido` (cena de ação), `whoosh_grave` (antes da revelação),
   `swish_pano` (movimento de braço), `cc0_whoosh_fs830856` (suave padrão).
Sons novos de 27/11 gerados na ElevenLabs e aprovados no earshot (strong; `batida_seca_madeira` plausible). Recusados no
ouvido e NÃO usar: "whoosh suave" gerado (soou como pancada), "plateia espantada" (soou como aplauso/risada).

## Estilo novo em teste (dono 22/12, `som_v2` no cenas.json)
`02_transicoes_sutis/pop_macio.mp3` (pop grave, ouvido: "bubble pop" 467 Hz) e `clique_seco.mp3` (ouvido: "soft click"):
nas trocas de imagem, pop 3x e clique 3x, alternando. Gerados na ElevenLabs.

**Bichos da Vó — galinheiro (28/12):** `galinha_cacarejo_curto` e `galinhas_conversando` (Faunethic, aldeia nas Filipinas), `pintinho_piando` (Mechanical Wave, Farm Animals) e `martelo_prego` (Soundopolis) são gravações reais do pacote Sonniss GDC (livre de royalties); `bicada_madeira` é a batida seca de madeira em dois toques. As versões geradas foram apagadas: não passaram no ouvido.

**Bichos da Vó — beija-flor (28/12):** gravações reais do pacote Sonniss GDC (livre, uso comercial, sem crédito): `coracao_batida` (1 batida, o "tum-tum"), `pa_terra_1`/`pa_terra_2`, `espadas_tres`/`espada_uma`, `telefone_antigo`, `gelo_formando`, `gelo_quebrando`. Passarinho: `passarinho_asas` e `passarinho_pio` são a asa da galinha e o pio do pintinho mais agudos (os gerados não passaram no ouvido). Gerados na ElevenLabs: `gen_assobio_chamando`, `gen_borrifador`. Conferidos no ouvido.

**Bichos da Vó — relatório do gato (28/12):** gravações reais do pacote Sonniss GDC (livre, uso comercial, sem crédito): `gato_miado_real`, `gato_miado_pedindo`, `gato_miado_curtinho` (usar estes no lugar do miado gerado), `lapis_escrevendo`, `pagina_virando`, `geladeira_abrindo`, `chuveiro_ligado`.
**Bichos da Vó — hamster (28/12):** mesmas condições, do Sonniss GDC: `cavando` (terra e papel remexidos), `papel_remexendo`, `papel_amassando`, `sementes_caindo`, `sementes_tigela`, `ratinho_guincho` (agudo: só baixinho e uma vez), `pipoca_mao`.
