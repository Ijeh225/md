import cv2,numpy as np,sys,os
from PIL import Image,ImageDraw,ImageFont
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True)
FN='../fonts/'
ANT=ImageFont.truetype(FN+'Anton-Regular.ttf',66)
RUB=ImageFont.truetype(FN+'Rubik.ttf',47);RUB.set_variation_by_name('Bold')
K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def blank(): return Image.new('RGBA',(1080,1920),(0,0,0,0))
# --- extra box under the white top box
def boxlayer():
    L=blank();d=ImageDraw.Draw(L);s='AJEGUNLE, APAPA'
    ft=ImageFont.truetype(FN+'Anton-Regular.ttf',61)
    bb=d.textbbox((0,0),s,font=ft);w=bb[2]-bb[0];h=bb[3]-bb[1]
    T=Image.new('RGBA',(w+4,h+4),(0,0,0,0));ImageDraw.Draw(T).text((2-bb[0],2-bb[1]),s,font=ft,fill=(12,12,12,255))
    W=int((w+4)*1.536);T=T.resize((W,h+4),Image.LANCZOS)
    x0=540-W/2-26;x1=540+W/2+26;y0=490;y1=592
    d.rounded_rectangle((x0,y0,x1,y1),radius=22,fill=(255,255,255,255))
    L.alpha_composite(T,(int(540-W/2),int((y0+y1)/2-(h+4)/2+3)))
    return L
BOX=boxlayer()
# --- pointer labels (match SURULERE / MILE 2 / AGO / AMUWO ODOFIN)
def label(text,ly):
    L=blank();d=ImageDraw.Draw(L)
    bb=d.textbbox((0,0),text,font=RUB);w=bb[2]-bb[0];h=bb[3]-bb[1]
    bx0,by0,bx1,by1=447,ly-13,572,ly+75          # bracket outline
    d.rectangle((bx0,by0,bx1,by1),outline=(255,255,255,235),width=3)
    d.line((bx0,by1,bx0-92,by1+117),fill=(255,255,255,235),width=3)
    cx,cy=bx0-92,by1+117
    d.ellipse((cx-13,cy-13,cx+13,cy+13),outline=(255,255,255,220),width=3)
    d.line((cx+6,cy-6,cx-5,cy+5),fill=(255,255,255,230),width=3)
    d.line((cx-5,cy+5,cx-5,cy-2),fill=(255,255,255,230),width=3);d.line((cx-5,cy+5,cx+2,cy+5),fill=(255,255,255,230),width=3)
    d.rectangle((467,ly,467+w+44,ly+63),fill=(255,255,255,255))
    d.text((467+22-bb[0],ly+31.5-h/2-bb[1]),text,font=RUB,fill=(12,12,12,255))
    return L
AJE=label('AJEGUNLE',1205);APA=label('APAPA',1420)
def fade(L,age,dur=0.12):
    if age<0: return None
    if age>=dur: return L
    r,g,b,a=L.split();return Image.merge('RGBA',(r,g,b,a.point(lambda v:int(v*age/dur))))
# --- #1,000 blur
def mask1000(im):
    b,g,r=[im[:,:,i].astype(np.int16) for i in range(3)]
    mn=np.minimum(np.minimum(r,g),b);mx=np.maximum(np.maximum(r,g),b)
    reg=np.zeros(im.shape[:2],np.uint8);reg[1120:1400,250:860]=1
    w=((mn>200)&((mx-mn)<40)).astype(np.uint8)&reg
    red=((r>110)&(g<60)&(b<70)).astype(np.uint8)&reg
    w=cv2.morphologyEx(w,cv2.MORPH_OPEN,K(3));red=cv2.morphologyEx(red,cv2.MORPH_OPEN,K(3))
    m=cv2.dilate(w,K(45))|cv2.dilate(red,K(21))
    return m&cv2.dilate(reg,K(41))
def blurfix(im,M):
    sm=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);ms=(cv2.resize(M,(270,480),interpolation=cv2.INTER_AREA)>0).astype(np.uint8)
    lo=cv2.resize(cv2.inpaint(sm,cv2.dilate(ms,K(3)),5,cv2.INPAINT_TELEA),(1080,1920),interpolation=cv2.INTER_CUBIC)
    lo=cv2.GaussianBlur(lo,(0,0),6)
    a=cv2.GaussianBlur(M.astype(np.float32),(31,31),0)[...,None];a=np.maximum(a,M[...,None]*0.0)
    return (im*(1-a)+lo*a).astype(np.uint8)
fs=[int(x) for x in sys.argv[2:]] or range(1,1042)
for f in fs:
    t=(f-1)/30;im=cv2.imread(f'F/{f:04d}.jpg')
    if 239<=f<=287:
        M=mask1000(im)
        if M.any(): im=blurfix(im,M)
    img=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)).convert('RGBA')
    ls=[]
    if f<=99: ls.append(BOX)
    if 4.0<t<9.47: ls+= [fade(AJE,t-8.1),fade(APA,t-8.6)]
    for L in ls:
        if L is not None: img=Image.alpha_composite(img,L)
    img.convert('RGB').save(f'{OUT}/{f:04d}.jpg',quality=95)
