"""Filtro de QUALIDADE DA ANIMAÇÃO 3D (dono 02/12, vd029: "igual tem vieses que aprovam a imagem, a mesma coisa para a animação").

Para cada cena 3D do plano (remotion/public/plano.json, escrito pelo viitu.editar) renderiza quadros de teste (Teste3D) e dá nota por 4 vieses:
  1. NÃO VAZIA     — nenhum quadro é uma parede de cor só (câmera dentro do objeto, modelo fora de quadro)            [25]
  2. CÂMERA VIVA   — o enquadramento muda nas DUAS metades da cena (travelling/órbita/zoom; dono 07/12: câmera independente) [25]
  3. PERSONAGEM/OBJETO VIVO — com a câmera "parada" (2 quadros a 0,17 s), alguma coisa se mexe (respirar, tremer, andar) [25]
  4. BALÕES + SOM  — todo evento da cena (b1, b2…) tem som amarrado e os balões ficam ≥ 1,2 s (Baloes.tsx)            [25]
Nota ≥ 75 por cena (e nenhum viés zerado) para passar. Uso: python3 -m viitu.animacao_nota <projeto> [--so N]
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
FPS = 30


def _still(nome, fase, dur, eventos, frame, saida):
    props = json.dumps({"nome": nome, "fase": fase, "dur": dur, "eventos": eventos})
    r = subprocess.run(["npx", "remotion", "still", "src/index.ts", "Teste3D", str(saida), f"--frame={frame}", "--scale=0.25",
                        "--timeout=300000", f"--props={props}"], cwd=RAIZ / "remotion", capture_output=True, text=True)
    return saida.exists(), (r.stdout + r.stderr)[-300:]


def _img(p):
    return np.asarray(Image.open(p).convert("RGB").resize((108, 192)), dtype=np.int16)


def nota_cena(a, sfx_cena, tmp, idx):
    nome, fase, dur, ev = a["nome"], a["fase"], a["f1"] - a["f0"], a.get("eventos", {})
    marcos = [0.12, 0.45, 0.8]
    frames = [min(dur - 1, int(dur * m)) for m in marcos]
    extra = min(dur - 1, frames[1] + 5)
    arqs = []
    for k, fr in enumerate(frames + [extra]):
        out = tmp / f"{idx:02d}_{fase}_{k}.png"
        ok, log = _still(nome, fase, dur, ev, fr, out)
        if not ok:
            return {"nota": 0, "motivos": [f"não renderizou ({log.strip()[-120:]})"], "vieses": [0, 0, 0, 0]}
        arqs.append(out)
    im = [_img(p) for p in arqs]
    motivos, v = [], [0, 0, 0, 0]
    # 1) não vazia: fração de pixels perto da cor mediana
    vazios = []
    for k, x in enumerate(im[:3]):
        med = np.median(x.reshape(-1, 3), axis=0)
        frac = float((np.abs(x - med).sum(axis=2) < 40).mean())
        if frac > 0.86:
            vazios.append(f"quadro {k + 1} é {int(frac * 100)}% uma cor só")
    v[0] = 0 if vazios else 25
    motivos += vazios
    # 2) câmera viva: mudança grande entre os 3 quadros espaçados
    mud = [float((np.abs(im[i] - im[i + 1]).sum(axis=2) > 60).mean()) for i in range(2)]
    # dono 07/12 (BÍBLIA §0f câmera independente): a câmera se mexe do começo ao FIM, não para esperando a ação → as DUAS metades
    v[1] = 25 if min(mud) >= 0.10 else (12 if min(mud) >= 0.04 else 0)
    if v[1] < 25:
        metade = "1ª" if mud[0] < mud[1] else "2ª"
        motivos.append(f"câmera parada na {metade} metade da cena (mudança {min(mud):.0%}; mínimo 10% nas duas metades)")
    # 3) vivo: 2 quadros colados (0,17 s)
    viv = float((np.abs(im[1] - im[3]).sum(axis=2) > 45).mean())
    v[2] = 25 if viv >= 0.004 else 0
    if v[2] == 0:
        motivos.append(f"nada se mexe em 0,17 s (mudança {viv:.2%}; o personagem/objeto está estático)")
    # 4) balões + som por evento
    evs = list(ev.keys())
    sem_som = [e for e in evs if not any(s.get("evento") == e for s in sfx_cena)]
    baloes_ok = "b.f0 + 36" in (RAIZ / "remotion/src/animacoes/Baloes.tsx").read_text(encoding="utf-8")
    if sem_som:
        motivos.append(f"evento(s) sem som amarrado: {', '.join(sem_som)}")
    if not baloes_ok:
        motivos.append("Baloes.tsx não garante 1,2 s de leitura")
    v[3] = 25 if (not sem_som and baloes_ok) else 0
    return {"nota": sum(v), "vieses": v, "motivos": motivos}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    p = args[0]
    so = int(sys.argv[sys.argv.index("--so") + 1]) if "--so" in sys.argv else None
    plano = json.loads((RAIZ / "remotion/public/plano.json").read_text(encoding="utf-8"))
    cfg = json.loads((RAIZ / "projetos" / p / "cenas.json").read_text(encoding="utf-8"))
    anims = plano.get("animacoes", [])
    sfx_por_f0 = {}
    for s in plano.get("sfx", []):
        pass
    cenas3d = [c for c in cfg["cenas"] if c.get("animacao")]
    tmp = Path(sys.argv[sys.argv.index("--tmp") + 1]) if "--tmp" in sys.argv else RAIZ / "projetos" / p / "saida" / "anim_nota"
    tmp.mkdir(parents=True, exist_ok=True)
    print(f"NOTA DA ANIMAÇÃO — {p}: {len(anims)} cenas 3D")
    ruins = 0
    for i, a in enumerate(anims):
        if so is not None and i + 1 != so:
            continue
        c = cenas3d[i] if i < len(cenas3d) else {}
        r = nota_cena(a, c.get("animacao", {}).get("sfx", []), tmp, i)
        ok = r["nota"] >= 75 and 0 not in r["vieses"]
        ruins += 0 if ok else 1
        print(f"  {'✅' if ok else '❌'} cena 3D {i + 1} ({a['fase']}): {r['nota']}/100  [vazia {r['vieses'][0]} · câmera {r['vieses'][1]} · vivo {r['vieses'][2]} · balões/som {r['vieses'][3]}]")
        for m in r["motivos"]:
            print(f"       ↳ {m}")
    print("ANIMAÇÃO APROVADA ✅" if ruins == 0 else f"❌ {ruins} cena(s) 3D reprovada(s) — refazer a animação antes do render")
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
