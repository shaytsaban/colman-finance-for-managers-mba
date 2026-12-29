# Lessons 9 and 10: the tools of the questions with an axis and stage columns (GAX, AXC, CQ, NEAR), moved from content_l9p.py on 29.12.2026.
# GAX: one axis for deposits, withdrawals and loans, in the grammar of kit8 (sums on the points, a series lands one period before its first payment).
# CQ: a question whose columns may each hold another function. SPZX: a payment table and, beside it, the whole Spitzer schedule.
_lib._FXT = re.compile(r'=[A-Z]+\([\[\]a-z, ]*\)|' + _lib._FXT.pattern)      # lessons 9 and 10: the syntax of a function, =PMT(rate, nper, pv, fv), is one left-to-right unit too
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
        g += f'<circle cx="{xb:.1f}" cy="{ym}" r="12" fill="{col}"/>' + T(xb, ym + 5, str(s.get('n', s['k'])), lf, W, fill='#fff', weight=800)
        if s.get('lines'):
            cw = (W - 6 * (K - 1)) / K; cx = order.index(i) * (cw + 6)
            g += f'<rect x="{cx:.1f}" y="{yt - 16}" width="{cw:.1f}" height="{(len(s["lines"]) + 1) * (lf + 4) + 5}" rx="7" fill="{bg}"/>'
            g += T(cx + cw - 7, yt, s.get('lab') or f'שלב {s["k"]}', lf, W, anchor='end', fill=col, weight=800) + T(cx + 7, yt, s['fn'], lf, W, anchor='start', fill=col, weight=800)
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


_SYN = {'pmt': '=PMT(rate, nper, pv, fv)', 'pv': '=PV(rate, nper, pmt, fv)', 'fv': '=FV(rate, nper, pmt, pv)', 'nper': '=NPER(rate, pmt, pv, fv)'}


def CQ(sid, tag, title, stem, task, kicktag, cols, card, done, extra=(), hints=(), traps=None, inotes=None, xtitle='', key=None, past=False):
    """A question in stages where every column has its own target (t = fv, pmt, pv). A cell that points to another column ('=-C6', '=D5+E8') is a
    formula of the solution with a step of its own. extra: rows under the table, dict(row, label, cells, fmt, note, after=column index)."""
    _d, _s, _f, _o = ft([dict(h=c['h'], target=c['t'], rate=c['rate'], nper=c.get('nper', 0), pmt=c.get('pmt', 0), pv=c.get('pv', 0), fv=c.get('fv', 0)) for c in cols])
    ROW = {'rate': 2, 'nper': 3, 'pmt': 4, 'pv': 5, 'fv': 6}
    ref = lambda v: isinstance(v, str) and re.fullmatch(r'=-?[A-Z]\d+(?:\+[A-Z]\d+)?', v)
    for j, c in enumerate(cols):
        for k, r in ROW.items():
            a = f'{chr(67 + j)}{r}'
            if k != c['t'] and ref(c.get(k)):
                _d.pop(a, None); _s[a] = c[k]; _f[a] = 'pct4' if k == 'rate' else 'num0' if k == 'nper' else 'num2'
    inn = dict(inotes or {})
    if past: inn['C5'] = f'<b>סכום ההלוואה (pv):</b> כותבים {XL(str(cols[0]["pv"]))}. הסכום שהתקבל ביום הראשון: בפלוס.'      # the loan was taken long ago, and not today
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
       hints=list(hints), remind='=PMT(rate,nper,pv,fv)' if LESSON < 10 else 'הפונקציות בשאלה: ' + '. '.join(dict.fromkeys(_SYN[c['t']] for c in cols)) + '.', partial=[], traps=traps or {}, inotes=inn, steps=steps, done=done, xtitle=xtitle)
    AUTOKEY[sid] = (last, V[last])
    return {k: v for k, v in V.items() if isinstance(v, (int, float))}


def NEAR(v, **kw):
    for a, e in kw.items(): assert abs(v[a] - e) < .006, (a, v[a], e)


def STEPS5(st, n0=0):
    """Five steps in a row, one per click; a plain table in the printed summary."""
    if MODE == 'pdf': return TABLE(['הצעד', 'מה עושים', 'בגיליון'], [[f'{k + 1}. {t}', d, XL(c) if c else ''] for k, (_, t, d, c) in enumerate(st)])
    return '<div class="stepper s5">' + ''.join(ST(n0 + k + 1, f'<div class="ico"><b class="sn">{k + 1}</b></div><div class="bx"><b>{t}</b><p>{TX(d)}</p>{XL(c) if c else ""}</div>', cls='stp').replace('class="st stp"', f'class="st stp" style="--k:{col}"') for k, (col, t, d, c) in enumerate(st)) + '</div>'


_M5, _M8, _M4 = '=(1+5%)^(1/12)-1', '=(1+8%)^(1/12)-1', '=(1+4%)^(1/12)-1'


def V5(rate, nper, pmt, pv, fv, target, col='C', head='הערך', short=False):
    """Shay, 29.12.2026: never a formula with bare numbers in its brackets. The five figures one under the other, as always, and the formula in the row of
    the unknown, with cell references. target: the row of the formula; its value is written after it."""
    ar = {'pmt': '2,3,5,6', 'pv': '2,3,4,6', 'fv': '2,3,4,5', 'nper': '2,4,5,6', 'rate': '3,4,5,6'}[target]
    f = f'={target.upper()}(' + ','.join(col + x for x in ar.split(',')) + ')'
    R_ = [[f'<b>{r}</b>', nm, ('' if r != target else XL(f) + '<br>') + f'<span dir="ltr">{v}</span>'] for (r, nm, v) in
          (('rate', 'ריבית לתקופה', rate), ('nper', 'מספר התשלומים', nper), ('pmt', 'תשלום בכל תקופה', pmt), ('pv', 'סכום היום', pv), ('fv', 'סכום בסוף', fv))]
    return TABLE(['שם', head], [[a, c] for a, _, c in R_], cls='tight v5') if short else TABLE(['שם', 'המשמעות', head], R_, cls='tight v5')


def SPZ(sid, title, stem, L, n, r, head, notes, done, rows=None, xtitle='', monthly=False, given=None, ask=''):
    """A question whose answer is a Spitzer schedule: the five figures one under the other at the right, the schedule beside them (the grammar of q-spz).
    rows: how many rows of the schedule are built (default: all, and then a total row). given: (payment, opening balance, first year): the loan itself is not known."""
    rows = rows or n; full = rows == n and not given
    d = {'A1': 'הנתון', 'B1': 'שם', 'C1': 'ההלוואה', 'E1': 'חודש' if monthly else 'שנה', 'F1': 'יתרה בתחילה', 'G1': 'החזר', 'H1': 'ריבית', 'I1': 'קרן', 'J1': 'יתרה בסוף'}
    s, y0 = {}, (given[2] if given else 1)
    if given:
        d = {**{k: v for k, v in d.items() if k[0] in 'EFGHIJ'}, 'A1': 'הנתון', 'C1': 'הערך', 'A2': 'ריבית שנתית', 'C2': r, 'A3': 'ההחזר השנתי', 'C3': given[0], 'A4': f'יתרה בתחילת שנה {y0}', 'C4': given[1]}
        s['F2'], pay = '=C4', '=C$3'
    else:
        for k, (nm, en, v) in enumerate([('ריבית חודשית' if monthly else 'ריבית שנתית', 'rate', r), ('מספר החזרי ההלוואה', 'nper', n), ('סכום ההחזר ' + ('החודשי' if monthly else 'השנתי'), 'pmt', None), ('סכום ההלוואה, היום', 'pv', L), ('תשלום חד פעמי בסוף', 'fv', 0)], 2):
            d[f'A{k}'], d[f'B{k}'] = nm, en
            if v is not None: d[f'C{k}'] = v
        s['C4'], s['F2'], pay = '=PMT(C2,C3,C5,C6)', '=C5', '=-C$4'
    for t in range(rows):
        k = 2 + t; d[f'E{k}'] = f'{"חודש" if monthly else "שנה"} {y0 + t}'
        if t: s[f'F{k}'] = f'=J{k - 1}'
        s.update({f'G{k}': pay, f'H{k}': f'=F{k}*C$2', f'I{k}': f'=G{k}-H{k}', f'J{k}': f'=F{k}-I{k}'})
    last = rows + 1; tot = {f'{c}{last + 1}': f'=SUM({c}2:{c}{last})' for c in 'GHI'}
    if full: d[f'E{last + 1}'] = 'סך הכול'; s.update(tot)
    gf = {a: v for a, v in d.items() if isinstance(v, str) and v.startswith('=')}
    V = xl_eval({a: v for a, v in d.items() if a not in gf}, {**gf, **s})
    fv = lambda t: re.sub(r'\{([A-J]\d+)\}', lambda m: f'{abs(V[m.group(1)]):,.2f}', t)
    st = ([] if given else [dict(cells={'C4': s['C4']}, note=fv('<b>ההחזר:</b> {C4} ש״ח. המינוס: הכסף יוצא.'), sel='C4')]) + [
        dict(cells={'F2': s['F2']}, note='<b>יתרה בתחילה:</b> ' + (f'הנתון של שנה {y0}.' if given else 'כל סכום ההלוואה.'), sel='F2'), dict(cells={'G2': s['G2']}, note='<b>החזר:</b> אותו סכום בכל שורה. הדולר נועל את השורה, כי גוררים למטה.', sel='G2'),
        dict(cells={'H2': s['H2']}, note=fv('<b>1. ריבית:</b> היתרה בתחילה, כפול הריבית: {H2}.'), sel='H2'), dict(cells={'I2': s['I2']}, note=fv('<b>2. קרן:</b> ההחזר, פחות הריבית: {I2}.'), sel='I2'),
        dict(cells={'J2': s['J2']}, note=fv('<b>3. יתרה בסוף:</b> היתרה בתחילה, פחות הקרן: {J2}.'), sel='J2')]
    if rows > 1:
        st.append(dict(cells={'F3': '=J2'}, note='<b>השורה הבאה</b> נפתחת ביתרה שבה הסתיימה הקודמת.', sel='F3'))
        if rows > 2: st.append(dict(cells={f'F{k}': s[f'F{k}'] for k in range(4, last + 1)}, note=f'גוררים את F3 עד שורה {last}. בינתיים יוצא 0, כי שאר השורה עוד ריקה.', sel='F3', sel2=f'F{last}'))
        st.append(dict(cells={f'{c}{k}': s[f'{c}{k}'] for k in range(3, last + 1) for c in 'GHIJ'}, note=fv(f'גוררים את G2:J2 עד שורה {last}. ' + notes), sel='G2', sel2=f'J{last}'))
    if full: st.append(dict(cells=tot, note=fv('<b>סיכום:</b> סך הריבית {H%d} ש״ח, וסך הקרן {I%d} ש״ח.' % (last + 1, last + 1)), sel=f'G{last + 1}', sel2=f'I{last + 1}'))
    tag, _ = _qnum('תרגול עצמי', 'תרגול עצמי')
    XLS(sid, title, f'{tag}: {title}', ' '.join(stem), d, s, [190, 52, 112, 18, 78, 116, 106, 100, 106, 112], [1],
        fmt={**({'C2': 'pct0', 'C3': 'num2', 'C4': 'num2'} if given else {'C2': 'pct4' if monthly else 'pct0', 'C3': 'num0', 'C4': 'num2', 'C5': 'num0', 'C6': 'num0'}), **{f'{c}{k}': 'num2' for k in range(2, last + 2) for c in 'FGHIJ'}},
        hints=([] if given else ['ההחזר: PMT, ובתוכה ארבעת התאים האחרים של הטבלה.']) + ['השורה הראשונה: ריבית =F2*C¤2, קרן =G2-H2, יתרה בסוף =F2-I2.', 'היתרה בתחילת השורה הבאה: =J2.'], remind='ריבית: יתרה בתחילה כפול הריבית. קרן: ההחזר פחות הריבית. יתרה בסוף: יתרה בתחילה פחות הקרן.' if given else '=PMT(rate, nper, pv, fv)', partial=[],
        inotes={} if given else {'C3': '<b>nper:</b> מספר ההחזרים.', 'C5': '<b>pv:</b> ההלוואה נכנסת, ולכן בפלוס.', 'C6': '<b>fv:</b> אין תשלום נוסף בסוף, ולכן 0.'}, steps=st, done=fv(done), xtitle=xtitle)
    return V


# the examples of the glossary: a vertical table of values, and never numbers in the brackets of a function (29.12.2026)
def _GX(key, vals, txt):
    if key in G: G[key] = dict(G[key], ex=V5(*vals, short=True) + txt)


_GX('fvf', ('5%', '3', '0', '50,000', '-57,881.25', 'fv'), 'לוויתם 50,000 ש״ח, ובעוד 3 שנים תחזירו 57,881.25 ש״ח.')
_GX('sign', ('5%', '3', '0', '50,000', '-57,881.25', 'fv'), 'הלווה מקבל היום, ולכן pv בפלוס. הוא מחזיר בסוף, ולכן fv במינוס. אצל מפקיד הסימנים הפוכים.')
_GX('pmtf', ('1%', '60', '-4,230.45', '-30,000', '400,000', 'pmt'), 'כדי להגיע מ-30,000 ל-400,000 ש״ח ב-60 חודשים, מפקידים 4,230.45 ש״ח בכל חודש.')
_GX('nperf', ('0.5%', '52.60', '-2,500', '0', '150,000', 'nper'), 'כ-53 הפקדות חודשיות עד 150,000 ש״ח.')
_GX('ratef', ('8.15%', '6', '0', '-50,000', '80,000', 'rate'), '50,000 ש״ח שהפכו ל-80,000 ש״ח ב-6 שנים: 8.15% לשנה.')
_GX('pvf', ('4%', '3', '0', '-88,899.64', '100,000', 'pv'), '100,000 ש״ח בעוד 3 שנים שווים היום 88,899.64 ש״ח.')
if 'type' in G: G['type'] = dict(G['type'], ex='הפקדה ב-1 בכל חודש היא בתחילת התקופה: type של 1. הפקדה ביום האחרון של החודש: type של 0.')
