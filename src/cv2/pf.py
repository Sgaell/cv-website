# Extended Portfolio (English) -> pf_en.html, rendered by render.js (A4, tagged, bookmarks)
import os, base64, io
from pf_copy import EN
from pf_copy_hu import HU
HERE = os.path.dirname(os.path.abspath(__file__))

def qr_svg(url):
    import qrcode, qrcode.image.svg
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=0)
    s = img.to_string().decode()
    s = s[s.find('<svg'):]
    return s.replace('<svg ', '<svg role="img" aria-label="QR code: contentpoet.hu" ')

CSS = r"""
@font-face{font-family:'DMSansCV';src:url(fonts/DMSansCV-400.ttf);font-weight:400}
@font-face{font-family:'DMSansCV';src:url(fonts/DMSansCV-500.ttf);font-weight:500}
@font-face{font-family:'DMSansCV';src:url(fonts/DMSansCV-600.ttf);font-weight:600}
@font-face{font-family:'DMSansCV';src:url(fonts/DMSansCV-700.ttf);font-weight:700}
@font-face{font-family:'Anton';src:url(fonts/Anton-Regular.ttf)}
@font-face{font-family:'Serif';src:url(fonts/InstrumentSerif-Italic.ttf);font-style:italic}
@font-face{font-family:'Serif';src:url(fonts/InstrumentSerif-Regular.ttf);font-style:normal}
@page{size:A4;margin:0}
:root{--ink:#1C1C1E;--paper:#F6F3EE;--rose:#D58A94;--roseD:#A9505D;--teal:#2BB5A8;--tealD:#17796F;--lilac:#B9A4F2;--peach:#F6B48F;--mint:#A8E6CF;--sun:#F7D070;--mute:#5E5E66;--line:#D9D3CA;--card:#EFEAE2}
*{box-sizing:border-box;margin:0;padding:0}
html{font-family:'DMSansCV',Arial,sans-serif;color:var(--ink);font-size:9.3pt;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact;hyphens:manual;font-variant-ligatures:none;font-feature-settings:'liga' 0,'clig' 0}
body{background:#777}
a{color:inherit;text-decoration:none}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;background:var(--paper);break-after:page;page-break-after:always}
.page:last-child{break-after:auto}
.in{position:absolute;inset:17mm 16mm 16mm 16mm}
.run{position:absolute;top:8.5mm;left:16mm;right:16mm;display:flex;justify-content:space-between;font-size:7pt;color:var(--mute);border-bottom:.5pt solid var(--line);padding-bottom:2mm}
.run b{font-weight:600;color:var(--ink)}
.foot{position:absolute;bottom:8mm;left:16mm;right:16mm;display:flex;justify-content:space-between;font-size:7pt;color:var(--mute)}
.ch{font-family:'Anton';font-size:9pt;color:var(--roseD);display:block;margin-bottom:2mm}
h1{font-family:'Anton';font-weight:400;font-size:33pt;line-height:1.02;text-transform:uppercase}
h1 .s{font-family:'Serif';font-style:italic;text-transform:none;font-size:1.06em;color:var(--roseD)}
h2{font-family:'Anton';font-weight:400;font-size:14pt;line-height:1.1;text-transform:uppercase;margin-bottom:1.6mm}
h3{font-size:9.6pt;font-weight:700;line-height:1.25}
.lede{font-family:'Serif';font-size:15pt;line-height:1.22;color:var(--ink)}
.k{font-size:7pt;font-weight:600;text-transform:uppercase;color:var(--mute)}
p+p{margin-top:2mm}
.muted{color:var(--mute)}
.rule{border-top:.6pt solid var(--line)}
.big{font-family:'Anton';font-weight:400;line-height:.92}
.nw{white-space:nowrap}
.tag{display:inline-block;font-size:7pt;font-weight:600;padding:.7mm 2.2mm;border-radius:9mm;background:var(--card);margin:0 1mm 1.2mm 0}
figure{position:relative}
figure img{display:block;width:100%;height:100%;object-fit:cover}
figcaption{font-size:6.8pt;color:var(--mute);margin-top:1.2mm;line-height:1.3}
ul.clean{list-style:none}
ul.dots{padding-left:3.4mm}
ul.dots li{margin-bottom:1mm}
ul.dots li::marker{color:var(--rose)}

/* COVER */
.cover{background:linear-gradient(180deg,#AEB1B4 0%,#B8BBBE 30%,#BBBEC1 60%,#B5B8BB 100%)}
.cover .ph{position:absolute;left:-42mm;bottom:0;width:300mm;height:200mm;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 30mm);mask-image:linear-gradient(180deg,transparent 0,#000 30mm)}
.cover .ph img{width:100%;height:100%;object-fit:cover;display:block}
.cover .top{position:absolute;top:12mm;left:16mm;right:16mm;display:flex;justify-content:space-between;font-size:7.5pt;font-weight:600}
.cover h1.name{position:absolute;top:20mm;left:15mm;font-size:80pt;line-height:1.0;color:var(--ink);letter-spacing:-.005em}
.cover .tagline{position:absolute;top:82mm;left:16mm;width:120mm;font-family:'Serif';font-style:italic;font-size:19pt;line-height:1.1}
.cover .role{position:absolute;left:16mm;bottom:72mm;width:56mm;font-family:'Anton';font-size:13pt;line-height:1.1;text-transform:uppercase}
.cover .idx{position:absolute;left:16mm;bottom:16mm;width:56mm;font-size:7.6pt;line-height:1.7}
.cover .idx li{display:flex;gap:2.4mm;border-top:.5pt solid rgba(28,28,30,.25)}
.cover .idx li span{font-family:'Anton';color:var(--roseD);width:6mm}
.cover .stamp{position:absolute;right:14mm;top:78mm;width:30mm;height:30mm;border-radius:50%;background:var(--rose);color:var(--ink);display:flex;align-items:center;justify-content:center;text-align:center;font-family:'Anton';font-size:8.6pt;line-height:1.05;transform:rotate(-8deg);text-transform:uppercase}

/* P2 positioning */
.pos-top{display:grid;grid-template-columns:72mm 1fr;gap:9mm;margin-top:8mm}
.pos-top .lede{font-size:21pt;line-height:1.1}
.pos-top p{font-size:9.4pt}
.venn{display:grid;grid-template-columns:72mm 1fr;gap:7mm;margin-top:14mm;align-items:center}
.venn svg{width:72mm;height:72mm;display:block}
.vw{position:relative;width:72mm;height:72mm}
.vn,.vc{position:absolute;transform:translate(-50%,-50%);font-family:'Anton';line-height:1;text-align:center}
.vn{font-size:10pt}
.vc{left:50%;top:50%;color:#fff;font-size:9pt;line-height:1.15}
.vc em{font-style:normal;color:var(--rose)}
.int{display:grid;grid-template-columns:1fr 1fr;gap:4.4mm 6mm}
.int div{border-top:1.2pt solid var(--c);padding-top:1.6mm}
.int b{display:block;font-size:9.2pt;line-height:1.2;margin-bottom:.8mm}
.int span{font-size:8.3pt;color:var(--mute);line-height:1.35;display:block}
.figs{position:absolute;left:0;right:0;bottom:0;display:grid;grid-template-columns:repeat(6,1fr);border-top:.6pt solid var(--ink)}
.figs div{padding:3mm 2.4mm 0 0}
.figs b{font-family:'Anton';font-weight:400;font-size:28pt;line-height:1;display:block}
.figs span{font-size:7.2pt;color:var(--mute);line-height:1.25;display:block;margin-top:1mm}
.pull{margin-top:15mm;display:grid;grid-template-columns:8mm 1fr;gap:2mm;align-items:start}
.pull i{font-family:'Serif';font-size:44pt;line-height:.8;color:var(--rose)}
.pull p{font-family:'Serif';font-style:italic;font-size:19pt;line-height:1.15}
.look{margin-top:13mm;display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;background:var(--card);border-radius:3mm;padding:4mm 5mm}
.look b{font-size:7pt;text-transform:uppercase;color:var(--mute);font-weight:600;display:block;margin-bottom:.8mm}
.look span{font-size:8.6pt;line-height:1.35;display:block}

/* P3 timeline */
.tl{position:relative;margin-top:9mm;height:78mm}
.tl .ax{position:absolute;left:30mm;right:0;top:0;height:100%}
.tl .yr{position:absolute;top:0;bottom:0;border-left:.5pt solid var(--line)}
.tl .yr span{position:absolute;top:-4.2mm;left:-3.5mm;font-size:6.8pt;color:var(--mute);font-weight:600}
.tl .now{position:absolute;top:-1mm;bottom:0;border-left:1pt dashed var(--roseD)}
.tl .now span{position:absolute;bottom:-4.4mm;left:-3mm;font-size:6.6pt;color:var(--roseD);font-weight:700}
.tl .lane{position:absolute;left:0;width:28mm;font-family:'Anton';font-size:9pt;text-transform:uppercase;line-height:1.1}
.tl .lane small{display:block;font-family:'DMSansCV';font-size:6.6pt;color:var(--mute);text-transform:none}
.tl .bar{position:absolute;height:5.6mm;border-radius:1.4mm;font-size:6.6pt;font-weight:600;line-height:5.6mm;padding:0 1.4mm;white-space:nowrap;overflow:hidden;color:var(--ink)}
.tl .bar.lab{overflow:visible}
.tl .bar.lab span{position:absolute;left:100%;margin-left:1.2mm}
.tl .bar.labl{overflow:visible}
.tl .bar.labl span{position:absolute;right:100%;margin-right:1.2mm}
.tl .pin{position:absolute;width:2.6mm;height:2.6mm;border-radius:50%;background:var(--ink)}
.roles{display:grid;grid-template-columns:1fr 1fr;gap:0 8mm;margin-top:12mm}
.role-i{display:grid;grid-template-columns:23mm 1fr;gap:3mm;padding:3mm 0;border-top:.5pt solid var(--line);break-inside:avoid}
.role-i time{font-size:7.4pt;font-weight:600;color:var(--roseD);line-height:1.3}
.role-i h3{font-size:8.8pt}
.role-i p{font-size:7.9pt;color:var(--mute);line-height:1.35;margin-top:.5mm}

/* case layout */
.cases{display:grid;gap:7.5mm;margin-top:8mm}
.case{display:grid;grid-template-columns:58mm 1fr;gap:7mm;padding-top:4mm;border-top:.6pt solid var(--ink);break-inside:avoid}
.case .vis{background:var(--card);border-radius:3mm;padding:4mm;min-height:40mm;position:relative}
.case .cs{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:2mm}
.case .cs b{display:block;font-size:6.8pt;text-transform:uppercase;color:var(--roseD);margin-bottom:.6mm}
.case .cs span{font-size:8.2pt;line-height:1.38;display:block}
.bars2{display:flex;align-items:flex-end;gap:5mm;height:30mm;margin-top:3mm;padding:0 3mm;border-bottom:.6pt solid var(--ink)}
.bars2 div{flex:1;border-radius:1.6mm 1.6mm 0 0;position:relative}
.bars2 div span{position:absolute;top:-5.2mm;left:0;right:0;text-align:center;font-family:'Anton';font-size:12pt}
.bars2l{display:flex;gap:5mm;padding:1.2mm 3mm 0}
.bars2l span{flex:1;text-align:center;font-size:6.6pt;color:var(--mute);line-height:1.2}
.hb{margin-top:2.4mm}
.hb .r{display:grid;grid-template-columns:15mm 1fr;align-items:center;gap:2mm;margin-bottom:2mm;font-size:6.8pt;color:var(--mute)}
.hb .t{height:4.4mm;background:rgba(28,28,30,.08);border-radius:1mm;position:relative}
.hb .t i{position:absolute;left:0;top:0;bottom:0;border-radius:1mm}
.hb .t em{position:absolute;right:1.4mm;top:0;line-height:4.4mm;font-style:normal;font-weight:700;font-size:6.8pt;color:var(--ink)}
.days{position:relative;height:9mm;margin-top:3mm;border-top:.6pt solid var(--ink)}
.days span{position:absolute;top:1mm;font-size:6.4pt;color:var(--mute);transform:translateX(-50%)}
.days i{position:absolute;top:-1.3mm;width:2.6mm;height:2.6mm;border-radius:50%;transform:translateX(-50%)}
.toolkit{margin-top:6mm;display:grid;grid-template-columns:1fr 1fr 1fr;gap:5mm;padding:4mm 5mm;background:var(--ink);color:#F3EFE9;border-radius:3mm}
.toolkit h2{color:#fff;font-size:11pt}
.toolkit b{display:block;font-size:6.8pt;text-transform:uppercase;color:var(--rose);margin-bottom:.8mm}
.toolkit span{font-size:8pt;line-height:1.38;display:block}
.toolkit a{border-bottom:.5pt solid var(--rose)}

/* events */
.ev-hero{display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin-top:7mm}
.roadbook{background:var(--ink);color:#F3EFE9;border-radius:3mm;padding:5mm;position:relative;overflow:hidden}
.roadbook .k{color:var(--rose)}
.rb-g{display:grid;grid-template-columns:1fr 1fr;gap:6mm 3mm;margin-top:5mm}
.rb-g b{font-family:'Anton';font-weight:400;font-size:36pt;line-height:.95;display:block;color:#fff}
.rb-g span{font-size:7.6pt;color:#CFCAC2;display:block}
.route{margin-top:4mm;height:9mm;position:relative}
.route svg{width:100%;height:100%}
.ev-photos{display:grid;grid-template-columns:1.3fr 1fr;grid-template-rows:47mm 47mm;gap:3mm}
.ev-photos figure:first-child{grid-row:1/3}
.ev-photos figure{border-radius:2mm;overflow:hidden}
.ev-photos figcaption{position:absolute;left:0;right:0;bottom:0;padding:5mm 2mm 1.4mm;margin:0;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.6));font-size:6.4pt}
.ev-list{display:grid;grid-template-columns:repeat(3,1fr);gap:6mm;margin-top:9mm}
.ev-list div{border-top:1.2pt solid var(--c);padding-top:2mm}
.ev-list b.n{font-family:'Anton';font-weight:400;font-size:22pt;line-height:1;display:block;margin-bottom:1mm}
.ev-list p{font-size:8.5pt;line-height:1.4}
.strip{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-top:9mm}
.strip figure{height:52mm;border-radius:2mm;overflow:hidden}
.strip figcaption{position:absolute;left:0;right:0;bottom:0;padding:4mm 1.6mm 1.2mm;margin:0;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.6));font-size:6.2pt}

/* tech */
.tech-top{display:grid;grid-template-columns:56mm 1fr;gap:7mm;margin-top:7mm;align-items:stretch}
.h25{background:var(--mint);border-radius:3mm;padding:5mm;position:relative}
.h25 b.n{font-family:'Anton';font-weight:400;font-size:64pt;line-height:.9;display:block}
.h25 b.n small{font-size:26pt}
.h25 p{font-size:8.6pt;font-weight:600;margin-top:1mm}
.h25 ul{margin-top:3mm;list-style:none;display:flex;flex-wrap:wrap;gap:1.2mm}
.h25 li{font-size:6.8pt;font-weight:600;background:rgba(255,255,255,.6);border-radius:9mm;padding:.6mm 2mm}
.flows{display:grid;gap:3.4mm}
.flow{display:grid;grid-template-columns:47mm 7mm 1fr;align-items:center;gap:2mm;padding-bottom:3.4mm;border-bottom:.5pt solid var(--line)}
.flow:last-child{border-bottom:0;padding-bottom:0}
.flow .bf{display:flex;flex-wrap:wrap;gap:1mm}
.flow .bf s{font-size:6.8pt;color:#6E6E75;background:#E8E3DB;border-radius:1mm;padding:.4mm 1.4mm;text-decoration-color:rgba(169,80,93,.7)}
.flow .ar{font-family:'Anton';color:var(--roseD);font-size:12pt;text-align:center}
.flow h3{font-size:9pt}
.flow p{font-size:7.9pt;color:var(--mute);line-height:1.35}
.motto{margin-top:7mm;display:grid;grid-template-columns:1fr 1fr;gap:8mm;padding-top:5mm;border-top:.6pt solid var(--ink)}
.motto .lede{font-size:20pt;line-height:1.08}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;margin-top:8mm}
.steps div{position:relative;padding-top:9mm}
.steps b.n{position:absolute;top:0;left:0;font-family:'Anton';font-weight:400;font-size:20pt;line-height:1;color:var(--roseD)}
.steps div:not(:last-child)::after{content:'';position:absolute;top:4mm;left:11mm;right:-2mm;border-top:.8pt dashed var(--rose)}
.steps h3{font-size:8.8pt}
.steps p{font-size:7.9pt;color:var(--mute);line-height:1.38;margin-top:.6mm}
.ai3{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:7mm}
.ai3 div{background:var(--card);border-radius:3mm;padding:4mm}
.ai3 b.k{display:block;margin-bottom:1mm;color:var(--tealD)}
.ai3 p{font-size:8.1pt;line-height:1.38}

/* founder */
.fd{display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin-top:7mm}
.prod{border-radius:3mm;overflow:hidden;background:var(--card);display:flex;flex-direction:column}
.prod .pv{height:52mm;position:relative;display:flex;gap:2mm;padding:3mm;background:#22343A}
.prod .pv img{flex:1;min-width:0;height:100%;object-fit:cover;border-radius:1.6mm}
.prod .pv.m{background:var(--ink);color:#fff;flex-direction:column;justify-content:space-between;padding:5mm}
.prod .pv.m b.lg{font-family:'Anton';font-weight:400;font-size:40pt;line-height:.9;color:var(--rose)}
.prod .pv.m .mods{display:flex;flex-wrap:wrap;gap:1.2mm}
.prod .pv.m .mods span{font-size:6.8pt;border:.5pt solid rgba(255,255,255,.4);border-radius:9mm;padding:.5mm 2mm;color:#E9E4DC}
.prod .tx{padding:4mm}
.prod .tx .k{color:var(--roseD)}
.prod .tx p{font-size:8.2pt;line-height:1.4;margin-top:1mm}
.prod .tx a{font-weight:600;border-bottom:.5pt solid var(--rose)}
.cp{margin-top:6mm;display:grid;grid-template-columns:44mm 1fr;gap:6mm;padding-top:4mm;border-top:.6pt solid var(--ink)}
.cp .big{font-size:40pt}
.cp p{font-size:8.4pt;line-height:1.42}
.cw{display:grid;grid-template-columns:repeat(5,1fr);gap:3mm;margin-top:5mm}
.cw figure{height:44mm;border-radius:2mm;overflow:hidden;background:var(--card)}
.cw figcaption{font-size:6.4pt;margin-top:1mm}
.cw .c{display:flex;flex-direction:column}
.webs{margin-top:6mm;display:flex;flex-wrap:wrap;gap:2mm;align-items:center}
.webs .k{margin-right:2mm}
.webs a{font-size:8pt;font-weight:600;border:.6pt solid var(--ink);border-radius:9mm;padding:.8mm 3mm}

/* credentials */
.cr{display:grid;grid-template-columns:1fr 1fr;gap:7mm;margin-top:7mm}
.blk{break-inside:avoid}
.blk h2{padding-bottom:1.4mm;border-bottom:.6pt solid var(--ink);margin-bottom:2.4mm}
.ed{margin-bottom:3mm}
.ed h3{font-size:9pt}
.ed time{font-size:7.4pt;font-weight:600;color:var(--roseD)}
.ed p{font-size:8pt;color:var(--mute);line-height:1.38;margin-top:.4mm}
.aw li{display:grid;grid-template-columns:11mm 1fr;gap:2mm;margin-bottom:2.4mm;font-size:8pt;line-height:1.38}
.aw li b.big{font-size:15pt;color:var(--roseD)}
.lg4 .l{display:grid;grid-template-columns:20mm 1fr 10mm;align-items:center;gap:2mm;margin-bottom:1.8mm;font-size:8.2pt}
.lg4 .sc{display:grid;grid-template-columns:repeat(6,1fr);gap:.8mm}
.lg4 .sc i{height:2.2mm;border-radius:.6mm;background:#E2DDD5}
.lg4 .sc i.on{background:var(--teal)}
.lg4 .l b{font-size:7.6pt;text-align:right}
.eco{display:grid;grid-template-columns:30mm 1fr;gap:1.4mm 3mm;font-size:7.9pt;line-height:1.35}
.eco b{font-size:7pt;text-transform:uppercase;color:var(--mute);font-weight:600;padding-top:.3mm}
.spk{display:grid;grid-template-columns:1fr;gap:3mm}
.spk figure{height:50mm;border-radius:2mm;overflow:hidden}
.spk li{font-size:8pt;line-height:1.38;margin-bottom:1.6mm}
.clients{font-size:7.9pt;line-height:1.55;color:var(--ink)}
.spk figure img{object-position:70% 30%}
.gtk li{font-size:8pt;line-height:1.4;margin-bottom:1.6mm}

/* back */
.back{background:var(--ink);color:#F3EFE9}
.back .run,.back .foot{color:#A9A49C;border-color:#3A3A3E}
.back .run b{color:#fff}
.back h1{color:#fff}
.quote{margin-top:7mm;display:grid;grid-template-columns:12mm 1fr;gap:3mm}
.quote .qm{font-family:'Serif';font-size:60pt;line-height:.8;color:var(--rose)}
.quote blockquote{font-family:'Serif';font-size:12.4pt;line-height:1.3;color:#F3EFE9}
.quote blockquote mark{background:none;color:var(--rose)}
.quote cite{display:block;font-style:normal;font-size:7.6pt;color:#A9A49C;margin-top:2.4mm}
.bw{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:8mm}
.bw figure{height:50mm;border-radius:2mm;overflow:hidden;margin-bottom:3mm}
.bw div{border-top:1.2pt solid var(--c);padding-top:3mm}
.bw b.n{font-family:'Anton';font-weight:400;font-size:20pt;line-height:1;color:#fff;display:block}
.bw p{font-size:7.9pt;color:#CFCAC2;line-height:1.4;margin-top:1mm}
.cta{position:absolute;left:0;right:0;bottom:0;display:grid;grid-template-columns:44mm 1fr 30mm;gap:7mm;align-items:end;padding-top:6mm;border-top:.6pt solid #3A3A3E}
.cta figure{height:55mm;border-radius:2.4mm;overflow:hidden}
.cta h2{font-size:34pt;color:#fff;line-height:.95;margin-bottom:3mm}
.cta ul{list-style:none;font-size:8.6pt;line-height:1.75}
.cta ul a{border-bottom:.5pt solid var(--rose)}
.cta ul b{display:inline-block;width:19mm;font-size:6.8pt;text-transform:uppercase;color:#A9A49C;font-weight:600}
.cta .qr{background:#fff;padding:2.4mm;border-radius:2mm}
.cta .qr svg{width:100%;height:auto;display:block}
.cta .qr small{display:block;color:var(--ink);font-size:6pt;text-align:center;margin-top:1mm;font-weight:600}
"""

def run(T, n, chap):
    return f'<div class="run" aria-hidden="true"><span><b>{T["name"]}</b> · {T["pf"]}</span><span>{n} · {chap}</span></div>'

def foot(T, n):
    return f'<div class="foot"><a href="https://contentpoet.hu/"><span>contentpoet.hu</span></a><span>{n:02d}</span></div>'

def img(f):
    return f'img/{f}'

def build(T):
    o=[f'<!DOCTYPE html><html lang="{T["lang"]}"><head><meta charset="utf-8"><title>{T["title"]}</title>',
       f'<meta name="author" content="{T["name"]}"><style>{CSS}</style></head><body>']
    # 1 COVER
    o.append(f'''<section class="page cover" aria-label="{T["cover_aria"]}">
<div class="ph"><img src="{img("pro_cover.jpg")}" alt="{T["photo_alt"]}"></div>
<div class="top"><span>{T["pf"]} · 2026</span><a href="https://contentpoet.hu/"><span>contentpoet.hu</span></a></div>
<h1 class="name">{T["name_cover"]}</h1>
<p class="tagline">{T["tagline"]}</p>
<p class="role">{T["role"]}</p>
<nav class="idx" aria-label="{T["contents"]}"><ul class="clean">{"".join(f'<li><span>{i+1:02d}</span>{c}</li>' for i,c in enumerate(T["chapters"]))}</ul></nav>
</section>''')
    # 2 POSITIONING
    P=T['p2']
    venn=['<svg viewBox="0 0 200 200" aria-hidden="true">']
    import math
    cols=['#D58A94','#2BB5A8','#B9A4F2','#F6B48F','#A8E6CF','#F7D070']
    for i,c in enumerate(cols):
        a=math.radians(-90+i*60); x=100+38*math.cos(a); y=100+38*math.sin(a)
        venn.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="46" fill="{c}" fill-opacity=".42" stroke="{c}" stroke-width="1"/>')
    venn.append('<circle cx="100" cy="100" r="24" fill="#1C1C1E"/>')
    venn.append('</svg>')
    venn.append(f'<span class="vc" aria-hidden="true">{P["core1"]}<br><em>{P["core2"]}</em></span>')
    for i,lab in enumerate(P['vlabels']):
        a=math.radians(-90+i*60); x=(100+70*math.cos(a))/2; y=(100+70*math.sin(a))/2
        venn.append(f'<span class="vn" aria-hidden="true" style="left:{x:.1f}%;top:{y:.1f}%">{i+1:02d}</span>')
    venn=['<div class="vw">']+venn+['</div>']
    o.append(f'''<section class="page">{run(T,"01",T["chapters"][0])}<div class="in">
<span class="ch">01 · {T["chapters"][0]}</span>
<h1>{P["h1"]}</h1>
<div class="pos-top"><p class="lede">{P["lede"]}</p><div>{"".join(f"<p>{x}</p>" for x in P["about"])}</div></div>
<div class="venn">{"".join(venn)}<div><h2>{P["h2"]}</h2><div class="int">{"".join(f'<div style="--c:{cols[i]}"><b>{i+1:02d} · {a}</b><span>{b}</span></div>' for i,(a,b) in enumerate(P["ints"]))}</div></div></div>
<div class="pull"><i aria-hidden="true">“</i><p>{P["pull"]}</p></div>
<div class="look">{"".join(f"<div><b>{a}</b><span>{b}</span></div>" for a,b in P["look"])}</div>
<div class="figs" role="list">{"".join(f'<div role="listitem"><b>{a}</b><span>{b}</span></div>' for a,b in P["figs"])}</div>
</div>{foot(T,2)}</section>''')
    # 3 CAREER
    C=T['p3']; Y0,Y1=2018.0,2027.25
    def X(y): return (y-Y0)/(Y1-Y0)*100
    tl=['<div class="tl" aria-hidden="true"><div class="ax">']
    for y in range(2018,2028):
        tl.append(f'<div class="yr" style="left:{X(y):.2f}%"><span>{y}</span></div>')
    tl.append(f'<div class="now" style="left:{X(2026.95):.2f}%"><span>{C["now"]}</span></div>')
    for (a,b,top,col,lab,out) in C['bars']:
        cls={'R':'bar lab','L':'bar labl'}.get(out,'bar')
        inner=f'<span>{lab}</span>' if out else lab
        tl.append(f'<div class="{cls}" style="left:{X(a):.2f}%;width:{X(b)-X(a):.2f}%;top:{top}mm;background:{col}">{inner}</div>')
    for (y,top) in C['pins']:
        tl.append(f'<div class="pin" style="left:calc({X(y):.2f}% - 1.3mm);top:{top}mm"></div>')
    tl.append('</div>')
    for (lab,small,top) in C['lanes']:
        tl.append(f'<div class="lane" style="top:{top}mm">{lab}<small>{small}</small></div>')
    tl.append('</div>')
    o.append(f'''<section class="page">{run(T,"02",T["chapters"][1])}<div class="in">
<span class="ch">02 · {T["chapters"][1]}</span>
<h1>{C["h1"]}</h1>
<p class="lede" style="margin-top:3mm;max-width:150mm">{C["lede"]}</p>
{"".join(tl)}
<h2 style="margin-top:9mm">{C["h2"]}</h2>
<div class="roles" style="margin-top:2mm">{"".join(f'<div class="role-i"><time>{d}</time><div><h3>{t}</h3><p>{p}</p></div></div>' for d,t,p in C["roles"])}</div>
</div>{foot(T,3)}</section>''')
    # 4 GROWTH
    G=T['p4']
    dib=f'''<div class="vis"><span class="k">{G["dib_vk"]}</span><div class="bars2"><div style="height:31%;background:#CFC8BE"><span>1x</span></div><div style="height:93%;background:var(--rose)"><span>3x</span></div></div><div class="bars2l"><span>{G["dib_b1"]}</span><span>{G["dib_b2"]}</span></div><p class="muted" style="font-size:6.6pt;margin-top:2mm">{G["dib_note"]}</p></div>'''
    pin=f'''<div class="vis"><span class="k">{G["pin_vk"]}</span><div class="hb" style="margin-top:3mm"><div class="r"><span>{G["pin_t"]}</span><div class="t"><i style="width:3.2%;background:#1C1C1E"></i><em>{T.get("pin_n1","10,000")}</em></div></div><div class="r"><span>{G["pin_f"]}</span><div class="t"><i style="width:100%;background:var(--teal)"></i><em>{T.get("pin_n2","310,000")}</em></div></div></div><span class="k" style="display:block;margin-top:3mm">{G["pin_dk"]}</span><div class="days"><i style="left:20%;background:var(--teal)"></i><span style="left:20%;top:2mm">{G["pin_d20"]}</span><i style="left:100%;background:#CFC8BE"></i><span style="left:88%;top:2mm">{G["pin_d100"]}</span></div></div>'''
    esa=f'''<div class="vis" style="display:flex;flex-direction:column;justify-content:space-between;background:#1F2B4A;color:#fff"><span class="k" style="color:#C9D3F2">{G["esa_vk"]}</span><b class="big" style="font-size:40pt;color:#fff">ESA</b><span style="font-size:7.4pt;color:#C9D3F2;line-height:1.35">{G["esa_v"]}</span></div>'''
    vis={'dib':dib,'pin':pin,'esa':esa}
    o.append(f'''<section class="page">{run(T,"03",T["chapters"][2])}<div class="in">
<span class="ch">03 · {T["chapters"][2]}</span>
<h1>{G["h1"]}</h1>
<p class="lede" style="margin-top:3mm;max-width:155mm">{G["lede"]}</p>
<div class="cases">{"".join(f'<article class="case">{vis[k]}<div><span class="k">{kick}</span><h2 style="margin-top:.6mm">{h}</h2><div class="cs"><div><b>{G["l_c"]}</b><span>{c}</span></div><div><b>{G["l_d"]}</b><span>{d}</span></div><div><b>{G["l_r"]}</b><span>{r}</span></div></div></div></article>' for k,kick,h,c,d,r in G["cases"])}</div>
<div class="toolkit"><div><h2>{G["tk_h"]}</h2><span>{G["tk_p"]}</span></div>{"".join(f"<div><b>{a}</b><span>{b}</span></div>" for a,b in G["tk"])}</div>
</div>{foot(T,4)}</section>''')
    # 5 EVENTS
    E=T['p5']
    route='<svg viewBox="0 0 300 30" aria-hidden="true"><path d="M6 22 C60 4, 90 28, 150 14 S 250 6, 294 18" fill="none" stroke="#D58A94" stroke-width="2" stroke-dasharray="5 4"/><circle cx="6" cy="22" r="4" fill="#fff"/><circle cx="150" cy="14" r="4" fill="#2BB5A8"/><circle cx="294" cy="18" r="4" fill="#D58A94"/></svg>'
    o.append(f'''<section class="page">{run(T,"04",T["chapters"][3])}<div class="in">
<span class="ch">04 · {T["chapters"][3]}</span>
<h1>{E["h1"]}</h1>
<p class="lede" style="margin-top:3mm;max-width:155mm">{E["lede"]}</p>
<div class="ev-hero"><div class="roadbook"><span class="k">{E["rb_k"]}</span><h2 style="color:#fff;margin-top:1mm">{E["rb_h"]}</h2><div class="rb-g">{"".join(f"<div><b>{a}&nbsp;</b><span>{b}</span></div>" for a,b in E["rb"])}</div><div class="route">{route}</div><p style="font-size:7.8pt;color:#CFCAC2;margin-top:2mm">{E["rb_p"]}</p></div>
<div class="ev-photos">{"".join(f'<figure><img src="{img(f)}" alt="{a}"><figcaption>{c}</figcaption></figure>' for f,a,c in E["photos"])}</div></div>
<div class="ev-list">{"".join(f'<div style="--c:{col}"><b class="n">{n}</b><h3>{h}</h3><p>{p}</p></div>' for col,n,h,p in E["list"])}</div>
<div class="strip">{"".join(f'<figure><img src="{img(f)}" alt="{a}"><figcaption>{c}</figcaption></figure>' for f,a,c in E["strip"])}</div>
</div>{foot(T,5)}</section>''')
    # 6 TECH
    Q=T['p6']
    o.append(f'''<section class="page">{run(T,"05",T["chapters"][4])}<div class="in">
<span class="ch">05 · {T["chapters"][4]}</span>
<h1>{Q["h1"]}</h1>
<p class="lede" style="margin-top:3mm;max-width:155mm">{Q["lede"]}</p>
<div class="tech-top"><div class="h25"><b class="n">25<small>{T.get("h25_unit"," h")}</small></b><p>{Q["h25"]}</p><span class="k" style="display:block;margin-top:3mm">{Q["auto_k"]}</span><ul>{"".join(f"<li>{x}</li>" for x in Q["auto"])}</ul></div>
<div class="flows"><h2>{Q["fl_h"]}</h2>{"".join(f'<div class="flow"><div class="bf" aria-label="{Q["before"]}">{"".join(f"<s>{x}</s>" for x in bf)}</div><span class="ar" aria-hidden="true">→</span><div><h3>{h}</h3><p>{p}</p></div></div>' for bf,h,p in Q["flows"])}</div></div>
<h2 style="margin-top:8mm">{Q["st_h"]}</h2><div class="steps" style="margin-top:3mm">{"".join(f'<div><b class="n" aria-hidden="true">{i+1:02d}</b><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(Q["steps"]))}</div>
<div class="ai3">{"".join(f'<div><b class="k">{a}</b><p>{b}</p></div>' for a,b in Q["ai3"])}</div>
<div class="motto"><p class="lede">{Q["motto"]}</p><p style="font-size:8.6pt;line-height:1.45">{Q["motto_p"]}</p></div>
</div>{foot(T,6)}</section>''')
    # 7 FOUNDER & CREATIVE
    F=T['p7']
    o.append(f'''<section class="page">{run(T,"06",T["chapters"][5])}<div class="in">
<span class="ch">06 · {T["chapters"][5]}</span>
<h1>{F["h1"]}</h1>
<div class="fd">
<article class="prod"><div class="pv"><img src="{img("al1.jpg")}" alt="{F["al_alt1"]}"><img src="{img("al2.jpg")}" alt="{F["al_alt2"]}"></div><div class="tx"><span class="k">{F["al_k"]}</span><h2 style="margin-top:.8mm">{F.get("al_h","Along")}</h2><p>{F["al_p"]}</p><p><a href="https://along.hu/">along.hu</a></p></div></article>
<article class="prod"><div class="pv m"><b class="lg">M</b><div><span class="k" style="color:#CFCAC2">{F["m_mk"]}</span><div class="mods" style="margin-top:1.4mm">{"".join(f"<span>{x}</span>" for x in F["m_mods"])}</div></div></div><div class="tx"><span class="k">{F["m_k"]}</span><h2 style="margin-top:.8mm">{F.get("m_h","M Event Management")}</h2><p>{F["m_p"]}</p><p><a href="https://www.meventmanagement.eu/">meventmanagement.eu</a></p></div></article>
</div>
<div class="cp"><div><span class="k">{F["cp_k"]}</span><b class="big" style="display:block;margin-top:1mm">Content<br>Poet</b></div><div><h2>{F["cp_h"]}</h2><p>{F["cp_p"]}</p></div></div>
<h2 style="margin-top:6mm">{F["cw_h"]}</h2>
<div class="cw" style="margin-top:2mm">{"".join(f'<div class="c"><figure><img src="{img(f)}" alt="{a}"></figure><figcaption><b>{t}</b><br>{c}</figcaption></div>' for f,a,t,c in F["cw"])}</div>
<div class="webs"><span class="k">{F["web_k"]}</span>{"".join(f'<a href="https://{w}/">{w}</a>' for w in ["balkantrophy.hu","along.hu","grandgt.eu","wenna.hu","meventmanagement.eu"])}</div>
</div>{foot(T,7)}</section>''')
    # 8 CREDENTIALS
    R=T['p8']
    lv={'C2':6,'C1':5,'B2':4,'B1':3,'A2':2,'A1':1,'N':6}
    o.append(f'''<section class="page">{run(T,"07",T["chapters"][6])}<div class="in">
<span class="ch">07 · {T["chapters"][6]}</span>
<h1>{R["h1"]}</h1>
<div class="cr"><div>
<div class="blk"><h2>{R["ed_h"]}</h2>{"".join(f'<div class="ed"><time>{d}</time><h3>{t}</h3><p>{p}</p></div>' for d,t,p in R["ed"])}</div>
<div class="blk" style="margin-top:4mm"><h2>{R["aw_h"]}</h2><ul class="clean aw">{"".join(f'<li><b class="big">{a}</b><span>{b}</span></li>' for a,b in R["aw"])}</ul></div>
<div class="blk" style="margin-top:2mm"><h2>{R["sp_h"]}</h2><div class="spk"><figure><img src="{img("hvg2.jpg")}" alt="{R["sp_alt"]}"></figure><ul class="dots">{"".join(f"<li>{x}</li>" for x in R["sp"])}</ul></div></div>
</div><div>
<div class="blk"><h2>{R["lg_h"]}</h2><div class="lg4">{"".join(f'<div class="l"><span>{n}</span><div class="sc" aria-hidden="true">{"".join("<i class=on></i>" if k<lv[c] else "<i></i>" for k in range(6))}</div><b>{lab}</b></div>' for n,c,lab in R["lg"])}</div><p class="muted" style="font-size:6.6pt">{R["lg_note"]}</p></div>
<div class="blk" style="margin-top:5mm"><h2>{R["eco_h"]}</h2><div class="eco">{"".join(f"<b>{a}</b><span>{b}</span>" for a,b in R["eco"])}</div></div>
<div class="blk" style="margin-top:5mm"><h2>{R["cl_h"]}</h2><p class="clients">{R["clients"]}</p></div>
<div class="blk" style="margin-top:5mm"><h2>{R["gtk_h"]}</h2><ul class="dots gtk">{"".join(f"<li>{x}</li>" for x in R["gtk"])}</ul></div>
</div></div>
</div>{foot(T,8)}</section>''')
    # 9 BACK
    B=T['p9']
    o.append(f'''<section class="page back">{run(T,"08",T["chapters"][7])}<div class="in">
<span class="ch" style="color:var(--rose)">08 · {T["chapters"][7]}</span>
<h1>{B["h1"]}</h1>
<div class="quote"><span class="qm" aria-hidden="true">“</span><figure><blockquote lang="en">{B["quote"]}</blockquote><figcaption><cite>Khaled Adel · {B["cite"]}</cite></figcaption></figure></div>
<h2 style="margin-top:8mm;color:#fff">{B["bw_h"]}</h2>
<div class="bw" style="margin-top:2mm">{"".join(f'<div style="--c:{c}"><figure><img src="{img(f)}" alt="{a}"></figure><b class="n">{n}</b><p>{p}</p></div>' for c,n,p,f,a in B["bw"])}</div>
<div class="cta"><figure><img src="{img("pro_portrait.jpg")}" alt="{T["photo_alt"]}"></figure>
<div><h2>{B["cta_h"]}</h2><p style="font-size:8.4pt;color:#CFCAC2;margin-bottom:3mm">{B["cta_p"]}</p><ul>
<li><b>{B["l_mail"]}</b><a href="mailto:w.tothreka@outlook.hu">w.tothreka@outlook.hu</a></li>
<li><b>{B["l_phone"]}</b><a href="tel:+36305291443">+36 30 529 1443</a></li>
<li><b>LinkedIn</b><a href="https://www.linkedin.com/in/rekatoth11/">linkedin.com/in/rekatoth11</a></li>
<li><b>{B["l_web"]}</b><a href="https://contentpoet.hu/">contentpoet.hu</a></li>
<li><b>{B["l_call"]}</b><a href="https://calendly.com/contentpoet/meeting">calendly.com/contentpoet/meeting</a></li></ul></div>
<div class="qr">{qr_svg("https://contentpoet.hu/")}<small>contentpoet.hu</small></div></div>
</div>{foot(T,9)}</section>''')
    o.append('</body></html>')
    h=''.join(o)
    for x,y in T.get('theme',[]): h=h.replace(x,y)
    if T.get('css_extra'): h=h.replace('</style>',T['css_extra']+'</style>',1)
    a=h.index('<style>'); b=h.index('</style>')
    css=h[a:b].replace('figcaption','.cap').replace('figure','.fg')
    body=h[b:].replace('<figcaption>','<p class="cap">').replace('</figcaption>','</p>').replace('<figure>','<div class="fg">').replace('</figure>','</div>')
    import re as _re
    # keep hyphenated compounds on one line so extractors don't split them ("go-to- market")
    body=_re.sub(r'>([^<]+)<', lambda m: '>'+_re.sub(r'(?<![\w/.@-])([A-Za-zÀ-ž0-9]+(?:-[A-Za-zÀ-ž0-9]+)+(?![\w/@-]|\.\w))([.,;:!?)]?)', r'<span class="nw">\1\2</span>', m.group(1))+'<', body)
    return h[:a]+css+body

if __name__=='__main__':
    for T in (EN, HU):
        open(os.path.join(HERE,f'pf_{T["lang"]}.html'),'w',encoding='utf-8').write(build(T))
    print('ok')
