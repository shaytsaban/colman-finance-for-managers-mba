# Lesson 9, part 4 (Shay, 22.12.2026; moved from lesson 8): deposits and withdrawals (the actuarial balance), from his coursebook sheet "Lecture 7 New", exercise 1.4
# (Amit). The small 10,000 example, Yonatan and Sigal are new. Helpers first: GAX, one axis for deposits, withdrawals and loans, in the grammar of
# kit8 (sums on the points, a series lands one period before its first payment), and CQ, a question whose columns may each hold another function.
_PK = {'in': ('#ffe9cf', '#f0a040', '#a83217'), 'out': ('#dbe8ff', '#4a78d0', '#1c4a9c'), 'loan': ('#d9f3e4', '#25a65f', '#0c6b39')}
_m12 = lambda r, k=12: (1 + r) ** (1 / k) - 1


def GAX(pts, amts, stages, top=None, br=(), W=440, fs=16, n0=1, aria='ציר הזמן והשלבים'):
    """pts: times, '...' marks (each distinct) for gaps. amts {t: (text, 'in' | 'out' | 'loan')}. top {t: label above the point}. br: (a, b, text).
    stages: dict(k, kind, a, b, fn, lines[, text]): 'fwd' carries a sum or deposits forward from a to b; 'back' is a series whose first payment is
    at a and which lands at b; 'mark' is a mark at b with a text. Returns the svg and the click of each stage."""
    T, lf = _lib._txt, fs - 1
    gap = lambda t: isinstance(t, str)
    lw = lambda t: max(23, len(str(t)) * lf * .56 + 9)
    aw = lambda s: len(s.replace(',', '')) * 14 * .57 + s.count(',') * 4 + 6
    pos = [0]
    for a, b in zip(pts, pts[1:]): pos.append(pos[-1] + (.76 if gap(a) or gap(b) else 1))
    L = max(lw(pts[0]) / 2, aw(amts[pts[0]][0]) / 2 if pts[0] in amts else 0, 20) + 3
    R = W - max(lw(pts[-1]) / 2, aw(amts[pts[-1]][0]) / 2 if pts[-1] in amts else 0, 20) - 5
    X = lambda t: L + (R - L) * pos[pts.index(t)] / pos[-1]
    y = 2 + (fs + 4 if top else 0) + (fs + 8 if br else 0)
    ya = y + 30
    p = []
    for t, s in (top or {}).items(): p.append(T(X(t), fs - 1, s, lf, W, fill='#5a6378', weight=800))
    for a, b, s in br:
        yr = 2 + (fs + 4 if top else 0) + fs + 2
        p.append(f'<path d="M{X(a) + 3:.1f} {yr + 6} V{yr} H{X(b) - 3:.1f} V{yr + 6}" fill="none" stroke="#0f7a6e" stroke-width="1.8"/>' + T((X(a) + X(b)) / 2, yr - 4, s, lf, W, fill='#0f6a60', weight=800))
    ends = [t for t in pts if not gap(t)]
    for a, b in zip(ends, ends[1:]):
        dash = ' stroke-dasharray="4 4"' if pts.index(b) - pts.index(a) > 1 else ''
        p.append(f'<path d="M{X(a) + 9:.1f} {ya - 11} Q{(X(a) + X(b)) / 2:.1f} {ya - 30} {X(b) - 9:.1f} {ya - 11}" fill="none" stroke="#8fa0c8" stroke-width="2"{dash}/>')
    p.append(f'<line x1="{L:.1f}" y1="{ya}" x2="{W - 2}" y2="{ya}" stroke="#1b2d55" stroke-width="2.4"/>')
    yb, bh = ya + 20, 24
    keys = [t for t in pts if t in amts]
    for i, t in enumerate(keys):
        s, kd = amts[t]; bg, bd, ink = _PK[kd]; w = aw(s)
        if i and gap(pts[pts.index(t) - 1]) and pts.index(t) - pts.index(keys[i - 1]) == 2 and amts[keys[i - 1]][1] == kd:
            p.append(T((X(t) + X(keys[i - 1])) / 2, yb + 15, '...', fs, W, fill=ink, weight=800))
        p.append(f'<line x1="{X(t):.1f}" y1="{ya + 10}" x2="{X(t):.1f}" y2="{yb}" stroke="{bd}" stroke-width="2"/><rect x="{X(t) - w / 2:.1f}" y="{yb}" width="{w:.1f}" height="{bh}" rx="5" fill="{bg}" stroke="{bd}" stroke-width="1.4"/>'
                 + T(X(t), yb + 17, s, 14, W, fill=ink, weight=800))
    for t in pts:
        if gap(t):
            p.append(f'<rect x="{X(t) - 11:.1f}" y="{ya - 4}" width="22" height="8" fill="#fff"/>' + T(X(t), ya + 4, '...', fs, W, fill='#5a6378', weight=800)); continue
        w = lw(t)
        p.append(f'<rect x="{X(t) - w / 2:.1f}" y="{ya - 11.5}" width="{w:.1f}" height="23" rx="11.5" fill="#fff" stroke="#1b2d55" stroke-width="2"/>' + T(X(t), ya + 5, str(t), lf, W, weight=800))
    two = any(s['kind'] in ('fwd', 'mark') for s in stages) and any(s['kind'] == 'back' for s in stages)
    y0 = yb + bh + 28; y1 = y0 + (29 if two else 0)
    lane = lambda i: 27 * sum(q['kind'] == 'mark' and q['b'] == stages[i]['b'] for q in stages[:i])     # two marks on one day stand one under the other
    low = max([lane(i) for i, s in enumerate(stages) if s['kind'] == 'mark'] or [0])
    yt = (y1 if two else y0) + 33 + low
    K = len(stages)
    order = sorted(range(K), key=lambda i: stages[i].get('col', i))        # the cards stand in the order of the axis
    kstep, g_ = {}, []
    for i, s in enumerate(stages):
        col, bg = _C8[i]; g = ''
        if s['kind'] == 'fwd':
            xa, xb = X(s['a']), X(s['b'])
            joined = any(q['kind'] == 'fwd' and q['b'] == s['a'] for q in stages[:i])    # the chain goes on from the mark of the stage before
            if joined: xa += 13
            g += (('' if joined else f'<circle cx="{xa:.1f}" cy="{y1}" r="4.5" fill="{col}"/>') + f'<path d="M{xa:.1f} {y1} H{xb - 22:.1f}" fill="none" stroke="{col}" stroke-width="2.6"/>'
                  f'<polygon points="{xb - 12:.1f},{y1} {xb - 23:.1f},{y1 - 6} {xb - 23:.1f},{y1 + 6}" fill="{col}"/>')
            ym = y1
        elif s['kind'] == 'back':
            xb = X(s['b']); ym = y0
            g += _elbow8(X(s['a']), yb + bh, xb, y0 - 12, col)
        else:
            xb = X(s['b']); ym = y1 + lane(i)
            g += T(xb + 18, ym + 5, s['text'], lf, W, anchor='start', fill=col, weight=800)
        g += f'<circle cx="{xb:.1f}" cy="{ym}" r="12" fill="{col}"/>' + T(xb, ym + 5, str(s['k']), lf, W, fill='#fff', weight=800)
        if s.get('lines'):
            cw = (W - 6 * (K - 1)) / K; cx = order.index(i) * (cw + 6)
            g += f'<rect x="{cx:.1f}" y="{yt - 16}" width="{cw:.1f}" height="{(len(s["lines"]) + 1) * (lf + 4) + 5}" rx="7" fill="{bg}"/>'
            g += T(cx + cw - 7, yt, f'שלב {s["k"]}', lf, W, anchor='end', fill=col, weight=800) + T(cx + 7, yt, s['fn'], lf, W, anchor='start', fill=col, weight=800)
            for j, ln in enumerate(s['lines']): g += T(cx + 7, yt + (j + 1) * (lf + 4), ln, lf, W, anchor='start', fill='#16213a', weight=700)
        kstep[s['k']] = n0 + i
        g_.append(f'<g class="st" data-n="{(n0 + i) * 10}">{g}</g>' if n0 else g)
    nl = max([len(s.get('lines', [])) for s in stages] or [0])
    H = yt + nl * (lf + 4) + 6 if nl else (y1 if two else y0) + 16 + low
    return f'<svg class="tl" dir="ltr" viewBox="0 0 {W} {H:.0f}" role="img" aria-label="{aria}">' + ''.join(p) + ''.join(g_) + '</svg>', kstep


def AXC(ax, links=(), read='', title='ציר הזמן, שלב אחר שלב'):
    svg, ks = ax
    if MODE == 'pdf':
        ex = [('איך קוראים את השאלה?', read)] * bool(read) + [(a, b) for _, a, b in links]
        return f'<div class="card tlw plan sp7 sp8"><b>{TX(title)}</b>{svg}</div>' + EXPL(ex)
    lk = ''.join(f'<span>{MORE(a, b, "up")}</span>' if k == 0 else ST(ks[k], MORE(a, b, 'up'), 'span') for k, a, b in links)
    head = f'<div class="plh"><b>{TX(title)}</b>' + (MORE('איך קוראים את השאלה?', read, 'up') if read else '') + '</div>'
    return f'<div class="card tlw plan sp7 sp8">{head}{svg}' + (f'<div class="splk">{lk}</div>' if lk else '') + '</div>'


def CQ(sid, tag, title, stem, task, kicktag, cols, card, done, extra=(), hints=(), traps=None, inotes=None, xtitle='', key=None):
    """A question in stages where every column has its own target (t = fv, pmt, pv). A cell that points to another column ('=-C6', '=D5+E8') is a
    formula of the solution with a step of its own. extra: rows under the table, dict(row, label, cells, fmt, note, after=column index)."""
    _d, _s, _f, _o = ft([dict(h=c['h'], target=c['t'], rate=c['rate'], nper=c['nper'], pmt=c.get('pmt', 0), pv=c.get('pv', 0), fv=c.get('fv', 0)) for c in cols])
    ROW = {'rate': 2, 'nper': 3, 'pmt': 4, 'pv': 5, 'fv': 6}
    ref = lambda v: isinstance(v, str) and re.fullmatch(r'=-?[A-Z]\d+(?:\+[A-Z]\d+)?', v)
    for j, c in enumerate(cols):
        for k, r in ROW.items():
            a = f'{chr(67 + j)}{r}'
            if k != c['t'] and ref(c.get(k)):
                _d.pop(a, None); _s[a] = c[k]; _f[a] = 'pct4' if k == 'rate' else 'num0' if k == 'nper' else 'num2'
    inn = dict(inotes or {})
    for x in extra:
        _d[f'A{x["row"]}'] = x['label']
        for L, v in x['cells'].items():
            a = f'{L}{x["row"]}'; _f[a] = x.get('fmt', 'num2')
            if isinstance(v, str): _s[a] = v
            else: _d[a] = v; inn.setdefault(a, x['note'])
    V = xl_eval({a: v for a, v in _d.items() if not (isinstance(v, str) and v.startswith('='))}, {**{a: v for a, v in _d.items() if isinstance(v, str) and v.startswith('=')}, **_s})
    steps = []
    for j, c in enumerate(cols):
        L = chr(67 + j)
        if c.get('why'): inn.setdefault(f'{L}3', f'<b>nper, {c["h"].split(":")[0]}:</b> כותבים ' + XL(str(c['nper'])) + '. ' + c['why'])
        for k, r in ROW.items():
            a = f'{L}{r}'
            if k != c['t'] and ref(c.get(k)):
                n = (c.get('rn') or {}).get(k) or {'rate': 'אותה ריבית לתקופה.', 'pv': 'השווי מהשלב הקודם נכנס ל-pv.', 'pmt': 'ההחזר שכבר חישבנו.', 'nper': 'אותו מספר תשלומים.', 'fv': 'השווי מהשלב הקודם.'}[k]
                steps.append(dict(cells={a: c[k]}, note=f'<b>{k}:</b> {n}', sel=a))
        a = f'{L}{ROW[c["t"]]}'
        steps.append(dict(cells={a: _s[a]}, note=c['note'].replace('{v}', _money(V[a])).replace('{a}', f'{abs(V[a]):,.2f}'), sel=a))
        for x in extra:
            if x.get('after') == j:
                for Lx, v in x['cells'].items():
                    if isinstance(v, str): steps.append(dict(cells={f'{Lx}{x["row"]}': v}, note=x['note'].replace('{v}', _money(V[f'{Lx}{x["row"]}'])), sel=f'{Lx}{x["row"]}'))
    last = f'{chr(66 + len(cols))}{ROW[cols[-1]["t"]]}'
    QX(sid, tag, title, stem, task, _d, _s, {1: [210, 50, 200], 2: [200, 50, 190, 190], 3: [150, 44, 145, 145, 145]}[len(cols)], [1], fmt=_f, kicktag=kicktag, qmc=card,
       hints=list(hints), remind='=PMT(rate,nper,pv,fv)', partial=[], traps=traps or {}, inotes=inn, steps=steps, done=done, xtitle=xtitle)
    AUTOKEY[sid] = (last, V[last])
    return {k: v for k, v in V.items() if isinstance(v, (int, float))}


def NEAR(v, **kw):
    for a, e in kw.items(): assert abs(v[a] - e) < .006, (a, v[a], e)


# ================================================================ part 4: deposits and withdrawals
opener(4, 'הפקדות ומשיכות: איזון אקטוארי', 'שאלת החלק: כמה אפשר למשוך כל חודש מכסף שחסכנו כל חודש?',
       ['הרעיון על שלוש הפקדות ושלוש משיכות', 'תהליך קבוע: ציר, צבירה, מעבר, קצבה', 'עמית והקצבה: מסלול אחד, החלפת מסלול ודחיית פרישה', 'השאלה ההפוכה: רוצים קצבה מסוימת, כמה מפקידים?'], 25, art=C_PENSION,
       note='עד עכשיו הלכנו מהסוף להיום. כאן נפגשים באמצע: ההפקדות הולכות קדימה ליום הפרישה, והמשיכות חוזרות אחורה לאותו יום.')

_w = 11576.25
assert round(_fin.FV(.05, 3, -10000, 0), 2) == 31525 and round(_fin.PMT(.05, 3, -31525, 0), 2) == _w
_ax = GAX([0, 1, 2, 3, 4, 5, 6], {**{t: ('10,000', 'out') for t in (1, 2, 3)}, **{t: ('?', 'in') for t in (4, 5, 6)}},
          [dict(k=1, kind='fwd', a=0, b=3), dict(k=2, kind='back', a=4, b=3)], top={0: 'היום', 3: 'יום הפרישה', 6: 'סוף'}, W=1060, fs=20, n0=1)[0]
_dot = '. ' if MODE == 'pdf' else ''
S('s-dw1', 'שני צדדים, יום אחד', 'הפקדות ומשיכות נפגשות ביום אחד',
  QL('אתם מפקידים 10,000 ש״ח בתום כל שנה, במשך 3 שנים, בתשואה של 5% לשנה. אחר כך אתם מושכים סכום קבוע בתום כל שנה, במשך 3 שנים, עד שהקופה מתרוקנת. כמה תוכלו למשוך בכל שנה?') + '<div class="card tlw dwtop">' + _ax + '<div class="dwk"><span class="k o">' + TX('הפקדה של 10,000 בתום כל שנה') + _dot + '</span><span class="k i">' + TX('משיכה של ? בתום כל שנה') + _dot + '</span><span>' + TX('תשואה: 5% לשנה') + '</span></div></div>'
  + '<div class="row eq3 top dwdef">'
  + DEF('יום הפרישה', 'היום של ההפקדה האחרונה. המשיכה הראשונה מגיעה תקופה אחת אחריו.', 'כאן: תום שנה 3.', 1)
  + DEF('הצבירה', 'הערך העתידי של כל ההפקדות, ביום הפרישה. FV נוחתת על ההפקדה האחרונה.', '3 הפקדות של 10,000 ב-5%: 31,525 ש״ח.', 1)
  + DEF('איזון אקטוארי', 'ביום הפרישה הצבירה שווה לערך הנוכחי של כל המשיכות. לכן אפשר לחלץ את המשיכה.', '11,576.25 ש״ח בכל שנה: ' + XL('=PMT(5%,3,-31525,0)'), 2)
  + '</div>' + ST(3, '<b>' + TX('מאיפה הכסף?') + '</b> ' + TX('הופקדו 30,000, ונמשכו 34,728.75. ההפרש הוא התשואה.') + ' ' + XT('s-dwbal', 'הקופה, שנה אחר שנה'), cls='band note'), kick='חלק 4 · הרעיון')
BX9['dw1'] = ('s-dwbal', 'הקופה, שנה אחר שנה')

_bal, _rows, _b = [0], [], 0
for _t in range(1, 7):
    _i = _b * .05; _mv = 10000 if _t <= 3 else -_w; _e = round(_b + _i + _mv, 2)
    _rows.append([f'{_t}', f'{_b:,.2f}', f'{_i:,.2f}', ('+' if _mv > 0 else '−') + f'{abs(_mv):,.2f}', f'{abs(_e):,.2f}']); _b = _e; _bal.append(_e)
assert abs(_b) < .01
_hd = ['תום שנה', 'יתרה בתחילה', 'תשואה 5%', 'הפקדה או משיכה', 'יתרה בסוף']
S('s-dwbal', 'הקופה, שנה אחר שנה', 'איך הקופה מתמלאת, ואז מתרוקנת בדיוק במשיכה האחרונה',
  '<div class="row dwb top"><div class="card">'
  + '<table class="tbl2 dwt"><tr>' + ''.join(f'<th>{TX(h)}</th>' for h in _hd) + '</tr>'
  + ''.join(f'<tr class="st {"o" if i < 3 else "i"}" data-n="{(i + 1) * 10}">' + ''.join(f'<td><span dir="ltr">{c}</span></td>' for c in r) + '</tr>' for i, r in enumerate(_rows)) + '</table></div>'
  + '<div class="card" style="position:relative">' + AS9(A_PIG(), 65, 'position:absolute;left:55.3%;top:33px;width:41.7%') + VBARS([dict(x=52 + 78 * i, label=f'{i}', val=max(_bal[i], 1), disp=f'{_bal[i]:,.0f}', n=i, fill='#4a78d0' if i <= 3 else '#f0a040') for i in range(7)], W=572, H=440, title='היתרה בקופה בתום כל שנה') + '</div></div>'
  + ST(7, '<b>' + TX('מאיפה הכסף?') + '</b> ' + TX('הופקדו 30,000, ונמשכו 34,728.75. ההפרש, 4,728.75, הוא התשואה, והיא ממשיכה להצטבר גם בתקופת המשיכות.'), cls='band tip'), kick='חלק 4 · הרחבה, לא חובה')

def STEPS5(st, n0=0):
    """Five steps in a row, one per click; a plain table in the printed summary."""
    if MODE == 'pdf': return TABLE(['הצעד', 'מה עושים', 'בגיליון'], [[f'{k + 1}. {t}', d, XL(c) if c else ''] for k, (_, t, d, c) in enumerate(st)])
    return '<div class="stepper s5">' + ''.join(ST(n0 + k + 1, f'<div class="ico"><b class="sn">{k + 1}</b></div><div class="bx"><b>{t}</b><p>{TX(d)}</p>{XL(c) if c else ""}</div>', cls='stp').replace('class="st stp"', f'class="st stp" style="--k:{col}"') for k, (col, t, d, c) in enumerate(st)) + '</div>'


_M5, _M8, _M4 = '=(1+5%)^(1/12)-1', '=(1+8%)^(1/12)-1', '=(1+4%)^(1/12)-1'
_v = CQ('q-dw1', 'מחברת', 'עמית והקצבה: מסלול אחד',
   ['עמית בת 20 היום. היא תפקיד לקרן פנסיה 1,000 ש״ח בתום כל חודש, עד גיל 60. חודש אחרי ההפקדה האחרונה תקבל את הקצבה הראשונה, ומאז קצבה קבועה בתום כל חודש, עד גיל 120. אחרי הקצבה האחרונה לא נותר כסף בקופה. התשואה השנתית האפקטיבית היא 5% בכל התקופה, גם בשנות הקצבה.', '<b>נדרש:</b> מהי הקצבה החודשית?'],
   'תורכם: שלב 1, כמה נצבר בגיל 60. שלב 2, איזו קצבה הצבירה מממנת. לחצו ״בדיקה״. צריך לצאת 6,381.63.', 'מסבירים יחד',
   [dict(h='שלב 1: הפקדות', t='fv', rate=_M5, nper='=40*12', pmt=-1000, pv=0, why='מגיל 20 עד 60: 40 שנה, 12 הפקדות בשנה.', note='<b>שלב 1, הצבירה:</b> {v} ש״ח, ביום ההפקדה האחרונה, גיל 60.'),
    dict(h='שלב 2: קצבה', t='pmt', rate='=C2', nper='=60*12', pv='=-C6', fv=0, why='מגיל 60 עד 120: 60 שנה, 12 קצבאות בשנה.', rn={'pv': 'המעבר. הצבירה נכנסת ל-pv בסימן הפוך: מבחינת עמית היא מופקדת, ותחזור כקצבה.', 'rate': 'אותה תשואה: 5% לשנה.'},
         note='<b>שלב 2, הקצבה:</b> {v} ש״ח בתום כל חודש.')],
   AXC(GAX([0, 1, '...', 480, 481, '....', 1200], {1: ('1,000', 'out'), 480: ('1,000', 'out'), 481: ('?', 'in'), 1200: ('?', 'in')},
           [dict(k=1, kind='fwd', a=0, b=480, fn='FV', lines=['nper=40*12', 'pmt=-1,000', 'pv=0']), dict(k=2, kind='back', a=481, b=480, fn='PMT', lines=['nper=60*12', 'pv=-C6', 'fv=0'])],
           top={0: 'גיל 20', 480: 'גיל 60', 1200: 'גיל 120'}),
       read='הכול בחודשים. 480 הפקדות, עד יום ההולדת ה-60. הקצבה הראשונה חודש אחריו, חודש 481, ולכן 720 קצבאות עד חודש 1,200.',
       links=[(1, 'למה נוחתים בחודש 480?', 'FV נוחתת על ההפקדה האחרונה: חודש 480, גיל 60. זה יום הפרישה.'),
              (2, 'למה pv במינוס?', 'שלב 2 מתחיל בהפקדה: כל הצבירה נשארת בקופה ומניבה תשואה. הכסף ״יוצא״ לקופה, ולכן במינוס, והקצבה חוזרת בפלוס.'),
              (2, 'למה fv של 0?', 'אחרי הקצבה האחרונה לא נותר כסף בקופה.')]),
   '6,381.63 ש״ח בכל חודש. הפקדות של 480,000 מממנות 720 קצבאות.',
   hints=['שלב 1 הוא FV: rate חודשי, nper של 480, pmt של 1,000 במינוס, pv של 0.', 'שלב 2 הוא PMT: אותה ריבית, nper של 720, pv =-C6, fv של 0.'],
   traps={'D4': [('=PMT(D2,D3,C6,D6)', 'הצבירה נכנסת ל-pv בסימן הפוך: היא מופקדת, והקצבה מתקבלת.'), ('=C6/D3', 'חלוקה פשוטה מתעלמת מהתשואה בתקופת המשיכות. הצבירה ממשיכה להניב תשואה גם אחרי גיל 60.')]}, xtitle='עמית: מסלול אחד')
NEAR(_v, C6=1482524.59, D4=6381.63)

_v = CQ('q-dw2', 'מחברת', 'עמית מחליפה מסלול בגיל 45',
   ['עמית מפקידה 1,000 ש״ח בתום כל חודש, מגיל 20 עד גיל 60. חודש אחרי ההפקדה האחרונה היא מקבלת את הקצבה הראשונה, ומאז קצבה קבועה בתום כל חודש, עד גיל 120. בסוף לא נותר כסף בקופה. התשואה השנתית האפקטיבית היא 8% עד גיל 45, ו-5% אחר כך.', '<b>נדרש:</b> מהי הקצבה החודשית, ובכמה היא גבוהה מ-6,381.63 ש״ח, הקצבה של שאלה 8?'],
   'תורכם: עוצרים כשהתשואה משתנה, וביום הפרישה. לחצו ״בדיקה״. צריך לצאת 9,274.42.', 'מסבירים יחד',
   [dict(h='שלב 1: גיל 20 עד 45', t='fv', rate=_M8, nper='=25*12', pmt=-1000, pv=0, why='25 שנה ב-8%.', note='<b>שלב 1:</b> {v} ש״ח בגיל 45.'),
    dict(h='שלב 2: גיל 45 עד 60', t='fv', rate=_M5, nper='=15*12', pmt=-1000, pv='=-C6', why='15 שנה ב-5%.', rn={'pv': 'המעבר. מה שנצבר עד גיל 45 נשאר בקופה, וממשיך לצבור.'}, note='<b>שלב 2:</b> {v} ש״ח בגיל 60: הצבירה הקודמת, ועוד 180 הפקדות.'),
    dict(h='שלב 3: קצבה', t='pmt', rate='=D2', nper='=60*12', pv='=-D6', fv=0, why='60 שנה של קצבאות.', rn={'pv': 'הצבירה בגיל 60, בסימן הפוך.', 'rate': 'אותה תשואה: 5% לשנה.'}, note='<b>שלב 3, הקצבה:</b> {v} ש״ח. גבוהה ב-2,892.79 ש״ח.')],
   AXC(GAX([0, 1, '...', 300, 301, '....', 480, 481, '.....', 1200], {1: ('1,000', 'out'), 300: ('1,000', 'out'), 480: ('1,000', 'out'), 481: ('?', 'in'), 1200: ('?', 'in')},
           [dict(k=1, kind='fwd', a=0, b=300, fn='FV', lines=['nper=25*12', 'pmt=-1,000', 'pv=0']), dict(k=2, kind='fwd', a=300, b=480, fn='FV', lines=['nper=15*12', 'pmt=-1,000', 'pv=-C6']),
            dict(k=3, kind='back', a=481, b=480, fn='PMT', lines=['nper=60*12', 'pv=-D6', 'fv=0'])],
           top={0: 'גיל 20', 300: 'גיל 45', 480: 'גיל 60', 1200: 'גיל 120'}, br=[(0, 300, '8% לשנה'), (300, 1200, '5% לשנה')]),
       links=[(2, 'למה גם pmt וגם pv?', 'בשלב 2 קורים שני דברים יחד: 908,990.96 שכבר נצברו ממשיכים לצבור, ועמית ממשיכה להפקיד 1,000 בכל חודש.'),
              (3, 'טעות: לשכוח את שלב 1', 'אם ה-pv של שלב 2 הוא 0, נעלמות 25 שנות הפקדה. הקצבה יוצאת 1,139.96, במקום 9,274.42.')]),
   '9,274.42 ש״ח בכל חודש: 2,892.79 ש״ח יותר מאשר במסלול אחד של 5%.',
   hints=['שלב 1: FV ב-8%, 300 הפקדות. שלב 2: FV ב-5%, 180 הפקדות, pv =-C6.', 'שלב 3: PMT ב-5%, 720 קצבאות, pv =-D6.'], xtitle='עמית: החלפת מסלול')
NEAR(_v, C6=908990.96, D6=2154551.51, E4=9274.42)

S('s-dwstop', 'עוצרים רגע: הפקדות ומשיכות', 'עוצרים רגע: מה הזיז את הקצבה של עמית?',
  QL('עמית מפקידה 1,000 ש״ח בכל חודש עד גיל 60, בשני המסלולים. למה הקצבה שלה היא 6,381.63 ש״ח במסלול הראשון, ו-9,274.42 ש״ח במסלול השני?') + '<div class="row eq2 top"><div class="card" style="position:relative">' + AS9(A_SNOW(), 15, 'position:absolute;left:5.5%;top:3.3%;width:58.3%') + VBARS([dict(x=100, label='5%, פרישה ב-60', val=6381.63, disp='6,382', n=1, fill='#8fa0c8'), dict(x=286, label='8% עד גיל 45', val=9274.42, disp='9,274', n=2, fill='#4a78d0'),
        dict(x=472, label='וגם פרישה ב-67', val=13797.89, disp='?', n=3, fill='#d9d2fb')], W=572, H=420, title='הקצבה החודשית, בש״ח') + '</div>'
  + '<div class="card"><b class="ct">' + TX('אותה הפקדה: 1,000 ש״ח בכל חודש') + '</b><ul class="lg">'
  + ST(2, TX('תשואה גבוהה ב-25 השנים הראשונות מגדילה את הסכום שצובר תשואה בכל השנים הבאות.'), 'li') + ST(3, TX('ואם עמית פורשת בגיל 67? נחשו אם הקצבה תגדל, ולמה, ובדקו בבית: שאלה 10. גובה העמודה באיור אינו התשובה.'), 'li') + ST(4, '<b>' + TX('שימו לב:') + '</b> ' + TX('תשואה של 8% או של 5% היא הנחה, לא הבטחה.'), 'li') + '</ul></div></div>'
  , kick='חלק 4 · סיכום ביניים')

S('s-dwflow', 'מאיזה צד מתחילים?', 'מאיזה צד של הציר מתחילים?',
  QL('ניסימיקו שואל כמה השכירות שווה היום. עמית מפקידה 1,000 ש״ח בכל חודש, ושואלת איזו קצבה תקבל. יונתן רוצה קצבה של 8,000 ש״ח בכל חודש, ושואל כמה להפקיד. מאיזה צד של הציר מתחיל כל אחד מהם?')
  + TABLE(['מי שואל?', 'מאיפה מתחילים', 'מה עובר בין העמודות'], [
      [ST(k, x, 'span') if k else x for k, x in zip((0, n, n), r)] for n, r in enumerate((
      ('<b>' + TX('ניסימיקו:') + '</b> ' + TX('כמה שווים היום התקבולים?'), TX('מהסוף, ואחורה עד היום'), TX('ה-pv נכנס ל-fv של העמודה הבאה: ') + XL('=-C5')),
      ('<b>' + TX('עמית:') + '</b> ' + TX('ההפקדה ידועה. מהי הקצבה?'), TX('מההפקדה הראשונה, וקדימה ליום הפרישה'), TX('ה-fv נכנס ל-pv של העמודה הבאה: ') + XL('=-C6')),
      ('<b>' + TX('יונתן:') + '</b> ' + TX('הקצבה ידועה. מהי ההפקדה?'), TX('מהקצבה האחרונה, ואחורה ליום הפרישה'), TX('ה-pv נכנס ל-fv של העמודה הבאה: ') + XL('=-C5'))), 1)])
  + BAND('dg', 'הכלל אחד: מתחילים מהצד שבו ידועים גם הסכום, גם מספר התשלומים וגם הריבית.', 4), kick='חלק 4 · מאיפה מתחילים')


_v = CQ('q-dw3', 'מחברת', 'עמית דוחה את הפרישה לגיל 67',
   ['עמית מפקידה 1,000 ש״ח בתום כל חודש, מגיל 20 עד גיל 67. חודש אחרי ההפקדה האחרונה היא מקבלת את הקצבה הראשונה, ומאז קצבה קבועה בתום כל חודש, עד גיל 120. בסוף לא נותר כסף בקופה. התשואה השנתית האפקטיבית היא 8% עד גיל 45, ו-5% אחר כך.', '<b>נדרש:</b> מהי הקצבה החודשית, ובכמה היא גבוהה מ-9,274.42 ש״ח, הקצבה של שאלה 9?'],
   'נסו לבד. רק שני מספרים משתנים. איזה nper גדל, ואיזה קטן?', 'לבית',
   [dict(h='שלב 1: גיל 20 עד 45', t='fv', rate=_M8, nper='=25*12', pmt=-1000, pv=0, why='25 שנה ב-8%, בלי שינוי.', note='<b>שלב 1:</b> {v} ש״ח בגיל 45. בלי שינוי.'),
    dict(h='שלב 2: גיל 45 עד 67', t='fv', rate=_M5, nper='=22*12', pmt=-1000, pv='=-C6', why='מגיל 45 עד 67: 22 שנה, במקום 15.', rn={'pv': 'הצבירה של שלב 1 ממשיכה.'}, note='<b>שלב 2:</b> {v} ש״ח בגיל 67.'),
    dict(h='שלב 3: קצבה', t='pmt', rate='=D2', nper='=53*12', pv='=-D6', fv=0, why='מגיל 67 עד 120: 53 שנה, במקום 60.', rn={'pv': 'הצבירה בגיל 67, בסימן הפוך.', 'rate': 'אותה תשואה: 5% לשנה.'}, note='<b>שלב 3, הקצבה:</b> {v} ש״ח. גבוהה ב-4,523.47 ש״ח.')],
   AXC(GAX([0, 1, '...', 300, 301, '....', 564, 565, '.....', 1200], {1: ('1,000', 'out'), 300: ('1,000', 'out'), 564: ('1,000', 'out'), 565: ('?', 'in'), 1200: ('?', 'in')},
           [dict(k=1, kind='fwd', a=0, b=300, fn='FV', lines=['nper=25*12', 'pmt=-1,000', 'pv=0']), dict(k=2, kind='fwd', a=300, b=564, fn='FV', lines=['nper=22*12', 'pmt=-1,000', 'pv=-C6']),
            dict(k=3, kind='back', a=565, b=564, fn='PMT', lines=['nper=53*12', 'pv=-D6', 'fv=0'])],
           top={0: 'גיל 20', 300: 'גיל 45', 564: 'גיל 67', 1200: 'גיל 120'}, br=[(0, 300, '8% לשנה'), (300, 1200, '5% לשנה')]),
       links=[(3, 'למה הקצבה גדלה כל כך?', 'שלושה דברים פועלים יחד: עוד 84 הפקדות, עוד 7 שנים של תשואה על כל הצבירה, ו-84 קצבאות פחות.')]),
   '13,797.89 ש״ח בכל חודש: 4,523.47 ש״ח יותר מאשר בפרישה בגיל 60.',
   hints=['שני השינויים: nper של שלב 2 הוא =22*12, ו-nper של שלב 3 הוא =53*12.', 'כל השאר זהה לשאלה הקודמת.'], xtitle='עמית: פרישה בגיל 67')
NEAR(_v, D6=3131593.77, E4=13797.89)

_v = CQ('q-dw4', 'חדשה', 'השאלה ההפוכה: איזו הפקדה תממן קצבה רצויה?',
   ['יונתן בן 30 היום. עד גיל 67 יפקיד סכום קבוע בתום כל חודש. חודש אחרי ההפקדה האחרונה הוא רוצה להתחיל לקבל קצבה של 8,000 ש״ח בתום כל חודש, עד גיל 90. בסוף לא נותר כסף בקופה. התשואה השנתית האפקטיבית היא 4%, גם בשנות הקצבה.', '<b>נדרש:</b> כמה עליו להפקיד בכל חודש?'],
   'נסו לבד. הפעם הקצבה ידועה. לכן מתחילים ממנה, והולכים אחורה לגיל 67.', 'לבית',
   [dict(h='שלב 1: כמה צריך בגיל 67', t='pv', rate=_M4, nper='=23*12', pmt=8000, fv=0, why='מגיל 67 עד 90: 23 שנה, 12 קצבאות בשנה.', note='<b>שלב 1:</b> {v}. בגיל 67 צריכים להיות בקופה {a} ש״ח.'),
    dict(h='שלב 2: ההפקדה', t='pmt', rate='=C2', nper='=37*12', pv=0, fv='=-C5', why='מגיל 30 עד 67: 37 שנה, 12 הפקדות בשנה.', rn={'fv': 'היעד. הסכום שצריך בגיל 67 הוא הערך העתידי של ההפקדות.', 'rate': 'אותה תשואה: 4% לשנה.'}, note='<b>שלב 2, ההפקדה:</b> {v}. המינוס: הכסף יוצא מיונתן.')],
   AXC(GAX([0, 1, '...', 444, 445, '....', 720], {1: ('?', 'out'), 444: ('?', 'out'), 445: ('8,000', 'in'), 720: ('8,000', 'in')},
           [dict(k=1, kind='back', a=445, b=444, fn='PV', lines=['nper=23*12', 'pmt=8,000', 'fv=0'], col=1), dict(k=2, kind='fwd', a=0, b=444, fn='PMT', lines=['nper=37*12', 'pv=0', 'fv=-C5'], col=0)],
           top={0: 'גיל 30', 444: 'גיל 67', 720: 'גיל 90'}),
       links=[(1, 'למה מתחילים מהקצבה?', 'מתחילים מהצד שבו הכול ידוע. כאן ידועים הסכום ומספר הקצבאות, ולכן שלב 1 הוא PV של המשיכות.'),
              (2, 'למה הצבירה ב-fv?', 'ביום הפרישה ההפקדות צריכות להגיע ליעד: זה הערך העתידי שלהן. אין סכום התחלתי, ולכן pv של 0.'),
              (2, 'טעות: 2,208,000 חלקי 444', 'סך הקצבאות חלקי מספר ההפקדות נותן 4,972.97. התשואה, לאורך 60 שנה, מורידה את ההפקדה ל-1,454.73.')]),
   '1,454.73 ש״ח בכל חודש. ההפקדות מסתכמות ב-645,900 ש״ח, והקצבאות ב-2,208,000 ש״ח.',
   hints=['שלב 1: PV של 276 קצבאות של 8,000.', 'שלב 2: PMT עם pv של 0 ו-fv =-C5.'], xtitle='יונתן: הפקדה לקצבה רצויה')
NEAR(_v, C5=-1452219.68, D4=-1454.73)
