const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [name,h,pad,food,z] of [['feed',1350,'56px','400px',1],['status',1920,'120px','560px',1.3]]){
 const p=await b.newPage({viewport:{width:1080,height:h},deviceScaleFactor:2});
 await p.goto('file://'+__dirname+'/post.html');
 await p.evaluate(([h,pad,food,z])=>{const s=document.documentElement.style;s.setProperty('--z',z);s.setProperty('--h',h+'px');s.setProperty('--pad',pad);s.setProperty('--food',food);},[h,pad,food,z]);
 await p.evaluate(()=>{document.getElementById('dots').innerHTML='';const H=document.documentElement.clientHeight;const c=['#C8102E','#F2A900','#E4572E','#FFC94A','#8BC34A'];let s=7;const r=()=>(s=(s*9301+49297)%233280)/233280;for(let i=0;i<70;i++){const z=6+r()*12,x=r()*1080,y=r()*H;if(x>140&&x<940&&y>H*.1&&y<H*.92)continue;const e=document.createElement('div');e.className='dot';Object.assign(e.style,{width:z+'px',height:z+'px',left:x+'px',top:y+'px',background:c[i%5],opacity:.85});document.getElementById('dots').appendChild(e)}});
 await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:`closing_${name}.png`});await p.close();}
await b.close();})();
