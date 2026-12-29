# tira o clarão da abertura: desfaz a conta do FlashIdentidade nos quadros 5 e 6, usa o 7 em diante como está; quadros 0-4 = quadro 5 com um leve "soco" de zoom
import subprocess as sp,sys,numpy as np
from PIL import Image
S='/tmp/claude-0/s/679921025614/scratchpad/rep/sb/'
O={'vd075':'vd075/vd075','vd076':'vd076/vd076','vd077':'vd077/vd077','vd058_v2':'vd058_v2/vd058_v2','vd055':'vd055_corrente_retorno/vd055_corrente_retorno','vd057':'vd057_rede_pesca/vd057_rede_pesca'}
n=sys.argv[1]; o=f'/home/user/Viitu-Shorts/projetos/{O[n]}.mp4'
W,H=1080,1920
raw=sp.run(['ffmpeg','-v','error','-i',o,'-frames:v','9','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.float32)/255
a={4:.5625,5:.375,6:.1875}; Y=np.array([1,212/255,0],np.float32)
def limpa(i): f=F[i]; q=a[i]; return np.clip((f-q*Y)/(1-q*Y),0,1)
R=[None]*7; R[5]=limpa(5); R[6]=limpa(6)
print(n,'média RGB q5',R[5].mean((0,1)).round(3),'q6',R[6].mean((0,1)).round(3),'q7',F[7].mean((0,1)).round(3),'q8',F[8].mean((0,1)).round(3))
def z(img,k):
    im=Image.fromarray((img*255+.5).astype(np.uint8)); e=1+.05*(1-k/7)**2; w,h=round(W*e),round(H*e); im=im.resize((w,h),Image.LANCZOS); x,y=(w-W)//2,(h-H)//2; return im.crop((x,y,x+W,y+H))
for k in range(7): z(R[max(k,5)],k).save(f'{S}{n}_i{k}.png')
if len(sys.argv)>2: sys.exit()
r=sp.run(['ffmpeg','-v','error','-y','-framerate','30','-i',f'{S}{n}_i%d.png','-i',o,'-filter_complex','[0:v]format=yuv420p,setsar=1[a];[1:v]trim=start_frame=7,setpts=PTS-STARTPTS,setsar=1[b];[a][b]concat=n=2:v=1[v]','-map','[v]','-map','1:a','-c:v','libx264','-preset','medium','-crf','12','-pix_fmt','yuv420p','-r','30','-c:a','copy','-movflags','+faststart',f'{S}{n}.mp4'],capture_output=True,text=True)
print(n,'ERRO '+r.stderr[-300:] if r.returncode else 'OK')
