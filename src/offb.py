import re
CSS='''/*OFFB*/
.offmore>summary.ob{position:relative;overflow:hidden;padding:16px 18px 16px 26px;border:0;border-radius:999px;background:linear-gradient(100deg,var(--rose) 0%,var(--peach) 55%,var(--sun) 100%);color:#1C1C1E;font-family:"Anton",sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.01em;font-size:clamp(20px,2.4vw,30px);box-shadow:0 14px 34px rgba(213,138,148,.35);transition:transform .25s ease,box-shadow .25s ease}
.offmore>summary.ob:hover{transform:translateY(-2px);box-shadow:0 18px 40px rgba(213,138,148,.45)}
.offmore>summary.ob:focus-visible{outline:3px solid var(--teal);outline-offset:4px}
.offmore>summary.ob .ot{flex:1;min-width:0}
.offmore>summary.ob .th{display:flex;flex:none}
.offmore>summary.ob .th img{width:46px;height:46px;border-radius:50%;object-fit:cover;border:3px solid #fff;margin-left:-14px;box-shadow:0 4px 10px rgba(0,0,0,.18)}
.offmore>summary.ob .th img:first-child{margin-left:0}
.offmore>summary.ob::after{width:46px;height:46px;background:#1C1C1E;color:#fff;font-family:"DM Sans",sans-serif;font-size:26px;font-weight:500;animation:obp 2.4s ease-in-out infinite}
.offmore[open]>summary.ob::after{animation:none}
@keyframes obp{0%,100%{box-shadow:0 0 0 0 rgba(28,28,30,.35)}50%{box-shadow:0 0 0 9px rgba(28,28,30,0)}}
@media (max-width:600px){.offmore>summary.ob{padding:14px 14px 14px 20px;gap:12px;font-size:20px;border-radius:26px}.offmore>summary.ob .th img{width:36px;height:36px;margin-left:-12px}.offmore>summary.ob::after{width:40px;height:40px}}
@media (max-width:380px){.offmore>summary.ob .th{display:none}}
@media (prefers-reduced-motion:reduce){.offmore>summary.ob,.offmore>summary.ob::after{animation:none;transition:none}}
/*/OFFB*/
'''
TXT={'template.html':('More about me off the clock','Riding','Folk dance','Travel'),'template_hu.html':('Még több rólam munkán kívül','Lovaglás','Néptánc','Utazás')}
for f,(txt,a1,a2,a3) in TXT.items():
  t=open(f).read()
  thumbs=f'<span class="th" aria-hidden="true"><img src="{{{{HORSE}}}}" alt="" loading="eager"><img src="{{{{FD1}}}}" alt="" loading="eager"><img src="{{{{TR3}}}}" alt="" loading="eager"></span>'
  t,n=re.subn(r'(<details class="offmore"[^>]*>)<summary[^>]*>.*?</summary>',lambda m:m.group(1)+f'<summary class="ob"><span class="ot">{txt}</span>{thumbs}</summary>',t,count=1,flags=re.S)
  assert n==1
  t=re.sub(r'/\*OFFB\*/.*?/\*/OFFB\*/\n','',t,flags=re.S)
  t=t.replace('.hstack{position:relative',CSS+'.hstack{position:relative',1)
  open(f,'w').write(t); print(f,'ok')
