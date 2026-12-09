# Redesign of the CTC "early track record" block (both templates). Idempotent.
import re
CSS='''/*STU*/
.stu2{position:relative;margin-top:16px;padding:clamp(22px,3vw,36px);border-radius:30px;background:var(--card);border:1px solid var(--edge);overflow:hidden;display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:clamp(20px,3vw,40px);align-items:center}
.stu2::before{content:"";position:absolute;width:420px;height:420px;right:-120px;top:-160px;border-radius:50%;background:radial-gradient(circle,rgba(43,181,168,.22),transparent 65%);pointer-events:none}
.stu2::after{content:"";position:absolute;width:360px;height:360px;left:-140px;bottom:-180px;border-radius:50%;background:radial-gradient(circle,rgba(213,138,148,.22),transparent 65%);pointer-events:none}
.stu2>*{position:relative;z-index:1}
.stu2 .eye{display:inline-flex;align-items:center;gap:8px;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--teal-d);margin:0 0 10px}
.stu2 .eye i{width:8px;height:8px;border-radius:50%;background:var(--teal)}
.stu2 h3{font-family:"Anton",sans-serif;font-weight:400;text-transform:uppercase;font-size:clamp(28px,3.2vw,42px);line-height:1.02;margin:0 0 8px;color:var(--ink)}
.stu2 h3 b{color:var(--rose-d);font-weight:400}
.stu2 .sl{margin:0 0 22px;color:var(--soft);font-size:15px;line-height:1.5;max-width:52ch}
.stu2 .tr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.stu2 .t{border-radius:20px;padding:16px 16px 15px;color:#1C1C1E;display:flex;flex-direction:column;gap:6px;transition:transform .25s ease}
.stu2 .t:nth-child(1){background:var(--rose)}.stu2 .t:nth-child(2){background:var(--sun)}.stu2 .t:nth-child(3){background:var(--mint)}.stu2 .t:nth-child(4){background:var(--lilac)}
.stu2 .t:hover{transform:translateY(-3px) rotate(-.6deg)}
.stu2 .t .n{font-family:"Anton",sans-serif;font-size:clamp(34px,3.4vw,46px);line-height:1;letter-spacing:.01em}
.stu2 .t .n small{font-family:"DM Sans",sans-serif;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin-left:8px;vertical-align:middle;opacity:.75}
.stu2 .t p{margin:0;font-size:14px;line-height:1.42;color:#1C1C1E}
.stu2 .t p b{display:block;font-size:15px;margin-bottom:2px}
.stu2 .pol{margin:0;justify-self:center;width:100%;max-width:420px;background:#fff;padding:12px 12px 14px;border-radius:6px;box-shadow:0 18px 40px rgba(0,0,0,.18);transform:rotate(2.2deg);transition:transform .3s ease}
.stu2 .pol:hover{transform:rotate(0) scale(1.02)}
.stu2 .pol::before{content:"";position:absolute;top:-12px;left:50%;width:96px;height:24px;transform:translateX(-50%) rotate(-3deg);background:rgba(247,207,107,.85);border-radius:3px}
.stu2 .pol img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:3px}
.stu2 .pol figcaption{margin-top:10px;font-size:13px;font-weight:600;color:#1C1C1E;text-align:center}
@media (max-width:820px){.stu2{grid-template-columns:minmax(0,1fr)}.stu2 .pol{order:-1;max-width:340px;margin-top:6px}}
@media (max-width:420px){.stu2 .tr{gap:10px}.stu2 .t{padding:14px 13px}.stu2 .t p{font-size:13px}}
@media (prefers-reduced-motion:reduce){.stu2 .t,.stu2 .pol{transition:none}}
/*/STU*/
'''
C={'en':dict(eye='Student years · 2018–2022',h='Early <b>track record</b>',sl='Before the client work, I was already planning campaigns, winning competitions and turning wins into something useful, with the Corvinus Tourism Club.',
 t=[('2×','','Membership doubled','After a campus guerrilla campaign I helped plan and run.'),
    ('#1','2019','Hotel simulation won','Ran Hotel Karos Spa in a team of 3, then got the hotel\'s CEO to hold a workshop for our members.'),
    ('#3','2020','Utazás+ Kiállítás','3rd place at the Student Professional Day with my idea: one joint pavilion for all 52 MUISZ members.'),
    ('🏆','','Most creative product','Award at a Zyntern competition for a swipe-style job app for blue-collar workers.')],
 cap='2020 Utazás+ Kiállítás · 3rd place with the CTC team',alt='Réka with the CTC team and the certificate at the 2020 Utazás+ Kiállítás'),
 'hu':dict(eye='Egyetemi évek · 2018–2022',h='Korai <b>eredmények</b>',sl='Még az ügyfélmunka előtt kampányokat terveztem, versenyeket nyertünk, és a győzelmekből hasznot csináltunk, a Corvinus Tourism Clubbal.',
 t=[('2×','','Duplázott taglétszám','Egy kampuszon futó gerillakampány után, amelyet társszervezőként vittem.'),
    ('#1','2019','Megnyert szállodaszimuláció','Hárman vezettük a Hotel Karos Spát, majd a vezérigazgató workshopot tartott a tagjainknak.'),
    ('#3','2020','Utazás+ Kiállítás','III. hely a Diák Szakmai Napon az ötletemmel: közös pavilon a MUISZ mind az 52 tagjának.'),
    ('🏆','','Legkreatívabb termék','Díj egy Zyntern versenyen egy swipe-alapú állásappért fizikai dolgozóknak.')],
 cap='2020 Utazás+ Kiállítás · III. hely a CTC csapatával',alt='Réka a CTC csapatával és az oklevéllel a 2020-as Utazás+ Kiállításon')}
def block(c):
  tiles=''.join(f'<div class="t"><div class="n">{n}{"<small>"+y+"</small>" if y else ""}</div><p><b>{b}</b>{d}</p></div>' for n,y,b,d in c['t'])
  return (f'<div class="stu2 rv"><div><p class="eye"><i></i>{c["eye"]}</p><h3>{c["h"]}</h3><p class="sl">{c["sl"]}</p><div class="tr">{tiles}</div></div>'
          f'<figure class="pol"><img src="{{{{UTAZ}}}}" alt="{c["alt"]}" loading="lazy"><figcaption>{c["cap"]}</figcaption></figure></div>\n    ')
for f,l in [('template.html','en'),('template_hu.html','hu')]:
  t=open(f).read()
  t=re.sub(r'<div class="stu2? rv">.*?(?=<figure class="kudos)',lambda m:block(C[l]),t,count=1,flags=re.S)
  t=re.sub(r'/\*STU\*/.*?/\*/STU\*/\n','',t,flags=re.S)
  assert t.count('.hstack{position:relative')>=1
  t=t.replace('.hstack{position:relative',CSS+'.hstack{position:relative',1)
  open(f,'w').write(t); print(f,t.count('stu2 rv'))
