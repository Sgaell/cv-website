# Market data (HU, net HUF/month), checked 2026-12-09
SRC=[('JóSzaki.hu: Social media menedzsment árak 2026','https://joszaki.hu/arak/social-media-menedzsment'),
 ('JóSzaki.hu: Hirdetéskezelés árak 2026','https://joszaki.hu/arak/hirdeteskezeles'),
 ('YOmarketing.hu: Árak (2026)','https://yomarketing.hu/arak/'),
 ('Ryck Poster: Social media marketing árak','https://www.ryckposter.hu/social-media-marketing-arak/'),
 ('Setler Alex: Google Ads és Meta hirdetéskezelés árak 2026','https://setleralex.hu/gyik/'),
 ('AdNet Media: Google Ads kezelés árak 2026','https://adnetmedia.hu/hirdeteskezeles/arak/'),
 ('Kontentino: social media csomagok árak (EU, EUR)','https://www.kontentino.com/hu/blog/social-media-csomagok-kisvallalkozasoknak-arak/')]
SMM_TIERS=[ # key, price, market min, avg, max
 ('start',79000,50000,75000,100000),('growth',159000,100000,160000,250000),('pro',389000,250000,400000,600000)]
PPC_TIERS=[('start',89000,72000,90000,150000),('growth',159000,108000,150000,216000),('scale',249000,216000,252000,288000)]
SMM=dict(
 en=dict(lang='en',file='social-media.html',other='kozossegi-media.html',sib='ppc.html',sib_lbl='PPC management →',svc='services.html',
  title='Social Media Management Prices · Réka Tóth, Content Poet',desc='Social media management packages for small businesses in Hungary, from 79,000 HUF/month. Facebook, Instagram, TikTok, LinkedIn: content, design, community and reports. Market-checked prices.',
  eye='Social media management',h1=['Social media','that actually','sells'],tag='Clear packages, fair prices, no surprises.',
  sub='Content plan, copy, design, scheduling, community management and reports, done by someone who has run social for 15+ brands since 2020. My prices sit right at the Hungarian market average, so you get senior-level work without agency overhead.',
  cta1='Book a free 15-minute call',cta2='See the packages',
  pk_h='Monthly <b>packages</b>',pk_p='Final monthly prices: I am VAT-exempt, so no VAT is added. Ad spend is paid directly to Meta or TikTok and is not included.',
  per='/ month, no VAT',pop='Most popular',choose='Choose this',
  tiers=dict(
   start=('Start','For small businesses that want to show up consistently.',['1 platform (Facebook or Instagram)','8 posts + 4 stories a month','Copywriting + design in your brand style','Content calendar you approve in advance','Scheduling and publishing','Short monthly report']),
   growth=('Growth','For brands ready to grow on two platforms.',['2 platforms (e.g. Facebook + Instagram)','12 posts + 8 stories + 2 Reels a month','Monthly content strategy + calendar','Community management on weekdays','Boosting of 2 posts (budget separate)','Monthly report with recommendations']),
   pro=('Pro','For businesses that want social to be a real sales channel.',['Up to 3 platforms (incl. TikTok or LinkedIn)','20 posts + 4 Reels/TikToks + daily stories','Quarterly strategy + monthly planning call','Community management 7 days a week','Meta ad management up to 300,000 HUF spend','Detailed report + competitor check'])),
  mk_h='How my prices <b>compare</b>',mk_p='Hungarian market ranges for similar packages, checked in December 2026. The bar shows the typical range, the line the average, and the dot my price.',
  mk_lbl=dict(start='Basic packages',growth='Standard packages',pro='Premium packages'),avg='market avg.',me='my price',
  ex_h='Add-ons and <b>one-off work</b>',
  extras=[('Social media audit','from 79,000 HUF','Profile review, what works, what to fix, with a written action list.'),('Content strategy','from 149,000 HUF','Audience, pillars, tone of voice and a 3-month content plan.'),('Extra post','8,000 HUF','Designed and written, on top of your package.'),('Reel / TikTok video','25,000 HUF','Concept, editing, captions and music.'),('Hourly work','12,000 HUF / hour','Consulting, training or anything outside a package.')],
  inc_h='Included in <b>every package</b>',inc=[('🎨','Design in your brand style','Canva expert for 10 years, consistent visuals on every post.'),('✍️','Copy in Hungarian and English','Written by a marketer, not a translator.'),('⚙️','Automated where it helps','Scheduling and reporting run on systems, so the budget goes into content.'),('📈','Clear numbers','You always see what we posted and what it did.')],
  faq_h='Good to <b>know</b>',faq=[('Is ad spend included?','No. The ad budget goes straight to Meta or TikTok from your card. My fee covers the work only.'),('Is there a minimum term?','3 months. Social media needs time to build; after that it is month to month with 30 days notice.'),('Is VAT added to the prices?','No. I am VAT-exempt (subject to the Hungarian small taxpayer exemption), so the price you see is the amount you pay.'),('What do you need from me?','A 45-minute kickoff, access to your accounts, and photos or product info. I handle the rest and send the calendar for approval.'),('Can we mix packages?','Yes. If none fits exactly, I will put together a custom offer after a short call.')],
  src_h='Where the market numbers come from',src_note='Ranges are compiled from public Hungarian price lists and price guides. Market averages are approximate.',
  ct_h='Let\'s talk about your <b>social media</b>',ct_p='Tell me where you are now and where you want to be. The first call is free and comes with honest advice, even if the answer is that you don\'t need me.',ct1='Book a 15-minute call',ct2='Send a message'),
 hu=dict(lang='hu',file='kozossegi-media.html',other='social-media.html',sib='hirdeteskezeles.html',sib_lbl='Hirdetéskezelés →',svc='szolgaltatasok.html',
  title='Közösségi média kezelés árak · Tóth Réka, Content Poet',desc='Közösségi média kezelés csomagok kisvállalkozásoknak 79 000 Ft/hó-tól. Facebook, Instagram, TikTok, LinkedIn: tartalom, design, közösségkezelés, riport. Piaci átlaghoz igazított árak.',
  eye='Közösségi média kezelés',h1=['Közösségi média,','ami tényleg','elad'],tag='Átlátható csomagok, korrekt árak, meglepetések nélkül.',
  sub='Tartalomterv, szöveg, design, ütemezés, közösségkezelés és riport, olyantól, aki 2020 óta 15+ márka közösségi médiáját vitte. Az áraim pontosan a hazai piaci átlagnál vannak: senior szintű munka, ügynökségi rezsi nélkül.',
  cta1='Ingyenes 15 perces hívás',cta2='Csomagok megtekintése',
  pk_h='Havi <b>csomagok</b>',pk_p='Végleges havidíjak: alanyi adómentes vagyok, ezért ÁFA nem jön hozzá. A hirdetési költséget közvetlenül a Metának vagy a TikToknak fizeted, az árak nem tartalmazzák.',
  per='/ hó, ÁFA nélkül',pop='Legnépszerűbb',choose='Ezt választom',
  tiers=dict(
   start=('Start','Kisvállalkozásoknak, akik rendszeresen szeretnének megjelenni.',['1 platform (Facebook vagy Instagram)','Havi 8 poszt + 4 story','Szövegírás + design a márkád stílusában','Előre jóváhagyott tartalomnaptár','Ütemezés és közzététel','Rövid havi riport']),
   growth=('Growth','Márkáknak, akik két platformon akarnak nőni.',['2 platform (pl. Facebook + Instagram)','Havi 12 poszt + 8 story + 2 Reels','Havi tartalomstratégia + naptár','Közösségkezelés hétköznap','2 poszt kiemelése (a keret külön)','Havi riport javaslatokkal']),
   pro=('Pro','Vállalkozásoknak, akiknél a közösségi média valódi értékesítési csatorna.',['Akár 3 platform (TikTok vagy LinkedIn is)','20 poszt + 4 Reels/TikTok + napi story','Negyedéves stratégia + havi tervező hívás','Közösségkezelés a hét minden napján','Meta hirdetéskezelés 300 000 Ft költésig','Részletes riport + versenytárs-figyelés'])),
  mk_h='Hol állnak az áraim <b>a piacon?</b>',mk_p='Hasonló csomagok hazai piaci sávjai, 2026 decemberi adatok alapján. A sáv a jellemző tartományt, a vonal az átlagot, a pötty az én áramat mutatja.',
  mk_lbl=dict(start='Alap csomagok',growth='Közép csomagok',pro='Prémium csomagok'),avg='piaci átlag',me='az én áram',
  ex_h='Kiegészítők és <b>egyszeri munkák</b>',
  extras=[('Profilátvilágítás','79 000 Ft-tól','Profilok átnézése: mi működik, mit érdemes javítani, írásos teendőlistával.'),('Tartalomstratégia','149 000 Ft-tól','Célközönség, tartalmi pillérek, hangnem és 3 havi tartalomterv.'),('Extra poszt','8 000 Ft','Megírva és megtervezve, a csomagon felül.'),('Reels / TikTok videó','25 000 Ft','Ötlet, vágás, feliratok és zene.'),('Óradíjas munka','12 000 Ft / óra','Tanácsadás, oktatás vagy bármi, ami nem fér a csomagba.')],
  inc_h='Minden csomagban <b>benne van</b>',inc=[('🎨','Design a márkád stílusában','10 éve napi Canva-használó vagyok, minden poszt egységes lesz.'),('✍️','Szöveg magyarul és angolul','Marketinges írja, nem fordító.'),('⚙️','Automatizálva, ahol érdemes','Az ütemezés és a riport rendszerben fut, így a keret a tartalomra megy.'),('📈','Átlátható számok','Mindig látod, mit posztoltunk és mit hozott.')],
  faq_h='Jó <b>tudni</b>',faq=[('Benne van a hirdetési költség?','Nem. A hirdetési keret közvetlenül a kártyádról megy a Metának vagy a TikToknak. Az én díjam csak a munkát fedi.'),('Van minimális időtartam?','3 hónap. A közösségi médiának idő kell, utána havonta, 30 napos felmondással folytatható.'),('Jön az árakra ÁFA?','Nem. Alanyi adómentes vagyok, így a feltüntetett ár a végösszeg, ennyit fizetsz.'),('Mire van szükséged tőlem?','Egy 45 perces kickoff, hozzáférés a fiókokhoz, fotók vagy termékinfók. A többit intézem, a naptárat jóváhagyásra küldöm.'),('Lehet keverni a csomagokat?','Igen. Ha egyik sem illik pontosan, egy rövid hívás után egyedi ajánlatot adok.')],
  src_h='Honnan vannak a piaci számok?',src_note='A sávok nyilvános hazai árlistákból és árkalauzokból állnak össze. A piaci átlagok közelítő értékek.',
  ct_h='Beszéljünk a <b>közösségi médiádról</b>',ct_p='Mesélj, hol tartasz most és hova szeretnél eljutni. Az első hívás ingyenes, és őszinte tanácsot kapsz, akkor is, ha kiderül, hogy nincs rám szükséged.',ct1='15 perces hívás foglalása',ct2='Üzenet küldése'))
PPC=dict(
 en=dict(lang='en',file='ppc.html',other='hirdeteskezeles.html',sib='social-media.html',sib_lbl='Social media management →',svc='services.html',
  title='PPC Management Prices (Google Ads, Meta Ads) · Réka Tóth, Content Poet',desc='Google Ads and Meta Ads management for small businesses in Hungary, from 89,000 HUF/month. Setup, optimisation, tracking and clear reports. Market-checked prices.',
  eye='PPC management',h1=['Ads that pay','for','themselves'],tag='Google Ads and Meta Ads, set up properly and optimised every week.',
  sub='Campaign setup, conversion tracking, keyword and audience work, creatives and honest reporting. My fees follow the Hungarian market average for each ad budget level, so you always know what you pay and why.',
  cta1='Book a free 15-minute call',cta2='See the packages',
  pk_h='Monthly <b>packages</b>',pk_p='Final monthly management fees based on your monthly ad budget. I am VAT-exempt, so no VAT is added. Ad spend is paid directly to Google or Meta.',
  per='/ month, no VAT',pop='Most popular',choose='Choose this',setup='One-time setup',
  tiers=dict(
   start=('Start','Ad budget up to 300,000 HUF / month',['1 platform: Google Ads or Meta Ads','Up to 2 campaigns','Conversion tracking (GA4, pixel) set up','Keyword / audience research','Optimisation every 2 weeks','Monthly report'],99000),
   growth=('Growth','Ad budget 300,000 – 1,000,000 HUF / month',['Google Ads + Meta Ads together','Up to 5 campaigns, incl. remarketing','Ad copy + creatives for Meta','A/B testing of ads and landing pages','Weekly optimisation','Monthly report + 30-minute review call'],219000),
   scale=('Scale','Ad budget 1,000,000 – 2,500,000 HUF / month',['Google (Search, PMax, Shopping) + Meta','Unlimited campaigns, full funnel','Creative testing every month','Looker Studio dashboard, live data','Optimisation several times a week','Monthly strategy call + quarterly plan'],389000)),
  above='Spending more than 2,500,000 HUF a month? Management is 10% of ad spend (the market range is 10–20%).',
  mk_h='How my prices <b>compare</b>',mk_p='Hungarian Google Ads management fees by monthly ad budget, checked in December 2026. The bar shows the typical range, the line the average, and the dot my price.',
  mk_lbl=dict(start='Budget up to 300k HUF',growth='Budget 300k – 1M HUF',scale='Budget 1M – 2.5M HUF'),avg='market avg.',me='my price',
  ex_h='Add-ons and <b>one-off work</b>',
  extras=[('PPC account audit','from 69,000 HUF','A review of your existing campaigns with a prioritised fix list.'),('Tracking setup only','from 59,000 HUF','GA4, Google Tag Manager, Meta pixel and conversions, checked end to end.'),('Landing page review','from 39,000 HUF','What stops visitors from converting, and how to fix it.'),('Hourly consulting','12,000 HUF / hour','Training your team, second opinions, anything outside a package.')],
  inc_h='Included in <b>every package</b>',inc=[('🎯','Tracking first','No campaign goes live until conversions are measured properly.'),('🧾','Your accounts, your data','Ad accounts stay in your name; you can leave any time with everything.'),('🤖','Automated reporting','Data flows into reports automatically, so my time goes into optimisation.'),('💬','Plain-language reports','What happened, why, and what we do next. No jargon.')],
  faq_h='Good to <b>know</b>',faq=[('Is ad spend included?','No. Google or Meta charges your card directly. My fee covers the management only.'),('How is the package chosen?','By your monthly ad budget. If your budget grows, we move up a tier from the next month.'),('Is there a minimum term?','No. Ad management runs month to month with 30 days notice.'),('Is VAT added to the prices?','No. I am VAT-exempt (subject to the Hungarian small taxpayer exemption), so the price you see is the amount you pay.'),('What budget do I need?','For most local service businesses, at least 150,000 HUF a month makes testing meaningful. I will tell you honestly if it is too early for ads.')],
  src_h='Where the market numbers come from',src_note='Ranges are compiled from public Hungarian price lists and price guides. Market averages are approximate.',
  ct_h='Let\'s make your <b>ads pay off</b>',ct_p='Send me what you spend now and what you want from it. I will look at it and tell you honestly what I would change.',ct1='Book a 15-minute call',ct2='Send a message'),
 hu=dict(lang='hu',file='hirdeteskezeles.html',other='ppc.html',sib='kozossegi-media.html',sib_lbl='Közösségi média kezelés →',svc='szolgaltatasok.html',
  title='Hirdetéskezelés árak (Google Ads, Meta) · Tóth Réka, Content Poet',desc='Google Ads és Meta hirdetéskezelés kisvállalkozásoknak 89 000 Ft/hó-tól. Beállítás, optimalizálás, mérés és érthető riportok. Piaci átlaghoz igazított árak.',
  eye='Hirdetéskezelés (PPC)',h1=['Hirdetések,','amik','megtérülnek'],tag='Google Ads és Meta hirdetések, rendesen beállítva és hetente optimalizálva.',
  sub='Kampányfelépítés, konverziómérés, kulcsszó- és közönségkutatás, kreatívok és őszinte riportok. A díjaim minden hirdetési keretszinten a hazai piaci átlagot követik, így mindig tudod, mit miért fizetsz.',
  cta1='Ingyenes 15 perces hívás',cta2='Csomagok megtekintése',
  pk_h='Havi <b>csomagok</b>',pk_p='Végleges havi kezelési díjak a havi hirdetési kereted alapján. Alanyi adómentes vagyok, ezért ÁFA nem jön hozzá. A hirdetési költséget közvetlenül a Google-nek vagy a Metának fizeted.',
  per='/ hó, ÁFA nélkül',pop='Legnépszerűbb',choose='Ezt választom',setup='Egyszeri beállítás',
  tiers=dict(
   start=('Start','Havi hirdetési keret 300 000 Ft-ig',['1 platform: Google Ads vagy Meta','Legfeljebb 2 kampány','Konverziómérés beállítása (GA4, pixel)','Kulcsszó- / közönségkutatás','Optimalizálás kéthetente','Havi riport'],99000),
   growth=('Growth','Havi keret 300 000 – 1 000 000 Ft',['Google Ads + Meta együtt','Legfeljebb 5 kampány, remarketinggel','Hirdetésszöveg + kreatívok Metára','Hirdetések és landing oldalak A/B tesztje','Heti optimalizálás','Havi riport + 30 perces átbeszélés'],219000),
   scale=('Scale','Havi keret 1 000 000 – 2 500 000 Ft',['Google (Search, PMax, Shopping) + Meta','Korlátlan kampány, teljes funnel','Havi kreatívtesztek','Looker Studio dashboard élő adatokkal','Heti több optimalizálás','Havi stratégiai hívás + negyedéves terv'],389000)),
  above='Havonta 2 500 000 Ft felett költesz? A kezelési díj a hirdetési költés 10%-a (a piaci sáv 10–20%).',
  mk_h='Hol állnak az áraim <b>a piacon?</b>',mk_p='Hazai Google Ads kezelési díjak havi hirdetési keret szerint, 2026 decemberi adatok alapján. A sáv a jellemző tartományt, a vonal az átlagot, a pötty az én áramat mutatja.',
  mk_lbl=dict(start='Keret 300 ezer Ft-ig',growth='Keret 300 ezer – 1 millió Ft',scale='Keret 1 – 2,5 millió Ft'),avg='piaci átlag',me='az én áram',
  ex_h='Kiegészítők és <b>egyszeri munkák</b>',
  extras=[('PPC-fiók átvilágítása','69 000 Ft-tól','A meglévő kampányaid átnézése, rangsorolt javítási listával.'),('Csak mérés beállítása','59 000 Ft-tól','GA4, Google Tag Manager, Meta pixel és konverziók, végig tesztelve.'),('Landing oldal átnézése','39 000 Ft-tól','Mi akadályozza a konverziót, és hogyan javítsuk.'),('Óradíjas tanácsadás','12 000 Ft / óra','Csapatoktatás, második vélemény, bármi, ami nem fér a csomagba.')],
  inc_h='Minden csomagban <b>benne van</b>',inc=[('🎯','Először a mérés','Egy kampány sem indul el, amíg a konverziók mérése nem pontos.'),('🧾','A te fiókod, a te adataid','A hirdetési fiókok a te nevedre szólnak, bármikor viheted mindet.'),('🤖','Automatizált riportok','Az adatok maguktól futnak a riportba, így az időm az optimalizálásra megy.'),('💬','Érthető riportok','Mi történt, miért, és mi a következő lépés. Szakzsargon nélkül.')],
  faq_h='Jó <b>tudni</b>',faq=[('Benne van a hirdetési költség?','Nem. A Google vagy a Meta közvetlenül a kártyádat terheli. Az én díjam csak a kezelést fedi.'),('Hogyan dől el a csomag?','A havi hirdetési kereted alapján. Ha nő a keret, a következő hónaptól lépünk szintet.'),('Van minimális időtartam?','Nincs. A hirdetéskezelés havonta, 30 napos felmondással működik.'),('Jön az árakra ÁFA?','Nem. Alanyi adómentes vagyok, így a feltüntetett ár a végösszeg, ennyit fizetsz.'),('Mekkora keret kell?','A legtöbb helyi szolgáltatónál havi legalább 150 000 Ft-tal van értelme tesztelni. Őszintén megmondom, ha még korai a hirdetés.')],
  src_h='Honnan vannak a piaci számok?',src_note='A sávok nyilvános hazai árlistákból és árkalauzokból állnak össze. A piaci átlagok közelítő értékek.',
  ct_h='Legyenek <b>megtérülő</b> hirdetéseid',ct_p='Küldd el, mennyit költesz most és mit vársz tőle. Átnézem, és őszintén megmondom, mit változtatnék.',ct1='15 perces hívás foglalása',ct2='Üzenet küldése'))

# ===== audit 2026-12-09: landing-page content =====
SMM['en'].update(h1=['Social media,','planned','and measured'],
 tag='Consistent, on-brand content that is built to bring enquiries, not just likes.',
 sub='I plan, write, design, publish and report, so your social media runs every week without taking your time. 15+ brands since 2020, priced at the Hungarian market average.',
 pb_h='What usually <b>goes wrong</b>',pb=[('🕳️','Weeks with no posts','Social media is the first thing to drop when the business gets busy.'),('🎲','Random content','Posts without a plan, a tone or a goal, so nothing builds up over time.'),('❓','No idea what works','Likes come and go, but nobody checks which posts bring enquiries.')],
 pb_res='What you get instead: a monthly plan you approve, posts that look like your brand, and a report that says what to do next.',
 pr_h='How it <b>works</b>',steps=[('Kickoff call','45 minutes about your business, customers, offer and goals.'),('Strategy and calendar','I prepare the content plan and the first month\'s calendar for your approval.'),('Create and publish','Copy, design and scheduling every week. You approve, I post.'),('Report and improve','A monthly report with what worked and what we change next.')],
 rs_h='Who does <b>what</b>',rs_you='You',rs_me='Me',rs_y=['Approve the monthly calendar (about 30 minutes)','Send photos, product news and offers','Pay any ad budget directly to Meta or TikTok','Answer customer questions that need you personally'],rs_m=['Strategy, content plan and calendar','Copywriting and design in your brand style','Scheduling, publishing and community management (by package)','Monthly report and recommendations'],
 pf_h='Proof, <b>not promises</b>',pf=[('3×','Dibook: site traffic tripled in four months, as a one-person marketing team'),('310K','Pinterest impressions in 100 days, against a target of 10,000'),('15+','brands managed since 2020, from e-commerce to events and travel')],
 pf_note='Results depend on your market, offer and budget. I share realistic expectations after the first call.',
 kud='If you’re looking for someone who gets things done and never settles for “yeah, that’s good enough,” I can’t think of anyone I’d rather have in my corner than Reka.',kud_who='Khaled Adel, teammate at WebOrigo',
 faq_more=[('What results can I expect?','More consistent presence and clearer data in the first months. Reach and enquiries depend on your market and offer, so I do not promise numbers I cannot control.'),('Why not an agency?','You work directly with the person doing the work, with no account manager in between, at a freelancer\'s price.')])
SMM['hu'].update(h1=['Közösségi média,','tervezve','és mérve'],
 tag='Rendszeres, márkához illő tartalom, amely érdeklődőket hoz, nem csak lájkokat.',
 sub='Megtervezem és megírom a posztokat, elkészítem a vizuálokat, közzéteszem őket, és havonta riportot küldök. Így a közösségi médiád minden héten működik, és nem a te idődet viszi el. 2020 óta 15+ márkával dolgoztam, a hazai piaci átlagárakon.',
 pb_h='Ami általában <b>elcsúszik</b>',pb=[('🕳️','Hetek poszt nélkül','Amikor sok a munka, a közösségi média esik ki elsőként.'),('🎲','Esetleges tartalom','Posztok terv, hangnem és cél nélkül, így semmi nem épül egymásra.'),('❓','Nem tudod, mi működik','Jönnek-mennek a lájkok, de senki nem nézi, melyik poszt hoz érdeklődőt.')],
 pb_res='Amit helyette kapsz: havi tervet, amit jóváhagysz, a márkádhoz illő posztokat, és riportot arról, mi a következő lépés.',
 pr_h='Így <b>működik</b>',steps=[('Kickoff hívás','45 perc a vállalkozásodról, az ügyfeleidről, az ajánlatodról és a céljaidról.'),('Stratégia és naptár','Elkészítem a tartalomtervet és az első hónap naptárát jóváhagyásra.'),('Tartalom és közzététel','Szöveg, design és ütemezés minden héten. Te jóváhagyod, én posztolok.'),('Riport és fejlesztés','Havi riport arról, mi működött, és mit változtatunk.')],
 rs_h='Ki <b>mit</b> csinál',rs_you='Te',rs_me='Én',rs_y=['Jóváhagyod a havi naptárat (kb. 30 perc)','Küldesz fotókat, termékhíreket, ajánlatokat','A hirdetési keretet közvetlenül a Metának vagy a TikToknak fizeted','Megválaszolod azokat az ügyfélkérdéseket, amelyekhez te kellesz'],rs_m=['Stratégia, tartalomterv és naptár','Szövegírás és design a márkád stílusában','Ütemezés, közzététel és közösségkezelés (csomag szerint)','Havi riport és javaslatok'],
 pf_h='Bizonyíték, <b>nem ígéret</b>',pf=[('3×','Dibook: négy hónap alatt háromszoros forgalom, egyszemélyes marketingcsapatként'),('310K','Pinterest-megjelenés 100 nap alatt, 10 000-es cél mellett'),('15+','márka 2020 óta, e-kereskedelemtől a rendezvényeken át az utazásig')],
 pf_note='Az eredmény a piacodtól, az ajánlatodtól és a keretedtől függ. Az első hívás után reális várakozásokat mondok.',
 kud='If you’re looking for someone who gets things done and never settles for “yeah, that’s good enough,” I can’t think of anyone I’d rather have in my corner than Reka.',kud_who='Khaled Adel, csapattárs a WebOrigónál',
 faq_more=[('Milyen eredményre számíthatok?','Az első hónapokban rendszeresebb jelenlétre és tisztább adatokra. Az elérés és az érdeklődők száma a piacodtól és az ajánlatodtól függ, ezért nem ígérek olyan számokat, amelyeket nem én irányítok.'),('Miért nem ügynökség?','Közvetlenül azzal dolgozol, aki a munkát végzi, account manager nélkül, szabadúszó áron.')])
PPC['en'].update(h1=['Paid ads','with','clear numbers'],
 tag='Google Ads and Meta Ads, planned, tracked and optimised every week.',
 sub='Strategy, campaign setup, conversion tracking, creatives, testing and plain-language reports. You always know what you spend on ads, what you pay me, and what it brought.',
 pb_h='Why ad budgets <b>disappear</b>',pb=[('📡','Broken or missing tracking','Without measured conversions, nobody knows which ads bring customers.'),('🔁','Set and forget','Campaigns run for months without testing or optimisation.'),('🧾','Unclear costs','Ad spend and management fees get mixed up, so the real cost is hidden.')],
 pb_res='What you get instead: tracking checked before launch, weekly optimisation, and a report that separates ad spend, my fee and results.',
 pr_h='How it <b>works</b>',steps=[('Audit and goals','I review your account, website and tracking, and we agree on goals and budget.'),('Tracking and setup','Conversions measured first (GA4, Tag Manager, Meta pixel), then campaigns and creatives.'),('Launch and test','Campaigns go live, ads and audiences are tested against each other.'),('Optimise and report','Weekly or bi-weekly optimisation by package, and a monthly report with next steps.')],
 rs_h='Who does <b>what</b>',rs_you='You',rs_me='Me',rs_y=['Pay ad spend directly to Google or Meta from your own card','Give access to your ad accounts, website and analytics','Approve campaign plans and creatives','Handle the enquiries and sales the ads bring'],rs_m=['Strategy, campaign structure and keyword or audience research','Conversion tracking setup and checks','Ad copy and creatives for Meta (Growth and Scale)','Optimisation, testing and monthly reporting'],
 cost_h='Two separate costs, always visible',cost=[('Ad spend','Paid by you directly to Google or Meta. You set the budget, and every forint goes into ads.'),('My management fee','A fixed monthly fee based on your budget tier, invoiced by me. No hidden percentages below 2,500,000 HUF.')],
 pf_h='Why work <b>with me</b>',pf=[('📏','Tracking first','No campaign goes live until conversions are measured properly.'),('🧠','Marketing, not just ads','Marketing manager at an agency, and 15+ brands since 2020. Ads are planned together with your offer and content.'),('🔑','You own everything','Ad accounts and data stay in your name, whatever happens.')],
 pf_note='Ad results depend on your market, offer, website and budget, so I do not guarantee numbers. After the audit you get a realistic plan.',
 kud='',kud_who='',
 faq_more=[('Do you guarantee results?','No. Anyone who guarantees ad results before seeing your account is guessing. I guarantee transparent work, proper tracking and regular optimisation.'),('Can you take over an existing account?','Yes. I start with an audit, keep what works and fix the rest step by step.')])
PPC['hu'].update(h1=['Hirdetések,','átlátható','számokkal'],
 tag='Google Ads és Meta hirdetések, megtervezve, mérve és hetente optimalizálva.',
 sub='Stratégia, kampányfelépítés, konverziómérés, kreatívok, tesztelés és érthető riportok. Mindig tudod, mennyit költesz hirdetésre, mennyit fizetsz nekem, és mit hozott.',
 pb_h='Miért <b>tűnik el</b> a hirdetési keret',pb=[('📡','Hibás vagy hiányzó mérés','Mért konverziók nélkül senki sem tudja, melyik hirdetés hoz ügyfelet.'),('🔁','Beállítod és elfelejted','A kampányok hónapokig futnak tesztelés és optimalizálás nélkül.'),('🧾','Átláthatatlan költségek','Összemosódik a hirdetési költés és a kezelési díj, így rejtve marad a valódi költség.')],
 pb_res='Amit helyette kapsz: indulás előtt ellenőrzött mérést, rendszeres optimalizálást, és olyan riportot, amely külön mutatja a hirdetési költést, a díjamat és az eredményt.',
 pr_h='Így <b>működik</b>',steps=[('Audit és célok','Átnézem a fiókot, a weboldalt és a mérést, és megállapodunk a célokban és a keretben.'),('Mérés és beállítás','Először a konverziómérés (GA4, Tag Manager, Meta pixel), utána a kampányok és a kreatívok.'),('Indulás és tesztelés','Elindulnak a kampányok, a hirdetéseket és közönségeket egymással szemben teszteljük.'),('Optimalizálás és riport','Csomagtól függően heti vagy kétheti optimalizálás, és havi riport a következő lépésekkel.')],
 rs_h='Ki <b>mit</b> csinál',rs_you='Te',rs_me='Én',rs_y=['A hirdetési költést közvetlenül a Google-nek vagy a Metának fizeted a saját kártyádról','Hozzáférést adsz a hirdetési fiókokhoz, a weboldalhoz és az analitikához','Jóváhagyod a kampánytervet és a kreatívokat','Kezeled a hirdetésekből érkező érdeklődőket és eladásokat'],rs_m=['Stratégia, kampánystruktúra, kulcsszó- vagy közönségkutatás','Konverziómérés beállítása és ellenőrzése','Hirdetésszöveg és kreatívok Metára (Growth és Scale)','Optimalizálás, tesztelés és havi riport'],
 cost_h='Két külön költség, mindig átláthatóan',cost=[('Hirdetési költés','Közvetlenül te fizeted a Google-nek vagy a Metának. Te döntöd el a keretet, és minden forint hirdetésre megy.'),('Kezelési díjam','Fix havidíj a keretszinted alapján, én számlázom. 2 500 000 Ft alatt nincs rejtett százalék.')],
 pf_h='Miért <b>velem</b>',pf=[('📏','Először a mérés','Egy kampány sem indul, amíg a konverziók mérése nem pontos.'),('🧠','Marketing, nem csak hirdetés','Marketing manager voltam egy ügynökségnél, 2020 óta 15+ márkával dolgoztam. A hirdetéseket az ajánlatoddal és a tartalmaiddal együtt tervezem.'),('🔑','Minden a tiéd','A hirdetési fiókok és az adatok a te nevedre szólnak, bármi történjék.')],
 pf_note='A hirdetési eredmény a piacodtól, az ajánlatodtól, a weboldaladtól és a keretedtől függ, ezért nem garantálok számokat. Az audit után reális tervet kapsz.',
 kud='',kud_who='',
 faq_more=[('Garantálsz eredményt?','Nem. Aki a fiók megnézése előtt eredményt garantál, az csak tippel. Amit garantálok: átlátható munka, pontos mérés és rendszeres optimalizálás.'),('Át tudsz venni egy meglévő fiókot?','Igen. Audittal kezdek, megtartom, ami működik, és lépésenként javítom a többit.')])
# remove unverified platform claims from PPC Scale tier
for L in (PPC['en'],PPC['hu']):
  n,w,feats,setup=L['tiers']['scale']
  feats=[f.replace('Google (Search, PMax, Shopping) + Meta','Google Ads + Meta Ads').replace('Looker Studio dashboard, live data','Live reporting dashboard').replace('Looker Studio dashboard élő adatokkal','Élő riport-dashboard') for f in feats]
  L['tiers']['scale']=(n,w,feats,setup)
# ===== audit pass 2 =====
PPC['en'].update(pf=[('🧠','Marketing, not just ads','Ads are planned together with your offer, landing page and content, not in isolation.'),('🏢','Agency and in-house experience','Marketing manager at Beasy Marketing Agency, and 15+ brands since 2020.'),('🛠️','The tools I work in daily','Google Ads, Meta Business Suite, Google Analytics 4 and Search Console.')],
 ct_h='Let\'s look at your <b>ads together</b>')
PPC['hu'].update(pf=[('🧠','Marketing, nem csak hirdetés','A hirdetéseket az ajánlatoddal, a landing oldallal és a tartalmaiddal együtt tervezem, nem elszigetelten.'),('🏢','Ügynökségi és belsős tapasztalat','Marketing manager a Beasy Marketing Agencynél, és 2020 óta 15+ márka.'),('🛠️','Az eszközeim nap mint nap','Google Ads, Meta Business Suite, Google Analytics 4 és Search Console.')],
 ct_h='Nézzük át <b>együtt</b> a hirdetéseidet')
for L in (PPC['en'],PPC['hu']):
  L['steps']=[(a,b.replace(' (GA4, Tag Manager, Meta pixel)',' (GA4, Meta pixel)')) for a,b in L['steps']]
  L['extras']=[(a,b,c.replace('GA4, Google Tag Manager, Meta pixel and conversions','GA4, Meta pixel and conversion events').replace('GA4, Google Tag Manager, Meta pixel és konverziók','GA4, Meta pixel és konverziós események')) for a,b,c in L['extras']]

# ===== HU copy pass 2026-12-10 =====
_tf=lambda t:{k:(v[0],v[1].replace('akik','amelyek').replace('akiknél','amelyeknél').replace('két platformon akarnak nőni','két platformon szeretnének növekedni'),*v[2:]) for k,v in t.items()}
SMM['hu']['tiers']=_tf(SMM['hu']['tiers'])
SMM['hu']['tiers']={k:(v[0],v[1].replace('amelyeknél','amelyeknél'),*v[2:]) for k,v in SMM['hu']['tiers'].items()}
SMM['hu'].update(
 title='Közösségimédia-kezelés: árak és csomagok · Tóth Réka, Content Poet',
 desc='Közösségimédia-kezelés kisvállalkozásoknak havi 79 000 Ft-tól: tartalomterv, szövegírás, design, közösségkezelés és havi riport Facebookon, Instagramon, TikTokon és LinkedInen. A hazai piaci átlaghoz igazított árak.',
 eye='Közösségimédia-kezelés',
 sub='Megtervezem és megírom a posztokat, elkészítem a vizuálokat, közzéteszem őket, és havonta riportot küldök. Így a közösségi médiád minden héten működik, és nem a te idődet viszi el. 2020 óta több mint 15 márkával dolgoztam, az áraim a hazai piaci átlaghoz igazodnak.',
 cta1='Ingyenes 15 perces egyeztetés',cta2='Megnézem a csomagokat',ct1='Egyeztessünk 15 percben',ct2='Írok egy üzenetet',
 inc=[('🎨','Design a márkád stílusában','10 éve dolgozom naponta Canvában, így minden poszt egységes arculatot kap.'),('✍️','Szöveg magyarul és angolul','Marketinges írja, nem fordító.'),('⚙️','Automatizálva, ahol érdemes','Az ütemezés és a riport rendszerben fut, így az időm a tartalomra jut.'),('📈','Átlátható számok','Mindig látod, mit posztoltunk, és mit hozott.')],
 steps=[('Indító megbeszélés','45 perc a vállalkozásodról, az ügyfeleidről, az ajánlatodról és a céljaidról.')]+SMM['hu']['steps'][1:],
 pf=[('3×','Dibook: háromszoros weboldalforgalom négy hónap alatt, egyszemélyes marketingcsapatként'),('310K','Pinterest-megjelenés 100 nap alatt, 10 000-es cél mellett'),('15+','márka 2020 óta, az e-kereskedelemtől a rendezvényeken át az utazásig')],
)
SMM['hu']['faq']=[(q.replace('Jön az árakra ÁFA?','Hozzájön az árakhoz az ÁFA?'),a.replace('Egy 45 perces kickoff','Egy 45 perces indító megbeszélés')) for q,a in SMM['hu']['faq']]
PPC['hu']['tiers']={k:(v[0],v[1],[f.replace('Kulcsszó- / közönségkutatás','Kulcsszó- vagy közönségkutatás').replace('Korlátlan kampány, teljes funnel','Korlátlan kampány a teljes értékesítési tölcséren').replace('Heti több optimalizálás','Hetente többszöri optimalizálás') for f in v[2]],v[3]) for k,v in PPC['hu']['tiers'].items()}
PPC['hu'].update(
 desc='Google Ads- és Meta-hirdetéskezelés kisvállalkozásoknak havi 89 000 Ft-tól: beállítás, konverziómérés, optimalizálás és érthető riportok. A hazai piaci átlaghoz igazított árak.',
 sib_lbl='Közösségimédia-kezelés →',
 tag='Google Ads- és Meta-hirdetések, megtervezve, mérve és hetente optimalizálva.',
 cta1='Ingyenes 15 perces egyeztetés',cta2='Megnézem a csomagokat',ct1='Egyeztessünk 15 percben',ct2='Írok egy üzenetet',
 pf=[('🧠','Marketing, nem csak hirdetés','A hirdetéseket az ajánlatoddal, a landing oldallal és a tartalmaiddal együtt tervezem, nem elszigetelten.'),('🏢','Ügynökségi és belsős tapasztalat','Marketingmenedzser voltam a Beasy Marketing Agencynél, és 2020 óta több mint 15 márkával dolgoztam.'),('🛠️','Az eszközeim nap mint nap','Google Ads, Meta Business Suite, Google Analytics 4 és Search Console.')],
)
PPC['hu']['extras']=[(a.replace('Csak mérés beállítása','Csak a mérés beállítása'),b,c) for a,b,c in PPC['hu']['extras']]
PPC['hu']['faq']=[(q.replace('Jön az árakra ÁFA?','Hozzájön az árakhoz az ÁFA?').replace('Mekkora keret kell?','Mekkora hirdetési keret kell?'),a.replace('a következő hónaptól lépünk szintet.','a következő hónaptól magasabb csomagra váltunk.')) for q,a in PPC['hu']['faq']]
