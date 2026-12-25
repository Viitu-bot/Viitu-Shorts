import json,html,pathlib
P=pathlib.Path(__file__).parent; T=json.load(open(P/'temas.json')); R=(P/'roteiro_piloto.txt').read_text().strip().split('\n')
mi=lambda v:f"{v:.1f}".replace('.',',')
def tema(x):
    pv=f'<a href="https://youtube.com/shorts/{x["prova"]}">{mi(x["mi"])} mi</a> em {html.escape(x["onde"])}' if 'prova' in x else f'Aposta. Busca real no Brasil: “{html.escape(x["busca"])}”'
    return f'<li><b>{html.escape(x["titulo"])}</b><span>{pv}</span></li>'
pag=(P/'molde.html').read_text()
pag=pag.replace('<!--T1-->','\n'.join(map(tema,T[:10]))).replace('<!--T2-->','\n'.join(map(tema,T[10:]))).replace('<!--ROT-->','\n'.join(f'<p>{html.escape(l)}</p>' for l in R))
(P/'estrategia.html').write_text(pag); print(len(pag))
