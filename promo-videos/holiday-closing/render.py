import sys,os,math,json,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cfg=json.load(open(sys.argv[1]));out=cfg['out'];os.makedirs(out,exist_ok=True)
W,H,FPS=1080,1920,30;T=cfg['dur'];N=int(T*FPS)
F='../fonts/';P=lambda s:ImageFont.truetype(F+'Poppins-ExtraBold.ttf',s)
def R(s,w=700):
    f=ImageFont.truetype(F+'Rubik.ttf',s)
    try:f.set_variation_by_axes([w])
    except Exception:pass
    return f
# background
yy,xx=np.mgrid[0:H,0:W];d=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.42)/H)**2*1.2)
c0=np.array([255,247,236]);c1=np.array([255,226,190]);c2=np.array([246,186,120])
t=np.clip(d/0.75,0,1)[...,None];bg=np.where(t<.5,c0+(c1-c0)*(t/.5),c1+(c2-c1)*((t-.5)/.5))
ang=np.degrees(np.arctan2(yy-H*0.42,xx-W/2));ray=((ang%14)<6)*np.clip(1-d/0.7,0,1)*18
BG=Image.fromarray(np.clip(bg+ray[...,None],0,255).astype(np.uint8))
logo=Image.open('logo.png').convert('RGBA');lg=logo.resize((int(logo.width*190/logo.height),190),Image.LANCZOS)
AREA=(110,290,970,1440)  # food area
def sprite(name):
    im=Image.open(name).convert('RGBA');aw,ah=AREA[2]-AREA[0]-60,AREA[3]-AREA[1]-80
    if name.startswith('c_'):
        im.thumbnail((aw-40,ah-40),Image.LANCZOS);m=Image.new('L',im.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,*im.size),40,fill=255)
        card=Image.new('RGBA',(im.width+24,im.height+24),(255,255,255,0));wm=Image.new('L',card.size,0);ImageDraw.Draw(wm).rounded_rectangle((0,0,*card.size),50,fill=255)
        card.paste(Image.new('RGBA',card.size,(255,255,255,255)),(0,0),wm);card.paste(im,(12,12),m);im=card
    else: im.thumbnail((aw,ah),Image.LANCZOS)
    a=im.split()[3];sh=Image.new('RGBA',(im.width+120,im.height+120),(0,0,0,0))
    s=Image.new('L',sh.size,0);s.paste(a,(60,85));s=s.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*0.38))
    sh=Image.composite(Image.new('RGBA',sh.size,(90,40,10,255)),sh,s);sh.alpha_composite(im,(60,60));return sh
SP=[(t0,sprite(n)) for t0,n in cfg['items']]
def ease(x):return 1-(1-x)**3
def bounce(x):
    if x>=1:return 0
    return -math.sin(x*math.pi*2.2)*math.exp(-x*5)*40
cx=(AREA[0]+AREA[2])//2;cy=(AREA[1]+AREA[3])//2
def box_text(dr,y,lines,alpha):
    pass
rng=np.random.default_rng(3);dots=[]
for i in range(60):
    x,y=rng.uniform(0,W),rng.uniform(0,H)
    if 90<x<990: continue
    dots.append((x,y,rng.uniform(6,16),rng.uniform(20,60),['#C8102E','#F2A900','#E4572E','#FFC94A','#8BC34A'][i%5]))
def textcard(lines):
    pad=40;ws=[];hs=[]
    for txt,f,col in lines:
        b=f.getbbox(txt);ws.append(b[2]-b[0]);hs.append(f.getbbox('Ag')[3]-f.getbbox('Ag')[1])
    w=min(1000,max(ws)+2*pad);h=sum(hs)+18*(len(lines)-1)+2*pad+6
    im=Image.new('RGBA',(w+60,h+60),(0,0,0,0));s=Image.new('L',im.size,0);ImageDraw.Draw(s).rounded_rectangle((30,40,30+w,40+h),36,fill=110)
    s=s.filter(ImageFilter.GaussianBlur(14));im=Image.composite(Image.new('RGBA',im.size,(60,20,5,255)),im,s)
    dr=ImageDraw.Draw(im);dr.rounded_rectangle((30,30,30+w,30+h),36,fill=(59,26,12,255))
    y=30+pad
    for (txt,f,col),hh in zip(lines,hs):
        b=f.getbbox(txt);dr.text((30+(w-(b[2]-b[0]))//2-b[0],y-f.getbbox('Ag')[1]),txt,font=f,fill=col);y+=hh+18
    return im
CARDS=[(t0,textcard([(l[0],(P if l[1]=='P' else R)(l[2]),l[3]) for l in lines])) for t0,lines in cfg['texts']]
END=cfg['end_t']
for k in range(N):
    t=k/FPS;fr=BG.copy().convert('RGBA');dr=ImageDraw.Draw(fr)
    for x,y,z,sp,c in dots:
        yy_=(y+sp*t)%H;dr.ellipse((x,yy_,x+z,yy_+z),fill=c)
    if t<END:
        fr.alpha_composite(lg,((W-lg.width)//2,60))
        for i,(t0,sp) in enumerate(SP):
            t1=SP[i+1][0] if i+1<len(SP) else END
            if t<t0-0.01 or t>t1+0.6: continue
            if t<t0+0.55: y=cy-H*0.95*(1-ease((t-t0)/0.55))
            else: y=cy+bounce((t-t0-0.55)/0.8)
            if i+1<len(SP) and t>t1: y=cy+(H)*((t-t1)/0.6)**2
            fr.alpha_composite(sp,(cx-sp.width//2,int(y-sp.height//2)))
        cur=None
        for t0,cd in CARDS:
            if t>=t0: cur=(t0,cd)
        if cur:
            t0,cd=cur;a=min(1,(t-t0)/0.25);sc=0.85+0.15*ease(a)
            c2=cd.resize((int(cd.width*sc),int(cd.height*sc)),Image.LANCZOS)
            if a<1:
                al=c2.split()[3].point(lambda v:int(v*a));c2.putalpha(al)
            fr.alpha_composite(c2,((W-c2.width)//2,1640-c2.height//2))
    else:
        a=min(1,(t-END)/0.4);big=logo.resize((int(logo.width*430/logo.height),430),Image.LANCZOS)
        if a<1: big.putalpha(big.split()[3].point(lambda v:int(v*a)))
        fr.alpha_composite(big,((W-big.width)//2,470))
        y=1000
        for txt,f,col in [(l[0],(P if l[1]=='P' else R)(l[2]),l[3]) for l in cfg['endlines']]:
            b=f.getbbox(txt);c=tuple(list(Image.new('RGB',(1,1),col).getpixel((0,0)))+[int(255*a)])
            dr.text(((W-(b[2]-b[0]))//2-b[0],y),txt,font=f,fill=c);y+=(b[3]-b[1])+40
    fr.convert('RGB').save(f'{out}/{k+1:04d}.jpg',quality=93)
print('frames',N)
