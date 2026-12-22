# Lesson 8 on (Shay, 21.12.2026): the time axis beside a question, redrawn. Three rules he set: every sum stands on its point in time; the
# rate sits in the arc between two points; and PV lands ONE PERIOD BEFORE THE FIRST RECEIPT, so the arrow of a series leaves its first receipt
# and jumps one period back. Only a single sum (the fv that waits at the end of a stage) travels nper periods. Replaces SPLAN of kit7 here only.
_C8 = [('#5b3be0', '#ece7ff'), ('#0f7a6e', '#dcf3ef'), ('#c4421f', '#fde5de')]
_SQ7 = SQ


def SQ(sid, tag, title, stem, task, kicktag, st, plan, **kw):
    rr, seen = [], {}
    for k, x in enumerate(st):
        r = x['rate']
        if isinstance(r, str):
            m = re.match(r'=\(1\+(\d+(?:\.\d+)?)%\)', r)
            r = f'{m.group(1)}% לשנה' if m else seen[r[1]]
        else:
            r = f'{r * 100:g}%'
        seen[chr(67 + k)] = r
        if len(st) > 2 and ': ' in x['h']:      # the header breaks after 'stage k:', never inside the years
            i, j = x['h'].split(': ', 1); x['h'] = i + ': ' + (j.replace(' ', '\u00a0') if len(j) < 13 else j.replace(' עד ', '\u00a0עד\u00a0'))
        rr.append(r)
    for k, x in enumerate(st):
        sp = next((q for q in plan['stages'] if q['k'] == k + 1), None)
        if not x.get('why') and sp and sp['a'] - sp['b'] == 1: x['why'] = f'מזמן {sp["b"]} לזמן {sp["a"]}: תקופה אחת.'
    return _SQ7(sid, tag, title, stem, task, kicktag, st, dict(plan, rr=rr), **kw)


def _elbow8(x1, y1, x2, y2, col):
    """From the first receipt (x1) one period back, and down onto the landing mark (x2, y2)."""
    ym = y1 + 7
    return (f'<path d="M{x1:.1f} {y1} V{ym} H{x2:.1f} V{y2 - 7}" fill="none" stroke="{col}" stroke-width="2.8" stroke-linejoin="round"/>'
            f'<polygon points="{x2:.1f},{y2} {x2 - 6:.1f},{y2 - 9} {x2 + 6:.1f},{y2 - 9}" fill="{col}"/>')


def _lump8(x1, x2, y, col):
    """A single sum, from the end of the stage straight back to its landing point."""
    return (f'<path d="M{x1:.1f} {y} H{x2 + 9:.1f}" fill="none" stroke="{col}" stroke-width="2.4" stroke-dasharray="6 4"/>'
            f'<polygon points="{x2:.1f},{y} {x2 + 11:.1f},{y - 6} {x2 + 11:.1f},{y + 6}" fill="{col}"/>')


def EXPL(ex):
    return '<ul class="lx">' + ''.join(f'<li><b>{TX(a)}{"" if a.endswith("?") else "."}</b> {TX(b)}</li>' for a, b in ex) + '</ul>' if ex else ''


def SPLAN(ticks, blocks, stages, split=None, rates=None, links=(), read='', n0=1, W=440, fs=16, gaps=None, title='ציר הזמן, שלב אחר שלב', rr=()):
    """The arguments of SPLAN in kit7, and rr: the rate of each stage ('5%' per period, or '6% לשנה' when the axis is not in years)."""
    T, lf = _lib._txt, fs - 1
    line = lambda x, key: next(q.split('=', 1)[1] for q in x['lines'] if q.startswith(key + '='))
    segs = [dict(k=x['k'], e=x['a'], s=x['b'], n=x['a'] - x['b'], p=line(x, 'pmt'), nper=line(x, 'nper'), fv=x['lines'][-1].split('fv=', 1)[1],
                 r=rr[i] if i < len(rr) else '') for i, x in enumerate(stages)]
    N, yearly = segs[0]['e'], not any('לשנה' in q['r'] for q in segs)
    # the points: every period when there are at most 9, otherwise the ends of each segment and its first receipt
    pw = lambda t: len(t.replace(',', '')) * 14 * .57 + t.count(',') * 4 + 5
    if N <= 9 and max(pw(g['p']) for g in segs) <= (W - 52) / N - 1:
        pts = list(range(N + 1))
    else:
        pts = [0]
        for g in reversed(segs):
            if g['p'] != '0': pts += [g['s'] + 1]
            if g['n'] > (2 if g['p'] != '0' else 1): pts += [f'gap{g["k"]}']
            pts += [g['e']] if g['e'] not in pts else []
    left, right = 22, W - (32 if split else 30)
    pos = [0]
    for a, b in zip(pts, pts[1:]): pos.append(pos[-1] + (.76 if isinstance(a, str) or isinstance(b, str) else 1))
    X = lambda t: left + (right - left) * pos[pts.index(t)] / pos[-1]
    p, y = [], 2
    if split: y += fs + 2
    if not yearly: y += fs + 5
    ya = y + (42 if yearly else 30)                                   # the axis
    # rates: in the arc of every period (yearly axis), or one bracket per annual rate over the axis
    ends = [t for t in pts if isinstance(t, int)]
    for a, b in zip(ends, ends[1:]):
        xa, xb, gap = X(a) + 9, X(b) - 9, pts.index(b) - pts.index(a) > 1
        p.append(f'<path d="M{xa:.1f} {ya - 9} Q{(xa + xb) / 2:.1f} {ya - 36} {xb:.1f} {ya - 9}" fill="none" stroke="#8fa0c8" stroke-width="2"' + (' stroke-dasharray="4 4"' if gap else '') + '/>')
        if yearly:
            p.append(T((X(a) + X(b)) / 2, ya - 27, next(q['r'] for q in segs if q['s'] < b <= q['e']), lf, W, fill='#0f6a60', weight=800))
    if not yearly:
        runs = []
        for g in reversed(segs):
            if runs and runs[-1][2] == g['r']: runs[-1][1] = g['e']
            else: runs.append([g['s'], g['e'], g['r']])
        for a, b, r in runs:
            yr = ya - 34
            p.append(f'<path d="M{X(a) + 3:.1f} {yr + 6} V{yr} H{X(b) - 3:.1f} V{yr + 6}" fill="none" stroke="#0f7a6e" stroke-width="1.8"/>'
                     + T((X(a) + X(b)) / 2, yr - 4, 'ריבית ' + r, lf, W, fill='#0f6a60', weight=800))
    p.append(f'<line x1="{left}" y1="{ya}" x2="{W - 4}" y2="{ya}" stroke="#1b2d55" stroke-width="2.4"/>')
    yb, bh = ya + 21, 24                          # the sums, hanging from their points
    for g in segs:
        if g['p'] == '0': continue
        inn = [t for t in pts if isinstance(t, int) and g['s'] < t <= g['e']]
        for i, t in enumerate(inn):
            big = split and t == N
            lab = split['t'].split('=')[0].strip() if big else g['p']
            w_ = pw(lab)
            if i and pts.index(t) - pts.index(inn[i - 1]) > 1:
                p.append(T((X(t) + X(inn[i - 1])) / 2, yb + bh - 8, '...', fs, W, fill='#a83217', weight=800))
            p.append(f'<line x1="{X(t):.1f}" y1="{ya + 10}" x2="{X(t):.1f}" y2="{yb}" stroke="#d98a2b" stroke-width="2"/>'
                     f'<rect x="{X(t) - w_ / 2:.1f}" y="{yb}" width="{w_:.1f}" height="{bh}" rx="5" fill="{"#ffd0c4" if big else "#ffe9cf"}" stroke="{"#c4421f" if big else "#f0a040"}" stroke-width="1.4"/>'
                     + T(X(t), yb + bh - 7, lab, 14, W, fill='#a83217', weight=800))
    for t in pts:
        if isinstance(t, str):
            p.append(f'<rect x="{X(t) - 11:.1f}" y="{ya - 4}" width="22" height="8" fill="#fff"/>' + T(X(t), ya + 4, '...', fs, W, fill='#5a6378', weight=800)); continue
        p.append(f'<circle cx="{X(t):.1f}" cy="{ya}" r="11.5" fill="#fff" stroke="#1b2d55" stroke-width="2"/>' + T(X(t), ya + 5, str(t), lf, W, weight=800))
    step, g_, kstep, sstep = n0, [], {}, n0
    yl = yb + bh + 30                             # the landing marks
    if split:
        ex = split['t'].split('=')[1].split()     # '15,000 + 25,000' or '-6,000 - 14,000'
        ext = ('-' if ex[1] == '-' else '') + ex[2]; we = len(ext) * fs * .55 + 8
        g_.append(f'<g class="st" data-n="{step * 10}">' + T(W - 4, fs, split['t'], lf, W, anchor='end', fill='#a83217', weight=800)
                  + f'<rect x="{X(N) - we / 2:.1f}" y="{yl - 12}" width="{we:.1f}" height="24" rx="6" fill="{_C8[0][0]}"/>' + T(X(N), yl + 5, ext, lf, W, fill='#fff', weight=800) + '</g>')
        sstep = step; step += 1
    K = len(segs)
    yt = yl + 34
    for i, g in enumerate(segs):
        col, bg = _C8[i]
        xs, xe, s = X(g['s']), X(g['e']), ''
        if i or split:
            s += _lump8(xe - (12 if i else we / 2), xs + 12, yl, col)
        if g['p'] != '0':
            s += _elbow8(X(g['s'] + 1), yb + bh, xs, yl - 12, col)
        s += f'<circle cx="{xs:.1f}" cy="{yl}" r="12" fill="{col}"/>' + T(xs, yl + 5, str(g['k']), lf, W, fill='#fff', weight=800)
        # the column of the stage: stage 1 at the right, under the end of the axis
        cw = (W - 6 * (K - 1)) / K; cx = W - (i + 1) * cw - i * 6
        s += f'<rect x="{cx:.1f}" y="{yt - 16}" width="{cw:.1f}" height="{3 * (lf + 4) + 6}" rx="7" fill="{bg}"/>'
        s += T(cx + cw - 7, yt, f'שלב {g["k"]}', lf, W, anchor='end', fill=col, weight=800)
        for j, ln in enumerate((f'nper={g["nper"]}', f'pmt={g["p"]}', f'fv={g["fv"]}')):
            s += T(cx + 7, yt + j * (lf + 4), ln, lf, W, anchor='start', fill='#16213a', weight=700)
        g_.append(f'<g class="st" data-n="{step * 10}">{s}</g>')
        kstep[g['k']] = step; step += 1
    H = yt + 2 * (lf + 4) + 12
    svg = f'<svg class="tl" dir="ltr" viewBox="0 0 {W} {H}" role="img" aria-label="ציר הזמן והשלבים">' + ''.join(p) + ''.join(g_) + '</svg>'
    if MODE == 'pdf':   # in print, every explanation keeps its label
        ex = [('איך קוראים את השאלה?', read)] * bool(read) + [(a, b) for _, a, b in links]
        return f'<div class="card tlw plan sp7 sp8"><b>{TX(title)}</b>{svg}</div>' + EXPL(ex)
    lk = ''
    for slot, lab, text in links:
        h = MORE(lab, text, 'up')
        lk += f'<span>{h}</span>' if slot == 0 else ST(sstep if slot == 's' else kstep[slot], h, 'span')
    head = f'<div class="plh"><b>{TX(title)}</b>' + (MORE('איך קוראים את השאלה?', read, 'up') if read else '') + '</div>'
    return f'<div class="card tlw plan sp7 sp8">{head}{svg}' + (f'<div class="splk">{lk}</div>' if lk else '') + '</div>'


def WTL(first, last, land, wait, total=None, W=640, fs=17, n1=1, n2=2):
    """The axis of a wording (slide 7), in half-years with the years above: the wait, the receipts, and the landing point one period before the first."""
    T = _lib._txt
    pts = [0, 1, 2, 3, 4, 5, 6, 7, '...', 19, 20]
    left, right = 92, W - 26
    X = lambda t: left + (right - left) * pts.index(t) / (len(pts) - 1)
    G = lambda n, s: f'<g class="st" data-n="{n * 10}">{s}</g>'
    col, c2 = _C8[0][0], _C8[1][0]
    br = lambda a, b, y, t, c: (f'<path d="M{X(a):.1f} {y + 8} V{y} H{X(b):.1f} V{y + 8}" fill="none" stroke="{c}" stroke-width="2"/>' + T((X(a) + X(b)) / 2, y - 5, t, fs, W, fill=c, weight=800))
    y = 22
    p = []
    # the seven years of receipts, above the axis (Shay, 22.12.2026): they begin where stage 1 lands, one period before the first receipt
    cs, ys = '#c4421f', y + (26 if total else 0)
    if total: p.append(G(n1, br(0, 20, y, total, '#1b2d55')))
    y += 26
    wx = X(6) - (6 if total else 0)
    p.append(G(n1, f'<path d="M{X(0):.1f} {y + 8} V{y} H{wx:.1f} V{y + 8}" fill="none" stroke="#0f6a60" stroke-width="2"/>' + T((X(0) + X(6 if total else 5)) / 2, y - 5, wait, fs, W, fill='#0f6a60', weight=800)))
    ya = y + 45
    xs, xe, ye = X(land), X(last), ya - 16
    p.append(G(n1, f'<path d="M{xs:.1f} {ye - 8} V{ys} H{xe:.1f} V{ys + 8}" fill="none" stroke="{cs}" stroke-width="2.4"/><polygon points="{xs:.1f},{ye} {xs - 6:.1f},{ye - 10} {xs + 6:.1f},{ye - 10}" fill="{cs}"/>'
               + T((xs + xe) / 2, ys - 5, '7 שנות התקבולים', fs, W, fill=cs, weight=800)))
    p.append(f'<line x1="{left}" y1="{ya}" x2="{W - 6}" y2="{ya}" stroke="#1b2d55" stroke-width="2.6"/>' + T(4, ya - 14, 'שנה', fs, W, anchor='start', fill='#5a6378', weight=700) + T(4, ya + 6, 'חצי שנה', fs, W, anchor='start', weight=800))
    yb = ya + 23
    for t in (q for q in pts if isinstance(q, int) and first <= q <= last):
        p.append(f'<line x1="{X(t):.1f}" y1="{ya + 12}" x2="{X(t):.1f}" y2="{yb}" stroke="#d98a2b" stroke-width="2"/>')
    p.append(f'<rect x="{X(first) - 16:.1f}" y="{yb}" width="{X(last) - X(first) + 32:.1f}" height="27" rx="6" fill="#ffe9cf" stroke="#f0a040" stroke-width="1.6"/>' + T((X(first) + X(last)) / 2, yb + 20, '14 תקבולים של 20,000', fs, W, fill='#a83217', weight=800))
    for t in pts:
        if t == '...':
            p.append(f'<rect x="{X(t) - 13:.1f}" y="{ya - 4}" width="26" height="8" fill="#fff"/>' + T(X(t), ya + 4, '...', fs, W, fill='#5a6378', weight=800)); continue
        if t % 2 == 0: p.append(T(X(t) - (13 if t == land else 0), ya - 17, str(t // 2), fs, W, fill='#5a6378', weight=700))
        p.append(f'<circle cx="{X(t):.1f}" cy="{ya}" r="13" fill="#fff" stroke="#1b2d55" stroke-width="2.2"/>' + T(X(t), ya + 6, str(t), fs, W, weight=800))
    yl = yb + 27 + 33
    g = _elbow8(X(first), yb + 27, X(land), yl - 14, col) + f'<circle cx="{X(land):.1f}" cy="{ya}" r="13" fill="{col}"/>' + T(X(land), ya + 6, str(land), fs, W, fill='#fff', weight=800)
    g += f'<circle cx="{X(land):.1f}" cy="{yl}" r="14" fill="{col}"/>' + T(X(land), yl + 6, '1', fs, W, fill='#fff', weight=800) + T(X(first) + 6, yl + 6, 'תקופה לפני הראשון', fs, W, anchor='start', fill=col, weight=800)
    g += _lump8(X(land) - 14, X(0) + 14, yl, c2) + f'<circle cx="{X(0):.1f}" cy="{yl}" r="14" fill="{c2}"/>' + T(X(0), yl + 6, '2', fs, W, fill='#fff', weight=800)
    t2 = f'שלב 2: nper של {land}'
    g += f'<rect x="{(X(0) + X(land)) / 2 - 72:.1f}" y="{yl - 13}" width="144" height="26" rx="6" fill="#dcf3ef"/>' + T((X(0) + X(land)) / 2, yl + 6, t2, fs, W, fill=c2, weight=800)
    p.append(G(n2, g))
    return f'<svg class="tl" dir="ltr" viewBox="0 0 {W} {yl + 18}" role="img" aria-label="הציר של הניסוח">' + ''.join(p) + '</svg>'


def _pair8(pts, rows, unit, W, fs, left=22, note=()):
    """One axis over two series, each on its own row: rows = (label, first, last, land, colour, tint, click). The arrow of each leaves its first receipt."""
    T = _lib._txt
    X = lambda t: left + (W - 28 - left) * pts.index(t) / (len(pts) - 1)
    ya = 24
    p = [f'<line x1="{left}" y1="{ya}" x2="{W - 4}" y2="{ya}" stroke="#1b2d55" stroke-width="2.4"/>']
    y = ya + 25
    for i, q in enumerate(rows):
        p.append(f'<line x1="{X(q[1]):.1f}" y1="{ya + 10}" x2="{X(q[1]):.1f}" y2="{y + i * 74}" stroke="{q[4]}" stroke-width="1.8" stroke-dasharray="3 3"/>')
    for lab, f, e, land, col, bg, n in rows:
        s = _elbow8(X(f), y + 28, X(land), y + 45, col) + f'<circle cx="{X(land):.1f}" cy="{y + 57}" r="12" fill="{col}"/>' + T(X(land), y + 62, str(land), fs - 1, W, fill='#fff', weight=800)
        s += T(X(land) - 20, y + 62, 'נוחת בזמן', fs, W, anchor='end', fill=col, weight=800)
        p.append(f'<rect x="{X(f) - 14:.1f}" y="{y}" width="{X(e) - X(f) + 28:.1f}" height="28" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.5"/>'
                 + T((X(f) + X(e)) / 2, y + 20, lab, fs, W, fill=col, weight=800) + (f'<g class="st" data-n="{n * 10}">{s}</g>' if n else s))
        y += 74
    for t in pts:
        if t == '...':
            p.append(f'<rect x="{X(t) - 12:.1f}" y="{ya - 4}" width="24" height="8" fill="#fff"/>' + T(X(t), ya + 4, '...', fs, W, fill='#5a6378', weight=800)); continue
        p.append(f'<circle cx="{X(t):.1f}" cy="{ya}" r="12.5" fill="#fff" stroke="#1b2d55" stroke-width="2"/>' + T(X(t), ya + 6, str(t), fs, W, weight=800))
    return f'<svg class="tl" dir="ltr" viewBox="0 0 {W} {y - 4}" role="img" aria-label="{unit}">' + ''.join(p) + '</svg>'


def WCMPTL():
    return _pair8([0, 1, 2, 3, 4, 5, 6, 7, '...', 19, 20], [('ניסוח א: 14 תקבולים', 6, 19, 5, '#5b3be0', '#ece7ff', 2), ('ניסוח ב: 14 תקבולים', 7, 20, 6, '#c4421f', '#fde5de', 2)],
                  'שני הניסוחים על ציר אחד, בחצאי שנים', 540, 17)


def OFFTL():
    return _pair8(list(range(10)), [('הצעה 1: 50,000 × 6', 3, 8, 2, '#b8391f', '#ffe9cf', 1), ('הצעה 2: 52,000 × 6', 4, 9, 3, '#1f4f8f', '#dcecff', 2)],
                  'שתי ההצעות על ציר אחד, בשנים', 480, 17)


def AX8(pts, amts, jumps=(), rates=None, lumps=(), W=340, fs=16, cap='', aria='ציר הזמן'):
    """A small axis for a rule or a recap, in the same grammar: sums on their points, rates over the arcs, and each jump (from, to, mark) from the
    first receipt one period back. lumps (from, to, mark): a single sum that travels. '...' in pts is a gap; '....' a second one."""
    T = _lib._txt
    gap = lambda t: isinstance(t, str) and t.startswith('..')
    lw = lambda t: max(24, len(str(t)) * fs * .55 + 12)
    pos = [0]
    for a, b in zip(pts, pts[1:]): pos.append(pos[-1] + (.76 if gap(a) or gap(b) else 1))
    L, R = max(16, lw(pts[0]) / 2 + 4), W - max(26, lw(pts[-1]) / 2 + 6, len(amts.get(pts[-1], '')) * fs * .3 + 6)
    X = lambda t: L + (R - L) * pos[pts.index(t)] / pos[-1]
    ends = [t for t in pts if not gap(t)]
    y0 = (fs + 4 if cap else 0)
    ya = y0 + (40 if rates else 26)
    p = [T(W - 4, fs, cap, fs, W, anchor='end', fill='#a83217', weight=800)] if cap else []
    for i, (a, b) in enumerate(zip(ends, ends[1:])):
        dash = ' stroke-dasharray="4 4"' if pts.index(b) - pts.index(a) > 1 else ''
        p.append(f'<path d="M{X(a) + 9:.1f} {ya - 10} Q{(X(a) + X(b)) / 2:.1f} {ya - 34} {X(b) - 9:.1f} {ya - 10}" fill="none" stroke="#8fa0c8" stroke-width="2"{dash}/>')
        if rates: p.append(T((X(a) + X(b)) / 2, ya - 26, rates[i], fs - 1, W, fill='#0f6a60', weight=800))
    p.append(f'<line x1="{L:.1f}" y1="{ya}" x2="{W - 2}" y2="{ya}" stroke="#1b2d55" stroke-width="2.2"/>')
    yb, bh = ya + 20, 23
    keys = [t for t in pts if t in amts]
    for i, t in enumerate(keys):
        w = len(amts[t].replace(',', '')) * (fs - 1) * .57 + amts[t].count(',') * 4 + 7
        if i and pts.index(t) - pts.index(keys[i - 1]) == 2 and gap(pts[pts.index(t) - 1]):
            p.append(T((X(t) + X(keys[i - 1])) / 2, yb + 15, '...', fs, W, fill='#a83217', weight=800))
        p.append(f'<line x1="{X(t):.1f}" y1="{ya + 10}" x2="{X(t):.1f}" y2="{yb}" stroke="#d98a2b" stroke-width="2"/><rect x="{X(t) - w / 2:.1f}" y="{yb}" width="{w:.1f}" height="{bh}" rx="5" fill="#ffe9cf" stroke="#f0a040" stroke-width="1.4"/>'
                 + T(X(t), yb + 16.5, amts[t], fs - 1, W, fill='#a83217', weight=800))
    yl = yb + bh + 29
    for i, (a, b, m) in enumerate(lumps):
        p.append(_lump8(X(a) - 12, X(b) + 12, yl, _C8[1][0]) + f'<circle cx="{X(b):.1f}" cy="{yl}" r="12" fill="{_C8[1][0]}"/>' + T(X(b), yl + 5.5, m, fs - 1, W, fill='#fff', weight=800))
    for a, b, m in jumps:
        p.append(_elbow8(X(a), yb + bh, X(b), yl - 12, _C8[0][0]) + f'<circle cx="{X(b):.1f}" cy="{yl}" r="12" fill="{_C8[0][0]}"/>' + T(X(b), yl + 5.5, m, fs - 1, W, fill='#fff', weight=800))
    for t in pts:
        if gap(t):
            p.append(f'<rect x="{X(t) - 11:.1f}" y="{ya - 4}" width="22" height="8" fill="#fff"/>' + T(X(t), ya + 4, '...', fs, W, fill='#5a6378', weight=800)); continue
        w = lw(t)
        p.append(f'<rect x="{X(t) - w / 2:.1f}" y="{ya - 12}" width="{w:.1f}" height="24" rx="12" fill="#fff" stroke="#1b2d55" stroke-width="2"/>' + T(X(t), ya + 5.5, str(t), fs - 1, W, weight=800))
    H = yl + 14 if jumps or lumps else yb + bh + 4
    return f'<svg class="tl ax8" dir="ltr" viewBox="0 0 {W} {H}" role="img" aria-label="{aria}">' + ''.join(p) + '</svg>'
