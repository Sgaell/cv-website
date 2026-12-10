import json,re
SITE='https://contentpoet.hu/'
PERSON={"@context":"https://schema.org","@graph":[
 {"@type":"Person","@id":SITE+"#reka","name":"Réka Tóth","alternateName":["Tóth Réka","Content Poet"],"url":SITE,"image":SITE+"og-image.jpg",
  "jobTitle":"Marketing, project and event manager","description":"Marketer, project and event manager from Hungary. Self-employed under the name Content Poet since 2020.",
  "email":"mailto:w.tothreka@outlook.hu","address":{"@type":"PostalAddress","addressLocality":"Budapest","addressCountry":"HU"},
  "alumniOf":[{"@type":"CollegeOrUniversity","name":"Corvinus University of Budapest"},{"@type":"CollegeOrUniversity","name":"Eötvös Loránd University"}],
  "knowsLanguage":["hu","en","ru","hr"],
  "knowsAbout":["Social media marketing","Content marketing","Project management","Event management","Travel and group travel organising","Marketing automation","AI agents","CRM","Process optimisation","Graphic design"],
  "sameAs":["https://www.linkedin.com/in/rekatoth11","https://www.instagram.com/contentpoet"]},
 {"@type":"WebSite","@id":SITE+"#site","url":SITE,"name":"Content Poet","inLanguage":"en","publisher":{"@id":SITE+"#reka"}},
 {"@type":"ProfilePage","@id":SITE+"#page","url":SITE,"name":"Réka Tóth · Marketing, Project & Event Manager","mainEntity":{"@id":SITE+"#reka"},"isPartOf":{"@id":SITE+"#site"}}]}
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
def head(title,desc,url,lang,locale,extra=''):
  return f'''<!DOCTYPE html>
<html lang="{lang}">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Réka Tóth">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1C1C1E">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Content Poet">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}og-image.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Réka Tóth, Content Poet">
<meta property="og:locale" content="{locale}">
<meta property="profile:first_name" content="Réka"><meta property="profile:last_name" content="Tóth">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}og-image.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%231C1C1E'/%3E%3Ctext x='32' y='44' font-family='Impact,Arial Black,sans-serif' font-size='34' text-anchor='middle' fill='%23D58A94'%3ECP%3C/text%3E%3C/svg%3E">
{extra}{ld(PERSON)}
'''
PAGES={
 'index.html':dict(title='Réka Tóth · Marketing, Project &amp; Event Manager | Content Poet',
  desc='Réka Tóth (Content Poet): marketer, project and event manager from Hungary. Social media, content, AI automation, rallies and events. Open to full-time or freelance work.',
  url=SITE,lang='en',locale='en_US'),
 'hu.html':dict(title='Tóth Réka · Marketing- és projektmenedzser, automatizáció | Content Poet',
  desc='Tóth Réka (Content Poet) marketing- és projektmenedzser: marketingstratégia, social media, PPC, rendezvényszervezés és AI-alapú automatizáció. 6 év, 15+ márka. Nyitott főállásra és szabadúszó együttműködésre.',
  url=SITE+'hu.html',lang='hu',locale='hu_HU'),
}
H1={'index.html':'<span class="vh">Réka Tóth, marketing, project and event manager: </span>','hu.html':'<span class="vh">Tóth Réka, marketing- és projektmenedzser: </span>'}
VH='.vh{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}'
def main_page(t,name):
  p=PAGES[name]
  t=re.sub(r'^\s*<title>[^<]*</title>\s*<meta name="claude:viewport-fit-sides"[^>]*>\s*<meta name="description"[^>]*>\s*',
    lambda m:head(**p)+'<meta name="claude:viewport-fit-sides" content="cover">\n',t,count=1)
  t=t.replace('<h1>','<h1>'+H1[name],1).replace('<style>','<style>'+VH,1)
  # lazy-load everything below the hero image
  first=t.find('<img',t.find('class="photo glass"'))
  t=t[:first+4]+re.sub(r'<img(?![^>]*loading=)',r'<img loading="lazy" decoding="async"',t[first+4:])
  return t
def svc_page(t,lang):
  url=SITE+('services.html' if lang=='en' else 'szolgaltatasok.html')
  title=re.search(r'<title>([^<]*)</title>',t).group(1);desc=re.search(r'<meta name="description" content="([^"]*)"',t).group(1)
  svc={"@context":"https://schema.org","@type":"ProfessionalService","name":"Content Poet","url":url,"image":SITE+"og-image.jpg","founder":{"@type":"Person","name":"Réka Tóth","url":SITE},
   "areaServed":"HU","email":"mailto:w.tothreka@outlook.hu","inLanguage":lang,
   "knowsAbout":["Process optimisation","AI automation","AI agents","CRM","Custom business apps","Marketing","Growth","Graphic design"],
   "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n}} for n in (["Process optimisation & AI","Custom digital tools & CRM","Marketing & growth","Creative & design"] if lang=='en' else ["Folyamatoptimalizálás és AI","Egyedi digitális eszközök és CRM","Marketing és növekedés","Kreatív és design"])]}
  add=f'''<meta name="author" content="Réka Tóth">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1C1C1E">
<meta property="og:type" content="website"><meta property="og:site_name" content="Content Poet">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}og-image.jpg">
<meta property="og:locale" content="{'en_US' if lang=='en' else 'hu_HU'}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}og-image.jpg">
<link rel="alternate" hreflang="{lang}" href="{url}">
<link rel="alternate" hreflang="x-default" href="{SITE}services.html">
{ld(svc)}
'''
  if 'rel="canonical"' not in t: t=t.replace('<link rel="preconnect"',add+'<link rel="preconnect"',1)
  return t
