import numpy as np,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FR='../tx/full2';OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True)
F='../fonts/';POP=F+'Poppins-ExtraBold.ttf';ANT=F+'Anton-Regular.ttf';INT='/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf'
FPS=30;TOTAL=30.55;N=int(TOTAL*FPS)
def src_t(t):
    if t<4.9667: return t
    if t<14.75: return 4.9667+(t-4.9667)*(7.8/9.7833)
    if t<22.05: return 12.7667+(t-14.75)/1.2514
    return t-3.45
def frame(st):
    x=st*FPS;i=int(np.floor(x));a=x-i
    i=min(max(i,0),811);j=min(i+1,811)
    A=np.asarray(Image.open(f'{FR}/{i+1:04d}.png').convert('RGB'),np.float32)
    if a<0.02 or i==j: return A
    B=np.asarray(Image.open(f'{FR}/{j+1:04d}.png').convert('RGB'),np.float32)
    return A*(1-a)+B*a
def textlayer(txt,font,size,fill=(255,255,255),stroke=0,sc=(20,20,20),shadow=True,cx=540,cy=0):
    ft=ImageFont.truetype(font,size);L=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(L)
    bb=d.textbbox((0,0),txt,font=ft,stroke_width=stroke);w=bb[2]-bb[0];h=bb[3]-bb[1]
    pos=(cx-w/2-bb[0],cy-h/2-bb[1])
    out=Image.new('RGBA',(1080,1920),(0,0,0,0))
    if shadow:
        S=Image.new('RGBA',(1080,1920),(0,0,0,0));ImageDraw.Draw(S).text((pos[0]+4,pos[1]+7),txt,font=ft,fill=(0,0,0,210),stroke_width=stroke+4,stroke_fill=(0,0,0,210))
        out=Image.alpha_composite(out,S.filter(ImageFilter.GaussianBlur(9)))
    d2=ImageDraw.Draw(out);d2.text(pos,txt,font=ft,fill=fill+(255,),stroke_width=stroke,stroke_fill=sc+(255,))
    return out
# 1 box
def boxlayer():
    ft=ImageFont.truetype(ANT,62);lines=['SURULERE, MILE 2, AGO,','AMUWO ODOFIN, AJEGUNLE, APAPA']
    L=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(L)
    ws=[d.textbbox((0,0),s,font=ft) for s in lines]
    y=345
    for s,bb in zip(lines,ws):
        w=bb[2]-bb[0];h=74;d.rounded_rectangle((540-w/2-26,y,540+w/2+26,y+h+18),radius=22,fill=(255,255,255,255));y+=h+18-14
    y=345
    for s,bb in zip(lines,ws):
        w=bb[2]-bb[0];d.text((540-w/2-bb[0],y+10-bb[1]+6),s,font=ft,fill=(15,15,15,255));y+=78
    return L
BOX=boxlayer()
def price():
    L=textlayer('\u20a612,000',INT,150,cx=540,cy=945)
    d=ImageDraw.Draw(L);d.polygon([(320,1048),(760,1026),(762,1036),(322,1060)],fill=(215,10,10,255))
    return L
PRICE=price()
AREAS=[('Surulere',483,15.17),('Mile 2',716,16.04),('Ago',966,17.04),('Amuwo Odofin',1232,17.9)]
AL=[(textlayer(s,POP,112,cy=y),t) for s,y,t in AREAS]
D=[(textlayer('Ajegunle',POP,108,cy=905),19.30),(textlayer('Apapa',POP,108,cy=1040),20.26)]
CH=textlayer("YOU'RE THE CHAIRMAN NOW",POP,50,cx=525,cy=1182)
def pop(layer,age):
    if age<0: return None
    s=min(1,0.75+age/0.15*0.25) if age<0.15 else 1
    a=min(1,age/0.1)
    if s<1:
        w,h=int(1080*s),int(1920*s);sm=layer.resize((w,h),Image.BILINEAR);c=Image.new('RGBA',(1080,1920),(0,0,0,0));c.paste(sm,((1080-w)//2,(1920-h)//2))
        # keep anchored: scale around layer bbox center
        bb=layer.getbbox();cx=(bb[0]+bb[2])/2;cy=(bb[1]+bb[3])/2
        c=Image.new('RGBA',(1080,1920),(0,0,0,0));c.paste(sm,(int(cx-cx*s),int(cy-cy*s)));layer=c
    if a<1:
        r,g,b,al=layer.split();layer=Image.merge('RGBA',(r,g,b,al.point(lambda v:int(v*a))))
    return layer
fs=[int(x) for x in sys.argv[2:]] or range(N)
for n in fs:
    t=n/FPS;img=Image.fromarray(np.clip(frame(src_t(t)),0,255).astype(np.uint8)).convert('RGBA')
    ls=[]
    if t<4.93: ls.append(pop(BOX,t))
    if 3.6<=t<4.96: ls.append(pop(PRICE,t-3.6))
    if 14.75<=t<19.30:
        for L,t0 in AL: ls.append(pop(L,t-t0))
    if 19.30<=t<22.05:
        for L,t0 in D: ls.append(pop(L,t-t0))
    if 27.98<=t: ls.append(pop(CH,t-27.98))
    for L in ls:
        if L is not None: img=Image.alpha_composite(img,L)
    img.convert('RGB').save(f'{OUT}/{n+1:04d}.jpg',quality=95)
