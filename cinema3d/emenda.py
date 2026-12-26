# procura emenda (degrau de tom) onde o pedaço redesenhado encontra o que ficou parado. uso: emenda.py <pasta> [cenas]
import sys,glob,os,numpy as np,cv2
from multiprocessing import Pool
cv2.setNumThreads(1); P=sys.argv[1]
def cena(c):
    L=sorted(f for f in glob.glob(f'{P}/{c}_*.png') if f.count('.')==f.count('.png')+f[:-4].count('.') and '.tmp' not in os.path.basename(f) and '.p.' not in os.path.basename(f)); base=ant=mu=None; pior=(0,0,'')
    for q,f in enumerate(L):
        im=cv2.imread(f).astype(np.int16)
        if ant is None: base=im; mu=np.zeros(im.shape[:2],bool)
        else:
            d=(im!=ant).any(2)
            if d.mean()>.9: base=im; mu[:]=False
            else: mu|=cv2.morphologyEx(d.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)).astype(bool)
        ant=im
        if q%4 and q!=len(L)-1 or not mu.any() or mu.all(): continue
        dt=cv2.distanceTransform(np.pad(mu.astype(np.uint8),1,constant_values=1),cv2.DIST_L2,3)[1:-1,1:-1]; faixa=(dt>13)&(dt<34); D=(im-base).mean(2); h,w=D.shape; n=0; v=[]
        for y in range(0,h-24,24):
            for x in range(0,w-24,24):
                m=faixa[y:y+24,x:x+24]
                if m.mean()<.5: continue
                k=D[y:y+24,x:x+24][m]; g=base[y:y+24,x:x+24].mean(2)[m]
                if k.std()<4 and g.std()<9 and abs(k.mean())>2.5: n+=1; v.append(abs(k.mean()))
        if n and n*np.mean(v)>pior[0]: pior=(n*np.mean(v),n,f"{os.path.basename(f)} degrau médio {np.mean(v):.1f} máx {max(v):.1f} em {n} blocos")
    return c,pior
if __name__=='__main__':
    C=sys.argv[2:] or sorted({os.path.basename(f).split('_')[0] for f in glob.glob(P+'/*.png')})
    with Pool(2) as p:
        for c,x in p.imap_unordered(cena,C):
            if x[1]>=4: print(c,x[2],flush=True)
    print('fim')
