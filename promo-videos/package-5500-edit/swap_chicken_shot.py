import cv2,numpy as np
from scipy import ndimage
K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
rd=lambda f:cv2.imread(f'F/{f:04d}.jpg').astype(np.float32)
st=np.stack([rd(f) for f in (766,775,790,797,806,812)]);med=np.median(st,0);dev=np.abs(st-med).max(-1).max(0)
reg=np.zeros((1920,1080),np.uint8);reg[860:1030,330:760]=1
wt=((med.min(-1)>150)&(dev<40)).astype(np.uint8)&reg
lab,n=ndimage.label(wt);sz=ndimage.sum(wt,lab,range(1,n+1));wt=np.isin(lab,1+np.where(sz>80)[0]).astype(np.float32)
# soft alpha for white text from brightness
lum=med.min(-1);ta=np.clip((lum-120)/110,0,1)*cv2.dilate(wt,K(5))
ta=cv2.GaussianBlur(ta,(3,3),0)
sh=cv2.GaussianBlur(cv2.dilate(wt,K(41)),(0,0),18);sh=np.clip(sh/sh.max()*1.35,0,0.93)
src=rd(790);b,g,r=[src[...,i] for i in range(3)]
m=((r>110)&(g<60)&(b<70)).astype(np.uint8);z=np.zeros_like(m);z[1012:1056,345:746]=m[1012:1056,345:746];ra=cv2.GaussianBlur(cv2.dilate(z,K(3)).astype(np.float32),(3,3),0)
WHITE=np.full_like(src,250)
def over(im):
    im=im*(1-sh[...,None])
    im=im*(1-ra[...,None])+src*ra[...,None]
    return im*(1-ta[...,None])+WHITE*ta[...,None]
for k,f in enumerate(range(800,834)):
    x=975+k*(29/33);i=int(x);t=x-i
    im=rd(i)*(1-t)+rd(min(i+1,1004))*t
    if f<=815: im=over(im)
    cv2.imwrite(f'out/{f:04d}.jpg',np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
# test on box frame for comparison
cv2.imwrite('test_box.jpg',np.clip(over(rd(1000)),0,255).astype(np.uint8))
