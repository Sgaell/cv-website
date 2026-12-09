import re
CSS=r"""
.sbtn{display:inline-flex;align-items:center;gap:8px;height:44px;min-width:44px;padding:0 14px;border-radius:999px;border:1px solid rgba(255,255,255,.28);background:rgba(255,255,255,.08);color:#fff;font:600 14px 'DM Sans',sans-serif;cursor:pointer;transition:background .2s,transform .2s cubic-bezier(.3,1.6,.5,1)}
.sbtn:hover{background:rgba(255,255,255,.18);transform:translateY(-1px)}
.sbtn svg{width:18px;height:18px;flex:none}
.sbtn kbd{font:600 11px 'DM Sans',sans-serif;opacity:.7;border:1px solid rgba(255,255,255,.3);border-radius:6px;padding:1px 6px;white-space:nowrap}
@media (max-width:1100px){.sbtn kbd,.sbtn .st{display:none}.sbtn{padding:0;justify-content:center;width:44px}}
.srch{position:fixed;inset:0;z-index:99990;display:none;align-items:flex-start;justify-content:center;padding:max(10vh,70px) 16px 16px;background:rgba(20,20,22,.45);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.srch.on{display:flex;animation:sfade .2s ease}
@keyframes sfade{from{opacity:0}to{opacity:1}}
@keyframes spop{from{opacity:0;transform:translateY(-12px) scale(.97)}to{opacity:1;transform:none}}
.sbox{width:min(640px,100%);max-height:min(72vh,640px);display:flex;flex-direction:column;background:light-dark(rgba(255,255,255,.92),rgba(35,35,38,.92));color:var(--ink);border:1px solid var(--edge);border-radius:26px;box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 30px 80px rgba(0,0,0,.35);backdrop-filter:blur(24px) saturate(180%);-webkit-backdrop-filter:blur(24px) saturate(180%);overflow:hidden;animation:spop .28s cubic-bezier(.22,1,.36,1)}
.sin{display:flex;align-items:center;gap:12px;padding:16px 20px;border-bottom:1px solid var(--edge)}
.sin svg{width:22px;height:22px;color:var(--rose-d);flex:none}
.sin input{flex:1;border:0;background:transparent;color:var(--ink);font:500 19px 'DM Sans',sans-serif;outline:none;padding:4px 0}
.sin input::placeholder{color:var(--mute)}.sin input::-webkit-search-cancel-button{display:none}@media (pointer:coarse){.sx{font-size:0;width:34px;height:34px;padding:0}.sx::after{content:'✕';font-size:15px}}
.sx{border:0;background:light-dark(#EDEDF0,#38383C);color:var(--ink);border-radius:999px;font:600 12px 'DM Sans',sans-serif;padding:6px 10px;cursor:pointer}
.ssug{padding:14px 20px 18px}
.ssug p{margin:0 0 10px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.ssug div{display:flex;flex-wrap:wrap;gap:8px}
.ssug button{border:0;cursor:pointer;border-radius:999px;padding:8px 14px;font:600 14px 'DM Sans',sans-serif;color:#1C1C1E;transition:transform .18s cubic-bezier(.3,1.6,.5,1)}
.ssug button:hover{transform:translateY(-2px) rotate(-2deg)}
.ssug button:nth-child(5n+1){background:#F2C6CC}.ssug button:nth-child(5n+2){background:#BFE9DC}.ssug button:nth-child(5n+3){background:#D9CDF8}.ssug button:nth-child(5n+4){background:#FBE1A6}.ssug button:nth-child(5n){background:#C9E2FA}
.sres{list-style:none;margin:0;padding:8px;overflow:auto}
.sres li a{display:block;padding:12px 14px;border-radius:16px;text-decoration:none;color:var(--ink)}
.sres li a:hover,.sres li a[aria-selected=true]{background:light-dark(#F4E3E6,#3A2E31)}
.sres .sec{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--teal-d);margin-bottom:2px}
.sres .snip{display:block;font-size:15px;line-height:1.45;color:var(--soft)}
.sres .snip b,.sres mark{background:#F7CF6B;color:#1C1C1E;border-radius:4px;padding:0 2px;font-weight:700}
.snone{padding:22px 20px;color:var(--soft)}
.sfoot{display:flex;gap:14px;padding:10px 20px;border-top:1px solid var(--edge);font-size:12px;color:var(--mute)}
.sfoot kbd{font:600 11px 'DM Sans',sans-serif;border:1px solid var(--edge);border-radius:6px;padding:1px 6px}
@media (max-width:620px){.srch{padding:12px 10px}.sbox{max-height:calc(100dvh - 24px)}.sfoot{display:none}}
.shit{outline:3px solid #F7CF6B!important;outline-offset:6px;border-radius:12px;transition:outline-color 1.2s}
.shit.fade{outline-color:transparent!important}
"""
ICON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>'
T={'en':dict(btn='Search',open='Search the site',ph='Events, AI, Along, languages…',close='Esc',try_='Try',none='Nothing found for',hint1='to move',hint2='to open',
  sug=['Results','Events','Automation','AI agents','Google Ads','Social media','Languages','Education','Business services']),
   'hu':dict(btn='Keresés',open='Keresés az oldalon',ph='Rendezvény, AI, Along, nyelvek…',close='Esc',try_='Próbáld',none='Nincs találat erre:',hint1='lépkedés',hint2='megnyitás',
  sug=['Eredmények','Rendezvény','Automatizálás','AI','Google Ads','Közösségi média','Nyelvek','Tanulmányok','Üzleti szolgáltatások'])}
def js(L,svc):
  return r"""<script>/*SEARCH*/(()=>{const L=%s;
const ov=document.createElement('div');ov.className='srch';ov.id='srch';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');ov.setAttribute('aria-label',L.open);
ov.innerHTML='<div class="sbox"><div class="sin">%s<input type="search" id="sq" autocomplete="off" spellcheck="false" aria-controls="sres" placeholder="'+L.ph+'"><button class="sx" type="button">'+L.close+'</button></div><div class="ssug"><p>'+L.try_+'</p><div></div></div><ul class="sres" id="sres" role="listbox"></ul><div class="sfoot"><span><kbd>↑</kbd> <kbd>↓</kbd> '+L.hint1+'</span><span><kbd>Enter</kbd> '+L.hint2+'</span><span><kbd>Esc</kbd></span></div></div>';
document.body.appendChild(ov);const q=ov.querySelector('#sq'),res=ov.querySelector('#sres'),sug=ov.querySelector('.ssug');
L.sug.forEach(s=>{const b=document.createElement('button');b.type='button';b.textContent=s;b.onclick=()=>{q.value=s;run()};sug.lastChild.appendChild(b)});
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
let idx=null;function build(){idx=[];const seen=new Set();
document.querySelectorAll('main h2,main h3,main h4,main p,main li,main figcaption,main blockquote,main .bar,main dt,main dd,section h2,section h3,section h4,section p,section li,section figcaption,section blockquote,header h1,header p').forEach(el=>{
if(el.closest('#srch,nav,svg,script,style,[aria-hidden=true]'))return;if(seen.has(el))return;seen.add(el);
let t=(el.innerText||el.textContent||'').replace(/\s+/g,' ').trim();if(t.length<3)return;
if([...el.children].some(c=>/^(P|LI|H2|H3|H4|UL)$/.test(c.tagName)))return;
const sec=el.closest('section[id],header[id],footer');let name='';if(sec){const h=sec.querySelector('h2,h1');name=h?h.textContent.replace(/\s+/g,' ').trim():''}
const head=/^H[1-4]$/.test(el.tagName);idx.push({el,t,n:norm(t),sec:name,head})})}
let sel=0,hits=[];
function esc(s){return s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function snip(t,terms){const n=norm(t);let p=-1;for(const w of terms){p=n.indexOf(w);if(p>=0)break}let s=Math.max(0,p-50),e=Math.min(t.length,s+150);let out=(s>0?'…':'')+t.slice(s,e)+(e<t.length?'…':'');let h=esc(out);
terms.forEach(w=>{if(!w)return;const nn=norm(out);let r='',i=0,k;const lo=nn;let acc='';let j=0;while((k=lo.indexOf(w,j))>=0){acc+=esc(out.slice(j,k))+'<mark>'+esc(out.slice(k,k+w.length))+'</mark>';j=k+w.length}acc+=esc(out.slice(j));h=acc;out=out});return h}
function run(){if(!idx)build();const v=norm(q.value.trim());sug.style.display=v?'none':'';res.innerHTML='';hits=[];sel=0;if(!v)return;
const terms=v.split(/\s+/).filter(Boolean);
hits=idx.map(o=>{if(!terms.every(w=>o.n.includes(w)))return null;let sc=0;terms.forEach(w=>{if(o.n.startsWith(w))sc+=3;if(new RegExp('\\b'+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).test(o.n))sc+=2;sc+=1});if(o.head)sc+=4;if(norm(o.sec).includes(v))sc+=1;sc-=Math.min(o.t.length,400)/400;return {o,sc}}).filter(Boolean).sort((a,b)=>b.sc-a.sc).slice(0,12);
if(!hits.length){res.innerHTML='<li class="snone">'+L.none+' “'+esc(q.value.trim())+'”</li>';return}
hits.forEach((h,i)=>{const li=document.createElement('li');li.innerHTML='<a href="#" role="option" aria-selected="'+(i==0)+'"><span class="sec">'+esc(h.o.sec||'contentpoet')+'</span><span class="snip">'+snip(h.o.t,terms)+'</span></a>';li.firstChild.onclick=e=>{e.preventDefault();go(i)};res.appendChild(li)})}
function mark(){[...res.querySelectorAll('a')].forEach((a,i)=>{a.setAttribute('aria-selected',i==sel);if(i==sel)a.scrollIntoView({block:'nearest'})})}
function go(i){const h=hits[i];if(!h)return;close();let el=h.o.el;const fl=el.closest('.flip');if(fl)el=fl;
const dt=el.closest('details');if(dt)dt.open=true;
el.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'center'});
el.classList.add('shit');setTimeout(()=>el.classList.add('fade'),1400);setTimeout(()=>el.classList.remove('shit','fade'),2800)}
let last=null;function open(){last=document.activeElement;ov.classList.add('on');document.documentElement.style.overflow='hidden';setTimeout(()=>q.focus(),30);run()}
function close(){ov.classList.remove('on');document.documentElement.style.overflow='';if(last&&last.focus)last.focus({preventScroll:true})}
q.addEventListener('input',run);ov.querySelector('.sx').onclick=close;ov.addEventListener('click',e=>{if(e.target===ov)close()});
ov.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();close()}else if(e.key==='ArrowDown'&&hits.length){e.preventDefault();sel=(sel+1)%%hits.length;mark()}else if(e.key==='ArrowUp'&&hits.length){e.preventDefault();sel=(sel-1+hits.length)%%hits.length;mark()}else if(e.key==='Enter'&&hits.length){e.preventDefault();go(sel)}});
document.addEventListener('keydown',e=>{if(ov.classList.contains('on'))return;const tg=e.target;const typing=tg&&(/INPUT|TEXTAREA|SELECT/.test(tg.tagName)||tg.isContentEditable);
if(((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k')||(!typing&&e.key==='/')){e.preventDefault();open()}});
document.querySelectorAll('.sbtn').forEach(b=>b.addEventListener('click',open));
const mac=/Mac|iPhone|iPad/.test(navigator.platform);document.querySelectorAll('.sbtn kbd').forEach(k=>k.textContent=mac?'⌘K':'Ctrl K');
})();</script>
"""%(__import__('json').dumps(L,ensure_ascii=False),ICON)
def btn(L): return '<button class="sbtn" type="button" aria-label="%s" aria-haspopup="dialog" aria-controls="srch">%s<span class="st">%s</span><kbd>Ctrl K</kbd></button>\n    '%(L['open'],ICON,L['btn'])
def apply(path,lang):
  t=open(path).read();L=T[lang]
  t=re.sub(r'<script>/\*SEARCH\*/.*?</script>\n','',t,flags=re.S)
  t=re.sub(r'[ \t]*<button class="sbtn".*?</button>\s*\n','',t,flags=re.S)
  t=re.sub(r'/\*SRCH\*/.*?/\*/SRCH\*/','',t,flags=re.S)
  t=t.replace('.hstack{position:relative','/*SRCH*/'+CSS.replace('\n','')+'/*/SRCH*/.hstack{position:relative',1)
  i=t.find('<div class="nav-r">');j=t.find('\n',i)+1;t=t[:j]+'    '+btn(L).rstrip(' ')+t[j:] if False else t[:j]+'    '+btn(L).rstrip()+'\n'+t[j:]
  t=t.rstrip()+'\n'+js(L,False)
  open(path,'w').write(t)
apply('template.html','en');apply('template_hu.html','hu')
