# QA for the CV PDFs: python3 qa.py <pdf> <source.html> [--ats]
# Multi-parser text extraction, required facts, reading order, Unicode, fonts, metadata, tags, links, bounds.
import sys, re, subprocess, html, difflib, json
import pypdf, pdfplumber, pikepdf
from pdfminer.high_level import extract_text as pdfminer_text
import pymupdf

pdf, src = sys.argv[1], sys.argv[2]
ats = '--ats' in sys.argv
R = {'file': pdf, 'checks': [], 'warn': []}
def ok(name, cond, detail=''):
    R['checks'].append((name, bool(cond), detail))

def norm(t):
    t = t.replace('­', '').replace('ﬁ', 'fi').replace('ﬂ', 'fl')
    return re.sub(r'\s+', ' ', t).strip()

texts = {
  'pdftotext': subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True, text=True).stdout,
  'pypdf': '\n'.join(p.extract_text() or '' for p in pypdf.PdfReader(pdf).pages),
  'pdfminer': pdfminer_text(pdf),
  'pdfplumber': '\n'.join(p.extract_text() or '' for p in pdfplumber.open(pdf).pages),
  'pymupdf': '\n'.join(p.get_text() for p in pymupdf.open(pdf)),
}

must = ['Réka Tóth', 'w.tothreka@outlook.hu', '+36 30 529 1443', 'linkedin.com/in/rekatoth11', 'contentpoet.hu',
        'Legend Rally', 'Balkan Trophy', 'Content Poet', 'Beasy Marketing Agency', 'Corvinus Innovation Research Centre',
        'Eötvös Loránd University', 'Corvinus University of Budapest', 'Székesfehérvár', 'Dunaújváros', 'Albániamagyarul',
        'Állásbörze', 'Karriertuning profilból', 'M Event Management', 'Along', 'Hungarian', 'English', 'Russian', 'Croatian',
        'Google Ads', 'Meta Ads', 'Google Analytics 4', 'Jul 2025', 'Jan 2024', 'May 2025', 'Apr 2022', 'Dec 2023', 'Jul 2018', 'Jan 2020']
if ats:
    must += ['Marketing Strategy', 'Digital Marketing', 'Performance Marketing', 'PPC Campaign Management', 'Social Media Management',
             'Content Strategy', 'Brand Management', 'Marketing Automation', 'AI Solutions', 'Business Process Optimization',
             'CRM Systems', 'Project Management', 'Data Analysis', 'Creative Direction', 'Business Development', 'Event Marketing',
             'PROFESSIONAL SUMMARY', 'PROFESSIONAL EXPERIENCE', 'EDUCATION', 'LANGUAGES', 'TECHNICAL SKILLS',
             'PR and Marketing Manager', 'Founder', 'Executive Manager', 'Virtual Assistant', 'Junior Marketing Manager', 'Event Organiser']
for name, t in texts.items():
    n = norm(t)
    missing = [m for m in must if m not in n and m.upper() not in n]
    ok(f'{name}: required facts extracted ({len(must)})', not missing, 'missing: ' + ', '.join(missing) if missing else '')
    # fragmentation: runs of 4+ single letters separated by spaces (letter-spacing artefacts)
    frag = re.findall(r'(?:\b\w\b ){4,}', n)
    ok(f'{name}: no letter-spaced fragments', not frag, '; '.join(frag[:3]))
    bad = [c for c in set(t) if c in '\ufffd\ufb00\ufb01\ufb02\ufb03\ufb04']
    ok(f'{name}: no replacement or ligature characters', not bad, repr(bad))

# reading order (pdftotext default mode)
order = (['PROFESSIONAL SUMMARY','KEY ACHIEVEMENTS','CORE COMPETENCIES','PROFESSIONAL EXPERIENCE','EDUCATION','AWARDS AND PUBLIC SPEAKING','LANGUAGES','TECHNICAL SKILLS','ADDITIONAL INFORMATION']
         if ats else ['NOT A TRADITIONAL','CAREER','GROWTH YOU CAN','EVENTS THAT RUN','SYSTEMS THAT GIVE','IDEAS I TURNED','CREDENTIALS','BEYOND THE'])
for name, t in texts.items():
    n = norm(t); idx = [n.find(h) if h in n else n.upper().find(h) for h in order]
    ok(f'{name}: section reading order', all(i >= 0 for i in idx) and idx == sorted(idx), str(idx))
    if ats:
        jobs = ['Jul 2025 – Present','Nov 2026 – Present','Jul 2026 – Present','2020 – Present','Jan 2024 – May 2025','Apr 2022 – Dec 2023','Jul 2018 – Jan 2020','Oct 2018 – 2022']
        ji = [n.find(j) for j in jobs]
        ok(f'{name}: job order and en-dash dates', all(i >= 0 for i in ji) and ji == sorted(ji), str(ji))

# compare with source text (word sequence similarity)
s = open(src, encoding='utf-8').read()
s = re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>', ' ', s, flags=re.S)
s = re.sub(r'<head.*?</head>', ' ', s, flags=re.S)
s = norm(html.unescape(re.sub(r'<[^>]+>', ' ', s)))
srcw = s.split()
for name, t in texts.items():
    w = norm(t).split()
    if not ats:  # portfolio: compare as sets of words (layout reorders columns)
        st = lambda x: x.strip('.,;:!?()“”„"\'’').lower()
        lw = set(st(x) for x in w)
        miss = sorted(set(x for x in srcw if len(st(x)) > 3 and st(x) not in lw))
        ok(f'{name}: every source word present', len(miss) == 0, ', '.join(miss[:12]))
    else:
        ratio = difflib.SequenceMatcher(None, srcw, w, autojunk=False).ratio()
        ok(f'{name}: word sequence matches source', ratio > 0.97, f'ratio {ratio:.3f}')
    dup = [x for x in re.findall(r'\b(\w{4,}) \1\b', ' '.join(w))]
    if ats: ok(f'{name}: no doubled words', not dup, ','.join(dup[:5]))
    elif dup: R['warn'].append(f'{name}: adjacent repeated words (side-by-side labels): ' + ','.join(dup[:5]))

# fonts
pf = subprocess.run(['pdffonts', pdf], capture_output=True, text=True).stdout.splitlines()[2:]
ok('fonts: all embedded', all(' yes ' in l.split('Identity-H')[-1] or l.split()[-5] == 'yes' for l in pf), '')
ok('fonts: no Type 3 fonts', not any('Type 3' in l for l in pf), '')
ok('fonts: all have ToUnicode maps', all(l.split()[-3] == 'yes' for l in pf), '')
R['fonts'] = sorted(set(l.split()[0].split('+')[-1] for l in pf))

# metadata, language, tags, outline, links
p = pikepdf.open(pdf)
info = {k: str(v) for k, v in p.docinfo.items()}
R['meta'] = {k: info.get(k, '') for k in ['/Title', '/Author', '/Subject', '/Keywords']}
ok('metadata: title/author/subject/keywords', all(R['meta'].values()))
with p.open_metadata() as m:
    ok('metadata: XMP dc:title', bool(m.get('dc:title')))
ok('document language set', str(p.Root.get('/Lang', '')) != '', str(p.Root.get('/Lang', '')))
ok('DisplayDocTitle', bool(p.Root.get('/ViewerPreferences', {}).get('/DisplayDocTitle', False)))
ok('tagged: MarkInfo/Marked', bool(p.Root.get('/MarkInfo', {}).get('/Marked', False)))
ok('tagged: StructTreeRoot', '/StructTreeRoot' in p.Root)
types = {}; figs_no_alt = 0
def walk(e, depth=0):
    global figs_no_alt
    if depth > 60: return
    if isinstance(e, pikepdf.Dictionary):
        st = e.get('/S')
        if st is not None:
            types[str(st)] = types.get(str(st), 0) + 1
            if str(st) == '/Figure' and '/Alt' not in e: figs_no_alt += 1
        k = e.get('/K')
        if k is not None: walk(k, depth + 1)
    elif isinstance(e, pikepdf.Array):
        for x in e: walk(x, depth + 1)
if '/StructTreeRoot' in p.Root: walk(p.Root.StructTreeRoot.get('/K'))
R['struct'] = dict(sorted(types.items(), key=lambda x: -x[1])[:16])
ok('tags: headings present', any(t in types for t in ['/H1', '/H2', '/H3']))
ok('tags: lists present', '/L' in types or '/LI' in types)
ok('tags: figures have alt text', figs_no_alt == 0, f'{figs_no_alt} without /Alt')
outl = []
with p.open_outline() as o:
    def ow(items, d=0):
        for it in items: outl.append('  ' * d + it.title); ow(it.children, d + 1)
    ow(o.root)
R['outline'] = outl
ok('bookmarks present', len(outl) > 0, f'{len(outl)} entries')
links = []
for i, pg in enumerate(p.pages):
    for a in pg.get('/Annots', []):
        if a.get('/Subtype') == '/Link' and '/A' in a and '/URI' in a.A:
            links.append((i + 1, str(a.A.URI)))
R['links'] = sorted(set(u for _, u in links))
ok('links: all http(s)/mailto/tel', all(re.match(r'^(https://|mailto:|tel:\+)', u) for u in R['links']), '')
ok('links: email, phone, LinkedIn, website present', all(any(k in u for u in R['links']) for k in ['mailto:w.tothreka', 'tel:+36305291443', 'linkedin.com/in/rekatoth11', 'contentpoet.hu']))

# bounds: no text closer than 6 mm to the page edge (17 pt), cover excluded
with pdfplumber.open(pdf) as d:
    out = []
    for i, pg in enumerate(d.pages):
        if not ats and i == 0: continue
        for c in pg.chars:
            if c['x0'] < 17 or c['x1'] > pg.width - 17 or c['top'] < 17 or c['bottom'] > pg.height - 17:
                out.append((i + 1, c['text']))
    ok('bounds: all text inside a 6 mm safe area', not out, str(out[:8]))
    R['pages'] = len(d.pages)

passed = sum(1 for c in R['checks'] if c[1]); total = len(R['checks'])
print(f"== {pdf}: {passed}/{total} checks passed, {R['pages']} pages")
for n, c, dtl in R['checks']:
    if not c: print('  FAIL', n, dtl)
for wn in R['warn']: print('  note', wn)
print('  fonts:', ', '.join(R['fonts']))
print('  meta:', json.dumps(R['meta'], ensure_ascii=False)[:300])
print('  struct:', R['struct'])
print('  outline:', R['outline'][:14])
print('  links:', R['links'])
import os; os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)),'qa'),exist_ok=True); json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'qa',os.path.basename(pdf)+'.qa.json'), 'w'), ensure_ascii=False, indent=1, default=str)
