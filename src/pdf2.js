const {chromium}=require('playwright');const [src,out,shot]=process.argv.slice(2);(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});await p.goto('file://'+process.cwd()+'/'+src);await p.waitForTimeout(1500);
console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.page')].map(pg=>[...pg.children].map(c=>{const r=c.getBoundingClientRect(),pr=pg.getBoundingClientRect();let m=0;for(const k of c.querySelectorAll('*')){const kr=k.getBoundingClientRect();if(kr.height)m=Math.max(m,kr.bottom-pr.top)}return [c.tagName,Math.round(m),Math.round(pr.height)]})))));
await p.pdf({path:out,format:'A4',printBackground:true,preferCSSPageSize:true});
const n=await p.evaluate(()=>document.querySelectorAll('.page').length);
for(let i=0;i<n;i++){const el=p.locator('.page').nth(i);await el.screenshot({path:`${shot}${i+1}.png`})}
await b.close()})()
