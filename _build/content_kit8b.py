# Lesson 8 on (22.12.2026): the helpers of the staged present value lessons, shared by lessons 8 and 9. SF is the guided "where do we stop?" (l8.js).
# CHQ is a question that chooses between alternatives, closed to the very end as Shay closed Noa's question in class: the present value of each
# alternative, its absolute value (row 8 of his sheet), receiving or paying, the higher or the lower, and why (row 9). CL is a short exercise on
# that closing alone (l8c.js).
def MINI(n, labels, blocks, stops, aria, W=340):
    """A small drawn time axis: n periods, labels {time: text}, blocks (from, to, text) and purple stop lines."""
    T, X = _lib._txt, lambda t: 16 + (W - 36) * t / n
    p = []
    for a, b, text in blocks:
        p.append(f'<rect x="{X(a) + 2:.1f}" y="8" width="{X(b) - X(a) - 4:.1f}" height="34" rx="6" fill="#ffe3bf" stroke="#f0a040" stroke-width="1.4"/>'
                 + T((X(a) + X(b)) / 2, 31, text, 17, W, fill='#b8391f', weight=800))
    p.append(f'<line x1="8" y1="56" x2="{W - 10}" y2="56" stroke="#1b2d55" stroke-width="2.4"/><polygon points="{W - 1},56 {W - 12},50 {W - 12},62" fill="#1b2d55"/>')
    for t, lab in labels.items():
        stop = t in stops
        if stop:
            p.append(f'<line x1="{X(t):.1f}" y1="4" x2="{X(t):.1f}" y2="56" stroke="#6d4df2" stroke-width="3.4"/>')
        p.append(f'<circle cx="{X(t):.1f}" cy="56" r="{7 if stop else 4}" fill="{"#6d4df2" if stop else "#1b2d55"}"/>'
                 + T(X(t), 82, str(lab), 17, W, fill='#4b32b8' if stop else '#16213a', weight=800))
    return f'<svg class="mini" dir="ltr" viewBox="0 0 {W} 88" role="img" aria-label="{aria}">' + ''.join(p) + '</svg>'


def _tile(n, num, head, text, demo):
    return ST(n, f'<div class="rc-h"><span class="rc-n">{num}</span><b>{TX(head)}</b></div><p>{TX(text)}</p><div class="rc-x">{demo}</div>', cls='card rc')


def _sfplan(c):
    """The stops and the stages of a story, as l8.js finds them (for the pdf, and to check the stories here)."""
    f, r, N = list(c['f']), c['r'], len(c['f'])
    extra = 0
    if N > 1 and f[-1] != f[-2] and f[-2] != 0 and f[-1] != 0:
        extra, f[-1] = f[-1] - f[-2], f[-2]
    stops = [t for t in range(1, N) if f[t - 1] != f[t] or r[t - 1] != r[t]]
    cuts = [0] + stops + [N]
    st = []
    for k, i in enumerate(range(len(cuts) - 1, 0, -1)):
        e, s = cuts[i], cuts[i - 1]
        st.append(dict(k=k + 1, col=chr(67 + k), frm=e, to=s, r=r[e - 1], n=e - s, p=f[e - 1],
                       fv=(f'{extra:,}' if extra else '0') if k == 0 else f'=-{chr(66 + k)}5'))
    return stops, st, extra


def SF(sid, title, h, intro, scen, kick, bare=False, learn=None):
    """The guided "where do we stop?" (l8.js). scen: (letter, name, story, what is asked, unit, amounts at the end of periods 1..N, rate of each period[, hint]).
    learn: {letter: what the exercise teaches}, shown under the answer (Shay's remarks in class, 22.12.2026).
    bare: the sums appear on the axis only after the first receipt is marked, so the wording has to be read."""
    data = [dict(u=x[4], f=x[5], r=x[6], hint=TX(x[7]) if len(x) > 7 else '', learn=TX((learn or {}).get(x[0], ''))) for x in scen]
    if MODE == 'pdf':
        rows = []
        for x, c in zip(scen, data):
            stops, st, extra = _sfplan(c)
            rows.append([f'{x[0]}. {x[2]} <b>נדרש:</b> {x[3]}',
                         ' · '.join(f'שלב {y["k"]}: ' + (f'התקבול הראשון בזמן {y["to"] + 1}, נוחתים בזמן {y["to"]}' if y['p'] else f'אין תקבולים, מזמן {y["frm"]} לזמן {y["to"]}')
                                    + f'. <bdi dir="ltr">rate {y["r"]}, nper {y["n"]}, pmt {y["p"]:,}, fv {y["fv"]}</bdi>' for y in st)])
        S(sid, title, h, '<p>' + TX(intro) + '</p>' + TABLE(['השאלה', 'השלבים, מהסוף להיום'], rows, cls='tight')
          + ('<p><b>' + TX('מה לומדים מהתרגיל') + '</b></p><ul>' + ''.join(f'<li><b>{TX(x[1])}.</b> {c["learn"]}</li>' for x, c in zip(scen, data) if c['learn']) + '</ul>' if learn else ''), kick=kick)
        return
    NACT[0] += 1
    sto = ''.join(f'<button class="sf-s"><span class="l">{x[0]}</span>{TX(x[1])}<span class="t">{TX(x[2])} <b>{TX("נדרש: " + x[3])}</b></span></button>' for x in scen)
    S(sid, title, h,
      f'<div class="sf" data-bare="{int(bare)}" data-sc="{_html.escape(json.dumps(data, ensure_ascii=False), quote=True)}">'
      + f'<div class="sf-top"><div class="sf-sto">{sto}</div><div class="sf-acts"><button class="sf-show">{TX("הראו לי")}</button><button class="sf-rst">{TX("מתחילים מחדש")}</button></div></div>'
      + '<div class="sf-qt"></div><div class="sf-ax"></div><div class="sf-bot"><div class="sf-qp"></div><div class="sf-tab"></div></div></div>', kick=kick)


WHY8 = {'get': ('מקבלים כסף', 'הגבוה', 'גבוה מ', 'הערך המוחלט הוא השווי היום של מה שמקבלים, וככל שהוא גבוה יותר, מקבלים יותר.'),
        'pay': ('משלמים כסף', 'הנמוך', 'נמוך מ', 'הערך המוחלט הוא העלות היום של מה שמשלמים, וככל שהוא נמוך יותר, משלמים פחות.')}


def CHQ(sid, tag, title, stem, task, kicktag, cols, alts, side, card, exp, who='', hints=(), traps=None, inotes=None, xtitle='', extra_why='', widths=None):
    """cols: dict(h, rate, nper, pmt, fv | link=True (minus the pv of the column before), note, why). alts: (name, column) or (name, a sum known
    today). side: 'get' or 'pay'. who: the reason in the words of the story (״נועה מקבלת כסף״). exp: the absolute value of every alternative, checked. The choice is computed here, never typed."""
    _d, _s, _f, _o = ft([dict(h=c['h'], rate=c['rate'], nper=c['nper'], pmt=c['pmt'], fv=c.get('fv', 0)) for c in cols], target='pv')
    inn, steps, tr = dict(inotes or {}), [], dict(traps or {})
    for k, c in enumerate(cols):
        L, P = chr(67 + k), chr(66 + k)
        cells = {}
        if c.get('link'): _d.pop(f'{L}6'); _s[f'{L}6'] = cells[f'{L}6'] = f'=-{P}5'
        if isinstance(c['rate'], str) and re.fullmatch(r'=[A-Z]2', c['rate']): cells[f'{L}2'] = c['rate']
        if cells:
            nt = ('<b>המעבר:</b> התוצאה של העמודה הקודמת, בסימן הפוך, היא ה-fv כאן.' if c.get('link') else '') + (' <b>rate:</b> אותה ריבית.' if f'{L}2' in cells else '')
            steps.append(dict(cells=dict(sorted(cells.items())), note=nt.strip()))
        steps.append(dict(cells={f'{L}5': f'=PV({L}2,{L}3,{L}4,{L}6)'}, note=c['note'], key=f'{L}5'))
        if c.get('why'): inn.setdefault(f'{L}3', f'<b>nper, {c["h"]}:</b> כותבים ' + XL(str(c['nper'])) + '. ' + c['why'])
    V = xl_eval({a: v for a, v in _d.items() if not (isinstance(v, str) and v.startswith('='))}, {**{a: v for a, v in _d.items() if isinstance(v, str) and v.startswith('=')}, **_s})
    for x in steps:
        if 'key' in x: x['note'] = x['note'].replace('{v}', _money(V[x.pop('key')]))
    kn = [x for x in alts if not isinstance(x[1], str)]
    rk, ra = 8, 8 + bool(kn); rb = ra + 1
    val = {}
    for n, v in kn:
        _d[f'A{rk}'], _d[f'C{rk}'], _f[f'C{rk}'] = n + ', היום', v, 'num2'; val[n] = float(v)
        inn[f'C{rk}'] = f'<b>{n}:</b> כותבים ' + XL(str(v)) + '. הסכום כבר בשקלים של היום, ולכן אין מה לחשב.'
    _d[f'A{ra}'], _d[f'A{rb}'] = 'ערך מוחלט', 'הבחירה'
    first = True
    for n, L in [x for x in alts if isinstance(x[1], str)]:
        neg = V[f'{L}5'] < 0; a = f'{L}{ra}'
        _s[a] = f'=-{L}5' if neg else f'={L}5'; _f[a] = 'num2'; val[n] = abs(V[f'{L}5'])
        nt = f'<b>{n}, ערך מוחלט:</b> {val[n]:,.2f}.'
        if first: nt += ' המספר בלי הסימן. ' + ('המינוס הוא רק הסימון של Excel, ולכן ' + XL(_s[a]) + '.' if neg else 'משלמים, ולכן pmt במינוס וה-pv כבר יצא בפלוס. אותו מספר.')
        first = False
        if neg: tr.setdefault(a, [(f'={L}5', 'זה עדיין המספר עם המינוס. ערך מוחלט הוא המספר בלי הסימן: ' + f'=-{L}5.')])
        steps.append(dict(cells={a: _s[a]}, note=nt))
    assert [round(val[n], 2) for n, _ in alts] == list(exp), (sid, val)
    act, sup, cmp_, why = WHY8[side]
    win = (max if side == 'get' else min)(alts, key=lambda x: val[x[0]])[0]; rest = [x[0] for x in alts if x[0] != win]
    tok = lambda n: n.split()[-1]
    dec = f'{who or act}, ולכן בוחרים בערך המוחלט {sup}: {val[win]:,.2f} {cmp_}-' + ' ומ-'.join(f'{val[r]:,.2f}' for r in rest) + f'. {win}.'
    _s[f'C{rb}'] = win
    steps.append(dict(cells={f'C{rb}': win}, note=f'<b>הבחירה:</b> {dec} <b>למה {sup}?</b> {why}' + (' ' + extra_why if extra_why else '')))
    inn.setdefault('A1', '')
    inn.pop('A1')
    pick = {f'C{rb}': dict(ok=[tok(win)], no=[tok(r) for r in rest], m=f'{act}: בוחרים בערך המוחלט {sup}. השוו שוב את השורה ״ערך מוחלט״' + (' ואת הסכום של היום' if kn else '') + '.')}
    n = len(cols)
    QX(sid, tag, title, stem, task, _d, _s, widths or {1: [210, 50, 200], 2: [200, 50, 190, 190], 3: [150, 44, 145, 145, 145], 4: [130, 40, 117, 117, 117, 117]}[n], [1], fmt=_f, kicktag=kicktag, qmc=card,
       hints=list(hints) + [f'בסוף: מורידים את הסימן, ושואלים: מקבלים או משלמים? כאן {act}, ולכן בוחרים בערך המוחלט {sup}.'], remind='=PV(C2,C3,C4,C6)', partial=[], traps=tr, inotes=inn, steps=steps,
       done=dec, xtitle=xtitle, pick=pick)
    last = [L for _, L in alts if isinstance(L, str)][-1]
    AUTOKEY[sid] = (f'{last}5', V[f'{last}5'])
    return val, win


def CL(sid, title, h, intro, cases, kick):
    """Short cases: the present values are given, as the sheet shows them, and only the closing is done. cases: dict(l, name, q, side, alts=[(name,
    value as the sheet shows it)], note). The student answers: receiving or paying, what is compared, the higher or the lower, and which one."""
    data = []
    for c in cases:
        act, sup, cmp_, why = WHY8[c['side']]
        A = [(n, abs(v)) for n, v in c['alts']]
        win = (max if c['side'] == 'get' else min)(A, key=lambda x: x[1])
        data.append(dict(side=c['side'], win=[n for n, _ in A].index(win[0]), alts=[dict(n=n, v=f'{v:,.0f}'.replace('-', '−'), a=f'{abs(v):,.0f}') for n, v in c['alts']],
                         why=TX(why), note=TX(c.get('note', ''))))
    if MODE == 'pdf':
        rows = [[f'{c["l"]}. {TX(c["q"])}', '<br>'.join(f'{TX(x["n"])}: <bdi dir="ltr">{x["v"]}</bdi>' for x in d['alts']), WHY8[c['side']][0] + ', ולכן ' + WHY8[c['side']][1],
                 f'<b>{TX(d["alts"][d["win"]]["n"])}</b>: {d["alts"][d["win"]]["a"]}. {d["note"]}'] for c, d in zip(cases, data)]
        S(sid, title, h, '<p>' + TX(intro) + '</p>' + TABLE(['המקרה', 'pv בגיליון', 'מקבלים או משלמים?', 'הבחירה'], rows, cls='tight'), kick=kick); return
    NACT[0] += 1
    pills = ''.join(f'<button class="sf-s"><span class="l">{c["l"]}</span>{TX(c["name"])}<span class="t">{TX(c["q"])}</span></button>' for c in cases)
    S(sid, title, h, f'<div class="sf cl" data-sc="{_html.escape(json.dumps(data, ensure_ascii=False), quote=True)}"><div class="sf-top"><div class="sf-sto">{pills}</div>'
      + f'<div class="sf-acts"><button class="sf-show">{TX("הראו לי")}</button><button class="sf-rst">{TX("מתחילים מחדש")}</button></div></div>'
      + '<div class="sf-qt"></div><div class="cl-g"><div class="cl-t"></div><div class="cl-p"></div></div></div>', kick=kick)
