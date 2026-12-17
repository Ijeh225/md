import cv2,numpy as np,sys,os
from scipy import ndimage
K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
stA=cv2.imread('st_A.png',0)//255
def rect(x0,x1,y0,y1,rad=30):
    m=np.zeros((1920,1080),np.uint8);cv2.rectangle(m,(x0+rad,y0+rad),(x1-rad,y1-rad),1,-1)
    return cv2.dilate(m,K(2*rad+1))
RB=rect(280,790,840,1085);RD=rect(320,770,845,1055);RF=rect(285,765,1128,1235,20)
def chans(im):
    b,g,r=[im[:,:,i].astype(np.int16) for i in range(3)]
    mn=np.minimum(np.minimum(r,g),b);mx=np.maximum(np.maximum(r,g),b);return b,g,r,mn,mx
def textdet(im,region,dil):
    b,g,r,mn,mx=chans(im)
    w=((mn>215)&((mx-mn)<30)).astype(np.uint8)
    d=cv2.dilate((mx<70).astype(np.uint8),K(15))
    m=w&d&region
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(3))
    lab,n=ndimage.label(cv2.dilate(m,K(9)));sz=ndimage.sum(m,lab,range(1,n+1))
    m=m*np.isin(lab,1+np.where(sz>60)[0])
    rl=((r>90)&(g<18)&(b<25)).astype(np.uint8)&region
    rl=cv2.morphologyEx(rl,cv2.MORPH_OPEN,K(3))
    dk=(mx<75).astype(np.uint8)&cv2.dilate(m,K(71))&region
    return cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,K(21)),K(dil))|cv2.dilate(dk,K(13))|cv2.dilate(rl,K(15))
band=lambda y0,y1:(lambda m:(m.__setitem__((slice(y0,y1),slice(None)),1),m)[1])(np.zeros((1920,1080),np.uint8))
def whitedet(im,region,dil):
    b,g,r,mn,mx=chans(im)
    w=((mn>200)&((mx-mn)<35)).astype(np.uint8)&region
    w=cv2.morphologyEx(w,cv2.MORPH_OPEN,K(3))
    rl=((r>90)&(g<30)&(b<40)).astype(np.uint8)&region
    dk=(mx<75).astype(np.uint8)&cv2.dilate(w,K(81))
    return cv2.dilate(w,K(dil))|cv2.dilate(dk,K(17))|cv2.dilate(cv2.morphologyEx(rl,cv2.MORPH_OPEN,K(3)),K(17))
FB=rect(240,840,800,1110,20);FD=rect(280,780,740,1110,20)
def fmask(f,im):
    M=np.zeros((1920,1080),np.uint8)
    if 1<=f<=148: M|=cv2.dilate(stA,K(17))
    if 80<=f<=152:
        M|=textdet(im,band(650,1200),41)
        if f>=104: M|=RB
        else: M|=whitedet(im,FB,35)
    if 390<=f<=492: M|=textdet(im,band(180,1320),45)
    if 490<=f<=558:
        M|=textdet(im,band(560,1260),45)
        if f>=519: M|=RD
        else: M|=whitedet(im,FD,35)
    if 736<=f<=812: M|=RF
    return M
os.makedirs(sys.argv[1],exist_ok=True)
fs=[int(x) for x in sys.argv[2:]] or range(1,813)
for f in fs:
    im=cv2.imread(f'fr/{f:04d}.jpg');M=fmask(f,im)
    if M.any():
        sm=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);ms=(cv2.resize(M,(270,480),interpolation=cv2.INTER_AREA)>0).astype(np.uint8)
        lo=cv2.resize(cv2.inpaint(sm,cv2.dilate(ms,K(3)),5,cv2.INPAINT_TELEA),(1080,1920),interpolation=cv2.INTER_CUBIC)
        hi=cv2.inpaint(im,M,5,cv2.INPAINT_TELEA)
        dist=cv2.distanceTransform(M,cv2.DIST_L2,5);wt=np.clip(dist/20,0,1)[...,None]
        fill=hi*(1-wt)+lo*wt
        a=cv2.GaussianBlur(M.astype(np.float32),(9,9),0)[...,None];a=np.maximum(a,M[...,None])
        out=(im*(1-a)+fill*a).astype(np.uint8)
    else: out=im
    cv2.imwrite(f'{sys.argv[1]}/{f:04d}.png',out)
