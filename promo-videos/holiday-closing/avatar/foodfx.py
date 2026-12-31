# food cards that drop in beside her and slide out
import math
from PIL import Image,ImageDraw,ImageFilter
H_=1920;W_=1080
ITEMS=[(1.6,'R','s_jollof_big_turkey.png'),(4.0,'L','s_fried_rice_big_turkey.png'),(6.2,'R','s_spaghetti_big_turkey.png'),(8.6,'L','c_box.png'),(11.0,'R','s_plantain.png'),(13.8,'L','s_jollof_full_chicken.png'),(16.0,'R','c_bigboss.png'),(18.4,'L','s_salad.png'),(20.8,'R','c_odogwu.jpg'),(23.2,'L','s_coconut_rice_full_chicken.png')]
HOLD=2.4;BOX=(330,300)
def card(path):
    im=Image.open('../hv/'+path).convert('RGBA');im.thumbnail((BOX[0]-36,BOX[1]-36),Image.LANCZOS)
    cw,ch=im.width+36,im.height+36
    c=Image.new('RGBA',(cw+60,ch+60),(0,0,0,0))
    s=Image.new('L',c.size,0);ImageDraw.Draw(s).rounded_rectangle((30,42,30+cw,42+ch),34,fill=120);s=s.filter(ImageFilter.GaussianBlur(14))
    c=Image.composite(Image.new('RGBA',c.size,(60,20,5,255)),c,s)
    ImageDraw.Draw(c).rounded_rectangle((30,30,30+cw,30+ch),34,fill=(255,255,255,255),outline=(200,16,46,255),width=6)
    if path.startswith('c_'):
        m=Image.new('L',im.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,*im.size),22,fill=255);c.paste(im,(48,48),m)
    else: c.alpha_composite(im,(48,48))
    return c
CARDS=[(t0,side,card(p)) for t0,side,p in ITEMS]
def ease(x):return 1-(1-x)**3
def place(fr,t,cy=650):
    for t0,side,c in CARDS:
        if t<t0 or t>t0+HOLD+0.5: continue
        cx=200 if side=='L' else 880
        dt=t-t0
        if dt<0.45: y=cy-(cy+400)*(1-ease(dt/0.45)); x=cx
        else:
            b=math.sin(min(1,(dt-0.45)/0.6)*math.pi*2)*math.exp(-(dt-0.45)*5)*18;y=cy-b;x=cx
        if dt>HOLD: x=cx+(-1 if side=='L' else 1)*700*((dt-HOLD)/0.5)**2
        ang=(-4 if side=='L' else 4)
        cc=c.rotate(ang,resample=Image.BICUBIC,expand=True)
        fr.alpha_composite(cc,(int(x-cc.width/2),int(y-cc.height/2)))
