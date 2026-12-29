# Lesson summary PDF. Run: python3 build_summary.py 1  (or 2)  ->  ../lectures/lecture-N/summary.pdf (David font, printed by headless Chrome)
import os, re, shutil, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
R = lambda f: open(os.path.join(H, f), encoding='utf8').read()
MODE = 'pdf'
LESSON = int(sys.argv[1]) if len(sys.argv) > 1 else 1
exec(R('content_a.py'))
FONTS = os.path.join(H, '..', '..', 'iit-build', 'fonts')  # David is not committed
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
CSS = '''
@font-face{font-family:"David";src:url("david.ttf");font-weight:400}
@font-face{font-family:"David";src:url("davidbd.ttf");font-weight:700}
@page{size:A4;margin:15mm 15mm 15mm 15mm;@bottom-center{content:counter(page);font-family:"David";font-size:10pt;color:#5d6a86}}
@page:first{margin:0;@bottom-center{content:none}}
:root{--ink:#16213a;--navy:#1b2d55;--coral:#ff6a4d;--mut:#5d6a86;--line:#d9d2c3;--inc:#25a65f}
*{box-sizing:border-box}
html{direction:rtl}
body{font-family:"David";font-size:11.6pt;line-height:1.3;color:var(--ink);margin:0}
.cover{height:297mm;width:210mm;padding:42mm 24mm 24mm;background:linear-gradient(160deg,#0f1b33 0%,#1b2d55 60%,#27447f 100%);color:#fff;position:relative;break-after:page;text-align:right;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.c-top{font-size:17pt;color:#7fe3d6;font-weight:700}
.c-title{font-size:40pt;line-height:1.15;margin:14mm 0 4mm;font-weight:700}
.c-sub{font-size:19pt;color:#d6e0f7;line-height:1.35}
.c-line{width:60mm;height:3mm;background:var(--coral);margin:12mm 0;border-radius:2mm}
.c-meta{font-size:14pt;color:#c8d4f2;line-height:1.5}
.c-author{position:absolute;right:24mm;bottom:28mm}
.c-name{font-size:20pt;font-weight:700}
.c-mail{font-size:14pt;color:#c8d4f2;text-align:right}
.toc h1{margin-top:0}
.toc ol{columns:2;line-height:1.45;margin:0 0 3mm;padding-right:6mm}
section.part{margin-top:6mm}
h1{font-size:17pt;color:var(--navy);margin:0 0 2.5mm;padding-bottom:1.5mm;border-bottom:.8mm solid var(--coral);font-weight:700;break-after:avoid}
h1 .sn{display:inline-block;background:var(--navy);color:#fff;border-radius:50%;width:9mm;height:9mm;line-height:9mm;text-align:center;margin-left:3mm;font-size:12.5pt;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pq{font-weight:700;color:#2a3858;margin:0 0 1mm}
.pl{margin:0 0 2mm;padding-right:6mm}
h3{font-size:12.6pt;color:var(--navy);margin:3.4mm 0 1mm;font-weight:700;break-after:avoid}
p{margin:0 0 1.2mm}
*{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.n,.m{direction:ltr;unicode-bidi:isolate}
.m{white-space:nowrap;font-weight:700}
.mh{unicode-bidi:isolate;direction:rtl}
span.term{font-weight:inherit}
sup,sub{font-size:.68em;line-height:0}
.eq{direction:ltr;text-align:right;font-size:12.2pt;margin:1mm 0;white-space:nowrap}
.eq.big{font-size:13pt}.eq.fit{font-size:11.6pt}.eq.c{text-align:center}
.frac{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.1;margin:0 .6mm;font-size:.92em}
.frac>span{padding:0 1.2mm;white-space:nowrap}
.frac>span:first-child{border-bottom:.3mm solid currentColor}
.row{display:flex;gap:3mm}.row.eq2>*{flex:1 1 0;min-width:0}
.col{display:block}
.fg{display:grid;grid-template-columns:1fr 1fr;gap:2mm}
.card{border:.25mm solid var(--line);border-radius:1.6mm;padding:1.6mm 2.4mm;margin:0 0 1.6mm;break-inside:avoid;background:#fff}
.def p,.fm p{margin:.4mm 0}
.dn,.fm b,.ct{display:block;font-weight:700;color:var(--navy)}
.ct{color:#c4421f}
.demo{background:#eef7f6;border-radius:1.2mm;padding:.8mm 2mm;margin-top:.8mm}
.demo b{color:#087469}
.band{border-radius:1.2mm;padding:1.2mm 2.6mm;margin:1.2mm 0;background:#f1ece0;break-inside:avoid}
.band.dg{background:#fff7e0;border-right:1.2mm solid #f0b429}
.band.note{background:#eef2ff;border-right:1.2mm solid var(--navy)}
.band.trap{background:#fde8e6;border-right:1.2mm solid #e0454f}
.band.ans{background:#dcf5e6;border-right:1.2mm solid var(--inc);font-weight:700}
.tlw{margin:1.2mm 0;text-align:center;break-inside:avoid}
.card.tlw{padding:1mm 2mm}
.tl{display:block;margin:0 auto;width:112mm;max-width:100%;height:auto;direction:ltr;unicode-bidi:isolate;font-family:"David"}
.mini{direction:ltr;unicode-bidi:isolate}
.tl[viewBox^="0 0 1120"]{width:178mm}
.qstem{font-weight:700;margin-bottom:1mm}
.qstem p{margin:0 0 .6mm}
.sp{margin:0 0 1mm}
.cap{font-size:10pt;color:var(--mut);text-align:center;margin:.4mm 0 0}
.lead{margin:0 0 1.2mm}
.lg{margin:0}
ul.lg,.pl{padding-right:6mm}
table.tbl2{width:100%;border-collapse:collapse;margin:1mm 0 2mm;font-size:10.8pt}
.tbl2 th{background:var(--navy);color:#fff;text-align:right;padding:.9mm 2mm;font-weight:700}
.tbl2 td{padding:.8mm 2mm;border-bottom:.25mm solid var(--line);vertical-align:middle}
tr{break-inside:avoid}
.steps{margin:0 0 1.5mm;padding-right:6mm}
.steps li{margin-bottom:.6mm}
.steps li>span>b{color:#c4421f}
.steps.two{columns:2;column-gap:6mm}
.steps.two li{break-inside:avoid}
.route{display:grid;grid-template-columns:repeat(5,1fr);gap:1.5mm;margin-bottom:1.5mm}
.rcard{display:block;border:.25mm solid var(--line);border-radius:1.4mm;background:#fff;padding:1mm 1.6mm;text-align:right;font:inherit;font-size:10pt;color:inherit;line-height:1.2}
.rcard .n{display:inline;font-weight:700;color:#c4421f;margin-left:1mm}
.rcard b{display:inline}
.rcard span{display:block}
.rcard em{display:block;font-style:normal;color:#087469;font-weight:700}
.mcrow{display:grid;grid-template-columns:1fr 1fr;gap:2mm}
.mcrow.n3{grid-template-columns:1fr 1fr 1fr}
.mc{border:.25mm solid var(--line);border-radius:1.6mm;padding:1.4mm 2.2mm;break-inside:avoid;margin-bottom:1.5mm}
.mc .q{font-weight:700;margin-bottom:.6mm}
.mc button.o{display:block;width:100%;border:0;background:none;font:inherit;color:inherit;text-align:right;padding:0;margin:.1mm 0}
.mc button.o.correct{font-weight:700;color:#107c41}
.mc .w{background:#eef2ff;border-radius:1.2mm;padding:.8mm 2mm;margin-top:.8mm}
.alts{list-style:none;padding:0;margin:.6mm 0;font-weight:400}
.alt .eq{text-align:center}
.calcp{background:#f4f1ff;border-right:1.2mm solid #6d4df2;border-radius:1.2mm;padding:1.2mm 2.6mm;margin:1mm 0;break-inside:avoid}
.pay{width:96mm;display:block;margin:1mm auto;direction:ltr;unicode-bidi:isolate;font-family:"David"}
.two4{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm}.two4 .pay{width:100%}.lmap{display:grid;grid-template-columns:repeat(3,1fr);gap:1mm;margin-bottom:1.5mm;font-size:10.4pt}
.lmap div{border:.25mm solid var(--line);border-radius:1mm;padding:.5mm 1.4mm}.lmap b{margin-left:1.4mm;color:#c4421f}.lmap .hi{background:#fff0d2}.lmap .cur{background:#dff5f2}
.src{margin:0;padding-right:5mm;font-size:10.6pt}.src .l{direction:ltr;unicode-bidi:isolate}.nodes{width:150mm;display:block;margin:1mm auto;direction:ltr;unicode-bidi:isolate;font-family:"David"}
code.xl{direction:ltr;unicode-bidi:isolate;display:inline-block;font-family:"Courier New",monospace;font-size:10.4pt;background:#eef2ff;border-radius:1mm;padding:0 1.2mm;font-weight:700}
.chartw{padding:1mm}.calcp b{color:#4f33c9}
.toon{display:flex;align-items:center;gap:2mm;margin:1mm 0;break-inside:avoid}.toon svg{width:13mm;height:13mm;flex:none}.bub{font-weight:700;color:var(--navy);background:#f6f2ea;border-radius:2mm;padding:.8mm 2.4mm}
.gv{display:block;font-weight:700}.gm{display:block;font-size:9.8pt;color:var(--mut)}.steptbl td,.steptbl th{text-align:center}.rl{display:block}.qg{display:grid;grid-template-columns:1fr 1fr;gap:3mm;align-items:start}.qr{min-width:0}.solw{min-width:0}.pay{width:100%}
.glc{columns:2;column-gap:5mm}
.vfx{direction:ltr;text-align:center;font-size:17pt;font-weight:700;color:var(--navy)}.vfx .vf-l,.vfx .vf-res{color:#c4421f}.vfx .vf-a{color:#087469;margin:0 1.5mm}.vfx code{font-size:15pt}
.row.eq3>*{flex:1 1 0;min-width:0}
.xlf{direction:ltr;unicode-bidi:isolate;font-family:"Courier New",monospace;font-size:10pt;white-space:nowrap}
.xsteps{margin:.6mm 0 1.6mm;padding-right:6mm;line-height:1.5}.xsteps li{margin-bottom:.6mm}
table.xlp{width:auto;min-width:60%;font-size:10pt;break-inside:avoid}.xlp td,.xlp th{text-align:center;padding:.5mm 2mm}.xlp td.rn,.xlp th.rn{background:#f3f3f3;color:#666;font-weight:400;width:7mm}
.fml{margin:.6mm 0 1.6mm;line-height:1.7}.fx{display:inline-block;margin-left:3mm;white-space:nowrap}.fx b{color:#c4421f;margin-left:1mm}
.dt .gv{display:inline}.dt .gm{display:block}.tot td{border-top:.5mm solid var(--navy);font-weight:700}
.gl{border-right:1mm solid var(--coral);padding:.6mm 2.2mm;margin:0 0 1.6mm;break-inside:avoid;font-size:10.6pt;line-height:1.25}
.gl .th{font-weight:700;color:var(--navy);font-size:11.4pt}
.gl small{font-weight:400;color:var(--mut);direction:ltr;unicode-bidi:isolate;margin-right:1.5mm;font-size:9.6pt}
.gl p{margin:0 0 .3mm}
'''
parts = {}
for s in SL:
    parts.setdefault(s['part'], []).append(s)
body = ''
for s in parts[None]:
    pass
front = ''.join(f'<h3>{TX(s["h"])}</h3>{s["body"]}' for s in SL if s['kind'] == 'slide' and s['part'] is None)
body += f'<section class="part"><h1>לפני שמתחילים</h1>{front}</section>'
PT = {10: {1: 'שורה אחת בלוח, בלי לבנות את כולו'}}.get(LESSON, {})      # the name of a part without an opener
for n in range(1, TOTAL_PARTS + 1):
    op = next((s for s in parts[n] if s['kind'] == 'opener'), None)
    if op is None:   # lesson 7 on: a part without an opener (the lesson 6 recap) takes its heading from its first slide
        f0 = parts[n][0]
        op = dict(h=PT.get(n, f0['h']), q='', learn=[])
    inner = (f'<p class="pq">{TX(op["q"])}</p>' if op['q'] else '') + (f'<p>{TX(op["note"])}</p>' if op.get('note') else '') + ('<ul class="pl">' + ''.join(f'<li>{TX(x)}</li>' for x in op['learn']) + '</ul>' if op['learn'] else '')
    for s in parts[n]:
        if s['kind'] == 'opener': continue
        h = '' if s['kind'] == 'cont' else f'<h3>{TX(s["h"])}</h3>'
        inner += h + s['body']
    body += f'<section class="part"><h1><span class="sn">{n}</span>{op["h"]}</h1>{inner}</section>'
used = set(re.findall(r'data-t="(\w+)"', ''.join(s['body'] for s in SL)))
gl = ''.join(f'<div class="gl"><div class="th">{g["h"]}<small>{g["en"]}</small></div><p><b>בפשטות:</b> {TX(FXW(g["p"]))}</p><p><b>בלשון מקצועית:</b> {TX(FXW(g["f"]))}</p><p><b>דוגמה:</b> {TX(FXW(g["ex"]))}</p><p><b>שימו לב:</b> {TX(FXW(g["tr"]))}</p></div>' for k, g in G.items() if k in used)
body += f'<section class="part"><h1>מילון מושגים</h1><div class="glc">{gl}</div></section>'
body += f'<section class="part"><h1>במפגש הבא: {LMETA["next_h"]}</h1><p>' + TX(LMETA['next_t']) + '</p></section>'
cover = (f'<div class="cover"><div class="c-top">{INST}</div><div class="c-title">{LMETA["h1"][0]} {LMETA["h1"][1]}</div>'
         f'<div class="c-sub">{COURSE}: סיכום מורחב של שיעור {LESSON}. {LMETA["cover"]}</div><div class="c-line"></div>'
         '<div class="c-meta">' + TX((f'מפגש {LMETA["date"]}' if LMETA['date'] else f'מפגש {LESSON}') + ' · ' + SEM) + '<br>' + TX('כל הגדרות השיעור, הדוגמאות, פתרונות הפעילויות, השאלות עם הפתרון בגיליון ומילון המושגים.') + '</div>'
         '<div class="c-author"><div class="c-name">ד״ר שי צבאן</div><div class="c-mail" dir="ltr">shay.tsaban@gmail.com</div></div></div>')
toc = '<div class="toc"><h1>תוכן העניינים</h1><ol>' + ''.join(f'<li>{PT.get(n, parts[n][0]["h"])}</li>' for n in range(1, TOTAL_PARTS + 1)) + '</ol></div>'
# lesson 3 diagrams, in print form
CSS += """
.bridge{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin:6px 0}.bst{border:1px solid #c8cfde;border-radius:6px;padding:6px 8px}.bst h5{margin:2px 0;font-size:12pt}.bst .when{font-weight:bold;color:#0f6b62}.bst svg{max-height:62px}.bst ul{margin:2px 0;padding-inline-start:16px}
.segbar{display:flex;direction:ltr;margin:6px 0}.segbar>div{border:1px solid #777;padding:4px 2px;text-align:center;direction:rtl;font-size:10pt;font-weight:bold}.segbar small{display:block;font-weight:normal}
.yearrow{display:grid;grid-template-columns:repeat(12,1fr);gap:2px;direction:ltr;margin:4px 0}.yearrow>div{border:1px solid #777;text-align:center;font-size:8.5pt;padding:2px 0}
.yrsum{text-align:center;direction:ltr;font-weight:bold}
.swap{display:grid;grid-template-columns:1fr auto 1fr;gap:8px;margin:6px 0}.swap .side{border:1px solid #c8cfde;border-radius:6px;padding:6px 8px}.swap .side h5{margin:2px 0;font-size:12pt}.swap .mid{align-self:center;font-weight:bold}
.offer{border:1px solid #27447f;border-radius:6px;padding:6px 8px;margin:4px 0}.offer h6{margin:0 0 4px;font-size:11pt}.offer h6 em{font-style:normal;font-weight:normal;font-size:9pt;margin-inline-start:8px}.offer .row2{display:flex;justify-content:space-between}
.frac{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 6px}.frac span:first-child{border-bottom:1px solid #000;padding:0 6px}
.morep{color:#444}
.tpl4{display:grid;grid-template-columns:1fr 1fr;gap:8px}.tpl{border:1px solid #c8cfde;border-radius:6px;padding:6px 8px}.tpl h5{margin:2px 0;font-size:12pt}.tpl h5 em{font-style:normal;font-weight:normal;font-size:10pt;margin-inline-start:8px}.tpl svg{max-height:70px}
"""
if LESSON >= 6:   # lesson 6 on: the walk back in time (relay), the post-dated checks, the plan of a stage question, the reading tables
    CSS += """
.relay{display:flex;direction:ltr;align-items:stretch;margin:6px 0;gap:4px;width:100%;max-width:180mm}.relay .stn,.relay .leg{min-width:0}.relay .leg code{white-space:normal;overflow-wrap:anywhere;font-size:8.5pt}.relay .stn{flex:0 0 24%;border:1px solid #1b2d55;border-radius:6px;padding:4px 6px;text-align:center;direction:rtl}
.relay.s4 .stn{flex-basis:18%;font-size:9.5pt}.relay .sh{font-weight:bold}.relay .chk{color:#b8391f}.relay .arr b,.relay .tot b,.relay .fin b{display:block}.relay .tot{color:#0b6b62}.relay .fin{font-weight:bold;color:#0b6b62}
.relay .leg{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;direction:rtl;font-size:9.5pt;color:#4b32b8;text-align:center}.relay .leg svg{width:100%;height:8px}
.relay .q0{font-size:14pt;color:#8a93aa}.relay .nochk{font-size:9.5pt;color:#5d6a86}
.chqs{display:flex;flex-direction:column;gap:4px}.chq{border:1px solid #a86703;border-radius:5px;padding:3px 8px;background:#fff8e6}.chq .dt{display:block;font-size:9.5pt}.sav{border:1px solid #27447f;border-radius:5px;padding:3px 8px}
.plan svg{display:block;max-width:85mm;height:auto}.yrtw{display:flex;flex-direction:column;gap:2mm;margin:1mm 0 2mm;max-width:110mm}.yrt{border-collapse:collapse;table-layout:fixed;width:100%;font-size:9pt}.yrt th,.yrt td{border:1px solid #cfd6e6;text-align:center;padding:1px 0}.yrt th{width:13mm;background:#e8eefb}.yrt tr+tr td{font-weight:700}.yrt td.x{border:0}.plan .plh{display:flex;gap:8px;align-items:baseline}
"""
if LESSON >= 7:   # lesson 7 on: the lesson 6 recap tiles
    CSS += """
.rc4{display:grid;grid-template-columns:1fr 1fr;gap:6px}.rc{border:1px solid #c8cfde;border-radius:6px;padding:4px 8px}.rc-h{display:flex;gap:6px;align-items:center}.rc-n{font-weight:bold;color:#b8391f}.rc p{margin:2px 0}.rc-x{background:#eef2ff;padding:2px 6px}
"""
if LESSON >= 8:   # the closing of a choice: numbered lines and two comparison tables side by side
    CSS += '.wtab{border-collapse:collapse;margin:1mm 0}.wtab th{background:#eef2fb}.wtab th,.wtab td{border:.2mm solid #c8cfde;padding:.7mm 2.2mm;text-align:center}.wtab:not(.chk5) td:first-child{text-align:right}'
    CSS += '.clo4,.how5{display:grid;grid-template-columns:1fr 1fr;gap:1.4mm;margin-bottom:1.6mm}.clo4 .card,.how5 .card{margin:0}.nn{font-weight:bold;color:#b8391f;margin-left:1.6mm;display:inline-block}.clo2{display:grid;grid-template-columns:1fr 1fr;gap:2mm}.clo2>.card{direction:rtl;text-align:right;margin:0}.clo2>.card>*{direction:rtl;text-align:right}.clo2 table{width:100%;border-collapse:collapse;margin:1mm 0}.clo2 th{background:#eef2fb}.clo2 th,.clo2 td{border:.2mm solid #c8cfde;padding:.6mm 1.6mm;text-align:center}.clo2 th:first-child,.clo2 td:first-child{text-align:right}'
if LESSON >= 10:
    CSS += '.bar10{display:flex;gap:1mm;margin:1.5mm 0}.bar10>div{border-radius:2mm;padding:1mm 2mm;text-align:center}.bar10 b,.bar10 span{display:block}.sm3{margin:0 0 1mm}.sm3 bdi{display:block;font-weight:bold;white-space:nowrap}.rc10{grid-template-columns:1fr 1fr 1fr}.rc10 table{width:100%}'
if LESSON >= 8:   # lesson 8 on: the head of a table never stays alone at the foot of a page, nor the line of text before it
    CSS += 'table.tbl2 tr:first-child{break-after:avoid}p:has(+table.tbl2){break-after:avoid}'
page = (f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>{COURSE} | שיעור {LESSON} | סיכום</title><style>{CSS}</style></head><body>{cover}{toc}{body}</body></html>').replace('¤', '$')
for bad in ('—', '־'):
    assert bad not in page, bad
d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
for f in ('david.ttf', 'davidbd.ttf'):
    shutil.copy(os.path.join(FONTS, f), d)
p = os.path.join(d, 'summary.html')
open(p, 'w', encoding='utf8').write(page)
out = os.path.abspath(os.path.join(H, '..', 'lectures', f'lecture-{LESSON}', 'summary.pdf'))
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={d}/p', '--no-pdf-header-footer', '--virtual-time-budget=8000', f'--print-to-pdf={out}', 'file://' + p], capture_output=True, timeout=180)
import fitz
doc = fitz.open(out)
txt = ''.join(pg.get_text() for pg in doc)
print('pages', len(doc), 'bytes', os.path.getsize(out), 'fonts', sorted({f[3].split('+')[-1] for pg in doc for f in pg.get_fonts()}))
print('em dash', '—' in txt, 'maqaf', '־' in txt)
