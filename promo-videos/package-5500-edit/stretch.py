import numpy as np,sys,os
from PIL import Image
S=39.6/34.7;N=int(39.6*30);os.makedirs('slow',exist_ok=True)
for n in [int(x) for x in sys.argv[1:]] or range(N):
    x=(n/30)/S*30;i=int(x);a=x-i;i=min(i,1040);j=min(i+1,1040)
    A=np.asarray(Image.open(f'out/{i+1:04d}.jpg'),np.float32)
    if a>0.02 and j!=i: A=A*(1-a)+np.asarray(Image.open(f'out/{j+1:04d}.jpg'),np.float32)*a
    Image.fromarray(A.astype(np.uint8)).save(f'slow/{n+1:04d}.jpg',quality=95)
