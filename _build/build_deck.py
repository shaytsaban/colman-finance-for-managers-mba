# Lesson deck. Run: python3 build_deck.py 1  (or 2)  ->  ../lectures/lecture-N/presentation.html
import os, re, json, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
R = lambda f: open(os.path.join(H, f), encoding='utf8').read()
MODE = 'deck'
LESSON = int(sys.argv[1]) if len(sys.argv) > 1 else 1
exec(R('content_a.py'))
OUTF = 'presentation.html'
if LESSON == 8: exec(R('split_l8.py'))      # 29.12.2026: the lesson ends where it stopped; the homework is a second deck of the same lesson

HEAD = f'{COURSE} · מפגש {LESSON}' + (f' · {LMETA["date"]}' if LMETA['date'] else '')


# Lesson 5 (Shay, 1.12.2026): a photo from the class on the cover, in a tilted frame where the yellow orb was.
import base64
COVER = ''
if LMETA.get('cover_img'):
    _b64 = base64.b64encode(open(os.path.join(H, 'assets', LMETA['cover_img']), 'rb').read()).decode()
    COVER = (f'<figure class="cimg"><img src="data:image/jpeg;base64,{_b64}" alt="תמונה מהמפגש"><figcaption>{TX(LMETA.get("cover_cap", ""))}</figcaption></figure>')


def render(s, total):
    k = s['kind']
    if k == 'title' and s.get('hook'):   # 29.12.2026, lesson 9 on: the lesson opens on a concrete question of its own story, and a cartoon that the pencil draws
        hk = s['hook']
        return ('<section class="slide dark s1 on hk9" id="s-title" data-title="פתיחה"><div class="hk-t">'
                f'<div class="kick" style="color:#ffb199"><span>{TX(HEAD)}</span></div><h1>{TX(hk["h"])}</h1>' + ''.join(f'<p>{TX(x)}</p>' for x in hk['p'])
                + f'<div class="hk-q">{TX(hk["q"])}</div></div><div class="hk-a">{hk["art"]}</div>'
                f'<div class="hk-f"><b>ד״ר שי צבאן</b> · {INST} · {SEM}</div></section>')
    if k == 'title':
        chips = [f'{NX} גיליונות Excel חיים בתוך השקפים'] + ([f'{NSV} תרגילים עם רמזים'] if NSV else []) + ([('שאלת רב ברירה אחת' if NMC == 1 else f'{NMC} שאלות רב ברירה')] if NMC or LESSON < 8 else []) + [LMETA['chip']]
        return (f'<section class="slide dark s1 on" id="s-title" data-title="פתיחה">'
                '<div class="orb" style="width:320px;height:320px;background:radial-gradient(circle at 30% 30%,#58e0cf,#0f9d90 60%,transparent 72%);left:-90px;top:-70px"></div>'
                '<div class="orb" style="width:180px;height:180px;background:radial-gradient(circle at 30% 30%,#ffd37a,#e8960c 60%,transparent 72%);left:230px;bottom:90px;animation-delay:-3s"></div>'
                '<div style="position:absolute;right:70px;top:84px;width:960px">'
                f'<div class="kick" style="color:#ffb199"><span>{TX(HEAD)}</span></div>'
                f'<h1><span>{LMETA["h1"][0]}</span> <span style="color:#7fe3d6">{LMETA["h1"][1]}</span></h1>'
                '<p class="sub" style="margin-top:20px;font-size:27px;color:#c8d4f2">' + TX(LMETA['sub']) + '</p>'
                '<div class="chipbar" style="margin-top:24px">' + ''.join(f'<span class="chip">{TX(c)}</span>' for c in chips) + '</div></div>'
                f'<div style="position:absolute;right:70px;bottom:58px;font-size:22px;color:#c8d4f2"><b style="color:#fff">ד״ר שי צבאן</b> · {INST} · {SEM}</div>' + COVER + '</section>')
    if k == 'end':
        return ('<section class="slide dark s1" id="s-end" data-title="סיום"><div style="position:relative;max-width:980px;margin-top:110px">'
                f'<div class="kick" style="color:#ffb199">סוף מפגש {LESSON}</div>'
                f'<h1 style="font-size:60px">במפגש הבא: <span style="color:#7fe3d6">{LMETA["next_h"]}</span></h1>'
                '<p class="sub" style="font-size:25px;margin-top:20px;color:#c8d4f2;max-width:940px">' + TX(LMETA['next_t']) + '</p>'
                '<p class="sub" style="font-size:22px;margin-top:26px;color:#c8d4f2">פניות רק במייל: <span dir="ltr">shay.tsaban@gmail.com</span>. חובה לרשום את שם המוסד ואת שם הקורס.</p>' + (f'<p style="margin-top:26px">{s["more"]}</p>' if s.get('more') else '') + '</div></section>')
    if k == 'opener':
        n = s['part']
        when = f'לתרגול עצמי · כ-{s["mins"]} דקות' if s.get('self') else f'כ-{s["mins"]} דקות'
        if LESSON >= 7 and s.get('self') and not s['mins']: when = 'לתרגול עצמי, בקצב שלכם'
        note = f'<div class="pd-note">{TX(s["note"])}</div>' if s.get('note') else ''
        art = f'<div class="pd-art">{s["art"]}</div>' if s.get('art') else ''
        return (f'<section class="slide dark pd{" pa9" if art else ""}" id="{s["id"]}" data-title="{s["title"]}" style="--pc:#7fe3d6"><div class="pd-num">{n}</div><div class="pd-in">'
                f'<div class="kick" style="color:#ffb199"><span>חלק <span class="n">{n}</span> מתוך <span class="n">{total}</span> · {TX(when)}</span></div><div class="pd-h">{s["h"]}</div><div class="pd-q">{TX(s["q"])}</div>{note}'
                f'<div class="pd-cols"><div class="pd-box"><b>מה נעשה בחלק הזה</b><ul>{"".join("<li>" + TX(x) + "</li>" for x in s["learn"])}</ul></div></div></div>{art}</section>')
    kick = f'<div class="kick"><span>{TX(s["kick"])}</span></div>' if s.get('kick') else ''
    body = s['body']
    if LESSON >= 5 and 'qslide' not in s['cls'] and 'act xlq' not in body and 'class="sf' not in body:   # lesson 5 on: the body of a content slide is scaled up to fill the slide (autofit.js)
        body = f'<div class="afit">{body}</div>'
    bk = f' data-bk="{s["bk"]}"' if s.get('bk') else ''   # lesson 9: the pencil board of this question
    return f'<section class="slide {s["cls"]}"{bk} id="{s["id"]}" data-title="{re.sub("<[^>]+>", "", s["title"])}">{s.get("pre", "")}{kick}<h2>{TX(s["h"])}</h2>{body}</section>'


BDJS = ''
if LESSON >= 9:      # 29.12.2026: the pencil boards (pen9.py, gen9.py, boards9.py), and their engine
    exec(compile(R('boards9.py'), 'boards9.py', 'exec')); 
    if LESSON >= 10: exec(compile(R('boards10.py'), 'boards10.py', 'exec'))
    PBS[:] = [b for b in PBS if any(s['id'] == b.sid for s in SL)]      # the boards of this lesson only
    exec(compile(R('mistakes9.py'), 'mistakes9.py', 'exec')); BDJS = BOARDS()
    _xs = [s for s in SL if s['id'] in EXT9]; assert len(_xs) == len(EXT9), set(EXT9) - {s['id'] for s in _xs}
    SL[:] = [s for s in SL if s['id'] not in EXT9]      # the extensions leave the row of slides, and open from their links
    BDJS += ''.join(f'<template id="x-{s["id"]}">' + render(s, TOTAL_PARTS).replace('<section class="slide', '<section data-ext class="slide', 1) + '</template>\n' for s in _xs) + '<script>\n' + R('ext9.js') + '</script>\n'
NMC = sum(s['body'].count('class="mc"') for s in SL)
NX = sum(s['body'].count('act xlq') for s in SL)
NSV = sum(s['body'].count('act sv') for s in SL)
slides_html = '\n'.join(render(s, TOTAL_PARTS) for s in SL)
fonts = R('shell/fonts.css')
base = R('shell/base.css')
tail = R('shell/tail.html')
gj = json.dumps({k: {f: (TX(FXW(v)) if f != 'en' else v) for f, v in g.items()} for k, g in G.items()}, ensure_ascii=False)
# Lesson 6 on (2026-12-08): a known wrong number typed in an input cell (the years from today instead of the length of the stage, the rate of
# other years, the sum of all receipts) gets its own explanation, as a wrong formula already does. Lessons 1-5 embed xl.js unchanged.
_XLJS = R('xl.js')
if LESSON >= 6:
    _o = "else if(!near(got,want))w=pc&&near(got/100,want)?"
    assert _XLJS.count(_o) == 1
    _XLJS = _XLJS.replace(_o, "else if(!near(got,want)&&((cfg.traps&&cfg.traps[a])||[]).some(([f])=>String(f).replace(/\\s+/g,'')===String(raw).replace(/\\s+/g,'')))w=cfg.traps[a].find(([f])=>String(f).replace(/\\s+/g,'')===String(raw).replace(/\\s+/g,''))[1];" + _o)
if LESSON >= 8:      # 22.12.2026: a written decision in a cell (״חוזה ב״): any wording that names the right alternative, and only it, is correct
    _o = "   const nf=x=>String(x).toUpperCase()"
    assert _XLJS.count(_o) == 1
    _XLJS = _XLJS.replace(_o, "   if(cfg.pick&&cfg.pick[a]){const P=cfg.pick[a],W=String(raw).split(/[^\\u05d0-\\u05eaA-Za-z0-9]+/),hit=t=>t.some(k=>k.length<2?W.includes(k):String(raw).includes(k));"
                          "const w=!raw?'כתבו במילים איזו חלופה עדיפה':hit(P.ok)&&!hit(P.no)?'':P.m;if(w){marks[a]='bad';notes.push(`<b>${a}:</b> ${w}`);}else{marks[a]='ok';ok++;}return;}\n" + _o)
if LESSON >= 9:      # 29.12.2026: the partial solution fills the data, and not always a first row
    _o = 'השורה הראשונה מולאה. המשיכו מכאן: גררו את ידית המילוי או כתבו לבד.'; assert _XLJS.count(_o) == 1
    _XLJS = _XLJS.replace(_o, 'החלק הראשון מולא. המשיכו מכאן לבד.')
_FIX6 = R('fix_l6.js')
if LESSON >= 8:      # the arrows between the stages follow the solution of each sheet (carry_l8.js)
    _a, _b = _FIX6.index("  for(let c=4;c<14;c++){"), _FIX6.index("  let s=w.querySelector(':scope>svg.carry');")
    _FIX6 = _FIX6[:_a] + R('carry_l8.js') + _FIX6[_b:]
js = f'const COURSE={json.dumps(COURSE, ensure_ascii=False)};const LESSON={LESSON};\nconst G={gj};\n' + R('deck.js') + '\n' + _XLJS + '\n' + R('act.js') + (('\n' + R('autofit.js')) if LESSON >= 5 else '') + (('\n' + _FIX6) if LESSON >= 6 else '') + (('\n' + R('l7.js')) if LESSON >= 7 else '') + (('\n' + R('l8.js') + '\n' + R('l8c.js')) if LESSON >= 8 else '') + (('\n' + R('draw9.js')) if LESSON >= 9 else '')
title = f'{COURSE} | שיעור {LESSON} | {LMETA["title"]}'
html = (f'<!doctype html>\n<html lang="he" dir="rtl">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{title}</title>\n<style>\n'
        + fonts + base + R('deck.css') + (R('deck_l5.css') if LESSON >= 5 else '') + (R('deck_l6.css') if LESSON >= 6 else '') + (R('deck_l7.css') if LESSON >= 7 else '') + (R('deck_l8.css') if LESSON >= 8 else '') + (R('board9.css') + R('deck_l9.css') if LESSON >= 9 else '') + (R('deck_l10.css') if LESSON >= 10 else '') + '</style>\n</head>\n<body>\n<div class="stage' + (' wide-x' if LESSON >= 4 else '') + (' l5' if LESSON >= 5 else '') + (' l6' if LESSON >= 6 else '') + (' l7' if LESSON >= 7 else '') + '" id="stage">\n' + slides_html + '\n' + tail
        + '<script>\n(function(){\n' + js + '\n})();\n</script>\n' + BDJS + '</body>\n</html>\n').replace('¤', '$')
for bad in ('—', '־', '–', '…'):
    assert bad not in html.replace(fonts, ''), 'forbidden character ' + bad
out = os.path.join(H, '..', 'lectures', f'lecture-{LESSON}')
os.makedirs(out, exist_ok=True)
open(os.path.join(out, OUTF), 'w', encoding='utf8').write(html)
css = fonts + base + R('deck.css')
used = set()
for m in re.finditer(r'class="([^"]+)"', slides_html + tail + R('deck.js') + R('act.js')):
    for c in m.group(1).split():
        if re.fullmatch(r'[\w-]+', c): used.add(c)
missing = sorted(c for c in used if not re.search(r'\.' + re.escape(c) + r'(?![\w-])', css))
print('slides', html.count('<section class="slide'), 'activities', NACT[0], 'excel', NX, 'solve', NSV, 'mc', NMC, 'bytes', len(html))
print('classes without a rule:', missing)
