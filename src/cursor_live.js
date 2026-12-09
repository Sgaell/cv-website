/* fun cursor */
(()=>{if(!matchMedia('(hover:hover) and (pointer:fine)').matches)return;
const st=document.createElement('style');st.textContent=`html.fc,html.fc *{cursor:none!important}
.cx-dot,.cx-ring{position:fixed;left:0;top:0;pointer-events:none;z-index:99999;border-radius:50%;will-change:transform}
.cx-dot{width:10px;height:10px;margin:-5px 0 0 -5px;background:#D58A94;box-shadow:0 0 0 2px rgba(255,255,255,.7)}
.cx-ring{width:38px;height:38px;margin:-19px 0 0 -19px;border:2px solid #D58A94;display:grid;place-items:center;font:700 11px 'DM Sans',sans-serif;color:#1C1C1E;transition:width .25s,height .25s,margin .25s,background .25s,border-color .25s,opacity .25s}
.cx-ring.big{width:64px;height:64px;margin:-32px 0 0 -32px;background:rgba(43,181,168,.3);border-color:#2BB5A8;color:#2BB5A8;backdrop-filter:none}
.cx-ring.down{width:26px;height:26px;margin:-13px 0 0 -13px}
.cx-ring.text{width:4px;height:30px;margin:-15px 0 0 -2px;border-radius:2px;background:#D58A94;border-color:#D58A94}
.cx-hide{opacity:0}
.cx-spark{position:fixed;pointer-events:none;z-index:99998;font-size:12px;color:#D58A94;animation:cxs .8s ease-out forwards}
@keyframes cxs{to{transform:translate(var(--dx),var(--dy)) scale(.2) rotate(140deg);opacity:0}}`;
document.head.appendChild(st);document.documentElement.classList.add('fc');
const d=document.createElement('div'),r=document.createElement('div');d.className='cx-dot cx-hide';r.className='cx-ring cx-hide';document.body.append(d,r);
const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
let x=-100,y=-100,rx=x,ry=y,last=0;
addEventListener('mousemove',e=>{x=e.clientX;y=e.clientY;d.classList.remove('cx-hide');r.classList.remove('cx-hide');d.style.transform=`translate(${x}px,${y}px)`;
 const t=e.target.closest&&e.target.closest('a,button,.flip,.bar,.pin,[role=button],summary,label');
 const tx=!t&&e.target.closest&&e.target.closest('input,textarea');
 r.classList.toggle('big',!!t);r.classList.toggle('text',!!tx);
 r.textContent=t?(t.closest('.flip')?'flip':t.matches('a[href^="http"]')?'↗':t.closest('.bar,.pin')?'open':'click'):'';
 const now=performance.now();if(!rm&&now-last>70&&Math.hypot(e.movementX,e.movementY)>14){last=now;const s=document.createElement('span');s.className='cx-spark';s.textContent=Math.random()<.5?'✦':'★';s.style.left=x+'px';s.style.top=y+'px';s.style.color=['#D58A94','#2BB5A8','#F7D070','#B9A4F2'][Math.random()*4|0];s.style.setProperty('--dx',(Math.random()*30-15)+'px');s.style.setProperty('--dy',(Math.random()*20+8)+'px');document.body.appendChild(s);setTimeout(()=>s.remove(),800)}
},{passive:true});
document.addEventListener('mouseleave',()=>{d.classList.add('cx-hide');r.classList.add('cx-hide')});
addEventListener('mousedown',()=>r.classList.add('down'));addEventListener('mouseup',()=>r.classList.remove('down'));
(function loop(){rx+=(x-rx)*(rm?1:.18);ry+=(y-ry)*(rm?1:.18);r.style.transform=`translate(${rx}px,${ry}px)`;requestAnimationFrame(loop)})();
})();