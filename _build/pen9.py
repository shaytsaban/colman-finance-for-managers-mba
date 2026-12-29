# Lesson 9: the kit of the pencil boards (29.12.2026, from the options course). A board takes the place of its slide. It opens on the whole question with all of its data
# and nothing solved; then one small move a click: first in words, then the pencil writes or draws. Every written sum is evaluated here.
import json as _pj, math
_bj = R('board9.js')
FW = {m.group(1): float(m.group(2)) for m in re.finditer(r"'(.)':\[([\d.]+),'M", _bj)}
NAVY, RED, GRN, GREY, AMB = '#16213a', '#d4381c', '#12804c', '#5d6880', '#a86a00'
CST = ['#5b3be0', '#0f7a6e', '#c4421f', '#1f4f8f']     # the colours of stages 1 to 4, as on the axis of the slide
BDS, PBS = {}, []


def tw(t, z):
    u = z / 10
    return sum((5 if c == ' ' else FW[c] + 1.9) * u for c in t) - 1.9 * u


def nev(t):
    return eval(t.replace(',', '').replace('×', '*').replace('−', '-').strip(), {'__builtins__': {}})


def chk(key, t):
    """Every equality that is said or written holds."""
    t = t.replace('−', '-').replace('×', '*')
    if '^' in t: return      # a power: checked where it is written
    for m in re.finditer(r'[-(]*\d[\d,.]*\)*(?: [-+*=] \(*-?\d[\d,.]*\)*)+', t):
        if '=' not in m.group(): continue
        P_ = [nev(p.rstrip('.,')) for p in m.group().rstrip('.,').split('=')]
        assert max(P_) - min(P_) < 1e-9, (key, m.group())


DOT = ['M-4.6 0A4.6 4.6 0 1 0 4.6 0A4.6 4.6 0 1 0 -4.6 0', 'M-2.2 0A2.2 2.2 0 1 0 2.2 0A2.2 2.2 0 1 0 -2.2 0']


class PB:
    def __init__(s, key, sid, h, story, rows, q, stg, ans, terms):
        s.key, s.sid, s.h, s.story, s.rows, s.q, s.stg, s.ans, s.terms = key, sid, h, story, rows, q, stg, ans, terms
        s.steps, s.side = [], []
        PBS.append(s)

    # ---- a click: what is said, which data it uses, its stage, a stop to think (q), a tip or a "what not to do" (m), and what was found (f)
    def step(s, t, u=(), k=None, q=0, m=None, f=None, tmp=0, g=()):
        d = dict(t=t, s=[], h=[], u=list(u), tmp=tmp or int(bool(m)), g=list(g))
        if k is not None: d['k'] = k
        if q: d['q'] = 1
        if m: d['m'] = m
        if f: d['f'] = f
        s.steps.append(d)
        return s

    def _h(s, L): s.steps[-1]['h'].append(L); return s
    def _s(s, L): s.steps[-1]['s'].append(L); return s
    def p(s, x, y, t, z=16, w=700, c=GREY, a='c'): return s._h(['t', round(x, 1), round(y, 1), t, z, w, c, a])
    def w(s, x, y, t, z=20, c=NAVY, a='c'): return s._h(['w', round(x, 1), round(y, 1), t, z, c, a])
    def circ(s, x, y, rx, ry, c=RED): return s._h(['c', round(x, 1), round(y, 1), round(rx, 1), round(ry, 1), c])
    def ln(s, x1, y1, x2, y2, c=NAVY, w=3, dash=0): return s._h(['l', round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), c, w] + ([1] if dash else []))
    def arr(s, x1, y1, x2, y2, b=.15, c=RED): return s._h(['a', round(x1), round(y1), round(x2), round(y2), b, c])
    def hi(s, x, y, w, h, c='#ffd84d'): return s._h(['m', round(x), round(y), round(w), round(h), c])
    def dot(s, x, y, c=NAVY, z=1): return s._h(['d', round(x, 1), round(y, 1), z, c, DOT])
    def kp(s, grp, S=(), Hh=()):
        """Sums that stay on the board until the last step of their group."""
        d = s.steps[-1].setdefault('kp', dict(s=[], h=[])); s.steps[-1]['grp'] = grp
        d['s'] += [list(x) for x in S]; d['h'] += [list(x) for x in Hh]
        return s

    def ar(s, x1, y1, x2, y2, b=.0, c=GREY):
        """An arrow that leaves with the next click."""
        s.steps[-1].setdefault('ar', []).append(['a', round(x1), round(y1), round(x2), round(y2), b, c]); return s

    def ring(s, x, y, t, z=20, c=RED): return s.circ(x + 1, y - z * .5, tw(t, z) / 2 + 12, z * .6 + 7, c)
    def fly(s, row, x, y, t, c=NAVY): s.steps[-1].setdefault('fl', []).append([row, round(x, 1), round(y - 8, 1), t, c]); return s

    def sd(s, x, y, eq, caps, c=NAVY, z=20, src=None):
        """The side sum: an equation in the free corner of the chart, with a caption under every number. It leaves with the next click."""
        d = s.steps[-1].setdefault('sd', dict(s=[], h=[]))
        W_ = tw(eq, z)
        wd = max(W_ + 44, 250)
        if x - wd / 2 < 0 and ' = ' in eq:      # a narrow corner: the calculation on one line, its result on the next
            lhs, res = eq.rsplit(' = ', 1); z = max(z, 16.5); W_ = tw(lhs, z); wd = min(2 * x - 8, max(W_ + 30, 230)); chk(s.key, eq)
            assert W_ < wd - 6, (s.key, eq, W_, wd)
            d['s'].append(['r', round(x - wd / 2, 1), y - 34, round(wd, 1), 146, '#fff9e3', '#e6cf8a', 10]); d['h'].append(['w', x, y - 4, lhs, z, c, 'c'])
            s._caps(d['h'], x - W_ / 2, y + 18, lhs, caps[:-1], z)
            d['h'] += [['w', x, y + 74, '= ' + res, z + 2, c, 'c'], ['t', x, y + 97, caps[-1], 15, 800, c, 'c']]
            for i, row in (src or {}).items(): s._from(row, x - W_ / 2, y - 4, lhs, i, z, c)
            return s
        d['s'].append(['r', round(x - wd / 2, 1), y - 34, round(wd, 1), 74, '#fff9e3', '#e6cf8a', 10])
        d['h'].append(['w', x, y, eq, z, c, 'c'])
        n = len(d['h'])
        s._caps(d['h'], x - W_ / 2, y + 24, eq, caps, z)
        for i, row in (src or {}).items(): s._from(row, x - W_ / 2, y, eq, i, z, c)
        if any(q[2] > y + 30 for q in d['h'][n:]): d['s'][-1][4] = 90   # captions on two lines
        return s

    def _nums(s, eq): return [(m.start(), m.end()) for m in re.finditer(r'-?\d[\d,.]*', eq.replace('(-', '( '))]

    def _from(s, row, x0, y, eq, i, z, c):
        """Number i of the equation comes from the data: it flies from its ringed row."""
        a, e = s._nums(eq)[i]
        s.fly(row, x0 + (tw(eq[:a], z) + tw(eq[:e], z)) / 2, y, eq[a:e], c)

    def grow(s, x, y, eq, caps, how, z=20, c=NAVY, k=None, f=None):
        """An equation that stays, written one number a click: how = [(what is said, data rows, how many numbers)]. The ring closes on the result."""
        eq = eq.replace('= ', '=  '); N, C, a0, i = s._nums(eq), [], 0, 0
        s._caps(C, x, y + 23, eq, caps, z)
        assert len(C) == len(N) == sum((h + (1,))[2] for h in how), (s.key, eq)
        for j, h in enumerate(how):
            n = (h + (1,))[2]
            s.step(h[0], h[1], k=k if j == 0 else None, f=f if j == len(how) - 1 else None)
            e = N[i + n - 1][1]; seg = eq[a0:e]; a = a0 + len(seg) - len(seg.lstrip())
            s._h(['w', round(x + tw(eq[:a], z), 1), y, seg.strip(), z, c, 'l'])
            s.steps[-1]['h'] += C[i:i + n]
            if h[1]: s._from(h[1][0], x, y, eq, i, z, c)
            a0, i = e, i + n
        s._ans(y)
        res = eq.rsplit('= ', 1)[1].strip()
        return s.ring(x + tw(eq, z) - tw(res, z) / 2, y, res, z)

    def _caps(s, L, x0, y, eq, caps, z, cz=14.5):
        """Captions, one under every number of eq that starts at x0; neighbours that are close go down by one line."""
        pos = [(m.start(), m.end()) for m in re.finditer(r'-?\d[\d,.]*', eq.replace('(-', '( '))]
        last = [-1e9, -1e9]
        for (a, b), c in zip(pos, caps):
            if not c: continue
            mid = x0 + tw(eq[:a] + eq[a:b], z) - tw(eq[a:b], z) / 2
            half = len(c) * cz * .27
            r = 0 if mid - half > last[0] + 3 else 1
            last[r] = mid + half
            L.append(['t', round(mid, 1), round(y + r * (cz + 2.5), 1), c, cz, 700, GREY, 'c'])

    def eqn(s, x, y, eq, caps, z=20, c=NAVY, ring=True):
        """An equation that stays: written left to right from x, captions under the numbers, a ring on the result."""
        if ring: eq = eq.replace('= ', '=  ')   # room for the ring
        s._h(['w', x, y, eq, z, c, 'l'])
        s._caps(s.steps[-1]['h'], x, y + 23, eq, caps, z)
        s._ans(y)
        if ring:
            r = eq.rsplit('= ', 1)[1].strip()
            s.ring(x + tw(eq, z) - tw(r, z) / 2, y, r, z)
        return s

    def _ans(s, y):
        """The answer to an item of the WANT list: its question mark leaves."""
        for k, v in getattr(s, 'want', {}).items():
            if 26 <= y - v <= 44: s.steps[-1]['un'] = k

    def gag(s, x, y, sc, c, paths, lines, tx, ty, z=17):
        """A small cartoon after an effort: drawn last, gone with the next click."""
        d = s.steps[-1].setdefault('d', [])
        d.append(['d', x, y, sc, c, paths])
        for i, l in enumerate(lines): d.append(['t', tx, ty + i * z * 1.3, l, z, 800, NAVY, 'c'])
        return s

    def card(s, k, title, html):
        ic = dict(dfn='📖', say='🙋', rem='🔔', mix='⚠️', tip='💡', sum='📌', **{'not': '🚫'})[k]
        s.side.append(dict(k=k, at=len(s.steps), t=f'{ic} {title}', b=html if html.startswith('<') else f'<p>{TX(html)}</p>'))
        return s


# ---------------------------------------------------------------- the terms of "I forgot a term": name, meaning, example, not to be confused with
TM9 = {
    'rate': ('rate', 'הריבית לתקופה אחת. תקופה היא הזמן בין תשלום לתשלום.', 'תשלומים שנתיים בריבית 5% לשנה: rate של 5%.', 'תשלומים חודשיים? לא כותבים ריבית שנתית, אלא ממירים אותה לריבית חודשית.', ['rate']),
    'nper': ('nper', 'מספר התקופות בשלב.', 'שלב מזמן 5 עד זמן 9: nper של 4.', 'לא סופרים תשלומים של שלב אחר.', ['nper']),
    'pmt': ('pmt', 'הסכום הקבוע שחוזר בכל תקופה של השלב.', 'שכירות של 6,000 בכל חודש: pmt של 6,000.', 'סכום שמופיע פעם אחת אינו pmt.', ['pmt']),
    'pv': ('pv', 'הסכום בתחילת השלב. ב-PV הוא התוצאה, תקופה אחת לפני התשלום הראשון.', 'הראשון בזמן 6: ה-pv בזמן 5.', 'pv אינו תמיד היום. הוא תחילת השלב.', ['pv']),
    'fv': ('fv', 'סכום יחיד שעומד בסוף השלב.', 'בסוף שלב 2 מחכה השווי של שלב 1.', 'לא כותבים כאן את סכום כל התשלומים.', ['fv']),
    'stop': ('נקודת עצירה', 'גבול בין שני שלבים: הריבית משתנה, סדרה נעצרת, או תקופה אחת לפני סדרה או סכום חדשים.', 'השכירות עולה אחרי חודש 24: עוצרים בחודש 24.', 'תשלום אחרון שונה אינו נקודת עצירה.', ['נקודת עצירה', 'עוצרים', 'עצירה']),
    'stage': ('שלב', 'קטע של הציר שבו לא משתנה כלום. בגיליון: עמודה אחת.', 'חודשים 25 עד 60, אותה שכירות ואותה ריבית: שלב אחד.', 'שלב 1 הוא הקטע האחרון על הציר, ולא הראשון.', ['שלב']),
    'eff': ('ריבית חודשית', 'הריבית לחודש אחד, שנותנת אחרי 12 חודשים בדיוק את הריבית השנתית האפקטיבית.', '5% לשנה הם 0.4074% לחודש.', 'לא מחלקים ב-12.', ['ריבית חודשית', 'חודשית']),
    'abs': ('ערך מוחלט', 'המספר בלי הסימן.', 'הערך המוחלט של -500 הוא 500.', 'משווים רק אחרי שמורידים את הסימן.', ['ערך מוחלט', 'הסימן']),
    'acc': ('צבירה', 'הסכום שנצבר בקופה: ההפקדות, ועוד התשואה עליהן.', '3 הפקדות של 10,000 ב-5%: צבירה של 31,525.', 'הצבירה גדולה מסך ההפקדות.', ['צבירה', 'הצבירה']),
    'eve': ('יום הפרישה', 'היום של ההפקדה האחרונה. הקצבה הראשונה מגיעה תקופה אחת אחריו.', 'ההפקדה האחרונה בגיל 60. הקצבה הראשונה חודש אחר כך.', 'כאן נפגשים שני הצדדים: FV מצד אחד, PV מהצד האחר.', ['יום הפרישה', 'גיל 60', 'גיל 67']),
    'bal': ('יתרת ההלוואה', 'מה שעוד חייבים לבנק ביום מסוים: הערך הנוכחי של ההחזרים שנותרו.', 'נותרו 24 החזרים: היתרה היא ה-PV של 24 ההחזרים.', 'היתרה אינה סך ההחזרים שנותרו. הוא כולל גם ריבית עתידית.', ['יתרה', 'היתרה', 'החוב']),
    'pay': ('החזר', 'הסכום הקבוע שמשלמים לבנק בכל תקופה. הוא כולל ריבית וקרן.', 'הלוואה של 10,000 ל-3 שנים ב-10%: החזר של 4,021.15.', 'ההחזר אינו רק ריבית, ואינו רק קרן.', ['החזר', 'ההחזר', 'החזרים']),
    'int': ('ריבית, בתוך ההחזר', 'המחיר על החוב שנותר: היתרה בתחילת השנה, כפול הריבית.', 'חייבים 10,000 ב-10%: ריבית של 1,000.', 'הריבית אינה מקטינה את החוב.', ['ריבית', 'הריבית']),
    'prin': ('קרן, בתוך ההחזר', 'החלק מההחזר שמקטין את החוב: ההחזר, פחות הריבית.', 'החזר 4,021.15 וריבית 1,000: קרן של 3,021.15.', 'הקרן אינה כל ההחזר.', ['קרן', 'הקרן']),
    'refi': ('מיחזור הלוואה', 'לוקחים הלוואה חדשה, ופורעים בה את היתרה של הישנה.', 'יתרה של 227,344 עוברת לבנק אחר, בריבית נמוכה יותר.', 'משווים החזרים רק באותו מספר חודשים.', ['מיחזור', 'למחזר']),
}


# the thread in the head of every board
BQ9 = {}


def _hits(t, keys):
    used, out = [], {}
    for w_, k_ in sorted(((w_, k_) for k_ in keys for w_ in TM9[k_][4]), key=lambda x: -len(x[0])):
        for m in re.finditer(r'(?<![א-תA-Za-z])[והבלכמש]?-?(' + re.escape(w_) + ')(?![א-תA-Za-z])', t):
            a_, z_ = m.span(1)
            if any(a_ < y_ and z_ > x_ for x_, y_ in used): continue
            used.append((a_, z_)); out.setdefault(k_, (a_, z_))
    return out


def boxes(L):
    for x in L:
        if x[0] == 'w': w_, z_, x_, y_, a_, s_ = tw(x[3], x[4]), x[4], x[1], x[2], x[6], x[3]
        elif x[0] in 'pt': w_, z_, x_, y_, a_, s_ = len(x[3]) * x[4] * .5, x[4], x[1], x[2], x[7], x[3]
        else: continue
        l_ = x_ - w_ if a_ == 'r' else x_ - w_ / 2 if a_ == 'c' else x_
        yield (l_, y_ - z_ * .95, l_ + w_, y_ + z_ * .12, s_, x[0])


def BOARDS():
    """Checks, terms, and the export to the deck."""
    out, bad = {}, []
    for b in PBS:
        ids = {'Q': 0, **{r[0]: i + 1 for i, r in enumerate(b.rows)}}
        keys = b.terms
        mk = lambda t: TX(t)
        prev, acc, keep = [], [], []
        known = set(re.findall(r'\d[\d,.]*\d|\d', ' '.join([str(r_[1]) + ' ' + r_[0] for r_ in b.rows] + list(b.story) + [q_[1] for q_ in b.q])))
        ends = {st['grp']: i + 1 for i, st in enumerate(b.steps) if st.get('grp')}
        for i, st in enumerate(b.steps):
            chk((b.key, i + 1), re.sub(r'[$]', '', st['t']))
            pl = re.sub('<[^>]+>|[$]', '', st['t'])
            g = [keys.index(k) for k, _ in sorted(_hits(pl, keys).items(), key=lambda x: x[1][0])]
            st['g'] = g or prev
            if not g and prev: st['gp'] = 1
            prev = st['g']
            for x in st['h'] + st.get('sd', {}).get('h', []) + st.get('d', []) + st.get('ex', []) + st.get('kp', {}).get('h', []):
                if x[0] == 'w':
                    chk((b.key, i + 1), x[3])
                    for c in x[3]: assert c == ' ' or c in FW, (b.key, i + 1, c, x[3])
            for u in st['u']: assert u in ids, (b.key, i + 1, u)
            st['u'] = [ids[u] for u in st['u']]
            if 'fl' in st: st['fl'] = [[q[0] if isinstance(q[0], int) else ids[q[0]]] + q[1:] for q in st['fl']]
            assert len(pl) < 150, (b.key, i + 1, len(pl), pl)
            # a result that this click writes is hidden in the words until the pencil has written its calculation
            wr = {m_ for x in st['h'] + st.get('sd', {}).get('h', []) + st.get('kp', {}).get('h', []) if x[0] == 'w' for m_ in re.findall(r'\d[\d,.]*', x[3])[-1:]}
            if not st.get('q'):
                st['t'] = ''.join(z_ if z_.startswith('<') else re.sub(r'\d[\d,.]*\d|\d', lambda m_: f'<u class="rz">{m_.group()}</u>' if m_.group() in wr - known and len(m_.group()) > 3 else m_.group(), z_) for z_ in re.split(r'(<span class="xlf".*?</span>|<[^>]+>)', st['t']))
            known |= wr | set(re.findall(r'\d[\d,.]*\d|\d', pl))
            st['t'] = TX(st['t'])
            # what is written may not stand on what is already there
            if i and b.steps[i - 1]['tmp']: acc = [a for a in acc if a[6] != i - 1]
            if st.get('pg'): acc, keep = [], []
            if 'kp' in st: st['kp']['tl'] = ends[st['grp']]
            keep = [k_ for k_ in keep if i + 1 <= k_[7]]
            now = [(q, 'kp') for q in boxes(st.get('kp', {}).get('h', []))] + [(q, 'h') for q in boxes(st['h'])] + [(q, 'sd') for q in boxes(st.get('sd', {}).get('h', []))] + [(q, 'd') for q in boxes(st.get('d', []) + st.get('ex', []))]
            for q, kd in now:
                if q[0] < -13 or q[2] > 879 or q[1] < 0 or q[3] > 579: bad.append(f'{b.key}:{i + 1} outside {[round(v) for v in q[:4]]} {q[4]}')
                for a in acc + keep:
                    if min(q[2], a[2]) - max(q[0], a[0]) > 2 and min(q[3], a[3]) - max(q[1], a[1]) > 2: bad.append(f'{b.key}:{i + 1} "{q[4]}" on "{a[4]}" ({a[6] + 1})')
                acc.append(q + (i,))
            keep += [q + (i, st['kp']['tl']) for q, kd in now if kd == 'kp']
            st.pop('grp', None)
            acc = [a for a in acc if a[6] != i or a[:6] in [q[:6] for q, kd in now if kd == 'h']]
        cel = lambda r: f'<div data-d="{ids[r[0]]}"><span>{TX(r[0])}</span><b>{TX(str(r[1]))}</b></div>'
        tab = lambda m: '<div class="bdt">' + ''.join(cel(r) if m else re.sub(' data-d="\\d+"', '', cel(r)) for r in b.rows) + '</div>'
        st_ = ''.join(f'<p>{TX(x)}</p>' for x in b.story)
        qh = lambda m: ''.join(f'<p class="qq"{" data-d=" + chr(34) + "0" + chr(34) if m else ""}>{f"<b>{l}.</b> " if l else ""}{TX(q)}</p>' for l, q in b.q)
        sl = next(x for x in SL if x['id'] == b.sid); num = re.search(r'שאלה (\d+)', sl['h'])
        w = 'home' if b.key in ('three', 'rchg', 'lrc', 'all', 'dw3', 'dw4', 'gr', 'pre') else 'alone' if b.key == 'gap' else 'class'
        now = {'class': 'פותרים יחד. פס חום הוא שאלה אליכם: עוצרים, רושמים תשובה, ורק אז ממשיכים.', 'alone': '5 דקות לבד: מציירים ציר על דף, מסמנים נקודות עצירה, ומנסים ב-Excel. אחר כך פותרים כאן יחד.',
               'home': 'שאלה לבית. קודם מנסים לבד ב-Excel, ואחר כך משווים ללוח, צעד אחר צעד.'}[w]
        car = (lambda w_: f'<div style="width:{w_}px;margin:8px auto 0;line-height:0">{globals()["CAR9"][b.key]()}</div>') if b.key in globals().get('CAR9', {}) else (lambda w_: '')      # a small caricature beside the question
        big = (f'<div class="bgr"><h5>📋 הנתונים</h5>{st_}{tab(0)}{"" if b.key[:2] == "dw" else car(470)}</div><div class="bgl"><h5>❓ מה נדרש</h5>{qh(0)}<div class="nw"><b>מה עושים עכשיו?</b> {TX(now)}'
               + ('<button data-k="skip">לדלג, פותרים בבית ←</button>' if w == 'home' else '') + '</div>' + (car(400) if b.key[:2] == 'dw' else '') + '</div>')
        data = f'<h5>📋 השאלה והנתונים</h5>{st_}{tab(1)}{qh(1)}<p class="an">✔ {TX(b.ans)}</p>' + (XT(*BX9[b.key]) if b.key in BX9 else '') + ('' if b.key[:2] == 'dw' else car(290))      # in the four questions of the actuarial balance the data panel is full
        out[b.key] = dict(h=b.h, q=(f'שאלה {num.group(1)} · ' if num else '') + {'class': 'בכיתה', 'alone': 'בכיתה, קודם לבד', 'home': 'לבית'}[w], v=[880, 580], base=[], steps=b.steps, side=b.side, big=big, data=data, t0='', stg=STG9.get(b.key, b.stg),
                          g=[dict(n=TM9[k][0], w='', d=TX(TM9[k][1]), e=TX(TM9[k][2]), m=TX(TM9[k][3])) for k in keys])
        sl['bk'], sl['pre'] = b.key, f'<button class="bdb" data-bd="{b.key}" data-pen="1">✏️ חזרה ללוח העיפרון</button>'
    print('boards', len(out), 'clicks', {b.key: len(b.steps) for b in PBS}, 'overlaps', len(bad))
    for x in bad: print('  ', x)
    t = _pj.dumps(out, ensure_ascii=False)
    for c in '—־–…': assert c not in t, (c, t[t.index(c) - 60:t.index(c) + 20])
    return '<script>window.BD=' + t.replace('</', '<\\/') + ';</script>\n<script>\n' + _bj + '</script>\n'
