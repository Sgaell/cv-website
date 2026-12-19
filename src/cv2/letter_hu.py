# Hungarian cover letter for Szerencsejáték Zrt. (CRM kampánymenedzser) -> letter_hu.html. Body text: Réka's own, verbatim (2026-12-19).
# Same look as the HU CV (ats_hu.py): green accents, justified text, clickable contentpoet.hu pill.
import os
from ats_hu import CSS as CV_CSS, GREEN, NAVY
HERE = os.path.dirname(os.path.abspath(__file__))

CSS = CV_CSS + """
@page{size:A4;margin:12mm 17mm 11mm 17mm}
html{font-size:9.05pt;line-height:1.36}
.meta{margin:7pt 0 8pt;display:flex;justify-content:space-between;font-size:9pt}
.meta b{font-weight:600}
.subj{font-weight:700;margin:0 0 9pt}
.body p{margin:0 0 5pt}
.sign{margin-top:10pt}
.sign b{font-weight:700;font-size:11pt}
"""

CRM_BODY = [
 'Tisztelt Hölgyem/Uram!',
 'Az elmúlt hat évben 25 különböző márka marketingkommunikációján dolgoztam, és ez idő alatt a kreatív tervezéstől a kampánymenedzsmenten át az üzleti folyamatok automatizálásáig számos területen szereztem tapasztalatot. Szakmai pályám során egyre inkább azok a feladatok kezdtek érdekelni, amelyekben a kreatív gondolkodás, az adatelemzés és a technológiai megoldások egyaránt fontos szerepet kapnak. Éppen ezért keltette fel a figyelmemet a CRM kampánymenedzseri pozíciójuk.',
 'Saját vállalkozásom építése során, valamint az Intercontinental Management Kft.-nél és a MEEX rendezvényeihez kapcsolódó marketingfeladatokban is rendszeresen dolgoztam eltérő igényű és érdeklődésű célcsoportokkal. Az ügyfélszegmentálás, az A/B tesztelés, a customer journey tervezése és az e-mail marketing területén nem csupán meglévő rendszerekkel dolgoztam, hanem számos esetben én kezdeményeztem ezek bevezetését, alakítottam ki a szükséges folyamatokat és építettem be az adatvezérelt, automatizációra épülő gondolkodásmódot a vállalati működésbe.',
 'A kampányok megvalósítása mellett különösen érdekel, hogyan lehet azok hatékonyságát növelni, az eredményekből következtetéseket levonni, és a megszerzett információkat a következő kampányok tervezésébe beépíteni.',
 'A technológia iránti kíváncsiságom a személyiségem meghatározó része. Előszeretettel próbálok ki új szoftvereket, fejlesztek saját alkalmazásokat és AI-alapú megoldásokat, valamint folyamatosan keresem azokat a lehetőségeket, amelyek egyszerűbbé és hatékonyabbá tehetik a munkavégzést. Egyik erősségemnek tartom, hogy a kreatív és vizuális szemlélet mellett rendszerszinten is képes vagyok gondolkodni.',
 'Büszke vagyok arra, hogy fiatal korom ellenére ilyen sokrétű szakmai tapasztalatot gyűjtöttem. Mindig is kitartó, küzdő szellemű ember voltam, aki magas elvárásokat támaszt önmagával szemben, szívesen vállal az elvárásokon túlmutató feladatokat, és az apró részletekre is odafigyel. Lehetőségem nyílt a HVG Állásbörzén employer branding témában előadást tartani, az Európai Parlament felkérésére középiskolásokat segíteni abban, hogyan képviseljék magukat a munkaerőpiacon, valamint egy könyvmegjelenés kapcsán az Iron Maidennel is együtt dolgozhattam.',
 'A rallyversenyek szervezésébe úgy csöppentem bele, hogy akkor még jogosítvánnyal sem rendelkeztem. Egy számomra szinte teljesen ismeretlen iparág működését két hónap alatt feltérképeztem, ezt követően pedig már a vállalat marketing- és operatív folyamatainak továbbfejlesztésén dolgoztam. A tanulás a munkaidőn kívül is fontos része az életemnek. Saját kezdeményezésre pszichológus segítségét is kértem ahhoz, hogy jobban megértsem a versenyzők reakcióit, és hatékonyabban kommunikáljak velük a kiélezett, stresszes versenyhelyzetekben. Ugyanezzel a kíváncsisággal és önálló tanulási szemlélettel mélyedtem el az AI-eszközök alkalmazásában, a vibe codingban és az AI agentek építésében is. A megszerzett tudást igyekszem a gyakorlatban kamatoztatni, ezért saját használatra is rendszeresen fejlesztek olyan digitális eszközöket, amelyek megoldást nyújtanak a munkám során felmerülő problémákra.',
 'Karrierem jelenlegi szakaszában szeretnék tudatosan egy olyan szakmai területre koncentrálni, amelyben hosszú távon elmélyülhetek. Bár az önálló munkavégzésben és a csapatok koordinálásában is otthonosan mozgok, kifejezetten motivál a lehetőség, hogy egy nagyobb szakmai közösség tagjaként dolgozhassak, különböző nézőpontokat ismerhessek meg, és a kollégáimmal közösen alakítsunk ki eredményes megoldásokat.',
 'A Szerencsejáték Zrt. stabil nagyvállalati háttere és erős employer brandingje mellett különösen vonz a lehetőség, hogy egy ilyen nagyságrendű ügyféladatbázissal dolgozhassak. Izgalmas szakmai kihívásnak tartom azt a léptéket, amelyben a pontos szegmentáció, a tudatos tesztelés, a kommunikáció személyre szabása és akár a legapróbb részletek finomhangolása is jelentős, mérhető hatással lehet a kampányok eredményességére. Úgy gondolom, hogy sokoldalú marketingtapasztalatommal, innovatív szemléletemmel és technológiai érdeklődésemmel értékes tagja lehetnék CRM-csapatuknak.',
 'Örömmel mutatkoznék be személyesen is, és beszélgetnék arról, hogyan tudnék hozzájárulni a csapat munkájához.',
]

def build(title, role, subject, body):
    o=[f'<!DOCTYPE html><html lang="hu"><head><meta charset="utf-8"><title>{title}</title>',
       f'<meta name="author" content="Tóth Réka"><style>{CSS}</style></head><body><main>']
    o.append('<header><div class="head"><div><h1>Tóth Réka</h1><p class="role">'+role+'</p></div>'
             '<a class="web" href="https://contentpoet.hu/">contentpoet.hu</a></div>'
             '<p class="contact"><b>E-mail:</b> <a href="mailto:w.tothreka@outlook.hu">w.tothreka@outlook.hu</a> <span class="s">|</span> '
             '<b>Telefon:</b> <a href="tel:+36305291443">+36 30 529 1443</a><br>'
             '<b>LinkedIn:</b> <a href="https://www.linkedin.com/in/rekatoth11/">linkedin.com/in/rekatoth11</a> <span class="s">|</span> '
             '<b>Portfólió:</b> <a class="w" href="https://contentpoet.hu/">contentpoet.hu</a></p></header>')
    o.append('<div class="meta"><span><b>Szerencsejáték Zrt.</b><br>HR / Toborzás</span><span>Budapest, 2026. december 19.</span></div>')
    o.append('<p class="subj">Tárgy: '+subject+'</p>')
    o.append('<section class="body">'+''.join(f'<p>{p}</p>' for p in body)+'</section>')
    o.append('<p class="sign">Üdvözlettel,<br><b>Tóth Réka</b></p>')
    o.append('</main></body></html>')
    return ''.join(o)

ASSIST_BODY = [
 'Tisztelt Hölgyem/Uram!',
 'Szeretném benyújtani jelentkezésemet a Szerencsejáték Zrt. kereskedelmi igazgatóságán meghirdetett asszisztensi pozícióra, amelyben a többéves szervezési, vezetői asszisztensi és projektmenedzsment-tapasztalatomat egy stabil nagyvállalati környezetben kamatoztathatnám.',
 'Jelenleg az Intercontinental Management Kft.-nél dolgozom PR &amp; Marketing Managerként, valamint a CEO személyi asszisztenseként. A marketingfeladatok mellett az ügyvezető napi munkáját is támogatom, részt veszek a vállalat operatív működésében, adminisztratív és szervezési feladatokat látok el, koordinálom a folyamatban lévő projekteket, valamint kapcsolatot tartok a hazai és nemzetközi partnerekkel.',
 'Korábban több mint két éven keresztül virtuális asszisztensként dolgoztam, emellett egy marketingügynökség napi működésének és ügyfélprojektjeinek koordinálásáért is feleltem. Ezek a munkakörök megtanítottak arra, hogyan kezeljek párhuzamosan több feladatot, hogyan állítsak fel prioritásokat, és miként biztosítsam a különböző munkafolyamatok gördülékeny működését.',
 'Szervezőkészségemet a nemzetközi rendezvényszervezés területén is volt alkalmam próbára tenni. Jelenlegi munkám során akár 10–12 napos, több országot érintő rendezvények előkészítésében és lebonyolításában veszek részt, ahol a szállodákkal, helyszínekkel és partnerekkel való egyeztetéstől a logisztikai és adminisztratív feladatokig számos területet kell összehangolnom. Ezekben a helyzetekben különösen fontos a precizitás, a gyors problémamegoldás, a felelősségvállalás és a megfelelő kommunikáció, akár fokozott stresszhelyzetben is.',
 'Mindig is olyan ember voltam, aki magas elvárásokat támaszt önmagával szemben, odafigyel a részletekre, és nem elégszik meg azzal, hogy egy feladat egyszerűen elkészüljön. Szeretem átlátni a folyamatok mögötti összefüggéseket, előre gondolkodni, és olyan rendszereket kialakítani, amelyek megkönnyítik a saját és a kollégáim munkáját.',
 'A technológia iránti érdeklődésem az asszisztensi feladatok ellátásában is előnyt jelent. Magabiztosan használom a digitális munkaszervezési eszközöket, előszeretettel ismerkedem meg új szoftverekkel, automatizációs lehetőségekkel, és saját használatra is fejlesztek olyan alkalmazásokat, amelyek hatékonyabbá teszik a mindennapi munkafolyamatokat. Egy új rendszer vagy munkamódszer elsajátítását nem akadályként, hanem fejlődési lehetőségként élem meg.',
 'Marketinges hátteremnek köszönhetően az adminisztratív feladatok mellett azok üzleti és kommunikációs hátterét is jól értem. Úgy gondolom, hogy ez a szemlélet különösen értékes lehet egy kereskedelmi igazgató mellett, ahol a szervezési készségek mellett az üzleti folyamatok megértése, a diszkréció és az önálló gondolkodás is fontos.',
 'Karrierem jelenlegi szakaszában egy kiszámítható, professzionális munkakörnyezetet keresek, ahol egy nagyobb szakmai közösség tagjaként dolgozhatok. Fontos számomra a nyílt kommunikáció, a konstruktív együttműködés és az, hogy a munkámmal valódi támogatást nyújtsak a vezetőmnek és a kollégáimnak.',
 'A Szerencsejáték Zrt. stabil nagyvállalati háttere, erős munkáltatói márkája és összetett szervezeti működése egyaránt vonzó számomra. Bízom abban, hogy sokrétű tapasztalatommal, rendszerszemléletemmel, megbízhatóságommal és proaktív hozzáállásommal értékes támogatást nyújthatnék a kereskedelmi igazgatóság munkájához.',
 'Örömmel mutatkoznék be személyesen is, és beszélgetnék a közös munka lehetőségeiről.',
]

LETTERS = {
 'letter_hu.html': ('Tóth Réka: cover letter (Szerencsejáték Zrt., CRM kampánymenedzser)', 'CRM kampánymenedzser', 'Jelentkezés a CRM kampánymenedzser pozícióra', CRM_BODY),
 'letter_hu_assist.html': ('Tóth Réka: cover letter (Szerencsejáték Zrt., kereskedelmi igazgatósági asszisztens)', 'Vezetői asszisztens', 'Jelentkezés a kereskedelmi igazgatóság asszisztensi pozíciójára', ASSIST_BODY),
}

if __name__=='__main__':
    for fn,args in LETTERS.items():
        open(os.path.join(HERE,fn),'w',encoding='utf-8').write(build(*args))
    print('ok')
