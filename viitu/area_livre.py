"""ÁREA LIVRE: nenhuma letra nossa pode ficar onde o YouTube põe o nome do canal, o título e os botões.
Dono 29/12 (#56): "ele ficaria na parte onde não daria para ler… por conta da descrição, nome do canal… toda reclamação que eu fiz não é para acontecer".
Vale para QUALQUER vídeo mostrado ao dono: Viitu, teste, amostra ou canal novo. Olha o arquivo pronto, não o plano.

python3 -m viitu.area_livre <video.mp4 | projeto> [--ok "motivo"]   → sai com erro se achar letra coberta e grava <video>_area.jpg
"""
import json, subprocess, sys
from pathlib import Path
import cv2, numpy as np

RAIZ = Path(__file__).resolve().parent.parent
MODELO = RAIZ / "assets" / "modelos" / "detector_texto.onnx"
# medidas em 1080×1920
BASE = 1400                 # daqui para baixo: nome do canal, título, música
BOTOES = (930, 960)         # à direita de 930 e abaixo de 960: curtir, comentar, enviar
ALTURA = 44                 # letra menor que isso é marca na roupa/máquina da filmagem, não letreiro nosso
DURA, FPS = 0.5, 4          # precisa ficar pelo menos meio segundo na tela


def _quadros(mp4: Path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"fps={FPS},scale=544:960", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(-1, 960, 544, 3)


def _letras(sessao, img) -> list[tuple[int, int, int, int]]:
    x = (img.astype(np.float32) / 255 - (0.485, 0.456, 0.406)) / (0.229, 0.224, 0.225)
    mapa = sessao.run(None, {sessao.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0, 0]
    cont, _ = cv2.findContours((mapa > 0.3).astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    caixas = []
    for c in cont:
        a, b, w, h = cv2.boundingRect(c)
        if h > 1.6 * w:                     # coisa em pé (poste, avião, viga) não é palavra
            continue
        if w * h < 60 or mapa[b:b + h, a:a + w][mapa[b:b + h, a:a + w] > 0.3].mean() < 0.6:
            continue
        folga = 0.45 * min(w, h)            # o detector devolve o miolo da palavra; devolve a borda
        k = 1080 / 544
        caixas.append(tuple(int(v * k) for v in (max(a - folga, 0), max(b - folga, 0), min(a + w + folga, 544), min(b + h + folga, 960))))
    return caixas


def _coberta(c) -> str:
    x0, y0, x1, y1 = c
    if y1 - y0 < ALTURA:
        return ""
    if y1 > BASE + 20:
        return "embaixo do nome do canal/título"
    if x1 > BOTOES[0] + 25 and y1 > BOTOES[1] + 20:
        return "embaixo dos botões"
    return ""


def conferir(mp4: Path) -> list[str]:
    import onnxruntime as ort
    op = ort.SessionOptions(); op.intra_op_num_threads = 2
    s = ort.InferenceSession(str(MODELO), op, providers=["CPUExecutionProvider"])
    ruins = []
    for i, q in enumerate(_quadros(mp4)):
        r = [(c, m) for c in _letras(s, q) if (m := _coberta(c))]
        ruins.append((i / FPS, r, q if r else None))
    achados, amostras, ini = [], [], None
    for k in range(len(ruins) + 1):
        tem = k < len(ruins) and ruins[k][1]
        if tem and ini is None:
            ini = k
        if not tem and ini is not None:
            if (k - ini) / FPS >= DURA:
                meio = ruins[(ini + k) // 2]
                achados.append(f"{ruins[ini][0]:.1f}–{ruins[k - 1][0]:.1f} s: letra {meio[1][0][1]} (altura {meio[1][0][0][1]}–{meio[1][0][0][3]} de 1920)")
                amostras.append(meio)
            ini = None
    saida = mp4.with_name(mp4.stem + "_area.jpg")
    if amostras:
        tiras = []
        for t, r, q in amostras[:8]:
            q = q.copy(); v = q.copy(); v[int(BASE / 2):] //= 3; v[int(BOTOES[1] / 2):int(BASE / 2), int(BOTOES[0] / 1080 * 544):] //= 3
            for (x0, y0, x1, y1), _ in r:
                cv2.rectangle(v, (int(x0 / 1.985), y0 // 2), (int(x1 / 1.985), y1 // 2), (0, 0, 255), 3)
            tiras.append(v)
        cv2.imwrite(str(saida), np.hstack(tiras))
    else:
        saida.unlink(missing_ok=True)
    return achados


def do_projeto(projeto: str, mp4: Path) -> bool:
    """Usado na prévia e na entrega. Letra que é da FILMAGEM (placa de rua, tijolo gravado) se libera SÓ no trecho em que aparece:
    `"area_livre_ok": [{"de": 9.0, "ate": 10.8, "motivo": "..."}]` no cenas.json. Texto solto (jeito antigo) libera o vídeo todo."""
    cfg = json.loads((RAIZ / "projetos" / projeto / "cenas.json").read_text(encoding="utf-8"))
    achados, livre = conferir(mp4), cfg.get("area_livre_ok") or []
    if isinstance(livre, str):
        livre = [{"de": 0, "ate": 1e9, "motivo": livre}]
    presos = []
    for a in achados:
        ini, fim = (float(x) for x in a.split(" s:")[0].split("–"))
        motivo = next((l["motivo"] for l in livre if l["de"] <= ini and fim <= l["ate"]), None)
        print("     ", a, f"— liberado: {motivo}" if motivo else "")
        if not motivo:
            presos.append(a)
    print("✅" if not presos else "❌", "Área livre: nenhuma letra nossa embaixo do nome do canal, do título ou dos botões")
    return not presos


if __name__ == "__main__":
    alvo = Path(sys.argv[1])
    if alvo.suffix != ".mp4":
        alvo = RAIZ / "remotion" / "out" / f"{sys.argv[1]}.mp4"
    r = conferir(alvo)
    for a in r:
        print("❌", a)
    print("ÁREA LIVRE:", f"{len(r)} trecho(s) com letra coberta → {alvo.with_name(alvo.stem + '_area.jpg')}" if r else "✅ nenhuma letra coberta")
    sys.exit(1 if r and "--ok" not in sys.argv else 0)
