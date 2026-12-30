"""Peças prontas para montar o cenas.json do formato único `cena_real` (repaginada, dono 29/12): cada projeto só diz as cenas.

Uso (projetos/<p>/gera_cenas.py):
    from viitu.cena_real import cena, som, salvar
    cenas = [cena("Esse cara", "mortal.mp4", 0.1, [.5, .3], 1.2, "GANCHO", "espanto", "REAL: …", "AÇÃO: … (centro = …)"), …]
    salvar("vd085", cenas, musica="acao/…mp3", …)
"""
from __future__ import annotations

import glob
import json
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONFERIDO = "cada clipe olhado quadro a quadro: tomada contínua, sem corte dentro do trecho, sem texto de terceiro no quadro"


def efeito(trecho: str) -> str:
    """Caminho do primeiro som da biblioteca cujo nome contém o trecho."""
    achados = [x for x in sorted(glob.glob("biblioteca_sfx/*/*", root_dir=RAIZ)) if trecho in x and "_proibidos" not in x]
    if not achados:
        raise SystemExit(f"som não encontrado na biblioteca: {trecho}")
    return achados[0]


def som(trecho: str, db: float, dur: float, desc: str, em: str, no_clipe: float) -> list[dict]:
    return [{"arquivo": efeito(trecho), "db": db, "dur": dur, "desc": desc, "em": em, "no_clipe": no_clipe}]


def cena(em, clipe, inicio, alvo, zoom, parte, sensacao, funcao, enquadramento, ambiente="vento_calmo", **extra) -> dict:
    """zoom = nível de partida; a cena sempre fecha 0,13 a mais (movimento)."""
    d = {"em": em, "clipe": clipe, "inicio": inicio, "alvo": alvo, "zoom": [zoom, round(zoom + .13, 2)], "_parte": parte,
         "_sensacao": sensacao, "_funcao": funcao, "_enquadramento": enquadramento, "foley": ambiente, "som_original": False,
         "revisao": "manual", "_sujeito": True, "trecho_conferido": CONFERIDO}
    d.update(extra)
    return d


def _conferir(projeto: str, cenas: list[dict]) -> None:
    """vd085 (30/12): som marcado antes do começo da cena e clipe mais curto que a cena só paravam na 4ª etapa da prévia (3 min)."""
    from .editar import achar_palavra
    pasta = RAIZ / "projetos" / projeto
    pal, i, t = json.loads((pasta / "palavras.json").read_text(encoding="utf-8")), 0, []
    for c in cenas:
        i = achar_palavra(pal, c["em"], i)
        t.append(pal[i]["inicio"] if t else 0.0)
    for c, a, b in zip(cenas, t, t[1:] + [pal[-1]["fim"]]):
        v, vel = pasta / "clipes" / c["clipe"], c.get("velocidade", 1.0)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                                   capture_output=True, text=True).stdout or 0)
        if c["inicio"] + (b - a) * vel > dur + .02:
            print(f"❌ {c['clipe']}: precisa de {c['inicio'] + (b - a) * vel:.2f}s e tem {dur:.2f}s")
        for e in c.get("sfx_cena", []):
            if not c["inicio"] <= e["no_clipe"] < c["inicio"] + (b - a) * vel - .03:
                print(f"❌ som em {c['clipe']}: {e['no_clipe']}s fora de {c['inicio']:.2f}–{c['inicio'] + (b - a) * vel:.2f}s")


def salvar(projeto: str, cenas: list[dict], *, link: str, views: int, musica: str, cta_em: str, cta_tipo: str, anterior: str,
           impacto: str, destaques: list[str], sujeito: str, fonte: str, creditos: str, revisao: str, manter: list[str],
           whoosh_em: list[str], musica_db: float = -11, musica_grave: float = -6, sfx_db: float = 2,
           apoio: tuple[str, ...] = (), **extra) -> None:
    brutos = list(dict.fromkeys(c["clipe"] for c in cenas if c["clipe"] not in apoio))
    cfg = {"formato": "cena_real", "fonte_viral": {"link": link, "views": views}, "impacto_em": [impacto],
           "destaques": destaques, "musica": f"jogo_antigo/{musica}",
           "cta": {"em": cta_em, "texto": "💬 COMENTA" if cta_tipo == "pergunta" else "🔔 SE INSCREVE"},
           "cta_tipo": cta_tipo, "video_anterior": anterior, "sujeito": {"nome": sujeito, "tipo": "pessoa"},
           "sujeito_real_fonte": fonte, "bruto_livre": brutos,
           "sem_3d": "formato cena_real (repaginada, dono 29/12): só imagem real", "revisao_pt_ok": revisao,
           "creditos_descricao": creditos,
           "excecao_dono": {"bruto_de_terceiro": "BÍBLIA §0j ampliada 20/12: brutos virais crus do TikTok, transformados; "
                                                 "áudio original desligado; crédito na descrição"},
           "visual_v2": True, "estetica": "exagero_limpo", "baloes": [],
           "som_v2": {"musica_alvo_db": musica_db, "musica_grave_db": musica_grave, "whoosh_em": whoosh_em,
                      "sfx_passa_baixa": 6500, "sfx_manter": manter, "sfx_3d": [], "sfx_db": sfx_db,
                      "transicao": {"sons": ["pop_macio", "clique_seco"], "repete": 3, "db": -11}}, "cenas": cenas}
    cfg.update(extra)
    (RAIZ / "projetos" / projeto / "cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
    _conferir(projeto, cenas)
    print(f"{projeto}: {len(cenas)} cenas, {sum(c['_sujeito'] for c in cenas)} com a pessoa")
