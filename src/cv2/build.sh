#!/bin/bash
# Builds both CV PDFs into the repo root: bash src/cv2/build.sh  (run from anywhere)
set -e
cd "$(dirname "$0")"
OUT=../..
python3 ats.py && python3 pf.py
node render.js ats_en.html /tmp/ats_en.pdf
node render.js pf_en.html /tmp/pf_en.pdf
python3 meta.py /tmp/ats_en.pdf $OUT/Reka-Toth-Professional-CV-EN.pdf en-GB \
  "Réka Tóth: Professional CV (Marketing & Project Manager)" "Réka Tóth" \
  "Professional CV of Réka Tóth, marketing and project manager: digital marketing, performance marketing, marketing automation, AI solutions, project and event management." \
  "Réka Tóth, CV, resume, marketing manager, project manager, marketing strategy, digital marketing, performance marketing, PPC campaign management, Meta Ads, Google Ads, social media management, content strategy, brand management, marketing automation, AI solutions, business process optimization, CRM systems, project management, data analysis, creative direction, business development, event marketing, Budapest, Hungary" \
  "Contact|Location:;;Professional Summary|PROFESSIONAL SUMMARY;;Key Achievements|KEY ACHIEVEMENTS;;Core Competencies|CORE COMPETENCIES;;Professional Experience|PROFESSIONAL EXPERIENCE;;Education|EDUCATION;;Awards and Public Speaking|AWARDS AND PUBLIC SPEAKING;;Languages|LANGUAGES;;Technical Skills|TECHNICAL SKILLS;;Additional Information|ADDITIONAL INFORMATION"
python3 meta.py /tmp/pf_en.pdf $OUT/Reka-Toth-Extended-Portfolio-EN.pdf en-GB \
  "Réka Tóth: Extended Portfolio" "Réka Tóth" \
  "Extended portfolio of Réka Tóth: career timeline, growth and performance marketing case studies, events and operations, technology, AI and automation, own products, creative work and credentials." \
  "Réka Tóth, portfolio, marketing, performance marketing, case studies, event management, rally logistics, marketing automation, AI solutions, process optimization, entrepreneurship, Along, M Event Management, Content Poet, creative direction" \
  "Cover|Marketing, projects and the systems;;01 Positioning|NOT A TRADITIONAL;;02 Career|CAREER;;03 Growth and performance|GROWTH YOU CAN;;04 Events and operations|EVENTS THAT RUN;;05 Technology and AI|SYSTEMS THAT GIVE;;06 Founder and creative work|IDEAS I TURNED;;07 Credentials|CREDENTIALS;;08 Beyond the CV and contact|BEYOND THE"
# Hungarian versions (Réka's own text, Szerencsejáték Zrt. green theme)
python3 ats_hu.py
node render.js ats_hu.html /tmp/ats_hu.pdf
node render.js pf_hu.html /tmp/pf_hu.pdf
python3 meta.py /tmp/ats_hu.pdf $OUT/Toth-Reka-Oneletrajz-HU.pdf hu-HU \
  "Tóth Réka: szakmai önéletrajz (marketing- és projektmenedzser)" "Tóth Réka" \
  "Tóth Réka marketing- és projektmenedzser szakmai önéletrajza: digitális marketing, brand building, marketing automation és projektmenedzsment." \
  "Tóth Réka, önéletrajz, CV, marketingmenedzser, projektmenedzser, PR- és marketingmenedzser, digitális marketing, brand building, marketing automation, marketingstratégia, social media, PR, content strategy, copywriting, e-mail marketing, influencer marketing, event marketing, performance marketing, PPC, Meta Ads, Google Ads, GA4, Search Console, SEO, data analytics, AI agentek, CRM, WordPress, no-code, projektmenedzsment, creative direction, üzletfejlesztés, Budapest, Székesfehérvár, Dunaújváros" \
  "Elérhetőség|Munkavégzés helye:;;Szakmai profil|SZAKMAI PROFIL;;Kiemelt eredmények|KIEMELT EREDMÉNYEK;;Szakmai tapasztalat|SZAKMAI TAPASZTALAT;;Szakmai kompetenciák|SZAKMAI KOMPETENCIÁK;;Szakmai tapasztalat (folytatás)|FOLYTATÁS;;Saját termékprojektek|SAJÁT TERMÉKPROJEKTEK;;Tanulmányok|TANULMÁNYOK;;Szakmai elismerések és előadások|SZAKMAI ELISMERÉSEK;;Nyelvtudás és eszközismeret|NYELVTUDÁS ÉS"
python3 meta.py /tmp/pf_hu.pdf $OUT/Toth-Reka-Portfolio-HU.pdf hu-HU \
  "Tóth Réka: portfólió" "Tóth Réka" \
  "Tóth Réka portfóliója: szakmai profil, karrier, növekedési esettanulmányok, rendezvények és projektek, technológia és automatizáció, saját termékek, kreatív munkák, végzettség és szakmai elismerések." \
  "Tóth Réka, portfólió, marketing, performance marketing, esettanulmányok, rendezvényszervezés, rally-logisztika, marketing automation, AI agentek, projektmenedzsment, product thinking, Along, M Event Management, Content Poet, creative direction" \
  "Borító|A kreatív ötlettől;;01 Szakmai profil|KREATÍV GONDOLKODÁS;;02 Karrier|PÁLYÁM;;03 Növekedés és eredmények|A STRATÉGIA;;04 Rendezvények és projektek|A TERVEZŐASZTALTÓL;;05 Technológia és automatizáció|TÖBB IDŐ AZ;;06 Saját termékek és kreatív munka|AZ ÖTLETTŐL;;07 Végzettség és szakmai elismerések|VÉGZETTSÉG ÉS;;08 Ismerj meg közelebbről|A SZÁMOK MÖGÖTT"
# legacy filenames keep old shared links working
cp $OUT/Reka-Toth-Professional-CV-EN.pdf $OUT/reka-toth-cv.pdf
cp $OUT/Reka-Toth-Extended-Portfolio-EN.pdf $OUT/reka-toth-cv-full.pdf
