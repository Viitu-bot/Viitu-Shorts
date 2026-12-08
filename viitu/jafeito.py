"""TRAVA 0 do /tema — JÁ FIZEMOS ISSO? (dono 08/12: o vd038 repetiu o vd019, eletricista de linha viva).

Compara um tema/título/gancho com TUDO que o canal já fez: `dados/temas_feitos.md`, e em cada `projetos/vdNNN/` o título do
kit, o roteiro e o texto da voz. Palavras raras pesam mais (IDF) e sinônimos do assunto contam como a mesma coisa
(`edicao/assuntos_equivalentes.json`: eletricista = linha viva = fio de alta tensão…).

  python3 -m viitu.jafeito "O eletricista que não leva choque no fio" [--ignorar vd038]   # exit 1 = repete
  from viitu.jafeito import repete; repete("texto", ignorar="vd038") -> [(vd, nota, palavras, titulo)]

❌ = mesmo assunto (assunto forte igual ou ≥ 3 palavras raras iguais) → tema NÃO entra, nem com outro ângulo, a não ser que o dono peça.
⚠️ = parecido (assunto fraco igual ou 2 palavras raras iguais) → mostrar o vídeo antigo e provar que o ângulo é outro.
"""

from __future__ import annotations

import json
import math
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
STOP = set("""a o as os um uma uns umas de do da dos das no na nos nas em por para pra com sem sobre entre ate que se e ou mas
 como porque pq quando onde qual quais quem esse essa esses essas este esta estes estas isso isto aquele aquela ele ela eles
 elas seu sua seus suas meu minha voce voces nao sim mais menos muito pouco tao so ja ate ate la aqui ai ali tem ter tinha
 faz fazer fez feito vai vao foi ser sao era esta estao ficou fica ficar pode podem pois ainda tambem todo toda todos todas
 cara gente coisa coisas vez vezes sempre nunca nada tudo algo outro outra outros outras mesmo mesma quase depois antes
 vd video shorts short tema familia nicho pronto planejado agendado agendar postado prova views mil mi radar busca dono
 modo automatico claude decidiu tipo molde faixa formato curto longo bastidor segundos qui ter qua sex sab dom seg
 guardado pediu projeto arquivo trilha troca trocado trocada substituido planejado dono agendado pronto 3d prensa tema bola
 mundo real realista imagem gera gerada processo bruto cronologico historia curta pessoa invencao visual chocante cotidiano flagrante""".split())
# palavras de verbo/ligação que existem em qualquer título e nunca definem assunto
GENERICAS = set("""leva levar tomar sai sair bate bater tres curva volta vira virar ficar fica deixa deixar passa passar acha achar
 sabe saber ver vem vir vai ir tira tirar pega pegar coloca colocar usa usar faz funciona funcionar existe existir
 grande pequeno novo velho bom ruim melhor pior primeiro ultimo dia hora ano anos metros metro graus segundo
 desse dessa nesse nessa dele dela sozinho sozinha propos proposito jeito forma parte lado fundo alto baixo""".split())
# palavras fracas que SOZINHAS não definem assunto (muito comuns no canal)
FRACAS = set("""avioes aviao carro carros agua fio fios maquina peca truque segredo motivo oculto ninguem conta explode explodir
 perigo perigoso mundo coisa velocidade forca energia terra ceu mar parar quebrar cair voar""".split())


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9 ]+", " ", s)


def _radical(w: str) -> str:
    for suf in ("mente", "coes", "cao", "ores", "oes", "ais", "eis", "es", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def _stem(w: str) -> str:
    return _radical(w)[:7]


def _equiv() -> list[tuple[str, bool, list[frozenset]]]:
    """[(rótulo, forte, [conjuntos de raízes])] — o assunto vale quando TODAS as palavras da frase aparecem (qualquer ordem)."""
    f = RAIZ / "edicao" / "assuntos_equivalentes.json"
    out = []
    if f.exists():
        for rot, v in json.loads(f.read_text(encoding="utf-8")).items():
            if rot.startswith("_"):
                continue
            frases = []
            for t in v["termos"]:
                ws = frozenset(_stem(w) for w in norm(t).split() if w not in STOP and len(w) >= 3)
                if ws:
                    frases.append(ws)
            out.append((rot, bool(v.get("forte")), frases))
    return out


def assuntos(txt: str) -> dict[str, bool]:
    """rótulos de assunto presentes no texto -> forte?"""
    ws = {_stem(w) for w in norm(txt).split() if w not in STOP and len(w) >= 3}
    return {rot: forte for rot, forte, frases in _equiv() if any(fr <= ws for fr in frases)}


def tokens(txt: str) -> set[str]:
    out = set()
    for w in norm(txt).split():
        if w in STOP or w in GENERICAS or len(w) < 3 or w.isdigit():
            continue
        out.add(_stem(w))
    return out


def _titulo_kit(pasta: Path) -> str:
    f = pasta / "kit_publicacao.txt"
    if f.exists():
        m = re.search(r"^Título:\s*(.+)$", f.read_text(encoding="utf-8"), re.M)
        if m:
            return m.group(1).strip()
    return ""


def indice() -> list[dict]:
    """Tudo que o canal já fez: [{vd, titulo, texto}]"""
    itens, por_vd = [], {}
    tf = RAIZ / "dados" / "temas_feitos.md"
    if tf.exists():
        for ln in tf.read_text(encoding="utf-8").splitlines():
            if not re.match(r"^\d{4}-\d{2}-\d{2}|^\(", ln):
                continue
            m = re.search(r"\bvd(\d{3})\b", ln)
            vd = f"vd{m.group(1)}" if m else "?"
            # tira só o cabeçalho de agenda; mantém o tema e a prova
            partes = ln.split("|")
            texto = " ".join(partes[2:]) if len(partes) > 2 else ln
            it = {"vd": vd, "titulo": (partes[2].strip() if len(partes) > 2 else ln)[:110], "texto": partes[2] if len(partes) > 2 else ln}
            itens.append(it)
            por_vd.setdefault(vd, it)
    for pasta in sorted((RAIZ / "projetos").glob("vd*")):
        vd = pasta.name.split("_")[0]
        txt = _titulo_kit(pasta)
        rot = pasta / "roteiro.md"
        if rot.exists():
            t = rot.read_text(encoding="utf-8")
            m = re.search(r"TEXTO FINAL PARA A VOZ[^\n]*\n([^\n]+)", t)          # só a 1ª frase (o gancho)
            if m:
                txt += " " + m.group(1)
            if not txt.strip():
                txt = t.splitlines()[0] if t.strip() else ""
        if txt.strip():
            itens.append({"vd": vd, "titulo": _titulo_kit(pasta) or (por_vd.get(vd, {}).get("titulo") or pasta.name), "texto": txt})
    return itens


def _idf(itens: list[dict]) -> dict[str, float]:
    df: dict[str, int] = {}
    for it in itens:
        for t in tokens(it["texto"]):
            df[t] = df.get(t, 0) + 1
    n = max(len(itens), 1)
    return {t: math.log((n + 1) / (c + 0.5)) + 0.3 for t, c in df.items()}


def repete(texto: str, ignorar: str = "", itens: list[dict] | None = None) -> list[tuple]:
    """[(vd, nível, motivo, título)] — nível 2 = mesmo assunto (❌), 1 = parecido (⚠️)."""
    itens = itens if itens is not None else indice()
    idf = _idf(itens)
    cand, ass_c = tokens(texto), assuntos(texto)
    achados: dict[str, tuple] = {}
    for it in itens:
        if ignorar and it["vd"] == ignorar:
            continue
        ass_i = assuntos(it["texto"])
        comuns = set(ass_c) & set(ass_i)
        fortes = [r for r in comuns if ass_c[r] or ass_i[r]]
        iguais = [t for t in cand & tokens(it["texto"]) if t not in FRACAS and idf.get(t, 1.5) >= 1.6]
        nivel, motivo = 0, ""
        if fortes:
            nivel, motivo = 2, "assunto igual: " + ", ".join(sorted(fortes))
        elif len(iguais) >= 3:
            nivel, motivo = 2, "palavras iguais: " + ", ".join(sorted(iguais))
        elif comuns or len(iguais) == 2:
            nivel, motivo = 1, "parecido: " + ", ".join(sorted(comuns) + sorted(iguais))
        if nivel and (it["vd"] not in achados or nivel > achados[it["vd"]][1]):
            achados[it["vd"]] = (it["vd"], nivel, motivo, it["titulo"])
    return sorted(achados.values(), key=lambda x: -x[1])


def veredito(texto: str, ignorar: str = "") -> tuple[list[str], list[str]]:
    """(erros ❌, avisos ⚠️) para colar no espelho/radar/lint."""
    erros, avisos = [], []
    for vd, nivel, motivo, titulo in repete(texto, ignorar):
        msg = f"JÁ FIZEMOS: {vd} «{titulo[:70]}» ({motivo})"
        if nivel == 2:
            erros.append(msg + " — mesmo assunto: o tema NÃO entra (só se o dono pedir).")
        else:
            avisos.append(msg + " — parecido: diga o que muda (ângulo, personagem, mecanismo).")
    return erros, avisos


def mapa() -> None:
    """O que o canal JÁ cobriu, por assunto — olhar no começo do /tema para procurar assunto NOVO."""
    por: dict[str, set[str]] = {}
    for it in indice():
        for r in assuntos(it["texto"]):
            por.setdefault(r, set()).add(it["vd"])
    print("ASSUNTOS JÁ COBERTOS (assunto → vídeos):")
    for r, vds in sorted(por.items()):
        print(f"  {r}: {', '.join(sorted(v for v in vds if v != '?'))}")
    print("Qualquer tema desses assuntos (forte) é ❌; procure fora desta lista.")


def main() -> None:
    args = sys.argv[1:]
    if "--mapa" in args:
        return mapa()
    ign = args[args.index("--ignorar") + 1] if "--ignorar" in args else ""
    texto = " ".join(a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] != "--ignorar"))
    if not texto:
        raise SystemExit(__doc__)
    e, a = veredito(texto, ign)
    for x in a:
        print("  ⚠️ ", x)
    for x in e:
        print("  ❌", x)
    if not e and not a:
        print("  ✅ nada parecido no que o canal já fez")
    raise SystemExit(1 if e else 0)


if __name__ == "__main__":
    main()
