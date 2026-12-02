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
    for p in cfg['prices']:
        L=p['a']+p.get('roll',0); ev+=[['kaching',L,1.0],['boom',L,.8]]
        if p.get('roll'):
            tt=p['a']
            while tt<L-.03: ev.append(['tick',round(tt,2),.6]); tt+=.07
    for w in cfg['wrongs']:
        tt=w['a']
        while tt<w['a']+w.get('roll',0)-.03: ev.append(['tick',round(tt,2),.6]); tt+=.07
    for t in cfg['texts'][1:]: ev+=[['whoosh',t['a']-.22,.45],['pop',t['a'],.55]]
    if cfg.get('box'):
        b=cfg['box']; ev+=[['whoosh',b['a'],.6],['whoosh',b['b'],.6]]
        for i in b['items']: ev+=[['whoosh',i['a']-.28,.45],['boom' if i['slot'] in('FL','C') else 'pop',i['a'],.55]]
    g=cfg['guess']; tt=g['a']
    while tt<g['b']: ev.append(['tick',round(tt,2),.9]); tt+=.25
    W=cfg['wa']; ev+=[['ding',W['wa'],.8],['pop',W['n0'],.8],['pop',W['n1'],.8],['pop',W['n2'],.8],['hit',cfg['end_t'],.8],['chime',cfg['end_t']+.7,.6]]
    return dict(total=cfg['total'],events=[[k,round(t,2),g] for k,t,g in ev])


def CL(d,a,b,off=0,rate=1,mx=241,z0=1.02,z1=1.08): return dict(type='clip',dir=d,a=a,b=b,off=off,rate=rate,max=mx,z0=z0,z1=z1)
def PH(src,a,b,z0=1.12,z1=1.02,fit=None):
    d=dict(type='photo',src=src,a=a,b=b,z0=z0,z1=z1)
    if fit: d['fit']=fit
    return d
# ---------- VIDEO 1: with drink ----------
N1=[[36.74,37.64,'0904'],[38.09,39.14,'042'],[39.49,40.69,'2964!']]
B1=dict(a=11.3,b=20.3,slots=SL,items=[it('jollofchk.png','FL',11.74,16.0,True),it('plantain.png','SD',13.6,16.0,True),it('coke.png','DR',15.14,16.0,True),
  it('fried2.png','FL',16.38,20.3),it('salad.png','SD',18.54,20.3),it('fanta.png','DR',19.52,20.3)])
c1=dict(total=46.7,end_t=41.14,bar='Party Packs<br>from ₦22,500',bar_a=.3,words=words(G+'/vo/V1_stt.json',N1),box=B1,
 layers=[CL('hf2',0,8.0,0,1,241,1.0,1.06),CL('hf1',8.0,11.3,.8,1,241,1.0,1.06),PH('img/ten.jpg',20.3,23.2,1.14,1.03),PH('img/crowd1.jpg',23.2,27.7,1.16,1.05),
   CL('hf3',27.7,32.4,0,1,241,1.0,1.06),CL('clip1',32.4,34.9,1,1,224,1.04,1.1),CL('clip4',34.9,41.2,0,.9,192,1.04,1.12)],
 texts=[T('QUICK GAME! 🎮',.06,1.1,180,118,True),T('HOW MUCH TO FEED<br><span class="gold">5 PEOPLE?</span>',1.2,4.3,170,108),T('GUESS! 🤔',4.4,7.95,190,160),
   T('FEED <span class="gold">5</span><br>FOR JUST 🎉',8.14,11.2,170,116),T('PACK <span class="gold">1</span> 🍗',11.46,15.95,200,120),T('OR PACK <span class="gold">2</span> 🦃',16.12,20.2,200,120),
   T('<span class="gold">10</span> PEOPLE?',20.42,23.1,180,130),T('<span class="gold">15</span> GUESTS?',23.4,27.6,180,130),T('<span class="gold">30</span> PLATES?',27.88,32.3,180,130),
   T('ORDER A DAY<br><span class="gold">BEFORE</span> YOUR EVENT!',32.56,34.8,180,104)],
 prices=[dict(text='₦22,500',a=8.14,b=11.2,top=1380,roll=.5),P('₦45,000',21.72,23.1),P('₦67,500',25.02,27.6),P('₦135,000',30.4,32.3)],
 wrongs=[dict(text='₦40,000',a=5.96,x=7.22,b=8.0,roll=.6)],guess=dict(a=4.4,b=5.95),
 chips=[C('🍛 JOLLOF + 🍗 CHICKEN',11.74,13.5),C('🍌 + SWEET PLANTAIN',13.6,15.0),C('🥤 + COLD COKE',15.14,15.95),C('🍚 FRIED RICE + 🦃 TURKEY',16.38,18.4),C('🥗 + SALAD',18.54,19.4),C('🥤 + FANTA',19.52,20.2)],
 wa=dict(wa=35.04,n0=36.74,n1=38.09,n2=39.49),conf=[8.64,21.72,25.02,30.4,41.14],
 hits=[[.06,16],[7.22,26],[8.64,30],[11.74,14],[16.38,14],[21.72,28],[25.02,28],[30.4,34],[41.14,18]],
 flashes=[[.04,.5],[8.0,.4],[8.64,.6],[11.3,.35],[16.2,.3],[20.3,.4],[21.72,.5],[23.2,.4],[25.02,.5],[27.7,.4],[30.4,.6],[32.4,.35],[34.9,.35],[41.14,.55]],
 end=END('PARTY <span class="gold">PACKS</span>','🥤 Every pack comes with a cold drink',[('5 plates','₦22,500'),('10 plates','₦45,000'),('15 plates','₦67,500'),('30 plates','₦135,000')],'Jollof or fried rice · chicken or turkey<br>plantain or salad · Coke or Fanta'))
# ---------- VIDEO 2: food only ----------
N2=[[31.93,32.95,'0904'],[33.26,34.4,'042'],[34.76,36.1,'2964!']]
B2=dict(a=11.3,b=16.2,slots=SL,items=[it('jollofchk.png','C',11.42,13.55,True),it('fried2.png','C',13.7,16.2)])
c2=dict(total=42.2,end_t=36.71,bar='Food Only<br>from ₦17,500',bar_a=.3,words=words(G+'/vo/V2_stt.json',N2),box=B2,
 layers=[CL('hf2',0,8.0,0,1,241,1.0,1.06),PH('img/bulk.png',8.0,11.3,1.12,1.02),CL('clip2',16.2,19.6,0,1,291,1.04,1.12),CL('clip1',19.6,23.6,0,1,224,1.04,1.1),
   PH('img/stack.png',23.6,27.9,1.0,1.08,'contain'),CL('pot',27.9,30.2,0,.62,321,1.04,1.1),CL('clip2',30.2,36.75,3.5,.9,291,1.04,1.12)],
 texts=[T('QUICK GAME! 🎮',.08,1.0,180,118,True),T('HOW MUCH FOR<br><span class="gold">5 PACKS?</span>',1.04,4.2,170,112),T('GUESS! 🤔',4.3,7.95,190,160),
   T('<span class="gold">5</span> PACKS<br>FOR JUST 🎉',8.4,11.15,170,116),T('FOOD <span class="gold">ONLY</span> 🍛',11.4,16.1,200,120),
   T('<span class="gold">10</span> PACKS?',16.34,19.5,180,130),T('<span class="gold">15</span> PACKS?',19.64,23.5,180,130),T('<span class="gold">30</span> PACKS?',23.78,27.8,180,130),
   T('ORDER A DAY<br><span class="gold">BEFORE</span> YOUR EVENT!',28.08,30.1,180,104)],
 prices=[dict(text='₦17,500',a=8.16,b=11.15,top=1380,roll=.5),P('₦35,000',17.6,19.5),P('₦52,500',21.34,23.5),P('₦105,000',25.26,27.8)],
 wrongs=[dict(text='₦25,000',a=5.58,x=7.22,b=8.1,roll=.6)],guess=dict(a=3.9,b=5.5),
 chips=[C('🍛 JOLLOF + 🍗 CHICKEN',11.42,13.5),C('🍚 FRIED RICE + 🦃 TURKEY',13.7,16.1)],
 wa=dict(wa=30.34,n0=31.93,n1=33.26,n2=34.76),conf=[8.66,17.6,21.34,25.26,36.71],
 hits=[[.08,16],[7.22,26],[8.66,30],[11.42,14],[13.7,14],[17.6,28],[21.34,28],[25.26,34],[36.71,18]],
 flashes=[[.04,.5],[8.0,.4],[8.66,.6],[11.3,.35],[16.2,.4],[17.6,.5],[19.6,.4],[21.34,.5],[23.6,.4],[25.26,.6],[27.9,.35],[30.2,.35],[36.71,.55]],
 end=END('FOOD <span class="gold">ONLY</span> PACKS','🍛 Just the food, no drink',[('5 packs','₦17,500'),('10 packs','₦35,000'),('15 packs','₦52,500'),('30 packs','₦105,000')],'Jollof and chicken<br>or fried rice and turkey'))
tpl=open(G+'/gp.html').read()
for n,c in (('1',c1),('2',c2)):
    open(f'{G}/gp{n}_build.html','w').write(tpl.replace('__CFG__',json.dumps(c,ensure_ascii=False)))
    json.dump(sfx(c,[]),open(f'{G}/gp{n}_sfx.json','w'))
print('ok')
