# Lesson 9 (29.12.2026): one generator for all the boards, so that every question is written in the same order: the axis, the sums on their points,
# the rates in the arcs, where we stop and why, the stages from the end, and then the vertical table, one figure a click. Values are computed here.
_n2 = lambda v: f'{v:,.2f}'
_n0 = lambda v: f'{v:,.0f}'
_ROWS = ['rate', 'nper', 'pmt', 'pv', 'fv']


AXS = {}
# the chips above the board say what each stage is, so that whoever looks away for two minutes finds the place again (29.12.2026)
STG9 = {'ln1': ['ההחזר', 'סך הריבית', 'היתרה'], 'gr': ['החוב גדל', 'ההחזר'], 'lnr': ['ההחזר הישן', 'היתרה', 'ההחזר החדש'], 'ref': ['ההחזר הישן', 'היתרה', 'ההחזר החדש', 'הבחירה'],
        'ref2': ['היתרה', 'ההצעה: 96', 'באותו משך: 60', 'הבחירה'], 'dw1': ['הצבירה', 'הקצבה'], 'dw2': ['צבירה עד 45', 'צבירה עד 60', 'הקצבה'], 'dw3': ['צבירה עד 45', 'צבירה עד 67', 'הקצבה'], 'dw4': ['היעד בגיל 67', 'ההפקדה']}


def MERGE(b, first, last, text):
    """Several steps that repeat an earlier question become one: everything in them is written, with one sentence."""
    i = next(n for n, s in enumerate(b.steps) if first in s['t']); j = next(n for n, s in enumerate(b.steps) if last in s['t'] and n >= i)
    m = dict(b.steps[i], t=text)
    for s in b.steps[i + 1:j + 1]:
        for k in ('s', 'h', 'u', 'g'): m[k] = list(m[k]) + [x for x in s[k] if k != 'u' or x not in m[k]]
        if 'k' in s and 'k' not in m: m['k'] = s['k']
        if s.get('f'): m['f'] = {**m.get('f', {}), **s['f']}
    for k in ('sd', 'fl', 'q'): m.pop(k, None)
    b.steps[i:j + 1] = [m]
    for c in b.side:
        if c['at'] > j: c['at'] -= j - i
        elif c['at'] > i: c['at'] = i + 1


class AXB:
    """One board. pts: times, strings are gaps. The table stands under the axis: a column per stage, C first, as in the sheet."""

    def __init__(s, key, sid, h, who, story, rows, q, pts, stg, ans, terms, ages=None, unit='זמן'):
        s.b = b = PB(key, sid, h, story, rows, q, stg, ans, terms); BQ9[key] = who
        AXS[key] = s; s.spans, s.nt = [], set()
        s.pts, s.unit, s.K, s.ages = pts, unit, len([x for x in stg if x.startswith('שלב')]), ages or {}
        gap = lambda t: isinstance(t, str)
        pos = [0]
        for a, c in zip(pts, pts[1:]): pos.append(pos[-1] + (.72 if gap(a) or gap(c) else 1))
        s.pos, s.L, s.R = pos, 62, 822
        s.ya, s.ys = 112, 112 + (75 if ages else 56)
        s.yl, s.val = s.ys + 44, {}
        s.cw = {1: 190, 2: 190, 3: 178, 4: 150}[s.K]
        s.ty, s.rh, s.x1 = 316, 49, 806           # right to left, as the live sheet: the names of the rows at the right, stage 1 beside them
        s.wide()
        s.lane = 0

    def wide(s, cw=None):
        s.cw = cw or s.cw
        s.x0 = s.x1 - s.K * s.cw; s.px = s.x0 / 2  # the middle of the free panel, at the left of the table

    def X(s, t): return s.L + (s.R - s.L) * s.pos[s.pts.index(t)] / s.pos[-1]
    def cx(s, k): return s.x1 - s.cw * (k + .5)
    def cy(s, r): return [322, 370, 418, 466, 512][_ROWS.index(r)]

    # ---- the marker: drawn before the pencil writes, over the part of the board that this click speaks about; gone with the next click
    def mk(s, x, y, w, h, c='#ffe04d'):
        d = s.b.steps[-1].setdefault('sd', dict(s=[], h=[])); n = sum(q[0] == 'm' for q in d['h'])
        d['h'].insert(n, ['m', round(x), round(y), round(w), round(h), c])
        return s

    def mring(s, x, y, rx, ry, c=RED):
        s.b.steps[-1].setdefault('sd', dict(s=[], h=[]))['h'].append(['c', round(x, 1), round(y, 1), rx, ry, c])
        return s

    def note(s, k, y, t):
        """The name of a line of the axis, small, at its left end; written once."""
        if k not in s.nt: s.nt.add(k); s.b.p(-12, y, t, 14.5, 700, GREY, 'l')

    def mkrow(s, k, r, txt):
        """Where a figure of the table is seen on the axis: the rate in the arcs, the length of the stage, the sums."""
        if k >= len(s.spans): return
        a, e = s.spans[k]; X = s.X
        if r == 'rate': s.mk(X(a) + 8, s.ya - 48, X(e) - X(a) - 16, 19)
        elif r == 'nper': s.mk(X(a), s.ya - 8, X(e) - X(a), 16)
        elif r == 'pmt':
            f = next(p for p in s.pts[s.pts.index(a) + 1:] if not isinstance(p, str))
            s.mk(X(f) - 26, s.ys - 17, X(e) - X(f) + 52, 22)

    def axis(s, t='מציירים את ציר הזמן, ומסמנים את הזמנים החשובים.', u=()):
        b, g = s.b.step(t, u), lambda t: isinstance(t, str)
        b.ln(s.L - 26, s.ya, s.R + 34, s.ya, NAVY, 3.2).ln(s.R + 22, s.ya - 8, s.R + 34, s.ya, NAVY, 3).ln(s.R + 22, s.ya + 8, s.R + 34, s.ya, NAVY, 3)
        for t in s.pts:
            if g(t): b.w(s.X(t), s.ya + 25, '...', 15, GREY); continue
            b.ln(s.X(t), s.ya - 7, s.X(t), s.ya + 7, NAVY, 3).w(s.X(t), s.ya + 26, _n0(t), 15)
            if t in s.ages: b.p(s.X(t), s.ya + 49, s.ages[t], 14, 800)
        s.note('t', s.ya + 25, s.unit)
        return s

    def sums(s, a, e, txt, row, t, c='#b3541e', q=0):
        """A series: its sum on every point that is drawn, from a to e."""
        b = s.b.step(t, [row] if row else [], q=q)
        P = [x for x in s.pts if not isinstance(x, str) and a <= x <= e]
        for i, x in enumerate(P):
            b.w(s.X(x), s.ys, txt, 15, c)
            if i and s.pts.index(x) - s.pts.index(P[i - 1]) > 1: b.w((s.X(x) + s.X(P[i - 1])) / 2, s.ys, '...', 15, c)
        if row and txt != '?': b.fly(row, s.X(P[0]), s.ys, txt, c)
        s.note('s', s.ys, 'ש״ח')
        return s

    def rate(s, a, e, txt, row, t, each=True, c='#0f6a60'):
        """The rate in the arcs between the points; each=False: one arc over the whole stretch."""
        b = s.b.step(t, [row] if row else [])
        P = [x for x in s.pts if not isinstance(x, str) and a <= x <= e]
        if not each: P = [a, e]
        if isinstance(each, (list, tuple)): P = list(each)
        wide = each is not True
        for i, (x, y) in enumerate(zip(P, P[1:])):
            b._h(['q', round(s.X(x) + 5, 1), s.ya - 10, round(s.X(y) - 5, 1), s.ya - 10, 17 if wide else 15, c, 2.6])
            b.w((s.X(x) + s.X(y)) / 2, s.ya - (33 if wide else 31), txt, 14, c)
        if row: b.fly(row, (s.X(P[0]) + s.X(P[1])) / 2, s.ya - 31, re.search(r'[\d.]+%', txt).group(), c)
        s.note('r', s.ya - 31, 'ריבית')
        return s

    def stop(s, at, t, u=()):
        s.b.step(t, u).ln(s.X(at), 24, s.X(at), s.ya - 11, RED, 3, 1).circ(s.X(at), s.ya + 20, 28 if at > 99 else 23, 16, RED)
        return s

    def stages(s, spans, t='קוראים לשלבים בשם, <b>מהסוף להתחלה</b>. שלב 1 הוא הקטע האחרון.'):
        b = s.b.step(t); s.spans = list(spans)
        for i, (a, e) in enumerate(spans): b.w((s.X(a) + s.X(e)) / 2, 38, f'שלב {i + 1}', 16, CST[i])
        return s

    def table(s, t='מתחת לציר: טבלה אנכית, כמו בגיליון. <b>עמודה לכל שלב</b>, וחמש שורות.'):
        b = s.b.step(t)
        for r in _ROWS: b.w(s.x1 + 14, s.cy(r), r, 16, GREY, 'l')
        for k in range(s.K):
            b.p(s.cx(k), s.ty - 31, f'שלב {k + 1} · {"CDEF"[k]}', 15, 800, CST[k])
            if k: b.ln(s.x1 - k * s.cw, s.ty - 40, s.x1 - k * s.cw, s.cy('fv') + 20, '#b9c2d6', 1.8)
        b.ln(s.x1 + 62, s.ty - 23, s.x0, s.ty - 23, NAVY, 2.6).ln(s.x1, s.ty - 40, s.x1, s.cy('fv') + 20, NAVY, 2.6)
        return s

    def cell(s, k, r, txt, cap, t, row=None, link=None, stage=None, q=0, sd=None, m=None, f=None):
        """One figure of the table, with its caption. link=(k2, r2): it comes from another cell, along an arrow."""
        b = s.b.step(t, [row] if row and not isinstance(row, (list, tuple)) else list(row or []), k=stage, q=q, m=m, f=f)
        x, y = s.cx(k), s.cy(r)
        if sd: b.sd(s.px, 372, sd[0], sd[1], CST[k], src=sd[2] if len(sd) > 2 else None)
        if link:
            x2, y2 = s.cx(link[0]), s.cy(link[1])
            w = tw(txt, 16.5) / 2 + 8
            s.mk(x2 - tw(txt, 16.5) / 2 - 14, y2 - 18, tw(txt, 16.5) + 28, 22)
            if link[0] != k: b.arr(x2 - tw(txt, 16.5) / 2 - 14, y2 - 2, x + w + 2, y - 8, .0 if y2 == y else .12, RED)
        if not link: s.mkrow(k, r, txt)
        b.w(x, y, txt, 16.5, CST[k])
        if cap: b.p(x, y + 17.5, cap, 15.5 if tw(cap, 15.5) < s.cw - 6 else 14, 700)
        if row and not sd and not link and not isinstance(row, (list, tuple)): b.fly(row, x, y, txt.replace('-', ''), CST[k])
        return s

    def land(s, k, first, at, t, low=0):
        """The jump of a series: from its first payment one period back."""
        b = s.b.step(t)
        x1, x2, y = s.X(first), s.X(at), s.yl + low
        s.mring(x1, s.ys - 6, 31, 14)
        b.arr(x1 - 3, s.ys + 7, x2 + (17 if x1 > x2 else 0), y - 3, .22, CST[k]).circ(x2, y - 5, 14, 14, CST[k]).w(x2, y, str(k + 1), 15, CST[k])
        return s

    def carry(s, k, frm, at, t):
        """A single sum goes back from the landing point of the stage before."""
        s.b.step(t).arr(s.X(frm) - 18, s.yl - 5, s.X(at) + 18, s.yl - 5, 0, CST[k])
        return s

    def fwd(s, k, a, e, t):
        """Deposits, or a debt, roll forward to the end of the stage."""
        b, y = s.b.step(t), s.yl
        b.arr(s.X(a) + (18 if s.lane else 2), y - 5, s.X(e) - 18, y - 5, 0, CST[k]).circ(s.X(e), y - 5, 14, 14, CST[k]).w(s.X(e), y, str(k + 1), 15, CST[k])
        s.lane = 1
        return s

    def mark(s, at, k, y=None):
        """The number of a stage on its landing point (a stage without payments has no jump)."""
        y = y or s.yl
        s.b.circ(s.X(at), y - 5, 14, 14, CST[k]).w(s.X(at), y, str(k + 1), 15, CST[k])
        return s

    def res(s, k, r, txt, cap, t, at=None, f=None, ring=True, below=True, strip=None):
        """The result of a stage: into its cell, and under its point on the axis."""
        b = s.b.step(t, f={k if strip is None else strip: f or txt.replace('-', '')})
        x, y = s.cx(k), s.cy(r)
        for q in _ROWS:   # the four figures that enter the function
            if q != r: s.mk(x - s.cw / 2 + 12, s.cy(q) - 18, s.cw - 24, 22)
        b.w(x, y, txt, 16.5, CST[k])
        if cap: b.p(x, y + 20.5, cap, 15.5 if tw(cap, 15.5) < s.cw - 6 else 14, 700)
        if ring: b.circ(x + 1, y - 7.5, min(86, tw(txt, 16.5) / 2 + 21), 16.5, CST[k])
        if at is not None and below:
            v = txt.replace('-', ''); X_ = min(max(s.X(at), len(v) * 4.3 + 8), 872 - len(v) * 4.3)
            b.p(X_, s.yl + 26, v, 15, 800, CST[k])
            if not s.ages: b.p(min(max(s.X(at), 34), 846), s.yl + 42.5, 'שווי היום' if at == 0 else f'שווי ב{s.unit} {_n0(at)}', 15, 700)
        return s

    def closing(s, alts, side, win, y0=318, head='ערך מוחלט, היום', why=None, say=None):
        """Two alternatives, to the end: the absolute value, receiving or paying, the higher or the lower, and why. alts: (name, number, row)."""
        b, xr = s.b, s.x0 - 16
        xl = max(4, xr - 250)
        b.step('עוברים להחלטה. כותבים את שתי החלופות <b>בערך מוחלט</b>, כלומר בלי הסימן.', [r for _, _, r in alts if r], k=s.K)
        b.p((xl + xr) / 2, y0 - 32, head, 15, 800, NAVY)
        for i, (n, v, r) in enumerate(alts):
            b.p(xr, y0 + i * 38, n, 16, 800, NAVY, 'r').w(xl + 8, y0 + i * 38 + 1, v, 17, NAVY, 'l')
            if r: b.fly(r, xl + 60, y0 + i * 38, v)
        act, sup, why_ = {'get': ('מקבלים', 'גבוה', 'הוא השווי היום של מה שמקבלים. גבוה יותר: מקבלים יותר.'), 'pay': ('משלמים', 'נמוך', 'הוא העלות היום של מה שמשלמים. נמוך יותר: משלמים פחות.')}[side]
        b.step('<b>מקבלים או משלמים?</b> חוזרים לסיפור, ולא לסימן שבגיליון.', ['Q'], q=1)
        b.step(f'{say or f"כאן <b>{act}</b> כסף."} לכן בוחרים בערך המוחלט ה<b>{sup}</b>.').w((xl + xr) / 2, y0 + 92, f'{act}: בוחרים בגבוה' if side == 'get' else f'{act}: בוחרים בנמוך', 16, GRN)
        n, v, _ = alts[win]
        b.step(f'הבחירה: <b>{n}</b>. <b>למה?</b> הערך המוחלט {why or why_}', f={s.K: n}).ring(xl + 8 + tw(v, 17) / 2, y0 + win * 38 + 1, v, 17, GRN)
        return s

    def gag(s, paths, lines, t, x=None, y=None, sc=1.0, c='#7a4a00', w=100, tx=None, ty=None):
        """A small original cartoon after the effort; it leaves with the next click."""
        sc *= 1.42 if s.K < 3 else 1.28
        x = x if x is not None else s.px - w * sc / 2; y = y or 312
        s.b.step(t, m='tip')
        s.b.gag(round(x), y, sc, c, paths, lines, round(tx or s.px), round(ty or y + 128 * sc + 24), 16)
        return s


def SER(key, sid, h, who, story, rows, q, pts, series, rates, stops, cols, ans, terms, gag=None, unit='זמן', close=None, split=None, tail=None, intro='קודם קוראים. <b>מה מבקשים?</b> כמה כל התקבולים שווים <b>היום</b>.', stg=None, tip=None, memo=None, ask={}):
    """A present value in stages. series: (from, to, text, row, words). rates: (a, b, text, row, words, each). stops: (time, words, rows).
    cols, from the end: dict(a=landing, e=end, rate=(text, caption, row, words), nper=(n, caption, words[, sum]), pmt=(text, caption, row, words), fv=(...) for stage 1, first)."""
    K = len(cols)
    names = [f'שלב {i + 1}' for i in range(K)] + (['הבחירה'] if close else [])
    STG9[key] = [(f'שנה {c["e"]}' if unit == 'זמן' else f'חודש {c["e"]}') if c['e'] - c['a'] == 1 else f'{"שנים" if unit == "זמן" else "חודשים"} {c["a"] + 1} עד {c["e"]}' for c in cols] + (['הבחירה'] if close else [])
    A = AXB(key, sid, h, who, story, rows, q, pts, names, ans, terms, unit=unit)
    A.K = K; b = A.b
    A.wide({1: 190, 2: 190, 3: 182, 4: 150}[K])
    T = lambda t: f'{unit} {_n0(t)}'
    b.step(intro, ['Q'], k=0).w(A.X(0), A.yl, '?', 20, RED); b.steps[-1]['tmp'] = 1
    A.axis()
    for x in series: A.sums(*x[:5])
    for x in rates: A.rate(*x[:5], each=x[5] if len(x) > 5 else True)
    if K > 1:
        # the whole rule is written once, on the first board; on the others the class says it, and the card confirms it one click later
        b.step({'rent': '<b>איפה עוצרים?</b> כשהריבית משתנה, כשסדרה נעצרת, ו<b>תקופה אחת לפני</b> סדרה או סכום חדשים.', 'rchg': 'הסכום זהה בכל 6 השנים. מהר אומר: אין איפה לעצור. <b>מסכימים?</b> הביטו גם בשורת הריבית.'}.get(key, '<b>איפה עוצרים?</b> סמנו על הציר שלכם את כל נקודות העצירה, ורק אז המשיכו.'), q=1)
        b.card('dfn', 'נקודת עצירה', 'גבול בין שתי עמודות: הריבית משתנה, סדרה נעצרת, או תקופה אחת לפני סדרה או סכום חדשים.')
        if key != 'rent': b.side[-1]['at'] += 1
        for i_, (t_, w_, *u_) in enumerate(stops):
            if i_ in ask: b.step(ask[i_], q=1)
            A.stop(t_, w_, u_[0] if u_ else ())
        A.stages([(c['a'], c['e']) for c in cols])
    A.table()
    prev = None
    for k, c in enumerate(cols):
        L, P = 'CDEF'[k], 'BCDE'[k]
        rt = c['rate']
        if (k, 'rate') in ask: b.step(ask[k, 'rate'], q=1)
        A.cell(k, 'rate', rt[0], rt[1], rt[3], row=rt[2], stage=k)
        n = c['nper']
        A.cell(k, 'nper', str(n[0]), n[1], n[2], sd=n[3] if len(n) > 3 else None)
        p = c['pmt']
        A.cell(k, 'pmt', p[0], p[1], p[3], row=p[2])
        if k == 0:
            if split: b.step(split[0], split[1]).sd(A.px, 372, split[2], split[3], CST[0], z=15.6, src=split[4])
            f = c['fv']; A.cell(0, 'fv', f[0], f[1], f[3], row=f[2])
        else:
            if k == 1: b.card('rem', 'המעבר בין העמודות', 'התוצאה של שלב אחד, בסימן הפוך, היא ה-fv של השלב הבא. כך שום תשלום מאוחר לא הולך לאיבוד.')
            if (k, 'fv') in ask: b.step(ask[k, 'fv'], q=1)
            A.cell(k, 'fv', prev.replace('-', ''), f'=-{P}5', c.get('fvt') or f'<b>fv.</b> בסוף השלב, ב{T(c["e"])}, מחכה השווי של שלב {k}. מעבירים אותו בסימן הפוך: ' + XL(f'=-{P}5'), link=(k - 1, 'pv'))
        if c.get('first'):
            if k == 0:
                b.card('mix', 'בלבול נפוץ', 'החץ אינו יוצא מהתשלום האחרון, ואינו קופץ ישר להיום. הוא יוצא מהתשלום <b>הראשון</b> של השלב, וקופץ תקופה אחת אחורה.'.replace('<b>', '').replace('</b>', ''))
                b.step(f'<b>איפה ינחת השווי של שלב 1?</b> התקבול הראשון בשלב: {T(c["first"])}.', q=1)
                A.land(k, c['first'], c['a'], f'<b>תקופה אחת לפני הראשון</b>: ב{T(c["a"])}. החץ יוצא מהתקבול הראשון, וקופץ תקופה אחת אחורה.')
            else:
                A.land(k, c['first'], c['a'], (f'התקבול הראשון בשלב הזה ב{T(c["first"])}. לכן נוחתים ב{T(c["a"])}' + (', כלומר <b>היום</b>.' if c['a'] == 0 else '.')) + f' גם הסכום שמחכה ב{T(c["e"])} חוזר לשם.')
                b.arr(A.X(c['e']) - 18, A.yl - 5, A.X(c['a']) + 18, A.yl - 5, 0, CST[k])
        else:
            A.carry(k, c['e'], c['a'], f'אין תקבולים בשלב, ולכן רק סכום אחד זז: מ{T(c["e"])} ל{T(c["a"])}' + (', כלומר <b>היום</b>.' if c['a'] == 0 else '.')); A.mark(c['a'], k)
        v = _fin.PV(c['r'], n[0], c['p'], c['f'] if k == 0 else -pv); pv = v
        prev = _n2(v)
        A.res(k, 'pv', prev, f'=PV({L}2,{L}3,{L}4,{L}6)', (c.get('pvt') or (f'Excel מחשב. השווי של כל התקבולים, <b>היום</b>, בסימן מינוס.' if c['a'] == 0 else f'Excel מחשב. זה השווי <b>ב{T(c["a"])}</b>, ועדיין לא היום. לכן ממשיכים.')), at=c['a'])
    if gag: A.gag(gag[0][0], gag[0][1], tip or gag[0][2], **gag[1])
    if close: A.closing(*close)
    for t_ in tail or ():
        if isinstance(t_, tuple): b.step(t_[0]).sd(A.px, 486, t_[1], t_[2], GRN, z=14.6)
        else: b.step(t_, q=int(t_.endswith('?')))
    if memo: b.card('sum', 'לזכור', memo)
    A.pv = pv
    return A
