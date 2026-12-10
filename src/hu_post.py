# Hungarian typographic pass on built HU pages: keep short articles/conjunctions with the next word (nbsp)
import re,sys
P='/mnt/project-files/contentpoet/'
pages=['hu.html','szolgaltatasok.html','kozossegi-media.html','hirdeteskezeles.html']
pat=re.compile(r'(?<![\wÀ-ſ])(a|az|A|Az|egy|Egy|és|s|e|ha|is|nem|Nem) (?=[\wÀ-ſ„(0-9])')
for f in pages:
  s=open(P+f,encoding='utf-8').read();n=0
  out=[];pos=0
  # split into tags and text, skipping script/style/textarea contents
  for m in re.finditer(r'<(script|style|textarea|title)\b.*?</\1>|<[^>]+>',s,re.S):
    txt=s[pos:m.start()]
    new,k=pat.subn(lambda x:x.group(1)+' ',txt);n+=k
    out.append(new);out.append(m.group(0));pos=m.end()
  t=s[pos:];new,k=pat.subn(lambda x:x.group(1)+' ',t);n+=k;out.append(new)
  open(P+f,'w',encoding='utf-8').write(''.join(out));print(f,n)
