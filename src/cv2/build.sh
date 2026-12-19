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
# Hungarian versions
node render.js ats_hu.html /tmp/ats_hu.pdf
node render.js pf_hu.html /tmp/pf_hu.pdf
python3 meta.py /tmp/ats_hu.pdf $OUT/Toth-Reka-Oneletrajz-HU.pdf hu-HU \
  "Tóth Réka: szakmai önéletrajz (marketing- és projektmenedzser)" "Tóth Réka" \
  "Tóth Réka marketing- és projektmenedzser szakmai önéletrajza: digitális marketing, performance marketing, marketingautomatizáció, AI-megoldások, projekt- és rendezvényszervezés." \
  "Tóth Réka, önéletrajz, CV, marketingmenedzser, projektmenedzser, marketingstratégia, digitális marketing, performance marketing, PPC, Meta Ads, Google Ads, közösségimédia-menedzsment, tartalomstratégia, márkaépítés, PR, marketingautomatizáció, AI-megoldások, folyamatoptimalizálás, CRM, projektmenedzsment, adatelemzés, kreatív irányítás, üzletfejlesztés, rendezvényszervezés, rendezvénymarketing, Budapest, Székesfehérvár" \
  "Elérhetőség|Munkavégzés helye:;;Szakmai összefoglaló|SZAKMAI ÖSSZEFOGLALÓ;;Kiemelt eredmények|KIEMELT EREDMÉNYEK;;Kompetenciák|KOMPETENCIÁK;;Szakmai tapasztalat|SZAKMAI TAPASZTALAT;;Tanulmányok|TANULMÁNYOK;;Díjak és előadások|DÍJAK ÉS ELŐADÁSOK;;Nyelvtudás|NYELVTUDÁS;;Szoftverismeret|SZOFTVERISMERET;;Egyéb információk|EGYÉB INFORMÁCIÓK"
python3 meta.py /tmp/pf_hu.pdf $OUT/Toth-Reka-Portfolio-HU.pdf hu-HU \
  "Tóth Réka: bővített portfólió" "Tóth Réka" \
  "Tóth Réka bővített portfóliója: karrier, növekedési és performance esettanulmányok, rendezvények és működés, technológia, AI és automatizáció, saját termékek, kreatív munkák és végzettség." \
  "Tóth Réka, portfólió, marketing, performance marketing, esettanulmányok, rendezvényszervezés, rali-logisztika, marketingautomatizáció, AI-megoldások, folyamatoptimalizálás, vállalkozás, Along, M Event Management, Content Poet, kreatív irányítás" \
  "Borító|Marketing, projektek és;;01 Pozicionálás|NEM A MEGSZOKOTT;;02 Karrier|KARRIER;;03 Növekedés és eredmények|MÉRHETŐ;;04 Rendezvények és működés|RENDEZVÉNYEK, AMELYEK;;05 Technológia és AI|RENDSZEREK, AMELYEK;;06 Saját termékek és kreatív munka|ÖTLETEK, AMELYEKBŐL;;07 Végzettség és díjak|VÉGZETTSÉG ÉS DÍJAK;;08 Az önéletrajzon túl és elérhetőség|AZ ÖNÉLETRAJZON"
# legacy filenames keep old shared links working
cp $OUT/Reka-Toth-Professional-CV-EN.pdf $OUT/reka-toth-cv.pdf
cp $OUT/Reka-Toth-Extended-Portfolio-EN.pdf $OUT/reka-toth-cv-full.pdf
