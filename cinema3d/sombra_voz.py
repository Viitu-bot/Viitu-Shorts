"""Corte das pausas com respiro antes das piadas e das viradas (a partir da gravação crua, sem gastar letra)."""
import json,subprocess,sys; from pathlib import Path
P=Path('/home/user/Viitu-Shorts/projetos/es003'); w=json.load(open(P/'palavras_cruas.json')); F=1.045; tx=[x['palavra'] for x in w]
def ach(frase,n=0):
    q=frase.split(); k=[i for i in range(len(tx)-len(q)+1) if tx[i:i+len(q)]==q]; return k[n]
RESP={ach('Vivo.'):.42, ach('"QUEM COMEU O PUDIM?"'):.30, ach('Você já tá em outro'):.28, ach('Porque não tenta'):.25, ach('Final do bairro.'):.35, ach('"Errar junto eu'):.30, ach('Só que ela só'):.45, ach('No onze,'):.30, ach('e entra.'):.30, ach('O goleiro jura'):.35, ach('Foi.'):.42, ach('O bairro invade'):.25, ach('E, pela primeira'):.30, ach('Devia.'):.42, ach('Ela já tá correndo.'):.25, ach('"QUEM COMEU O OUTRO'):.40}
print('pausa crua antes de cada piada:',{' '.join(tx[i:i+2]):round(w[i]['inicio']-w[i-1]['fim'],2) for i in RESP})
import numpy as np
x0=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(P/'voz_crua.mp3'),'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32); en=lambda t:float(np.sqrt(np.mean(x0[max(0,int((t-.01)*16000)):int((t+.01)*16000)]**2)+1e-12))
def vale(a,b): q=np.arange(a,b,.005); e=[en(t) for t in q]; i=int(np.argmin(e)); return float(q[i]),20*np.log10(e[i])
a=0.0; out=[]; T=0.0; ws=[]; cur=[]; fs=[]
for i,x in enumerate(w):
    cur.append(x); nx=w[i+1] if i+1<len(w) else None
    curto=nx is not None and nx['inicio']-x['fim']<=.12
    if not curto or i+1 in RESP:
        b=x['fim']+(.06 if nx else .25)
        if curto: b,lv=vale(x['fim']-.06,nx['inicio']+.06); print(f"  corte fino antes de {nx['palavra']}: {b:.2f}s, silencio de {lv:.0f} dB")
        for y in cur: ws.append({'palavra':y['palavra'],'inicio':T+y['inicio']-a,'fim':T+min(y['fim'],b)-a})
        d=b-a; sil=max(0,RESP.get(i+1,0)*F-(.03 if curto else .09)) if nx else 0; fs.append((a,b,sil)); T+=d+sil; cur=[]; a=(b if curto else nx['inicio']-.03) if nx else 0
f=''.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={b-a-.012:.3f}:d=0.012'+(f',apad=pad_dur={s:.3f}' if s else '')+f'[a{i}];' for i,(a,b,s) in enumerate(fs))+''.join(f'[a{i}]' for i in range(len(fs)))+f'concat=n={len(fs)}:v=0:a=1,atempo={F}[s]'
subprocess.run(['ffmpeg','-v','error','-y','-i',str(P/'voz_crua.mp3'),'-filter_complex',f,'-map','[s]','-b:a','192k',str(P/'voz.mp3')],check=True)
ws=[{**x,'inicio':round(x['inicio']/F,3),'fim':round(x['fim']/F,3)} for x in ws]; json.dump(ws,open(P/'palavras.json','w'),ensure_ascii=False,indent=1); print(len(ws),'palavras, fim',ws[-1]['fim'],'| ritmo',round(len(ws)/ws[-1]['fim'],2))
