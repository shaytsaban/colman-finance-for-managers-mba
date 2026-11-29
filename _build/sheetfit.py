# Lesson 5 on (2026-11-29): every live sheet, on its own slide: does it scroll sideways, and does any label or header spill out of its cell?
# Usage: python3 sheetfit.py deck.html
import json, os, re, subprocess, sys, tempfile, html as hh
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
JS = r'''Promise.all(document.fonts?[...document.fonts].map(f=>f.load().catch(()=>{})):[]).then(function(){setTimeout(function(){
 const D=window.__deck,out=[];D.slides.forEach(function(s,i){if(!s.querySelector('.xl-wrap'))return;D.show(i);window.__fitSheets&&window.__fitSheets(s);
  s.querySelectorAll('.xl-wrap').forEach(function(w){if(w.scrollWidth>w.clientWidth+1)out.push({i:i+1,id:s.id,what:'scrolls sideways',by:w.scrollWidth-w.clientWidth});
   w.querySelectorAll('td').forEach(function(c){const t=c.textContent.trim();if(!t)return;const r=document.createRange();r.selectNodeContents(c);const tw=r.getBoundingClientRect().width,cw=c.getBoundingClientRect().width;if(tw>cw-4)out.push({i:i+1,id:s.id,what:'spills',t:t.slice(0,30),tw:Math.round(tw),cw:Math.round(cw)});});});});
 document.documentElement.setAttribute('data-fit',JSON.stringify(out));},800);});'''
src = open(sys.argv[1], encoding='utf8').read()
d = tempfile.mkdtemp(); p = os.path.join(d, 't.html')
open(p, 'w', encoding='utf8').write(src.replace('</body>', '<script>' + JS + '</script></body>'))
r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={d}/prof', '--window-size=1280,764', '--virtual-time-budget=60000', '--dump-dom', 'file://' + p], capture_output=True, text=True, timeout=900)
m = re.search(r'data-fit="([^"]*)"', r.stdout)
rows = json.loads(hh.unescape(m.group(1))) if m else None
print('sheet problems:', 'no result' if rows is None else len(rows))
for x in (rows or [])[:60]: print(x)
