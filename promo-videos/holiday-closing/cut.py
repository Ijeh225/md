import numpy as np,cv2,sys
from scipy import ndimage
from PIL import Image
src,out=sys.argv[1],sys.argv[2]
im=np.asarray(Image.open(src).convert('RGB')).astype(np.int16)
mn=im.min(2);mx=im.max(2)
bg=((mn>238)&((mx-mn)<14))
lab,n=ndimage.label(bg)
edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
bgm=np.isin(lab,list(edge))
fg=~bgm
fg=ndimage.binary_closing(fg,iterations=3)
lab,n=ndimage.label(fg);sz=ndimage.sum(fg,lab,range(1,n+1));fg=lab==(1+np.argmax(sz))
fg=ndimage.binary_fill_holes(fg)
a=cv2.GaussianBlur(fg.astype(np.float32),(5,5),0)
ys,xs=np.where(fg);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
rgba=np.dstack([im.astype(np.uint8),(a*255).astype(np.uint8)])[y0:y1+1,x0:x1+1]
Image.fromarray(rgba,'RGBA').save(out)
