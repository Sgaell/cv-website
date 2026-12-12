# python3 meta.py in.pdf out.pdf lang "title" "author" "subject" "keywords"
# Adds Info dictionary + XMP metadata, document language, DisplayDocTitle; keeps tags/outline.
import sys, re, pikepdf, datetime
src, out, lang, title, author, subject, keywords = sys.argv[1:8]
outline_spec = sys.argv[8] if len(sys.argv) > 8 else ''
pdf = pikepdf.open(src)
now = datetime.datetime.now(datetime.timezone.utc)
with pdf.open_metadata(set_pikepdf_as_editor=False) as m:
    m['dc:title'] = title
    m['dc:creator'] = [author]
    m['dc:description'] = subject
    m['dc:language'] = [lang]
    m['pdf:Keywords'] = keywords
    m['pdf:Producer'] = 'Chromium (Skia/PDF) + pikepdf'
    m['xmp:CreatorTool'] = 'contentpoet.hu CV builder'
    m['xmp:CreateDate'] = now.isoformat()
    m['xmp:ModifyDate'] = now.isoformat()
pdf.docinfo['/Title'] = title
pdf.docinfo['/Author'] = author
pdf.docinfo['/Subject'] = subject
pdf.docinfo['/Keywords'] = keywords
pdf.docinfo['/Creator'] = 'contentpoet.hu CV builder'
pdf.docinfo['/Producer'] = 'Chromium (Skia/PDF) + pikepdf'
pdf.Root.Lang = pikepdf.String(lang)
if outline_spec:  # 'Title|text to find;;Title|text' -> clean bookmarks pointing at the page containing the text
    import pymupdf
    doc = pymupdf.open(src)
    pages = [re.sub(r'\s+', ' ', p.get_text()) for p in doc]
    with pdf.open_outline() as ol:
        ol.root.clear()
        for item in outline_spec.split(';;'):
            t, find = item.split('|')
            pg = next(i for i, txt in enumerate(pages) if find in txt)
            ol.root.append(pikepdf.OutlineItem(t, pg))
vp = pdf.Root.get('/ViewerPreferences', pikepdf.Dictionary())
vp.DisplayDocTitle = True
pdf.Root.ViewerPreferences = vp
if '/Outlines' in pdf.Root and len(pdf.pages) > 2:
    pdf.Root.PageMode = pikepdf.Name('/UseOutlines')
pdf.save(out, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
print('meta ok', out)
