# Lesson 7 on: the plan of a series question, as Shay drew Yuval on the board (15.12.2026): the series as a block over the axis, the split of
# a different last sum, and one arrow per stage under the axis with its nper, pmt and fv. Schematic only: no values of the solution.
# Under the drawing, a row of dashed links; each opens a short explanation, and each appears with the click that draws its part.


def SPLAN(ticks, blocks, stages, split=None, rates=None, links=(), read='', n0=1, W=360, fs=15, gaps=None, title='ציר הזמן, שלב אחר שלב'):
    """ticks: the labels on the axis, left to right ('...' for a gap). blocks: dict(a, b, amts={tick: label}) drawn as a box over the axis.
    split: dict(at, t), a line over the last sum. rates: [(a, b, label)] brackets over the box. stages: dict(k, a, b, lines=[...]), arrows
    under the axis from a back to b. links: (slot, label, text); slot 0 = always, 's' = with the split, k = with stage k."""
    T = _lib._txt
    m = len(ticks)
    gaps = gaps or [1] * (m - 1)
    left, right = 24, W - 28
    xs, acc = [], 0
    for i in range(m):
        xs.append(left + (right - left) * acc / sum(gaps))
        if i < m - 1: acc += gaps[i]
    X = lambda t: xs[ticks.index(t)]
    lf = fs - 1
    y = 4
    p, top = [], []
    if rates:
        y += fs + 2
        for a, b, lab in rates:
            top.append(f'<path d="M{X(a) + 3:.1f} {y + 8} V{y + 3} H{X(b) - 3:.1f} V{y + 8}" fill="none" stroke="#0f7a6e" stroke-width="1.8"/>'
                       + T((X(a) + X(b)) / 2, y - 1, lab, lf, W, fill='#0f7a6e', weight=800))
        y += 12
    ysp = None
    if split:
        y += fs + 2; ysp = y; y += 6
    yb0, bh = y, fs + 12
    for b in blocks:
        pad = lambda t: max(13, len(str(b.get('amts', {}).get(t, ''))) * fs * .28 + 6) if not b.get('mid') else 9
        xa, xb = (X(b['a']) + 5, X(b['b']) + 3) if b.get('open') else (X(b['a']) - pad(b['a']), X(b['b']) + pad(b['b']))
        p.append(f'<rect x="{xa:.1f}" y="{yb0}" width="{xb - xa:.1f}" height="{bh}" rx="5" fill="#ffe3bf" stroke="#f0a040" stroke-width="1.4"/>')
        for t, lab in b.get('amts', {}).items():
            p.append(T(X(t), yb0 + bh - 8, lab, fs, W, fill='#b8391f', weight=800))
        if b.get('mid'):
            p.append(T((xa + xb) / 2, yb0 + bh - 8, b['mid'], fs, W, fill='#b8391f', weight=800))
        else:
            ia, ib = ticks.index(b['a']), ticks.index(b['b'])
            for i in range(ia + 1, ib):
                if ticks[i] == '...': p.append(T(xs[i], yb0 + bh - 8, '...', fs, W, fill='#b8391f', weight=800))
    y0 = yb0 + bh + 12
    p.append(f'<line x1="6" y1="{y0}" x2="{W - 10}" y2="{y0}" stroke="#1b2d55" stroke-width="2.4"/><polygon points="{W - 2},{y0} {W - 14},{y0 - 6} {W - 14},{y0 + 6}" fill="#1b2d55"/>')
    for i, t in enumerate(ticks):
        if t == '...':
            p.append(T(xs[i], y0 + fs + 3, '...', fs, W, fill='#7a8299', weight=700)); continue
        p.append(f'<line x1="{xs[i]:.1f}" y1="{y0 - 5}" x2="{xs[i]:.1f}" y2="{y0 + 5}" stroke="#1b2d55" stroke-width="2"/>' + T(xs[i], y0 + fs + 3, str(t), fs, W, weight=700))
    step = n0
    g = []
    if split:
        xs_ = X(split['at'])
        g.append(f'<g class="st" data-n="{step * 10}"><line x1="{xs_:.1f}" y1="{ysp + 3}" x2="{xs_:.1f}" y2="{yb0}" stroke="#c4421f" stroke-width="1.6" stroke-dasharray="3 3"/>'
                 + T(xs_, ysp, split['t'], lf, W, fill='#c4421f', weight=800) + '</g>')
        sstep = step; step += 1
    yb = y0 + fs + 20
    kstep = {}
    for x in stages:
        xa, xb = X(x['a']), X(x['b']); xm = (xa + xb) / 2
        lab = f'שלב {x["k"]}'; lw = len(lab) * lf * .58 + 10
        s = (f'<path d="M{xa:.1f} {y0 + 6} V{yb} H{xb + 9:.1f}" fill="none" stroke="#6d4df2" stroke-width="2.4"/>'
             f'<polygon points="{xb + 1:.1f},{yb} {xb + 11:.1f},{yb - 5} {xb + 11:.1f},{yb + 5}" fill="#6d4df2"/>'
             f'<line x1="{xb:.1f}" y1="{y0 + 6}" x2="{xb:.1f}" y2="{yb - 6}" stroke="#6d4df2" stroke-width="1.4" stroke-dasharray="3 3"/>'
             f'<rect x="{xm - lw / 2:.1f}" y="{yb - 10}" width="{lw:.1f}" height="20" rx="4" fill="#efeaff" stroke="#6d4df2" stroke-width="1.2"/>'
             + T(xm, yb + 5, lab, lf, W, fill='#4b32b8', weight=800))
        for j, ln in enumerate(x['lines']):
            s += T(xm, yb + (j + 1) * (lf + 3) + 12, ln, lf, W, fill='#4b32b8', weight=600)
        g.append(f'<g class="st" data-n="{step * 10}">{s}</g>')
        kstep[x['k']] = step; step += 1
    H = yb + max([len(x['lines']) for x in stages] + [0]) * (lf + 3) + 18
    svg = (f'<svg class="tl" dir="ltr" viewBox="0 0 {W} {H}" role="img" aria-label="ציר הזמן והשלבים">' + ''.join(top) + ''.join(p) + ''.join(g) + '</svg>')
    lk = ''
    for slot, lab, text in links:
        h = MORE(lab, text, 'up')
        if slot == 0: lk += f'<span>{h}</span>'
        else: lk += ST(sstep if slot == 's' else kstep[slot], h, 'span')
    head = f'<div class="plh"><b>{TX(title)}</b>' + (MORE('איך קוראים את השאלה?', read, 'up') if read else '') + '</div>'
    return f'<div class="card tlw plan sp7">{head}{svg}' + (f'<div class="splk">{lk}</div>' if lk else '') + '</div>'


# Moved from content_l8a on 15.12.2026, so that lesson 7 can use it too: a question solved in stages, with its plan beside it.
def _num(x, rates):
    if not isinstance(x, str): return x
    e = x[1:]
    if re.fullmatch(r'[A-Z]2', e): return rates[e[0]]
    return eval(e.replace('%', '/100').replace('^', '**'), {})


def _money(v):
    return ('−' if v < 0 else '') + f'{abs(v):,.2f}'


def SQ(sid, tag, title, stem, task, kicktag, st, plan, done_note='', done=None, xtitle='', traps=None, inotes=None, note=None):
    """A question solved in stages, one column per stage from the end (C, D, E): rate, nper and pmt of each stage, the fv of stage 1,
    and the fv of every later stage linked to the pv of the stage before it. st: dict(h, rate, nper, pmt, fv (stage 1), at, why)."""
    cols = [dict(h=x['h'], rate=x['rate'], nper=x['nper'], pmt=x['pmt'], fv=x.get('fv', 0)) for x in st]
    _d, _s, _f, _o = ft(cols, target='pv')
    rates, pv, steps, hints = {}, None, [], []
    for k, x in enumerate(st):
        L, P = chr(67 + k), chr(66 + k)
        rates[L] = _num(x['rate'], rates)
        fv = _num(x.get('fv', 0), rates) if k == 0 else -pv
        pv = _fin.PV(rates[L], _num(x['nper'], rates), x['pmt'], fv)
        if k:
            del _d[f'{L}6']; _s[f'{L}6'] = f'=-{P}5'
            cells = {f'{L}6': f'=-{P}5'}
            if isinstance(x['rate'], str) and re.fullmatch(r'=[A-Z]2', x['rate']): cells[f'{L}2'] = x['rate']
            steps.append(dict(cells=cells, note=f'<b>rate:</b> אותה ריבית לתקופה: {XL(x["rate"])}. <b>fv:</b> ה-pv של שלב {k}, בסימן הפוך: {XL(cells[L + "6"])}.' if LESSON >= 9 and f'{L}2' in cells else f'<b>המעבר:</b> ה-pv של שלב {k}, בסימן הפוך, הוא ה-fv של שלב {k + 1}.' + (' אותה ריבית: ' + XL(x['rate']) + '.' if f'{L}2' in cells else '')))
        steps.append(dict(cells={f'{L}5': f'=PV({L}2,{L}3,{L}4,{L}6)'}, note=f'<b>שלב {k + 1}:</b> {_money(pv)}, {x["at"]}.' + (' ' + done_note if k == len(st) - 1 and done_note else '')))
        rt = f'{x["rate"] * 100:g}%' if not isinstance(x['rate'], str) else x['rate']
        hints.append(f'שלב {k + 1}: rate {rt}, nper {x["nper"]}, pmt {x["pmt"]:,}, fv ' + (str(x.get('fv', 0)) if k == 0 else f'=-{P}5') + '.')
    widths = {1: [210, 50, 200], 2: [200, 50, 190, 190], 3: [150, 44, 145, 145, 145]}[len(st)]
    inn = dict(inotes or {})
    for k, x in enumerate(st):
        sp = next((q for q in plan['stages'] if q['k'] == k + 1), None)
        if not x.get('why') and sp:
            x['why'] = f'מזמן {sp["b"]} לזמן {sp["a"]}: {sp["a"]} פחות {sp["b"]}, כלומר {sp["a"] - sp["b"]} תקופות.'
        if x.get('why'): inn.setdefault(f'{chr(67 + k)}3', f'<b>nper, שלב {k + 1}:</b> כותבים ' + XL(str(x['nper'])) + '. ' + x['why'])
    QX(sid, tag, title, stem, task, _d, _s, widths, [1], fmt=_f, kicktag=kicktag, qmc=SPLAN(**plan), note=note,
       hints=hints, remind='=PV(C2,C3,C4,C6)', partial=[], traps=traps or {}, inotes=inn, steps=steps,
       done=done or f'{_money(abs(pv))} ש״ח.', xtitle=xtitle)
    AUTOKEY[sid] = (f'{chr(66 + len(st))}5', pv)
    return pv


# Shay, 15.12.2026 (19:00 group): his class file (Sarah and Shari) explained in full, one question at a time, with drawings. A deferred
# series on a timeline with two rows of labels (time as the question says it, and the period of the payments), the wait before the first
# payment, the landing point one period before it, and the stages with their values; and beside it, how the value moves back in time.
def DTL(ticks, lab1, lab2, rows, block, W=560, fs=17, split=None, wait=None, land=None, stages=(), left=84, total=None):
    T = _lib._txt
    xs, n = {}, len(ticks)
    for i, t in enumerate(ticks): xs[i] = left + (W - 26 - left) * i / (n - 1)
    X = lambda t: xs[ticks.index(t)]
    g = lambda n_, s: f'<g class="st" data-n="{n_ * 10}">{s}</g>' if n_ else s
    yw, yb, bh, ya, y1, y2, ys = 22, 36, 30, 88, 110, 132, 156
    p = []
    if total:   # the whole deal, over everything (the second wording)
        p.append(g(total.get('n', 0), f'<path d="M{X(total["a"])} {yw + 6} v-6 H{X(total["b"])} v6" fill="none" stroke="#1b2d55" stroke-width="1.8"/>'
                   + T((X(total['a']) + X(total['b'])) / 2, yw - 4, total['text'], fs, W, fill='#1b2d55', weight=800)))
    if wait:
        yy = yw + (26 if total else 0)
        p.append(g(wait.get('n', 0), f'<path d="M{X(wait["a"]) + 2} {yy + 6} v-6 H{X(wait["b"]) - 2} v6" fill="none" stroke="#0f7a6e" stroke-width="2"/>'
                   + T((X(wait['a']) + X(wait['b'])) / 2, yy - 4, wait['text'], fs, W, fill='#0f7a6e', weight=800)))
    yb = yb + (26 if total else 0); ya += (26 if total else 0); y1 += (26 if total else 0); y2 += (26 if total else 0); ys += (26 if total else 0)
    xa, xb = X(block['a']) - 13, X(block['b']) + 13
    p.append(g(block.get('n', 0), f'<rect x="{xa:.1f}" y="{yb}" width="{xb - xa:.1f}" height="{bh}" rx="6" fill="#ffe3bf" stroke="#f0a040" stroke-width="1.6"/>'
               + T((xa + xb) / 2, yb + bh - 9, block['text'], fs, W, fill='#b8391f', weight=800)))
    if split:
        xs_ = X(split['at'])
        p.append(g(split.get('n', 0), f'<line x1="{xs_:.1f}" y1="{yb - 14}" x2="{xs_:.1f}" y2="{yb}" stroke="#c4421f" stroke-width="1.8" stroke-dasharray="3 3"/>'
                   + T(xs_, yb - 18, split['text'], fs, W, fill='#c4421f', weight=800)))
    p.append(f'<line x1="{left - 8}" y1="{ya}" x2="{W - 10}" y2="{ya}" stroke="#1b2d55" stroke-width="2.6"/><polygon points="{W - 2},{ya} {W - 14},{ya - 6} {W - 14},{ya + 6}" fill="#1b2d55"/>')
    p.append(T(4, y1, rows[0], fs, W, anchor='start', fill='#1b2d55', weight=800) + T(4, y2, rows[1], fs, W, anchor='start', fill='#7a8299', weight=700))
    for t in ticks:
        x = X(t)
        if t == '...':
            p.append(T(x, y1, '...', fs, W, fill='#7a8299', weight=800)); continue
        p.append(f'<line x1="{x:.1f}" y1="{ya - 6}" x2="{x:.1f}" y2="{ya + 6}" stroke="#1b2d55" stroke-width="2.2"/>'
                 + T(x, y1, str(lab1.get(t, t)), fs, W, weight=800) + T(x, y2, str(lab2.get(t, t)), fs, W, fill='#7a8299', weight=700))
    if land:
        x = X(land['at'])
        p.append(g(land.get('n', 0), f'<circle cx="{x:.1f}" cy="{ya}" r="7" fill="#6d4df2"/>' + T(x, yb + bh - 9, land['text'], fs, W, fill='#4b32b8', weight=800)))
    for s in stages:
        a, b = X(s['a']), X(s['b']); xm = (a + b) / 2; lw = len(s['pill']) * fs * .55 + 14
        p.append(g(s.get('n', 0), f'<path d="M{a:.1f} {ya + 8} V{ys} H{b + 10:.1f}" fill="none" stroke="#6d4df2" stroke-width="2.4"/>'
                   f'<polygon points="{b + 1:.1f},{ys} {b + 12:.1f},{ys - 6} {b + 12:.1f},{ys + 6}" fill="#6d4df2"/>'
                   f'<rect x="{xm - lw / 2:.1f}" y="{ys - 12}" width="{lw:.1f}" height="24" rx="5" fill="#efeaff" stroke="#6d4df2" stroke-width="1.2"/>'
                   + T(xm, ys + 6, s['pill'], fs, W, fill='#4b32b8', weight=800)
                   + (T(b, ys + 30, s['val'], fs, W, fill='#4b32b8', weight=800) if s.get('val') else '')))
    H = ys + (40 if any(s.get('val') for s in stages) else 20)
    return f'<svg class="tl" dir="ltr" viewBox="0 0 {W} {H}" role="img" aria-label="ציר הזמן">' + ''.join(p) + '</svg>'


def VBARS(items, W=560, H=140, fs=17, title='השווי של הסדרה: מהסוף להיום'):
    """Bars of value at points in time, each revealed on its click: dict(x, label, val, disp, n, fill)."""
    T = _lib._txt
    base, top = H - 30, 52
    mx = max(i['val'] for i in items)
    p = [f'<line x1="8" y1="{base}" x2="{W - 8}" y2="{base}" stroke="#c9cfdc" stroke-width="1.6"/>' + T(W - 4, 18, title, fs, W, anchor='end', fill='#c4421f', weight=800)]
    for it in items:
        h = (base - top) * it['val'] / mx; x = it['x']
        s = (f'<rect class="bar" x="{x - 34:.1f}" y="{base - h:.1f}" width="68" height="{h:.1f}" rx="5" fill="{it.get("fill", "#6d4df2")}"/>'
             + T(x, base - h - 8, it['disp'], fs, W, fill='#16213a', weight=800) + T(x, base + 22, it['label'], fs, W, fill='#16213a', weight=700))
        p.append(f'<g class="st an-grow" data-n="{it["n"] * 10}">{s}</g>' if it.get('n') else s)
    return f'<svg class="tl" dir="ltr" viewBox="0 0 {W} {H}" role="img" aria-label="השווי בכל נקודה">' + ''.join(p) + '</svg>'


def DXPL(sid, title, h, story, steps, tl, bars, kick, link=''):
    """The explanation slide of a class question: the question and its steps on the right, one per click; the drawings on the left."""
    if MODE == 'pdf':
        S(sid, title, h, '<div class="card">' + ''.join(f'<p>{TX(x)}</p>' for x in story) + '</div><ol class="lg">'
          + ''.join(f'<li>{x}</li>' for x in steps) + '</ol>' + tl + bars, kick=kick); return
    top = '<div class="card qstem dxq">' + ''.join(f'<p>{TX(x)}' + (link if i == len(story) - 1 else '') + '</p>' for i, x in enumerate(story)) + '</div>'
    right = '<div class="card"><ol class="lg dxl">' + ''.join(ST(k + 1, x, 'li') for k, x in enumerate(steps)) + '</ol></div>'
    left = ('<div class="card tlw dx">' + tl + '</div>'
            + '<div class="card dx" style="margin-top:8px">' + bars + '</div>')
    S(sid, title, h, top + '<div class="row eq2 top" style="margin-top:8px"><div>' + right + '</div><div>' + left + '</div></div>', kick=kick)
