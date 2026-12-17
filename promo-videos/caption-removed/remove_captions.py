import cv2,numpy as np,sys,os
from scipy import ndimage
K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
W={'A':(1,147,(236,860,333,509)),'B':(80,150,(128,757,776,1055)),
   'C':(392,491,(16,919,217,1276)),'D':(488,556,(61,954,727,1020)),
   'F':(740,811,(321,760,1157,1495))}
def box(bb,p=30):
    x0,x1,y0,y1=bb;m=np.zeros((1920,1080),np.uint8);m[max(0,y0-p):y1+p,max(0,x0-p):x1+p]=1;return m
def chans(im):
    b,g,r=[im[:,:,i].astype(np.int16) for i in range(3)]
    mn=np.minimum(np.minimum(r,g),b);mx=np.maximum(np.maximum(r,g),b);return b,g,r,mn,mx
static={}
for k in 'ABCDF':
    sd=np.load(f'sd_{k}.npy').astype(np.float32);mean=np.load(f'mean_{k}.npy')
    b,g,r,mn,mx=chans(mean)
    s=((sd<9)&((mn>185)|(mx<90)|((r>140)&(g<90)&(b<90)))).astype(np.uint8)&box(W[k][2],0)
    s=cv2.morphologyEx(s,cv2.MORPH_OPEN,K(3))
    lab,n=ndimage.label(cv2.dilate(s,K(9)));sz=ndimage.sum(s,lab,range(1,n+1))
    keep=np.isin(lab,1+np.where(sz>150)[0]);s=s*keep
    if k=='A':
        w=((mn>200)&((mx-mn)<30)).astype(np.uint8)&box(W[k][2],40)
        w=ndimage.binary_fill_holes(cv2.morphologyEx(w|s,cv2.MORPH_CLOSE,K(21))).astype(np.uint8)
        lab,n=ndimage.label(w);sz=ndimage.sum(w,lab,range(1,n+1));s=(lab==1+np.argmax(sz)).astype(np.uint8)
    static[k]=s;cv2.imwrite(f'st_{k}.png',s*255)
def fmask(f,im):
    M=np.zeros((1920,1080),np.uint8)
    b,g,r,mn,mx=chans(im)
    white=((mn>215)&((mx-mn)<30)).astype(np.uint8)
    redm=((r>140)&(g<90)&(b<90)&(r-g>70)).astype(np.uint8)
    for k,(a,z,bb) in W.items():
        if not(a<=f<=z): continue
        if k=='A':
            M|=cv2.dilate(static['A'],K(15));continue
        if k=='C':
            dark=cv2.dilate((mx<120).astype(np.uint8),K(15))
            m=white&dark&box(bb,20)
            m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(3))
            lab,n=ndimage.label(cv2.dilate(m,K(7)));sz=ndimage.sum(m,lab,range(1,n+1))
            m=m*np.isin(lab,1+np.where(sz>120)[0])
            M|=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,K(21)),K(33));continue
        if k in 'BD':
            rl=cv2.dilate((((r>90)&(g<18)&(b<25)).astype(np.uint8))&box(bb,60),K(5));lab,n=ndimage.label(rl)
            for sl,i in zip(ndimage.find_objects(lab),range(1,n+1)):
                if sl[1].stop-sl[1].start>150 and sl[0].stop-sl[0].start<60: M|=cv2.dilate((lab==i).astype(np.uint8),K(11))
        area=cv2.dilate(static[k],K(25))
        m=(white|(redm if k in 'BD' else 0))&area
        M|=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,K(9)),K(15))|cv2.dilate(static[k],K(9))*(0 if f<(104 if k=='B' else 518 if k=='D' else 755 if k=='F' else 0) else 1)
    return M
os.makedirs(sys.argv[1],exist_ok=True)
fs=[int(x) for x in sys.argv[2:]] or range(1,813)
for f in fs:
    im=cv2.imread(f'fr/{f:04d}.jpg');M=fmask(f,im)
    if M.any():
        sm=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);ms=(cv2.resize(M,(270,480),interpolation=cv2.INTER_AREA)>0).astype(np.uint8)
        lo=cv2.resize(cv2.inpaint(sm,cv2.dilate(ms,K(3)),5,cv2.INPAINT_TELEA),(1080,1920),interpolation=cv2.INTER_CUBIC)
        hi=cv2.inpaint(im,M,5,cv2.INPAINT_TELEA)
        # use hi near edges, lo deep inside
        dist=cv2.distanceTransform(M,cv2.DIST_L2,5);wt=np.clip(dist/20,0,1)[...,None]
        fill=hi*(1-wt)+lo*wt
        a=cv2.GaussianBlur(M.astype(np.float32),(9,9),0)[...,None];a=np.maximum(a,M[...,None])
        out=(im*(1-a)+fill*a).astype(np.uint8)
    else: out=im
    cv2.imwrite(f'{sys.argv[1]}/{f:04d}.png',out)
