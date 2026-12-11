import re,sys
from audit_copy import C
def sec(t,id_):
  m=re.search(r'\n<section class="[^"]*" id="%s"[^>]*>.*?\n</section>\n'%id_,t,re.S) or re.search(r'\n<section class="[^"]*" id="%s"[^>]*>.*?</section>\n'%id_,t,re.S)
  assert m,id_;return m
def one(t,pat,rep,flags=re.S):
  n=len(re.findall(pat,t,flags));assert n==1,(pat[:60],n);return re.sub(pat,lambda m:rep,t,flags=flags)
CSS='.avail{display:inline-flex;align-items:center;gap:10px;margin:22px 0 0;padding:8px 14px;border-radius:99px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);font-size:14px;font-weight:600;color:#E8E8EA}.avail i{flex:none;width:9px;height:9px;border-radius:50%;background:#5BD38A;box-shadow:0 0 0 4px rgba(91,211,138,.22)}.bizpath{margin:16px 0 0;font-size:15px;color:#C9C9CE}.bizpath a{color:#9EE5DC;font-weight:700;text-decoration:none;border-bottom:1px solid rgba(158,229,220,.4)}.bizpath a:hover{border-bottom-color:currentColor}.case .mpics{flex:none;margin-top:2px;grid-template-columns:repeat(3,minmax(0,1fr))!important}.case .mpics img{aspect-ratio:1;border-radius:14px;grid-column:auto!important}.hero h1{font-size:clamp(54px,8vw,122px)!important}.hero h1 .o{font-size:.72em!important}.stu{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:18px;align-items:center;margin-top:16px;padding:22px 26px;border-radius:26px;background:var(--card);border:1px solid var(--edge)}.stu h3{font-family:"DM Sans",sans-serif;text-transform:none;font-size:18px;font-weight:700;margin:0 0 12px}.stu ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}.stu li{display:flex;gap:12px;align-items:flex-start;font-size:15px;line-height:1.45;color:var(--soft)}.stu li b{flex:none;min-width:44px;height:30px;padding:0 8px;border-radius:10px;display:grid;place-items:center;background:light-dark(#F1ECFB,#2A2638);color:var(--ink);font-family:"Anton",sans-serif;font-weight:400;font-size:16px}.stu img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:18px}.offmore{margin-top:16px}.offmore>summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:18px 24px;border-radius:22px;background:var(--card);border:1px solid var(--edge);font-weight:700;font-size:17px}.offmore>summary::-webkit-details-marker{display:none}.offmore>summary::after{content:"+";flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--rose);color:#1C1C1E;font-size:20px;transition:transform .25s}.offmore[open]>summary::after{transform:rotate(45deg)}.offmore[open]>summary{margin-bottom:16px}.cta .sub a{color:inherit;font-weight:700}#extras .fun>.panel.nobox{grid-column:1/-1}#extras .idb{max-width:760px;margin-inline:auto}.hero h1 .o{margin-top:.1em}@media (max-width:620px){.hero .photo{max-width:340px;margin-inline:auto}.hero .photo img{aspect-ratio:1/1;object-position:50% 25%}}@media (max-width:800px){.stu{grid-template-columns:minmax(0,1fr)}}'
def run(path,lang):
  L=C[lang];t=open(path).read()
  # CSS
  t=re.sub(r'/\*AUD\*/.*?/\*/AUD\*/','',t,flags=re.S)
  t=t.replace('.hstack{position:relative','/*AUD*/'+CSS+'/*/AUD*/.hstack{position:relative',1)
  # nav
  t=one(t,r'(<ul id="navl">\n)(.*?)(\s*<li class="mbz">)',None) if False else t
  m=re.search(r'<ul id="navl">\n(.*?)\n\s*<li class="mbz">',t,re.S);items=''.join(f'    <li><a href="{h}">{n}</a></li>\n' for h,n in L['nav'])
  t=t[:m.start(1)]+items.rstrip('\n')+t[m.end(1):]
  # hero
  t=one(t,r'<p class="intro">.*?</p>','<p class="intro">'+L['intro']+'</p>')
  t=one(t,r'<h1>.*?</h1>',L['h1'])
  t=one(t,r'<p class="rot">.*?</p>','<p class="rot">'+L['rot']+'</p>')
  t=re.sub(r'\n\s*<p class="avail">.*?</p>','',t);t=re.sub(r'\n\s*<p class="bizpath">.*?</p>','',t)
  i=t.index('<div class="ctas">');j=t.index('</div>',i)+6
  t=t[:j]+'\n      '+L['bizpath']+'\n      '+L['avail']+t[j:]
  notes=''.join(f'\n        <div class="note glass"><div class="ico" style="background:{c}">{k}</div><div><b>{b}</b><span>{s}</span></div><time>{"win" if lang=="en" else "siker"}</time></div>' for c,k,b,s in L['notes'])
  t=one(t,r'(<div class="notes"[^>]*>).*?(\n      </div>\n    </div>\n    <div class="stats)',None) if False else t
  m=re.search(r'(<div class="notes"[^>]*>)(.*?)(\n      </div>\n    </div>)',t,re.S);t=t[:m.start(2)]+notes+t[m.end(2):]
  st=''.join(f'<div><div class="num" data-count="{n}"'+(f' data-suffix="{s}"' if s else '')+f'>0</div><small>{l}</small></div>' for n,s,l in L['stats'])
  t=one(t,r'<div class="stats glass">.*?</small></div></div>\n','<div class="stats glass">'+st+'</div>\n')
  t=one(t,r"words=\[[^\]]*\]",'words='+L['words'])
  # wins rebuild
  w=sec(t,'wins');old=w.group(0)
  kud=re.search(r'<figure class="kudos rv">.*?</figure>',t,re.S).group(0)
  cap=L['cap']
  def case(c):
    col,k,h,ch,did,res,ph=c
    pics='<div class="mpics m3"><img src="{{NY1}}" alt="An offroad 4x4 under the Routon start arch" loading="lazy"><img src="{{NY2}}" alt="A red Jeep on an offroad stage" loading="lazy"><img src="{{NY3}}" alt="A race car on a wet track" loading="lazy"></div>' if ph else ''
    return f'      <article class="case rv" style="background:{col}"><div class="k">{k}</div><h3>{h}</h3><dl><div><dt>{cap[1]}</dt><dd>{ch}</dd></div><div><dt>{cap[2]}</dt><dd>{did}</dd></div></dl><div class="res">{res}</div>{pics}</article>\n'
  sh,sl,salt=L['stu']
  stu=f'    <div class="stu rv"><div><h3>{sh}</h3><ul>'+''.join(f'<li><b>{k}</b><span>{x}</span></li>' for k,x in sl)+f'</ul></div><img src="{{{{UTAZ}}}}" alt="{salt}" loading="lazy"></div>\n'
  new=f'''\n<section class="band" id="wins">\n  <div class="wrap">\n    <div class="sec-h rv">{L['wins_h']}</div>\n    <div class="cases">\n{''.join(case(c) for c in L['cases'])}    </div>\n    {L['speaker']}\n    {L['pin']}\n{stu}    {kud}\n  </div>\n</section>\n'''
  t=t.replace(old,new)
  # remove why, along
  t=t.replace(sec(t,'why').group(0),'\n');t=t.replace(sec(t,'along').group(0),'\n')
  # skills
  arr='$(\'sk\').innerHTML=[\n'+',\n'.join(" ['%s','%s',[%s]]"%(c,h,','.join("'"+x.replace("'","\\'")+"'" for x in xs)) for c,h,xs in L['sk'])+'\n].map'
  t=one(t,r"\$\('sk'\)\.innerHTML=\[\n.*?\n\]\.map",arr)
  s=sec(t,'skills');ns=re.sub(r'<div class="sec-h rv">.*?</div>','<div class="sec-h rv">'+L['sk_h']+'</div>',s.group(0),count=1,flags=re.S);t=t.replace(s.group(0),ns)
  # about copy
  a=sec(t,'about');na=a.group(0)
  na=re.sub(r'(<div class="sec-h" style="margin-bottom:24px">).*?(</div>)',lambda m:m.group(1)+L['about_h']+m.group(2),na,count=1,flags=re.S)
  na=re.sub(r'<p class="lead">.*?</p>\n\s*<p>.*?</p>',lambda m:L['lead']+'\n      '+L['p2'],na,count=1,flags=re.S)
  na=re.sub(r'(<h3 style="font-size:26px;margin:30px 0 10px">)[^<]*(</h3>)\n\s*<p>.*?</p>',lambda m:m.group(1)+L['hiw_h']+m.group(2)+'\n      '+L['hiw'],na,count=1,flags=re.S)
  t=t.replace(a.group(0),'\n')
  # journey
  j=sec(t,'journey');nj=j.group(0)
  nj=re.sub(r'(<div class="sec-h rv"><h2>.*?</h2><p>)[^<]*(</p>)',lambda m:m.group(1)+L['jr_p']+m.group(2),nj,count=1,flags=re.S)
  nj=re.sub(r'\n\s*<h3 class="rv"[^>]*>[^<]*</h3><p class="also-sub rv">[^<]*</p>\n\s*<div class="also" id="also"></div>','',nj)
  nj=re.sub(r'\n\s*<p class="funfact rv">[^<]*</p>','',nj)
  t=t.replace(j.group(0),nj)
  # about after journey
  j=sec(t,'journey');t=t.replace(j.group(0),j.group(0)+na.lstrip('\n'))
  # extras: drop invest panel, collapse off-the-clock
  e=sec(t,'extras');ne=e.group(0)
  ne=re.sub(r'\n    <div class="panel rv">\n      <h3[^>]*>[^<]*</h3>\n      <p class="spoiler">.*?</div>','',ne,count=1,flags=re.S)
  ne=re.sub(r'<div class="panel rv" style="grid-column:1/-1">\n(\s*<h3[^>]*>[^<]*</h3>)',lambda m:'<details class="offmore" style="grid-column:1/-1"><summary>'+L['extra_sum']+'</summary><div class="panel">\n'+m.group(1),ne,count=1)
  # close details: the off panel ends right before "\n  </div>\n</section>"
  ne=re.sub(r'\n    </div>\n  </div>\n</section>\n$','\n    </div></details>\n  </div>\n</section>\n',ne)
  t=t.replace(e.group(0),ne)
  # contact
  t=one(t,r'(<section class="band cta" id="contact">.*?<div class="rv">\n\s*)<h2>.*?</h2>\n\s*<p class="sub">.*?</p>',None) if False else t
  c=sec(t,'contact');nc=c.group(0)
  nc=re.sub(r'<h2>.*?</h2>\n(\s*)<p class="sub">.*?</p>',lambda m:L['ct_h']+'\n'+m.group(1)+L['ct_sub'],nc,count=1,flags=re.S)
  nc=re.sub(r'\n  <div class="wrap" style="display:block">\n\s*<h3[^>]*>[^<]*</h3>\n\s*<div class="ways" id="ways"></div>\n  </div>','',nc)
  t=t.replace(c.group(0),nc)
  # footer tagline
  t=re.sub(r'(<footer class="band" style="padding-block:28px">\n  <div class="wrap"><span>[^<]*</span><span>)[^<]*(</span>)',lambda m:m.group(1)+L['foot']+m.group(2),t,count=1)
  # JS guards
  for k in ['also','whylist','salary','ways']: t=t.replace("$('%s').innerHTML="%k,"($('%s')||{}).innerHTML="%k)
  t=t.replace('<span>Anything creative</span>','<span>Creative roles</span>').replace('<span>Bármi kreatív</span>','<span>Kreatív szerepkörök</span>')
  # HU version switched off (Dec 2026): keep the switch hidden.
  # t=t.replace('<!-- HU switch hidden for now: <a class="lsw" href="hu.html" hreflang="hu" lang="hu" aria-label="Magyar verzió">HU</a> -->','<a class="lsw" href="hu.html" hreflang="hu" lang="hu" aria-label="Magyar verzió">HU</a>')
  open(path,'w').write(t)
  print(path,'ok')
run('template.html','en');run('template_hu.html','hu')
