"""Tira a faixa de legenda de um vídeo de terceiro sem cortar a imagem (BÍBLIA §0j: texto por cima se cobre ou corta).

O que a faixa esconde num quadro aparece em outro, porque a câmera anda: acompanha o movimento quadro a quadro e
traz o pedaço de volta. Serve para cena plana (mesa, chão, parede) filmada com a câmera em movimento.

Uso: python3 -m viitu.tirar_faixa <entrada> <saida.mp4> <y0> <y1> <inicio> <dur>
"""

from __future__ import annotations

import subprocess
import sys

import cv2
import numpy as np


def _quadros(arq: str, ini: float, dur: float) -> list[np.ndarray]:
    v = cv2.VideoCapture(arq)
    fps = v.get(cv2.CAP_PROP_FPS) or 30
    v.set(cv2.CAP_PROP_POS_MSEC, ini * 1000)
    saida = []
    while len(saida) < round(dur * fps):
        ok, f = v.read()
        if not ok:
            break
        saida.append(f)
    return saida


def _passo(a: np.ndarray, b: np.ndarray, mascara: np.ndarray) -> np.ndarray:
    """Homografia que leva um ponto do quadro a para o quadro b (movimento pequeno entre vizinhos)."""
    ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    p = cv2.goodFeaturesToTrack(ga, 800, 0.005, 6, mask=mascara)
    if p is None or len(p) < 8:
        return np.eye(3)
    q, st, _ = cv2.calcOpticalFlowPyrLK(ga, gb, p, None, winSize=(31, 31), maxLevel=4)
    bom = st[:, 0] == 1
    if bom.sum() < 8:
        return np.eye(3)
    h, _ = cv2.findHomography(p[bom], q[bom], cv2.RANSAC, 2.0)
    return h if h is not None else np.eye(3)


def _ajusta(a: np.ndarray, b: np.ndarray, h: np.ndarray, mascara: np.ndarray) -> np.ndarray:
    """Acerta a homografia a→b olhando os dois quadros direto (tira o erro que se acumula de vizinho em vizinho)."""
    ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    p = cv2.goodFeaturesToTrack(ga, 800, 0.005, 6, mask=mascara)
    if p is None or len(p) < 12:
        return h
    q0 = cv2.perspectiveTransform(p, h)
    q, st, _ = cv2.calcOpticalFlowPyrLK(ga, gb, p, q0.astype(np.float32).copy(), winSize=(25, 25), maxLevel=2,
                                        flags=cv2.OPTFLOW_USE_INITIAL_FLOW)
    alt, larg = mascara.shape
    xy = q[:, 0].round().astype(int)
    dentro = (xy[:, 0] >= 0) & (xy[:, 0] < larg) & (xy[:, 1] >= 0) & (xy[:, 1] < alt)
    bom = (st[:, 0] == 1) & dentro & (np.abs(q - q0).sum(axis=(1, 2)) < 40)
    bom[bom] = mascara[xy[bom, 1], xy[bom, 0]] > 0      # o ponto não pode cair em cima da faixa
    if bom.sum() < 12:
        return h
    novo, _ = cv2.findHomography(p[bom], q[bom], cv2.RANSAC, 1.5)
    return novo if novo is not None else h


def tirar(entrada: str, saida: str, y0: int, y1: int, ini: float, dur: float) -> float:
    fs = _quadros(entrada, ini, dur)
    alt, larg = fs[0].shape[:2]
    mascara = np.full((alt, larg), 255, np.uint8)
    mascara[max(y0 - 6, 0):y1 + 6] = 0
    acum = [np.eye(3)]                                   # quadro 0 → quadro i
    for a, b in zip(fs, fs[1:]):
        acum.append(_passo(a, b, mascara) @ acum[-1])
    buraco = 255 - mascara
    limpos, resto = [], []
    for i, f in enumerate(fs):
        novo, falta = f.copy(), buraco.copy()
        for j in sorted(range(len(fs)), key=lambda j: abs(j - i))[1:]:
            h = _ajusta(fs[j], f, acum[i] @ np.linalg.inv(acum[j]), mascara)   # quadro j → quadro i
            img = cv2.warpPerspective(fs[j], h, (larg, alt), flags=cv2.INTER_LINEAR)
            val = cv2.warpPerspective(mascara, h, (larg, alt), flags=cv2.INTER_NEAREST)
            usa = (falta > 0) & (val > 250)
            novo[usa] = img[usa]
            falta[usa] = 0
            if not falta.any():
                break
        if falta.any():                                  # o que nenhum quadro mostrou: preenche pela vizinhança
            novo = cv2.inpaint(novo, falta, 4, cv2.INPAINT_TELEA)
        resto.append(float((falta > 0).sum()) / float((buraco > 0).sum()))
        limpos.append(novo)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{larg}x{alt}",
                          "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", saida],
                         stdin=subprocess.PIPE)
    for f in limpos:
        p.stdin.write(f.tobytes())
    p.stdin.close()
    p.wait()
    return sum(resto) / len(resto)


if __name__ == "__main__":
    a = sys.argv[1:]
    falta = tirar(a[0], a[1], int(a[2]), int(a[3]), float(a[4]), float(a[5]))
    print(f"{a[1]}: {falta:.0%} da faixa não apareceu em nenhum quadro (preenchido pela vizinhança)")
