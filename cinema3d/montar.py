"""Junta as imagens do Blender com legenda, voz, música e efeitos (python do sistema, não o do Blender).
python3 cinema3d/montar.py <pasta_dos_quadros> <projeto> <plano.json> <saida.mp4>
plano.json: {"planos":[["A",3.7],...], "sons":[[arquivo, segundo, dB],...], "musica":[arquivo, dB]}"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
RAIZ = Path(__file__).resolve().parent.parent
W, H, FPS, DES = 1080, 1920, 24, 12       # 24 quadros no arquivo, 12 desenhos por segundo (cadência de massinha)
FONTE = ImageFont.truetype(str(Path(__file__).parent / "fontes" / "LilitaOne.ttf"), 132)


def legendas(palavras):
    """1–2 palavras por vez, branca, contorno marrom; a palavra curta anda junto com a seguinte."""
    out, i = [], 0
    while i < len(palavras):
        g = [palavras[i]]
        while i + 1 < len(palavras) and len(g) < 3 and len(" ".join(x["palavra"] for x in g)) <= 3 and g[-1]["palavra"][-1] not in ".,!?…": i += 1; g.append(palavras[i])
        out.append([" ".join(x["palavra"] for x in g).strip(".,…!? ").upper(), g[0]["inicio"], g[-1]["fim"]]); i += 1
    for a, b in zip(out, out[1:]): a[2] = b[1]
    out[-1][2] += .3
    return out


def cartao(txt):
    f = FONTE; d = ImageDraw.Draw(Image.new("L", (1, 1)))
    while d.textlength(txt, font=f) > W * .84: f = f.font_variant(size=f.size - 6)
    x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f, stroke_width=16)
    im = Image.new("RGBA", (x1 - x0 + 24, y1 - y0 + 34)); d = ImageDraw.Draw(im); o = (12 - x0, 12 - y0)
    d.text((o[0], o[1] + 9), txt, font=f, fill="#3A231C", stroke_width=16, stroke_fill="#3A231C")
    d.text(o, txt, font=f, fill="#FFFFFF", stroke_width=14, stroke_fill="#3A231C")
    return im


def main():
    pasta, proj, plano, saida = Path(sys.argv[1]), RAIZ / "projetos" / sys.argv[2], json.loads(Path(sys.argv[3]).read_text()), sys.argv[4]
    leg = [(cartao(t), a, b) for t, a, b in legendas(json.loads((proj / "palavras.json").read_text()))]
    lista = [f for p, d in plano["planos"] for f in [pasta / f"{p}_{q:03d}.png" for q in range(round(d * DES))]]
    dur = len(lista) / DES
    ent, filt, mix = ["-i", str(proj / "voz.mp3")], ["[1:a]aresample=48000,highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2,loudnorm=I=-15:TP=-1.5:LRA=7,apad,asplit=2[voz][chave]"], ["[voz]"]
    m, db = plano["musica"]; ent += ["-stream_loop", "-1", "-i", str(RAIZ / m)]
    filt.append(f"[2:a]aresample=48000,loudnorm=I=-16,volume={db}dB[mus0];[mus0][chave]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=350[mus]"); mix.append("[mus]")
    for k, (arq, t, db) in enumerate(plano["sons"]):
        ent += ["-i", str(RAIZ / arq)]; n = 3 + k; mix.append(f"[s{k}]")
        filt.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{plano.get('max_som', 2.2)},afade=t=out:st={plano.get('max_som', 2.2) - .4}:d=.4,volume={db}dB,adelay={int(t * 1000)}:all=1[s{k}]")
    filt.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{dur},afade=t=out:st={dur - .15}:d=.15,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *ent, "-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[a]",
           "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", saida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    ult = None
    for i, f in enumerate(lista):
        base = Image.open(f).convert("RGB").resize((W, H), Image.LANCZOS)
        for k in range(FPS // DES):
            t = i / DES + k / FPS; q = base
            for im, a, b in leg:
                if a - .02 <= t < b:
                    u = (t - a) / .16; e = 1.0 if u >= 1 else .72 + .40 * u if u < .7 else 1.0 + .0 + (1 - u) * .0 + .0
                    c = im if e == 1 else im.resize((int(im.width * e), int(im.height * e)), Image.BICUBIC)
                    q = base.copy(); q.paste(c, ((W - c.width) // 2, int(H * .665) - c.height // 2), c)
            p.stdin.write(q.tobytes())
    p.stdin.close(); raise SystemExit(p.wait())


if __name__ == "__main__":
    main()
