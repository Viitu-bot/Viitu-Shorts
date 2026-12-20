import sys, json, time, pathlib
sys.path.insert(0, "/home/user/Viitu-Shorts")
from viitu.assistir import perguntar
P = """Você é um editor de YouTube Shorts estudando o FORMATO deste vídeo do canal brasileiro "A vida é uma maravilha".
Assista inteiro e responda SÓ em JSON, em português do Brasil:
{
 "formato": "lista_topN" | "processo_um_bruto" | "achado_tematico_varios_clipes" | "explicacao_um_clipe" | "historia_pessoa" | "outro",
 "porque_desse_formato": "1 frase",
 "n_fontes_diferentes": número de filmagens de ORIGEM diferente (outra câmera, outro lugar, outra qualidade/marca d'água),
 "n_itens_ou_etapas": número de itens (lista) ou etapas (processo) mostrados,
 "gancho_frase": "a 1ª frase falada, exata",
 "gancho_imagem": "o que aparece no 1º segundo",
 "estrutura": "as batidas em sequência, curtas, com MM:SS (ex.: 00:00 gancho → 00:04 etapa 1 → ...)",
 "como_explica_o_processo": "como a narração acompanha cada etapa (se houver)",
 "narracao": "tipo de voz (humana/IA), tom, ritmo, gírias",
 "texto_na_tela": "legenda/títulos na tela, estilo",
 "musica_som": "trilha e efeitos",
 "corte_medio_s": duração média de cada plano em segundos,
 "final": "como termina (loop, pergunta, CTA, corte seco) e a última frase",
 "cta": "pedido de inscrição/comentário, se houver, exato",
 "duracao_s": número
}
Definições: lista_topN = vários itens independentes numerados ou em sequência (ex.: 3 invenções, 5 lugares).
processo_um_bruto = um vídeo-fonte principal mostrando várias etapas de como algo é feito, cortado e explicado.
achado_tematico_varios_clipes = um tema forte montado com clipes de várias origens (não é lista numerada).
explicacao_um_clipe = um único acontecimento/objeto explicado. historia_pessoa = a história de alguém."""
saida = pathlib.Path(sys.argv[1]); ids = sys.argv[2:]
for vid in ids:
    f = saida / f"{vid}.json"
    if f.exists(): continue
    try:
        t = perguntar(f"https://www.youtube.com/watch?v={vid}", P)
        f.write_text(t, encoding="utf-8"); print("ok", vid, flush=True)
    except SystemExit as e:
        print("ERRO", vid, e, flush=True)
    time.sleep(4)
