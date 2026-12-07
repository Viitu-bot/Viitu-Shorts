"""PACOTE DE ENTREGA (dono 02/12: "faltou a capa, e antes tinha faltado o kit… não quero erros assim").
Toda vez que um vídeo for entregue ao dono, o pacote tem SEMPRE 3 arquivos: vídeo (.mp4) + capa (.jpg) + kit_publicacao.txt.
Uso: python3 -m viitu.pacote <projeto>   → confere que os 3 existem e estão em dia; imprime os caminhos EXATOS para enviar.
Sai com código 1 se faltar algo: nesse caso NÃO entregar."""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def conferir(projeto: str) -> int:
    p = RAIZ / "projetos" / projeto
    itens = [("VÍDEO", p / f"{projeto}.mp4"), ("CAPA", p / "capa.jpg"), ("KIT", p / "kit_publicacao.txt")]
    ok = True
    for nome, arq in itens:
        if not arq.exists() or arq.stat().st_size < 1000:
            print(f"❌ {nome}: falta {arq}")
            ok = False
    cenas = p / "cenas.json"
    mp4 = p / f"{projeto}.mp4"
    import json
    from viitu.montagem import hash_cenas
    plano = RAIZ / "remotion" / "public" / "plano.json"
    h = json.loads(plano.read_text(encoding="utf-8")).get("_cenas_hash") if plano.exists() else None
    mudou = (h != hash_cenas(json.loads(cenas.read_text(encoding="utf-8")))) if h else (mp4.stat().st_mtime < cenas.stat().st_mtime - 5)
    if ok and cenas.exists() and (mudou or (h and plano.stat().st_mtime > mp4.stat().st_mtime + 5)):   # conteúdo, como a entrega
        print("❌ VÍDEO mais velho que o cenas.json (rodar o final de novo)")
        ok = False
    if ok:
        from viitu import normas                         # dono 06/12: título que quebra norma do YouTube não sai
        e_n, a_n = normas.checar_projeto(projeto)
        for a in a_n:
            print(f"⚠️  NORMAS: {a}")
        for e in e_n:
            print(f"❌ NORMAS: {e}")
        ok = not e_n
        # crédito de música CC BY (Kevin MacLeod) é obrigatório na descrição (dono 06/12, biblioteca famosas_livres)
        import json as _j
        cfg = _j.loads(cenas.read_text(encoding="utf-8")) if cenas.exists() else {}
        cred = _j.loads((RAIZ / "assets" / "musica" / "creditos_obrigatorios.json").read_text(encoding="utf-8"))
        mus = str(cfg.get("musica", ""))
        if mus in cred and "Kevin MacLeod" not in (p / "kit_publicacao.txt").read_text(encoding="utf-8"):
            print(f"❌ CRÉDITO DA MÚSICA faltando no kit: {cred[mus]}")
            ok = False
    if ok:
        print("✅ PACOTE COMPLETO — enviar os 3 de uma vez (SendUserFile com os 3 caminhos):")
        for nome, arq in itens:
            print(f"   {nome}: {arq}")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("uso: python3 -m viitu.pacote <projeto>")
    raise SystemExit(conferir(sys.argv[1]))
