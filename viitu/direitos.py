"""Revisão de DIREITOS AUTORAIS de todas as partes do vídeo (obrigatória antes de entregar).

Gera projetos/<p>/saida/direitos.md com cada elemento, a origem e o status:
  ✅ livre/licenciado · ⚠️ terceiro com crédito (pedir permissão) · ❌ bloqueia a entrega
Regras:
  - Voz: ElevenLabs (plano pago = uso comercial) ✅
  - Trilha, SFX e foley: gerados no ElevenLabs (assets/) ✅ · qualquer outro arquivo de áudio ❌
  - Fonte: Anton (licença OFL) ✅
  - Clipes: pixabay_* ✅ (licença Pixabay) · commons_* ✅ (ver creditos.txt) · dvids_* ✅ (domínio público, forças armadas dos EUA) · próprio_* ✅
            tiktok_*/bruto_*/ancora_* ⚠️ terceiro: precisa de crédito na descrição e, de preferência, permissão
  - Áudio ORIGINAL de clipe de terceiro ligado ❌ (risco de música com Content ID)
Uso: python -m viitu.direitos <projeto>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def revisar(projeto: str) -> bool:
    pasta = RAIZ / "projetos" / projeto
    cfg = json.loads((pasta / "cenas.json").read_text(encoding="utf-8"))
    permissoes = cfg.get("permissoes") or {}
    if not isinstance(permissoes, dict):          # lista vazia [] em projetos antigos
        permissoes = {}        # {"tiktok_1.mp4": "@user autorizou em 16/11 (print no Drive)"}
    creditos = cfg.get("creditos_descricao", "")
    linhas, bloqueia = [], False
    L = lambda st, item, origem: linhas.append(f"| {st} | {item} | {origem} |")
    L("✅", "Voz (narração)", "ElevenLabs, plano Starter com licença comercial")
    musica = cfg.get("musica", "curioso_documentario.mp3")
    if musica.startswith("app:"):              # arquivo SEM trilha; o dono adiciona a faixa licenciada no app do YouTube
        L("✅", f"Trilha: {musica[4:]}", "fora do arquivo; adicionada pelo dono no app do YouTube (licenciada para Shorts)")
    elif (RAIZ / "assets" / "musica" / musica).exists():
        livre = musica.startswith(("jogo_antigo/", "estilo_jogos/", "famosas_livres/"))
        L("✅", f"Trilha: {musica}", "biblioteca livre (CC0/domínio público, crédito na descrição)" if livre else "gerada no ElevenLabs Music (própria)")
    else:
        L("❌", f"Trilha: {musica}", "arquivo fora da biblioteca própria"); bloqueia = True
    L("✅", "Efeitos sonoros e foley", "assets/sfx e assets/foley, gerados no ElevenLabs (próprios)")
    L("✅", "Sons profissionais (camadas de foley)", "Sonniss GDC Game Audio Bundle: royalty-free, YouTube monetizado, sem crédito")
    L("✅", "Fonte da legenda", "Anton, licença SIL Open Font License")
    if any(c.get("animacao") for c in cfg["cenas"]):
        L("✅", "Animações explicativas", "desenhadas em código no Remotion (próprias)")
    vistos = set()
    for c in cfg["cenas"]:
        if c.get("animacao"):
            continue              # o clipe dessa cena fica coberto pela animação
        cl = c["clipe"]
        if cl in vistos:
            continue
        vistos.add(cl)
        if cl.startswith(("pixabay_", "pexels_", "commons_", "proprio_", "dvids_")):   # dono 05/12: Pexels/Pixabay dispensam permissão
            L("✅", cl, "Pixabay (licença livre)" if cl.startswith("pixabay") else "Pexels (licença livre, crédito na descrição)" if cl.startswith("pexels")
              else "DVIDS — forças armadas dos EUA, domínio público (obra do governo federal; crédito na descrição)" if cl.startswith("dvids")
              else ("Wikimedia Commons (ver creditos.txt)" if cl.startswith("commons") else "gravação própria"))
        else:
            perm = permissoes.get(cl)
            if perm:
                L("✅", cl, f"terceiro COM permissão: {perm}")
            else:
                L("⚠️", cl, "terceiro SEM permissão registrada: crédito obrigatório na descrição; pedir permissão")
            if any(x["clipe"] == cl and x.get("som_original") is True for x in cfg["cenas"]):
                L("❌", f"áudio original de {cl}", "ligado: pode ter música com Content ID → desligar"); bloqueia = True
    if any(not c.get("animacao") and not c["clipe"].startswith(("pixabay_", "commons_", "proprio_")) for c in cfg["cenas"]) and not creditos:
        L("❌", "créditos na descrição", "faltam (campo creditos_descricao no cenas.json)"); bloqueia = True
    md = ["# Direitos autorais — " + projeto, "", "| status | elemento | origem |", "|---|---|---|", *linhas, "",
          "**RESULTADO:** " + ("❌ NÃO ENTREGAR" if bloqueia else "✅ liberado (⚠️ = crédito na descrição + pedir permissão)")]
    if creditos:
        md += ["", "**Créditos para a descrição:** " + creditos]
    (pasta / "saida" / "direitos.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))
    return not bloqueia


if __name__ == "__main__":
    sys.exit(0 if revisar(sys.argv[1]) else 1)
