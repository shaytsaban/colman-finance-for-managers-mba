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
