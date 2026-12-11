from qa_css import QA_CSS,qa
CURSOR_JS=open('cursor_live.js').read()
import html, json, sys, re
sys.path.insert(0,'.')
import svc, seo
from price_copy import SMM, PPC, SMM_TIERS, PPC_TIERS, SRC
e=html.escape
def ft(n,lang): 
  s=f'{n:,}'.replace(',', ' ' if lang=='hu' else ',')
  return s+(' Ft' if lang=='hu' else ' HUF')
CSS=r'''
.p-hero .wrap{grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr)!important}
.p-sum{padding:24px;border-radius:30px;background:linear-gradient(160deg,rgba(255,255,255,.14),rgba(255,255,255,.04))!important}
.p-sum .ah{margin:2px 4px 14px!important;font-family:'DM Sans',sans-serif;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#B9B9BE;margin:2px 4px 14px}
.p-sum a{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 16px;border-radius:18px;background:rgba(28,28,30,.55);border:1px solid rgba(255,255,255,.1);text-decoration:none;color:#fff;margin-bottom:8px;transition:transform .25s cubic-bezier(.22,1,.36,1),background .2s}
.p-sum a:hover{transform:translateX(4px);background:rgba(28,28,30,.75)}
.p-sum a b{font-weight:700}.p-sum a span{font-family:'Anton',sans-serif;font-size:24px;letter-spacing:.01em}
.p-sum a:nth-child(3){background:var(--rose);color:#1C1C1E;border-color:transparent}
.p-sum .avg{display:flex;align-items:center;gap:10px;margin-top:14px;padding:12px 14px;border-radius:16px;background:var(--mint);color:#1C1C1E;font-size:14.5px;font-weight:600;line-height:1.35}
.p-sum .avg i{font-style:normal;font-size:22px}
#problems{padding-top:clamp(104px,11vw,160px)!important}
.p-tiers{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;align-items:stretch}
.p-t{position:relative;display:flex;flex-direction:column;padding:clamp(24px,2.6vw,34px);border-radius:30px;background:var(--card);border:1px solid var(--edge);box-shadow:0 20px 50px -30px rgba(28,28,30,.35);transition:transform .35s cubic-bezier(.22,1,.36,1)}
.p-t:hover{transform:translateY(-6px)}
.p-t h3{font-size:clamp(30px,3vw,42px)}
.p-t .who{color:var(--soft);font-size:15.5px;margin:6px 0 18px;min-height:3em}
.p-t .pr{font-family:'Anton',sans-serif;font-size:clamp(40px,4.4vw,58px);line-height:1}
.p-t .per{display:block;font-size:14px;color:var(--mute);margin:6px 0 4px}
.p-t .su{font-size:13.5px;color:var(--soft);margin:0 0 4px}
.p-t ul{list-style:none;margin:18px 0 24px;padding:18px 0 0;border-top:1px dashed var(--edge);display:grid;gap:10px;flex:1}
.p-t li{display:flex;gap:10px;font-size:15.5px;line-height:1.4}
.p-t li::before{content:"✓";flex:none;width:22px;height:22px;border-radius:8px;display:grid;place-items:center;background:light-dark(#E3F5F2,#1E3B38);color:var(--teal-d);font-size:12px;font-weight:700;margin-top:1px}
.p-t .pill{justify-content:center;background:light-dark(#1C1C1E,#F4F4F4);color:light-dark(#fff,#1C1C1E)}
.p-t.pop{background:#1C1C1E;color:#fff;border-color:rgba(255,255,255,.14);box-shadow:0 30px 70px -30px rgba(213,138,148,.6),0 0 0 3px var(--rose)}
.p-t.pop .who,.p-t.pop .su{color:#C9C9CE}.p-t.pop .per{color:#9A9AA0}
.p-t.pop ul{border-color:rgba(255,255,255,.16)}
.p-t.pop li::before{background:var(--rose);color:#1C1C1E}
.p-t.pop .pill{background:var(--rose);color:#1C1C1E}
.p-t .bdg{position:absolute;top:-16px;right:22px;transform:rotate(4deg);background:var(--sun);color:#1C1C1E;font-family:'Anton',sans-serif;text-transform:uppercase;font-size:17px;padding:7px 14px;border-radius:12px;box-shadow:4px 4px 0 #1C1C1E}
.p-above{margin:22px 0 0;padding:16px 20px;border-radius:20px;background:light-dark(#EEE9FB,#2A2638);font-size:15.5px}
.p-mk{display:grid;gap:22px;padding:clamp(22px,3vw,36px);border-radius:30px;background:var(--card);border:1px solid var(--edge)}
.p-row{display:grid;grid-template-columns:minmax(0,250px) minmax(0,1fr);gap:20px;align-items:center}
.p-row .lb b{display:block;font-weight:700}.p-row .lb span{display:block;font-size:13.5px;color:var(--mute);margin-top:2px}
.p-tr{position:relative;height:70px}html,body{overflow-x:clip}
.p-tr .ax{position:absolute;left:0;right:0;top:28px;height:4px;border-radius:4px;background:light-dark(#ECECEF,#2E2E32)}
.p-tr .bd{position:absolute;top:22px;height:16px;border-radius:10px;background:linear-gradient(90deg,#BFE9DC,#D9CDF8)}
.p-tr .av{position:absolute;top:16px;width:2px;height:28px;margin-left:-1px;background:var(--ink);border-radius:2px}
.p-tr .av em{position:absolute;bottom:30px;left:50%;transform:translateX(-50%);white-space:nowrap;font-style:normal;font-size:11.5px;color:var(--soft)}
.p-tr .me{position:absolute;top:18px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:var(--rose);border:3px solid var(--card);box-shadow:0 0 0 2px var(--rose),0 6px 14px rgba(213,138,148,.6)}
.p-tr .me em{position:absolute;top:30px;left:50%;transform:translateX(-50%);white-space:nowrap;font-style:normal;font-size:12.5px;font-weight:700;color:var(--rose-d)}
.p-tr .mn,.p-tr .mx{position:absolute;top:44px;font-size:11.5px;color:var(--mute)}
.p-tr .mx{transform:translateX(-100%)}
.p-mk .leg{display:flex;flex-wrap:wrap;gap:18px;font-size:13.5px;color:var(--soft);padding-top:6px;border-top:1px dashed var(--edge)}
.p-mk .leg span{display:inline-flex;align-items:center;gap:8px}
.p-mk .leg i{display:inline-block;width:22px;height:10px;border-radius:6px;background:linear-gradient(90deg,#BFE9DC,#D9CDF8)}
.p-mk .leg i.a{width:2px;height:16px;background:var(--ink)}.p-mk .leg i.m{width:14px;height:14px;border-radius:50%;background:var(--rose)}
.p-ex{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px}
.p-ex div{padding:20px 22px;border-radius:22px;background:var(--card);border:1px solid var(--edge)}
.p-ex b{display:block;font-size:17px}.p-ex strong{display:inline-block;margin:6px 0;padding:4px 12px;border-radius:99px;background:light-dark(#F7E3E6,#3A2E31);color:var(--rose-d);font-size:14px}
.p-ex span{display:block;color:var(--soft);font-size:14.5px;line-height:1.45}
.p-inc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.p-inc div{padding:22px;border-radius:24px;background:#1C1C1E;color:#fff}
.p-inc i{display:grid;place-items:center;width:46px;height:46px;border-radius:15px;font-style:normal;font-size:22px;margin-bottom:14px}
.p-inc div:nth-child(1) i{background:var(--rose)}.p-inc div:nth-child(2) i{background:var(--sun)}.p-inc div:nth-child(3) i{background:var(--teal)}.p-inc div:nth-child(4) i{background:var(--lilac)}
.p-inc b{display:block;font-size:17px;margin-bottom:6px}.p-inc span{color:#C9C9CE;font-size:14.5px;line-height:1.45}
.p-faq{display:grid;gap:10px;max-width:880px}
.p-faq details{border-radius:20px;background:var(--card);border:1px solid var(--edge);padding:4px 22px}
.p-faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:16px 0;font-weight:700;font-size:17px}
.p-faq summary::-webkit-details-marker{display:none}
.p-faq summary::after{content:"+";flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:light-dark(#F1F1F3,#2E2E32);font-size:18px;transition:transform .25s}
.p-faq details[open] summary::after{transform:rotate(45deg);background:var(--rose);color:#1C1C1E}
.p-faq p{margin:0 0 18px;color:var(--soft)}
.p-src{margin-top:28px;font-size:14px;color:var(--soft)}
.p-src summary{cursor:pointer;font-weight:700;color:var(--ink)}
.p-src ul{margin:10px 0 6px;padding-left:20px}.p-src a{color:var(--teal-d)}
.p-cta{padding-top:clamp(64px,7.5vw,108px)!important;padding-bottom:calc(clamp(64px,7.5vw,108px) + clamp(28px,4vw,56px))!important;position:relative;overflow:hidden;border-radius:clamp(28px,4vw,56px) clamp(28px,4vw,56px) 0 0;background:linear-gradient(135deg,#F2B8C0,#E9C9D4 45%,#CDBDF6);color:#1C1C1E}
.p-cta .wrap{position:relative;display:grid;grid-template-columns:minmax(0,1.2fr) auto;gap:28px;align-items:end}
.p-cta h2{font-size:clamp(44px,6.4vw,88px);line-height:1.24!important}.p-cta h2 b{font-weight:400;color:var(--rose);-webkit-text-stroke:0;background:#1C1C1E;padding:0 .14em;border-radius:.14em;-webkit-box-decoration-break:clone;box-decoration-break:clone;line-height:1.18}
.p-cta p{max-width:56ch;font-size:18px;margin:16px 0 0;color:#3A3A3E}
.p-cta .bt{display:flex;flex-direction:column;gap:10px}
.p-cta .pill{justify-content:center;background:#1C1C1E;color:#fff}.p-cta .pill.gh{background:rgba(255,255,255,.55);color:#1C1C1E}
.p-cta .sib{display:inline-block;margin-top:26px;font-weight:700;color:#1C1C1E}
.p-pb{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.p-pb div{display:flex;flex-direction:column;gap:6px;padding:24px;border-radius:24px;background:var(--card);border:1px solid var(--edge)}.p-pb i{font-style:normal;font-size:28px}.p-pb b{font-size:18px}.p-pb span{color:var(--soft);font-size:15px;line-height:1.45}
.p-res{margin:16px 0 0;padding:18px 22px;border-radius:22px;background:var(--mint);color:#1C1C1E;font-weight:600;font-size:16.5px}
#packages .p-inc{margin-top:22px}
.p-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;counter-reset:s}.p-steps li{padding:24px;border-radius:24px;background:var(--card);border:1px solid var(--edge)}.p-steps span{display:inline-grid;place-items:center;width:42px;height:42px;border-radius:14px;background:var(--rose);color:#1C1C1E;font-family:'Anton',sans-serif;font-size:18px;margin-bottom:12px}.p-steps li:nth-child(2) span{background:var(--sun)}.p-steps li:nth-child(3) span{background:var(--mint)}.p-steps li:nth-child(4) span{background:var(--lilac)}.p-steps b{display:block;font-size:17.5px}.p-steps p{margin:6px 0 0;color:var(--soft);font-size:15px;line-height:1.45}
.p-rs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.p-rs>div{padding:26px;border-radius:26px;background:var(--card);border:1px solid var(--edge)}.p-rs>div.me{background:#1C1C1E;color:#fff;border-color:light-dark(transparent,rgba(255,255,255,.14))}.p-rs h3{font-size:30px;margin-bottom:14px}.p-rs .me h3{color:var(--rose)}.p-rs ul{margin:0;padding:0;list-style:none;display:grid;gap:10px}.p-rs li{display:flex;gap:10px;font-size:15.5px;line-height:1.45}.p-rs li::before{content:"→";flex:none;color:var(--teal-d);font-weight:700}.p-rs .me li::before{color:var(--rose)}
.p-cost{margin-top:16px;padding:24px 26px;border-radius:26px;background:light-dark(#FFF4D6,#3A3220);border:1.5px dashed light-dark(#E0B84A,#8A7334)}.p-cost h3{font-family:'DM Sans',sans-serif;text-transform:none;font-size:19px;font-weight:700;margin-bottom:12px}.p-cost>div{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.p-cost p{margin:0;font-size:15.5px;line-height:1.5;color:var(--soft)}.p-cost p b{display:block;color:var(--ink);font-size:16.5px;margin-bottom:2px}
.p-pf{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.p-pf div{padding:24px;border-radius:24px;background:var(--card);border:1px solid var(--edge)}.p-pf b{display:block;font-family:'Anton',sans-serif;font-weight:400;font-size:clamp(34px,3.6vw,48px);line-height:1;margin-bottom:10px;color:var(--rose-d)}.p-pf span{color:var(--soft);font-size:15.5px;line-height:1.45}
.p-q{margin:16px 0 0;padding:26px 30px;border-radius:26px;background:#1C1C1E;color:#fff}.p-q p{margin:0;font-size:clamp(17px,1.6vw,20px);line-height:1.5}.p-q cite{display:block;margin-top:12px;font-style:normal;color:#B9B9BE;font-size:14px}
.p-pf .ic i{display:block;font-style:normal;font-size:28px;margin-bottom:8px}.p-pf .ic strong{display:block;font-size:18px;margin-bottom:6px}.p-note{margin:14px 0 0;font-size:14.5px;color:var(--soft)}
/*PX*/
.p-steps{gap:18px;position:relative}
.p-steps li{position:relative;padding:28px 24px 26px;border-radius:26px;overflow:visible;transition:transform .3s cubic-bezier(.22,1,.36,1),box-shadow .3s}
.p-steps li:hover{transform:translateY(-5px);box-shadow:0 18px 40px rgba(0,0,0,.12)}
.p-steps li::before{content:"";position:absolute;left:24px;right:24px;top:0;height:5px;border-radius:0 0 6px 6px;background:var(--rose)}
.p-steps li:nth-child(2)::before{background:var(--sun)}.p-steps li:nth-child(3)::before{background:var(--mint)}.p-steps li:nth-child(4)::before{background:var(--lilac)}
.p-steps span{width:58px;height:58px;border-radius:18px;font-size:24px;border:2px solid #1C1C1E;box-shadow:4px 4px 0 light-dark(#1C1C1E,rgba(255,255,255,.85));transform:rotate(-4deg);margin-bottom:16px}
.p-steps li:nth-child(even) span{transform:rotate(4deg)}
.p-steps b{font-size:19px}
@media (min-width:981px){.p-steps li:not(:last-child)::after{content:"";position:absolute;top:56px;right:-19px;width:20px;height:3px;background:repeating-linear-gradient(90deg,var(--ink) 0 5px,transparent 5px 9px);z-index:2}}
.p-rs{position:relative;gap:20px}
.p-rs>div{padding:30px;border-radius:28px}
.p-rs>div.you{background:var(--mint);color:#1C1C1E;border:2px solid #1C1C1E;box-shadow:6px 6px 0 light-dark(#1C1C1E,rgba(255,255,255,.85));transform:rotate(-.6deg)}
.p-rs .you h3{color:#1C1C1E}.p-rs .you li::before{color:#1C1C1E}
.p-rs>div.me{position:relative;overflow:hidden;transform:rotate(.6deg);box-shadow:6px 6px 0 var(--rose)}
.p-rs>div.me::after{content:"";position:absolute;width:320px;height:320px;right:-120px;top:-140px;border-radius:50%;background:radial-gradient(circle,rgba(213,138,148,.45),transparent 65%);pointer-events:none}
.p-rs h3{font-size:44px;margin-bottom:16px}
.p-rs .hs{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-8deg);z-index:3;width:62px;height:62px;border-radius:50%;display:grid;place-items:center;font-size:30px;background:var(--sun);border:2px solid #1C1C1E;box-shadow:3px 3px 0 #1C1C1E}
@media (max-width:980px){.p-rs .hs{display:none}}
.p-cost{border-radius:28px;padding:28px 30px;box-shadow:0 10px 30px rgba(224,184,74,.18)}
.p-pf{gap:18px}
.p-pf>div{position:relative;overflow:hidden;padding:28px 26px;border-radius:28px;background:var(--rose);color:#1C1C1E;border:2px solid #1C1C1E;box-shadow:6px 6px 0 light-dark(#1C1C1E,rgba(255,255,255,.85));transition:transform .3s cubic-bezier(.22,1,.36,1)}
.p-pf>div:nth-child(2){background:var(--sun)}.p-pf>div:nth-child(3){background:var(--mint)}
.p-pf>div:nth-child(1){transform:rotate(-1deg)}.p-pf>div:nth-child(2){transform:rotate(.7deg)}.p-pf>div:nth-child(3){transform:rotate(-.5deg)}
.p-pf>div:hover{transform:rotate(0) translate(-3px,-3px)}
.p-pf>div::after{content:"";position:absolute;z-index:0;width:150px;height:150px;right:-70px;top:-70px;border-radius:50%;background:rgba(255,255,255,.28);pointer-events:none}.p-pf>div>*{position:relative;z-index:1}
.p-pf b{color:#1C1C1E;font-size:clamp(54px,6vw,84px);margin-bottom:12px}
.p-pf span{color:#1C1C1E;font-size:16px;font-weight:500}
.p-pf .ic i{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;background:#fff;border:2px solid #1C1C1E;font-size:28px;margin-bottom:14px}
.p-pf .ic strong{font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;font-size:26px;line-height:1.05;color:#1C1C1E}
.p-q{position:relative;overflow:hidden;margin-top:22px;padding:40px 40px 34px 110px;border-radius:30px;isolation:isolate}
.p-q::before{content:"";position:absolute;z-index:-1;width:460px;height:460px;right:-160px;top:-200px;border-radius:50%;background:radial-gradient(circle,rgba(213,138,148,.4),transparent 65%)}
.p-q::after{content:"";position:absolute;z-index:-1;width:380px;height:380px;left:-160px;bottom:-220px;border-radius:50%;background:radial-gradient(circle,rgba(43,181,168,.3),transparent 65%)}
.p-q .qm{position:absolute;left:30px;top:6px;font-family:'Anton',sans-serif;font-size:150px;line-height:1;color:var(--rose)}
.p-q p{font-size:clamp(19px,1.9vw,24px);font-weight:500}
.p-q cite{margin-top:16px;font-weight:700;color:var(--rose)}
@media (max-width:560px){.p-q{padding:64px 22px 24px}.p-q .qm{left:18px;top:-6px;font-size:110px}}
.p-note{display:flex;gap:10px;align-items:flex-start;padding:14px 18px;border-radius:16px;background:var(--card);border:1px solid var(--edge);margin-top:18px}
.p-note::before{content:"ℹ";flex:none;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;background:var(--teal);color:#fff;font-size:13px;font-weight:700}
.p-ex{gap:18px}
.p-ex .tag{position:relative;display:flex;flex-direction:column;padding:24px 24px 22px 50px;border-radius:20px 26px 26px 20px;background:var(--tc);color:#1C1C1E;border:2px solid #1C1C1E;box-shadow:5px 5px 0 light-dark(#1C1C1E,rgba(255,255,255,.85));transition:transform .3s cubic-bezier(.22,1,.36,1)}
.p-ex .t0{--tc:var(--rose);transform:rotate(-.8deg)}.p-ex .t1{--tc:var(--sun);transform:rotate(.6deg)}.p-ex .t2{--tc:var(--mint);transform:rotate(-.4deg)}.p-ex .t3{--tc:var(--lilac);transform:rotate(.8deg)}
.p-ex .tag:hover{transform:rotate(0) translate(-3px,-3px)}
.p-ex .tag::before{content:"";position:absolute;left:34px;top:14px;bottom:14px;border-left:2px dashed rgba(28,28,30,.45)}
.p-ex .hole{position:absolute;left:12px;top:50%;width:14px;height:14px;margin-top:-7px;border-radius:50%;background:var(--bg);border:2px solid #1C1C1E}
.p-ex b{font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;font-size:24px;line-height:1.05;color:#1C1C1E}
.p-ex span{color:#1C1C1E;margin-top:6px;flex:1}
.p-ex strong{align-self:flex-start;margin:14px 0 0;padding:7px 14px;border-radius:99px;background:#1C1C1E;color:#fff;font-size:15px}
/*/PX*/
/*PY*/
.p-pbx{position:relative;overflow:hidden;isolation:isolate;padding:clamp(28px,4.5vw,60px);border-radius:clamp(26px,3vw,40px);background:#1C1C1E;color:#F4F4F4;border:1px solid rgba(255,255,255,.1)}
.p-pbx::before,.p-pbx::after{content:"";position:absolute;z-index:-1;border-radius:50%;pointer-events:none;animation:pbg 14s ease-in-out infinite alternate}
.p-pbx::before{width:520px;height:520px;left:-180px;top:-240px;background:radial-gradient(circle,rgba(213,138,148,.42),transparent 65%)}
.p-pbx::after{width:520px;height:520px;right:-200px;bottom:-260px;background:radial-gradient(circle,rgba(43,181,168,.36),transparent 65%);animation-delay:-7s}
@keyframes pbg{to{transform:translate(50px,30px) scale(1.1)}}
.p-pbx .sec-h h2{color:#F4F4F4}
.p-pb{gap:16px}
.p-pb>div{position:relative;padding:26px 24px;border-radius:24px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);backdrop-filter:blur(12px) saturate(1.4);-webkit-backdrop-filter:blur(12px) saturate(1.4);box-shadow:inset 0 1px 0 rgba(255,255,255,.12);transition:transform .3s cubic-bezier(.22,1,.36,1),background .25s}
.p-pb>div:hover{transform:translateY(-4px) rotate(-.4deg);background:rgba(255,255,255,.1)}
.p-pb i{width:54px;height:54px;border-radius:16px;display:grid;place-items:center;background:var(--rose);margin-bottom:10px;box-shadow:0 8px 20px rgba(0,0,0,.25)}
.p-pb>div:nth-child(2) i{background:var(--sun)}.p-pb>div:nth-child(3) i{background:var(--lilac)}
.p-pb b{color:#F4F4F4;font-size:19px}
.p-pb>div>span:not(.x){color:#B9B9BE}
.p-pb .x{position:absolute;top:18px;right:18px;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font-size:13px;font-weight:800;color:#FF8A8A;background:rgba(255,107,107,.14);border:1.5px solid rgba(255,138,138,.5)}
.p-res{position:relative;display:flex;align-items:center;gap:16px;margin:22px 0 0;padding:20px 24px;border-radius:24px;background:var(--mint);color:#1C1C1E;font-weight:700;font-size:clamp(16px,1.5vw,19px);line-height:1.45;border:2px solid #1C1C1E;box-shadow:6px 6px 0 var(--teal)}
.p-res .ok{flex:none;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:#1C1C1E;color:var(--mint);font-size:22px;font-weight:800}
.p-inc{gap:16px}
.p-inc>div{position:relative;overflow:hidden;padding:26px 24px 24px;border-radius:26px;background:var(--card);color:var(--ink);border:2px solid #1C1C1E;box-shadow:5px 5px 0 light-dark(#1C1C1E,rgba(255,255,255,.85));transition:transform .3s cubic-bezier(.22,1,.36,1)}
.p-inc>div:nth-child(odd){transform:rotate(-.6deg)}.p-inc>div:nth-child(even){transform:rotate(.6deg)}
.p-inc>div:hover{transform:rotate(0) translate(-3px,-3px)}
.p-inc>div::before{content:"";position:absolute;left:0;right:0;top:0;height:8px;background:var(--rose)}
.p-inc>div:nth-child(2)::before{background:var(--sun)}.p-inc>div:nth-child(3)::before{background:var(--mint)}.p-inc>div:nth-child(4)::before{background:var(--lilac)}
.p-inc i{width:56px;height:56px;border-radius:17px;font-size:26px;border:2px solid #1C1C1E;transform:rotate(-5deg)}
.p-inc div:nth-child(3) i{background:var(--mint)}
.p-inc b{font-size:18.5px;color:var(--ink)}
.p-inc>div>span:not(.stamp){color:var(--soft)}
.p-inc .stamp{position:absolute;top:20px;right:18px;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--teal);color:#fff;font-weight:800;font-size:16px;transform:rotate(12deg);box-shadow:0 0 0 4px light-dark(rgba(43,181,168,.18),rgba(43,181,168,.28))}
.p-fq{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.6fr);gap:clamp(24px,4vw,56px);align-items:start}
.p-fq .fql{position:sticky;top:110px}
.p-fq .fqc{margin-top:18px;padding:24px;border-radius:26px;background:var(--sun);color:#1C1C1E;border:2px solid #1C1C1E;box-shadow:6px 6px 0 light-dark(#1C1C1E,rgba(255,255,255,.85));transform:rotate(-1deg)}
.p-fq .fqc .em{display:block;font-size:34px;margin-bottom:6px}
.p-fq .fqc b{display:block;font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;font-size:28px;line-height:1.05}
.p-fq .fqc p{margin:8px 0 16px;color:#1C1C1E;font-size:15.5px}
.p-fq .fqc .pill{display:inline-flex;background:#1C1C1E;color:#fff;padding:12px 20px;border-radius:99px;font-weight:700;text-decoration:none}
.p-faq{max-width:none;gap:12px}
.p-faq details{padding:4px 22px;border-radius:22px;transition:background .25s,border-color .25s,box-shadow .25s}
.p-faq details:hover{border-color:var(--rose)}
.p-faq details[open]{background:light-dark(#FFF1F3,#2C2326);border-color:var(--rose);box-shadow:5px 5px 0 var(--rose)}
.p-faq summary{justify-content:flex-start;padding:18px 0;font-size:17.5px}
.p-faq summary>span{padding:0!important;margin:0!important;border:0!important;background:none!important;border-radius:0!important;box-shadow:none!important;min-height:0!important}.p-faq summary .qt{flex:1}
.p-faq summary .qn{flex:none;font-family:'Anton',sans-serif;font-weight:400;font-size:22px;color:transparent;-webkit-text-stroke:1.5px var(--ink);min-width:34px}
.p-faq details[open] .qn{color:var(--rose);-webkit-text-stroke:0}
.p-faq summary::after{width:34px;height:34px}
.p-faq p{padding:0 0 4px 50px;font-size:16px;line-height:1.55}
@media (max-width:980px){.p-fq{grid-template-columns:minmax(0,1fr)}.p-fq .fql{position:static}}
@media (max-width:560px){.p-pbx{padding:24px 16px;border-radius:26px}.p-res{padding:16px;gap:12px}.p-res .ok{width:38px;height:38px}.p-faq p{padding-left:0}.p-faq summary{gap:10px}}
@media (prefers-reduced-motion:reduce){.p-pbx::before,.p-pbx::after{animation:none}}
/*/PY*/
/*PC*/
.p-cost{margin-top:26px;padding:0;border:0;background:none;box-shadow:none;border-radius:0}
.p-cost h3{font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;font-size:clamp(26px,2.6vw,36px);line-height:1.05;margin:0 0 18px;color:var(--ink)}
.p-cost>div{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr)!important;align-items:center;gap:14px}
.p-cost p{position:relative;margin:0;padding:26px 26px 24px;border-radius:26px;color:#1C1C1E;font-size:15.5px;line-height:1.5;border:2px solid #1C1C1E;box-shadow:6px 6px 0 light-dark(#1C1C1E,rgba(255,255,255,.85));height:100%;box-sizing:border-box}
.p-cost p.c0{background:var(--mint);transform:rotate(-.8deg)}
.p-cost p.c1{background:var(--rose);transform:rotate(.8deg)}
.p-cost p i{display:grid;place-items:center;width:52px;height:52px;border-radius:16px;background:#fff;border:2px solid #1C1C1E;font-style:normal;font-size:26px;margin-bottom:12px}
.p-cost p b{display:block;font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;font-size:24px;line-height:1.05;margin-bottom:6px;color:#1C1C1E}
.p-cost .pl{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;background:var(--sun);color:#1C1C1E;border:2px solid #1C1C1E;font-family:"DM Sans",sans-serif!important;font-weight:800!important;font-size:28px!important;line-height:1!important;box-shadow:3px 3px 0 #1C1C1E}
@media (max-width:760px){.p-cost>div{grid-template-columns:minmax(0,1fr)!important}.p-cost .pl{justify-self:center;margin:-4px 0}}
/*/PC*/
@media (max-width:980px){.p-pb,.p-pf{grid-template-columns:minmax(0,1fr)}.p-steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.p-rs,.p-cost>div{grid-template-columns:minmax(0,1fr)}.p-steps{grid-template-columns:minmax(0,1fr)}}
@media (max-width:980px){.p-tiers{grid-template-columns:minmax(0,1fr)}.p-t .who{min-height:0}.p-inc{grid-template-columns:repeat(2,minmax(0,1fr))}.p-hero .wrap{grid-template-columns:minmax(0,1fr)!important}.p-cta .wrap{grid-template-columns:minmax(0,1fr)}}
@media (max-width:620px){.p-row{grid-template-columns:minmax(0,1fr);gap:4px}.p-inc{grid-template-columns:minmax(0,1fr)}.p-tiers{gap:26px}}
'''
def page(L,TIERS,kind):
  lang=L['lang'];nav_items=[('#packages','Packages' if lang=='en' else 'Csomagok'),('#how','How it works' if lang=='en' else 'Folyamat'),('#faq','FAQ' if lang=='en' else 'GYIK'),('#contact','Contact' if lang=='en' else 'Kapcsolat')]
  nav=''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h,t in nav_items)+f'<li class="mbz"><a href="{L["svc"]}">{"All services" if lang=="en" else "Összes szolgáltatás"} ↗</a></li>'
  QA,QALI=qa(lang,0 if kind=='smm' else 1); nav+=QALI
  h1=f'<span>{e(L["h1"][0])}</span><span class="t">{e(L["h1"][1])}</span><span class="o">{e(L["h1"][2])}</span>'
  sum_=''.join(f'<a href="#t-{k}"><b>{e(L["tiers"][k][0])}</b><span>{ft(p,lang)}</span></a>' for k,p,*_ in TIERS)
  cards=''
  for k,p,mn,av,mx in TIERS:
    t=L['tiers'][k];pop=k=='growth'
    su=f'<p class="su">+ {e(L["setup"])}: {ft(t[3],lang)}</p>' if len(t)>3 else ''
    cards+=f'''<article class="p-t rv{' pop' if pop else ''}" id="t-{k}">{f'<span class="bdg">{e(L["pop"])}</span>' if pop else ''}<h3>{e(t[0])}</h3><p class="who">{e(t[1])}</p><div class="pr">{ft(p,lang)}</div><span class="per">{e(L["per"])}</span>{su}<ul>{''.join(f'<li>{e(x)}</li>' for x in t[2])}</ul><a class="pill" href="https://calendly.com/contentpoet/meeting" target="_blank" rel="noopener">{e(L["choose"])} →</a></article>'''
  rows=''
  for k,p,mn,av,mx in TIERS:
    sp=mx-mn;lo=mn-sp*.3;hi=mx+sp*.3;pc=lambda v:f'{(v-lo)/(hi-lo)*100:.2f}%'
    rng=f"{'Market' if lang=='en' else 'Piac'}: {ft(mn,lang)} – {ft(mx,lang)}"
    rows+=f'''<div class="p-row"><div class="lb"><b>{e(L["mk_lbl"][k])}</b><span>{e(L["tiers"][k][0])} · {e(rng)}</span></div><div class="p-tr" role="img" aria-label="{e(L['mk_lbl'][k])}: {e(rng)}, {e(L['avg'])} {ft(av,lang)}, {e(L['me'])} {ft(p,lang)}"><div class="ax"></div><div class="bd" style="left:{pc(mn)};width:{(mx-mn)/(hi-lo)*100:.2f}%"></div><div class="av" style="left:{pc(av)}"><em>{e(L['avg'])}: {ft(av,lang)}</em></div><div class="me" style="left:{pc(p)}"><em>{ft(p,lang)}</em></div></div></div>'''
  leg=f'<div class="leg"><span><i></i>{"typical market range" if lang=="en" else "jellemző piaci sáv"}</span><span><i class="a"></i>{e(L["avg"])}</span><span><i class="m"></i>{e(L["me"])}</span></div>'
  above=f'<p class="p-above rv">{e(L["above"])}</p>' if 'above' in L else ''
  ex=''.join(f'<div class="rv tag t{k%4}"><i class="hole" aria-hidden="true"></i><b>{e(a)}</b><span>{e(c)}</span><strong>{e(b)}</strong></div>' for k,(a,b,c) in enumerate(L['extras']))
  inc=''.join(f'<div class="rv"><span class="stamp" aria-hidden="true">✓</span><i aria-hidden="true">{a}</i><b>{e(b)}</b><span>{e(c)}</span></div>' for a,b,c in L['inc'])
  faq=''.join(f'<details class="rv"><summary><span class="qn" aria-hidden="true">{k+1:02d}</span><span class="qt">{e(q)}</span></summary><p>{e(a)}</p></details>' for k,(q,a) in enumerate(L['faq_more']+L['faq']))
  src=''.join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{e(n)}</a></li>' for n,u in SRC if (kind=='smm' and ('ocial' in n or 'Kontentino' in n or 'YO' in n)) or (kind=='ppc' and ('Hirdet' in n or 'Ads' in n or 'Google' in n)))
  mq=''.join(f'<span>{e(w)}</span><i>✦</i>' for w in (['Facebook','Instagram','TikTok','LinkedIn','Content','Reels','Community','Reports'] if kind=='smm' else ['Google Ads','Meta Ads','Search','Remarketing','Tracking','GA4','Testing','Reports']))
  url='https://contentpoet.hu/'+L['file']
  ld={"@context":"https://schema.org","@type":"Service","name":L['eye'],"serviceType":L['eye'],"url":url,"areaServed":"HU","provider":{"@type":"Person","name":"Réka Tóth","url":"https://contentpoet.hu/"},
      "offers":[{"@type":"Offer","name":L['tiers'][k][0],"price":p,"priceCurrency":"HUF","priceSpecification":{"@type":"UnitPriceSpecification","price":p,"priceCurrency":"HUF","unitText":"MONTH"}} for k,p,*_ in TIERS]}
  T=json.dumps(dict(open='Open menu' if lang=='en' else 'Menü megnyitása',close='Close menu' if lang=='en' else 'Menü bezárása'))
  return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(L['title'])}</title>
<meta name="description" content="{e(L['desc'])}">
<meta name="author" content="Réka Tóth"><meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="{lang}" href="{url}">{'' if lang=='en' else '<link rel="alternate" hreflang="en" href="https://contentpoet.hu/'+L['other']+'">'}
<meta name="theme-color" content="#1C1C1E">
<meta property="og:type" content="website"><meta property="og:site_name" content="Content Poet"><meta property="og:title" content="{e(L['title'])}"><meta property="og:description" content="{e(L['desc'])}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://contentpoet.hu/og-image.jpg"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=swap" rel="stylesheet">
{svc.st}
{svc.CSS}
{CSS}
</style>
<style>{QA_CSS}</style>
</head>
<body>
<div class="prog" aria-hidden="true"><i id="prog"></i></div>
<nav class="glass" id="nav" aria-label="Main">
  <a class="logo" href="index.html" aria-label="Content Poet">content<b>poet</b></a>
  <ul id="navl">{nav}</ul>
  <div class="nav-r">
    <a class="pill back" href="{L['svc']}">{'← All services' if lang=='en' else '← Összes szolgáltatás'}</a>
    {'<!-- HU switch hidden for now -->' if lang=='en' else '<a class="lsw" href="'+L['other']+'" hreflang="en">EN</a>'}
    {QA}
    <a class="pill rose" href="#contact">{'Get in touch' if lang=='en' else 'Írj nekem'}</a>
    <button class="burger" id="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="navl"><i></i><i></i></button>
  </div>
</nav>
<header class="s-hero p-hero band" id="top">
  <div class="blobs" aria-hidden="true"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div></div>
  <div class="wrap">
    <div>
      <div class="s-eye"><i aria-hidden="true"></i>{e(L['eye'])}</div>
      <h1>{h1}</h1>
      <p class="s-tag">{e(L['tag'])}</p>
      <p class="s-sub">{e(L['sub'])}</p>
      <div class="ctas"><a class="pill rose" href="https://calendly.com/contentpoet/meeting" target="_blank" rel="noopener">{e(L['cta1'])} →</a><a class="pill ghost" href="#packages">{e(L['cta2'])}</a></div>
    </div>
    <aside class="p-sum glass" aria-label="{e(L['pk_h'].replace('<b>','').replace('</b>',''))}">
      <p class="ah">{'Monthly, no VAT' if lang=='en' else 'Havidíj, ÁFA nélkül'}</p>
      {sum_}
      <div class="avg"><i aria-hidden="true">⚖️</i>{'Priced at the Hungarian market average (Dec 2026)' if lang=='en' else 'A hazai piaci átlaghoz igazítva (2026. december)'}</div>
    </aside>
  </div>
</header>
<div class="s-mq" aria-hidden="true"><div>{mq}{mq}{mq}</div></div>
<section class="band" id="problems">
  <div class="wrap">
    <div class="p-pbx rv">
    <div class="sec-h"><h2>{L['pb_h']}</h2></div>
    <div class="p-pb">{''.join(f'<div><span class="x" aria-hidden="true">✕</span><i aria-hidden="true">{a}</i><b>{e(b)}</b><span>{e(c)}</span></div>' for a,b,c in L['pb'])}</div>
    <p class="p-res"><span class="ok" aria-hidden="true">✓</span><span>{e(L['pb_res'])}</span></p>
    </div>
  </div>
</section>
<section class="band" id="packages" style="padding-top:0">
  <div class="wrap">
    <div class="sec-h rv"><h2>{L['pk_h']}</h2><p>{e(L['pk_p'])}</p></div>
    <div class="p-tiers">{cards}</div>
    {above}
    <div class="sec-h rv" style="margin-top:clamp(56px,7vw,96px)"><h2>{L['inc_h']}</h2></div>
    <div class="p-inc">{inc}</div>
  </div>
</section>
<section class="band" id="how" style="padding-top:0">
  <div class="wrap">
    <div class="sec-h rv"><h2>{L['pr_h']}</h2></div>
    <ol class="p-steps">{''.join(f'<li class="rv"><span>{i+1:02d}</span><b>{e(a)}</b><p>{e(b)}</p></li>' for i,(a,b) in enumerate(L['steps']))}</ol>
    <div class="sec-h rv" style="margin-top:clamp(56px,7vw,96px)"><h2>{L['rs_h']}</h2></div>
    <div class="p-rs"><span class="hs" aria-hidden="true">🤝</span><div class="rv you"><h3>{e(L['rs_you'])}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in L['rs_y'])}</ul></div><div class="rv me"><h3>{e(L['rs_me'])}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in L['rs_m'])}</ul></div></div>
    {f"""<div class="p-cost rv"><h3>{e(L['cost_h'])}</h3><div>{'<span class="pl" aria-hidden="true">+</span>'.join(f'<p class="c{k}"><i aria-hidden="true">{["💳","🧾"][k%2]}</i><b>{e(a)}</b>{e(b)}</p>' for k,(a,b) in enumerate(L['cost']))}</div></div>""" if 'cost' in L else ''}
  </div>
</section>
<section class="band" id="proof" style="padding-top:0">
  <div class="wrap">
    <div class="sec-h rv"><h2>{L['pf_h']}</h2></div>
    <div class="p-pf">{''.join((f'<div class="rv"><b>{e(x[0])}</b><span>{e(x[1])}</span></div>' if len(x)==2 else f'<div class="rv ic"><i aria-hidden="true">{x[0]}</i><strong>{e(x[1])}</strong><span>{e(x[2])}</span></div>') for x in L['pf'])}</div>
    {f'<blockquote class="p-q rv" lang="en"><span class="qm" aria-hidden="true">“</span><p>{e(L["kud"])}</p><cite>{e(L["kud_who"])}</cite></blockquote>' if L.get('kud') else ''}
    <p class="p-note rv">{e(L['pf_note'])}</p>
  </div>
</section>
<section class="band" id="extras" style="padding-top:0">
  <div class="wrap">
    <div class="sec-h rv"><h2>{L['ex_h']}</h2></div>
    <div class="p-ex">{ex}</div>
  </div>
</section>
<section class="band" id="faq" style="padding-top:0;padding-bottom:clamp(80px,9vw,136px)">
  <div class="wrap">
    <div class="p-fq">
      <div class="fql rv"><div class="sec-h"><h2>{L['faq_h']}</h2></div><div class="fqc"><span class="em" aria-hidden="true">💬</span><b>{'Still have a question?' if lang=='en' else 'Maradt kérdésed?'}</b><p>{'Ask me directly, and I will answer in plain words.' if lang=='en' else 'Kérdezz bátran, érthetően válaszolok.'}</p><a class="pill" href="#contact">{'Ask me' if lang=='en' else 'Kérdezz bátran'} →</a></div></div>
      <div class="p-faq">{faq}</div>
    </div>
  </div>
</section>
<section class="band p-cta" id="contact">
  <div class="blobs" aria-hidden="true"><div class="blob b4" style="opacity:.5"></div></div>
  <div class="wrap">
    <div><h2>{L['ct_h']}</h2><p>{e(L['ct_p'])}</p><a class="sib" href="{L['sib']}">{e(L['sib_lbl'])}</a></div>
    <div class="bt"><a class="pill" href="https://calendly.com/contentpoet/meeting" target="_blank" rel="noopener">{e(L['ct1'])} →</a><a class="pill gh" href="{L['svc']}#contact">{e(L['ct2'])}</a></div>
  </div>
</section>
<footer class="band" style="padding-block:28px">
  <div class="wrap s-foot"><span>© 2026 {'Réka Tóth' if lang=='en' else 'Tóth Réka'} · Content Poet · contentpoet.hu</span><a href="{L['svc']}">{'All services' if lang=='en' else 'Összes szolgáltatás'}</a></div>
</footer>
<script>
(()=>{{const T={T};const $=id=>document.getElementById(id);const prog=$('prog'),nav=$('nav'),ul=$('navl'),bg=$('burger');let tk=false;
const onS=()=>{{const m=document.documentElement.scrollHeight-innerHeight;prog.style.transform=`scaleX(${{m>0?scrollY/m:0}})`;nav.classList.toggle('small',scrollY>40);tk=false}};
addEventListener('scroll',()=>{{if(!tk){{tk=true;requestAnimationFrame(onS)}}}},{{passive:true}});onS();
const close=()=>{{ul.classList.remove('open');bg.setAttribute('aria-expanded','false');bg.setAttribute('aria-label',T.open)}};
bg.addEventListener('click',()=>{{const o=ul.classList.toggle('open');bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?T.close:T.open)}});
ul.addEventListener('click',ev=>{{if(ev.target.closest('a'))close()}});addEventListener('keydown',ev=>{{if(ev.key==='Escape')close()}});
document.addEventListener('pointermove',ev=>{{const g=ev.target.closest&&ev.target.closest('.glass');if(!g)return;const r=g.getBoundingClientRect();g.style.setProperty('--mx',(ev.clientX-r.left)+'px');g.style.setProperty('--my',(ev.clientY-r.top)+'px')}});
}})();
</script>
<script>{CURSOR_JS}</script>
</body>
</html>'''
for kind,D,TI in [('smm',SMM,SMM_TIERS),('ppc',PPC,PPC_TIERS)]:
  for lang in ('en','hu'):
    L=D[lang];open('/mnt/project-files/contentpoet/'+L['file'],'w').write(page(L,TI,kind))
print('pages ok')

# HU business pages: home links go to the HU main page
for _f in ['szolgaltatasok.html','kozossegi-media.html','hirdeteskezeles.html']:
  _p='/mnt/project-files/contentpoet/'+_f; _t=open(_p).read().replace('href="index.html"','href="hu.html"'); open(_p,'w').write(_t)
