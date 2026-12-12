// node render.js in.html out.pdf [shotprefix]  -> tagged PDF with outline (bookmarks)
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
const path=require('path');
const [src,out,shot]=process.argv.slice(2);
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
  const p=await b.newPage({viewport:{width:794,height:1123}});
  await p.goto('file://'+path.resolve(src));
  await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(600);
  const info=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((pg,i)=>{const pr=pg.getBoundingClientRect();let m=0,over=[];for(const k of pg.querySelectorAll('*')){const r=k.getBoundingClientRect();if(!r.height||getComputedStyle(k).position==='absolute'&&k.classList.contains('bleed'))continue;m=Math.max(m,r.bottom-pr.top);if((r.right-pr.left>pr.width+1||r.bottom-pr.top>pr.height+1)&&!k.closest('.bleed'))over.push(k.tagName+'.'+k.className)}return {i:i+1,h:Math.round(pr.height),maxBottom:Math.round(m),overflow:over.slice(0,5)}}));
  if(info.length)console.log(JSON.stringify(info));
  await p.pdf({path:out,format:'A4',printBackground:true,preferCSSPageSize:true,tagged:true,outline:true});
  if(shot){const n=info.length;for(let i=0;i<n;i++){await p.locator('.page').nth(i).screenshot({path:`${shot}${i+1}.png`})}}
  await b.close();
})();
