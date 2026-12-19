# Copy for the Extended Portfolio (Hungarian). Text: Réka's own rewrite (2026-12-19, "Toth-Reka-Portfolio-HU-atirt-szoveg.docx").
# Theme: Szerencsejáték Zrt. green (#95D12A, from szerencsejatek.hu) + their navy (#2A2E3F); justified text; contentpoet.hu highlighted.
GREEN, GREEN_D, NAVY, LIME_L = '#95D12A', '#4E7A0B', '#2A2E3F', '#E6F4CC'

HU = dict(
  lang='hu', title='Tóth Réka: portfólió', name='Tóth Réka', pf='Portfólió',
  cover_aria='Borító', contents='Tartalom',
  name_cover='Tóth <br>Réka',
  tagline='A kreatív ötlettől a mérhető eredményig.',
  role='Marketing- és projektmenedzser',
  photo_alt='Tóth Réka portréja',
  chapters=['Szakmai profil','Karrier','Növekedés és eredmények','Rendezvények és projektek','Technológia és automatizáció','Saját termékek és kreatív munka','Végzettség és szakmai elismerések','Ismerj meg közelebbről'],
  pin_n1='10&nbsp;000', pin_n2='310&nbsp;000', h25_unit=' ó',
  theme=[
    ('--rose:#D58A94;--roseD:#A9505D;--teal:#2BB5A8;--tealD:#17796F', f'--rose:{GREEN};--roseD:{GREEN_D};--teal:{NAVY};--tealD:{NAVY}'),
    ('--mint:#A8E6CF', f'--mint:{LIME_L}'),
    ('width:100%;background:var(--teal)','width:100%;background:var(--rose)'),
    ('#D58A94', GREEN), ('#2BB5A8', NAVY),
  ],
  css_extra=f"""
.in p,.in li,.in .int span,.in .cs span,.in .toolkit span,.in .look span,.in .figs span{{text-align:justify;text-align-last:left;hyphens:auto;-webkit-hyphens:auto}}
.in p.lede,.pull p,.in .cap,.in .figs span,.in .cs span,.in .toolkit span,.in .ev-list p{{text-align:left;hyphens:manual}}
.pos-top .lede{{font-size:15.5pt;line-height:1.18}}
.venn{{margin-top:8mm}} .pull{{margin-top:8mm}} .look{{margin-top:7mm}}
.in span.nw,.in .cs span.nw,.in .toolkit span.nw,.in .int span.nw{{display:inline;white-space:nowrap}}
.role-i{{padding:1.7mm 0}} .roles{{margin-top:7mm}}
.cover .top span:last-child{{background:{GREEN};color:#fff;font-weight:700;padding:1mm 3.2mm;border-radius:99px}}
.foot span:first-child{{background:{GREEN};color:#fff;font-weight:700;padding:.3mm 2.4mm;border-radius:99px}}
.cta li a[href="https://contentpoet.hu/"]{{background:{GREEN};color:#fff;font-weight:700;padding:.3mm 2.4mm;border-radius:99px;border:0}}
""",

  p2=dict(
    h1='Kreatív gondolkodás, <span class="s">üzleti szemlélet</span>',
    lede='A marketingben azt szeretem a legjobban, hogy egyszerre kell megérteni az embereket, jó kérdéseket feltenni, és az ötletekből működő megoldásokat építeni.',
    about=[
      '2020 óta 25 márka kommunikációján és kampányain dolgoztam. A kreatív munkát adatokkal, a stratégiát gyakorlati megvalósítással kapcsolom össze. A rendezvényszervezői tapasztalatomnak köszönhetően komplex projektekben is jól átlátom, kinek mire van szüksége, és hogyan illeszkednek egymáshoz a feladatok. Az utóbbi években AI-megoldásokkal és automatizációval bővítettem ezt a tudást.',
    ],
    pull='Ha valamit kétszer kézzel csinálok meg, harmadszorra rendszert építek rá.',
    core1='EGY', core2='PROFIL',
    vlabels=['1','2','3','4','5','6'],
    h2='Ahogyan értéket teremtek',
    ints=[
      ('Marketing és üzleti stratégia','A márkacéloktól a kampányokon át az eredmények értékeléséig.'),
      ('MarTech és AI','Valós üzleti igényekre épített AI agentek, alkalmazások és dashboardok.'),
      ('Kreativitás és kommunikáció','Márkák, vizuális koncepciók és olyan tartalmak, amelyek a megfelelő embereket szólítják meg.'),
      ('Performance marketing és analytics','3× weboldalforgalom a DiBooknál, 310&nbsp;000 organikus Pinterest-megjelenés.'),
      ('Projektmenedzsment és hatékonyság','Összehangolt feladatok és egyszerűbb munkafolyamatok, akár heti 25 óra megtakarítással egy projekten.'),
      ('Product thinking','Saját termékek fejlesztése, az ötlettől a márkán és designon át a piacra lépésig.'),
    ],
    look=[('Munkavégzés','Teljes munkaidős pozíció vagy projektalapú együttműködés.'),('Célpozíció','CRM kampánymenedzser: CRM, e-mail marketing, marketing automation és analytics.'),('Helyszín','Budapest, Székesfehérvár, Dunaújváros vagy távmunka.')],
    figs=[('6','év marketingtapasztalat'),('25','márka, amelynek marketingjén dolgoztam'),('3×','weboldalforgalom a DiBooknál, négy hónap alatt, éves összevetésben'),('25 ó','akár ennyi heti megtakarítás egyetlen projekten'),('1000+','résztvevő a szervezésünkben megvalósult céges eseményeken'),('4','nyelv: magyar, angol, orosz és horvát (különböző szinteken)')],
  ),

  p3=dict(
    h1='Pályám, <span class="s">egy pillantással</span>',
    lede='A rendezvényvilágból érkeztem a marketingbe. Két egyetemi képzést végeztem részben párhuzamosan: közben ügyfélprojekteken dolgoztam, majd a marketing mellé a digitális termékfejlesztés és az automatizáció is megérkezett.',
    now='Most',
    lanes=[('Munka','alkalmazottként',2),('Saját projektek','2020 óta',23),('Tanulmányok','részben párhuzamosan',39)],
    bars=[
      (2018.5,2020.05,2,'#F7D070','Rendezvények',False),
      (2020.09,2020.95,2,'#A8E6CF','OKTONDI',False),
      (2021.0,2021.95,2,'#F6B48F','Kutatás',False),
      (2022.25,2024.72,9,'#B9A4F2','Virtuális asszisztens',False),
      (2024.0,2025.4,2,'#9FD3E6','Beasy',False),
      (2025.5,2026.95,2,'#D58A94','PR és marketing',False),
      (2020.0,2026.95,23,'#D58A94','Content Poet: önálló marketingszakember, 25 márka',False),
      (2026.5,2026.95,30,'#2BB5A8','Along','L'),
      (2026.83,2026.95,16,'#1C1C1E','M Event Management','L'),
      (2018.7,2023.5,39,'#A8E6CF','BSc Turizmus-vendéglátás · Corvinus',False),
      (2018.79,2022.5,53,'#F6B48F','Corvinus Tourism Club',False),
      (2020.67,2024.5,46,'#B9A4F2','BA Szlavisztika · ELTE',False),
      (2022.16,2022.66,60,'#9FD3E6','CEEPUS+ Zágráb','R'),
    ],
    pins=[],
    h2='Szakmai állomások',
    roles=[
      ('2025. július – jelenleg','PR &amp; Marketing Manager és a CEO személyi asszisztense · Intercontinental Management Kft.','Almárkák: Legend Rally, Balkan Trophy, The Grand GT, Wenna, Routon. Hírlevélrendszer, kampányok, weboldalak, CEO-asszisztencia, nemzetközi rallyk.'),
      ('2026. november – jelenleg','Alapító · M Event Management','All-in-one webes és mobilplatform rendezvényekhez: product strategy, design és go-to-market. Tervezett indulás: 2027 tavasza.'),
      ('2026. július – jelenleg','Alapító · Along','GPS-alapú randiélmények Budapesten. A koncepciótól a kommunikáción és weboldalon át a termékcsomagokig.'),
      ('2020 – jelenleg','Önálló marketingszakember · Content Poet','E-mail marketing, landing page-ek, Meta és Google Ads, AI agentek; ügyfélprojektek 25 márkánál.'),
      ('2024. január – 2025. május','Executive Manager · Beasy Marketing Agency','Az ügynökség napi működése és marketingje: ügyfélkampányok, feladatok és határidők koordinálása, kivitelezés.'),
      ('2022. április – 2024. szeptember','Virtuális asszisztens','Távoli ügyfeleim napi adminisztrációja, digitális marketingje és ügyfélkommunikációja.'),
      ('2021','Junior marketingmenedzser · Corvinus Innovációs Kutatóközpont','Online és offline kommunikáció, marketinganyagok, riportok és egy országos vállalkozói verseny marketingje.'),
      ('2020','Marketing · OKTONDI','A rendezvények leállása után a marketingben folytattam a szakmai pályámat.'),
      ('2018. július – 2020. január','Rendezvényszervező · Székesfehérvár városa','Városi események, stadionrendezvények, workshopok és 1000+ fős céges napok szervezése.'),
      ('2018. október – 2022','Marketingvezető, majd HR · Corvinus Tourism Club','Két év marketingvezetés; egyetemi gerillakampányunk megduplázta a taglétszámot. Később az onboardinggal foglalkoztam.'),
    ],
  ),

  p4=dict(
    h1='A stratégia <span class="s">számokban</span>',
    lede='A jó ötlet szerintem nem az, amelyik csak jól hangzik. Attól lesz igazán értékes, ha a megfelelő embereket éri el, és mérhetően hozzájárul a célhoz.',
    l_c='Kihívás', l_d='Saját hozzájárulás', l_r='Eredmény',
    dib_vk='Weboldalforgalom, éves összevetésben', dib_b1='Az előző év azonos négy hónapja', dib_b2='A marketingtevékenység négy hónapja', dib_note='Index: előző évi forgalom = 1×.',
    pin_vk='Organikus Pinterest-megjelenések', pin_t='Cél', pin_f='Eredmény', pin_dk='Cél teljesítve a 100 napos időkereten belül', pin_d20='20. nap: cél teljesítve', pin_d100='100. nap',
    esa_vk='Kommunikációs terv', esa_v='Az Európai Űrügynökség (ESA) számára készített és átadott kommunikációs terv.',
    cases=[
      ('dib','Esettanulmány · E-könyv-platform','DiBook – a marketingrendszer felépítése','Az e-könyv-platformnak növelnie kellett az eladásait, miközben még nem rendelkezett saját marketingcsapattal.','A nulláról építettem fel a tartalomrendszert és a micro-influencer közösséget, hogy a könyvek körül aktívabb kommunikáció alakuljon ki.','Négy hónap alatt az előző év azonos időszakához képest háromszorosára nőtt a weboldalforgalom. Az eladások is növekedtek.'),
      ('pin','Kísérlet · Organikus elérés','Pinterest – 31-szeres eredmény a célhoz képest','10&nbsp;000 organikus megjelenés elérése 100 nap alatt.','Pinterestre szabott tartalmi kísérlet megtervezése és végigvitele.','A kitűzött célt már 20 nap alatt elértem. A kampány 310&nbsp;000 megjelenéssel zárult, a cél 31-szeresével.'),
      ('esa','Stratégia · Közszféra','ESA – kommunikáció a STEM-pályák népszerűsítésére','Hogyan lehet megszólítani a továbbtanulás előtt álló középiskolás lányokat, és közelebb hozni hozzájuk a természettudományos és műszaki pályákat?','Célcsoporthoz igazított kommunikációs terv kidolgozása, iskolalátogatásokat is magában foglaló koncepcióval.','Az Európai Űrügynökség (ESA) számára készített és átadott kommunikációs terv.'),
    ],
    tk_h='Marketingeszköztár', tk_p='<b>Csatornák</b>Organic és paid social, valamint owned és earned media összehangolása.',
    tk=[('CRM és konverzió','Hírlevélrendszerek, e-mail marketing, customer segmentation, A/B testing, landing page-ek, OptiMonk pop-upok; Google Ads és Meta Ads.'),('Mérés','GA4, Search Console, Semrush, Windsor.ai; közös dashboard és rendszeres riportálás.')],
  ),

  p5=dict(
    h1='A tervezőasztaltól <span class="s">a helyszínig</span>',
    lede='Egy rendezvényen rengeteg apró részletnek kell a megfelelő pillanatban találkoznia. Szeretem azokat a projekteket, amelyek egyszerre igényelnek precíz tervezést, gyors döntéseket és jó együttműködést.',
    rb_k='Rally-logisztika', rb_h='12 napos nemzetközi offroad rally',
    rb=[('12','nap'),('80','résztvevő'),('3','ország'),('10','szálloda')],
    rb_p='Egyeztetek a szállodákkal és a helyszínekkel, összehangolom a programokat, útvonalakat és a résztvevők tájékoztatását, valamint tolmácsolok.',
    photos=[('lrbg.jpg','Raliautó füstben egy versenyen','Legend Rally – a helyszínen'),('ny2.jpg','Piros terepjáró sáros pályán','Offroad szakasz'),('lan2.jpg','Balkan Trophy 2026 nyakpántok és kitűzők','Balkan Trophy 2026 – kitűzők')],
    list=[
      ('#F7D070','1000+','Résztvevő','Székesfehérvár hivatalos rendezvénycsapatában városi események, a MOL Aréna Sóstó rendezvényei, nagyvállalati napok, vezetői találkozók és workshopok szervezésén dolgoztam (2018–2020).'),
      ('#D58A94','10–12','Napos nemzetközi rallyk','2–3 országot érintő rallyk szervezése, valamint akár 200 fős, kétnapos rendezvények a regisztrációtól a lebonyolításig.'),
      ('#2BB5A8','1.','Első Videostreamer Nap','Én szerveztem meg Székesfehérvár első ilyen rendezvényét.'),
    ],
    strip=[('tr0.jpg','Piros terepjáró sziklás hegyi úton','067-es autó'),('tr5.jpg','Hajtűkanyarok Észak-Macedóniában','Hajtűkanyarok, Észak-Macedónia'),('ohr.jpg','Naplemente az Ohridi-tó felett','Ohridi-tó'),('ny1.jpg','Terepjáró egy rali rajtkapujánál','Nyíregyházi rajt')],
  ),

  p6=dict(
    h1='Több idő az <span class="s">értékteremtő munkára</span>',
    lede='Nem önmagáért használom a technológiát. Először azt nézem meg, hol akad el a munka, és csak utána választok eszközt. AI agenteket, automatizációkat és egyedi felületeket építek olyan feladatokra, amelyek ma több időt visznek el, mint amennyit kellene.',
    h25='akár ennyi heti megtakarítás egyetlen projekten', auto_k='Automatizált területek',
    auto=['CRM- és sales-folyamatok','E-mailek szortírozása','Tartalomgyártás','Rendezvénybeléptetés'],
    fl_h='Széttagolt folyamatok helyett közös rendszer', before='Előtte',
    flows=[
      (['GA4','Search Console','1. oldal','2. oldal','3. oldal'],'Analytics','Az összes kezelt WordPress-oldal adatai egy helyen: GA4 és Search Console, óránkénti frissítéssel.'),
      (['Instagram','Facebook','TikTok','A márka','B márka'],'Tartalomtervezés','A márkák Instagram-, Facebook- és TikTok-profiljainak közös tartalomtervező felülete.'),
      (['Regisztráció','Táblázatok','E-mailek','Beléptetés','Itiner'],'Rendezvényszervezés','Az M fejlesztés alatt álló platformban tervezés, regisztráció, csapatmunka, kommunikáció és GPS-es rally-eszközök kerülnek egy helyre.'),
      (['Bevételek','Kiadások','Számlák','Partnerek','Üzenetek'],'Vállalkozásirányítás','Saját alkalmazás a bevételek, kiadások, számlák, partnerek és kommunikáció átlátható kezelésére.'),
    ],
    st_h='Így közelítek meg egy problémát',
    steps=[('Megértem','Az üzleti cél, a felhasználó és a munkafolyamat megismerése.'),('Feltérképezem','A felesleges lépések, ismétlődő feladatok és időveszteségek azonosítása.'),('Megtervezem','A legegyszerűbb megfelelő megoldás kiválasztása: jobb folyamat, automatizáció, AI vagy egyedi alkalmazás.'),('Bevezetem és finomítom','Tesztelés, visszajelzések és mérés, majd a megoldás továbbfejlesztése.')],
    ai3=[('AI agentek','Célzott üzleti feladatok, például e-mail-rendszerezés és értékesítési támogatás.'),('Egyedi eszközök és CRM','A meglévő munkafolyamatokhoz illeszkedő no-code alkalmazások és CRM-megoldások.'),('Terméktervezés','UX, beléptetés, részfeladatok és itinerek rendezvényszervezői tapasztalatra építve.')],
    motto='Kevesebb ismétlődő feladat, több tér a kreatív munkának.',
    motto_p='Az automatizáció számomra azt jelenti, hogy a csapat a figyelmét oda fordíthatja, ahol valóban értéket teremt.',
  ),

  p7=dict(
    h1='Az ötlettől <span class="s">a megvalósításig</span>',
    al_h='Along – GPS-alapú randiélmények',
    al_k='Saját ötletem · 2026 júliusa óta', al_alt1='Along márkavizuál: Mikor beszélgettél utoljára olyat, ami veled maradt?', al_alt2='Along közösségi karusszel egy sétarandevús kérdéssel',
    al_p='Az Alongot azért hoztam létre, hogy a párok a város felfedezése közben egymásra is újra kíváncsiak legyenek. A Routon alkalmazásban elérhető budapesti séták GPS-pontjai beszélgetésindító kérdéseket rejtenek.</p><p>Saját hozzájárulásom: a koncepció, az arculat, a tone of voice, a kétnyelvű tartalmak, az útvonalak, a weboldal, a partnerkapcsolatok, a termékcsomagok és az esküvői ajánlat felépítése.',
    m_h='M Event Management – rendezvénycsapatok digitális munkatere',
    m_mk='Modulok', m_mods=['Tervezés','Regisztráció','Csapat','Kommunikáció','Rendezvénynap','Rally-eszközök (GPS)'],
    m_k='Saját termékem · tervezett indulás: 2027 tavasza',
    m_p='Rendezvényszervezőként megtapasztaltam, milyen nehéz több táblázat, kommunikációs csatorna és különálló eszköz között dolgozni. Az M erre a problémára készül megoldást adni: a tervezéstől és regisztrációtól a csapatszervezésig és a rendezvénynapig.</p><p>Saját hozzájárulásom: product strategy, design és go-to-market tervezése. Fejlesztés alatt.',
    cp_k='Saját vállalkozásom · 2020 óta', cp_h='Önálló marketingszakmai vállalkozás',
    cp_p='2020 óta 25 márka marketingjén dolgozom. Stratégiát tervezek, tartalmat készítek, kreatív anyagokat és kampányokat építek, majd az eredményeket is elemzem. Válogatott együttműködések: DiBook, Weborigo (2022 óta), Zyntern, Improwww Marketing Agency, Mark My Professor, Local Hero Tour, Telemeteor, Albániamagyarul és MyFashion Debrecen.',
    cw_h='Válogatott kreatív munkák',
    cw=[
      ('tm1.jpg','Telemeteor eSIM Instagram-story','Telemeteor eSIM','14 részes Instagram Story-sorozat'),
      ('rt1.jpg','Kiskunsági Kaland raliplakát','Kiskunsági Kaland','OnRoad rally, kampánykreatív (2026)'),
      ('dv1.jpg','Da Vinci Decoded rendezvényplakát','Da Vinci Decoded','Rendezvénykoncepció és kampány'),
      ('dib.jpg','DiBook TikTok-vizuál egy e-könyvhöz','DiBook','E-könyv-promóció TikTokra'),
      ('myf.jpg','MyFashion téli kollekció hirdetés','MyFashion','Téli kollekció hirdetési kreatívja'),
    ],
    web_k='Általam épített weboldalak',
  ),

  p8=dict(
    h1='Végzettség és <span class="s">szakmai elismerések</span>',
    ed_h='Tanulmányok',
    ed=[
      ('2020 – 2024','BA, szlavisztika – ELTE','Orosz szak, horvát minor. Az Eötvös József Collegium tagja lettem: 30 jelentkező közül egyedüliként nyertem felvételt.'),
      ('2022','CEEPUS+ ösztöndíj – Zágrábi Egyetem','Egy félév Horvátországban.'),
      ('2018 – 2023','BSc, turizmus-vendéglátás – Budapesti Corvinus Egyetem','Rendezvényszervezés és turisztikai marketing szakirány. A két egyetemi képzést részben párhuzamosan végeztem.'),
    ],
    aw_h='Díjak',
    aw=[('#1','<b>Legkreatívabb termékfejlesztés, Zyntern-verseny.</b> Swipe-alapú álláskereső alkalmazás koncepciója fizikai munkavállalóknak.'),('#3','<b>3. hely, Szakmai Diáknap, Utazás+ Kiállítás, 2020.</b> Közös pavilonkoncepció a MUISZ 52 tagjának.'),('#1','<b>1. hely, szállodamenedzsment-szimuláció, 2019.</b> Háromfős csapat, Hotel Karos Spa; a verseny után a szálloda vezérigazgatója workshopot tartott a klubunknak.')],
    sp_h='Előadások', sp_alt='Tóth Réka előadást tart a HVG Állásbörzén',
    sp=['<b>2024. november | HVG Állásbörze.</b> Employer branding témájú előadás.','<b>2024. december | Európai Parlament.</b> „Karriertuning profilból” – karrierelőadás az Európai Parlament megbízásából.'],
    lg_h='Nyelvtudás',
    lg=[('Magyar','N','Anyanyelv'),('Angol','C1','C1'),('Orosz','B2','B2'),('Horvát','A2','A2')],
    lg_note='Szintek a Közös Európai Referenciakeret alapján.',
    eco_h='Eszközök, amelyeket használok',
    eco=[('Ads és analytics','Google Ads, Meta Business Suite, GA4, Search Console, Semrush, Windsor.ai'),('E-mail és konverzió','Brevo, MailerLite, ActiveCampaign, OptiMonk'),('Social media','Instagram, Facebook, TikTok, Pinterest'),('Web','WordPress, Elementor, Wix'),('Design és videó','Canva, Figma, Photoshop, CapCut'),('Produktivitás és AI','Google Workspace, Notion, Trello, Claude, ChatGPT, Meow Apps, FLTR')],
    gtk_h='Két személyes adalék',
    gtk=['A Corvinus Tourism Clubban rendezvényeinkkel és versenyeredményeinkkel egy ma már nemzetközi turisztikai hallgatói hálózat létrejöttét is segítettük.','A marketing iránti kíváncsiságom jóval az egyetem előtt kezdődött: 14 évesen szombatonként anyukám marketing- és e-kereskedelmi óráira jártam az EDUTUS-on. A B kategóriás jogosítványommal a helyszíni projektekre is mobilisan tudok érkezni.'],
    cl_h='Márkák és projektek',
    clients='Balkan Trophy · Legend Rally · Wenna · Routon · The Grand GT · DiBook · Weborigo · Zyntern · Improwww Marketing Agency · Mark My Professor · Femik · Local Hero Tour · Cruise Plus · Albániamagyarul · Telemeteor · MyFashion Debrecen · Mineshow · Beasy Marketing Agency · Corvinus Innovációs Kutatóközpont · Telekom PlayIT Show · Snowattack · Budapest Comic Con · ESA (kommunikációs terv)',
  ),

  p9=dict(
    h1='A számok mögött <span class="s">én vagyok</span>',
    quote='I’ve worked with Reka as a teammate on a few projects, and I honestly haven’t met many people with her level of dedication. One example of many: while working with a client, she painted her nails the same color as the brand so that when she held the products in reels and posts, everything looked natural rather than photoshopped. No one asked her to do that—she simply cared enough to notice the detail. She’s constantly learning, engaging in creative discussions, and finding ways to get better. <mark>If you’re looking for someone who gets things done and never settles for “yeah, that’s good enough,” I can’t think of anyone I’d rather have in my corner than Reka.</mark>',
    cite='csapattárs a WebOrigónál és szabadúszó kolléga',
    bw_h='A munkán túl',
    bw=[('#D58A94','24+ év néptánc','A magyar néptánc gyermekkorom óta része az életemnek. Magyarországot nemzetközi rendezvényeken is képviseltem, többek között Zakopanéban (2017) és a görögországi Paraliában (2018).','fd1.jpg','Magyar néptáncosok a színpadon Zakopanéban'),('#2BB5A8','3 ügetőló','Két évig résztulajdonos voltam egy Kincsem parki versenyistállóban. Az egyik lovunk egymás után három versenyt nyert.','horse2.jpg','Réka az egyik lovával'),('#F7D070','20 ország','Szeretek idegen kultúrákat felfedezni. Éltem Zágrábban, és hat hetet töltöttem Svájcban is.','tr9.jpg','Bougainvillea-lépcső Albániában')],
    cta_h='Dolgozzunk együtt',
    cta_p='Olyan csapatot keresek, ahol a marketing a vállalkozás céljainak része, ahol van tér az ötletekre, és ahol a jó együttműködésből kézzelfogható eredmények születnek. CRM- és kampánymenedzsment, e-mail marketing és marketing automation területén keresek teljes munkaidős vagy projektalapú lehetőséget.',
    l_mail='E-mail', l_phone='Telefon', l_web='Portfólió', l_call='Időpont',
  ),
)
