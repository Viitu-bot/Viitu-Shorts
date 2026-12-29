"""PLANTA DA MONTAGEM: trava automática ANTES do render, feita das reclamações recorrentes do dono.

Cada regra aqui nasceu de uma reclamação real (catálogo completo: edicao/reclamacoes.md). Roda sobre o cenas.json +
palavras.json (tempos reais da voz) e os arquivos dos clipes. Com qualquer ❌ o editor NÃO monta o vídeo.

  R1 REPETIÇÃO   cada arquivo de clipe entra em no máximo 2 cenas (curto ou longo, tanto faz: o dono vê o mesmo
                 avião/cenário e sente repetição). Exceção: a última cena pode voltar ao clipe do gancho em OUTRO momento (loop). Variedade mínima:
                 fontes diferentes ≥ 60% das cenas reais.
  R2 3D EM BLOCO o 3D é a EXPLICAÇÃO: um bloco contínuo só (nenhum clipe real no meio), de 4 s a 45% do vídeo.
                 Clipe real vem ANTES (gancho/contexto) e DEPOIS (prova/virada), nunca cortando o 3D.
  R3 GANCHO      1ª cena = vídeo real (nunca foto, nunca 3D), sujeito grande, clipe ≥ 720p.
  R4 QUALIDADE   todo clipe real ≥ 720 px no lado menor, nítido (cena lisa de verdade, ≥ 12: "suave_ok") e com movimento; < 720p só com
                 "baixa_res_ok": "<motivo>" e nunca no gancho.
  R5 FOTO        no máximo 2 fotos, nunca no gancho, nunca seguidas.
  R6 LOOP        a última cena NÃO repete o quadro da primeira (mesmo clipe e mesmo segundo) — dono 13/12, #41.
  R8 SOM         sound design é parte da planta, não enfeite: todo bloco 3D tem sfx amarrado a CADA evento + entrada;
                 o gancho tem som de AÇÃO; nas outras cenas, só quando o som certo EXISTE (BÍBLIA §4); há virada
                 (impacto_em → riser/vácuo/boom) e música definida. Dono (18/11): "parece que só pôs um em cima do outro".
  R9 RITMO      cena real > 3 s (sem "acao_continua") e vista 3D > 3,5 s barram: corte a cada 2–3 s (vd004).
  R10 PARECIDAS duas cenas seguidas com quadro parecido (forma+cor ≥ 0,85) barram — intercalar perto/longe (dono 24/11).
  R11 VOZ LENTA < 3,0 palavras/s barra (dono 24/11, mediana 3,07 nos vídeos dele).
  R18 MÚSICA     trilha ausente, fora da biblioteca de jogo antigo ou igual à do vídeo anterior barra — dono 27/11.
  R16 OLHAR      cena real sem "alvo" medido ou com câmera parada (zoom < 0,12) barra — dono 28/11.
  R17 3D         vídeo sem bloco 3D do mecanismo barra (exceção: "sem_3d" com o motivo do dono) — dono 28/11.
  R20 ROTEIRO    (vd026+) roteiro reprovado pelo verificador viitu/roteiro_lint.py (enchimento, resposta cedo, sem Mapa do espectador…) — dono 01/12.
  R26 FORMATO    (vd078+) repaginada do dono 29/12: formato "cena_real", 15–25 s, cena viral conferida (≥ 3 mi) ou imagem livre forte, a pessoa/ação
                 na cena 1, 3D só como inserção de até 4 s e sem boneco do canal. Nesses vídeos o R17 (3D obrigatório) não vale.
  R25 ESTILO     (vd063+) som_v2 (mixagem da ponte, dono 23/12) + visual_v2 + estetica "exagero_limpo" (dono 25/12) obrigatórios.
  R24 RÉGUA      (vd063+) ficha do vídeo (viitu.regua) respondida até a etapa das cenas; nota 0 em critério-trava barra.
  R23 SUJEITO    (AVISO, não barra; dono 16/12 "não quero ficar barrando") (vd051+) tema específico (pessoa/coisa/lugar/evento): o cenas.json declara "sujeito" e o gancho + ≥ 40% das cenas mostram o
                 SUJEITO ("_sujeito": true); pessoa nunca é figurante de banco: só 3D do personagem do canal ou foto/clipe REAL dela
                 (commons_*) — dono 15/12, reclamação #42. Tema de mecanismo/geral: "sujeito": {"tipo": "generico"}.
  R22 SOM ORIGINAL (vd026+) toda cena precisa de "som_original": false (áudio do clipe de terceiro vazou no 3D) — dono 01/12.
  R21 SENSAÇÃO   (vd026+) cena sem _sensacao, duas seguidas iguais, ou cena real sem _enquadramento (rosto/ação/POV no centro) — dono 01/12.
  R19 3D BONITO  (vd025+) 3D sem modelo real (useModelo/usePersonagem) ou sem céu HDRI, ou com gente de cápsula/caixa,
                 barra (exceção: "3d_primitivo_autorizado" com o motivo do dono) — dono 29/11.
  R15 TRAVADO    cena real com < 15 quadros novos/s (câmera lenta falsa que repete quadros) barra — dono 27/11.
  R14 TRECHO     cena real cujo pedaço usado atravessa um corte interno do clipe (triagem) barra — todas de uma vez (dono 26/11).
  R13 TARJA      clipe com faixa preta embutida (letterbox/pillarbox) no trecho usado barra ANTES do render — dono 26/11.
  R12 PRETO E BRANCO cena real sem cor (saturação média < 18 em 3 quadros) barra — dono 24/11 e 26/11 ("vou ficar puto").
  R7 CENA LONGA  cena real ≥ 4 s sem "manter" vira o mesmo plano parado na tela (o editor divide, mas repete o clipe).

Exceção registrada: "bloco_3d_longo": "<pedido do dono>" no cenas.json (vd008: o dono pediu o tanque aberto em 3D).

Uso: python3 -m viitu.montagem <projeto>       (o editar chama sozinho; --forcar pula a trava, só com aval do dono)
"""
from __future__ import annotations

import hashlib
import json
import re
import math
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
FOTO = (".jpg", ".jpeg", ".png", ".webp")
MAX_USOS = 1          # dono 24/11 (vd016): "imagens muito próximas" — cada fonte entra UMA vez (loop/bruto à parte)
MIN_VARIEDADE = 0.6
RAIZ_PROJ = Path(__file__).resolve().parent.parent
CORTE_MAX = 3.0       # BÍBLIA/CLAUDE.md: corte a cada 2–3 s
ACAO_MAX = 4.5        # cena de ação que precisa terminar na tela (dono 28/11)
MEDIA_MAX = 2.5       # média das cenas reais do vídeo (alvo 1,5–2,5 s; vd004 = 1,76 s)
CORTE_MAX_3D = 3.5
PARECIDO_MAX = 0.85
RITMO_MIN = 3.0
MIN_RES = 600          # px úteis no lado menor da tela vertical (horizontal 1080p recortado = 607)


SAT_MIN = 18          # saturação média (0–255) abaixo disso = preto e branco (R12)


def _dimensoes(arq: Path) -> tuple[int, int]:
    s = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(arq)], capture_output=True, text=True).stdout.strip().split(",")
    try:
        return int(s[0]), int(s[1])
    except (ValueError, IndexError):
        return 0, 0


def _guardada(nome: str, arq: Path, args: tuple, medir):
    """Medida de um trecho de clipe, guardada por arquivo (caminho + tamanho + hora de gravação) + argumentos: a montagem roda várias
    vezes por vídeo (montagem, editor, entrega) e relia tudo do zero (vd079, 29/12: mais de 2 min por rodada). Clipe trocado = mede de novo."""
    try:
        st = arq.stat()
    except OSError:
        return medir()
    chave = hashlib.sha1(f"v1|{nome}|{arq.resolve()}|{st.st_size}|{st.st_mtime_ns}|{args}".encode()).hexdigest()
    f = Path.home() / ".cache" / "viitu" / "medidas" / f"{chave}.json"
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    r = medir()
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_suffix(f".{id(r)}.tmp")
    tmp.write_text(json.dumps(r), encoding="utf-8")
    tmp.replace(f)
    return r


def _nitidez_movimento(arq: Path, t0: float, dur: float) -> tuple[float, float]:
    return tuple(_guardada("nitidez", arq, (t0, dur), lambda: _medir_nitidez(arq, t0, dur)))


def _medir_nitidez(arq: Path, t0: float, dur: float) -> tuple[float, float]:
    """Nitidez (variância do Laplaciano, em 540 px) e movimento médio (diferença entre quadros) no trecho usado."""
    cap = cv2.VideoCapture(str(arq))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    nit, mov, ant = [], [], None
    pos = int(t0 * fps)
    cap.set(cv2.CAP_PROP_POS_FRAMES, pos)          # um salto só; o resto é leitura em sequência
    img = None
    for k in range(6):
        alvo = int((t0 + dur * k / 5) * fps)
        ok = True
        while pos <= alvo and ok:
            ok = cap.grab() if pos < alvo else True
            if pos == alvo:
                ok, img = cap.read()
            pos += 1
        if not ok or img is None:
            break
        g = cv2.cvtColor(cv2.resize(img, (540, int(540 * img.shape[0] / img.shape[1]))), cv2.COLOR_BGR2GRAY)
        nit.append(cv2.Laplacian(g, cv2.CV_64F).var())
        if ant is not None and ant.shape == g.shape:
            mov.append(float(np.mean(cv2.absdiff(g, ant))))
        ant = g
    cap.release()
    return (float(np.median(nit)) if nit else 0.0, float(np.mean(mov)) if mov else 0.0)


def _tarja(arq: Path, ini: float) -> list[int]:
    """[largura, altura] útil do trecho (sem faixa preta), ou [] quando não dá para medir."""
    def medir():
        r = subprocess.run(["ffmpeg", "-nostdin", "-ss", f"{ini:.2f}", "-t", "1.2", "-i", str(arq),
                            "-vf", "cropdetect=24:2:0", "-f", "null", "-"], capture_output=True, text=True).stderr
        cortes = [tuple(map(int, m.split(":"))) for m in re.findall(r"crop=(\d+:\d+:\d+:\d+)", r)]
        return [max(x[0] for x in cortes), max(x[1] for x in cortes)] if cortes else []
    return _guardada("tarja", arq, (round(ini, 2),), medir)


def _quadros_novos(arq: Path, ini: float, dur: float) -> int:
    """Quantos quadros DIFERENTES o trecho tem (câmera lenta que repete quadro parece engasgo)."""
    return _guardada("novos", arq, (round(ini, 2), round(dur, 2)), lambda: subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "info", "-ss", f"{ini:.2f}", "-t", f"{dur:.2f}", "-i", str(arq),
         "-vf", "mpdecimate,showinfo", "-f", "null", "-"], capture_output=True, text=True).stderr.count("pts_time:"))


def _medir_antes(pasta: Path, cenas: list[dict], tempos: list, reais: list[bool]) -> None:
    """Mede todas as cenas em paralelo (3 por vez) e guarda; as travas abaixo só leem o resultado."""
    def uma(k: int) -> None:
        c, arq = cenas[k], pasta / "clipes" / cenas[k]["clipe"]
        ini, dur = float(c.get("inicio", 0)), tempos[k][1] - tempos[k][0]
        _nitidez_movimento(arq, ini, max(dur * float(c.get("velocidade", 1.0)), 0.5))
        _tarja(arq, ini)
        _quadros_novos(arq, ini, max(dur * float(c.get("velocidade") or 1), 0.5))
        for dt in (0.3, 0.4, 0.9, 1.5):
            _quadro(arq, ini + dt)
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(uma, [k for k, real in enumerate(reais) if real and (pasta / "clipes" / cenas[k]["clipe"]).exists()]))


def _tempos(pasta: Path, cenas: list[dict]) -> list[tuple[float, float]]:
    from viitu.editar import achar_palavra
    palavras = json.loads((pasta / "palavras.json").read_text(encoding="utf-8"))
    ini, ult = [], 0
    for c in cenas:
        i = achar_palavra(palavras, c["em"], ult)
        ult = i
        ini.append(0.0 if not ini else palavras[i]["inicio"])
    fim = palavras[-1]["fim"]
    return [(a, (ini[k + 1] if k + 1 < len(ini) else fim)) for k, a in enumerate(ini)]


def carimbar(arq, cfg: dict) -> None:
    """Guarda ao lado da prancha/folha a impressão digital das cenas que ela mostra."""
    arq.with_suffix(".hash").write_text(hash_cenas(cfg), encoding="utf-8")


def em_dia(arq, cen, cfg: dict) -> bool:
    """A prancha/folha vale se foi feita depois do cenas.json OU se as cenas que mudam a imagem são as mesmas (vd081, 29/12:
    liberar a marca do tijolo é anotação e fazia refazer tudo)."""
    h = arq.with_suffix(".hash")
    return arq.exists() and (arq.stat().st_mtime >= cen.stat().st_mtime or (h.exists() and h.read_text().strip() == hash_cenas(cfg)))


def hash_cenas(cfg: dict) -> str:
    """Impressão digital do que MUDA O VÍDEO (cenas, música, CTA, destaques…); ignora anotações (formato, _funcao,
    créditos). A entrega compara com a impressão guardada no plano na hora do editar."""
    import hashlib
    ign = {"formato", "creditos_descricao", "permissoes", "area_livre_ok"}   # anotações: não mudam a imagem
    limpo = {k: v for k, v in cfg.items() if not k.startswith("_") and k not in ign}
    limpo["cenas"] = [{k: v for k, v in c.items() if not k.startswith("_")} for c in cfg.get("cenas", [])]
    return hashlib.sha1(json.dumps(limpo, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def checar(projeto: str) -> tuple[list[str], list[str]]:
    pasta = RAIZ / "projetos" / projeto
    cfg = json.loads((pasta / "cenas.json").read_text(encoding="utf-8"))
    cenas = cfg["cenas"]
    tempos = _tempos(pasta, cenas)
    total = tempos[-1][1]
    erros, avisos = [], []
    eh_3d = [bool(c.get("animacao")) for c in cenas]
    eh_foto = [c["clipe"].lower().endswith(FOTO) and not eh_3d[k] for k, c in enumerate(cenas)]
    ultima = len(cenas) - 1
    loop_ok = cenas[ultima]["clipe"] == cenas[0]["clipe"]
    _medir_antes(pasta, cenas, tempos, [not a and not b for a, b in zip(eh_3d, eh_foto)])

    # RF formato (edicao/formatos.json): declarado e com as exigências do formato
    fmts = json.loads((RAIZ / "edicao" / "formatos.json").read_text(encoding="utf-8"))
    fmt = cfg.get("formato")
    if fmt not in fmts or fmt.startswith("_"):
        erros.append(f"RF FORMATO: declare \"formato\" no cenas.json ({', '.join(k for k in fmts if not k.startswith('_'))}).")
    else:
        F = fmts[fmt]
        dmin, dmax = F["duracao_s"]
        if not dmin - 1 <= total <= dmax + 2:
            avisos.append(f"RF {fmt}: duração {total:.1f} s fora de {dmin}–{dmax} s.")
        for ex in F.get("exige", []):
            if ex == "bruto_cronologico" and not cfg.get("bruto_cronologico"):
                erros.append(f"RF {fmt}: exige \"bruto_cronologico\" (um bruto em ordem).")
            if ex == "marca_erro" and not any(c.get("marca_erro") == "x" for c in cenas):
                erros.append(f"RF {fmt}: exige o X vermelho no jeito errado (\"marca_erro\": \"x\").")
            if ex == "numero_na_tela" and not any(c.get("contador") for c in cenas):
                erros.append(f"RF {fmt}: exige o contador no número principal (\"contador\").")
            if ex == "rehook_6s" and not any(4.5 <= tempos[k][0] <= 7.5 for k, c in enumerate(cenas)
                                            if any(i in c["em"] for i in cfg.get("impacto_em", []))):
                erros.append(f"RF {fmt}: exige re-hook (impacto_em) entre 4,5 e 7,5 s.")
    # R0 roteiro em partes (BÍBLIA §1): [GANCHO] [INÍCIO] [MEIO] [FINAL] [CTA] e loop sem ponto final
    rot = pasta / "roteiro.md"
    if rot.exists():
        txt = rot.read_text(encoding="utf-8")
        import re as _re
        _num = _re.match(r"vd(\d+)", projeto)
        regras_24_11 = bool(_num) and int(_num.group(1)) >= 16          # regras do dono de 24/11 valem do vd016 em diante
        regras_28_11 = bool(_num) and int(_num.group(1)) >= 24          # CTA-PONTE do dono (28/11) do vd024 em diante
        partes = ("[GANCHO]", "[INÍCIO]", "[MEIO]", "[FINAL]") + (() if regras_24_11 and not regras_28_11 else ("[CTA]",))
        faltam = [p for p in partes if p not in txt]
        if faltam:
            erros.append(f"R0 ROTEIRO SEM AS PARTES DO DONO: faltam {faltam} (edicao/BIBLIA.md §1).")
        if _num and int(_num.group(1)) >= 26:     # R20 ESCADA BEM ESCRITA (dono 01/12, vd026): verificador de roteiro
            try:
                from viitu.roteiro_lint import checar as _lint
                _e, _a, _i = _lint(rot, exigir_mapa=True)
                erros += [f"R20 ROTEIRO: {x}" for x in _e]
                avisos += [f"R20 ROTEIRO: {x}" for x in _a]
            except Exception as ex:               # nunca deixar o verificador sumir em silêncio
                erros.append(f"R20 ROTEIRO: verificador falhou ({ex}).")
            if not cfg.get("revisao_pt_ok"):       # revisor de português independente (viitu/revisor_pt.py)
                _rev = pasta / "revisao_pt.md"
                if not _rev.exists() or _rev.stat().st_mtime < rot.stat().st_mtime:
                    erros.append("R20 ROTEIRO: o revisor de português não rodou DEPOIS da última edição do roteiro "
                                 f"(python3 -m viitu.revisor_pt {projeto}).")
                else:
                    _m = _re.search(r"GRAVES:\s*(\d+)", _rev.read_text(encoding="utf-8"))
                    if not _m:
                        erros.append("R20 ROTEIRO: revisão de português sem resposta utilizável — rodar de novo (ou \"revisao_pt_ok\" do dono).")
                    elif int(_m.group(1)) > 0:
                        erros.append(f"R20 ROTEIRO: o revisor de português achou {_m.group(1)} problema(s) GRAVE(s) — ver projetos/{projeto}/revisao_pt.md")
        try:
            fim_voz = txt.split("TEXTO FINAL PARA A VOZ")[1].split("##")[0].strip().splitlines()[-1].lower()
        except IndexError:
            fim_voz = ""
        if regras_28_11:
            # CTA-PONTE (dono 28/11 via /conselho: "parece que o vídeo foi interrompido… CTA inteligente que liga algo que está
            # sendo falado/mostrado"): o CTA entra enquanto a prova ainda está na tela e EMENDA no loop; nunca é despedida.
            # Tipos alternam vídeo a vídeo: "pergunta" (provoca comentário) e "elogio" (modelo martim-pescador, inscrição).
            tipo = cfg.get("cta_tipo")
            if tipo not in ("pergunta", "elogio"):
                erros.append("R0 CTA: marcar \"cta_tipo\": \"pergunta\" ou \"elogio\" no cenas.json (alternando vídeo a vídeo).")
            elif cfg.get("video_anterior"):
                # ORDEM DA AGENDA (24/12): o número da pasta nem sempre é a ordem de publicação (01/01 18h sai o vd057)
                p_ant = RAIZ_PROJ / "projetos" / cfg["video_anterior"]
                t_ant = None
                if (p_ant / "cenas.json").exists():
                    t_ant = json.loads((p_ant / "cenas.json").read_text(encoding="utf-8")).get("cta_tipo")
                elif (p_ant / "roteiro.md").exists():
                    m_ant = re.search(r"CTA-ponte = \*\*(\w+)\*\*", (p_ant / "roteiro.md").read_text(encoding="utf-8"))
                    t_ant = m_ant.group(1).lower() if m_ant else None
                if t_ant == tipo:
                    erros.append(f"R0 CTA: mesmo tipo do vídeo anterior na agenda ({p_ant.name}: {tipo}); alternar pergunta/elogio.")
            else:
                ant = sorted(x for x in (RAIZ_PROJ / "projetos").glob("vd*/cenas.json") if x.parent.name < pasta.name)
                ant = [x for x in ant if json.loads(x.read_text(encoding="utf-8")).get("cta_tipo")
                       and not pasta.name.startswith(x.parent.name.split("_")[0] + "_v")]   # versão nova do mesmo vídeo
                if ant and json.loads(ant[-1].read_text(encoding="utf-8")).get("cta_tipo") == tipo:
                    erros.append(f"R0 CTA: mesmo tipo do vídeo anterior ({ant[-1].parent.name}: {tipo}); o dono quer alternar pergunta/elogio.")
            proib = [w for w in ("da próxima vez", "moral", "resumindo", "tchau", "até a próxima", "valeu") if w in fim_voz]
            if proib:
                erros.append(f"R0 FINAL COM DESPEDIDA: {proib} — o CTA emenda no gancho, nunca encerra.")
        elif regras_24_11:
            # FINAL SEM ENCERRAMENTO (dono 24/11, queda nos últimos 5 s do vd004): termina na revelação ou emenda no gancho;
            # proibido resumo, moral, "da próxima vez", CTA pedindo inscrição/like no fim (vd016–vd023)
            proib = [w for w in ("inscrev", "like", "curt", "segue", "comenta", "da próxima vez", "lembra", "moral", "resumindo")
                     if w in fim_voz]
            if proib or "[CTA]" in txt:
                erros.append(f"R0 FINAL COM ENCERRAMENTO: a última frase tem {proib or ['[CTA]']} — o vídeo termina na última palavra "
                             "da revelação ou emenda no gancho (dono 24/11).")
        try:
            voz_txt = txt.split("TEXTO FINAL PARA A VOZ")[1].split("##")[0].strip()
            if voz_txt.rstrip().endswith("."):
                erros.append("R0 LOOP: o texto da voz termina em ponto final; tem que fechar em conjunção suspensa.")
        except IndexError:
            pass

    # R1 repetição
    usos = defaultdict(list)
    for k, c in enumerate(cenas):
        if eh_3d[k] or (k == ultima and loop_ok):
            continue
        usos[c["clipe"]].append(k + 1)
    # BRUTO CRONOLÓGICO (BÍBLIA §5): o arquivo marcado pode estar em muitas cenas SE cada uma for uma etapa nova:
    # inícios sempre crescentes e ≥ 1,5 s de distância (nada de voltar ao mesmo trecho)
    # ARQUIVO LIVRE (vd017): filme longo de arquivo usado fora de ordem — vale se cada trecho for OUTRO momento (≥ 2,5 s
    # de distância entre os inícios; nada de repetir o mesmo plano)
    for livre in cfg.get("bruto_livre", []):
        if livre in usos:
            ts = sorted(cenas[k - 1].get("inicio", 0) for k in usos[livre])
            try:                                       # tomadas diferentes (cortes internos do vídeo) = momentos diferentes
                tr = json.loads((pasta / "clipes" / "triagem.json").read_text(encoding="utf-8"))[livre]["trechos_utilizaveis"]
            except (OSError, KeyError, ValueError):
                tr = []
            mesmo = lambda x, y: any(a0 <= x < a1 and a0 <= y < a1 for a0, a1 in tr) if tr else True
            if any(b2 - a2 < 2.5 and mesmo(a2, b2) for a2, b2 in zip(ts, ts[1:])):
                erros.append(f"R1 ARQUIVO REPETIDO: {livre} usa trechos colados (inícios {ts}); cada cena = outro momento do filme.")
            usos.pop(livre)
    brutos = cfg.get("bruto_cronologico") or []
    for bruto in ([brutos] if isinstance(brutos, str) else brutos):     # um arquivo ou uma lista de vídeos longos
        if bruto not in usos:
            continue
        ts = [cenas[k - 1].get("inicio", 0) for k in usos[bruto]]
        if any(b2 - a2 < 1.5 for a2, b2 in zip(ts, ts[1:])):
            erros.append(f"R1 BRUTO FORA DE ORDEM: {bruto} volta ou repete trecho (inícios {ts}); cada cena = etapa NOVA, em ordem.")
        usos.pop(bruto)
    for cl, ks in usos.items():
        if len(ks) > MAX_USOS:
            erros.append(f"R1 REPETIÇÃO: {cl} aparece em {len(ks)} cenas ({ks}); máximo {MAX_USOS}. Buscar outra fonte.")
    reais = sum(len(v) for v in usos.values())          # (o bruto cronológico não entra na conta de variedade)
    if reais and len(usos) < math.ceil(reais * MIN_VARIEDADE):
        erros.append(f"R1 VARIEDADE: {len(usos)} fontes para {reais} cenas reais (mínimo {math.ceil(reais * MIN_VARIEDADE)}).")

    # R2 3D em bloco único
    idx3d = [k for k, v in enumerate(eh_3d) if v]
    if idx3d:
        blocos = [[idx3d[0]]]
        for k in idx3d[1:]:
            (blocos[-1].append(k) if k == blocos[-1][-1] + 1 else blocos.append([k]))
        exc = cfg.get("excecao_dono") or {}      # autorização do dono por vídeo, com o motivo escrito (ex.: vd018 Stuka, 26/11)
        if len(blocos) > 1 and not exc.get("3d_intercalado"):
            erros.append(f"R2 3D PICOTADO: {len(blocos)} blocos de 3D separados por clipe real "
                         f"(cenas {[[b[0] + 1, b[-1] + 1] for b in blocos]}). A explicação 3D é UM bloco contínuo.")
        dur3d = sum(tempos[k][1] - tempos[k][0] for k in idx3d)
        if dur3d < 4 and int((re.match(r"vd(\d+)", projeto) or [0, 0])[1]) < 78:
            erros.append(f"R2 3D CURTO: {dur3d:.1f} s de 3D; a explicação precisa de ≥ 4 s para ser entendida.")
        lim3d = json.loads((RAIZ / "edicao" / "formatos.json").read_text(encoding="utf-8")).get(cfg.get("formato", ""), {}).get("max_3d_pct", 0.45)
        if dur3d > lim3d * total and not cfg.get("bloco_3d_longo"):     # só quando o dono pediu o 3D longo
            avisos.append(f"R2 3D DEMAIS (hipótese, não bloqueia): {dur3d:.1f} s ({dur3d / total:.0%}); máximo {lim3d:.0%} neste formato.")
        ini3d = tempos[idx3d[0]][0] / total
        if not 0.25 <= ini3d <= 0.6 and 0 not in idx3d:
            avisos.append(f"R2 3D FORA DO MEIO (hipótese, não bloqueia): o bloco 3D começa em {ini3d:.0%} do vídeo; a explicação fica entre 25% e 60% "
                         "(edicao/formato.md).")
        if 0 in idx3d and not exc.get("gancho_3d"):
            erros.append("R3 GANCHO EM 3D: o gancho é sempre clipe real.")
        if exc:
            avisos.append(f"EXCEÇÃO DO DONO neste vídeo: {exc}")

    # R3 gancho / R5 fotos
    if eh_foto[0]:
        erros.append("R3 GANCHO COM FOTO: a 1ª cena precisa ser vídeo real em movimento.")
    fotos = [k for k, v in enumerate(eh_foto) if v and not (k == ultima and loop_ok)]
    if len(fotos) > 2:
        erros.append(f"R5 FOTOS DEMAIS: {len(fotos)} (máximo 2).")
    if any(b - a == 1 for a, b in zip(fotos, fotos[1:])):
        erros.append("R5 FOTOS SEGUIDAS: duas fotos em sequência parecem slide.")

    # R6 loop
    # (antes de 13/12 esta trava OBRIGAVA o fim a repetir o quadro do gancho; o dono reclamou: "demora demais na mesma imagem")
    if ultima > 0 and loop_ok and abs(cenas[ultima].get("inicio", 0) - cenas[0].get("inicio", 0)) <= 0.3:
        erros.append("R6 LOOP: a última cena repete o MESMO quadro do gancho; o loop é da fala — mostre outro momento/ângulo que puxe o começo.")

    # R8 som
    for k in idx3d:
        a = cenas[k]["animacao"]
        sfx = a.get("sfx", [])
        faltam = [ev for ev in a.get("eventos", {}) if not any(e.get("evento") == ev for e in sfx)]
        if len(sfx) < 2 or faltam:
            erros.append(f"R8 3D SEM SOUND DESIGN: cena {k + 1} tem {len(sfx)} sfx" + (f"; eventos sem som: {faltam}" if faltam else "")
                         + " (animacao.sfx: entrada + 1 por evento).")
    reais_idx = [k for k in range(len(cenas)) if not eh_3d[k] and not (k == ultima and loop_ok)]
    com_acao = [k for k in reais_idx if cenas[k].get("sfx_cena")]
    tempos_r8 = _tempos(RAIZ / "projetos" / projeto, cenas)
    gancho3d_com_som = bool((cfg.get("excecao_dono") or {}).get("gancho_3d")) and eh_3d[0] and len(cenas[0]["animacao"].get("sfx", [])) >= 2
    if reais_idx and not gancho3d_com_som and not any(k in com_acao and tempos_r8[k][0] < 3.0 for k in reais_idx):
        erros.append("R8 GANCHO SEM SOM DE AÇÃO: alguma cena dos 3 primeiros segundos precisa de sfx_cena (o som do que aparece).")
    # SOM NA AÇÃO (dono, vd011: "os efeitos não encaixam"): som de clipe real cai no instante da ação NA IMAGEM
    for k in com_acao:
        sem = [e.get("em") for e in cenas[k]["sfx_cena"] if "no_clipe" not in e]
        if sem:
            erros.append(f"R8 SOM FORA DA AÇÃO: cena {k + 1} tem som sem \"no_clipe\" {sem} — ver na prancha o segundo do clipe "
                         "em que a ação acontece (encaixe, estalo, golpe) e marcar no_clipe.")
    if reais_idx and len(com_acao) < math.ceil(0.5 * len(reais_idx)):     # dono 27/11: foley do que aparece (imersão) — barra
        erros.append(f"R8 POUCO FOLEY: {len(com_acao)}/{len(reais_idx)} cenas reais com som do que aparece (mínimo metade). "
                     f"Sem som: cenas {[k + 1 for k in reais_idx if k not in com_acao]}.")
    elif reais_idx and len(com_acao) < len(reais_idx):
        avisos.append(f"R8 pouco som de ação: {len(com_acao)}/{len(reais_idx)} cenas reais com sfx_cena (conferir se falta som que EXISTE na cena). "
                     f"Sem som: cenas {[k + 1 for k in reais_idx if k not in com_acao]}.")
    if not cfg.get("impacto_em"):
        erros.append("R8 SEM VIRADA SONORA: defina impacto_em (riser → vácuo → boom).")
    # R18 MÚSICA (dono 20/11 "ficou sem música de fundo" ×2; 27/11 "esqueceu da música de novo… jogos antigos"): a trilha
    # existe no disco, é da biblioteca de JOGO ANTIGO e não repete a do vídeo anterior (salvo "musica_excecao" do dono).
    mus = str(cfg.get("musica", ""))
    if not mus.startswith("app:") and not cfg.get("musica_excecao"):
        arq_m = RAIZ_PROJ / "assets" / "musica" / mus if mus else None
        if not mus or not arq_m.exists():
            erros.append(f"R18 MÚSICA: \"musica\" ausente ou arquivo inexistente ({mus or 'vazio'}).")
        elif not mus.startswith("jogo_antigo/") and not (cfg.get("som_v2") and mus.startswith("misterio/")):
            erros.append(f"R18 MÚSICA: {mus} não é da biblioteca de jogo antigo (assets/musica/jogo_antigo/LEIA.md).")
        else:
            outros = sorted((x for x in (RAIZ_PROJ / "projetos").glob("vd*/cenas.json") if x.parent != pasta),
                            key=lambda x: x.parent.name)
            antes = [x for x in outros if x.parent.name < pasta.name
                     and not pasta.name.startswith(x.parent.name.split("_")[0] + "_v")]   # versão nova do mesmo vídeo não conta
            if antes and json.loads(antes[-1].read_text(encoding="utf-8")).get("musica") == mus:
                erros.append(f"R18 MÚSICA: mesma faixa do vídeo anterior ({antes[-1].parent.name}); escolher outra do mesmo clima.")
    if str(cfg.get("musica", "")).startswith("app:"):
        erros.append("R8 MÚSICA FORA DO ARQUIVO: o dono reprovou 2x vídeo sem trilha (reclamação #18). Use trilha própria "
                     "licenciada em \"musica\" (assets/musica/); a música conhecida vai só como sugestão no /publicar.")
    if not cfg.get("musica"):
        erros.append("R8 SEM MÚSICA: defina musica (biblioteca própria ou app:<faixa>).")
    # R8 AMBIÊNCIA (dono 24/11, vd017: "parece filme mudo narrado"): o lugar tem que SOAR — fundo ("foley") ou som
    # original na maior parte do vídeo, não só efeitos soltos
    com_amb = sum(tempos[k][1] - tempos[k][0] for k, c in enumerate(cenas) if c.get("foley") or c.get("som_original"))
    if total and com_amb < 0.7 * total:
        erros.append(f"R8 SEM AMBIÊNCIA: só {com_amb / total:.0%} do vídeo tem som de lugar; marcar \"foley\" (mar_costa, vento, "
                     f"casamata, tropa_forte, artilharia_longe, aviao, oficina, multidao…) em ≥ 70% das cenas.")

    # R4 qualidade + R7 cena longa (por cena real)
    medidos = {}
    for k, c in enumerate(cenas):
        if eh_3d[k] or eh_foto[k] or (k == ultima and loop_ok):
            continue
        arq = pasta / "clipes" / c["clipe"]
        if not arq.exists():
            erros.append(f"R4 ARQUIVO FALTANDO: {c['clipe']} (cena {k + 1}).")
            continue
        w, h = medidos.setdefault(c["clipe"], _dimensoes(arq))
        dur = tempos[k][1] - tempos[k][0]
        lado = min(w, h)
        if w > h and c.get("layout") != "inteiro":     # horizontal recortado para 9:16: sobra só h*9/16 de largura
            lado = min(lado, int(h * 9 / 16) + 1)
        if lado < MIN_RES:
            msg = f"R4 BAIXA RESOLUÇÃO: {c['clipe']} tem {w}x{h} → {lado} px úteis na tela vertical (cena {k + 1})"
            if k == 0 and (cfg.get("excecao_dono") or {}).get("gancho_baixa_res"):       # autorização do dono por vídeo, com o motivo (vd030, 04/12)
                avisos.append(msg + f" — EXCEÇÃO DO DONO no gancho: {(cfg.get('excecao_dono') or {}).get('gancho_baixa_res')}")
            elif k == 0:
                erros.append(msg + " — proibido no gancho.")
            elif not c.get("baixa_res_ok"):
                erros.append(msg + " — trocar ou justificar com \"baixa_res_ok\".")
        usado = max(dur * float(c.get("velocidade", 1.0)), 0.5)          # trecho do CLIPE realmente usado (câmera lenta usa menos)
        nit, mov = _nitidez_movimento(arq, float(c.get("inicio", 0)), usado)
        if nit < 40 and c.get("suave_ok") and k > 0 and nit >= 12:
            # cena LISA de verdade (rede branca, céu): pouca textura ≠ borrado; olhada quadro a quadro, nunca no gancho
            avisos.append(f"R4 LISA: cena {k + 1} ({c['clipe']}) nitidez {nit:.0f} aceita: {c['suave_ok']}")
        elif nit < 40:
            erros.append(f"R4 DESFOCADO: cena {k + 1} ({c['clipe']}@{c.get('inicio', 0)}s) nitidez {nit:.0f}.")
        if mov < 1.0 and not c.get("parado_ok"):
            avisos.append(f"R4 PARADO: cena {k + 1} ({c['clipe']}) quase sem movimento ({mov:.1f}); parece foto.")
        lim_cena = 6.0 if cfg.get("formato") == "processo" else 4.0           # processo: deixar a ação satisfatória rodar
        if dur >= lim_cena:
            avisos.append(f"R7 cena longa: cena {k + 1} dura {dur:.1f} s com um clipe só — ok SE a ação prende (BÍBLIA §3); senão, trocar.")
        # TEMPO DA CENA = TEMPO DA AÇÃO (dono 28/11: "não dá para engessar… a pessoa coloca a cadeira na maçaneta, ela não faz
        # isso em dois segundos… é uma média, não é cravado"): cena comum até 3 s; cena que mostra uma AÇÃO que precisa
        # terminar na tela ("acao_continua": "<a ação>") vai até 4,5 s; a MÉDIA do vídeo é que fica perto de 1,5–2,5 s.
        lim = ACAO_MAX if c.get("acao_continua") else CORTE_MAX
        if dur > lim and not (k == ultima and loop_ok):
            dica = "" if c.get("acao_continua") else " Se a ação precisa terminar na tela, marcar \"acao_continua\": \"<a ação>\" (até 4,5 s)."
            erros.append(f"R9 RITMO: cena {k + 1} dura {dur:.1f} s (limite {lim} s). Dividir com OUTRA fonte.{dica}")
    _reais = [tempos[k][1] - tempos[k][0] for k in range(len(cenas)) if not eh_3d[k]]
    if _reais and sum(_reais) / len(_reais) > MEDIA_MAX:
        avisos.append(f"R9 MÉDIA: as cenas reais duram em média {sum(_reais) / len(_reais):.1f} s (alvo 1,5–{MEDIA_MAX} s); "
                      "ação longa pode, mas o resto do vídeo tem que compensar com cortes rápidos.")
    # R9 ritmo no 3D: o bloco é um só (R2), mas troca de câmera (fase) a cada ≤ 3,5 s
    _pal = json.loads((pasta / "palavras.json").read_text(encoding="utf-8"))
    _pal = _pal if isinstance(_pal, list) else _pal["palavras"]
    for k in [k for k, v in enumerate(eh_3d) if v]:
        a0, a1 = tempos[k]
        marcas = [a0]                                   # cortes de câmera ("cortes": [{"em": palavra, "zoom", "foco"}])
        for c in cenas[k]["animacao"].get("cortes", []):
            alvo = [w for w in c["em"].lower().split()]
            for i in range(len(_pal) - len(alvo) + 1):
                if a0 <= _pal[i]["inicio"] < a1 and [p["palavra"].lower().strip('.,:;!?') for p in _pal[i:i + len(alvo)]] == alvo:
                    marcas.append(_pal[i]["inicio"]); break
        # corte de câmera DENTRO do componente 3D (evento "c2", "c3"… = troca de plano, ex.: GuindasteToy3D vd043)
        for kk, w in cenas[k]["animacao"].get("eventos", {}).items():
            if re.fullmatch(r"c\d+", kk) and isinstance(w, str):
                alvo = w.lower().split()
                for i in range(len(_pal) - len(alvo) + 1):
                    if a0 <= _pal[i]["inicio"] < a1 and [p["palavra"].lower().strip('.,:;!?…') for p in _pal[i:i + len(alvo)]] == alvo:
                        marcas.append(_pal[i]["inicio"]); break
        marcas = sorted(marcas) + [a1]
        d = max(b - a for a, b in zip(marcas, marcas[1:]))
        if d > CORTE_MAX_3D and not cfg.get("bloco_3d_longo"):
            erros.append(f"R9 RITMO 3D: cena 3D {k + 1} fica {d:.1f} s no mesmo enquadramento; dividir com \"cortes\" "
                         f"(zoom/foco) ou vistas (fase) de ≤ {CORTE_MAX_3D} s.")
    # R10 IMAGENS PARECIDAS: duas cenas seguidas com o mesmo quadro (cor/forma) = o olho não sente o corte
    quadros = {}
    for k in range(len(cenas) - 1):
        a, b = cenas[k], cenas[k + 1]
        if eh_3d[k] or eh_3d[k + 1] or eh_foto[k] or eh_foto[k + 1]:
            continue
        qa = quadros.setdefault(k, _quadro(pasta / "clipes" / a["clipe"], float(a.get("inicio", 0)) + 0.4))
        qb = quadros.setdefault(k + 1, _quadro(pasta / "clipes" / b["clipe"], float(b.get("inicio", 0)) + 0.4))
        if qa is not None and qb is not None:
            sim = _parecido(qa, qb)
            if sim >= PARECIDO_MAX:
                erros.append(f"R10 IMAGENS PARECIDAS: cenas {k + 1} e {k + 2} ({sim:.2f}); intercalar plano (perto/longe), cor ou movimento.")
    # R12 PRETO E BRANCO (reclamação 27, dono 24/11 e 26/11): toda cena real tem que ter COR (filme antigo = colorizado)
    for k, c in enumerate(cenas):
        if eh_3d[k] or c.get("pb_autorizado_pelo_dono"):
            continue
        arq = pasta / "clipes" / c["clipe"]
        sats = []
        for dt in (0.3, 0.9, 1.5):
            q = _quadro(arq, float(c.get("inicio", 0)) + dt)
            if q is not None:
                hsv = cv2.cvtColor(q.astype(np.uint8)[None] if q.ndim == 2 else q.astype(np.uint8), cv2.COLOR_RGB2HSV)
                sats.append(float(hsv[..., 1].mean()))
        if sats and np.mean(sats) < SAT_MIN:
            erros.append(f"R12 PRETO E BRANCO: cena {k + 1} ({c['clipe']}) sem cor (saturação {np.mean(sats):.0f} < {SAT_MIN}); "
                         "usar versão colorizada ou outra fonte colorida.")
    # R13 TARJA NO CLIPE (dono 26/11: "tudo deveria ser analisado antes de renderizar") — faixa preta embutida no arquivo
    for k, c in enumerate(cenas):
        if eh_3d[k] or eh_foto[k]:
            continue
        arq = pasta / "clipes" / c["clipe"]
        if not arq.exists():
            continue
        util = _tarja(arq, float(c.get("inicio", 0)))
        if util:
            w0, h0 = _dimensoes(arq)
            cw, ch = util
            if ch < h0 * 0.94 or cw < w0 * 0.94:
                erros.append(f"R13 TARJA: cena {k + 1} ({c['clipe']}) tem faixa preta embutida ({w0}x{h0} → útil {cw}x{ch}); "
                             "recortar o arquivo ANTES de montar.")
    # R16 OLHAR (dono 28/11, vd022: "mal enquadrado… eu usava os keyframes para deixar em destaque aonde eu queria que o
    # olho estivesse… centralizado na fresta da porta") — toda cena real diz ONDE o olho vai ("alvo", medido no quadro) e a
    # câmera ANDA até lá (zoom que cresce ≥ 0,12). Sem isso o editor mira o centro e a cena fica parada.
    for k, c in enumerate(cenas):
        if eh_3d[k] or eh_foto[k] or (k == ultima and loop_ok):
            continue
        z = c.get("zoom", [1.0, 1.12])
        if "alvo" not in c:
            erros.append(f"R16 OLHAR: cena {k + 1} ({c['clipe']}) sem \"alvo\" — marcar o ponto [x, y] (0–1 no recorte) onde o "
                         "olho deve estar (mão, maçaneta, rosto), medido no quadro.")
        elif abs(z[1] - z[0]) < 0.12:
            erros.append(f"R16 OLHAR: cena {k + 1} ({c['clipe']}) câmera parada (zoom {z}); a câmera tem que andar até o alvo (≥ 0,12).")
        else:
            # dono 28/11 (vd022, trava no chão): o zoom não passa da borda do vídeo; onde o alvo FICA na tela no fim da cena?
            # embaixo (> 72%) e à direita (> 85%) o YouTube cobre com nome do canal, descrição e botões
            sx, sy = c["alvo"]; j = 1 / max(z[1], 1.0)
            tx = (sx - min(max(sx - j / 2, 0), 1 - j)) / j
            ty = (sy - min(max(sy - j / 2, 0), 1 - j)) / j
            if ty > 0.72 or tx > 0.85:
                erros.append(f"R16 OLHAR: cena {k + 1} ({c['clipe']}) o alvo termina em ({tx:.2f}, {ty:.2f}) da tela, na área que o "
                             "YouTube cobre (nome/descrição embaixo, botões à direita); usar outra tomada/recorte com o alvo mais ao centro.")
    # R17 3D (dono 28/11, vd022: "faltou animação 3D, não sei porque errou isso") — todo vídeo explica o mecanismo em 3D
    # (/animacao), salvo exceção do dono escrita no cenas.json ("sem_3d": "<motivo dito pelo dono>").
    novo_formato = int((re.match(r"vd(\d+)", projeto) or [0, 0])[1]) >= 78      # R26: repaginada (dono 29/12)
    if not any(eh_3d) and not cfg.get("sem_3d") and not novo_formato:
        erros.append("R17 3D: o vídeo não tem bloco de animação 3D do mecanismo — fazer o /animacao (ou \"sem_3d\" com o motivo do dono).")
    # R23 SUJEITO (dono 15/12, vd051 Roy Sullivan: "se o tema é um cara que tomou 7 raios, no mínimo ele tem que aparecer";
    # reclamação #42). Declarativo: a conferência visual continua na prancha/direção; aqui só barra o que dá para medir.
    _n23 = re.match(r"vd(\d+)", projeto)
    if _n23 and int(_n23.group(1)) >= 51:
        suj = cfg.get("sujeito") or {}
        tipo = str(suj.get("tipo", "")).lower()
        if tipo not in ("pessoa", "coisa", "lugar", "evento", "generico"):
            avisos.append('⚠️ R23 SUJEITO (aviso, não barra — dono 16/12): declare no cenas.json "sujeito": {"nome": "...", "tipo": "pessoa|coisa|lugar|evento|generico"} '
                         "(generico só para tema de mecanismo sem sujeito específico).")
        elif tipo != "generico":
            marc = [bool(c.get("_sujeito")) for c in cenas]
            if not marc or not marc[0]:
                avisos.append(f"⚠️ R23 SUJEITO (aviso, não barra — dono 16/12): o gancho (cena 1) tem que mostrar \"{suj.get('nome', '?')}\" (_sujeito: true) — o tema não pode "
                             "começar em imagem genérica.")
            corpo = [m for k, m in enumerate(marc) if cenas[k].get("_parte") != "FINAL"]
            if corpo and sum(corpo) < math.ceil(0.4 * len(corpo)):
                avisos.append(f"⚠️ R23 SUJEITO (aviso, não barra — dono 16/12): só {sum(corpo)}/{len(corpo)} cenas mostram o sujeito (mínimo 40%).")
            if tipo == "pessoa":
                for k, c in enumerate(cenas):
                    if c.get("_sujeito") and not eh_3d[k] and not str(c.get("clipe", "")).startswith("commons_") \
                            and not c.get("sujeito_real_fonte") and not cfg.get("sujeito_real_fonte"):
                        avisos.append(f"⚠️ R23 SUJEITO (aviso, não barra — dono 16/12): cena {k + 1} diz mostrar a pessoa mas usa {c.get('clipe')} (banco de imagem). Pessoa = 3D do "
                                     'personagem do canal, foto/clipe REAL dela (commons_*) ou "sujeito_real_fonte" com a fonte.')
    # R19 3D BONITO (dono 29/11, vd024: "o personagem… os braços dele ficam no meio do corpo, ele fica feio"; bom
    # exemplo = vd018 Stuka, modelo real do Sketchfab + céu HDRI). Do vd025 em diante o componente do bloco 3D precisa
    # carregar modelo real (useModelo/usePersonagem) e céu HDRI (Ambiente), e gente só com o PERSONAGEM DO CANAL.
    _n19 = re.match(r"vd(\d+)", projeto)
    if any(eh_3d) and _n19 and int(_n19.group(1)) >= 25 and not cfg.get("3d_primitivo_autorizado"):
        short = (RAIZ_PROJ / "remotion" / "src" / "Short.tsx").read_text(encoding="utf-8")
        for k, c in enumerate(cenas):
            if not eh_3d[k]:
                continue
            nome = c["animacao"]["nome"]
            mm = re.search(rf"a\.nome === '{re.escape(nome)}'[^<]*<(\w+)", short)
            arq = RAIZ_PROJ / "remotion" / "src" / "animacoes" / f"{mm.group(1) if mm else ''}.tsx"
            if not mm or not arq.exists():
                erros.append(f"R19 3D BONITO: componente da animação '{nome}' não registrado no Short.tsx.")
                continue
            src = arq.read_text(encoding="utf-8")
            falta = [x for x, ok in (("modelo real (useModelo/usePersonagem)", "useModelo(" in src or "usePersonagem(" in src),
                                     ("céu HDRI (Ambiente + _hdri)", "<Ambiente" in src and "_hdri" in src)) if not ok]
            if "capsuleGeometry" in src:
                falta.append("gente/objeto de cápsula (usar o PERSONAGEM DO CANAL: usePersonagem)")
            if falta:
                erros.append(f"R19 3D BONITO: {arq.name} sem {', '.join(falta)} — padrão vd018 Stuka "
                             "(ou \"3d_primitivo_autorizado\" com o motivo do dono).")
            break
    # R21 SENSAÇÃO E ENQUADRAMENTO (dono 01/12, vd026: "os clipes devem causar uma sensação e o próximo outra… aparece o corpo do
    # porco em vez do focinho") — cada cena declara a sensação que causa e, se for real, o que fica no CENTRO do quadro.
    _n21 = re.match(r"vd(\d+)", projeto)
    if _n21 and int(_n21.group(1)) >= 26:
        ancoras = ("rosto", "focinho", "olho", "mão", "mãos", "ação", "pov", "close", "reação", "cara")
        ant = ""
        for k, c in enumerate(cenas):
            sens = str(c.get("_sensacao", "")).strip().lower()
            if not sens:
                erros.append(f"R21 SENSAÇÃO: cena {k + 1} sem \"_sensacao\" (o que o espectador SENTE: surpresa, tensão, humor, alívio, ternura…).")
            elif sens == ant:
                erros.append(f"R21 SENSAÇÃO: cenas {k} e {k + 1} seguidas com a mesma sensação (\"{sens}\") — alternar (retencao_storyboard.md §0e).")
            ant = sens
            if not eh_3d[k]:
                enq = str(c.get("_enquadramento", "")).strip().lower()
                if not enq or not any(x in enq for x in ancoras):
                    erros.append(f"R21 ENQUADRAMENTO: cena real {k + 1} sem \"_enquadramento\" dizendo o que fica no CENTRO (rosto/focinho/mão/ação/POV/close). "
                                 "Corpo inteiro ou fundo não conta.")
    # CHOQUE NA CENA 1 (dono 24/12, estudo ABRAhub + /conselho; é teste, por isso só avisa)
    if _n21 and int(_n21.group(1)) >= 62 and cenas:
        if str(cenas[0].get("_choque", "")).lower() not in ("contraste", "contradicao", "simbolo"):
            avisos.append('⚠️ R21 CHOQUE (aviso, não barra): a cena 1 precisa de "_choque": contraste | contradicao | simbolo '
                          "(retencao_storyboard.md §3).")
    # R22 SOM ORIGINAL DO CLIPE-BASE DO 3D (dono 01/12, vd026: "entre o 6 e o 18 toca uma guitarra em looping") — o clipe escondido
    # embaixo de uma cena 3D tinha música de TikTok; toda cena 3D e todo clipe de terceiro precisam de "som_original": false.
    if _n21 and int(_n21.group(1)) >= 26:
        for k, c in enumerate(cenas):
            if c.get("som_original", True) is not False:
                erros.append(f"R22 SOM ORIGINAL: cena {k + 1} sem \"som_original\": false — o áudio do clipe de terceiro (música, voz) vaza no vídeo "
                             "(vd026: guitarra do TikTok por baixo do 3D).")
    # R15 TRAVADO (dono 27/11, vd021: "o início dá uma pequena travada") — clipe "câmera lenta" de rede social que só
    # repete quadros (6 quadros novos/s, cada um 5x): na tela parece engasgo. Conta quadros DIFERENTES no trecho usado.
    tps15 = _tempos(pasta, cenas)
    for k, c in enumerate(cenas):
        if eh_3d[k] or eh_foto[k] or c.get("travado_ok"):
            continue
        arq = pasta / "clipes" / c["clipe"]
        if not arq.exists():
            continue
        dur = max((tps15[k][1] - tps15[k][0]) * float(c.get("velocidade") or 1), 0.5)
        novos = _quadros_novos(arq, float(c.get("inicio", 0)), dur) / dur
        if novos < 15:
            erros.append(f"R15 TRAVADO: cena {k + 1} ({c['clipe']}@{c.get('inicio', 0)}s) só tem {novos:.0f} quadros novos/s "
                         f"(repete quadros, parece engasgo); trocar a tomada ou o clipe.")
    # R14 TRECHO (dono 26/11: conferir tudo antes, não uma cena por vez no editor)
    try:
        tri = json.loads((pasta / "clipes" / "triagem.json").read_text(encoding="utf-8"))
        tps = _tempos(pasta, cenas)
        for k, c in enumerate(cenas):
            if eh_3d[k] or eh_foto[k] or c.get("trecho_conferido") or c["clipe"] not in tri:
                continue
            ini = float(c.get("inicio", 0)); dur = (tps[k][1] - tps[k][0]) * float(c.get("velocidade") or 1)
            tr = tri[c["clipe"]].get("trechos_utilizaveis", [])
            if tr and not any(a <= ini and ini + dur <= b for a, b in tr):
                cabem = [t for t in tr if t[1] - t[0] >= dur][:5]
                erros.append(f"R14 TRECHO: cena {k + 1} ({c['clipe']}@{ini}s, {dur:.2f}s) atravessa corte interno; trechos que cabem: {cabem}.")
    except (OSError, ValueError):
        pass
    # R0 BOTÃO DO CTA (vd079, 29/12): a palavra do botão caía na cena do loop e só o editor, 4 min depois, percebia
    cta = cfg.get("cta")
    if isinstance(cta, dict) and cfg.get("loop", True) and len(cenas) > 1:
        try:
            pal = json.loads((pasta / "palavras.json").read_text(encoding="utf-8"))
            pal = pal if isinstance(pal, list) else pal["palavras"]
            limpa = lambda w: re.sub(r"[^\wÀ-ÿ-]", "", w.lower())
            alvo = [limpa(w) for w in cta["em"].split()]
            de = next((t[0] for t, c in zip(tempos, cenas) if c.get("_parte") == "CTA"), tempos[-2][0])   # igual ao editor
            ini = [w["inicio"] for i, w in enumerate(pal) if w["inicio"] >= de - 0.01
                   and [limpa(x["palavra"]) for x in pal[i:i + len(alvo)]] == alvo]
            if not ini:                                        # vd083 (29/12): o editor parava só depois de 2 min
                erros.append(f"R0 BOTÃO DO CTA: não achei '{cta['em']}' na parte CTA da narração.")
            if ini and tempos[-1][0] - ini[0] < 0.8:
                erros.append(f"R0 BOTÃO DO CTA: '{cta.get('texto')}' ficaria {max(0, tempos[-1][0] - ini[0]):.1f} s na tela (mínimo 0,8); "
                             "escolher em \"cta.em\" uma palavra da cena do CTA, antes da cena do loop.")
        except (OSError, KeyError, ValueError):
            pass
    # R11 VOZ LENTA (dono 24/11): ritmo mínimo medido nos 12 vídeos editados pelo dono
    try:
        pal = json.loads((pasta / "palavras.json").read_text(encoding="utf-8"))
        pal = pal if isinstance(pal, list) else pal["palavras"]
        rps = len(pal) / pal[-1]["fim"]
        if rps < RITMO_MIN:
            erros.append(f"R11 VOZ LENTA: {rps:.2f} palavras/s; mínimo {RITMO_MIN} (dono: mediana 3,07). Rodar viitu.voz (ajusta sozinho).")
    except (OSError, KeyError, IndexError, ZeroDivisionError):
        pass
    # R26 FORMATO ÚNICO (dono 29/12: "gostei e aprovo as mudanças… não deixa perder a qualidade da edição e mixagem")
    if novo_formato:
        exc26 = cfg.get("excecao_dono") or {}
        if fmt != "cena_real":
            erros.append('R26 FORMATO: vídeo novo é "formato": "cena_real" (um formato só por 20 vídeos; edicao/BIBLIA.md §0k).')
        if not 14 <= total <= 25.5 and not exc26.get("duracao"):
            erros.append(f"R26 DURAÇÃO: {total:.1f} s; o formato é de 15 a 25 s.")
        fv = cfg.get("fonte_viral") or {}
        if not (fv.get("link") and fv.get("views", 0) >= 3_000_000) and not cfg.get("fonte_livre_forte"):
            erros.append('R26 CENA: declare "fonte_viral": {"link": "...", "views": N lido na fonte} com ≥ 3 milhões, ou "fonte_livre_forte": "<por que esta cena livre segura sozinha>".')
        if not cenas[0].get("_sujeito"):
            erros.append('R26 CENA 1: a pessoa fazendo a coisa tem que estar na cena 1 ("_sujeito": true).')
        for k, c in enumerate(cenas):
            if not eh_3d[k]:
                continue
            if tempos[k][1] - tempos[k][0] > 4:
                erros.append(f"R26 3D: cena {k + 1} tem {tempos[k][1] - tempos[k][0]:.1f} s de 3D; inserção vai até 4 s.")
            if "personagem" in json.dumps(c["animacao"], ensure_ascii=False).lower():
                erros.append(f"R26 BONECO: cena {k + 1} usa o boneco do canal; ele saiu na repaginada.")
    # R24 RÉGUA (dono 25/12: "algo maleável, preenchido durante o workflow, que nunca esqueça"): a ficha do vídeo respondida até a
    # etapa das cenas. Quem para aqui é o Claude, que responde e segue; não é pergunta para o dono.
    # R25 MIXAGEM APROVADA (25/12): em 23/12 o estilo da ponte virou o padrão, mas ninguém trocou o programa e 7 vídeos saíram com a antiga.
    from viitu import regua
    if regua.exige(projeto):
        erros += [f"R24 RÉGUA: {x} → python3 -m viitu.regua responder {projeto} <critério> <0|1|2> \"por quê\"" for x in regua.pendencias(projeto)]
        falta = [k for k, ok in (("som_v2", cfg.get("som_v2")), ("visual_v2", cfg.get("visual_v2")),
                                 ("estetica", cfg.get("estetica") == "exagero_limpo")) if not ok]
        if falta:
            erros.append(f"R25 ESTILO DO CANAL: falta {', '.join(falta)} no cenas.json (som da ponte + exagero limpo, aprovados pelo dono em 25/12). "
                         "Copiar os 3 de projetos/vd073_v2/cenas.json e escolher sfx_manter, sfx_3d e whoosh_em deste vídeo.")
    return erros, avisos


def _quadro(arq: Path, t: float):
    """Quadro 48x85 (vertical) em cor, para comparar cenas vizinhas."""
    if not arq.exists():
        return None
    v = _guardada("quadro", arq, (round(t, 2),), lambda: _ler_quadro(arq, t))
    return np.array(v, dtype=np.uint8).reshape(85, 48, 3).astype(float) if v else None


def _ler_quadro(arq: Path, t: float) -> list[int]:
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(arq), "-frames:v", "1",
                        "-vf", "crop=ih*9/16:ih,scale=48:85", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True)
    return list(r.stdout[:48 * 85 * 3]) if len(r.stdout) >= 48 * 85 * 3 else []


def _parecido(a, b) -> float:
    """0..1: média de (forma: correlação do cinza) e (cor: 1 − distância das médias de cor)."""
    import numpy as np
    ga, gb = a.mean(2).ravel(), b.mean(2).ravel()
    forma = float(np.corrcoef(ga, gb)[0, 1]) if ga.std() > 1 and gb.std() > 1 else 1.0
    cor = 1 - float(np.abs(a.mean((0, 1)) - b.mean((0, 1))).mean()) / 128
    return max(0.0, (forma + cor) / 2)


def main() -> None:
    projeto = [a for a in sys.argv[1:] if not a.startswith("--")][0]
    erros, avisos = checar(projeto)
    print("PLANTA DA MONTAGEM:", "APROVADA ✅" if not erros else f"{len(erros)} erro(s) ❌")
    for e in erros:
        print("  ❌", e)
    for a in avisos:
        print("  ⚠️", a)
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
