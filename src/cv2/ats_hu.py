# ATS-friendly Hungarian CV -> ats_hu.html. Text: Réka's own rewrite v2 (2026-12-19, "Toth-Reka-Oneletrajz-HU-atirt (1).pdf"), target role: CRM kampánymenedzser.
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
.web{{display:inline-block;background:{GREEN};color:#fff;font-weight:700;font-size:11pt;padding:2.2pt 9pt;border-radius:99px;border:0;margin-top:4pt;white-space:nowrap}}
.contact a.w{{background:{GREEN};color:#fff;font-weight:700;padding:0 4pt;border-radius:99px;border:0}}
.org .d{{color:{GREEN_D}}}
.kv b{{font-weight:600}}
.proj p{{margin:0 0 3.5pt}}
.proj b{{font-weight:700}}
html{{font-size:8.8pt;line-height:1.33}}
h2{{margin:7pt 0 3pt}}
.job{{margin:0 0 5pt}}
"""

def li(items): return '<ul>'+''.join(f'<li>{x}</li>' for x in items)+'</ul>'
def job(t, org, d, bul): return f'<article class="job"><h3>{t}</h3><p class="org">{org} | <span class="d">{d}</span></p>{li(bul)}</article>'

T = dict(
  title='Tóth Réka: önéletrajz (célpozíció: CRM kampánymenedzser)',
  subject='Tóth Réka önéletrajza, célpozíció: CRM kampánymenedzser. CRM, e-mail marketing, marketing automation, kampánymenedzsment és analytics.',
  keywords='Tóth Réka, önéletrajz, CV, CRM kampánymenedzser, CRM, e-mail marketing, hírlevél, marketing automation, customer segmentation, A/B testing, customer journey mapping, kampánytervezés, Brevo, MailerLite, ActiveCampaign, analytics, GA4, Search Console, PPC, Meta Ads, Google Ads, landing page, konverziós pop-up, PR & Marketing Manager, projektmenedzsment, Budapest, Székesfehérvár, Dunaújváros',
)

def build():
    o=[f'<!DOCTYPE html><html lang="hu"><head><meta charset="utf-8"><title>{T["title"]}</title>',
       f'<meta name="author" content="Tóth Réka"><meta name="description" content="{T["subject"]}"><meta name="keywords" content="{T["keywords"]}">',
       f'<style>{CSS}</style></head><body><main>']
    o.append('<header><div class="head"><div><h1>Tóth Réka</h1><p class="role">Célpozíció: CRM kampánymenedzser</p></div>'
             '<a class="web" href="https://contentpoet.hu/">contentpoet.hu</a></div>'
             '<p class="focus">CRM | E-mail marketing | Marketing automation | Brevo, MailerLite, ActiveCampaign | Analytics</p>'
             '<p class="contact"><b>Munkavégzés helye:</b> Budapest, Székesfehérvár, Dunaújváros vagy távmunka<br>'
             '<b>E-mail:</b> <a href="mailto:w.tothreka@outlook.hu">w.tothreka@outlook.hu</a> <span class="s">|</span> '
             '<b>Telefon:</b> <a href="tel:+36305291443">+36 30 529 1443</a><br>'
             '<b>LinkedIn:</b> <a href="https://www.linkedin.com/in/rekatoth11/">linkedin.com/in/rekatoth11</a> <span class="s">|</span> '
             '<b>Portfólió:</b> <a class="w" href="https://contentpoet.hu/">contentpoet.hu</a></p></header>')
    o.append('<section class="sec"><h2>Szakmai profil</h2><p>Hat éve foglalkozom marketinggel, ez idő alatt 25 márka kommunikációjában és kampányaiban vettem részt. A kampányokat a tervezéstől a szövegek és kreatívok elkészítésén át az eredmények elemzéséig viszem. Szeretem, ha a kampány mögött jól működő rendszer áll: e-mail marketinggel, hírlevélrendszerek kialakításával és CRM-folyamatok automatizálásával is foglalkozom. Az adatok alapján keresem, hol lehet tovább javítani a kampányokon és egyszerűsíteni a munkafolyamatokat.</p></section>')
    o.append('<section class="sec"><h2>Kiemelt eredmények</h2>'+li([
      'Egy projekten akár heti 25 munkaóra megtakarítását értem el a CRM- és sales-folyamatok, az e-mailek szortírozása, a tartalomgyártás és a rendezvénybeléptetés automatizálásával.',
      '<b>DiBook:</b> négy hónap alatt háromszorosára nőtt a weboldal forgalma az előző év azonos időszakához képest. A nulláról építettem fel a tartalomrendszert és a micro-influencer közösséget. Az eladások is növekedtek.',
      '<b>Pinterest:</b> egy 100 napos kampányhoz 10&nbsp;000 megjelenés volt a kitűzött cél. Ezt 20 nap alatt elértem, a kampány végére pedig 310&nbsp;000 organikus megjelenést hoztam.',
      '<b>Nemzetközi projektkoordináció:</b> egy 12 napos offroad rally logisztikája, 80 résztvevő, 3 ország, 10 szálloda. Korábban 1000 fő feletti céges rendezvényeken is dolgoztam.',
    ])+'</section>')
    o.append('<section><h2>Szakmai tapasztalat</h2>')
    o.append('<article class="job"><h3>PR &amp; Marketing Manager és a CEO személyi asszisztense</h3><p class="org">Intercontinental Management Kft. | <span class="d">2025. július – jelenleg</span></p>'
             '<p class="org">Almárkák: Legend Rally, Balkan Trophy, The Grand GT, Wenna, Routon</p>'+li([
      'A cég almárkáihoz hírlevélrendszert építek, megtervezem a marketing- és PR-kampányokat, elkészítem a szövegeket és kreatívokat, kezelem a social media felületeket.',
      'Közös marketing dashboardot építettem a márkáknak GA4- és Search Console-adatokkal, óránként frissülő riportokkal, valamint közös tartalomtervező felületet.',
      'A balkantrophy.hu, grandgt.eu és wenna.hu WordPress-weboldalakat én építettem fel, és a fejlesztésükről, tartalmukról, illetve üzemeltetésükről is gondoskodom.',
      'A CEO személyi asszisztenseként a projektmenedzsmentben, a napi ügyintézésben, adminisztrációban és a partnerekkel való egyeztetésekben támogatom az ügyvezetőt.',
      'Az akár 200 fős, kétnapos rendezvények mellett 10–12 napos, 2–3 országot érintő nemzetközi rallyk szervezésében is dolgozom. Egyeztetek a szállodákkal és a helyszínekkel, összehangolom a programokat, útvonalakat és a résztvevők tájékoztatását, valamint tolmácsolok.',
      'A rendezvényeken fotókat, videókat és social media tartalmakat készítek. A képszerkesztést és a videóvágást is én végzem.'])+'</article>')
    o.append(job('Önálló marketingszakember (egyéni vállalkozó)','Content Poet','2020 – jelenleg',[
      'E-mail marketinggel, landing page-ekkel, webes tartalommal és konverziós pop-upokkal foglalkozom, emellett Meta Ads- és Google Ads-kampányokat tervezek és optimalizálok.',
      'Az ügyféligények felmérésétől a marketingstratégián, kampánytervezésen és a kreatív kivitelezésen át az eredmények riportálásáig kezelem az ügyfélprojekteket.',
      'AI agenteket és automatizációkat építek üzleti feladatokra. Saját vállalkozásirányítási alkalmazást fejlesztettem a bevételek, kiadások, számlák és partnerek kezelésére.',
      'Válogatott ügyfelek: DiBook, Weborigo (2022 óta), Zyntern (2024. aug. – 2025. máj.), Improwww, Mark My Professor, Local Hero Tour, Telemeteor, Albániamagyarul, MyFashion Debrecen.']))
    o.append(job('Executive Manager (ügynökségvezető)','Beasy Marketing Agency','2024. január – 2025. május',[
      'Az ügynökség napi működését és marketingjét vittem: koordináltam az ügyfélkampányokat, a szakmai feladatokat és határidőket, a kivitelezésben is részt vettem.']))
    o.append('</section>')
    o.append('<section style="break-before:page"><h2>Szakmai tapasztalat – folytatás</h2>')
    o.append(job('Virtuális asszisztens','Távmunka','2022. április – 2024. szeptember',[
      'Távoli ügyfeleim napi adminisztrációját, digitális marketingjét és ügyfélkommunikációját támogattam.']))
    o.append(job('Junior marketingmenedzser','Corvinus Innovációs Kutatóközpont','2021',[
      'A kutatóközpont online és offline kommunikációján dolgoztam, marketinganyagokat és riportokat készítettem, valamint egy országos vállalkozói verseny marketingjében vettem részt.']))
    o.append(job('Rendezvényszervező','Székesfehérvár városa, hivatalos rendezvénycsapat','2018. július – 2020. január',[
      'Székesfehérvár városi rendezvényeinek és a MOL Aréna Sóstó eseményeinek szervezésében dolgoztam: 1000 fő feletti céges rendezvényeken, vezetői találkozókon és workshopokon. Megszerveztem az első székesfehérvári Videostreamer Napot is.']))
    o.append(job('Marketingvezető, később HR (hallgatói szervezet)','Corvinus Tourism Club','2018. október – 2022',[
      'Két évig vezettem a szervezet marketingjét. Egy egyetemi gerillakampányunkkal megdupláztuk a taglétszámot, később HR-területen az új tagok onboardingjáért feleltem.']))
    o.append('</section>')
    o.append('<section class="sec comp kv"><h2>Szakmai kompetenciák</h2>'
      '<p><b>CRM és kampánymenedzsment:</b> CRM, e-mail marketing, hírlevélrendszerek, marketing automation, customer segmentation, A/B testing, customer journey mapping, kampánytervezés, konverziós pop-upok, landing page-ek</p>'
      '<p><b>Performance marketing és analytics:</b> PPC, Meta Ads, Google Ads, GA4, Search Console, SEO, data analytics, reporting</p>'
      '<p><b>Marketing, technológia és projektmenedzsment:</b> content strategy, copywriting (HU/EN), brand building, PR, social media, influencer és event marketing, creative direction, AI agentek, WordPress, no-code fejlesztés, üzletfejlesztés, partnerkapcsolatok</p></section>')
    o.append('<section class="sec"><h2>Saját termékprojektek</h2>'
      '<article class="edu"><h3>M Event Management</h3><p class="org"><a href="https://www.meventmanagement.eu/">meventmanagement.eu</a> | <span class="d">2026. november – jelenleg</span></p>'
      '<p>Egy all-in-one webes és mobilplatformot fejlesztek a rendezvénytervezés, regisztráció, csapatmunka, kommunikáció és GPS-eszközök kezelésére. A product strategy, a design és a go-to-market az én feladatom. Tervezett indulás: 2027 tavasza.</p></article>'
      '<article class="edu"><h3>Along</h3><p class="org"><a href="https://along.hu/">along.hu</a> | <span class="d">2026. július – jelenleg</span></p>'
      '<p>GPS-alapú páros séták Budapesten. A koncepciót, arculatot, kétnyelvű weboldalt és szövegeket, útvonalakat, termékcsomagokat, valamint a partnerkapcsolatokat én építettem fel.</p></article></section>')
    o.append('<section class="sec"><h2>Tanulmányok</h2>'
      '<article class="edu"><h3>BA, szlavisztika (orosz szak, horvát minor)</h3><p class="org">ELTE | <span class="d">2020 – 2024</span></p>'
      '<p class="small">Eötvös József Collegium, felvétel 30 jelentkező közül egyedüliként. CEEPUS+ ösztöndíj, Zágrábi Egyetem, 2022.</p></article>'
      '<article class="edu"><h3>BSc, turizmus-vendéglátás</h3><p class="org">Budapesti Corvinus Egyetem | <span class="d">2018 – 2023</span></p>'
      '<p class="small">Rendezvényszervezés és turisztikai marketing szakirány.</p></article></section>')
    o.append('<section class="sec"><h2>Szakmai elismerések és előadások</h2>'+li([
      'Zyntern-verseny, legkreatívabb termékfejlesztés díja: swipe-alapú álláskereső alkalmazás koncepciója fizikai munkavállalóknak.',
      'Utazás+ Kiállítás, Szakmai Diáknap (2020): 3. hely a MUISZ 52 tagjának készített közös pavilonkoncepcióval. Szállodamenedzsment-szimuláció (2019): 1. hely háromfős csapatban.',
      'Előadó a HVG Állásbörzén (2024), employer branding témában, valamint „Karriertuning profilból” címmel az Európai Parlament megbízásából (2024).',
    ])+'</section>')
    o.append('<section class="sec"><h2>Nyelvtudás és eszközismeret</h2>'
      '<p>Magyar: anyanyelv; angol: C1; orosz: B2; horvát: A2.</p>'
      '<p>Meta Business Suite, Semrush, Windsor.ai, OptiMonk, WordPress, Elementor, Wix, Canva, Figma, Photoshop, CapCut, Google Workspace, Notion, Trello, Claude, ChatGPT.</p>'
      '<p>B kategóriás jogosítvány. Több mint 24 év néptánc, nemzetközi szereplések.</p></section>')
    o.append('</main></body></html>')
    return ''.join(o)

if __name__=='__main__':
    open(os.path.join(HERE,'ats_hu.html'),'w',encoding='utf-8').write(build())
    print('ok')
