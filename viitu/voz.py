"""Gera a narração no ElevenLabs com o tempo exato de cada palavra.

Uso:
  python -m viitu.voz <projeto>            # lê o "TEXTO FINAL PARA A VOZ" do roteiro.md
Saída em projetos/<projeto>/:
  voz.mp3        narração
  palavras.json  [{"palavra", "inicio", "fim"}] em segundos

A chave vem do cofre do ambiente (o proxy injeta o cabeçalho xi-api-key).
"""

from __future__ import annotations

import argparse
import base64
import json
import re
from pathlib import Path

import requests

RAIZ = Path(__file__).resolve().parent.parent
VOZ_OTTO = "ycxdm1PRMs962FxyyuJ0"           # Otto — PADRÃO de novo desde 28/11 (dono: entonação e ritmo melhores)
VOZ_DONO = "64HXlziZyVQ3YQ4uucAS"           # "Minha voz" — clone do dono (24–27/11); saiu: eco da gravação original e pouca entonação
MODELO = "eleven_v4"  # o mais emotivo; o v3 aceita tags de emoção ([curious]...) se precisar


def texto_do_roteiro(projeto: str, com_tags: bool = False) -> str:
    md = (RAIZ / "projetos" / projeto / "roteiro.md").read_text(encoding="utf-8")
    # texto com direção de voz só para o v3; nos outros modelos, o texto final limpo
    m = re.search(r"## 🎙️ TEXTO COM DIREÇÃO DE VOZ.*?\n(.*?)\n## ", md, re.S) if com_tags else None
    if m:
        return "\n".join(l.strip() for l in m.group(1).strip().splitlines() if l.strip())
    m = re.search(r"## ✅ TEXTO FINAL PARA A VOZ.*?\n(.*?)\n## ", md, re.S)
    if not m:
        raise SystemExit("Não achei a seção '## ✅ TEXTO FINAL PARA A VOZ' no roteiro.md")
    return " ".join(l.strip() for l in m.group(1).strip().splitlines() if l.strip())


def caracteres_para_palavras(al: dict) -> list[dict]:
    chars, ini, fim = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    palavras, atual, t0, t1 = [], "", None, None
    dentro_tag = False
    for c, a, b in zip(chars, ini, fim):
        # ignora as tags de direção [curious], [short pause]...
        if c == "[":
            dentro_tag = True
            continue
        if dentro_tag:
            if c == "]":
                dentro_tag = False
            continue
        if c.isspace():
            if atual:
                palavras.append({"palavra": atual, "inicio": round(t0, 3), "fim": round(t1, 3)})
            atual, t0 = "", None
            continue
        if t0 is None:
            t0 = a
        atual += c
        t1 = b
    if atual:
        palavras.append({"palavra": atual, "inicio": round(t0, 3), "fim": round(t1, 3)})
    return palavras


# Margens do auto-cut (dono 06/12: "cortando muito o espaço… palavras rápidas em sequência ou faltando o começo").
# O carimbo de tempo da ElevenLabs marca a letra, não o ataque do som: consoante (p, t, k, s, ch) começa ANTES dele.
# Antes: 0,03 s antes da palavra e 0,06 s depois → comia o início e emendava as frases. A pausa da pontuação
# fica (é ela que guia a entonação, CLAUDE.md "Voz"); o silêncio longo continua cortado (BÍBLIA: auto-cut).
PRE_ROLL = 0.09     # s de áudio mantido antes de cada palavra que vem depois de um corte
CAUDA = 0.10        # s mantido depois da última palavra do bloco (sem cortar o fim da sílaba)
PAUSA_PONTO = 0.30  # pausa máxima depois de . ? ! … (respira e muda de frase)
PAUSA_VIRGULA = 0.18


def _pausa_max(palavra: str, max_pausa: float) -> float:
    p = palavra.rstrip("\"'”»)")
    if p.endswith(("...", "…", ".", "?", "!")):
        return PAUSA_PONTO
    if p.endswith((",", ";", ":", "—", "-")):
        return PAUSA_VIRGULA
    return max_pausa


def auto_cut(arq: Path, palavras: list[dict], max_pausa: float = 0.12) -> list[dict]:
    """AUTO-CUT (formato do dono): pausa maior que o limite vira o limite — `max_pausa` entre palavras soltas,
    PAUSA_VIRGULA depois de vírgula, PAUSA_PONTO depois de ponto. Cada corte guarda PRE_ROLL antes da palavra
    seguinte e CAUDA depois da anterior. Reajusta os tempos das palavras (legenda continua sincronizada)."""
    import subprocess
    if not palavras:
        return palavras
    blocos, ini = [], 0.0
    for a, b in zip(palavras, palavras[1:] + [None]):
        fim = a["fim"]
        lim = _pausa_max(a["palavra"], max_pausa)
        if b is None or b["inicio"] - fim > lim + PRE_ROLL:
            # o que sobra de silêncio entre os blocos = CAUDA + PRE_ROLL; ajusta a cauda para dar `lim`
            cauda = max(lim - PRE_ROLL, CAUDA) if b else 0.15
            blocos.append((ini, fim + cauda))
            ini = max(b["inicio"] - PRE_ROLL, fim + cauda) if b else 0
    # novos tempos
    novos, deslocado, bi = [], 0.0, 0
    cortes = []
    t_saida = 0.0
    for (b0, b1) in blocos:
        cortes.append((b0, b1, t_saida))
        t_saida += b1 - b0
    for w in palavras:
        for (b0, b1, ts) in cortes:
            if b0 - 1e-6 <= w["inicio"] <= b1 + 1e-6:
                novos.append({**w, "inicio": round(ts + w["inicio"] - b0, 3), "fim": round(ts + min(w["fim"], b1) - b0, 3)})
                break
    filtros = "".join(f"[0:a]atrim={b0:.3f}:{b1:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.004,"
                      f"afade=t=out:st={max(b1 - b0 - 0.006, 0):.3f}:d=0.006[a{i}];" for i, (b0, b1) in enumerate(blocos))
    filtros += "".join(f"[a{i}]" for i in range(len(blocos))) + f"concat=n={len(blocos)}:v=0:a=1[s]"
    tmp = arq.with_name("voz_autocut.mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(arq), "-filter_complex", filtros, "-map", "[s]", str(tmp)], check=True)
    tmp.replace(arq)
    antes = palavras[-1]["fim"]
    print(f"Auto-cut: {antes:.1f}s → {novos[-1]['fim']:.1f}s ({len(blocos)} blocos)")
    return novos


RITMO_ALVO = 3.15   # pal/s — mediana 3,07 nos 12 vídeos do dono contando a abertura (fontes_das_regras, 24/11)


def ritmo(arq: Path, palavras: list[dict], alvo: float = RITMO_ALVO) -> list[dict]:
    """Voz lenta (reclamação 21): acelera com atempo (tom preservado) até `alvo` pal/s; teto 1,25×."""
    import subprocess
    atual = len(palavras) / palavras[-1]["fim"]
    if atual >= alvo - 0.02:
        return palavras
    f = min(alvo / atual, 1.25)
    tmp = arq.with_suffix(".tmp.mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(arq), "-af", f"atempo={f:.4f}", "-b:a", "192k", str(tmp)],
                   check=True)
    tmp.replace(arq)
    print(f"Ritmo: {atual:.2f} → {atual * f:.2f} pal/s (×{f:.3f})")
    return [{**p, "inicio": round(p["inicio"] / f, 3), "fim": round(p["fim"] / f, 3)} for p in palavras]


def gerar(projeto: str, voz: str, estabilidade: float, velocidade: float, modelo: str = MODELO) -> None:
    texto = texto_do_roteiro(projeto, com_tags=(modelo == "eleven_v3"))
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voz}/with-timestamps",
        headers={"xi-api-key": "proxy-injected", "Content-Type": "application/json"},
        json={
            "text": texto,
            "model_id": modelo,
            "language_code": "pt",
            "voice_settings": ({"stability": estabilidade, "similarity_boost": 0.8}
                               if modelo == "eleven_v3" else
                               {"stability": estabilidade, "similarity_boost": 0.8, "style": 0.35,
                                "use_speaker_boost": True, "speed": velocidade}),
        },
        timeout=180,
    )
    if r.status_code != 200:
        raise SystemExit(f"ElevenLabs recusou ({r.status_code}): {r.text[:300]}")
    d = r.json()
    pasta = RAIZ / "projetos" / projeto
    (pasta / "voz.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
    palavras = caracteres_para_palavras(d.get("normalized_alignment") or d["alignment"])
    palavras = auto_cut(pasta / "voz.mp3", palavras)
    palavras = ritmo(pasta / "voz.mp3", palavras)
    (pasta / "palavras.json").write_text(json.dumps(palavras, ensure_ascii=False, indent=1), encoding="utf-8")
    dur = palavras[-1]["fim"] if palavras else 0
    print(f"Voz gerada: {len(texto)} caracteres, {len(palavras)} palavras, {dur:.1f} s")
    print(f"Arquivos: projetos/{projeto}/voz.mp3 e palavras.json")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("projeto")
    p.add_argument("--voz", default=VOZ_OTTO)
    p.add_argument("--estabilidade", type=float, default=0.5,
                   help="v3 aceita só 0.0 (criativo), 0.5 (natural) ou 1.0 (estável)")
    p.add_argument("--velocidade", type=float, default=1.0)
    p.add_argument("--modelo", default=MODELO)
    a = p.parse_args()
    gerar(a.projeto, a.voz, a.estabilidade, a.velocidade, a.modelo)


if __name__ == "__main__":
    main()
