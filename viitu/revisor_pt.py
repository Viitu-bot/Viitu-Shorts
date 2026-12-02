"""REVISOR DE PORTUGUÊS INDEPENDENTE (dono 01/12, vd026: "pescoço curto e todo músculo… tá gramaticalmente errado… falta uma frase
antes… o fim repete o começo no loop").  Quem escreve o roteiro não pode ser o único a revisá-lo: um 2º modelo (Gemini) lê o texto
como PORTUGUÊS FALADO, a emenda do fim com o começo (loop) e o nexo entre as batidas, e devolve problemas GRAVES/LEVES.

Grava projetos/<p>/revisao_pt.md; a trava R20 da montagem (vd026+) exige essa revisão feita DEPOIS da última edição do roteiro e
com GRAVES: 0 (ou "revisao_pt_ok": "<motivo do dono>" no cenas.json).

Uso: python3 -m viitu.revisor_pt <projeto>
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

from viitu import conselho
from viitu.roteiro_lint import _palavras, _voz

RAIZ = Path(__file__).resolve().parent.parent

PROMPT = """Você é REVISOR DE PORTUGUÊS BRASILEIRO FALADO para narração de YouTube Shorts de curiosidades (voz de amigo que
manja do assunto, humor malandro, frases curtas, ritmo rápido). Revise o ROTEIRO abaixo (cada linha = uma batida). O vídeo toca
em LOOP: depois da última palavra volta para a primeira.

ROTEIRO:
{texto}

EMENDA DO LOOP (leia o FIM seguido do COMEÇO como se fosse UMA frase contínua):
«{fim}» + «{comeco}»

Procure SÓ problemas reais, nesta ordem:
1. GRAMÁTICA: concordância, regência, crase, palavra que não existe ou soa errada (ex.: "todo músculo" no lugar de "todo musculoso").
2. FRASE QUEBRADA: frase sem sujeito/verbo que soa estranha FALADA. (Frase nominal curtíssima só vale como resposta óbvia.)
3. NEXO: frase de ligação que falta, salto lógico entre uma batida e a seguinte, ou frase que não tem a ver com o resto.
4. LOOP: a emenda acima é gramatical? repete palavras ou trecho IDÊNTICO (ex.: o fim e o começo dizendo a mesma coisa)? soa natural?
5. CTA: se for de PERGUNTA, é natural, fácil de responder e do mesmo assunto do vídeo? ATENÇÃO: o CTA pode ser de ELOGIO/INSCRIÇÃO (ex.: «Quem veste camadas engana o frio. Quem se inscreve lembra que…»), SEM pergunta, e isso é INTENCIONAL do canal (alterna pergunta × elogio) — NÃO é erro nem GRAVE; só avalie se o fim emenda no gancho como UMA frase.

Formato da resposta (curto, sem elogio, sem reescrever o roteiro inteiro):
- Para cada problema: `GRAVE` ou `LEVE` — «frase original» — qual é o problema — correção CURTA sugerida.
- Se não houver problema: escreva `OK`.
- Última linha, obrigatória: `GRAVES: <número de problemas GRAVE>`.
"""


def revisar(projeto: str) -> tuple[int, str]:
    pasta = RAIZ / "projetos" / projeto
    rot = pasta / "roteiro.md"
    linhas = _voz(rot.read_text(encoding="utf-8"))
    if not linhas:
        return -1, "roteiro sem a seção TEXTO FINAL PARA A VOZ"
    pal = _palavras(" ".join(linhas))
    fim = " ".join(re.findall(r"\S+", linhas[-1])[-9:])
    comeco = " ".join(re.findall(r"\S+", linhas[0])[:12])
    resp = conselho._perguntar("gemini-3.6-flash", PROMPT.format(texto="\n".join(linhas), fim=fim, comeco=comeco), 0.1)
    m = re.search(r"GRAVES:\s*(\d+)", resp)
    graves = int(m.group(1)) if m else -1
    saida = (f"# Revisão de português — {projeto} — {dt.datetime.now():%d/%m %H:%M}\n\n{resp}\n\n"
             + ("" if m else "GRAVES: ? (sem resposta utilizável do revisor)\n"))
    (pasta / "revisao_pt.md").write_text(saida, encoding="utf-8")
    return graves, resp


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    graves, resp = revisar(sys.argv[1])
    print(resp)
    if graves < 0:
        print("\n⚠️ revisor sem resposta utilizável — rodar de novo (ou o dono libera com \"revisao_pt_ok\").")
        sys.exit(2)
    print(f"\n{'❌' if graves else '✅'} {graves} problema(s) GRAVE(s)")
    sys.exit(1 if graves else 0)


if __name__ == "__main__":
    main()
