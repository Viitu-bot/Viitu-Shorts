"""Procura nome que não existe nas cenas ANTES de desenhar (28/12: 19 cenas do gato caíram por um import). Uso: <python do blender> cinema3d/nomes.py <modulo> …"""
import sys; sys.path.insert(0,'/home/user/Viitu-Shorts/cinema3d')
import importlib,types,builtins
for m in sys.argv[1:]:
    M=importlib.import_module(m); G=vars(M); f=set()
    def anda(c,fn):
        import dis
        for i in dis.get_instructions(c):
            if i.opname in ('LOAD_GLOBAL','LOAD_NAME') and i.argval not in F.__globals__ and not hasattr(builtins,i.argval): f.add((fn,i.argval))
        for k in c.co_consts:
            if isinstance(k,types.CodeType): anda(k,fn)
    for n,v in list(G.items()):
        if isinstance(v,types.FunctionType) and v.__module__==m: F=v; anda(v.__code__,n)
    print(m,len(G['CENAS']),'cenas',sorted(f))
