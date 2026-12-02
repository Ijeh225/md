import json,sys
G=sys.argv[1]
SL={'FL':{'x':30,'y':30,'w':590,'h':842},'DR':{'x':650,'y':40,'w':280,'h':470},'SD':{'x':640,'y':550,'w':300,'h':300},'C':{'x':110,'y':30,'w':730,'h':842}}
AS={'jollofchk.png':971/1397,'fried2.png':797/1351,'plantain.png':1125/1134,'salad.png':1017/1032,'coke.png':457/1429,'fanta.png':418/1407}
def it(img,slot,a,b,drop=False): return dict(img=img,slot=slot,a=a,b=b,asp=AS[img],drop=drop)
def words(stt,num):
    d=json.load(open(stt));W=[]
    for w in d['words']:
        if w.get('type')!='word': continue
        if w['text'][:4]=='0904': W+=num; continue
        W.append([round(w['start'],2),round(w['end'],2),w['text'].replace('naira.','naira!')])
    return W
def T(html,a,b,top=170,size=120,big=False): return dict(html=html,a=a,b=b,top=top,size=size,big=big)
def P(text,a,b,top=1380): return dict(text=text,a=a,b=b,top=top)
def C(text,a,b,top=None): return dict(text=text,a=a,b=b,top=top)
def END(title,sub,rows,ev):
    r=''.join(f'<div><span>{k}</span><b>{v}</b></div>' for k,v in rows)
    return (f'<img class="lg" src="img/logo.png"><div class="n2">{title}</div><div class="sb">{sub}</div>'
     f'<div class="tb">{r}<span class="ev">{ev}</span></div><div class="ph">💬 0904 042 2964</div>'
     '<div class="qr"><img src="img/qr.png"></div><div class="ws">Scan to order<small>or visit</small>spicyfood.com.ng</div>'
     '<div class="od">Order a day before your event!</div>')
def sfx(cfg,extra):
    ev=[['hit',.06,.8]]+extra
    for w in cfg['wrongs']: ev+=[['whoosh',w['a']-.2,.5],['pop',w['a'],.8],['buzz',w['x'],.9],['whoosh',w['b'],.5]]
    for p in cfg['prices']: ev+=[['kaching',p['a'],1.0],['boom',p['a'],.8]]
    for t in cfg['texts'][1:]: ev+=[['whoosh',t['a']-.22,.45],['pop',t['a'],.55]]
    if cfg.get('box'):
        b=cfg['box']; ev+=[['whoosh',b['a'],.6],['whoosh',b['b'],.6]]
        for i in b['items']: ev+=[['whoosh',i['a']-.28,.45],['boom' if i['slot'] in('FL','C') else 'pop',i['a'],.55]]
    g=cfg['guess']; tt=g['a']
    while tt<g['b']: ev.append(['tick',round(tt,2),.9]); tt+=.25
    W=cfg['wa']; ev+=[['ding',W['wa'],.8],['pop',W['n0'],.8],['pop',W['n1'],.8],['pop',W['n2'],.8],['hit',cfg['end_t'],.8],['chime',cfg['end_t']+.7,.6]]
    return dict(total=cfg['total'],events=[[k,round(t,2),g] for k,t,g in ev])

# ---------- VIDEO 1: with drink ----------
N1=[[37.05,37.95,'0904'],[38.4,39.45,'042'],[39.8,41.0,'2964!']]
B1=dict(a=11.4,b=20.5,slots=SL,items=[it('jollofchk.png','FL',12.6,13.36,True),it('fried2.png','FL',13.46,14.48),it('jollofchk.png','FL',14.58,15.22),it('fried2.png','FL',15.32,20.5),
  it('plantain.png','SD',16.64,17.44,True),it('salad.png','SD',17.54,20.5),it('coke.png','DR',19.14,19.64,True),it('fanta.png','DR',19.74,20.5)])
c1=dict(total=47.0,end_t=41.45,bar='Party Packs<br>from ₦22,500',bar_a=.3,words=words(G+'/vo/G1d_stt1.json',N1),box=B1,
 layers=[dict(type='photo',src='img/five.jpg',a=0,b=11.4,z0=1.12,z1=1.02),dict(type='photo',src='img/ten.jpg',a=20.5,b=23.5,z0=1.14,z1=1.03),
   dict(type='photo',src='img/crowd1.jpg',a=23.5,b=28.0,z0=1.16,z1=1.05),dict(type='clip',dir='clip3',a=28.0,b=32.7,off=0,max=342,z0=1.04,z1=1.12),
   dict(type='clip',dir='clip1',a=32.7,b=35.2,off=1,max=224,z0=1.04,z1=1.1),dict(type='clip',dir='clip4',a=35.2,b=41.5,off=0,rate=.9,max=192,z0=1.04,z1=1.12)],
 texts=[T('QUICK GAME! 🎮',.06,1.1,180,118,True),T('HOW MUCH TO FEED<br><span class="gold">5 PEOPLE?</span>',1.2,4.3,170,108),T('GUESS! 🤔',4.4,7.95,190,160),
   T('FEED <span class="gold">5</span><br>FOR JUST 🎉',8.14,11.2,170,116),T('EVERY <span class="gold">PACK</span> 📦',11.5,20.35,200,120),
   T('<span class="gold">10</span> PEOPLE?',20.72,23.4,180,130),T('<span class="gold">15</span> GUESTS?',23.7,27.9,180,130),T('<span class="gold">30</span> PLATES?',28.18,32.6,180,130),
   T('ORDER A DAY<br><span class="gold">BEFORE</span> YOUR EVENT!',32.88,35.1,180,104)],
 prices=[P('₦22,500',8.52,11.2),P('₦45,000',22.02,23.4),P('₦67,500',25.32,27.9),P('₦135,000',30.7,32.6)],
 wrongs=[dict(text='₦40,000',a=5.96,x=7.22,b=8.0)],guess=dict(a=4.4,b=5.95),
 chips=[C('🍛 JOLLOF RICE',12.6,13.36),C('🍚 OR FRIED RICE',13.46,14.48),C('🍗 CHICKEN',14.58,15.22),C('🍗 OR TURKEY',15.32,16.54),C('🍌 SWEET PLANTAIN',16.64,17.44),C('🥗 OR SALAD',17.54,19.04),C('🥤 COLD COKE',19.14,19.64),C('🥤 OR FANTA',19.74,20.4)],
 wa=dict(wa=35.36,n0=37.05,n1=38.4,n2=39.8),conf=[8.52,22.02,25.32,30.7,41.45],
 hits=[[.06,16],[7.22,26],[8.52,30],[12.6,14],[16.64,12],[19.14,12],[22.02,28],[25.32,28],[30.7,34],[41.45,18]],
 flashes=[[.04,.5],[8.52,.6],[11.4,.35],[20.5,.4],[22.02,.5],[23.5,.4],[25.32,.5],[28.0,.4],[30.7,.6],[32.7,.35],[35.2,.35],[41.45,.55]],
 end=END('PARTY <span class="gold">PACKS</span>','🥤 Every pack comes with a cold drink',[('5 plates','₦22,500'),('10 plates','₦45,000'),('15 plates','₦67,500'),('30 plates','₦135,000')],'Jollof or fried rice · chicken or turkey<br>plantain or salad · Coke or Fanta'))
x1=[]
# ---------- VIDEO 2: food only ----------
N2=[[31.32,32.45,'0904'],[32.65,33.85,'042'],[34.15,35.5,'2964!']]
B2=dict(a=11.3,b=15.6,slots=SL,items=[it('jollofchk.png','C',11.48,12.4,True),it('fried2.png','C',12.48,13.76),it('jollofchk.png','C',13.86,14.7),it('fried2.png','C',14.78,15.6)])
c2=dict(total=41.6,end_t=36.1,bar='Food Only<br>from ₦17,500',bar_a=.3,words=words(G+'/vo/G2_stt1.json',N2),box=B2,
 layers=[dict(type='photo',src='img/bulk.png',a=0,b=11.3,z0=1.12,z1=1.02),dict(type='clip',dir='clip2',a=15.6,b=19.0,off=0,max=291,z0=1.04,z1=1.12),
   dict(type='clip',dir='clip1',a=19.0,b=23.0,off=0,max=224,z0=1.04,z1=1.1),dict(type='photo',src='img/stack.png',fit='contain',a=23.0,b=27.3,z0=1.0,z1=1.08),
   dict(type='clip',dir='pot',a=27.3,b=29.6,off=0,rate=.62,max=321,z0=1.04,z1=1.1),dict(type='clip',dir='clip2',a=29.6,b=36.15,off=3.5,rate=.9,max=291,z0=1.04,z1=1.12)],
 texts=[T('QUICK GAME! 🎮',.08,1.0,180,118,True),T('HOW MUCH FOR<br><span class="gold">5 PACKS?</span>',1.04,4.2,170,112),T('GUESS! 🤔',4.3,7.95,190,160),
   T('<span class="gold">5</span> PACKS<br>FOR JUST 🎉',8.4,11.15,170,116),T('FOOD <span class="gold">ONLY</span> 🍛',11.4,15.5,200,120),
   T('<span class="gold">10</span> PACKS?',15.74,18.9,180,130),T('<span class="gold">15</span> PACKS?',19.04,22.9,180,130),T('<span class="gold">30</span> PACKS?',23.18,27.2,180,130),
   T('ORDER A DAY<br><span class="gold">BEFORE</span> YOUR EVENT!',27.48,29.5,180,104)],
 prices=[P('₦17,500',8.66,11.15),P('₦35,000',17.0,18.9),P('₦52,500',20.74,22.9),P('₦105,000',24.64,27.2)],
 wrongs=[dict(text='₦25,000',a=5.58,x=7.22,b=8.1)],guess=dict(a=3.9,b=5.5),
 chips=[C('🍛 JOLLOF RICE',11.48,12.4),C('🍚 OR FRIED RICE',12.48,13.76),C('🍗 WITH CHICKEN',13.86,14.7),C('🍗 OR TURKEY',14.78,15.5)],
 wa=dict(wa=29.72,n0=31.32,n1=32.65,n2=34.15),conf=[8.66,17.0,20.74,24.64,36.1],
 hits=[[.08,16],[7.22,26],[8.66,30],[11.48,14],[17.0,28],[20.74,28],[24.64,34],[36.1,18]],
 flashes=[[.04,.5],[8.66,.6],[11.3,.35],[15.6,.4],[17.0,.5],[19.0,.4],[20.74,.5],[23.0,.4],[24.64,.6],[27.3,.35],[29.6,.35],[36.1,.55]],
 end=END('FOOD <span class="gold">ONLY</span> PACKS','🍛 Just the food, no drink',[('5 packs','₦17,500'),('10 packs','₦35,000'),('15 packs','₦52,500'),('30 packs','₦105,000')],'Jollof or fried rice<br>with chicken or turkey'))
tpl=open(G+'/gp.html').read()
for n,c in (('1',c1),('2',c2)):
    open(f'{G}/gp{n}_build.html','w').write(tpl.replace('__CFG__',json.dumps(c,ensure_ascii=False)))
    json.dump(sfx(c,[]),open(f'{G}/gp{n}_sfx.json','w'))
print('ok')
