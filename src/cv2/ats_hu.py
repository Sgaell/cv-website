# ATS-friendly Hungarian CV -> ats_hu.html. Text: Réka's own rewrite (2026-12-19, "Toth-Reka-Oneletrajz-HU-atirt.docx").
# Same rules as ats.py (single column, semantic HTML, static TTF fonts, no images), plus:
# Szerencsejáték Zrt. green accents (#95D12A from szerencsejatek.hu, darker #4E7A0B for text), justified text, contentpoet.hu highlighted.
import os
from ats import CSS as BASE_CSS
HERE = os.path.dirname(os.path.abspath(__file__))
GREEN, GREEN_D, NAVY = '#95D12A', '#4E7A0B', '#2A2E3F'

CSS = BASE_CSS.replace('#D58A94', GREEN) + f"""
p,li{{text-align:justify;text-align-last:left}}
.contact,.org,.focus,.role{{text-align:left}}
.head{{display:flex;justify-content:space-between;align-items:flex-start;gap:6mm}}
.web{{display:inline-block;background:{GREEN};color:{NAVY};font-weight:700;font-size:11pt;padding:2.2pt 9pt;border-radius:99px;border:0;margin-top:4pt;white-space:nowrap}}
.contact a.w{{background:{GREEN};color:{NAVY};font-weight:700;padding:0 4pt;border-radius:99px;border:0}}
.org .d{{color:{GREEN_D}}}
.kv b{{font-weight:600}}
.proj p{{margin:0 0 3.5pt}}
.proj b{{font-weight:700}}
"""

def li(items): return '<ul>'+''.join(f'<li>{x}</li>' for x in items)+'</ul>'
def job(t, org, d, bul): return f'<article class="job"><h3>{t}</h3><p class="org">{org} | <span class="d">{d}</span></p>{li(bul)}</article>'

T = dict(
  title='Tóth Réka: szakmai önéletrajz (marketing- és projektmenedzser)',
  subject='Tóth Réka marketing- és projektmenedzser szakmai önéletrajza: digitális marketing, brand building, marketing automation és projektmenedzsment.',
  keywords='Tóth Réka, önéletrajz, CV, marketingmenedzser, projektmenedzser, PR- és marketingmenedzser, digitális marketing, brand building, marketing automation, marketingstratégia, social media, PR, content strategy, copywriting, e-mail marketing, influencer marketing, event marketing, performance marketing, PPC, Meta Ads, Google Ads, GA4, Search Console, SEO, data analytics, AI agentek, CRM, WordPress, no-code, projektmenedzsment, creative direction, üzletfejlesztés, Budapest, Székesfehérvár, Dunaújváros',
)

def build():
    o=[f'<!DOCTYPE html><html lang="hu"><head><meta charset="utf-8"><title>{T["title"]}</title>',
       f'<meta name="author" content="Tóth Réka"><meta name="description" content="{T["subject"]}"><meta name="keywords" content="{T["keywords"]}">',
       f'<style>{CSS}</style></head><body><main>']
    o.append('<header><div class="head"><div><h1>Tóth Réka</h1><p class="role">Marketing- és projektmenedzser</p></div>'
             '<a class="web" href="https://contentpoet.hu/">contentpoet.hu</a></div>'
             '<p class="focus">Digitális marketing, brand building, marketing automation és projektmenedzsment</p>'
             '<p class="contact"><b>Munkavégzés helye:</b> Budapest, Székesfehérvár, Dunaújváros vagy távmunka<br>'
             '<b>E-mail:</b> <a href="mailto:w.tothreka@outlook.hu">w.tothreka@outlook.hu</a> <span class="s">|</span> '
             '<b>Telefon:</b> <a href="tel:+36305291443">+36 30 529 1443</a><br>'
             '<b>LinkedIn:</b> <a href="https://www.linkedin.com/in/rekatoth11/">linkedin.com/in/rekatoth11</a> <span class="s">|</span> '
             '<b>Portfólió:</b> <a class="w" href="https://contentpoet.hu/">contentpoet.hu</a></p></header>')
    o.append('<section class="sec"><h2>Szakmai profil</h2><p>Hat év marketingtapasztalattal a hátam mögött 25 márka kommunikációját, kampányait és digitális fejlesztéseit támogattam. A kreatív gondolkodást adatelemzéssel, projektmenedzsmenttel és automatizációval kapcsolom össze. Olyan csapatban szeretnék dolgozni, ahol az ötletek megvalósításában is részt vehetek, és a munkánk mérhető üzleti eredményekhez vezet. Önállóan és összetett csapatprojektekben egyaránt otthon vagyok.</p></section>')
    o.append('<section class="sec"><h2>Kiemelt eredmények</h2>'+li([
      '3× weboldalforgalom a DiBooknál négy hónap alatt, az előző év azonos időszakához képest. Felépítettem a tartalomrendszert és a micro-influencer közösséget; az eladások is növekedtek.',
      '310&nbsp;000 organikus Pinterest-megjelenés 100 nap alatt. A 10&nbsp;000 megjelenéses célt már a 20. napon teljesítettem.',
      'Akár heti 25 munkaóra megtakarítása egy projekten, tartalmi, e-mail-, CRM-, értékesítési és beléptetési folyamatok automatizálásával.',
      '12 napos nemzetközi offroad rally logisztikájának koordinálása: 80 résztvevő, 3 ország, 10 szálloda. Korábban 1000+ fős céges rendezvényeken is dolgoztam.',
    ])+'</section>')
    o.append('<section><h2>Szakmai tapasztalat</h2>')
    o.append(job('PR- és marketingmenedzser','Legend Rally, Balkan Trophy, Wenna, Routon','2025. július – jelenleg',[
      'Több rally- és GPS-kalandmárka PR-ját, social media kommunikációját és tartalomstratégiáját irányítom, emellett az ügyvezető napi munkáját támogatom.',
      'A balkantrophy.hu, grandgt.eu és wenna.hu WordPress-weboldalak felépítése, fejlesztése és üzemeltetése.',
      'Közös marketing dashboard kialakítása GA4- és Search Console-adatokkal, óránként frissülő riportokkal; egységes tartalomtervező felület létrehozása.',
      'Legfeljebb 200 fős, kétnapos rendezvények szervezése és nemzetközi rally logisztikájának koordinálása.']))
    o.append(job('Önálló marketingszakember','Content Poet','2020 – jelenleg',[
      'Marketingstratégia, tartalomtervezés, kreatívok, ügyfélkommunikáció és kampányok kezelése a tervezéstől az eredmények értékeléséig, 25 márkánál.',
      'Meta Ads- és Google Ads-kampányok, e-mail marketing, konverziós pop-upok és webes tartalmak tervezése és megvalósítása.',
      'Saját vállalkozásirányítási alkalmazás és célzott AI agentek fejlesztése üzleti feladatokra.',
      'Válogatott ügyfelek: DiBook, Weborigo (2022 óta), Zyntern (2024. aug. – 2025. máj.), Improwww, Mark My Professor, Local Hero Tour (CIB Bank), Telemeteor, Albániamagyarul, MyFashion Debrecen.']))
    o.append('</section>')
    o.append('<section class="sec comp kv"><h2>Szakmai kompetenciák</h2>'
      '<p><b>Marketing és kommunikáció:</b> marketingstratégia, social media, PR, brand building, content strategy, copywriting (HU/EN), e-mail marketing, influencer marketing, event marketing</p>'
      '<p><b>Performance marketing és analytics:</b> PPC, Meta Ads, Google Ads, GA4, Search Console, SEO, data analytics, reporting</p>'
      '<p><b>Technológia és menedzsment:</b> AI agentek, marketing automation, CRM, WordPress, no-code fejlesztés, projektmenedzsment, creative direction, üzletfejlesztés, partnerkapcsolatok</p></section>')
    o.append('<section><h2>Szakmai tapasztalat – folytatás</h2>')
    o.append(job('Executive Manager (ügynökségvezető)','Beasy Marketing Agency','2024. január – 2025. május',[
      'Az ügynökség napi működésének, marketingjének és ügyfélprojektjeinek koordinálása; a szakmai feladatok és határidők összehangolása.']))
    o.append(job('Virtuális asszisztens','Távmunka','2022. április – 2024. szeptember',[
      'Távoli ügyfelek támogatása adminisztratív, digitális marketing- és ügyfélszolgálati feladatokban.']))
    o.append(job('Junior marketingmenedzser','Corvinus Innovációs Kutatóközpont','2021',[
      'Online és offline marketingfeladatok, riportok és egy országos vállalkozói verseny kommunikációjának támogatása.']))
    o.append(job('Rendezvényszervező','Székesfehérvár városa, hivatalos rendezvénycsapat','2018. július – 2020. január',[
      'Városi és stadionrendezvények, 1000+ fős céges események, vezetői találkozók és workshopok szervezése; az első székesfehérvári Videostreamer Nap megvalósítása.']))
    o.append(job('Marketingvezető, később HR (hallgatói szervezet)','Corvinus Tourism Club','2018. október – 2022',[
      'Két évig vezettem a marketinget; egyetemi gerillakampányunkkal megdupláztuk a taglétszámot. Ezt követően az új tagok onboardingjáért feleltem.']))
    o.append('</section>')
    o.append('<section class="sec"><h2>Saját termékprojektek</h2>'
      '<article class="edu"><h3>M Event Management</h3><p class="org"><a href="https://www.meventmanagement.eu/">meventmanagement.eu</a> | <span class="d">2026. november – jelenleg</span></p>'
      '<p>Rendezvénycsapatok munkáját támogató webes és mobilplatform tervezése: product strategy, design és go-to-market. Tervezett indulás: 2027 tavasza.</p></article>'
      '<article class="edu"><h3>Along</h3><p class="org"><a href="https://along.hu/">along.hu</a> | <span class="d">2026. július – jelenleg</span></p>'
      '<p>Budapesti, GPS-alapú páros séták márkájának felépítése az ötlettől a kétnyelvű weboldalig, útvonalakig, termékcsomagokig és partnerkapcsolatokig.</p></article></section>')
    o.append('<section class="sec"><h2>Tanulmányok</h2>'
      '<article class="edu"><h3>BA, szlavisztika (orosz szak, horvát minor)</h3><p class="org">ELTE | <span class="d">2020 – 2024</span></p>'
      '<p class="small">Eötvös József Collegium, felvétel 30 jelentkező közül egyedüliként. CEEPUS+ ösztöndíj, Zágrábi Egyetem, 2022.</p></article>'
      '<article class="edu"><h3>BSc, turizmus-vendéglátás</h3><p class="org">Budapesti Corvinus Egyetem | <span class="d">2018 – 2023</span></p>'
      '<p class="small">Rendezvényszervezés és turisztikai marketing szakirány.</p></article></section>')
    o.append('<section class="sec"><h2>Szakmai elismerések és előadások</h2>'+li([
      'Legkreatívabb termékfejlesztés díja, Zyntern-verseny: swipe-alapú álláskereső alkalmazás fizikai munkavállalóknak.',
      '3. hely, Utazás+ Kiállítás, Szakmai Diáknap (2020): közös pavilonkoncepció a MUISZ 52 tagjának. 1. hely, szállodamenedzsment-szimuláció (2019), háromfős csapat.',
      'Előadó, HVG Állásbörze (2024): employer branding; „Karriertuning profilból” karrierelőadás az Európai Parlament megbízásából (2024).',
    ])+'</section>')
    o.append('<section class="sec kv"><h2>Nyelvtudás és eszközismeret</h2>'
      '<p><b>Nyelvek:</b> magyar: anyanyelv; angol: C1; orosz: B2; horvát: A2.</p>'
      '<p><b>Eszközök:</b> Google Ads, Meta Business Suite, GA4, Search Console, Semrush, Windsor.ai, Brevo, MailerLite, ActiveCampaign, OptiMonk, WordPress, Elementor, Wix, Canva, Figma, Photoshop, CapCut, Google Workspace, Notion, Trello, Claude, ChatGPT.</p>'
      '<p><b>Egyéb:</b> B kategóriás jogosítvány. Több mint 24 év magyar néptánc, nemzetközi szereplések.</p></section>')
    o.append('</main></body></html>')
    return ''.join(o)

if __name__=='__main__':
    open(os.path.join(HERE,'ats_hu.html'),'w',encoding='utf-8').write(build())
    print('ok')
