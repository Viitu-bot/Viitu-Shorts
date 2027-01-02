"""NOTA DE SOM do vídeo PRONTO (dono 25/12: "os vídeos devem sempre ter a melhor qualidade mixada").

O viitu.som_final mede as camadas separadas; aqui a conta é no arquivo que vai ao ar, ouvido como a pessoa ouve: no
alto-falante do celular (mono, sem grave). Barra a entrega se algum item obrigatório falhar.

  python3 -m viitu.nota_som <projeto> [arquivo.mp4]

O que ela NÃO faz: dizer se o som é bonito. Medido em 25/12 em 26 vídeos: volume, chiado e distância da voz NÃO separam
os vídeos reclamados dos aprovados (o vd059 da "zoeira" tinha a voz MAIS na frente que o v4, aprovado). O que separa é o
TIPO de som (viitu.ouvir barra antes do render) e o ouvido do dono, que fica anotado na ficha (`viitu.regua ouvido`).
"""
from __future__ import annotations

import difflib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
SR = 16000
CELULAR = "highpass=f=350,highpass=f=350,lowpass=f=7000"      # alto-falante de celular: quase sem grave
FULANO_OK = {"es001", "es003"}                   # vídeos do Fulano que o dono ouviu e aprovou
MUSICA_OK = (-16.0, -9.0)                        # dB no celular, contra a voz; os 3 aprovados com elogio: −13, −12, −11
LEITURAS = (0, 1900, 5200)                       # silêncio (amostras a 16 kHz) antes de cada leitura do reconhecedor
QUEDA_MAX = 5                                    # pontos de palavra entendida que a mixagem pode tirar da voz limpa


def _ler(arq: Path, filtro: str | None = None) -> np.ndarray:
    cmd = ["ffmpeg", "-v", "error", "-i", str(arq), "-ac", "1", "-ar", str(SR), *(["-af", filtro] if filtro else []), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()


def _norm(s: str) -> list[str]:
    s = unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9 ]", "", s).split()


def _palavras(pasta: Path) -> list[dict]:
    p = json.loads((pasta / "palavras.json").read_text(encoding="utf-8"))
    return p if isinstance(p, list) else p["palavras"]


def volume(mp4: Path) -> tuple[float, float]:
    """(volume geral em LUFS, pico real em dBTP). O YouTube toca tudo em −14 e só abaixa quem passa disso."""
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp4), "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", o)[-1])


def musica_no_celular(st: Path) -> float | None:
    """Altura do fundo contra a voz só na faixa que o celular toca. Música só de grave some no celular."""
    v, l = _ler(st / "voz_m.wav", CELULAR), _ler(st / "leito_m.wav", CELULAR)
    n, w = min(len(v), len(l)), SR // 20
    if n < SR:
        return None
    db = lambda x: np.array([10 * np.log10(np.mean(x[i:i + w].astype(np.float64) ** 2) + 1e-12) for i in range(0, n - w, w)])
    V, L = db(v), db(l)
    ref = np.median(V[V > np.percentile(V, 40)])
    return float(np.median((L - ref)[V > ref - 12]))


def entendidas(audios: list[np.ndarray], alvo: list[str]) -> list[int] | None:
    """% das palavras do roteiro que um reconhecedor de fala entende em cada áudio. None se o modelo não estiver disponível."""
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
    except Exception as e:                                       # modelo não baixou: avisa, não inventa nota
        print(f"  (reconhecedor de fala indisponível: {str(e)[:80]})")
        return None
    out = []
    for x in audios:
        notas = []
        for atraso in LEITURAS:                                  # o reconhecedor oscila até 10 pontos no MESMO som conforme onde a
            y = np.concatenate([np.zeros(atraso, np.float32), x])     # leitura começa (vd083, 29/12: 85, 95 e 95): vale a média, na mixagem e na voz
            seg, _ = m.transcribe(y, language="pt", beam_size=1, condition_on_previous_text=False)
            ouviu = _norm(" ".join(s.text for s in seg))
            sm = difflib.SequenceMatcher(None, alvo, ouviu, autojunk=False)
            notas.append(100 * sum(b.size for b in sm.get_matching_blocks()) / max(len(alvo), 1))
        out.append(round(sum(notas) / len(notas)))
    return out


def medir(projeto: str, mp4: Path | None = None) -> dict:
    pasta = RAIZ / "projetos" / projeto
    st = pasta / "saida" / "stems"
    mp4 = mp4 or next((p for p in (RAIZ / "remotion" / "out" / f"{projeto}.mp4", pasta / f"{projeto}.mp4", pasta / "saida" / "previa.mp4") if p.exists()), None)
    if mp4 is None:
        raise SystemExit(f"nota_som: não achei o vídeo de {projeto}")
    cfg = json.loads((pasta / "cenas.json").read_text(encoding="utf-8")) if (pasta / "cenas.json").exists() else {"canal_novo": projeto.startswith("bv")}   # Bichos da Vó (cinema3d/montar.py) não usa cenas.json; só ele tem a mixagem já aprovada de ouvido
    from viitu.regua import exige
    novo = exige(projeto)                         # do vd063 em diante a mixagem aprovada (som_v2) é obrigatória
    lufs, pico = volume(mp4)
    itens = [("volume geral", f"{lufs:.1f} LUFS (alvo −14)", -15 <= lufs <= -13, True),
             ("pico", f"{pico:.1f} dBTP (até −0,5; ideal −1)", pico <= -0.5, True)]
    mus = musica_no_celular(st) if (st / "leito_m.wav").exists() else None
    itens.append(("música no celular", "sem as camadas para medir" if mus is None else f"{mus:.0f} dB contra a voz (bom: {MUSICA_OK[0]:.0f} a {MUSICA_OK[1]:.0f})",
                  mus is not None and MUSICA_OK[0] <= mus <= MUSICA_OK[1], novo))
    itens.append(("mixagem aprovada pelo dono", "som_v2 ligado" if cfg.get("som_v2") else "voz Lax + música do canal novo, aprovadas de ouvido (dono 26/12)" if cfg.get("canal_novo") else "voz 4 + música do Fulano, aprovadas de ouvido (dono 01 e 02/01/2027)" if projeto in FULANO_OK else "Fulano: o dono ainda não ouviu esta mixagem" if projeto.startswith("es") else "mixagem antiga (sem som_v2)", bool(cfg.get("som_v2") or cfg.get("canal_novo") or projeto in FULANO_OK), novo))
    alvo = _norm(" ".join(q["palavra"] for q in _palavras(pasta)))
    voz = _ler(st / "voz_m.wav") if (st / "voz_m.wav").exists() else np.zeros(0, np.float32)
    ent = entendidas([_ler(mp4, CELULAR)] + ([voz] if len(voz) else []), alvo)
    if ent is None:
        itens.append(("palavras entendidas no celular", "não medido", False, False))
    else:
        so_voz = ent[1] if len(ent) > 1 else 95
        itens.append(("palavras entendidas no celular", f"{ent[0]}% (só a voz: {so_voz}%)", ent[0] >= so_voz - QUEDA_MAX, True))
    ok = sum(i[2] for i in itens)
    return {"arquivo": str(mp4.relative_to(RAIZ)) if mp4.is_relative_to(RAIZ) else str(mp4), "nota": round(10 * ok / len(itens), 1),
            "liberado": all(i[2] for i in itens if i[3]),
            "itens": [{"item": a, "valor": b, "ok": bool(c), "obrigatorio": bool(d)} for a, b, c, d in itens]}


def mostrar(r: dict) -> None:
    print(f"NOTA DE SOM: {r['nota']}/10 · {'LIBERADO' if r['liberado'] else 'BARRADO'} · {r['arquivo']}")
    for i in r["itens"]:
        print(f"  {'✅' if i['ok'] else '❌' if i['obrigatorio'] else '⚠️'} {i['item']}: {i['valor']}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    r = medir(sys.argv[1], Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None)
    mostrar(r)
    (RAIZ / "projetos" / sys.argv[1] / "saida" / "nota_som.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.exit(0 if r["liberado"] else 1)
