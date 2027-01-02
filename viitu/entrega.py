"""TRAVA DE ENTREGA: nenhum vídeo vai para o dono sem passar aqui. Junta TODAS as verificações do projeto num
comando só (antes eram 4 soltas e dependiam de lembrar):

  1. planta da montagem (viitu.montagem: R1–R8 — repetição, 3D em bloco, gancho, qualidade, fotos, loop, SOM)
  2. revisão de enquadramento e telas de app (viitu.revisar)
  3. direitos e créditos (viitu.direitos)
  4b. SOM: pós-produção (viitu.som_final: mixagem depois do render, sidechain real, −14 LUFS) + SOM MEDIDO (bloqueia)
  4c. OUVIDO do Gemini: só com --gemini, 2ª opinião (não bloqueia: deu de 3 a 8,5 para o mesmo arquivo)
  Nada aqui depende do Gemini: todas as travas são medições próprias.
  4. auditoria técnica do mp4 (viitu.auditoria: loudness, efeito sobre a fala, cenas escuras, ritmo, loop;
     com Gemini se houver cota, sem ele se não houver)
  5. prancha 1 quadro/s em saida/prancha.jpg + a lista de conferência visual de edicao/reclamacoes.md

Resultado em saida/entrega.json. Código 1 = NÃO entregar.
Uso: python3 -m viitu.entrega <projeto>   (mp4 esperado em remotion/out/<projeto>.mp4)
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def _rodar(nome: str, cmd: list[str]) -> tuple[bool, str]:
    p = subprocess.run([sys.executable, "-m", *cmd], cwd=RAIZ, capture_output=True, text=True)
    saida = (p.stdout + p.stderr).strip()
    linhas = [l for l in saida.splitlines() if "HF Hub" not in l and "Warning" not in l]
    return p.returncode == 0, "\n".join(linhas[-12:])


def _tarjas(mp4: Path) -> list[float]:
    """Segundos (a cada 0,25 s) em que o topo ou o pé da tela (12%) fica preto enquanto o meio tem imagem."""
    import cv2
    cap, ruins, t = cv2.VideoCapture(str(mp4)), [], 0.3
    dur = cap.get(cv2.CAP_PROP_FRAME_COUNT) / (cap.get(cv2.CAP_PROP_FPS) or 30)
    while t < dur - 0.2:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, im = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(im, (108, 192)), cv2.COLOR_BGR2GRAY).astype(float)
        meio = g[60:130].mean()
        # tarja = preto PURO com BORDA RETA logo depois (sombra/corredor escuro vão escurecendo aos poucos)
        def faixa(linhas):                                   # linhas a partir da borda, para dentro
            n = 0
            while n < len(linhas) and linhas[n].mean() < 1.5 and linhas[n].std() < 1.5:
                n += 1
            return n >= 8 and n + 2 < len(linhas) and linhas[n + 1].mean() > 6     # preto puro e corte seco para a imagem
        if meio > 30 and (faixa(g[:60]) or faixa(g[::-1][:60])):
            ruins.append(round(t, 2))
        t += 0.25
    cap.release()
    return ruins


def entregar(projeto: str) -> bool:
    pasta = RAIZ / "projetos" / projeto
    mp4 = RAIZ / "remotion" / "out" / f"{projeto}.mp4"
    res = {}
    print(f"## Trava de entrega: {projeto}\n")

    # VÍDEO DESATUALIZADO (vd010, 19/11): o editor falhou em silêncio, o render usou o plano antigo e a trava liberou
    plano_pub = RAIZ / "remotion" / "public" / "plano.json"
    cen = pasta / "cenas.json"
    from viitu.montagem import hash_cenas
    pl = json.loads(plano_pub.read_text(encoding="utf-8")) if plano_pub.exists() else {}
    if pl.get("_cenas_hash"):          # compara o CONTEÚDO que muda o vídeo (anotar formato/créditos não exige render)
        velho = [] if pl["_cenas_hash"] == hash_cenas(json.loads(cen.read_text(encoding="utf-8"))) else ["cenas.json mudou depois do editar"]
    else:
        velho = [n for n, arq in (("plano de som/cenas (editar)", plano_pub), ("vídeo final (render)", mp4))
                 if not arq.exists() or arq.stat().st_mtime < cen.stat().st_mtime]
    if not pl.get("_cenas_hash") and mp4.exists() and plano_pub.exists() and mp4.stat().st_mtime < plano_pub.stat().st_mtime:
        velho.append("vídeo final mais velho que o plano (renderizar de novo)")   # com impressão: só o SOM mudou, a imagem é a mesma
    res["atualizado"] = not velho
    print(("✅" if not velho else "❌"), "0. Vídeo gerado a partir do cenas.json atual" + (f" — desatualizado: {velho}" if velho else ""))
    # DECUPAGEM (cérebro de editor, dono 19/11): a folha de cenas tem que existir e ser do cenas.json atual
    dec = pasta / "saida" / "decupagem.jpg"
    cfg_e = json.loads(cen.read_text(encoding="utf-8"))
    from viitu.montagem import em_dia
    res["decupagem"] = em_dia(dec, cen, cfg_e)
    print(("✅" if res["decupagem"] else "❌"), "0b. Decupagem conferida antes do render"
          + ("" if res["decupagem"] else f" — rode: python3 -m viitu.decupagem {projeto} e CONFIRA a folha"))
    # PARTE POR PARTE (dono, 20/11): cada parte do roteiro renderizada e conferida antes do render completo
    from viitu.partes import _partes
    esperadas = [f"{n}_{nome}.jpg" for n, (nome, *_r) in enumerate(_partes(pasta, cfg_e["cenas"]), 1)]
    dir_p = pasta / "saida" / "partes"
    faltam_p = [e for e in esperadas if not em_dia(dir_p / e, cen, cfg_e)]
    res["partes"] = not faltam_p
    print(("✅" if not faltam_p else "❌"), "0c. Partes conferidas uma a uma (viitu.partes)"
          + (f" — faltam/antigas: {faltam_p}" if faltam_p else ""))
    # TARJA PRETA (vd014 v2, 24/11): zoom/alvo empurrou o recorte para a borda preta do vídeo de origem
    tarjas = _tarjas(mp4) if mp4.exists() else []
    res["tarja"] = not tarjas
    print(("✅" if not tarjas else "❌"), "0d. Sem faixa preta na tela" + (f" — em {tarjas} s (ajustar zoom/alvo da cena)" if tarjas else ""))
    # ÁREA LIVRE (dono 29/12, #56): letra embaixo do nome do canal/título/botões, medida no arquivo pronto
    from viitu.area_livre import do_projeto
    res["area_livre"] = do_projeto(projeto, mp4) if mp4.exists() else False
    from viitu.enquadramento import pendencias as _enq
    pend = _enq(projeto); [print("❌ " + x) for x in pend]
    res["enquadramento"] = not pend
    from viitu.montagem import checar
    erros, avisos = checar(projeto)
    res["montagem"] = not erros
    print(("✅" if not erros else "❌"), "1. Planta da montagem (R1–R8)")
    for e in erros:
        print("     ❌", e)
    for a in avisos:
        print("     ⚠️", a)

    ok, txt = _rodar("revisar", ["viitu.revisar", projeto])
    res["revisar"] = ok
    print(("✅" if ok else "❌"), "2. Revisão de enquadramento/telas de app")
    if not ok:
        print("    " + txt.replace("\n", "\n    "))

    ok, txt = _rodar("direitos", ["viitu.direitos", projeto])
    res["direitos"] = ok and "❌" not in txt.split("RESULTADO")[-1]
    print(("✅" if res["direitos"] else "❌"), "3. Direitos e créditos")

    if not mp4.exists():
        res["auditoria"] = False
        print("❌ 4. Auditoria: mp4 não encontrado em", mp4.relative_to(RAIZ))
    else:
        # 4b. SOM: pós-produção (mixagem depois do render) + medição objetiva — bloqueia. Gemini = 2ª opinião.
        from viitu.som_final import montar
        info = montar(projeto)
        falhas = [k for k, m in info["medidas"].items() if not m["ok"]]
        res["som_medido"] = not falhas
        print(("✅" if not falhas else "❌"), "4b. Som medido (música sob a voz, respira, efeitos, impacto, nada sobre a voz)"
              + (f" — falhou: {falhas}" if falhas else ""))
        # 4c. NOTA DE SOM no arquivo que vai ao ar, ouvido como no celular (dono 25/12: "sempre a melhor qualidade mixada")
        from viitu import nota_som
        ns = nota_som.medir(projeto, mp4)
        (pasta / "saida" / "nota_som.json").write_text(json.dumps(ns, ensure_ascii=False, indent=1), encoding="utf-8")
        nota_som.mostrar(ns)
        res["nota_som"] = ns["liberado"]
        # 4d. RÉGUA: a ficha do vídeo completa, com o som
        from viitu import regua
        res["regua"] = regua.conferir(projeto, "som")
        ok, txt = _rodar("auditoria", ["viitu.auditoria", projeto, str(mp4)] + ([] if "--gemini" in sys.argv else ["--sem-gemini"]))
        aud = pasta / "saida" / "auditoria.md"
        graves = [l for l in aud.read_text(encoding="utf-8").splitlines() if "❌" in l] if aud.exists() else []
        res["auditoria"] = ok and not graves
        print(("✅" if res["auditoria"] else "❌"), "4. Auditoria técnica (som, loudness, ritmo, loop)")
        for g in graves[:8]:
            print("     ", g.strip())
        if "--gemini" in sys.argv:                       # 2ª opinião só quando pedida (dono: "não dependa do Gemini")
            from viitu.ouvido import ouvir
            nota, txt = ouvir(str(mp4))
            (pasta / "saida" / "ouvido.md").write_text(txt, encoding="utf-8")
            print(f"ℹ️ 4c. Ouvido do Gemini (2ª opinião, não bloqueia): {nota}/10 — saida/ouvido.md")
        prancha = pasta / "saida" / "prancha.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-vf", "fps=1,scale=180:-1,tile=9x4",
                        "-frames:v", "1", str(prancha)], check=False)
        print(f"👁 5. Prancha para OLHAR: {prancha.relative_to(RAIZ)}")
        print("     Conferir (edicao/reclamacoes.md): cena entendida em 1 s · ação na palavra · pessoa real quando a "
              "frase fala de alguém · 3D com física certa · sem logo/legenda de terceiro · legenda sem cobrir o sujeito")

    tudo = all(res.values())
    (pasta / "saida" / "entrega.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nENTREGA:", "LIBERADA ✅ (depois de olhar a prancha)" if tudo else "BLOQUEADA ❌ — corrigir antes de mandar ao dono")
    return tudo


if __name__ == "__main__":
    sys.exit(0 if entregar([a for a in sys.argv[1:] if not a.startswith('--')][0]) else 1)
