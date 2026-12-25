"""25/12 (dono: "prefiro o exagero limpo, pode trocar o som dos 7… os 7 com exagero limpo também"): cria a versão _v2 dos vídeos já agendados,
com o som da ponte (som_v2), a letra branca com câmera (visual_v2) e a estética exagero_limpo. Roteiro, voz, clipes, título e capa não mudam.
Uso: python3 projetos/refazer_exagero_limpo.py"""
import json, os, re, shutil
from pathlib import Path
P = Path(__file__).resolve().parent
MISTERIO = "Música: mistério, ElevenLabs."
V = {
 "vd058_arraia": ("subida_1", ["wave_crest@1,7,12"], [], ["Não é", "O truque"], 3),
 "vd062_duas_bombas": ("subida_2", ["explosao_abafada@1"], ["raio:b2", "hiroshima:b2", "janela:b1"], ["Ele estava", "Só que", "Sobreviveu de"], 3),
 "vd065_botijao": ("misterio_123bpm", ["flames_igniting@1,7"], ["plugue:b3", "cozinha:b1"], ["Lá dentro", "Mas tem", "Pegou fogo"], 3),
 "vd066_ponte_soldados": ("subida_1", ["soldiers_marching@1,9,18,30", "suspension_bridge_creaking@10,23", "cable_snapping@13", "heavy_water@14"], [],
                          ["Em 1831", "O nome", "Mas tem", "Ter o"], 2),
 "vd069_corda": ("subida_2", [], ["gancho:b1", "perna:b1", "descida:b1", "corte:b1", "fenda:b1"], ["No Peru", "Mas puxar", "E defendeu"], 3),
 "vd070_agua_oleo": ("misterio_123bpm", ["flames_igniting@1,7", "metal_pans@10"], [], ["A água", "Mas dá", "Cabeça fria"], 1),
}
for velho, (musica, manter, do3d, whoosh, db) in V.items():
    a, b = P / velho, P / f"{velho.split('_')[0]}_v2"
    b.mkdir(exist_ok=True)
    for f in ("palavras.json", "roteiro.md", "voz.mp3", "creditos.txt", "revisao_pt.md", "direcao.md", "capa.jpg", "kit_publicacao.txt"):
        if (a / f).exists():
            shutil.copy(a / f, b / f)
    if not (b / "clipes").exists():
        shutil.copytree(a / "clipes", b / "clipes", copy_function=os.link)      # mesmo arquivo no disco, sem gastar espaço
    troca = lambda t: re.sub(r'Música: .*?\(CC[^)]*\)\.', MISTERIO, t)
    c = json.loads((a / "cenas.json").read_text(encoding="utf-8"))
    c["_versao"] = "v2 25/12: som da ponte + exagero limpo (dono 25/12); cenas, voz e texto iguais aos da v1"
    c["musica"] = f"misterio/{musica}.mp3"
    c["creditos_descricao"] = troca(c["creditos_descricao"])
    c.update(visual_v2=True, estetica="exagero_limpo", som_v2={
        "musica_alvo_db": -11, "whoosh_em": whoosh, "sfx_passa_baixa": 6500, "sfx_manter": manter, "sfx_3d": do3d, "sfx_db": db,
        "transicao": {"sons": ["pop_macio", "clique_seco"], "repete": 3, "db": -11}})
    (b / "cenas.json").write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8")
    for f in ("kit_publicacao.txt", "creditos.txt"):
        if (b / f).exists():
            (b / f).write_text(troca((b / f).read_text(encoding="utf-8")), encoding="utf-8")
    assert MISTERIO in c["creditos_descricao"] and MISTERIO in (b / "kit_publicacao.txt").read_text(encoding="utf-8"), velho
    print("ok", b.name)
