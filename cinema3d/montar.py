"""Junta as imagens do Blender com legenda, voz, música e efeitos (python do sistema, não o do Blender).
python3 cinema3d/montar.py <pasta_dos_quadros> <projeto> <plano.json> <saida.mp4>
plano.json: {"planos":[["A",3.7],...], "sons":[[arquivo, segundo, dB],...], "musica":[arquivo, dB]}
Opcionais: "musica":[[arquivo, começo, fim, de_onde, dB, entra, sai],...] (trechos) · "zoom":{"cena":[1,1.05]} · "tremor":[[segundo, px]] · "flash":[segundo]"""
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
        out.append([" ".join(x["palavra"] for x in g).strip(".,…!?: ").upper(), g[0]["inicio"], g[-1]["fim"]]); i += 1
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
    ent, filt, mix = ["-i", str(proj / "voz.mp3")], ["[1:a]aresample=48000,highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2,loudnorm=I=-15:TP=-1.5:LRA=7,apad,asplit=3[voz][chave][vs]"], ["[voz]"]
    mus = plano["musica"] if isinstance(plano["musica"][0], list) else [[plano["musica"][0], 0, dur, 0, plano["musica"][1], 0, 0]]
    for k, (m, a, b, off, db, fi, fo) in enumerate(mus):
        ent += ["-stream_loop", "-1", "-i", str(RAIZ / m)]
        filt.append(f"[{2 + k}:a]aresample=48000,loudnorm=I=-16:LRA=7:TP=-2,aresample=48000,aformat=channel_layouts=stereo,atrim={off}:{off + b - a},asetpts=PTS-STARTPTS,afade=t=in:d={max(fi, .01)},afade=t=out:st={max(0, b - a - max(fo, .02))}:d={max(fo, .02)},volume={db}dB,adelay={int(a * 1000)}:all=1[m{k}]")
    filt.append("".join(f"[m{k}]" for k in range(len(mus))) + f"amix=inputs={len(mus)}:normalize=0:duration=longest,apad[mus0]")
    filt.append(f"[mus0][chave]sidechaincompress=threshold=0.10:ratio=2:attack=20:release=300,asplit=2[mus][ms]"); mix.append("[mus]")
    for k, (arq, t, db) in enumerate(plano["sons"]):
        ent += ["-i", str(RAIZ / arq)]; n = 2 + len(mus) + k; mix.append(f"[s{k}]")
        filt.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{plano.get('max_som', 2.2)},afade=t=out:st={plano.get('max_som', 2.2) - .4}:d=0.4,volume={db}dB,adelay={int(t * 1000)}:all=1[s{k}]")
    filt.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{dur},afade=t=out:st={dur - plano.get('fade_fim', .15)}:d={plano.get('fade_fim', .15)}[a]")
    # o som sai primeiro; o volume final é um ganho único (sem "bombear") com limitador no pico
    st = proj / "saida" / "stems"; st.mkdir(parents=True, exist_ok=True)
    wav = str(Path(saida).with_suffix(".wav")); ent = ["-f", "lavfi", "-i", "anullsrc", *ent]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(filt), "-map", "[a]", "-t", str(dur), "-ar", "48000", wav,
                    "-map", "[vs]", "-t", str(dur), str(st / "voz_m.wav"), "-map", "[ms]", "-t", str(dur), str(st / "leito_m.wav")], check=True)   # camadas para o viitu.nota_som
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    ganho = -14 - float(json.loads(m[m.rindex("{"):m.rindex("}") + 1])["input_i"])
    fim = wav.replace(".wav", "_ar.wav")      # é este que vai ao ar (e o que o viitu.nota_som mede)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", f"volume={ganho:.2f}dB,aresample=192000,alimiter=limit=0.84:level=false:attack=3:release=60,aresample=48000", fim], check=True)
    if "--so-som" in sys.argv: return
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", fim,
           "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", saida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    zs = [z for p, d in plano["planos"] for n in [round(d * DES)] for a, b in [plano.get("zoom", {}).get(p, plano.get("zoom_padrao", [1, 1]))] for z in [a + (b - a) * q / max(1, n - 1) for q in range(n)]]
    for i, f in enumerate(lista):
        base = Image.open(f).convert("RGB"); w, h = base.size; z = zs[i]; dx = dy = 0
        for a, px in plano.get("tremor", []):      # tremida curta na batida
            q = i - round(a * DES)
            if 0 <= q < 4: k = px * (1 - q / 4) * (1 if q % 2 == 0 else -1) / W; dx += k * .6; dy += k; z = max(z, 1 + 2.2 * px / W)
        cx, cy = .5 + dx, .46 + dy; hw = .5 / z; cx = min(1 - hw, max(hw, cx)); cy = min(1 - hw, max(hw, cy))
        base = base.resize((W, H), Image.LANCZOS, box=((cx - hw) * w, (cy - hw) * h, (cx + hw) * w, (cy + hw) * h))
        for a in plano.get("flash", []):
            q = i - round(a * DES)
            if 0 <= q < 3: base = Image.blend(base, Image.new("RGB", (W, H), "white"), (.85, .45, .15)[q])
        for k in range(FPS // DES):
            t = i / DES + k / FPS; q = base
            for im, a, b in leg:
                if a - .02 <= t < b:
                    u = (t - a) / .16; e = 1.0 if u >= 1 else .74 + .44 * u if u < .75 else 1.07 - .28 * (u - .75)
                    c = im if e == 1 else im.resize((int(im.width * e), int(im.height * e)), Image.BICUBIC)
                    q = base.copy(); q.paste(c, ((W - c.width) // 2, int(H * .775) - c.height // 2), c)
            p.stdin.write(q.tobytes())
    p.stdin.close(); raise SystemExit(p.wait())


if __name__ == "__main__":
    main()
