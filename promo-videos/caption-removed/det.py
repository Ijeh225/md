import cv2,numpy as np,sys
def mask(img):
    b,g,r=[img[:,:,i].astype(np.int16) for i in range(3)]
    mn=np.minimum(np.minimum(r,g),b);mx=np.maximum(np.maximum(r,g),b)
    white=((mn>225)&((mx-mn)<28)).astype(np.uint8)
    dark=(mx<70).astype(np.uint8)
    darkn=cv2.dilate(dark,np.ones((9,9),np.uint8))
    txt=white&darkn
    return white,dark,txt
if __name__=='__main__':
    for n in range(1,813,6):
        img=cv2.imread(f'fr/{n:04d}.jpg');w,d,t=mask(img)
        H=img.shape[0]
        regs=[(0,600),(600,1400),(1400,H)]
        print(f'{n/30:5.1f}',' '.join(f'{int(t[a:b].sum()):6d}' for a,b in regs))
