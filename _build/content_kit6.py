# Lesson 6 on (Shay, 2026-12-08). The class of 8.12 found the questions with several sums hard: why go back from the end, and why add
# the earlier sums on the way. This kit builds every stage question from its story (the sums and the rates), so each one carries the same
# scaffolding: a map of the stages that opens click by click, a popup on how to read the question, a note on every cell, a reason in every
# step, and traps for the usual mistakes. Column headers follow Shay's board: ״שנים 9-15״ is the stage of years 9 to 15 (nper 7);
# row labels follow the labels typed in class (ריבית תקופתית, מס׳ תקופות הריבית, סכום תקופתי קבוע).
import lib as _lib

STGROWS = [('ריבית תקופתית', 'rate'), ('מס׳ תקופות הריבית', 'nper'), ('סכום תקופתי קבוע', 'pmt'), ('שווי בתחילת השלב', 'pv'), ('הסכום בסוף השלב', 'fv')]
AUTOKEY = {}      # sid -> (cell, expected): the answers of the generated questions, checked again in build_xlsx


def _pct(r):
    return f'{round(r * 100, 6):g}%'


def _yrs(s, e):
    return f'שנה {e}' if e - s == 1 else f'שנים {s + 1}-{e}'


def _yrp(s, e):
    """The same years in prose: in Hebrew text every number is isolated on its own, so ״4-7״ would show as ״7-4״."""
    return f'שנה {e}' if e - s == 1 else f'שנים {s + 1} עד {e}'


def _m(v):
    """A money amount as written in the notes: thousands separators, cents only when there are cents."""
    v = round(v, 2)
    return f'{v:,.2f}' if abs(v - round(v)) > 1e-9 else f'{v:,.0f}'


def _c(v):
    """A computed value (a stage result): always with cents, as the sheet shows it."""
    return f'{round(v, 2):,.2f}'


def _yn(k):
    return 'שנה אחת' if k == 1 else f'{k} שנים'


def STAGES(flows, rates):
    """The stages of a present value, from the end to today. flows: {year: amount received at the end of that year}.
    rates: one rate, or [(first year, last year, rate), ...]. A stage ends and a new one starts at every sum and at every change of rate."""
    T = max(flows)
    rates = rates if isinstance(rates, list) else [(1, T, rates)]
    rate_of = lambda y: next(r for a, b, r in rates if a <= y <= b)
    chg = {a - 1 for a, b, r in rates if a > 1}
    P = sorted({0, T} | set(flows) | chg, reverse=True)
    out = []
    sep = '\n' if len(P) > 4 else ' '   # four stages: ״שלב 1:״ over ״שנים 13-15״, as in Shay's workbook; fewer: one line, as on his slide
    for k in range(1, len(P)):
        e, s = P[k - 1], P[k]
        r = rate_of(e)
        assert all(rate_of(y) == r for y in range(s + 1, e + 1)), (e, s)
        carried = -out[-1]['pv'] if out else None
        add = flows.get(e, 0) if out else 0
        fv = flows[T] if not out else carried + add
        pv = _fin.PV(r, e - s, 0, fv)
        why = 'today' if s == 0 else 'both' if s in flows and s in chg else 'flow' if s in flows else 'rate'
        out.append(dict(k=k, e=e, s=s, rate=r, nper=e - s, add=add, carried=carried, fv=fv, pv=pv, why=why,
                        L=chr(66 + k), P=chr(65 + k), hdr=f'שלב {k}:{sep}' + _yrs(s, e), pct=_pct(r)))
    return out


def pvs6(st):
    """The stage sheet: one column per stage, from the end (column C) to today."""
    d, s, f = {'A1': 'תיאור', 'B1': 'סימון'}, {}, {}
    for i, (he, en) in enumerate(STGROWS):
        d[f'A{2 + i}'] = he; d[f'B{2 + i}'] = en
    for x in st:
        L, P = x['L'], x['P']
        d[f'{L}1'] = x['hdr']; d[f'{L}2'] = x['rate']; d[f'{L}3'] = x['nper']; d[f'{L}4'] = 0
        s[f'{L}5'] = f'=PV({L}2,{L}3,{L}4,{L}6)'
        if x['k'] == 1:
            d[f'{L}6'] = x['fv']
        else:
            s[f'{L}6'] = f'=-{P}5' + (f"+{x['add']}" if x['add'] else '')
        f[f'{L}2'] = _pctf(x['rate']); f[f'{L}4'] = 'num0'; f[f'{L}5'] = 'num2'; f[f'{L}6'] = 'num2'
    return d, s, f


_WHY = {'today': 'זמן 0 הוא היום: כאן הדרך נגמרת.', 'flow': 'בזמן {s} מתקבל סכום נוסף, ולכן שם מתחיל שלב חדש.',
        'rate': 'בזמן {s} משתנה הריבית, ולכן שם מתחיל שלב חדש.', 'both': 'בזמן {s} מתקבל סכום, וגם משתנה הריבית: שם מתחיל שלב חדש.'}


def _rawp(r):
    return f'{round(r * 100, 10):.12g}%'


def stage_parts(st, flows, rates):
    """Cell notes, steps (each with its reason), traps and hints for a stage sheet."""
    multi = isinstance(rates, list) and len(rates) > 1
    T, last = st[0]['e'], st[-1]
    steps, inotes, traps = [], {}, {}
    allr = sorted({x['rate'] for x in st})
    for x in st:
        L, P, k = x['L'], x['P'], x['k']; h = f'שלב {k}, עמודה {L}, ' + _yrp(x['s'], x['e'])
        inotes[f'{L}2'] = (f'<b>ריבית תקופתית, {h}:</b> כותבים {XL(x["pct"])}. '
                           + (f'בשנים {x["s"] + 1} עד {x["e"]} הריבית היא {x["pct"]}.' if multi and x['nper'] > 1 else f'בשנה {x["e"]} הריבית היא {x["pct"]}.' if multi else 'ריבית אחת לכל הדרך: אותה ריבית בכל עמודה.'))
        if multi:
            traps[f'{L}2'] = [(_rawp(r), f'{_pct(r)} היא הריבית של שנים אחרות. בעמודה הזו, {h}, הריבית היא {x["pct"]}.') for r in allr if r != x['rate']]
        inotes[f'{L}3'] = (f'<b>מס׳ תקופות הריבית, {h}:</b> כותבים {XL(str(x["nper"]))}. מזמן {x["e"]} אחורה לזמן {x["s"]}: {_yn(x["nper"])}. '
                           + _WHY[x['why']].format(s=x['s']))
        if x['s'] > 0:
            traps[f'{L}3'] = [(str(x['e']), f'{x["e"]} הוא המרחק של זמן {x["e"]} מהיום. השלב הזה נעצר בזמן {x["s"]}, ולכן {x["e"]} פחות {x["s"]}: {x["nper"]}.')]
        inotes[f'{L}4'] = f'<b>סכום תקופתי קבוע, {h}:</b> כותבים {XL("0")}. אין סכום שחוזר בכל שנה: כל סכום מתקבל פעם אחת, בנקודת הזמן שלו.'
        if k == 1:
            inotes[f'{L}6'] = (f'<b>הסכום בסוף השלב, {h}:</b> כותבים {XL(str(x["fv"]))}. ' + (
                f'זה רק התקבול של זמן {T}, תזרים אחד בנקודת הזמן שבה הפרויקט מסתיים. הוא אינו כולל את הסכומים הקודמים: כל אחד מהם ייכנס בשלב שלו.'
                if len(flows) > 1 else f'הסכום שמתקבל בזמן {T}. מקבלים אותו, ולכן בפלוס.'))
            traps[f'{L}6'] = [(f'-{x["fv"]}', f'את הסכום הזה מקבלים, ולכן הוא בפלוס: {x["fv"]}.')]
            if len(flows) > 1:
                traps[f'{L}6'].append((str(sum(flows.values())), f'זה סכום כל התקבולים. בעמודה הראשונה כותבים רק את התקבול של זמן {T}: {_m(x["fv"])}. כל סכום נכנס בשלב שלו.'))
        else:
            f6 = f'=-{P}5' + (f"+{x['add']}" if x['add'] else '')
            if x['add']:
                note = (f'<b>זמן {x["e"]}: שני סכומים באותה נקודה.</b> {_c(x["carried"])} הגיעו מהשלב הקודם (התא {P}5, בסימן הפוך), '
                        f'ועוד {_m(x["add"])} שמתקבלים בזמן {x["e"]}. יחד: {_c(x["fv"])}. מותר לחבר: שניהם שקלים של זמן {x["e"]}.')
                traps[f'{L}6'] = [(f'=-{P}5', f'בזמן {x["e"]} מתקבלים גם {_m(x["add"])}. מוסיפים אותם: =-{P}5+{x["add"]}.'),
                                  (f'={P}5+{x["add"]}', f'התא {P}5 שלילי, כי הוא מחיר. כאן הוא סכום שמתקבל: קודם הופכים סימן, ואז מוסיפים. =-{P}5+{x["add"]}.'),
                                  (f'=-{P}5-{x["add"]}', f'את {_m(x["add"])} מקבלים: מוסיפים, לא מחסרים. =-{P}5+{x["add"]}.')]
            else:
                note = (f'<b>זמן {x["e"]}:</b> כאן לא מתקבל סכום, רק הריבית משתנה. הסכום בסוף השלב הוא מה שהגיע מהשלב הקודם, בסימן הפוך: {_c(x["fv"])}.')
                traps[f'{L}6'] = [(f'={P}5', f'התא {P}5 שלילי, כי הוא מחיר. כאן הוא סכום שמתקבל בזמן {x["e"]}: =-{P}5.')]
            steps.append(dict(cells={f'{L}6': f6}, note=note))
        what = f'התקבול של זמן {x["e"]}' if k == 1 else f'כל מה שמתקבל אחרי זמן {x["s"]}'
        tail = ('זה השווי היום, הסכום המרבי שכדאי לשלם. הוא שלילי, כי זה מחיר: כסף שיוצא.' if x is last
                else f'זה השווי בזמן {x["s"]} של {what}. הוא עובר לעמודה הבאה.')
        steps.append(dict(cells={f'{L}5': f'=PV({L}2,{L}3,{L}4,{L}6)'}, note=f'<b>{h}:</b> =PV({L}2,{L}3,{L}4,{L}6) נותן −{_c(-x["pv"])}. ' + tail))
    hints = ['השלבים, מהסוף להיום: ' + '; '.join(f'שלב {x["k"]}, {_yrp(x["s"], x["e"])}, {_yn(x["nper"])} ב-{x["pct"]}' for x in st) + '.',
             'בכל עמודה: =PV(C2,C3,C4,C6). הסכום בסוף של כל עמודה אחרי הראשונה: התא pv של העמודה הקודמת, בסימן הפוך'
             + (', ועוד הסכום שמתקבל באותו זמן.' if any(x['add'] for x in st) else '.')]
    return steps, inotes, traps, hints


def READ(flows, rates, extra=''):
    """How to read the question: what each phrase says, and where it goes in the sheet."""
    T = max(flows); fl = sorted(flows)
    multi = isinstance(rates, list) and len(rates) > 1
    s = []
    if len(fl) == 1:
        s.append(f'<b>הסכום:</b> {_m(flows[T])} בזמן {T}, פעם אחת. הוא נכנס לסכום בסוף השלב של העמודה הראשונה.')
    else:
        s.append('<b>הסכומים:</b> ' + ', '.join(f'{_m(flows[t])} בזמן {t}' for t in fl) + '. כל אחד הוא תקבול נפרד, כמו שיק דחוי עם תאריך משלו. '
                 f'התקבול של זמן {T} אינו כולל את הקודמים.')
    if multi:
        s.append('<b>הריבית:</b> ' + ', '.join((f'{_pct(r)} בשנים {a} עד {b}' if b > a else f'{_pct(r)} בשנה {a}') for a, b, r in rates)
                 + '. בכל נקודת שינוי מתחיל שלב.')
    else:
        r = rates[0][2] if isinstance(rates, list) else rates
        s.append(f'<b>הריבית:</b> {_pct(r)} לכל הדרך. השלבים נקבעים רק לפי הסכומים.')
    s.append('<b>הנדרש:</b> שווי היום, PV בזמן 0. עובדים מהסוף להתחלה. <b>על הציר:</b> מתחת לכל חץ סגול, השלב, nper ו-rate שלו. '
             'בלחיצה האחרונה, מתחת לכל נקודת עצירה: השווי שמגיע אליה מהשלב שאחריה.')
    return ' '.join(s) + (f' <b>מה חדש כאן:</b> {extra}' if extra else '')


def PLAN(st, flows, W=340, fs=17, n0=1, vals=True):
    """The map of a question, as Shay drew it in class (slide 14, 8.12): the sums above the axis; under it one arrow per stage, back in
    time, with ״שלב k״, its nper and its rate, each on its own click; a last click shows, under every stop on the way, the value that
    arrives there from the later sums (the pv of the stage that ends there, with its sign reversed)."""
    P = [0] + [x['e'] for x in reversed(st)]
    left, right = 26, W - 30
    X = {t: left + i * (right - left) / (len(P) - 1) for i, t in enumerate(P)}
    lf = fs - 1
    ya, y0 = fs + 1, fs + 25
    T = _lib._txt
    p = [f'<line x1="6" y1="{y0}" x2="{W - 10}" y2="{y0}" stroke="#1b2d55" stroke-width="2.4"/><polygon points="{W - 2},{y0} {W - 14},{y0 - 6} {W - 14},{y0 + 6}" fill="#1b2d55"/>']
    for t in P:
        p.append(f'<line x1="{X[t]:.1f}" y1="{y0 - 5}" x2="{X[t]:.1f}" y2="{y0 + 5}" stroke="#1b2d55" stroke-width="2"/>' + T(X[t], y0 + fs + 2, str(t), fs, W, weight=600))
    for t, a in list(flows.items()) + [(0, None)]:
        p.append(f'<line x1="{X[t]:.1f}" y1="{y0}" x2="{X[t]:.1f}" y2="{ya + 9}" stroke="#ff6a4d" stroke-width="2.6"/><polygon points="{X[t]:.1f},{ya + 2} {X[t] - 5:.1f},{ya + 11} {X[t] + 5:.1f},{ya + 11}" fill="#ff6a4d"/>')
        p.append(T(X[t], ya - 2, '?' if a is None else f'{a:,}', fs - 1, W, fill='#b8391f', weight=800))
    yb = y0 + fs + 14
    for x in st:
        xa, xb = X[x['e']], X[x['s']]; xm = (xa + xb) / 2
        lab = f'שלב {x["k"]}'; lw = len(lab) * lf * .56 + 8
        g = (f'<path d="M{xa - 2:.1f} {yb - 8} V{yb} H{xb + 9:.1f}" fill="none" stroke="#6d4df2" stroke-width="2.4"/>'
             f'<polygon points="{xb + 1:.1f},{yb} {xb + 11:.1f},{yb - 5} {xb + 11:.1f},{yb + 5}" fill="#6d4df2"/>'
             f'<rect x="{xm - lw / 2:.1f}" y="{yb - 10}" width="{lw:.1f}" height="20" rx="4" fill="#efeaff" stroke="#6d4df2" stroke-width="1.2"/>'
             + T(xm, yb + 5.5, lab, lf, W, fill='#4b32b8', weight=800)
             + T(xm, yb + lf + 13, f'nper={x["nper"]}', lf, W, fill='#4b32b8', weight=600)
             + T(xm, yb + 2 * lf + 16, f'rate={x["pct"]}', lf, W, fill='#4b32b8', weight=600))
        p.append(f'<g class="st" data-n="{(n0 + x["k"] - 1) * 10}">{g}</g>')
    H = yb + 2 * lf + 22
    mids = sorted((X[x['s']], _c(-x['pv'])) for x in st if x['s'] > 0)
    if vals and mids:
        w = lambda t: len(t) * lf * .56
        stag = any(q[0] - o[0] < (w(o[1]) + w(q[1])) / 2 + 6 for o, q in zip(mids, mids[1:]))
        yv = H + lf - 2
        g = ''
        for i, (xx, t) in enumerate(mids):
            yy = yv + (lf + 3 if stag and i % 2 else 0)
            g += (f'<line x1="{xx:.1f}" y1="{yb + 11}" x2="{xx:.1f}" y2="{yy - lf + 2}" stroke="#6d4df2" stroke-width="1.6" stroke-dasharray="4 3"/>'
                  + T(xx, yy, t, lf, W, fill='#4b32b8', weight=800))
        p.append(f'<g class="st" data-n="{(n0 + len(st)) * 10}">{g}</g>')
        H = yv + (lf + 3 if stag else 0) + 6
    return f'<svg class="tl" dir="ltr" viewBox="0 0 {W} {H}" role="img" aria-label="ציר הזמן והשלבים">' + ''.join(p) + '</svg>'


def PLANC(st, flows, read):
    """The map in a card, with a popup on how to read the question."""
    return (f'<div class="card tlw plan"><div class="plh"><b>{TX("ציר הזמן והשלבים")}</b>{MORE("איך קוראים את השאלה?", read, "up")}</div>'
            + PLAN(st, flows) + '</div>')


def RELAY(st, flows, n0=1):
    """The method as a walk back in time, for the principle slides: a station at every point, from the last sum to today.
    Click by click: the stage arrow, the value that arrives at the next station, and there, with the sum of that station, the total.
    Returns the html and the last click used."""
    P = [0] + [x['e'] for x in reversed(st)]
    by_s = {x['s']: x for x in st}
    by_e = {x['e']: x for x in st}
    n, rev = n0, {}
    for x in st:
        rev[('leg', x['k'])] = n; n += 1
        rev[('arr', x['s'])] = n; n += 1
        nxt = by_e.get(x['s'])
        if nxt and nxt['add']:
            rev[('tot', x['s'])] = n; n += 1

    def station(t):
        h = f'<div class="sh">{TX("היום, זמן 0" if t == 0 else f"זמן {t}")}</div>'
        if t in flows:
            h += f'<div class="chk">{TX("מתקבל: ")}<b>{TX(_m(flows[t]))}</b></div>'
        elif t == 0:
            h += '<div class="q0">?</div>'
        else:
            h += f'<div class="nochk">{TX("לא מתקבל סכום. כאן משתנה הריבית.")}</div>'
        if t in by_s:
            x = by_s[t]
            if t == 0:
                h += ST(rev[('arr', t)], f'{TX("השווי היום:")}<b>{TX(_c(-x["pv"]))}</b>', cls='fin')
            else:
                h += ST(rev[('arr', t)], f'{TX(f"הגיע מזמן {x['e']}:")}<b>{TX(_c(-x["pv"]))}</b>', cls='arr')
        if ('tot', t) in rev:
            h += ST(rev[('tot', t)], f'{TX(f"יחד, בשקלים של זמן {t}:")}<b>{TX(_c(by_e[t]["fv"]))}</b>', cls='tot')
        return f'<div class="stn">{h}</div>'

    def leg(t):
        x = by_s[t]
        fv = f'{round(x["fv"], 2):.2f}' if x['k'] > 1 else str(x['fv'])
        arw = ('<svg class="arw" viewBox="0 0 100 14" preserveAspectRatio="none"><line x1="12" y1="7" x2="100" y2="7" stroke="#6d4df2" stroke-width="3" stroke-dasharray="7 5"/>'
               '<polygon points="0,7 14,1 14,13" fill="#6d4df2"/></svg>')
        lab = f'{_yn(x["nper"])} · {x["pct"]}'
        return ST(rev[('leg', x['k'])], arw + f'<b>{TX(lab)}</b>' + XL(f'=PV({x["pct"]},{x["nper"]},0,<wbr>{fv})'), cls='leg')

    html = f'<div class="relay s{len(P)}">' + ''.join(station(t) + (leg(t) if i + 1 < len(P) else '') for i, t in enumerate(P)) + '</div>'
    return html, n - 1


def _wid(st):
    return {1: [200, 46, 200], 2: [160, 44, 170, 170], 3: [150, 40, 150, 150, 150], 4: [130, 40, 117, 117, 117, 117]}[len(st)]


def _rate_of(rates, y):
    return next(r for a, b, r in rates if a <= y <= b)


def RATEPROSE(rates, T):
    """The same table as prose, year by year, for the workbook and for the slide before the table replaces it."""
    return ', '.join(f'שנה {y}: {_pct(_rate_of(rates, y))}' for y in range(1, T + 1)) + '.'


def RATETAB(rates, T):
    """The rate of every year in a table, as in Shay's workbook. Two blocks, so the type stays large in the question column."""
    cut = (T + 1) // 2

    def block(a, b):
        pad = ''.join('<td class="x"></td>' for _ in range(cut - (b - a + 1)))
        return ('<table class="yrt"><tr><th>' + TX('שנה') + '</th>' + ''.join(f'<td>{TX(str(y))}</td>' for y in range(a, b + 1)) + pad + '</tr>'
                + '<tr><th>' + TX('ריבית') + '</th>' + ''.join(f'<td>{TX(_pct(_rate_of(rates, y)))}</td>' for y in range(a, b + 1)) + pad + '</tr></table>')
    return '<div class="yrtw">' + block(1, cut) + block(cut + 1, T) + '</div>'


def RQ(sid, tag, title, stem, flows, rates, task, kicktag, extra='', notes=None, xtitle=None, read=None):
    """A stage question built from its story: the sheet, the map, the notes, the steps and the traps."""
    st = STAGES(flows, rates)
    d, s, f = pvs6(st)
    steps, inotes, traps, hints = stage_parts(st, flows, rates)
    AUTOKEY[sid] = (f'{st[-1]["L"]}5', st[-1]['pv'])
    T = max(flows); tab = '@RT' in stem
    stem = [RATEPROSE(rates, T) if x == '@RT' else x for x in stem]
    QX(sid, tag, title, stem, task, d, s, _wid(st), [1], fmt=f, kicktag=kicktag, qmc=PLANC(st, flows, read or READ(flows, rates, extra)), hints=hints,
       remind='=PV(C2,C3,C4,C6)', partial=[], traps=traps, inotes=inotes, steps=steps, note=notes,
       done=f'{_c(-st[-1]["pv"])} ש״ח.', xtitle=xtitle or title)
    if tab:
        old = f'<p>{link_terms(TX(RATEPROSE(rates, T)))}</p>'
        assert SL[-1]['body'].count(old) == 1, sid
        SL[-1]['body'] = SL[-1]['body'].replace(old, RATETAB(rates, T))
    return st


def RMC(sid, h, item, task, flows, rates, xtitle):
    """A multiple choice check, solved after the answer in a stage sheet."""
    st = STAGES(flows, rates)
    d, s, f = pvs6(st)
    steps, inotes, traps, hints = stage_parts(st, flows, rates)
    AUTOKEY[sid] = (f'{st[-1]["L"]}5', st[-1]['pv'])
    MCX(sid, 'בדיקת הבנה', h, item, task, d, s, _wid(st), [1], fmt=f, hints=hints, remind='=PV(C2,C3,C4,C6)', partial=[],
        traps=traps, inotes=inotes, steps=steps, done=f'{_c(-st[-1]["pv"])} ש״ח.', xtitle=xtitle)
    return st


def RTAB(head, rows, n0=1, now=None):
    """A reading table, one row per click. now: the index of the row that is today's style (highlighted)."""
    h = ''.join(f'<th>{TX(x)}</th>' for x in head)
    b = ''.join(f'<tr class="st{" now" if i == now else ""}" data-n="{(n0 + i) * 10}">' + ''.join(f'<td>{TX(c)}</td>' for c in r) + '</tr>' for i, r in enumerate(rows))
    if MODE == 'pdf':
        b = re.sub(r' class="st[^"]*" data-n="\d+"', '', b)
    return f'<table class="tbl2 rdt"><tr>{h}</tr>{b}</table>', n0 + len(rows) - 1
