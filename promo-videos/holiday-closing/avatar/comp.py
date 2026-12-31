import cv2,numpy as np,subprocess
A=np.load('A.npy');pic=cv2.imread('woman_logo.png').astype(np.float32)
S=1080/pic.shape[1];W,H=1080,1920
base=cv2.resize(pic,(W,H),interpolation=cv2.INTER_LANCZOS4)
A2=A.copy()*S
cap=cv2.VideoCapture('runway_raw.mp4');w=int(cap.get(3));h=int(cap.get(4))
m=np.zeros((h,w),np.float32);p=26;m[p:h-p,p:w-p]=1;m=cv2.GaussianBlur(m,(0,0),14)
M=cv2.warpAffine(m,A2,(W,H))[...,None]
# colour match using first frame
ok,f0=cap.read();cap.set(cv2.CAP_PROP_POS_FRAMES,0)
w0=cv2.warpAffine(f0.astype(np.float32),A2,(W,H));sel=(M[...,0]>0.95)
gain=(base[sel].mean(0)+1)/(w0[sel].mean(0)+1);print('gain',gain)
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','comp_noaudio.mp4'],stdin=subprocess.PIPE)
n=0
while True:
    ok,f=cap.read()
    if not ok:break
    wf=cv2.warpAffine(f.astype(np.float32)*gain,A2,(W,H),flags=cv2.INTER_LANCZOS4)
    o=base*(1-M)+wf*M
    ff.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes());n+=1
ff.stdin.close();ff.wait();print('frames',n)
