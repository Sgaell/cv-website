QA_CSS='''/*QA*/
.nav-r .qa{display:inline-flex;align-items:center;gap:2px;padding:3px;border-radius:99px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18)}
.nav-r .qa a{display:inline-flex;align-items:center;gap:6px;padding:7px 12px;border-radius:99px;font-size:13.5px;font-weight:700;color:#fff;text-decoration:none;white-space:nowrap;transition:background .2s,color .2s}
.nav-r .qa a i{display:inline-block!important;flex:none;font-style:normal;width:8px!important;height:8px!important;border-radius:50%;background:var(--rose)!important;margin:0!important;padding:0!important}
.nav-r .qa a.pp i{background:var(--sun)!important}
.nav-r .qa a:hover{background:rgba(255,255,255,.14)}
.nav-r .qa a[aria-current=page]{background:#fff;color:#1C1C1E}
.nav-r .qa a:focus-visible{outline:2px solid var(--mint);outline-offset:2px}
nav ul .mqa{display:none}
.nav-r .qa~.wwm{}
@media(max-width:1600px){.nav-r .sbtn:has(~.qa) .st,.nav-r .sbtn:has(~.qa) kbd{display:none}}
@media(max-width:1279px){.nav-r .qa{display:none}nav ul .mqa{display:block}nav ul .mqa a{color:#F7CF6B!important}}
@media(min-width:1280px) and (max-width:1600px){html[lang=hu] nav ul a{padding:10px 9px}html[lang=hu] .nav-r .qa a{padding:7px 9px}}
/*/QA*/
'''
def qa(lang,cur=None,pre=''):
    s=('Social media','PPC') if lang=='en' else ('Közösségi','PPC')
    hs=(pre+('social-media.html' if lang=='en' else 'kozossegi-media.html'),pre+('ppc.html' if lang=='en' else 'hirdeteskezeles.html'))
    lbl='Packages' if lang=='en' else 'Csomagok'
    a=lambda k,c:f'<a class="{c}" href="{hs[k]}"{" aria-current=\"page\"" if cur==k else ""}><i aria-hidden="true"></i>{s[k]}</a>'
    chips=f'<div class="qa" role="group" aria-label="{lbl}">{a(0,"sm")}{a(1,"pp")}</div>'
    li=''.join(f'<li class="mqa"><a href="{hs[k]}">{s[k]} {"packages" if lang=="en" else "csomagok"} →</a></li>' for k in (0,1))
    return chips,li
