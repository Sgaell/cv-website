import json
CURSOR_JS=open('cursor_live.js').read()
from qa_css import QA_CSS,qa
import html, json, sys
sys.path.insert(0, '.')
from svc_copy import EN, HU

base = open('template.html').read()
st = base[base.find('<style'):base.find('</style>')]  # base design system (without closing tag)
head0 = base[:base.find('<style')]

CSS = r'''
/* ===== services page ===== */
.s-hero{position:relative;background:#1C1C1E;color:#fff;overflow:hidden;padding-top:calc(env(safe-area-inset-top,0px) + 132px);padding-bottom:clamp(64px,8vw,110px)}
.s-hero .wrap{position:relative;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.85fr);gap:clamp(28px,5vw,72px);align-items:center}
.s-eye{display:inline-flex;align-items:center;gap:10px;padding:8px 16px 8px 10px;border-radius:99px;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.07);font-size:14px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin-bottom:22px}
.s-eye i{width:22px;height:22px;border-radius:50%;background:conic-gradient(var(--teal),var(--lilac),var(--rose),var(--teal));animation:spin 8s linear infinite}
@keyframes spin{to{transform:rotate(1turn)}}
.s-hero h1{font-size:clamp(50px,7.4vw,112px);line-height:.95}
.s-hero h1 span{display:block}
.s-hero h1 .t{color:var(--teal)}
.s-hero h1 .o{color:transparent;-webkit-text-stroke:2px #fff}
.s-tag{font-size:clamp(20px,2vw,26px);font-weight:500;color:var(--rose);margin:14px 0 18px}
.s-sub{max-width:58ch;font-size:clamp(16px,1.35vw,18.5px);color:#D6D6DA;margin:0 0 28px}
.s-avail{display:flex;align-items:center;gap:10px;margin-top:22px;font-size:14px;color:#B9B9BE}
.s-avail::before{content:"";flex:none;width:9px;height:9px;border-radius:50%;background:#5BD38A;box-shadow:0 0 0 4px rgba(91,211,138,.22)}
.s-auto{padding:22px;border-radius:30px;background:linear-gradient(160deg,rgba(255,255,255,.14),rgba(255,255,255,.04))!important}
.s-auto .ah{font-family:'DM Sans',sans-serif;text-transform:none;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#B9B9BE;margin:2px 4px 14px}
.s-auto ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.s-auto li{display:flex;align-items:center;gap:12px;padding:11px 14px;border-radius:16px;background:rgba(28,28,30,.55);border:1px solid rgba(255,255,255,.1);font-weight:500;animation:tick .6s cubic-bezier(.22,1,.36,1) both}
.s-auto li b{flex:none;width:26px;height:26px;border-radius:9px;display:grid;place-items:center;background:var(--teal);color:#0E2A27;font-size:14px}
.s-auto li:nth-child(2) b{background:var(--rose);color:#1C1C1E}.s-auto li:nth-child(3) b{background:var(--lilac);color:#1C1C1E}.s-auto li:nth-child(4) b{background:var(--sun);color:#1C1C1E}.s-auto li:nth-child(5) b{background:var(--peach);color:#1C1C1E}.s-auto li:nth-child(6) b{background:var(--mint);color:#1C1C1E}
.s-auto li:nth-child(1){animation-delay:.15s}.s-auto li:nth-child(2){animation-delay:.3s}.s-auto li:nth-child(3){animation-delay:.45s}.s-auto li:nth-child(4){animation-delay:.6s}.s-auto li:nth-child(5){animation-delay:.75s}.s-auto li:nth-child(6){animation-delay:.9s}
@keyframes tick{from{opacity:0;transform:translateX(14px)}}
.s-auto .s-k{display:flex;align-items:center;gap:14px;margin-top:14px;padding:14px 16px;border-radius:18px;background:var(--mint);color:#1C1C1E}
.s-auto .s-k b{flex:none;white-space:nowrap;font-family:'Anton',sans-serif;font-weight:400;font-size:40px;line-height:1}
.s-auto .s-k span{font-size:14.5px;font-weight:500;line-height:1.35}

/* approach */
#problems{padding-top:clamp(104px,11vw,160px)!important}#approach{padding-top:0!important}.s-pbc{display:flex;flex-direction:column;justify-content:center;gap:8px;padding:22px;border-radius:24px;background:var(--rose);color:#1C1C1E;text-decoration:none;transition:transform .3s cubic-bezier(.22,1,.36,1)}.s-pbc:hover{transform:translateY(-4px)}.s-pbc b{font-size:18px}.s-pb .s-pbc span{font-weight:700;color:#1C1C1E}.s-pb i{font-style:normal;font-size:26px;margin-bottom:4px}.s-pb b{font-size:17px}.s-pb span{color:var(--soft);font-size:15px;line-height:1.45}.s-kud{margin-top:clamp(40px,5vw,64px)}
.s-pbx{position:relative;overflow:hidden;padding:clamp(28px,4.5vw,64px);border-radius:clamp(26px,3vw,40px);background:#1C1C1E;color:#F4F4F4;border:1px solid rgba(255,255,255,.1);isolation:isolate}
.s-pbx::before,.s-pbx::after{content:"";position:absolute;z-index:-1;border-radius:50%;filter:blur(10px);pointer-events:none;animation:pbg 14s ease-in-out infinite alternate}
.s-pbx::before{width:520px;height:520px;left:-160px;top:-220px;background:radial-gradient(circle,rgba(213,138,148,.45),transparent 65%)}
.s-pbx::after{width:560px;height:560px;right:-200px;bottom:-260px;background:radial-gradient(circle,rgba(43,181,168,.38),transparent 65%);animation-delay:-7s}
@keyframes pbg{to{transform:translate(60px,40px) scale(1.1)}}
.s-pbx .sec-h h2{color:#F4F4F4}.s-pbx .sec-h h2 b{color:var(--rose)}.s-pbx .sec-h p{color:#B9B9BE}
.pbhint{display:inline-flex;align-items:center;gap:10px;margin:-6px 0 22px;padding:8px 14px;border-radius:99px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);font-size:14px;font-weight:600;color:#F4F4F4}
.pbhint i{width:9px;height:9px;border-radius:50%;background:var(--mint);box-shadow:0 0 0 0 rgba(158,217,195,.6);animation:pbp 2s infinite}
@keyframes pbp{70%{box-shadow:0 0 0 10px rgba(158,217,195,0)}100%{box-shadow:0 0 0 0 rgba(158,217,195,0)}}
.s-pb{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.s-pb .pbi{all:unset;box-sizing:border-box;position:relative;cursor:pointer;display:flex;flex-direction:column;gap:6px;padding:22px 22px 24px;border-radius:24px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);backdrop-filter:blur(12px) saturate(1.4);-webkit-backdrop-filter:blur(12px) saturate(1.4);box-shadow:inset 0 1px 0 rgba(255,255,255,.12);transition:transform .3s cubic-bezier(.22,1,.36,1),background .25s,border-color .25s}
.s-pb .pbi:hover{transform:translateY(-4px) rotate(-.4deg);background:rgba(255,255,255,.1)}
.s-pb .pbi:focus-visible{outline:3px solid var(--mint);outline-offset:3px}
.s-pb .pbi i{font-style:normal;width:50px;height:50px;border-radius:15px;display:grid;place-items:center;font-size:25px;background:var(--c);margin-bottom:8px;box-shadow:0 8px 20px rgba(0,0,0,.25);transition:transform .35s cubic-bezier(.34,1.56,.64,1)}
.s-pb .pbi:hover i{transform:rotate(-8deg) scale(1.08)}
.s-pb .pbi b{font-size:17px;color:#F4F4F4}
.s-pb .pbi span{color:#B9B9BE;font-size:15px;line-height:1.45}
.s-pb .ck{position:absolute;top:16px;right:16px;width:26px;height:26px;border-radius:50%;border:2px solid rgba(255,255,255,.3);display:grid;place-items:center;transition:all .25s}
.s-pb .ck::after{content:"";width:10px;height:6px;border-left:2.5px solid #1C1C1E;border-bottom:2.5px solid #1C1C1E;transform:rotate(-45deg) translate(1px,-1px) scale(0);transition:transform .25s cubic-bezier(.34,1.56,.64,1)}
.s-pb .pbi[aria-pressed=true]{background:rgba(213,138,148,.16);border-color:var(--rose)}
.s-pb .pbi[aria-pressed=true] .ck{background:var(--rose);border-color:var(--rose)}
.s-pb .pbi[aria-pressed=true] .ck::after{transform:rotate(-45deg) translate(1px,-1px) scale(1)}
.s-pbc{position:relative;display:flex;flex-direction:column;justify-content:center;gap:8px;padding:24px;border-radius:24px;background:linear-gradient(135deg,var(--rose),var(--peach));color:#1C1C1E;text-decoration:none;box-shadow:0 16px 36px rgba(213,138,148,.35);transition:transform .3s cubic-bezier(.22,1,.36,1)}
.s-pbc:hover{transform:translateY(-4px) rotate(.6deg)}
.s-pbc small{align-self:flex-start;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;background:#1C1C1E;color:#fff;padding:5px 10px;border-radius:99px}
.s-pbc b{font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;font-size:clamp(22px,2vw,28px);line-height:1.05}
.s-pb .s-pbc span{font-weight:700;color:#1C1C1E;font-size:15px}
@media (max-width:980px){.s-pb{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.s-pbx{padding:24px 16px;border-radius:26px}.s-pb{gap:10px}.s-pb .pbi,.s-pbc{padding:16px 14px 18px}.s-pb .pbi i{width:42px;height:42px;font-size:21px;border-radius:13px}.s-pb .pbi b{font-size:15.5px}.s-pb .pbi span{font-size:13.5px}.s-pb .ck{top:12px;right:12px;width:22px;height:22px}}
@media (prefers-reduced-motion:reduce){.s-pbx::before,.s-pbx::after,.pbhint i{animation:none}}

.s-ap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:center}
.s-ap p{font-size:clamp(16.5px,1.4vw,19px);color:var(--soft);margin:0 0 16px;max-width:56ch}
.s-ap p:first-of-type{color:var(--ink);font-weight:500}
.s-net{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:22px;border-radius:30px;background:var(--card);border:1px solid var(--edge);box-shadow:0 20px 50px -30px rgba(0,0,0,.35)}
.s-net .n{display:flex;align-items:center;gap:10px;padding:14px 16px;border-radius:18px;font-weight:700;color:#1C1C1E;font-size:15.5px;line-height:1.25}
.s-net .n i{flex:none;width:10px;height:10px;border-radius:50%;background:#1C1C1E;opacity:.75}
.s-net .lines{grid-column:1/-1;height:46px;position:relative}
.s-net .lines svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.s-net .lines path{fill:none;stroke:var(--ink);stroke-opacity:.35;stroke-width:2;stroke-dasharray:5 6;animation:dash 1.6s linear infinite}
@keyframes dash{to{stroke-dashoffset:-22}}
.s-net .goal{grid-column:1/-1;text-align:center;padding:16px 18px;border-radius:99px;background:#1C1C1E;color:#fff;font-family:'Anton',sans-serif;text-transform:uppercase;font-size:clamp(20px,2vw,26px);letter-spacing:.01em}
:root .s-net .goal{box-shadow:0 0 0 1px light-dark(transparent,rgba(255,255,255,.16))}
.s-net .goal b{color:var(--rose);font-weight:400}


.s-scene{position:relative;margin:0;border-radius:32px;overflow:hidden;aspect-ratio:600/420;box-shadow:0 30px 70px -36px rgba(40,20,80,.55),inset 0 0 0 1px rgba(255,255,255,.4);isolation:isolate}
.s-scene svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.s-scene .cl{animation:drift 18s ease-in-out infinite alternate}.s-scene .c2{animation-duration:24s;animation-direction:alternate-reverse}
@keyframes drift{to{transform:translateX(60px)}}
.s-scene .sunc{animation:glow 6s ease-in-out infinite alternate;transform-origin:440px 176px}
@keyframes glow{to{transform:scale(1.15)}}
.s-scene .mess{fill:none;stroke:#C9505F;stroke-width:3.5;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:mess 12s linear infinite}
@keyframes mess{0%{stroke-dashoffset:1;opacity:.95}33%{stroke-dashoffset:0;opacity:.95}40%{opacity:.95}50%,100%{stroke-dashoffset:0;opacity:0}}
.s-scene .leak circle{fill:#fff;stroke:#C9505F;stroke-width:3;opacity:0;animation:leak 12s infinite}
.s-scene .leak circle:nth-child(2){animation-name:leak2}.s-scene .leak circle:nth-child(3){animation-name:leak3}
@keyframes leak{0%,8%{opacity:0;r:2}11%,40%{opacity:1;r:6}48%,100%{opacity:0}}
@keyframes leak2{0%,16%{opacity:0;r:2}19%,40%{opacity:1;r:6}48%,100%{opacity:0}}
@keyframes leak3{0%,24%{opacity:0;r:2}27%,40%{opacity:1;r:6}48%,100%{opacity:0}}
.s-scene .road{fill:none;stroke:#1C1C1E;stroke-width:20;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:road 12s cubic-bezier(.6,0,.3,1) infinite}
.s-scene .mid{fill:none;stroke:#F7CF6B;stroke-width:2.5;stroke-dasharray:.02 .02;opacity:0;animation:mid 12s linear infinite}
@keyframes road{0%,40%{stroke-dashoffset:1}58%,96%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes mid{0%,56%{opacity:0}60%,96%{opacity:1}100%{opacity:0}}
.s-scene .lens{animation:lens 12s infinite}
@keyframes lens{0%,2%{opacity:0}5%,33%{opacity:1}38%,100%{opacity:0}}
.s-scene .puck{animation:puck 12s infinite}
@keyframes puck{0%,58%{opacity:0}61%,95%{opacity:1}100%{opacity:0}}
.s-scene .flag{transform-box:fill-box;animation:flag 12s infinite}
@keyframes flag{0%,52%{opacity:0}58%,96%{opacity:1}100%{opacity:0}}
.s-scene .ph{position:absolute;left:14px;top:14px;display:grid;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.s-scene .ph span{grid-area:1/1;padding:8px 14px;border-radius:99px;color:#1C1C1E}
.s-scene .ph .p1{animation:p1 12s infinite}.s-scene .ph .p2{animation:p2 12s infinite}
@keyframes p1{0%,40%{opacity:1}44%,100%{opacity:0}}
@keyframes p2{0%,42%{opacity:0}46%,96%{opacity:1}100%{opacity:0}}
.lq{background:linear-gradient(135deg,rgba(255,255,255,.55),rgba(255,255,255,.18));backdrop-filter:blur(14px) saturate(180%);-webkit-backdrop-filter:blur(14px) saturate(180%);border:1px solid rgba(255,255,255,.7);box-shadow:inset 0 1px 1px rgba(255,255,255,.9),inset 0 -6px 12px -6px rgba(255,255,255,.5),0 8px 24px -8px rgba(40,20,80,.35)}
.s-scene .lb{--y:-135%;position:absolute;transform:translate(-50%,var(--y)) scale(.6);padding:7px 13px;border-radius:99px;font-size:13.5px;font-weight:700;color:#1C1C1E;white-space:nowrap;opacity:0}
.s-scene .lb::after{content:"";position:absolute;left:50%;bottom:-5px;width:9px;height:9px;margin-left:-4.5px;background:inherit;transform:rotate(45deg);border-right:1px solid rgba(255,255,255,.7);border-bottom:1px solid rgba(255,255,255,.7)}
.s-scene .lb.dn{--y:45%}.s-scene .lb.dn::after{bottom:auto;top:-5px;transform:rotate(225deg)}
.s-scene .lb0{animation:lb0 12s infinite}.s-scene .lb1{animation:lb1 12s infinite}.s-scene .lb2{animation:lb2 12s infinite}.s-scene .lb3{animation:lb3 12s infinite}
@keyframes lb0{0%,64.5%{opacity:0;transform:translate(-50%,calc(var(--y) + 25%)) scale(.6)}67%,95%{opacity:1;transform:translate(-50%,var(--y)) scale(1)}100%{opacity:0}}
@keyframes lb1{0%,72%{opacity:0;transform:translate(-50%,calc(var(--y) + 25%)) scale(.6)}74.5%,95%{opacity:1;transform:translate(-50%,var(--y)) scale(1)}100%{opacity:0}}
@keyframes lb2{0%,79.5%{opacity:0;transform:translate(-50%,calc(var(--y) + 25%)) scale(.6)}82%,95%{opacity:1;transform:translate(-50%,var(--y)) scale(1)}100%{opacity:0}}
@keyframes lb3{0%,85.5%{opacity:0;transform:translate(-50%,calc(var(--y) + 25%)) scale(.6)}88%,95%{opacity:1;transform:translate(-50%,var(--y)) scale(1)}100%{opacity:0}}
.s-scene .goal{position:absolute;right:14px;top:14px;white-space:nowrap;padding:12px 20px;border-radius:99px;background:rgba(28,28,30,.72);backdrop-filter:blur(14px) saturate(160%);-webkit-backdrop-filter:blur(14px) saturate(160%);border:1px solid rgba(255,255,255,.25);color:#fff;font-family:'Anton',sans-serif;text-transform:uppercase;font-size:clamp(15px,1.7vw,22px);animation:goal 12s infinite}
.s-scene .goal b{color:var(--rose);font-weight:400}
@keyframes goal{0%,88%{opacity:0;transform:translateY(-10px) scale(.9)}91%,96%{opacity:1;transform:none}100%{opacity:0}}
@media(max-width:620px){.s-scene{border-radius:24px}.s-scene .lb{font-size:11px;padding:5px 9px}.s-scene .ph{font-size:11px}.s-scene .goal{font-size:13px;padding:8px 12px;top:48px;left:14px;right:auto}}
@media(prefers-reduced-motion:reduce){.s-scene *{animation:none!important}.s-scene .mess,.s-scene .lens,.s-scene .leak{display:none}.s-scene .road{stroke-dashoffset:0}.s-scene .mid,.s-scene .flag,.s-scene .goal{opacity:1}.s-scene .lb{opacity:1;transform:translate(-50%,var(--y))}.s-scene .ph .p1{opacity:0}.s-scene .ph .p2{opacity:1}}


.s-stk{display:flex;flex-direction:column;align-items:center;padding:clamp(8px,2vw,24px) 0}
.s-stk .st4{display:grid;grid-template-columns:1fr 1fr;gap:18px 16px;width:100%;max-width:520px}
.s-stk .sk{display:flex;align-items:center;justify-content:center;gap:10px;padding:14px 16px 12px;border-radius:18px;background:var(--c);color:#1C1C1E;font-family:'Anton',sans-serif;text-transform:uppercase;font-size:clamp(19px,2vw,26px);line-height:1.05;text-align:center;transform:rotate(var(--r));box-shadow:4px 4px 0 light-dark(#1C1C1E,rgba(255,255,255,.85));animation:skwob 3.6s ease-in-out infinite;transition:box-shadow .2s}
.s-stk .sk i{font-style:normal;font-size:.8em;display:inline-block}
.s-stk .sk:hover{animation-play-state:paused;transform:rotate(0) translate(-2px,-2px)!important;box-shadow:6px 6px 0 light-dark(#1C1C1E,rgba(255,255,255,.85))}
@keyframes skwob{0%,100%{transform:rotate(var(--r))}50%{transform:rotate(calc(var(--r)*.35)) translateY(-3px)}}
.s-stk .arr{width:90px;height:54px;margin:12px 0 4px;overflow:visible}
.s-stk .arr path{fill:none;stroke:var(--ink);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.s-stk .arr path:first-child{stroke-dasharray:6 7;animation:dash 1.4s linear infinite}
.s-stk{padding:clamp(24px,4vw,56px) 0}
.s-stk .st4{gap:24px 16px}
.s-stk .sk{min-height:clamp(80px,8vw,112px);padding:20px 16px 18px}
.s-stk .arr2{display:block;width:100%;max-width:520px;height:auto;margin:10px 0 14px;overflow:visible}
.s-stk .arr2 path{fill:none;stroke:var(--ink);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.s-stk .arr2 .ds{stroke-dasharray:7 8;animation:dash 1.4s linear infinite}
.s-stk .arr2 circle{fill:var(--rose);stroke:var(--ink);stroke-width:3}
.s-stk .g{padding:20px 28px 18px}
.s-stk .gl{flex-direction:column}.s-stk .gl .em{position:absolute;left:-16px;top:-22px;z-index:2;font-size:34px}
.s-stk .gl{position:relative;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px 12px}
.s-stk .g{display:inline-block;padding:14px 22px 12px;border-radius:18px;background:#1C1C1E;color:#fff;font-family:'Anton',sans-serif;text-transform:uppercase;font-size:clamp(22px,2.4vw,32px);line-height:1;transform:rotate(-1.5deg);box-shadow:5px 5px 0 var(--rose);border:2px solid light-dark(#1C1C1E,rgba(255,255,255,.85));animation:gwob 4.2s ease-in-out infinite}
.s-stk .g b{color:var(--rose);font-weight:400}
@keyframes gwob{0%,100%{transform:rotate(-1.5deg)}50%{transform:rotate(.5deg) translateY(-2px)}}
.s-stk .em{font-size:30px;display:inline-block;animation:cwpaw 2.4s ease-in-out infinite}
.s-stk .tg{position:absolute;right:-6px;top:-18px;font-size:13px;font-weight:700;background:var(--mint);color:#1C1C1E;padding:5px 11px;border-radius:99px;transform:rotate(5deg);white-space:nowrap}
@media(max-width:620px){.s-stk .st4{gap:14px 12px}.s-stk .sk{font-size:17px;padding:12px 10px 10px;gap:7px}.s-stk .tg{position:static;transform:rotate(3deg)}}
@media(prefers-reduced-motion:reduce){.s-stk .sk,.s-stk .g,.s-stk .em,.s-stk .arr path,.s-stk .arr2 path{animation:none!important}}


.s-ct .wrap{grid-template-columns:minmax(0,.92fr) minmax(0,1.08fr)!important;align-items:stretch!important}
.s-cl{display:flex;flex-direction:column;gap:22px}
.s-cl h2{grid-column:auto;max-width:13ch}
.s-cl .lede{margin:0;grid-column:auto;max-width:46ch}
.s-cl .s-side{margin-top:auto}
.s-cl .s-side h3{margin-top:0}
@media(max-width:980px){.s-ct .wrap{grid-template-columns:minmax(0,1fr)!important;gap:18px}.s-cl{display:contents}.s-cl h2{order:1}.s-cl .lede{order:2;margin-bottom:6px}.s-ct .s-form{order:3}.s-cl .s-side{order:4;margin-top:18px}}

/* section transitions */
.s-hero{border-radius:0 0 clamp(28px,4vw,56px) clamp(28px,4vw,56px);padding-bottom:clamp(96px,10vw,140px)!important;z-index:1}
.s-mq{position:relative;z-index:2;margin:-46px -2vw 0;transform:rotate(-1.6deg);background:var(--rose);color:#1C1C1E;overflow:hidden;padding:14px 0;white-space:nowrap;box-shadow:0 18px 40px -18px rgba(28,28,30,.45)}
.s-mq div{display:inline-flex;align-items:center;gap:28px;padding-right:28px;animation:mq 38s linear infinite;font-family:'Anton',sans-serif;font-size:clamp(20px,2.6vw,30px);text-transform:uppercase}
.s-mq i{font-style:normal;opacity:.55;font-size:.7em}
.s-mq::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,var(--rose),transparent 8%,transparent 92%,var(--rose))}
#process{position:relative}
#process::after{content:"";position:absolute;left:0;right:0;bottom:0;height:160px;background:linear-gradient(transparent,light-dark(rgba(249,217,221,.55),rgba(185,164,242,.08)));pointer-events:none}
.s-ct{border-radius:clamp(28px,4vw,56px) clamp(28px,4vw,56px) 0 0;margin-top:-1px;box-shadow:0 -24px 60px -30px rgba(120,80,160,.35)}
.s-ct::before{content:"";position:absolute;left:50%;top:-1px;width:min(420px,60vw);height:5px;transform:translateX(-50%);border-radius:0 0 6px 6px;background:linear-gradient(90deg,var(--teal),var(--rose),var(--lilac))}
footer{position:relative;margin-top:calc(-1 * clamp(28px,4vw,56px));border-radius:clamp(28px,4vw,56px) clamp(28px,4vw,56px) 0 0;padding-top:calc(28px + clamp(10px,1.5vw,20px))!important;z-index:2}
.s-ct{padding-top:clamp(64px,7.5vw,108px)!important;padding-bottom:calc(clamp(64px,7.5vw,108px) + clamp(28px,4vw,56px))!important}@media(max-width:620px){.s-ct{padding-left:22px!important;padding-right:22px!important}}
.sec-h h2{transition:letter-spacing .6s}
@media(prefers-reduced-motion:reduce){.s-mq div{animation:none}}
/* services */
.s-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.s-card{--c:var(--teal);position:relative;display:flex;flex-direction:column;padding:clamp(22px,2.6vw,34px);border-radius:30px;background:var(--card);border:1px solid var(--edge);overflow:hidden;transition:transform .35s cubic-bezier(.22,1,.36,1),box-shadow .35s}
.s-card::before{content:"";position:absolute;right:-70px;top:-70px;width:220px;height:220px;border-radius:50%;background:var(--c);opacity:.22;filter:blur(8px);transition:transform .5s cubic-bezier(.22,1,.36,1)}
.s-card:hover{transform:translateY(-4px);box-shadow:0 26px 60px -34px rgba(0,0,0,.45)}
.s-card:hover::before{transform:scale(1.25)}
.s-card .no{position:relative;font-family:'Anton',sans-serif;font-size:58px;line-height:1;color:transparent;-webkit-text-stroke:1.6px var(--ink);opacity:.5}
.s-card h3{position:relative;font-size:clamp(26px,2.5vw,36px);margin:12px 0 8px;text-wrap:balance}
.s-card .lead{position:relative;margin:0 0 16px;font-weight:500;color:var(--soft);font-size:16.5px}
.s-card ul{position:relative;list-style:none;margin:0 0 20px;padding:0;display:grid;gap:7px}
.s-card li{position:relative;padding-left:24px;font-size:15.5px;line-height:1.45}
.s-card li::before{content:"";position:absolute;left:2px;top:.5em;width:10px;height:10px;border-radius:3px;background:var(--c);transform:rotate(45deg)}
.s-card .proof{position:relative;margin-top:auto;padding:14px 16px;border-radius:18px;background:var(--c);color:#1C1C1E;font-size:14.5px;line-height:1.45}
.s-card .proof b{display:block;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:3px;opacity:.75}
.s-why{display:grid;grid-template-columns:auto minmax(0,1fr);gap:18px 26px;align-items:center;margin-top:18px;padding:clamp(22px,2.6vw,32px);border-radius:30px;background:#1C1C1E;color:#fff;border:1px solid light-dark(transparent,rgba(255,255,255,.14))}
.s-why h3{font-size:clamp(26px,2.6vw,38px);max-width:15ch}
.s-why h3 b{color:var(--rose);font-weight:400}
.s-why p{margin:0;color:#D6D6DA;font-size:clamp(16px,1.35vw,18px);max-width:70ch}

/* process */
.s-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;position:relative;counter-reset:st}
.s-steps::before{content:"";position:absolute;left:6%;right:6%;top:36px;height:3px;border-radius:3px;background:linear-gradient(90deg,var(--teal),var(--rose),var(--lilac),var(--peach));opacity:.85}
.s-steps li{position:relative;counter-increment:st;padding:0 4px}
.s-steps .dot{position:relative;z-index:1;width:72px;height:72px;border-radius:24px;display:grid;place-items:center;font-family:'Anton',sans-serif;font-size:30px;color:#1C1C1E;margin-bottom:18px;box-shadow:0 0 0 7px var(--bg);transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
.s-steps li:hover .dot{transform:rotate(-8deg) scale(1.08)}
.s-steps h3{font-size:clamp(22px,2vw,28px);margin-bottom:8px}
.s-steps p{margin:0;color:var(--soft);font-size:15.5px}
.s-note{margin-top:32px;padding:18px 22px;border-radius:22px;border:1.5px dashed var(--edge);border-color:light-dark(rgba(28,28,30,.22),rgba(255,255,255,.25));font-size:16.5px;color:var(--soft)}
.s-pk{margin-top:22px;display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,2fr);gap:18px;align-items:stretch}
.s-pk .pkh{position:relative;padding:26px;border-radius:28px;background:#1C1C1E;border:1px solid light-dark(transparent,rgba(255,255,255,.14));color:#fff;display:flex;flex-direction:column;justify-content:center;gap:12px;overflow:hidden}
.s-pk .pkh::after{content:"";position:absolute;width:220px;height:220px;right:-80px;bottom:-90px;border-radius:50%;background:radial-gradient(circle,rgba(43,181,168,.5),transparent 70%)}
.s-pk .pke{align-self:flex-start;transform:rotate(-3deg);background:var(--sun);color:#1C1C1E;font-family:'Anton',sans-serif;text-transform:uppercase;font-size:15px;padding:6px 12px;border-radius:10px;box-shadow:3px 3px 0 var(--rose)}
.s-pk h3{font-size:clamp(28px,2.8vw,40px);line-height:1}.s-pk h3 b{font-weight:400;color:var(--rose)}
.s-pk .pks{font-size:14px;color:#C9C9CE}
.s-pk .pkg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.pkc{position:relative;display:flex;flex-direction:column;gap:8px;padding:26px;border-radius:28px;text-decoration:none;color:#1C1C1E;overflow:hidden;transition:transform .35s cubic-bezier(.22,1,.36,1),box-shadow .35s}
.pkc.c0{background:linear-gradient(145deg,#F6C4CB,#D58A94);box-shadow:0 22px 50px -26px rgba(213,138,148,.9)}
.pkc.c1{background:linear-gradient(145deg,#BFEDE6,#2BB5A8);box-shadow:0 22px 50px -26px rgba(43,181,168,.9)}
.pkc:hover{transform:translateY(-6px) rotate(-.8deg)}.pkc.c1:hover{transform:translateY(-6px) rotate(.8deg)}
.pkc::before{content:"";position:absolute;width:180px;height:180px;right:-60px;top:-70px;border-radius:50%;background:rgba(255,255,255,.28)}
.pkc .ic{position:relative;display:grid;place-items:center;width:54px;height:54px;border-radius:17px;background:#fff;font-size:26px;box-shadow:0 8px 18px rgba(28,28,30,.18);transform:rotate(-6deg);transition:transform .4s cubic-bezier(.3,1.6,.5,1)}
.pkc:hover .ic{transform:rotate(6deg) scale(1.08)}
.pkc .nm{font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;font-size:clamp(24px,2.2vw,30px);line-height:1.05;margin-top:6px}
.pkc .ds{font-size:15px;line-height:1.45;color:#2E2E32;flex:1}
.pkc .pr{display:flex;align-items:baseline;flex-wrap:wrap;gap:6px;margin-top:6px}
.pkc .pr strong{font-family:'Anton',sans-serif;font-weight:400;font-size:clamp(30px,3vw,40px);line-height:1}
.pkc .pr small{font-size:14px;font-weight:600;color:#3A3A3E}
.pkc .go{align-self:flex-start;display:inline-flex;align-items:center;gap:10px;margin-top:10px;padding:11px 18px;border-radius:99px;background:#1C1C1E;color:#fff;font-weight:700;font-size:15px}
.pkc .go i{font-style:normal;transition:transform .25s}.pkc:hover .go i{transform:translateX(4px)}
@media (max-width:980px){.s-pk{grid-template-columns:minmax(0,1fr)}}
@media (max-width:620px){.s-pk .pkg{grid-template-columns:minmax(0,1fr)}}
.s-note b{color:var(--ink)}.s-note .pkl{display:inline-flex;margin:12px 8px 0 0;padding:9px 16px;border-radius:99px;background:var(--rose);color:#1C1C1E;font-weight:700;font-size:15px;text-decoration:none;transition:transform .2s}.s-note .pkl:hover{transform:translateY(-2px)}
.s-ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:26px}
.s-way{position:relative;display:flex;flex-direction:column;padding:24px 24px 26px;border-radius:26px;background:var(--wc);color:#1C1C1E;border:2px solid #1C1C1E;box-shadow:6px 6px 0 light-dark(#1C1C1E,rgba(255,255,255,.85));transform:rotate(var(--wr));transition:transform .3s cubic-bezier(.22,1,.36,1),box-shadow .3s}
.s-way.w0{--wc:var(--rose);--wr:-1deg}.s-way.w1{--wc:var(--sun);--wr:.8deg}.s-way.w2{--wc:var(--mint);--wr:-.6deg}
.s-way:hover{transform:rotate(0) translate(-3px,-3px);box-shadow:9px 9px 0 light-dark(#1C1C1E,rgba(255,255,255,.85))}
.s-way .top{display:flex;align-items:center;justify-content:space-between;margin-bottom:6px}
.s-way .no{font-family:'Anton',sans-serif;font-size:56px;line-height:1;color:transparent;-webkit-text-stroke:2px #1C1C1E}
.s-way .viz{height:40px;margin:6px 0 16px}
.s-way .viz svg{width:100%;height:100%;overflow:visible}
.s-way .viz *{fill:none;stroke:#1C1C1E;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.s-way .viz circle{fill:#1C1C1E}
.s-way .viz .tk{stroke-dasharray:2 9;opacity:.55}
.s-way .viz .pg{stroke-dasharray:172;stroke-dashoffset:172;animation:wpg 3.2s ease-in-out infinite}
.s-way .viz .mv{fill:#fff;stroke:#1C1C1E;stroke-width:3;animation:wmv 3.2s ease-in-out infinite}
@keyframes wpg{0%,10%{stroke-dashoffset:172}70%,100%{stroke-dashoffset:0}}
@keyframes wmv{0%,10%{transform:translateX(0)}70%,100%{transform:translateX(172px)}}
.s-way .viz .r1,.s-way .viz .r2,.s-way .viz .r3{fill:none;stroke-width:2;transform-origin:100px 20px;animation:wring 2.7s ease-out infinite}
.s-way .viz .r2{animation-delay:.9s}.s-way .viz .r3{animation-delay:1.8s}
@keyframes wring{from{transform:scale(1);opacity:.9}to{transform:scale(3.4);opacity:0}}
.s-way .viz .lp{stroke-width:3.5;stroke-dasharray:40 260;animation:wlp 2.8s linear infinite}
@keyframes wlp{to{stroke-dashoffset:-300}}
@media (prefers-reduced-motion:reduce){.s-way .viz *{animation:none!important}.s-way .viz .pg{stroke-dashoffset:0}}
.s-way .e{width:52px;height:52px;border-radius:16px;display:grid;place-items:center;font-size:26px;background:#fff;border:2px solid #1C1C1E}
.s-way b{display:block;font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;font-size:26px;line-height:1.05;margin-bottom:8px}
.s-way>span{color:#1C1C1E;font-size:15px;line-height:1.5}
.s-wh{font-size:clamp(28px,3vw,40px);margin-top:clamp(44px,5vw,64px)}

/* contact */
.s-ct{position:relative;overflow:hidden;background:linear-gradient(135deg,#F9D9DD 0%,#EADFF7 50%,#D3F0E8 100%);color:#1C1C1E}
.s-ct .wrap{position:relative;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,.75fr);gap:clamp(24px,4vw,48px);align-items:start}
.s-ct h2{font-size:clamp(38px,5vw,72px);grid-column:1/-1;max-width:20ch}
.s-ct h2 b{color:#B0606C;font-weight:400}
.s-ct .lede{grid-column:1/-1;margin:-6px 0 6px;font-size:18px;max-width:60ch;color:#3A3A3F}
.s-form{padding:clamp(20px,2.6vw,32px);border-radius:30px;background:rgba(255,255,255,.82);border:1px solid rgba(255,255,255,.9);box-shadow:0 30px 70px -40px rgba(60,30,80,.45)}
.s-form .row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.s-form label{display:block;font-size:14px;font-weight:700;margin-bottom:14px}
.s-form label small{font-weight:500;color:#6A6A70;margin-left:4px}
.s-form input,.s-form textarea{display:block;width:100%;margin-top:6px;padding:13px 15px;border-radius:14px;border:1.5px solid #DCD7DE;background:#fff;color:#1C1C1E;font:inherit;font-size:16px;transition:border-color .2s,box-shadow .2s}
.s-form textarea{min-height:104px;resize:vertical}
.s-form input:focus,.s-form textarea:focus{outline:none;border-color:#2BB5A8;box-shadow:0 0 0 4px rgba(43,181,168,.18)}
.s-form input::placeholder,.s-form textarea::placeholder{color:#8E8E93}
.s-form fieldset{border:0;margin:0 0 16px;padding:0}
.s-form legend{font-size:14px;font-weight:700;margin-bottom:8px;padding:0}
.s-chips{display:flex;flex-wrap:wrap;gap:8px}
.s-chips label{margin:0;font-weight:500}
.s-chips input{position:absolute;opacity:0;width:1px;height:1px;margin:0;pointer-events:none}
.s-chips span{display:inline-flex;align-items:center;gap:6px;padding:9px 14px;border-radius:99px;border:1.5px solid #DCD7DE;background:#fff;font-size:14.5px;cursor:pointer;transition:background .2s,border-color .2s,transform .15s;user-select:none}
.s-chips span:hover{border-color:#1C1C1E}
.s-chips input:checked+span{background:#1C1C1E;border-color:#1C1C1E;color:#fff}
.s-chips input:checked+span::before{content:"✓";font-weight:700;color:var(--mint)}
.s-chips input:focus-visible+span{box-shadow:0 0 0 4px rgba(43,181,168,.35)}
.s-form .send{display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin-top:6px}
.s-form button.pill{border:0;cursor:pointer;font:inherit;font-weight:700;background:#1C1C1E;color:#fff;box-shadow:0 14px 34px -12px rgba(28,28,30,.6)}
.s-form button.pill:hover{background:#2E2E32}
.s-form .fn{font-size:13.5px;color:#5A5A60;flex:1 1 220px}
.s-err{display:none;margin:0 0 14px;padding:11px 14px;border-radius:14px;background:#FCE4E6;color:#8A2633;font-size:14.5px;font-weight:500}
.s-err.on{display:block}
.s-form [aria-invalid=true]{border-color:#C9505F}
.s-ok{display:none;text-align:left}
.s-form.done form{display:none}.s-form.done .s-ok{display:block;animation:tick .5s both}
.s-ok .big{font-size:48px;line-height:1}
.s-ok h3{font-size:clamp(30px,3vw,42px);margin:10px 0 6px}
.s-ok p{margin:0 0 16px;color:#3A3A3F}
.s-ok .alt{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.s-ok .alt button{border:1.5px solid #1C1C1E;background:#fff;color:#1C1C1E;border-radius:99px;padding:10px 18px;font:inherit;font-weight:700;font-size:14.5px;cursor:pointer}
.s-ok .alt button.lnk{border:0;background:none;text-decoration:underline;padding:10px 4px}
.s-ok .cp{display:none;margin-top:12px;font-size:14.5px}
.s-ok .cp.on{display:block}
.s-ok textarea{width:100%;min-height:150px;margin-top:10px;padding:12px;border-radius:14px;border:1.5px solid #DCD7DE;font:inherit;font-size:14px;background:#fff;color:#1C1C1E}
.s-side h3{font-size:clamp(24px,2.2vw,30px);margin:6px 0 14px}
.s-side .help.glass{background:rgba(255,255,255,.4)}
.s-foot{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;color:#B9B9BE;font-size:14px}
.s-foot a{font-weight:700;color:#fff}
footer{background:#1C1C1E}
@media(max-width:700px){footer{padding-bottom:calc(env(safe-area-inset-bottom,0px) + 28px)!important}}
.nav-r .back{color:#fff;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.06);padding:10px 18px;font-size:14.5px}
.nav-r .back:hover{background:rgba(255,255,255,.14)}
nav ul a.act{background:rgba(255,255,255,.14);opacity:1}
@media(max-width:1180px){nav ul .mb{display:block}}
nav ul .mb{display:none}
@media(max-width:980px){
 .s-hero .wrap,.s-ap,.s-ct .wrap{grid-template-columns:minmax(0,1fr)}
 .s-grid{grid-template-columns:minmax(0,1fr)}
 .s-steps{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:34px}
 .s-steps::before{display:none}
 .s-ways{grid-template-columns:minmax(0,1fr)}
 .s-why{grid-template-columns:minmax(0,1fr)}
 .s-why h3{max-width:none}
}
@media(max-width:620px){
 .s-steps{grid-template-columns:minmax(0,1fr);row-gap:0}
 .s-steps li{display:grid;grid-template-columns:60px minmax(0,1fr);gap:0 16px;padding-bottom:26px}
 .s-steps li:not(:last-child)::after{content:"";position:absolute;left:29px;top:64px;bottom:4px;width:3px;border-radius:3px;background:linear-gradient(var(--c1),var(--c2));opacity:.7}
 .s-steps .dot{width:60px;height:60px;border-radius:20px;font-size:26px;margin:0;grid-row:1/3;box-shadow:none}
 .s-steps h3{align-self:end;margin-top:4px}
 .s-form .row{grid-template-columns:minmax(0,1fr)}
 .nav-r .back{display:none}
 .s-net{grid-template-columns:minmax(0,1fr) minmax(0,1fr);padding:16px}
 .s-net .n{font-size:14px;padding:12px}
}
@media(max-width:700px){.nav-r .pill.rose{display:none}}
html[lang=hu] h1,html[lang=hu] h2,html[lang=hu] h3{line-height:1.12}
html[lang=hu] .s-hero h1{font-size:clamp(40px,6.2vw,92px);line-height:1.04}
html[lang=hu] .s-hero h1 .o{white-space:nowrap}
html[lang=hu] .s-card h3,html[lang=hu] .s-steps h3{line-height:1.08}
@media(prefers-reduced-motion:reduce){.s-eye i,.s-net .lines path,.s-auto li{animation:none}}
'''

COLS = {'teal':'var(--teal)','rose':'var(--rose)','lilac':'var(--lilac)','peach':'var(--peach)'}
SC = ['var(--teal)','var(--rose)','var(--lilac)','var(--peach)']

PBC=['var(--rose)','var(--sun)','var(--mint)','var(--lilac)']
def page(L):
    e = html.escape
    nav = ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h,t in L['nav'])
    nav += f'<li class="mb"><a href="index.html">{e(L["back"])}</a></li>'
    QA,QALI=qa(L['lang']); nav += QALI
    auto = ''.join(f'<li><b>✓</b>{e(a)}</li>' for a in L['auto'])
    ncols = ['var(--teal)','var(--rose)','var(--lilac)','var(--peach)']
    nodes = ''.join(f'<div class="n" style="background:{ncols[i]}"><i></i>{e(n)}</div>' for i,n in enumerate(L['nodes'][:2]))
    nodes2 = ''.join(f'<div class="n" style="background:{ncols[i+2]}"><i></i>{e(n)}</div>' for i,n in enumerate(L['nodes'][2:]))
    labels = ''.join(f'<span class="lb lb{i}{" dn" if i==1 else ""}" data-t="{t}">{e(n)}</span>' for i,(n,t) in enumerate(zip(L['nodes'],[.16,.42,.62,.99])))
    em=['📣','🧠','🎨','⚙️'];cs=['var(--rose)','#F7D070','var(--lilac)','var(--teal)'];rt=[-4,3,2,-3]
    stickers=''.join(f'<span class="sk" style="--c:{cs[i]};--r:{rt[i]}deg;animation-delay:{i*.35}s"><i aria-hidden="true">{em[i]}</i>{e(n)}</span>' for i,n in enumerate(L['nodes']))
    mq=''.join(f'<span>{e(x)}</span><i>✦</i>' for x in L['mq'])
    g = L['goal'].split(': ')
    goal = f'{e(g[0])}: <b>{e(g[1])}</b>' if len(g)==2 else e(L['goal'])
    cards = ''
    for i,(c,t,lead,items,proof) in enumerate(L['services']):
        lis = ''.join(f'<li>{e(x)}</li>' for x in items)
        cards += f'<article class="s-card rv" style="--c:{COLS[c]}"><div class="no">0{i+1}</div><h3>{e(t)}</h3><p class="lead">{e(lead)}</p><ul>{lis}</ul><p class="proof"><b>{e(L["proof_lbl"])}</b>{e(proof)}</p></article>'
    steps = ''
    for i,(t,d) in enumerate(L['steps']):
        steps += f'<li class="rv" style="--c1:{SC[i]};--c2:{SC[(i+1)%4]}"><div class="dot" style="background:{SC[i]}">{i+1}</div><h3>{e(t)}</h3><p>{e(d)}</p></li>'
    WSVG=['<svg viewBox="0 0 200 40"><line class="tk" x1="14" y1="20" x2="186" y2="20"/><line class="pg" x1="14" y1="20" x2="186" y2="20"/><circle cx="14" cy="20" r="7"/><circle class="mv" cx="14" cy="20" r="6"/><path class="fl" d="M184 6 V30 M184 6 L198 11 L184 16"/></svg>',
          '<svg viewBox="0 0 200 40"><circle class="r1" cx="100" cy="20" r="6"/><circle class="r2" cx="100" cy="20" r="6"/><circle class="r3" cx="100" cy="20" r="6"/><circle cx="100" cy="20" r="7"/><line class="tk" x1="20" y1="20" x2="78" y2="20"/><line class="tk" x1="122" y1="20" x2="180" y2="20"/></svg>',
          '<svg viewBox="0 0 200 40"><path class="tk" d="M100 20 C 80 0, 52 0, 52 20 S 80 40, 100 20 S 148 0, 148 20 S 120 40, 100 20"/><path class="lp" d="M100 20 C 80 0, 52 0, 52 20 S 80 40, 100 20 S 148 0, 148 20 S 120 40, 100 20"/></svg>']
    ways = ''.join(f'<div class="s-way rv w{i}"><div class="top"><span class="no">0{i+1}</span><div class="e" aria-hidden="true">{w[0]}</div></div><div class="viz" aria-hidden="true">{WSVG[i%3]}</div><b>{e(w[1])}</b><span>{e(w[2])}</span></div>' for i,w in enumerate(L['ways']))
    areas = [s[1] for s in L['services']] + [L['area_extra']]
    achips = ''.join(f'<label><input type="checkbox" name="area" value="{e(a)}"><span>{e(a)}</span></label>' for a in areas)
    tchips = ''.join(f'<label><input type="radio" name="type" value="{e(a)}"><span>{e(a)}</span></label>' for a in L['types'])
    side = ''.join(f'<a {"class=pri " if c else ""}href="{h}"{" target=_blank rel=noopener" if h.startswith("http") else ""}><div><b>{e(b)}</b><span>{e(s)}</span></div><span>{ar}</span></a>' for c,h,b,s,ar in L['side'])
    msg = json.dumps(dict(sl='Subject' if L['lang']=='en' else 'Tárgy',subj=L['mail_subj'], lbl=L['mail_lbl'], copied=L['ok_copied'], req=L['f_req'], open=L['menu_open'], close=L['menu_close']), ensure_ascii=False)
    h1 = f'<span>{e(L["h1a"])}</span><span class="t">{e(L["h1b"])}</span><span class="o">{e(L["h1c"])}</span>'
    return f'''<!DOCTYPE html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(L['title'])}</title>
<meta name="description" content="{e(L['desc'])}">
{'' if L['lang']=='en' else '<link rel="alternate" hreflang="en" href="'+L['other']+'">'}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=swap" rel="stylesheet">
{st}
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
    <a class="pill back" href="index.html">{e(L['back'])}</a>
    {'<!-- HU switch hidden for now -->' if L['lang']=='en' else '<a class="lsw" href="'+L['other']+'" hreflang="en" aria-label="'+e(L['other_aria'])+'">'+L['other_lbl']+'</a>'}
    {QA}
    <a class="pill rose" href="#contact">{e(L['navcta'])}</a>
    <button class="burger" id="burger" type="button" aria-label="{e(L['menu_open'])}" aria-expanded="false" aria-controls="navl"><i></i><i></i></button>
  </div>
</nav>

<header class="s-hero band" id="top">
  <div class="blobs" aria-hidden="true"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div></div>
  <div class="wrap">
    <div>
      <div class="s-eye"><i aria-hidden="true"></i>{e(L['eyebrow'])}</div>
      <h1>{h1}</h1>
      <p class="s-tag">{e(L['tag'])}</p>
      <p class="s-sub">{e(L['sub'])}</p>
      <div class="ctas"><a class="pill rose" href="#contact">{e(L['cta1'])}</a><a class="pill ghost" href="#process">{e(L['cta2'])}</a></div>
    </div>
    <aside class="s-auto glass" aria-label="{e(L['auto_h'])}">
      <p class="ah">{e(L['auto_h'])}</p>
      <ul>{auto}</ul>
      <div class="s-k"><b>{e(L['auto_k'])}</b><span>{e(L['auto_t'])}</span></div>
    </aside>
  </div>
</header>
<div class="s-mq" aria-hidden="true"><div>{mq}{mq}</div></div>

<section class="band" id="problems">
  <div class="wrap">
    <div class="s-pbx rv">
    <div class="sec-h"><h2>{L['pb_h']}</h2><p>{e(L['pb_p'])}</p></div>
    <p class="pbhint"><i aria-hidden="true"></i>{e(L['pb_hint'])}</p>
    <div class="s-pb">{''.join(f'<button type="button" class="pbi" aria-pressed="false" style="--c:{PBC[k%4]};--d:{k*.06}s"><i aria-hidden="true">{ic}</i><b>{e(h)}</b><span>{e(d)}</span><em class="ck" aria-hidden="true"></em></button>' for k,(ic,h,d) in enumerate(L['pb']))}<a class="s-pbc" href="#contact"><small id="pbn" aria-live="polite">{e(L['pb_cnt0'])}</small><b>{e(L['pb_cta'][0])}</b><span>{e(L['pb_cta'][1])} →</span></a></div>
    </div>
    <script>(()=>{{const n=document.getElementById('pbn'),t0={json.dumps(L['pb_cnt0'],ensure_ascii=False)},tn={json.dumps(L['pb_cnt'],ensure_ascii=False)};document.querySelectorAll('.pbi').forEach(b=>b.addEventListener('click',()=>{{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true');const c=document.querySelectorAll('.pbi[aria-pressed=true]').length;n.textContent=c?tn.replace('{{n}}',c):t0}}))}})()</script>
  </div>
</section>

<section class="band" id="approach" style="padding-top:0">
  <div class="wrap s-ap">
    <div class="rv">
      <div class="sec-h"><h2>{L['ap_h']}</h2></div>
      {''.join(f'<p>{e(p)}</p>' for p in L['ap_p'])}
    </div>
    <div class="s-stk rv" role="img" aria-label="{e(', '.join(L['nodes']))} → {e(L['goal'])}">
      <div class="st4">{stickers}</div>
      <svg class="arr2" viewBox="0 0 520 130" aria-hidden="true"><path class="ds" d="M127 4 V34 Q127 52 145 52 H375 Q393 52 393 34 V4"/><path class="ds" d="M260 52 V116"/><path class="hd" d="M248 106 L260 120 L272 106"/><circle cx="260" cy="52" r="6"/></svg>
      <div class="gl"><span class="g">{goal}</span><span class="em" aria-hidden="true">🎯</span><span class="tg">{e(L['fit'])}</span></div>
    </div>
  </div>
</section>

<section class="band" id="services" style="padding-top:0">
  <div class="wrap">
    <div class="sec-h rv"><h2>{L['sv_h']}</h2></div>
    <div class="s-grid">{cards}</div>
    <div class="s-why rv"><h3>{e(L['why_h'])}</h3><p>{e(L['why_p'])}</p></div>
  </div>
</section>

<section class="band" id="process" style="padding-top:0">
  <div class="wrap">
    <div class="sec-h rv"><h2>{L['pr_h']}</h2></div>
    <ol class="s-steps">{steps}</ol>
    <p class="s-note rv">{L['pr_note']}</p>
    <div class="s-pk rv"><div class="pkh"><span class="pke">{e(L['pk_eye'])}</span><h3>{L['pk_h']}</h3><span class="pks">⚖️ {e(L['pk_sub'])}</span></div><div class="pkg">{''.join(f'<a class="pkc c{i}" href="{h}"><span class="ic" aria-hidden="true">{ic}</span><b class="nm">{e(n)}</b><span class="ds">{e(d)}</span><span class="pr">{f'<small>{e(fr)}</small>' if fr else ''}<strong>{e(p)}</strong><small>{e(per)}</small></span><span class="go">{e(go)} <i aria-hidden="true">→</i></span></a>' for i,(h,ic,n,d,fr,p,per,go) in enumerate(L['pkc']))}</div></div>
    <h3 class="s-wh rv">{e(L['wy_h'])}</h3>
    <div class="s-ways">{ways}</div>
    <figure class="kudos s-kud rv"><span class="lbl">{e(L['kud_lbl'])}</span><blockquote lang="en">{''.join(f'<p>{p}</p>' for p in L['kud'])}</blockquote><footer><div class="av" aria-hidden="true">KA</div><div><b>Khaled Adel</b><span>{e(L['kud_who'])} · <a href="https://bltdifferent.com" target="_blank" rel="noopener">bltdifferent.com</a></span></div></footer></figure>
  </div>
</section>

<section class="band s-ct" id="contact">
  <div class="blobs" aria-hidden="true"><div class="blob b4" style="opacity:.5"></div></div>
  <div class="wrap">
    <div class="s-cl">
      <h2 class="rv">{L['ct_h']}</h2>
      <p class="lede rv">{e(L['ct_p'])}</p>
      <aside class="s-side rv">
        <h3>{e(L['side_h'])}</h3>
        <div class="help glass" style="padding:12px">{side}</div>
      </aside>
    </div>
    <div class="s-form" id="sform">
      <form id="bform" novalidate>
        <p class="s-err" id="serr" role="alert"></p>
        <div class="row">
          <label>{e(L['f_name'])} *<input name="name" autocomplete="name" required></label>
          <label>{e(L['f_email'])} *<input name="email" type="email" autocomplete="email" required></label>
        </div>
        <div class="row">
          <label>{e(L['f_co'])}<input name="co" autocomplete="organization"></label>
          <label>{e(L['f_web'])} <small>({e(L['opt'])})</small><input name="web" type="url" inputmode="url" placeholder="https://"></label>
        </div>
        <label>{e(L['f_biz'])} *<textarea name="biz" required placeholder="{e(L['f_biz_ph'])}"></textarea></label>
        <label>{e(L['f_ch'])}<textarea name="ch" placeholder="{e(L['f_ch_ph'])}"></textarea></label>
        <fieldset><legend>{e(L['f_area'])}</legend><div class="s-chips">{achips}</div></fieldset>
        <fieldset><legend>{e(L['f_type'])}</legend><div class="s-chips">{tchips}</div></fieldset>
        <div class="send"><button class="pill" type="submit">{e(L['f_send'])}</button><span class="fn">{e(L['f_note'])}</span></div>
      </form>
      <div class="s-ok" aria-live="polite">
        <div class="big" aria-hidden="true">📬</div>
        <h3>{e(L['ok_h'])}</h3>
        <p>{e(L['ok_p'])}</p>
        <div class="alt"><span>{e(L['ok_alt'])}</span><button type="button" id="scopy">{e(L['ok_copy'])}</button><button type="button" class="lnk" id="sedit">{e(L['ok_edit'])}</button></div>
        <div class="cp" id="scp"><span id="scpt"></span> <b>w.tothreka@outlook.hu</b><textarea id="sta" readonly></textarea></div>
      </div>
    </div>
  </div>
</section>

<footer class="band" style="padding-block:28px">
  <div class="wrap s-foot"><span>{e(L['foot'])}</span><a href="index.html">{e(L['back'])}</a></div>
</footer>

<script>
(()=>{{
const T={msg};
const $=id=>document.getElementById(id);
/* progress, nav, menu */
const prog=$('prog'),nav=$('nav'),ul=$('navl'),bg=$('burger');let tick=false;
const onS=()=>{{const h=document.documentElement,m=h.scrollHeight-innerHeight;prog.style.transform=`scaleX(${{m>0?scrollY/m:0}})`;nav.classList.toggle('small',scrollY>40);tick=false}};
addEventListener('scroll',()=>{{if(!tick){{tick=true;requestAnimationFrame(onS)}}}},{{passive:true}});onS();
const links=[...ul.querySelectorAll('a[href^="#"]')],map=new Map(links.map(a=>[a.getAttribute('href').slice(1),a]));
const io=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{links.forEach(a=>a.classList.remove('act'));map.get(x.target.id)?.classList.add('act')}}}}),{{rootMargin:'-45% 0px -50% 0px'}});
map.forEach((a,id)=>{{const s=$(id);if(s)io.observe(s)}});
const close=()=>{{ul.classList.remove('open');bg.setAttribute('aria-expanded','false');bg.setAttribute('aria-label',T.open)}};
bg.addEventListener('click',()=>{{const o=ul.classList.toggle('open');bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?T.close:T.open)}});
ul.addEventListener('click',e=>{{if(e.target.closest('a'))close()}});
addEventListener('keydown',e=>{{if(e.key==='Escape')close()}});
document.addEventListener('pointermove',e=>{{const g=e.target.closest&&e.target.closest('.glass');if(!g)return;const r=g.getBoundingClientRect();g.style.setProperty('--mx',(e.clientX-r.left)+'px');g.style.setProperty('--my',(e.clientY-r.top)+'px')}});
/* scene labels */
const sc=document.querySelector('.s-scene');if(sc){{const rd=sc.querySelector('#road'),Ln=rd.getTotalLength();sc.querySelectorAll('.lb').forEach(l=>{{const p=rd.getPointAtLength(Ln*+l.dataset.t);l.style.left=(p.x/6)+'%';l.style.top=(p.y/4.2)+'%';l.classList.add('lq')}});sc.querySelector('.ph').querySelectorAll('span').forEach(x=>x.classList.add('lq'))}}
/* form */
const f=$('bform'),box=$('sform'),err=$('serr'),TO='w.tothreka@outlook.hu';let body='';
const val=n=>(f.elements[n].value||'').trim();
f.addEventListener('submit',e=>{{
  e.preventDefault();
  const bad=[];['name','email','biz'].forEach(n=>{{const el=f.elements[n];const ok=n==='email'?/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(val(n)):val(n).length>1;el.setAttribute('aria-invalid',!ok);if(!ok)bad.push(el)}});
  if(bad.length){{err.textContent=T.req;err.classList.add('on');bad[0].focus();return}}
  err.classList.remove('on');
  const L=T.lbl,areas=[...f.querySelectorAll('input[name=area]:checked')].map(i=>i.value).join(', '),type=(f.querySelector('input[name=type]:checked')||{{}}).value||'';
  body=[[L.name,val('name')],[L.email,val('email')],[L.co,val('co')],[L.web,val('web')],[L.area,areas],[L.type,type]].filter(r=>r[1]).map(r=>r[0]+': '+r[1]).join('\\n')+'\\n\\n'+L.biz+':\\n'+val('biz')+(val('ch')?'\\n\\n'+L.ch+':\\n'+val('ch'):'');
  const subj=T.subj+' · '+(val('co')||val('name'));
  const a=document.createElement('a');a.href='mailto:'+TO+'?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(body);a.target='_blank';a.rel='noopener';document.body.appendChild(a);a.click();a.remove();
  box.classList.add('done');$('sta').value=T.sl+': '+subj+'\\n\\n'+body;box.scrollIntoView({{behavior:'smooth',block:'center'}});
}});
$('scopy').addEventListener('click',async()=>{{const ta=$('sta');$('scp').classList.add('on');$('scpt').textContent=T.copied;ta.select();try{{await navigator.clipboard.writeText(ta.value)}}catch(_){{try{{document.execCommand('copy')}}catch(__){{}}}}}});
$('sedit').addEventListener('click',()=>{{box.classList.remove('done');$('scp').classList.remove('on')}});
f.addEventListener('input',e=>{{if(e.target.getAttribute('aria-invalid')==='true')e.target.removeAttribute('aria-invalid')}});
}})();
</script>
<script>{CURSOR_JS}</script>
</body>
</html>'''

for L in (EN, HU):
    import seo
    open('/mnt/project-files/contentpoet/' + L['file'], 'w').write(seo.svc_page(page(L),L['lang']))
print('ok')
