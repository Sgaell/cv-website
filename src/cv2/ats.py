# ATS-optimised Professional CV (English) -> ats_en.html
# Single column, semantic HTML (h1/h2/h3/p/ul), static TrueType fonts, no letter-spacing,
# no tables, no icons, no images, contact details in the body. Rendered by render.js.
import html, os
HERE = os.path.dirname(os.path.abspath(__file__))

CSS = """
@font-face{font-family:'DMSansCV';src:url(fonts/DMSansCV-400.ttf);font-weight:400}
@font-face{font-family:'DMSansCV';src:url(fonts/DMSansCV-500.ttf);font-weight:500}
@font-face{font-family:'DMSansCV';src:url(fonts/DMSansCV-600.ttf);font-weight:600}
@font-face{font-family:'DMSansCV';src:url(fonts/DMSansCV-700.ttf);font-weight:700}
@font-face{font-family:'DMSansCV';src:url(fonts/DMSansCV-400Italic.ttf);font-weight:400;font-style:italic}
@page{size:A4;margin:11mm 15mm 10mm 15mm}
*{box-sizing:border-box}
html{font-family:'DMSansCV',Arial,sans-serif;color:#1C1C1E;font-size:9.05pt;line-height:1.35;-webkit-print-color-adjust:exact;font-variant-ligatures:none;font-feature-settings:'liga' 0,'clig' 0}
body{margin:0}
a{color:#1C1C1E;text-decoration:none;border-bottom:.6pt solid #D58A94}
h1{font-size:25pt;line-height:1.05;font-weight:700;margin:0}
.role{font-size:12pt;font-weight:600;margin:3pt 0 1pt;color:#1C1C1E}
.focus{font-size:9.4pt;color:#55555C;margin:0 0 7pt}
.contact{margin:0;padding:5pt 0 0;border-top:1.4pt solid #D58A94;font-size:8.9pt;line-height:1.5}
.contact .s{color:#9A9AA0}
.contact b{font-weight:600}
h2{font-size:10.2pt;font-weight:700;text-transform:uppercase;margin:8.5pt 0 3.5pt;padding-bottom:2.5pt;border-bottom:.7pt solid #C9C9CE;break-after:avoid}
h3{font-size:10pt;font-weight:700;margin:0;break-after:avoid}
p{margin:0 0 3pt}
ul{margin:2pt 0 0;padding-left:12pt}
li{margin:0 0 1.6pt;padding-left:1pt}
li::marker{color:#D58A94}
.job{margin:0 0 6pt}
.job .org{break-after:avoid}
li{break-inside:avoid}
.org{margin:1pt 0 1pt;color:#3A3A3F}
.org .d{font-weight:600;color:#1C1C1E}
.comp p{margin:0 0 2.6pt}
.comp b,.tools b{font-weight:600}
.edu{margin:0 0 5pt;break-inside:avoid}
.sec{break-inside:avoid}
.small{color:#55555C}
"""

def esc(s):  # allow simple inline markup we write ourselves
    return s

EN = dict(
  lang='en', file='Reka-Toth-Professional-CV-EN.pdf',
  title='Réka Tóth: Professional CV (Marketing & Project Manager)',
  name='Réka Tóth',
  role='Marketing &amp; Project Manager',
  focus='Digital Marketing | PR | Performance Marketing | Marketing Automation | Event Marketing',
  contact=[
    ('Location','Hungary. Open to remote work or Budapest, Székesfehérvár, Dunaújváros'),
    ('Email','<a href="mailto:w.tothreka@outlook.hu">w.tothreka@outlook.hu</a>'),
    ('Phone','<a href="tel:+36305291443">+36 30 529 1443</a>'),
    ('LinkedIn','<a href="https://www.linkedin.com/in/rekatoth11/">linkedin.com/in/rekatoth11</a>'),
    ('Portfolio','<a href="https://contentpoet.hu/">contentpoet.hu</a>'),
  ],
  h_sum='Professional Summary',
  summary='Marketing and project manager with six years of hands-on experience in digital marketing, content strategy and event marketing for 15+ brands. Connects marketing strategy with project management, marketing automation and AI solutions. Currently runs marketing for a group of rally and GPS-adventure brands and is building an own event management platform. Open to full-time or freelance roles in marketing, project management, sales, event management and creative work.',
  h_ach='Key Achievements',
  ach=[
    'Tripled website traffic (3x, year on year) for Dibook within four months by building the marketing system from scratch and a micro-influencer community; sales grew as well.',
    'Saved up to 25 hours per week on a single project by automating content production, email sorting, a sales bot, CRM workflows and event check-in.',
    'Managed the logistics of a 12-day offroad rally for 80 participants across 3 countries and 10 hotels; organised company days for 1,000+ guests.',
    'Reached a 100-day Pinterest target of 10,000 impressions in 20 days and finished the campaign at 310,000 impressions.',
  ],
  h_comp='Core Competencies',
  comp=[
    ('Marketing','Marketing Strategy, Digital Marketing, Public Relations (PR), Content Strategy, Social Media Management, Brand Management, Copywriting (English and Hungarian), Email Marketing, Influencer Marketing, Event Marketing'),
    ('Performance and data','Performance Marketing, PPC Campaign Management, Google Ads, Meta Ads, Google Analytics 4, Google Search Console, SEO, Data Analysis, Reporting Dashboards'),
    ('Technology and process','Marketing Automation, AI Solutions, AI Agents, Business Process Optimization, CRM Systems, No-code App Development, WordPress'),
    ('Management','Project Management, Event Management, Creative Direction, Business Development, Partnerships, Stakeholder and Supplier Coordination'),
  ],
  h_exp='Professional Experience',
  jobs=[
    ('PR and Marketing Manager','Legend Rally, Balkan Trophy, Wenna, Routon','Jul 2025 – Present',[
      'Lead PR, social media and content strategy for several rally and GPS-adventure brands; also work as assistant to the CEO.',
      'Built and run the brand websites balkantrophy.hu, grandgt.eu and wenna.hu on WordPress.',
      'Built one analytics dashboard for all WordPress sites (Analytics and Search Console, hourly refresh) and one content planning studio for all brands.',
      'Organised events for up to 200 people over two days and the logistics of a 12-day offroad rally.']),
    ('Founder','M Event Management (meventmanagement.eu)','Nov 2026 – Present',[
      'Designing an all-in-one event management platform for web and mobile (planning, registration, team, communication, GPS rally tools). Lead product, design and go-to-market; launch in spring 2027.']),
    ('Founder','Along (along.hu)','Jul 2026 – Present',[
      'Conceived and launched GPS-guided walking dates for couples in Budapest, running on the Routon app. Built the concept, brand identity, bilingual copy, routes, website and partnerships from zero, including bundles, gift codes and a wedding kit.']),
    ('Self-employed Marketing Specialist','Content Poet (own business)','2020 – Present',[
      'Own the full marketing chain from strategy to reporting for 15+ brands: content, campaigns, creatives, client communication and deadlines.',
      'Plan and run paid social (Meta Ads) and Google Ads campaigns, email marketing and conversion pop-ups.',
      'Built an own business management app (income, expenses, invoices, partners) and AI agents for specific business tasks.',
      'Clients include Weborigo (since Jan 2022), Zyntern (Aug 2024 – May 2025), Improwww Marketing Agency, Mark My Professor, Local Hero Tour (CIB Bank), Telemeteor, Albániamagyarul and MyFashion Debrecen.']),
    ('Executive Manager','Beasy Marketing Agency','Jan 2024 – May 2025',[
      'Ran the agency end to end: marketing, client work and day-to-day operations.']),
    ('Virtual Assistant','Remote','Apr 2022 – Dec 2023',[
      'Administration, digital marketing and client support for remote clients.']),
    ('Junior Marketing Manager','Corvinus Innovation Research Centre','2021',[
      'Online and offline marketing and reporting for the research centre and a nationwide entrepreneurship competition.']),
    ('Event Organiser','City of Székesfehérvár, official events team','Jul 2018 – Jan 2020',[
      'Organised city events and events at MOL Aréna Sóstó stadium, including company days for 1,000+ guests, executive gatherings and workshops.',
      'Organised the first Videostreamer Day in Székesfehérvár.']),
    ('Marketing Lead, then HR (student organisation)','Corvinus Tourism Club','Oct 2018 – 2022',[
      'Led marketing for two years: an on-campus guerrilla campaign doubled membership. Then moved to HR (onboarding).']),
  ],
  h_edu='Education',
  edu=[
    ('BA in Slavic Studies (Russian major, Croatian minor)','Eötvös Loránd University (ELTE), Budapest','2020 – 2024','Member of the Eötvös József Collegium, ELTE’s elite college (the only applicant admitted out of 30). CEEPUS+ scholarship semester at the University of Zagreb, 2022.'),
    ('BSc in Tourism and Catering','Corvinus University of Budapest','2018 – 2023','Specialisation: event organising and tourism marketing.'),
  ],
  h_aw='Awards and Public Speaking',
  aw=[
    'Most Creative Product Development award, Zyntern competition: a swipe-based job app for blue-collar workers.',
    '3rd place, Student Professional Day, 2020 Utazás+ Kiállítás (travel expo): joint pavilion concept for the 52 members of MUISZ.',
    'Winner, hotel management simulation competition (team of 3, Hotel Karos Spa), Nov 2019.',
  ],
  h_sp='Public Speaking',
  sp=[
    'Speaker on employer branding, HVG Állásbörze job fair, Nov 2024.',
    '„Karriertuning profilból” career talk commissioned by the European Parliament, Dec 2024.',
  ],
  h_lang='Languages',
  lang_line='Hungarian (native), English (C1), Russian (B2), Croatian (A2)',
  h_tools='Technical Skills',
  tools=[
    ('Advertising, analytics and email','Google Ads, Meta Business Suite, Google Analytics 4, Google Search Console, Semrush, Windsor.ai, Brevo, MailerLite, ActiveCampaign, OptiMonk'),
    ('Web, design and productivity','WordPress, Elementor, Wix, Canva, Figma, Photoshop, CapCut, Google Workspace, Notion, Trello, Claude, ChatGPT'),
  ],
  h_add='Additional Information',
  add=[
    'Driving licence: category B.',
    'Hungarian folk dancer for 24+ years; represented Hungary abroad (Zakopane 2017, 52 countries; Paralia, Greece 2018).',
  ],
  subject='Professional CV of Réka Tóth, marketing and project manager: digital marketing, performance marketing, marketing automation, AI solutions, project and event management.',
  keywords='Réka Tóth, CV, resume, marketing manager, project manager, marketing strategy, digital marketing, performance marketing, PPC campaign management, Meta Ads, Google Ads, social media management, content strategy, brand management, marketing automation, AI solutions, business process optimization, CRM systems, project management, data analysis, creative direction, business development, event marketing, Budapest, Hungary',
)

HU = dict(
  lang='hu', file='Toth-Reka-Oneletrajz-HU.pdf',
  title='Tóth Réka: szakmai önéletrajz (marketing- és projektmenedzser)',
  name='Tóth Réka',
  role='Marketing- és projektmenedzser',
  focus='Digitális marketing | PR | Performance marketing | Marketingautomatizáció | Rendezvénymarketing',
  contact=[
    ('Munkavégzés helye','Magyarország. Távmunka, illetve Budapest, Székesfehérvár, Dunaújváros'),
    ('E-mail','<a href="mailto:w.tothreka@outlook.hu">w.tothreka@outlook.hu</a>'),
    ('Telefon','<a href="tel:+36305291443">+36 30 529 1443</a>'),
    ('LinkedIn','<a href="https://www.linkedin.com/in/rekatoth11/">linkedin.com/in/rekatoth11</a>'),
    ('Portfólió','<a href="https://contentpoet.hu/">contentpoet.hu</a>'),
  ],
  h_sum='Szakmai összefoglaló',
  summary='Marketing- és projektmenedzser vagyok, hatéves gyakorlati tapasztalattal a digitális marketing, a tartalomstratégia és a rendezvénymarketing területén, több mint 15 márkánál. A marketingstratégiát összekötöm a projektmenedzsmenttel, a marketingautomatizációval és az AI-megoldásokkal. Jelenleg rali- és GPS-kalandmárkák csoportjának marketingjét vezetem, és saját rendezvényszervező platformot építek. Teljes munkaidős vagy szabadúszó lehetőséget keresek marketing, projektmenedzsment, értékesítés, rendezvényszervezés vagy kreatív munka területén.',
  h_ach='Kiemelt eredmények',
  ach=[
    'Négy hónap alatt megháromszoroztam (3×, éves összevetésben) a Dibook weboldalának forgalmát: a nulláról felépítettem a marketingrendszert és egy mikroinfluenszer-közösséget, az eladások is nőttek.',
    'Akár heti 25 munkaórát takarítottam meg egyetlen projekten a tartalomgyártás, az e-mailek szortírozása, egy értékesítési bot, a CRM-folyamatok és a rendezvényes beléptetés automatizálásával.',
    'Egy 12 napos offroad rali logisztikáját vezettem 80 résztvevővel, 3 országban és 10 szállodában; 1000+ vendéges céges napokat szerveztem.',
    'Egy Pinterest-kampány 100 napos, 10&nbsp;000 megjelenéses célját 20 nap alatt teljesítettem, a kampányt 310&nbsp;000 megjelenéssel zártam.',
  ],
  h_comp='Kompetenciák',
  comp=[
    ('Marketing','marketingstratégia, digitális marketing, PR, tartalomstratégia, közösségimédia-menedzsment, márkaépítés, szövegírás (magyarul és angolul), e-mail-marketing, influenszermarketing, rendezvénymarketing'),
    ('Performance és adatok','performance marketing, PPC-kampánymenedzsment, Google Ads, Meta Ads, Google Analytics 4, Google Search Console, SEO, adatelemzés, riportdashboardok'),
    ('Technológia és folyamatok','marketingautomatizáció, AI-megoldások, AI-ügynökök, üzleti folyamatok optimalizálása, CRM-rendszerek, no-code alkalmazásfejlesztés, WordPress'),
    ('Menedzsment','projektmenedzsment, rendezvényszervezés, kreatív irányítás, üzletfejlesztés, partnerkapcsolatok, kapcsolattartás az érintettekkel és a beszállítókkal'),
  ],
  h_exp='Szakmai tapasztalat',
  jobs=[
    ('PR- és marketingmenedzser','Legend Rally, Balkan Trophy, Wenna, Routon','2025. július – jelenleg',[
      'Több rali- és GPS-kalandmárka PR-, közösségimédia- és tartalomstratégiáját vezetem, emellett az ügyvezető asszisztenseként is dolgozom.',
      'Felépítettem és üzemeltetem a balkantrophy.hu, a grandgt.eu és a wenna.hu márkaoldalt WordPressen.',
      'Közös analitikai dashboardot készítettem az összes WordPress-oldalhoz (Analytics és Search Console, óránkénti frissítéssel), és egy közös tartalomtervező felületet az összes márkának.',
      'Legfeljebb 200 fős, kétnapos rendezvényeket szerveztem, és egy 12 napos offroad rali logisztikáját vezettem.']),
    ('Alapító','M Event Management (meventmanagement.eu)','2026. november – jelenleg',[
      'All-in-one rendezvényszervező platformot tervezek webre és mobilra (tervezés, regisztráció, csapat, kommunikáció, GPS-es raliesközök). Én vezetem a terméket, a designt és a piacra lépést; az indulás 2027 tavaszán várható.']),
    ('Alapító','Along (along.hu)','2026. július – jelenleg',[
      'Kitaláltam és elindítottam a GPS-es páros sétarandevúkat Budapesten, amelyek a Routon alkalmazásban futnak. A nulláról építettem fel a koncepciót, az arculatot, a kétnyelvű szövegeket, az útvonalakat, a weboldalt és a partnerkapcsolatokat, a csomagajánlatokkal, ajándékkódokkal és esküvői csomaggal együtt.']),
    ('Önálló marketingszakember (egyéni vállalkozó)','Content Poet (saját vállalkozás)','2020 – jelenleg',[
      'Több mint 15 márkánál viszem a teljes marketingfolyamatot a stratégiától a riportig: tartalom, kampányok, kreatívok, ügyfélkommunikáció és határidők.',
      'Fizetett közösségi (Meta Ads) és Google Ads-kampányokat, e-mail-marketinget és konverziós pop-upokat tervezek és futtatok.',
      'Saját vállalkozásirányítási alkalmazást építettem (bevételek, kiadások, számlák, partnerek), valamint AI-ügynököket konkrét üzleti feladatokra.',
      'Ügyfeleim többek között: Weborigo (2022 januárja óta), Zyntern (2024. augusztus – 2025. május), Improwww Marketing Agency, Mark My Professor, Local Hero Tour (CIB Bank), Telemeteor, Albániamagyarul és MyFashion Debrecen.']),
    ('Executive Manager (ügynökségvezető)','Beasy Marketing Agency','2024. január – 2025. május',[
      'Teljes egészében én vittem az ügynökséget: marketing, ügyfélmunka és a napi működés.']),
    ('Virtuális asszisztens','Távmunka','2022. április – 2023. december',[
      'Adminisztráció, digitális marketing és ügyféltámogatás távoli ügyfeleknek.']),
    ('Junior marketingmenedzser','Corvinus Innovációs Kutatóközpont','2021',[
      'Online és offline marketing, valamint riportok a kutatóközpontnak és egy országos vállalkozói versenynek.']),
    ('Rendezvényszervező','Székesfehérvár városa, hivatalos rendezvényszervező csapat','2018. július – 2020. január',[
      'Városi rendezvényeket és a MOL Aréna Sóstó stadion rendezvényeit szerveztem, köztük 1000+ vendéges céges napokat, vezetői találkozókat és workshopokat.',
      'Megszerveztem az első székesfehérvári Videostreamer Napot.']),
    ('Marketingvezető, majd HR (hallgatói szervezet)','Corvinus Tourism Club','2018. október – 2022',[
      'Két évig vezettem a marketinget: egy egyetemi gerillakampánnyal megdupláztuk a taglétszámot. Ezután HR-területre váltottam (onboarding).']),
  ],
  h_edu='Tanulmányok',
  edu=[
    ('BA, szlavisztika (orosz szak, horvát minor)','Eötvös Loránd Tudományegyetem (ELTE), Budapest','2020 – 2024','Az Eötvös József Collegium, az ELTE elitkollégiumának tagja (30 jelentkezőből egyedül engem vettek fel). CEEPUS+ ösztöndíjas félév a Zágrábi Egyetemen, 2022.'),
    ('BSc, turizmus-vendéglátás','Budapesti Corvinus Egyetem','2018 – 2023','Szakirány: rendezvényszervezés és turisztikai marketing.'),
  ],
  h_aw='Díjak és előadások',
  aw=[
    'Legkreatívabb termékfejlesztés díja, Zyntern-verseny: swipe-alapú álláskereső alkalmazás fizikai munkavállalóknak.',
    '3. hely, Szakmai Diáknap, Utazás+ Kiállítás 2020: közös pavilonkoncepció a MUISZ 52 tagjának.',
    '1. hely, szállodamenedzsment-szimulációs verseny (3 fős csapat, Hotel Karos Spa), 2019. november.',
  ],
  h_sp='Előadások',
  sp=[
    'Előadó (employer branding), HVG Állásbörze, 2024. november.',
    '„Karriertuning profilból”: karrierelőadás az Európai Parlament megbízásából, 2024. december.',
  ],
  h_lang='Nyelvtudás',
  lang_line='magyar (anyanyelv), angol (C1), orosz (B2), horvát (A2)',
  h_tools='Szoftverismeret',
  tools=[
    ('Hirdetés, analitika és e-mail','Google Ads, Meta Business Suite, Google Analytics 4, Google Search Console, Semrush, Windsor.ai, Brevo, MailerLite, ActiveCampaign, OptiMonk'),
    ('Web, design és produktivitás','WordPress, Elementor, Wix, Canva, Figma, Photoshop, CapCut, Google Workspace, Notion, Trello, Claude, ChatGPT'),
  ],
  h_add='Egyéb információk',
  add=[
    'Jogosítvány: B kategória.',
    'Több mint 24 év magyar néptánc; külföldön is képviseltem Magyarországot (Zakopane 2017, 52 ország; Paralia, Görögország 2018).',
  ],
  subject='Tóth Réka marketing- és projektmenedzser szakmai önéletrajza: digitális marketing, performance marketing, marketingautomatizáció, AI-megoldások, projekt- és rendezvényszervezés.',
  keywords='Tóth Réka, önéletrajz, CV, marketingmenedzser, projektmenedzser, marketingstratégia, digitális marketing, performance marketing, PPC, Meta Ads, Google Ads, közösségimédia-menedzsment, tartalomstratégia, márkaépítés, PR, marketingautomatizáció, AI-megoldások, folyamatoptimalizálás, CRM, projektmenedzsment, adatelemzés, kreatív irányítás, üzletfejlesztés, rendezvényszervezés, rendezvénymarketing, Budapest, Székesfehérvár',
)

def build(L):
    o=[f'<!DOCTYPE html><html lang="{L["lang"]}"><head><meta charset="utf-8"><title>{L["title"]}</title>',
       f'<meta name="author" content="{L["name"]}"><meta name="description" content="{html.escape(L["subject"])}"><meta name="keywords" content="{html.escape(L["keywords"])}">',
       f'<style>{CSS}</style></head><body><main>']
    o.append(f'<header><h1>{L["name"]}</h1><p class="role">{L["role"]}</p><p class="focus">{L["focus"]}</p>')
    c=L['contact'];o.append('<p class="contact">'+f'<b>{c[0][0]}:</b> {c[0][1]}<br>'+' <span class="s">|</span> '.join(f'<b>{k}:</b> {v}' for k,v in c[1:])+'</p></header>')
    o.append(f'<section class="sec"><h2>{L["h_sum"]}</h2><p>{L["summary"]}</p></section>')
    o.append(f'<section class="sec"><h2>{L["h_ach"]}</h2><ul>'+''.join(f'<li>{a}</li>' for a in L['ach'])+'</ul></section>')
    o.append(f'<section class="sec comp"><h2>{L["h_comp"]}</h2>'+''.join(f'<p><b>{k}:</b> {v}</p>' for k,v in L['comp'])+'</section>')
    o.append(f'<section><h2>{L["h_exp"]}</h2>')
    for t,org,d,bul in L['jobs']:
        o.append(f'<article class="job"><h3>{t}</h3><p class="org">{org} | <span class="d">{d}</span></p>'+(('<ul>'+''.join(f'<li>{b}</li>' for b in bul)+'</ul>') if bul else '')+'</article>')
    o.append('</section>')
    o.append(f'<section><h2>{L["h_edu"]}</h2>')
    for t,org,d,n in L['edu']:
        o.append(f'<article class="edu"><h3>{t}</h3><p class="org">{org} | <span class="d">{d}</span></p>'+(f'<p class="small">{n}</p>' if n else '')+'</article>')
    o.append('</section>')
    o.append(f'<section class="sec"><h2>{L["h_aw"]}</h2><ul>'+''.join(f'<li>{a}</li>' for a in L['aw']+L['sp'])+'</ul></section>')
    o.append(f'<section class="sec"><h2>{L["h_lang"]}</h2><p>{L["lang_line"]}</p></section>')
    o.append(f'<section class="sec tools"><h2>{L["h_tools"]}</h2>'+''.join(f'<p><b>{k}:</b> {v}</p>' for k,v in L['tools'])+'</section>')
    o.append(f'<section class="sec"><h2>{L["h_add"]}</h2><ul>'+''.join(f'<li>{a}</li>' for a in L['add'])+'</ul></section>')
    o.append('</main></body></html>')
    return ''.join(o)

if __name__=='__main__':
    for L in (EN, HU):
        open(os.path.join(HERE,f'ats_{L["lang"]}.html'),'w',encoding='utf-8').write(build(L))
    print('ok')
