"""RÉGUA DO CANAL (dono 25/12: "falta um viés pra você saber o que é ruim ou bom… algo maleável, preenchido durante o
workflow, que nunca esqueça").

Duas peças vivas:
  dados/regua.json           os critérios do que é bom e ruim AQUI, cada um com o nível de certeza. Muda com os resultados.
  projetos/<p>/ficha.json    as respostas de cada vídeo, preenchidas etapa por etapa, com o resultado e a lição no fim.

  python3 -m viitu.regua                                   mostra a régua (e grava dados/regua.md)
  python3 -m viitu.regua novo <p>                          abre a ficha do vídeo (o que dá para medir já entra sozinho)
  python3 -m viitu.regua responder <p> <critério> <0|1|2> "por quê"     0 = não · 1 = mais ou menos · 2 = sim
  python3 -m viitu.regua conferir <p> <tema|roteiro|cenas|som>          sai com erro se faltar resposta até essa etapa
  python3 -m viitu.regua ouvido <p> <aprovou|reclamou> "palavras do dono"
  python3 -m viitu.regua licao <p> "o que este vídeo ensinou"
  python3 -m viitu.regua julgar <id do YouTube | pedaço do título>      o veredito de um vídeo no ar, sempre na mesma ordem
  python3 -m viitu.regua aprender                          depois do viitu.placar: recalcula tudo e cobra as lições

Certeza: DADO = medido aqui, 8+ vídeos de cada lado e 1,5x de diferença · INDÍCIO = 5+ de cada lado e 1,2x, ou padrão do
nicho · APOSTA = ainda em teste · CAIU = medido com 8+ de cada lado e não separa (menos de 1,05x). As views são comparadas com os vídeos da MESMA ÉPOCA
(10 vizinhos no tempo), porque outubro inteiro foi melhor que dezembro.
"""
from __future__ import annotations

import json
import re
import statistics as st
import sys
from datetime import date, datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
REGUA, FOLHA = RAIZ / "dados" / "regua.json", RAIZ / "dados" / "regua.md"
PLACAR, NICHO = RAIZ / "dados" / "placar.json", RAIZ / "dados" / "nicho.json"
ETAPAS = ["tema", "roteiro", "cenas", "som"]
PESO = {"DADO": 3, "INDÍCIO": 2, "APOSTA": 1, "CAIU": 0}
DESDE = 63                                       # do vd063 em diante a ficha é obrigatória…
JA_PRONTOS = {65, 66, 69, 70, 73}                # …menos nestes, feitos e agendados em 24/12, antes da régua existir
MIN_DIAS = 3                                     # antes disso o vídeo ainda está rodando: não se julga


def ler(arq: Path, vazio):
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else vazio


def gravar(arq: Path, obj) -> None:
    arq.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def numero(p: str) -> int:
    m = re.match(r"vd(\d+)", p)
    return int(m.group(1)) if m else 0


def exige(p: str) -> bool:
    if ler(RAIZ / "projetos" / p / "cenas.json", {}).get("estetica"):      # refeito no estilo aprovado: entra na régua
        return True
    return numero(p) >= DESDE and numero(p) not in JA_PRONTOS


# ---------- os vídeos do canal, comparados com a própria época ----------
def videos() -> list[dict]:
    agora, out = datetime.now(timezone.utc), []
    for vid, v in ler(PLACAR, {}).items():
        if v.get("visibilidade") != "public" or not v.get("views") or not v.get("publicado"):
            continue
        pub = datetime.fromisoformat(v["publicado"].replace("Z", "+00:00"))
        if (agora - pub).days >= MIN_DIAS:
            out.append({**v, "id": vid, "pub": pub})
    out.sort(key=lambda v: v["pub"])
    for i, v in enumerate(out):
        a = max(0, min(i - 5, len(out) - 11))
        viz = [x["views"] for j, x in enumerate(out[a:a + 11], a) if j != i]
        v["rel"] = v["views"] / max(st.median(viz), 1) if viz else 1.0
    return out


def _gente(v: dict) -> bool:
    from viitu.nicho import assunto
    return assunto(v["titulo"]) in ("gente fazendo", "familia/crianca")


# o que dá para medir sozinho em todo vídeo já publicado: (lado bom, lado ruim); None = não entra na conta
MEDIDORES = {
    "assistido": lambda v: None if not v.get("retencao") else True if v["retencao"] >= 105 else False if v["retencao"] < 85 else None,
    "duracao": lambda v: None if not v.get("duracao") else v["duracao"] <= 19,
    "cenas3d": lambda v: None if v.get("cenas3d") is None else v["cenas3d"] <= 30,
    "gente": _gente,
    "passou_do_comeco": lambda v: None if not v.get("engajadas") else v["engajadas"] / v["views"] >= 0.55,
}


def medir_criterio(cid: str, V: list[dict], fichas: dict[str, dict]) -> dict | None:
    """Compara os vídeos com e sem o critério. Usa o medidor automático ou, se não houver, as respostas das fichas."""
    if cid in MEDIDORES:
        lado = [(v, MEDIDORES[cid](v)) for v in V]
    else:
        lado = [(v, (lambda n: None if n is None else n == 2)(((fichas.get(v.get("projeto") or "") or {}).get("respostas", {}).get(cid) or {}).get("nota"))) for v in V]
    a, b = [v for v, s in lado if s is True], [v for v, s in lado if s is False]
    if not a or not b:
        return None
    return {"com": len(a), "sem": len(b), "vezes": round(st.median(v["rel"] for v in a) / max(st.median(v["rel"] for v in b), 0.01), 2),
            "views_com": round(st.median(v["views"] for v in a)), "views_sem": round(st.median(v["views"] for v in b))}


def certeza(m: dict | None, atual: str) -> str:
    if m is None or min(m["com"], m["sem"]) < 5:
        return atual
    n = min(m["com"], m["sem"])
    if n >= 8 and m["vezes"] >= 1.5:
        return "DADO"
    if m["vezes"] >= 1.2:
        return "INDÍCIO"
    if n < 8:
        return atual
    return "CAIU" if m["vezes"] < 1.05 else "APOSTA"


# ---------- ficha do vídeo ----------
def ficha_de(p: str) -> dict:
    return ler(RAIZ / "projetos" / p / "ficha.json", {"projeto": p, "aberta_em": date.today().isoformat(), "respostas": {}})


def automatico(p: str) -> dict:
    """Respostas que saem dos arquivos do projeto, sem ninguém digitar."""
    pasta, r = RAIZ / "projetos" / p, {}
    cfg, pal = ler(pasta / "cenas.json", {}), ler(pasta / "palavras.json", [])
    pal = pal if isinstance(pal, list) else pal.get("palavras", [])
    cenas = cfg.get("cenas") or []
    if pal:
        d = pal[-1].get("fim", pal[-1]["inicio"])
        r["duracao"] = (2 if d <= 19.5 else 1 if d <= 25.5 else 0, f"{d:.0f} segundos")
    if cenas:
        t = round(100 * sum(1 for c in cenas if c.get("animacao")) / len(cenas))
        r["cenas3d"] = (2 if t <= 30 else 1 if t <= 50 else 0, f"{t}% das cenas em 3D")
        # CENA GENÉRICA (dono 25/12, #55): clipe de banco que não traz contraste, contradição nem símbolo ("_choque") é enchimento
        banco = [c for c in cenas if str(c.get("clipe", "")).startswith(("pexels_", "pixabay_")) and not c.get("animacao")]
        g = sum(1 for c in banco if not c.get("_choque"))
        q = 100 * g / len(cenas)
        r["generico"] = (2 if q <= 25 else 1 if q <= 50 else 0, f"{g} de {len(cenas)} cenas são banco comum, sem contraste, contradição ou símbolo")
        r["estetica"] = (2, "exagero limpo ligado") if cfg.get("estetica") == "exagero_limpo" else (0, "visual antigo, com borda escura")
    rot = pasta / "roteiro.md"
    if rot.exists():
        t = rot.read_text(encoding="utf-8")
        tem = [bool(re.search(k, t, re.I)) for k in (r"frase de boteco", r"quem recebe")]
        r["mandar"] = (2 if all(tem) else 1 if any(tem) else 0, f"frase de boteco: {'sim' if tem[0] else 'não'} · quem recebe: {'sim' if tem[1] else 'não'}")
    som = ler(pasta / "saida" / "nota_som.json", None)
    if som:
        r["som"] = (2 if som["liberado"] and som["nota"] >= 9 else 1 if som["liberado"] else 0, f"nota de som {som['nota']}")
    return r


def preencher(p: str) -> dict:
    f = ficha_de(p)
    for cid, (nota, por) in automatico(p).items():
        f["respostas"][cid] = {"nota": nota, "porque": por, "auto": True}
    gravar(RAIZ / "projetos" / p / "ficha.json", f)
    return f


def pontos(f: dict, R: dict) -> float | None:
    x = [(PESO[c["certeza"]], f["respostas"][c["id"]]["nota"]) for c in R["criterios"] if c["id"] in f["respostas"]]
    tot = sum(2 * w for w, _ in x)
    return round(10 * sum(w * n for w, n in x) / tot, 1) if tot else None


def pendencias(p: str, etapa: str = "cenas") -> list[str]:
    """Para a trava R24 da montagem: o que falta responder, ou trava com nota 0, até a etapa."""
    R, f = ler(REGUA, {}), preencher(p)
    out = []
    for c in R["criterios"]:
        if ETAPAS.index(c["etapa"]) <= ETAPAS.index(etapa):
            a = f["respostas"].get(c["id"])
            if a is None:
                out.append(f"{c['id']} sem resposta: {c['pergunta']}")
            elif a["nota"] == 0 and c.get("trava"):
                out.append(f"{c['id']} = 0 (trava): {a['porque']}")
    return out


def conferir(p: str, etapa: str) -> bool:
    R, f = ler(REGUA, {}), preencher(p)
    vale = [c for c in R["criterios"] if ETAPAS.index(c["etapa"]) <= ETAPAS.index(etapa)]
    obriga = exige(p)
    falta, reprova = [], []
    print(f"FICHA {p} até a etapa '{etapa}'")
    for c in vale:
        a = f["respostas"].get(c["id"])
        if a is None:
            falta.append(c)
            print(f"  {'❌' if obriga else '·'} {c['id']}: sem resposta — {c['pergunta']}")
            continue
        ruim = a["nota"] == 0 and c.get("trava")
        if ruim:
            reprova.append(c)
        print(f"  {'❌' if ruim and obriga else ['⚠️', '🟡', '✅'][a['nota']]} {c['id']} ({c['certeza'].lower()}): {a['porque']}")
    n = pontos(f, R)
    print(f"  Pontos na régua: {'—' if n is None else n}/10 (mostra a chance, não garante views)")
    ok = not obriga or not (falta or reprova)
    if not ok:
        print(f"RÉGUA: BARRADO ❌ — responder com: python3 -m viitu.regua responder {p} <critério> <0|1|2> \"por quê\"")
    return ok


# ---------- julgar um vídeo no ar ----------
def julgar(alvo: str) -> None:
    V, R = videos(), ler(REGUA, {})
    todos = {k: v for k, v in ler(PLACAR, {}).items() if v.get("visibilidade") == "public"}
    vid = alvo if alvo in todos else next((k for k, v in todos.items() if alvo.lower() in v["titulo"].lower()), None)
    if not vid:
        sys.exit("régua: esse vídeo não está no placar (rodar viitu.placar antes)")
    v = next((x for x in V if x["id"] == vid), None)
    if not v:
        print(f"{todos[vid]['titulo']}: ainda é cedo (menos de {MIN_DIAS} dias) ou o YouTube ainda não mandou os números. Não julgar.")
        return
    i = V.index(v)
    ant = [x["views"] for x in V[max(0, i - 10):i]] or [x["views"] for x in V[1:11]]
    normal = st.median(ant)
    F = R["resultado"]
    print(f"{v['titulo'].split(' #')[0]} — {v['duracao']} s")
    print(f"  1. Views: {v['views']:,} · normal dos 10 anteriores: {normal:,.0f} · {v['views'] / normal:.1f}x".replace(",", "."))
    ret = v.get("retencao")
    if ret:
        nome = "BOM" if ret >= F["assistido_bom"] else "RUIM" if ret < F["assistido_ruim"] else "MÉDIO"
        print(f"  2. Assistido: {ret}% → {nome} (bom é {F['assistido_bom']}% ou mais; ruim é menos de {F['assistido_ruim']}%)")
    curva = ler(RAIZ / "dados" / "curvas.json", {}).get(vid)
    if curva:
        passo = v["duracao"] / len(curva)
        k = min(range(3, int(len(curva) * 0.85) - 12), key=lambda j: curva[j + 12] - curva[j])    # janela de 12% do vídeo; sem o fim, onde todo vídeo cai
        print(f"  3. Primeiro segundo: {curva[0]:.0%} (os fortes têm {F['primeiro_segundo_bom']}% ou mais) · maior queda no meio: "
              f"{curva[k]:.0%} → {curva[k + 12]:.0%} entre {k * passo:.0f} e {(k + 12) * passo:.0f} s")
    else:
        print("  3. Curva: não guardada (pedir ao vidIQ: elapsedVideoTimeRatio × audienceWatchRatio e salvar em dados/curvas.json)")
    mil = v["views"] / 1000
    print(f"  4. Espalhou? {v.get('compart') or 0} compartilhamentos · {(v.get('inscritos') or 0) / mil:.1f} inscritos por mil views (bom: {F['inscritos_por_mil_bom']}+)")
    if v["views"] >= F["views_bom"]:
        print("  VEREDITO: FORTE → fazer continuação e copiar o molde.")
    elif ret and ret >= F["assistido_bom"]:
        print("  VEREDITO: quem viu gostou, mas pouca gente recebeu → repetir o tema com outro começo e outra capa.")
    elif ret and ret < F["assistido_ruim"]:
        print("  VEREDITO: FRACO por dentro → a pessoa sai antes do fim. Ver onde cai (linha 3) e não repetir esse molde.")
    else:
        print("  VEREDITO: MORNO → não prende o bastante para o YouTube continuar entregando.")


# ---------- aprender com o resultado ----------
def aprender() -> None:
    R, V = ler(REGUA, {}), videos()
    fichas = {f.parent.name: ler(f, {}) for f in RAIZ.glob("projetos/*/ficha.json")}
    for v in V:                                                   # resultado entra sozinho na ficha
        f = fichas.get(v.get("projeto") or "")
        if f is not None:
            f["resultado"] = {"id": v["id"], "views": v["views"], "vezes_o_normal": round(v["rel"], 2), "assistido": v.get("retencao"), "em": date.today().isoformat()}
            gravar(RAIZ / "projetos" / v["projeto"] / "ficha.json", f)
    mudou = []
    for c in R["criterios"]:
        c["medido"] = medir_criterio(c["id"], V, fichas)
        nova = certeza(c["medido"], c["certeza"])
        if nova != c["certeza"]:
            mudou.append(f"{c['id']}: {c['certeza']} → {nova}")
            c.setdefault("historico", []).append({"em": date.today().isoformat(), "de": c["certeza"], "para": nova, "medido": c["medido"]})
            c["certeza"] = nova
    F = R["resultado"]
    com = [v for v in V if v.get("retencao")]
    for nome, sel in (("bom", [v for v in com if v["retencao"] >= F["assistido_bom"]]), ("ruim", [v for v in com if v["retencao"] < F["assistido_ruim"]])):
        F[f"prova_{nome}"] = f"{sum(v['views'] >= F['views_bom'] for v in sel)} de {len(sel)} passaram de {F['views_bom']:,} views".replace(",", ".")
    R["nao_separa"] = {k: medir_criterio(k, V, fichas) for k in ("passou_do_comeco",)}
    R["atualizado"], R["videos"] = date.today().isoformat(), len(V)
    gravar(REGUA, R)
    escrever(R)
    print(f"Régua recalculada com {len(V)} vídeos. " + ("Mudou: " + " · ".join(mudou) if mudou else "Nenhum critério mudou de nível."))
    for p, f in sorted(fichas.items()):
        if f.get("resultado") and not f.get("licao"):
            print(f"  FALTA A LIÇÃO: {p} ({f['resultado']['views']} views) → python3 -m viitu.regua licao {p} \"…\"")


def escrever(R: dict) -> str:
    F, br = R["resultado"], lambda n: f"{n:,}".replace(",", ".")
    L = ["# Régua do canal: o que é bom e o que é ruim AQUI", "",
         f"_Arquivo vivo, gerado por `python3 -m viitu.regua` a partir de `dados/regua.json`. Atualizado em {R.get('atualizado', '—')} com {R.get('videos', '—')} vídeos do canal. Não editar à mão._", "",
         "## Como julgar um vídeo no ar (sempre nesta ordem)"] + [f"{i}. {x}" for i, x in enumerate(R["ordem_do_julgamento"], 1)]
    L += ["", "## As faixas", f"- **Assistido:** {F['assistido_bom']}% ou mais = bom ({F.get('prova_bom', '—')}) · menos de {F['assistido_ruim']}% = ruim ({F.get('prova_ruim', '—')})",
          f"- **Views:** {br(F['views_bom'])} ou mais = forte · 20.000 em 2 dias = fazer continuação",
          f"- **Primeiro segundo da curva:** {F['primeiro_segundo_bom']}% ou mais nos fortes", f"- **Inscritos por mil views:** {F['inscritos_por_mil_bom']} ou mais = bom", "", "## Os critérios de cada etapa"]
    for e in ETAPAS:
        L.append(f"\n### {e.capitalize()}")
        for c in (c for c in R["criterios"] if c["etapa"] == e):
            m = c.get("medido")
            L.append(f"- **{c['pergunta']}** ({c['certeza']}{', trava' if c.get('trava') else ''}) — {c['base']}"
                     + (f" Medido agora: {m['vezes']}x contra vídeos da mesma época ({m['com']} com, {m['sem']} sem)." if m else ""))
    L += ["", "## O que NÃO separa bom de ruim (não usar como desculpa)"] + [f"- {x}" for x in R["nao_usar"]]
    L += ["", "## Apostas abertas"] + [f"- **{a['aposta']}** — confere em {a['confere_em']}: {a['como']}" for a in R["apostas"] if a["estado"] == "aberta"]
    txt = "\n".join(L) + "\n"
    FOLHA.write_text(txt, encoding="utf-8")
    return txt


def main() -> None:
    a = sys.argv[1:]
    if not a:
        print(escrever(ler(REGUA, {})))
    elif a[0] == "novo" and len(a) == 2:
        preencher(a[1])
        conferir(a[1], "som")
    elif a[0] == "responder" and len(a) == 5:
        ids = [c["id"] for c in ler(REGUA, {})["criterios"]]
        if a[2] not in ids or a[3] not in "012" or len(a[4]) < 15:
            sys.exit(f"régua: critério tem que ser um de {ids}, nota 0, 1 ou 2, e o porquê com pelo menos 15 letras")
        f = ficha_de(a[1])
        f["respostas"][a[2]] = {"nota": int(a[3]), "porque": a[4]}
        gravar(RAIZ / "projetos" / a[1] / "ficha.json", f)
        print(f"ficha {a[1]}: {a[2]} = {a[3]}")
    elif a[0] == "conferir" and len(a) == 3 and a[2] in ETAPAS:
        sys.exit(0 if conferir(a[1], a[2]) else 1)
    elif a[0] in ("ouvido", "licao") and len(a) >= 3:
        f = ficha_de(a[1])
        if a[0] == "ouvido":
            f.setdefault("ouvido_do_dono", []).append({"em": date.today().isoformat(), "veredito": a[2], "disse": " ".join(a[3:])})
        else:
            f["licao"] = " ".join(a[2:])
        gravar(RAIZ / "projetos" / a[1] / "ficha.json", f)
        print(f"ficha {a[1]}: {a[0]} anotado")
    elif a[0] == "julgar" and len(a) >= 2:
        julgar(" ".join(a[1:]))
    elif a[0] == "aprender":
        aprender()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
