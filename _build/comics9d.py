# Lesson 9 (29.12.2026, Shay after the lesson: ״the students did not get some of the jokes״). Every comic is now a scene of its own, with no play on words:
# the picture shows what happens to the one who makes the mistake (A), what is right (B), and how it ends (C). A scene is 250 by 250. Original drawings.
_M9, _R9 = ('#f0852d', '#f3c9a5'), ('#12908a', '#e3ad86')
_ln9 = lambda d, c='#33405e', w=3, f='none', x='': f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
_grp = lambda t, s: f'<g transform="{t}">{s}</g>'
_coin = lambda x, y, r=9: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd166" stroke="#a87400" stroke-width="1.6"/><path d="M{x} {y - r * .45:.1f} V{y + r * .45:.1f}" stroke="#a87400" stroke-width="2"/>'
_star9 = lambda x, y, r=7: '<path d="M' + ' L'.join(f'{x + (r if i % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + i * math.pi / 5):.1f} {y + (r if i % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + i * math.pi / 5):.1f}' for i in range(10)) + ' z" fill="#ffd166" stroke="#a87400" stroke-width="1.2"/>'
_floor9 = lambda y=236, a=6, b=244: _ln9(f'M{a} {y} H{b}', '#c9b48a', 2.6)


def _arm9(s, hx, hy, who=_M9, b=9):
    x0 = s * 19; mx, my = (x0 + hx) / 2 + s * b, (41 + hy) / 2 + b * .6
    return _ARM(f'M{x0} 41 Q{mx:.0f} {my:.0f} {hx} {hy}', who[0]) + _hand(hx, hy, who[1])


_LEG9 = {'': '', 'stand': 'M-10 58 L-11 88 M10 58 L11 88|M-11 91 h-9 M11 91 h9', 'walk': 'M-8 58 L-20 88 M8 58 L20 80 L18 90|M-20 91 h12 M18 92 h13', 'run': 'M-8 58 L-28 74 L-42 66 M8 58 L28 70 L26 90|M-43 65 l-3 10 M26 91 h13'}


def _p9(who, x, y, k, mood='smile', arms='', legs='stand', extra='', brow=None, look=0, rot=0, name=True):
    """A whole person: who = 'm' (מהר) or 'r' (רגע). arms: drawn arms (_arm9); extra: anything in the grid of the head."""
    c = _M9 if who == 'm' else _R9
    a, _, b = _LEG9[legs].partition('|')
    lg = (_ln9(a, '#33405e', 10) + _ln9(b, '#7a3f22', 8)) if a else ''
    nm = _tx(0, 51, 'מהר' if who == 'm' else 'רגע', 14, '#fff') if name else ''
    hair = (lg + _HM[0], _HM[1]) if who == 'm' else (lg + _HR[0], _HR[1])
    gl = '' if who == 'm' else '<circle cx="-8" cy="1.5" r="6.4" fill="none" stroke="#33405e" stroke-width="1.3"/><circle cx="8" cy="1.5" r="6.4" fill="none" stroke="#33405e" stroke-width="1.3"/>'
    s = _who(0, 0, 1, hair, c[1], '#3a2416' if who == 'm' else '#4a2616', c[0], nm + gl + arms + extra, mouth=mood, brow={'oh': 3, 'smile': 1}.get(mood, 0) if brow is None else brow, look=look)
    return _grp(f'translate({x} {y}) rotate({rot}) scale({k})', s)


_SIGN9 = lambda s=-1: (_ln9(f'M{s * 41} 34 V-10', '#8d97ad', 4) + _ARM(f'M{s * 19} 41 Q{s * 32} 42 {s * 40} 30', '#12908a') + _hand(s * 41, 28, '#e3ad86')
                       + f'<path d="{_oct(s * 41, -22, 21)}" fill="#d4281e" stroke="#8c1a12" stroke-width="1.6"/>' + _tx(s * 41, -17.5, 'עצור', 13, '#fff'))
_shut = '<ellipse cx="-8" cy="1.500" rx="4.6" ry="5" fill="#f3c9a5"/><ellipse cx="8" cy="1.500" rx="4.6" ry="5" fill="#f3c9a5"/><path d="M-12 2 q4 4 8 0 M4 2 q4 4 8 0" fill="none" stroke="#33241b" stroke-width="1.8" stroke-linecap="round"/>'


def _b9(x, y, lines, tip, fs=19, red=False):
    """A speech bubble as wide as its words. red: it opens with ״רגע!״."""
    L = ([('רגע!', '#c4281e')] if red else []) + list(lines)
    w = max(sum(.33 if c in ' ,.:!?\'1״' else .56 for c in (l[0] if isinstance(l, tuple) else l)) * fs for l in L) + 24
    x, w = round(min(x, 249 - w)), round(w)
    b = re.sub(r'<text[^>]*></text>', '', _bub(x, y, w, [''] * len(L), tip, 9999, fs))      # the words are centred here: _txt moves long lines to the edge of the drawing
    return b + ''.join(_tx(x + w / 2, round(y + 8 + fs * 1.32 * (i + .74), 1), l[0] if isinstance(l, tuple) else l, fs, l[1] if isinstance(l, tuple) else _INK, 800) for i, l in enumerate(L))


def _sack(x, y, s, t, face=''):
    """A money sack; (x, y) the middle of its bottom."""
    return _grp(f'translate({x} {y}) scale({s}) translate(-42 -106)', P_BAG(t) + face)


def _case(x, y, w, h, t, c='#c98f4e', d='#7d4f1f', fs=17):
    return (_ln9(f'M{x + w / 2 - 14} {y} v-9 h28 v9', '#5b3c29', 4.5) + _box(x, y, w, h, c, d, 7, 2.2) + _ln9(f'M{x + 12} {y + 2} v{h - 4} M{x + w - 12} {y + 2} v{h - 4}', d, 1.6)
            + ''.join(_tx(x + w / 2, y + h / 2 + 6 + (i - (len(t) - 1) / 2) * fs * 1.12, l, fs, '#fff') for i, l in enumerate(t)))


def _pig9(x, y, s, extra='', eyes=True):
    e = '<circle cx="54" cy="136" r="3.4" fill="#33241b"/><circle cx="68" cy="136" r="3.4" fill="#33241b"/>' if eyes else _ln9('M49 137 q5 4 9 0 M63 137 q5 4 9 0', '#33241b', 2.4)
    g = ('<path d="M70 192 V216 H84 V200 M124 200 V216 H138 V194" fill="#f7b7c0" stroke="#b05a68" stroke-width="2"/><ellipse cx="104" cy="164" rx="56" ry="40" fill="#f7b7c0" stroke="#b05a68" stroke-width="2"/><path d="M160 158 q16 -4 12 -16 q-8 -6 -10 4" fill="none" stroke="#b05a68" stroke-width="3" stroke-linecap="round"/><path d="M96 126 h22" stroke="#8c3f4d" stroke-width="5" stroke-linecap="round"/>'
         '<path d="M40 122 l4 -16 l14 10 z" fill="#ee95a3" stroke="#b05a68" stroke-width="1.6"/><circle cx="60" cy="142" r="27" fill="#f7b7c0" stroke="#b05a68" stroke-width="2"/><ellipse cx="42" cy="150" rx="10" ry="8" fill="#ee95a3" stroke="#b05a68" stroke-width="1.5"/><circle cx="39" cy="150" r="1.8" fill="#7d3341"/><circle cx="45" cy="150" r="1.8" fill="#7d3341"/>' + e
         + '<path d="M52 160 q8 6 15 -1" fill="none" stroke="#7d3341" stroke-width="2.2" stroke-linecap="round"/>' + extra)
    return _grp(f'translate({x} {y}) scale({s}) translate(-104 -216)', g)


def _debt(x, y, s, mood='smile', label='החוב', extra='', c='#8a63d2'):
    """החוב: a round monster that eats interest. The bigger it is, the more it eats. (x, y): the middle of its feet."""
    m = {'smile': '<path d="M-24 2 Q0 26 24 2 Q0 9 -24 2 z" fill="#3b1220" stroke="#2a0c17" stroke-width="1.5"/><path d="M-15 5 l4 7 l4 -5 z M7 6 l4 6 l4 -7 z" fill="#fff"/>',
         'open': '<path d="M-26 -2 Q-24 28 0 28 Q24 28 26 -2 Q0 6 -26 -2 z" fill="#3b1220" stroke="#2a0c17" stroke-width="1.5"/><path d="M-18 1 l4 8 l5 -7 z M9 2 l5 7 l4 -8 z" fill="#fff"/><path d="M-11 24 Q0 12 11 24 Q0 30 -11 24 z" fill="#e8687c"/>',
         'full': '<path d="M-14 9 Q0 -1 14 9" fill="none" stroke="#2a0c17" stroke-width="3.4" stroke-linecap="round"/><circle cx="-27" cy="6" r="8" fill="#a985e4"/><circle cx="27" cy="6" r="8" fill="#a985e4"/>',
         'sad': '<path d="M-10 11 Q0 3 10 11" fill="none" stroke="#2a0c17" stroke-width="3" stroke-linecap="round"/>'}[mood]
    g = (f'<path d="M-46 40 Q-60 -8 -34 -36 L-32 -58 L-15 -45 Q0 -50 15 -45 L32 -58 L34 -36 Q60 -8 46 40 Q32 50 18 42 Q0 52 -18 42 Q-32 50 -46 40 z" fill="{c}" stroke="#4b2f8f" stroke-width="2.4" stroke-linejoin="round"/>'
         '<circle cx="-13" cy="-18" r="10" fill="#fff" stroke="#4b2f8f" stroke-width="1.4"/><circle cx="13" cy="-18" r="10" fill="#fff" stroke="#4b2f8f" stroke-width="1.4"/><circle cx="-11" cy="-16" r="4.4" fill="#1b1030"/><circle cx="15" cy="-16" r="4.4" fill="#1b1030"/>'
         + m + (_tx(0, 40, label, 16, '#fff') if label else '') + extra)
    return _grp(f'translate({x} {y}) scale({s}) translate(0 -47)', g)


_bowl = lambda x, y, w, t, fs=16: (f'<path d="M{x - w * .42:.0f} {y} Q{x} {y - w * .42:.0f} {x + w * .42:.0f} {y} z" fill="#e9b04c" stroke="#9a6414" stroke-width="1.6"/>'
                                   f'<path d="M{x - w / 2:.0f} {y} H{x + w / 2:.0f} Q{x + w * .4:.0f} {y + w * .42:.0f} {x} {y + w * .42:.0f} Q{x - w * .4:.0f} {y + w * .42:.0f} {x - w / 2:.0f} {y} z" fill="#dbe8ff" stroke="#27447f" stroke-width="2"/>' + _tx(x, y + w * .16 + 6, t, fs, '#1c4a9c'))
_page9 = lambda x, y, t, r=0, w=46, h=52, fs=15: _grp(f'translate({x} {y}) rotate({r})', _box(-w / 2, -h / 2, w, h, '#fff', '#5d667c', 5, 1.8) + f'<path d="M{-w / 2 + 1} {-h / 2 + 12} V{-h / 2 + 5} q0 -4 4 -4 H{w / 2 - 5} q4 0 4 4 V{-h / 2 + 12} z" fill="#c8102e"/>' + ''.join(_tx(0, 8 + (i - (len(t) - 1) / 2) * 16 + 5, l, fs) for i, l in enumerate(t)))
_shoe9 = lambda x, y, s, t, f=1: _grp(f'translate({x} {y}) scale({s * f} {s})', '<path d="M-40 4 Q-42 -26 -20 -26 Q-14 -10 8 -12 Q40 -12 44 4 z" fill="#d4281e" stroke="#7a1711" stroke-width="2"/><path d="M-41 4 H45 V10 H-41 z" fill="#fff" stroke="#7a1711" stroke-width="1.6"/>') + _tx(x + 2 * f * s, y - 1 * s, t, 15 * s ** .5, '#fff')
_flagF = lambda x, y, h, t, c='#c8102e': _ln9(f'M{x} {y} V{y - h}', '#5b3c29', 4) + f'<path d="M{x} {y - h} h46 l-9 11 l9 11 h-46 z" fill="{c}" stroke="#5d0f1a" stroke-width="1.4"/>' + _tx(x + 20, y - h + 16, t, 13.5, '#fff')


def _axis9(ts, y=222):
    return _ln9(f'M8 {y} H240 M240 {y} l-9 -6 M240 {y} l-9 6', _INK, 2.6) + ''.join(_ln9(f'M{x} {y - 6} V{y + 6}', _INK, 2.6) + _tx(x, y + 24, t, 18) for x, t in ts)


def _bed(beard=False):
    b = _box(8, 128, 11, 100, '#a9713a', '#5b3c29', 4) + _box(214, 176, 10, 52, '#a9713a', '#5b3c29', 4) + _box(16, 200, 202, 16, '#e7c897', '#94692f', 3) + '<rect x="22" y="170" width="78" height="32" rx="12" fill="#fff" stroke="#8d97ad" stroke-width="1.8"/>'
    m = _p9('m', 62, 160, .86, 'oh' if beard else 'smile', legs='', extra='' if beard else _shut)
    bl = '<path d="M26 206 Q30 184 62 186 Q130 176 214 190 V212 H26 z" fill="#7fa8e8" stroke="#27447f" stroke-width="2"/><path d="M120 184 V211 M168 186 V211" stroke="#27447f" stroke-width="1.4"/>'
    br = '<path d="M47 168 Q36 206 62 236 Q100 250 142 240 Q96 226 80 168 Q63 184 47 168 z" fill="#e8ecf4" stroke="#8d97ad" stroke-width="2"/><path d="M56 184 Q56 212 80 232 M68 184 Q72 212 100 236" fill="none" stroke="#b9c2d6" stroke-width="1.6"/>' if beard else ''
    return _floor9(232) + b + m + bl + br


def _cat(x, y, s, extra=''):
    return _grp(f'translate({x} {y}) scale({s})', _ln9('M-34 -22 Q-56 -30 -50 -54', '#4a4f5e', 8) + _ln9('M-22 -14 L-34 0 M-12 -12 L-6 0 M16 -14 L30 -2 M24 -18 L42 -10', '#4a4f5e', 7) + '<ellipse cx="0" cy="-24" rx="36" ry="17" fill="#5d6376" stroke="#33384a" stroke-width="1.8"/>'
                '<path d="M24 -54 l4 -16 l11 10 h8 l11 -10 l3 17 z" fill="#5d6376" stroke="#33384a" stroke-width="1.6"/><circle cx="43" cy="-42" r="18" fill="#5d6376" stroke="#33384a" stroke-width="1.8"/><circle cx="37" cy="-46" r="4" fill="#ffe04d"/><circle cx="50" cy="-46" r="4" fill="#ffe04d"/><circle cx="38" cy="-46" r="1.8" fill="#111"/><circle cx="51" cy="-46" r="1.8" fill="#111"/><path d="M41 -39 h6 l-3 3 z" fill="#f7b7c0"/>' + extra)


def _loaf(x, y, w, cuts=(), nums=(), h=34):
    return (f'<path d="M{x} {y} V{y - h * .55:.0f} Q{x + 2} {y - h} {x + 16} {y - h} H{x + w - 16} Q{x + w - 2} {y - h} {x + w} {y - h * .55:.0f} V{y} z" fill="#d99a4e" stroke="#7d4f1f" stroke-width="2"/>'
            + ''.join(_ln9(f'M{x + c} {y - h - 5} V{y + 4}', '#d4281e', 3, x='stroke-dasharray="6 5"') for c in cuts) + ''.join(_tx(x + c, y - h / 2 + 6, t, 17, '#5b2c00') for c, t in nums))


_knife = lambda x, y, r=0: _grp(f'translate({x} {y}) rotate({r})', '<path d="M-4 0 L-5 -44 Q8 -30 5 0 z" fill="#dfe4f0" stroke="#5d667c" stroke-width="1.4"/><rect x="-4.500" y="0" width="10" height="17" rx="4" fill="#5b3c29"/>')
_table9 = lambda y=206, a=20, b=230: _box(a, y, b - a, 9, '#e2b071', '#8a5a2b', 3) + _ln9(f'M{a + 16} {y + 10} V240 M{b - 16} {y + 10} V240', '#8a5a2b', 6)


def _gift(x, y, w, h, t, c, d):
    return (_box(x, y, w, h, c, d, 4, 2) + _ln9(f'M{x + w / 2} {y} q-15 -17 -17 -4 q2 7 17 4 q15 -17 17 -4 q-2 7 -17 4', d, 2.6)
            + ''.join(_tx(x + w / 2, y + h / 2 + 5 + (i - (len(t) - 1) / 2) * 17, l, 15.5, '#fff') for i, l in enumerate(t)))


_conf = lambda pts: ''.join(f'<rect x="{x}" y="{y}" width="7" height="4" rx="1" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, r, c in pts)

SC9 = {
    # ---- the stall: the value stands one period before the first payment
    'rent': (lambda: _axis9(((70, '24'), (200, '25'))) + _p9('m', 200, 139, .82, 'smile', _arm9(-1, -36, 12) + _arm9(1, 36, 12)) + _sack(204, 104, .5, '6,000') + _ln9('M188 44 v-16 M204 40 v-22 M220 44 v-16', '#8d97ad', 3) + _b9(3, 24, ['התשלום הראשון', 'ב-25. אעמוד שם!'], (168, 140), 18),
             lambda: _axis9(((70, '24'), (180, '25'))) + _p9('r', 74, 146, .8, 'smile', _SIGN9()) + _ln9('M206 214 H228 M206 220 H226', '#33405e', 9) + _ln9('M230 206 v10 M229 214 v8', '#7a3f22', 8) + _ln9('M152 216 L128 206', '#f0852d', 8) + _hand(127, 205, '#f3c9a5') + _ln9('M127 205 V176', '#8a5a2b', 2.4) + '<path d="M127 176 h22 v14 h-22 z" fill="#fff" stroke="#5d667c" stroke-width="1.4"/>'
             + _sack(180, 222, .84, '6,000') + _star9(146, 126) + _star9(182, 118, 8) + _star9(216, 128) + _b9(3, 2, ['עומדים תקופה אחת', 'לפני התשלום: ב-24.'], (76, 118), red=True),
             lambda: _ln9('M4 232 H246', '#8d97ad', 4) + _box(-2, 118, 112, 92, '#4a78d0', '#27447f', 9, 2.4) + _box(18, 132, 72, 48, '#dff0ff', '#27447f', 6, 2) + _grp('translate(54 160) scale(.66)', _who(0, 0, 1, _HM, '#f3c9a5', '#3a2416', '#f0852d', look=2)) + _box(-2, 180, 112, 30, '#4a78d0', '#27447f', 2, 0) + '<circle cx="28" cy="218" r="13" fill="#33405e"/><circle cx="84" cy="218" r="13" fill="#33405e"/>' + _wind(120, 140)
             + _case(144, 172, 98, 56, ['השווי', 'של שלב 1'], fs=16) + _drop(170, 160) + _b9(70, 24, ['חכה! שכחת אותי!', 'אני ה-fv של שלב 2.'], (196, 158))),
    # ---- the hotel: a stretch without receipts still takes time
    'gap': (lambda: _bed() + _box(148, 104, 94, 52, '#fff3b0', '#8a6a00', 6, 2) + _tx(195, 126, 'המלון סגור', 16) + _tx(195, 146, 'לשיפוץ', 16) + _tx(104, 150, 'z', 20, '#4a78d0') + _tx(118, 134, 'Z', 26, '#4a78d0') + _b9(3, 4, ['אין תקבולים?', 'אז גם הזמן עצר!'], (60, 130)),
            lambda: _bed(True) + _p9('r', 200, 150, .72, 'smile', _arm9(-1, -40, 8, _R9), legs='') + _page9(140, 158, ['שנתיים', 'עברו!'], -6, 56, 54, 14.5) + _b9(40, 2, ['בלי תקבול: pmt 0.', 'הזמן עבר: nper 2.'], (196, 122), red=True),
            lambda: _floor9() + _page9(74, 178, ['שנה', '4'], -14) + _page9(176, 178, ['שנה', '5'], 14) + _p9('m', 125, 148, .92, 'sly', _arm9(-1, -40, 34) + _arm9(1, 40, 34), look=3, brow=2) + _b9(20, 8, ['שנים 4 ו-5?', 'אילו שנים? לא ראיתי.'], (125, 118))),
    # ---- three rents: dividing a yearly effective rate
    'three': (lambda: _p9('m', 176, 142, .9, 'smile', _arm9(-1, -36, 26), legs='') + _knife(144, 164, -14) + _table9() + '<path d="M36 204 V168 Q80 154 124 168 V204 Q80 216 36 204 z" fill="#f7d9a8" stroke="#94692f" stroke-width="2"/><ellipse cx="80" cy="168" rx="44" ry="13" fill="#ffc7d6" stroke="#b05a68" stroke-width="2"/>' + _ln9('M80 168 L80 155 M80 168 L102 157 M80 168 L122 165 M80 168 L118 175 M80 168 L96 180 M80 168 V181 M80 168 L62 180 M80 168 L42 175 M80 168 L38 165 M80 168 L58 157', '#b05a68', 1.4) + _tx(80, 200, '6%', 20, '#7d3341') + _b9(4, 6, ['6% לשנה, 12 חודשים.', 'חותכים ל-12 שווים!'], (166, 112)),
              lambda: _p9('m', 186, 136, .72, 'oh', legs='', extra=_drop(-26, -10)) + '<path d="M108 196 Q96 158 130 160 Q150 146 182 152 Q222 146 238 164 Q250 180 240 198 z" fill="#ffc7d6" stroke="#b05a68" stroke-width="2"/>' + _tx(176, 182, '6.17%', 21, '#7d3341') + _box(112, 192, 126, 44, '#c98f4e', '#7d4f1f', 4, 2.2) + _tx(175, 221, 'קופסה של 6%', 16, '#fff') + _grp('rotate(-9 176 152)', _box(108, 143, 134, 12, '#e2b071', '#7d4f1f', 3, 2)) + _hand(142, 146, '#f3c9a5') + _hand(222, 136, '#f3c9a5')
              + _floor9() + _p9('r', 48, 154, .82, 'smile', _arm9(1, 44, 24, _R9)) + _b9(3, 2, ['0.5% בכל חודש הם', '6.17% בשנה, ולא 6%.'], (52, 126), red=True),
              lambda: _table9(212) + _p9('m', 122, 156, 1.0, 'smile', _arm9(1, 21, 21), legs='', extra='<circle cx="-12" cy="16" r="2.6" fill="#ffc7d6"/><circle cx="11" cy="20" r="2.4" fill="#ffc7d6"/><circle cx="4" cy="23" r="2" fill="#ffc7d6"/>') + '<path d="M148 176 l34 -9 l3 17 z" fill="#ffc7d6" stroke="#b05a68" stroke-width="1.8"/>' + _tx(204, 200, '0.17%', 19, '#7d3341') + _b9(14, 12, ['נשאר עודף של 0.17%?', 'אני מטפל בזה.'], (122, 126))),
    # ---- the fund: the amount did not change, the rate did
    'rchg': (lambda: '<path d="M0 214 H140 V250 H0 z M206 214 H250 V250 H206 z" fill="#e7c897" stroke="#94692f" stroke-width="2"/><path d="M141 216 H205 V250 H141 z" fill="#2b2f3d"/>' + _tx(70, 239, '4%', 21, '#1c4a9c') + _tx(228, 239, '6%', 21, '#c4281e') + _p9('m', 92, 133, .84, 'smile', _arm9(-1, 4, 30) + _arm9(1, 28, 30), 'walk', '<path d="M-2 18 L34 14 L36 38 L0 42 z" fill="#fff" stroke="#5d667c" stroke-width="1.6"/>' + _ln9('M5 24 L29 21 M6 30 L30 27 M6 36 L30 33', '#5b3be0', 2)) + _b9(3, 6, ['10,000 בכל שנה.', 'ישר קדימה, בלי לעצור!'], (92, 106)),
             lambda: '<path d="M0 214 H140 V250 H0 z M206 214 H250 V250 H206 z" fill="#e7c897" stroke="#94692f" stroke-width="2"/><path d="M141 216 H205 V250 H141 z" fill="#2b2f3d"/>' + _tx(70, 239, '4%', 21, '#1c4a9c') + _tx(228, 239, '6%', 21, '#c4281e') + _ln9('M162 236 L156 186 M184 236 L192 182', '#33405e', 13) + _ln9('M156 184 L144 176 M192 180 L206 174', '#7a3f22', 11) + _ln9('M172 168 v-14 M150 164 l-6 -10 M198 160 l7 -10', '#8d97ad', 3) + _p9('r', 78, 136, .82, 'smile', _SIGN9()) + _b9(3, 2, ['הסכום לא השתנה.', 'הריבית כן: עוצרים!'], (80, 108), red=True),
             lambda: _floor9() + _p9('m', 104, 150, .92, 'flat', _arm9(-1, -30, 40) + _ln9('M40 34 V-8', '#8d97ad', 4) + _arm9(1, 40, 28) + f'<path d="{_oct(40, -22, 21)}" fill="#d4281e" stroke="#8c1a12" stroke-width="1.6"/>' + _tx(40, -17.5, 'עצור', 13, '#fff'), extra='<path d="M-19 -9 Q0 -19 19 -9 L18 -1 Q0 -11 -18 -1 z" fill="#fff" stroke="#8d97ad" stroke-width="1.2"/><path d="M8 -14 h8 M12 -18 v8" stroke="#d4281e" stroke-width="2.6"/>') + _b9(20, 8, ['מעכשיו אני בודק', 'גם את הריבית.'], (104, 118))),
    # ---- the monthly pension: a rate of another stage
    'mchg': (lambda: _floor9() + _p9('m', 125, 134, .84, 'smile', _arm9(-1, -34, 22) + _arm9(1, 34, 22)) + _shoe9(76, 224, 1.12, '7%', -1) + _shoe9(174, 224, 1.12, '7%') + _b9(12, 6, ['לקחתי את הנעליים של', 'שלב 1. בטח מתאימות!'], (125, 106)),
             lambda: _floor9() + _p9('m', 128, 214, .66, 'oh', _arm9(-1, -30, 8), '', rot=-84) + _ln9('M168 214 H186 M168 224 H186', '#33405e', 9) + _grp('rotate(-82 200 214)', _shoe9(200, 214, .9, '')) + _grp('rotate(-60 226 196)', _shoe9(226, 196, .9, '')) + _tx(206, 158, '7%', 20, '#c4281e') + _star9(98, 184) + _star9(122, 172, 6) + _p9('r', 52, 142, .8, 'smile', _arm9(1, 40, 14, _R9)) + _shoe9(98, 150, .5, '') + _tx(100, 136, '5%', 17, '#0f7a6e') + _b9(3, 2, ['ב-C2 יש 7%, של שלב 1.', 'בשלב 2 צריך 5%.'], (54, 114), red=True),
             lambda: _floor9() + _p9('m', 86, 144, .88, 'smile', _arm9(-1, -32, 4) + _arm9(1, 32, 4)) + _shoe9(70, 230, .42, '', -1) + _shoe9(102, 230, .42, '') + '<path d="M158 176 H236 L228 236 H166 z" fill="#c3cad6" stroke="#5d667c" stroke-width="2.2"/>' + _ln9('M152 176 H242', '#5d667c', 5) + _grp('rotate(-70 184 158)', _shoe9(184, 158, .8, '')) + _grp('rotate(-104 214 158)', _shoe9(214, 158, .8, '')) + _tx(197, 212, 'של C2', 17, '#33405e') + _b9(14, 8, ['סוף סוף המידה שלי.', '5%, בעמודה שלי!'], (86, 114))),
    # ---- the car park: two stops, three stages
    'lrc': (lambda: _p9('m', 128, 140, .88, 'smile', _arm9(-1, -34, 20) + _arm9(1, 30, 36), legs='') + _knife(98, 158, -10) + _table9() + _loaf(44, 206, 162, (54, 108)) + _b9(12, 6, ['חתכתי פעמיים.', 'יש שני חלקים!'], (128, 110)),
            lambda: _floor9() + _table9(196, 10, 132) + _loaf(20, 196, 48, (), ((24, '1'),)) + _loaf(76, 196, 48, (), ((24, '2'),)) + _p9('r', 72, 132, .72, 'smile', _arm9(1, 40, 20, _R9), legs='') + _table9(196, 10, 132).split('<path')[0] + _loaf(20, 196, 48, (), ((24, '1'),)) + _loaf(76, 196, 48, (), ((24, '2'),)) + _cat(182, 236, .92, _grp('translate(40 -22)', _loaf(-24, 6, 48, (), ((24, '3'),), 26))) + _wind(130, 212) + _b9(3, 2, ['2 חיתוכים, 3 חלקים!', 'תשאל את החתול.'], (74, 104), red=True),
            lambda: _floor9() + _table9(196, 10, 128) + _loaf(20, 196, 44, (), ((22, '1'),)) + _loaf(72, 196, 44, (), ((22, '2'),)) + '<ellipse cx="190" cy="212" rx="34" ry="24" fill="#5d6376" stroke="#33384a" stroke-width="1.8"/><path d="M168 172 l3 -18 l12 11 h14 l12 -11 l3 18 z" fill="#5d6376" stroke="#33384a" stroke-width="1.6"/><circle cx="190" cy="178" r="20" fill="#5d6376" stroke="#33384a" stroke-width="1.8"/>' + _ln9('M179 175 q4 4 8 0 M193 175 q4 4 8 0', '#ffe04d', 2.6) + _ln9('M184 187 q6 5 12 0', '#111', 2.2) + _ln9('M222 224 Q246 220 238 196', '#4a4f5e', 8) + ''.join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#d99a4e"/>' for x, y in ((160, 232), (172, 228), (150, 226), (205, 190))) + _loaf(150, 238, 40, (), ((20, '4'),), 30) + _b9(20, 26, ['nper של 4? תודה,', 'קיבלתי עוד פרוסה!'], (190, 150))),
    # ---- the estate: the last receipt holds an ordinary one
    'all': (lambda: _floor9() + _case(8, 186, 84, 48, ['pmt', '15,000'], '#4a78d0', '#27447f', 15.5) + _p9('m', 178, 126, .78, 'smile', legs='') + _sack(178, 214, .7, '40,000') + _hand(150, 158, '#f3c9a5') + _hand(206, 158, '#f3c9a5') + _case(130, 204, 98, 32, ['fv']) + _b9(3, 4, ['בסוף מקבלים 40,000.', 'הכול נכנס ל-fv, בכוח!'], (170, 104)),
            lambda: _floor9() + _case(6, 186, 84, 48, ['pmt', '15,000'], '#4a78d0', '#27447f', 15.5) + _p9('r', 62, 130, .72, 'smile', _arm9(-1, -22, 58, _R9), legs='') + _case(6, 186, 84, 48, ['pmt', '15,000'], '#4a78d0', '#27447f', 15.5) + _case(134, 206, 98, 30, ['fv']) + _grp('rotate(-28 134 204)', _box(134, 190, 98, 12, '#c98f4e', '#7d4f1f', 4, 2)) + _coin(150, 168) + _coin(206, 146) + _coin(232, 176) + _coin(186, 176) + _coin(222, 122, 8) + _p9('m', 186, 146, .58, 'oh', _arm9(-1, -34, 8) + _arm9(1, 34, 8), legs='') + _ln9('M126 190 l-12 -8 M238 194 l9 -6', '#d4281e', 3.4)
            + _b9(3, 2, ['15,000 כבר ב-pmt.', 'ל-fv נשארו 25,000.'], (64, 104), red=True),
            lambda: '<path d="M0 226 Q30 218 62 226 T124 226 T186 226 T250 226 V250 H0 z" fill="#8fc7ff" stroke="#3b7fc4" stroke-width="2"/>' + _p9('m', 118, 142, .92, 'smile', _arm9(-1, -40, 26) + _arm9(1, 36, 14), extra='<path d="M-16 -6 h13 v8 q-6 5 -13 0 z M3 -6 h13 v8 q-6 5 -13 0 z" fill="#1b2433"/><path d="M-4 -4 h8" stroke="#1b2433" stroke-width="2.4"/>') + '<ellipse cx="118" cy="204" rx="56" ry="19" fill="#ffd166" stroke="#a87400" stroke-width="2.2"/><circle cx="182" cy="176" r="17" fill="#ffd166" stroke="#a87400" stroke-width="2.2"/><circle cx="187" cy="172" r="2.8" fill="#111"/><path d="M197 176 l14 4 l-13 6 z" fill="#f0852d" stroke="#a3541a" stroke-width="1.4"/>' + _b9(22, 10, ['145,000 מול 100,000?', 'קל. אני כבר ארוז!'], (118, 112))),
    # ---- Amit: the fund goes on earning while it pays
    'dw1': (lambda: _floor9() + _ln9('M14 236 V150 M146 236 V150', '#7d4f1f', 7) + _pig9(80, 214, .62, '<path d="M36 128 Q60 120 86 130 L84 144 Q60 136 38 142 z" fill="#5b3be0" stroke="#3a219f" stroke-width="1.6"/>', False) + _ln9('M14 158 Q80 250 146 158', '#c8102e', 5) + '<path d="M22 180 Q80 248 138 180 Q80 222 22 180 z" fill="#ff9e9e" stroke="#c8102e" stroke-width="1.6"/>' + _tx(98, 140, 'zZ', 22, '#4a78d0') + _p9('m', 202, 148, .86, 'smile', _arm9(-1, -34, 18)) + _b9(3, 6, ['הקופה יצאה לפנסיה.', 'מחלקים ב-720, וזהו.'], (196, 118)),
            lambda: _floor9() + _p9('r', 212, 148, .82, 'smile', _SIGN9(-1)) + _pig9(100, 232, .66, '<path d="M34 122 Q36 96 62 96 Q88 98 88 122 z" fill="#ffd166" stroke="#a87400" stroke-width="2"/><path d="M28 122 H94" stroke="#a87400" stroke-width="5" stroke-linecap="round"/>' + _drop(98, 104) + _drop(112, 98)) + '<path d="M4 176 H56 L48 206 H14 z" fill="#8d97ad" stroke="#4a5266" stroke-width="2"/><circle cx="22" cy="222" r="12" fill="#33405e"/><circle cx="22" cy="222" r="4" fill="#fff"/>' + _ln9('M50 194 L72 196', '#4a5266', 4) + ''.join(_coin(x, y, 8) for x, y in ((14, 170), (30, 166), (46, 170), (22, 156), (38, 154))) + _b9(20, 2, ['עמית בפנסיה,', 'הקופה עדיין עובדת!'], (208, 120), red=True),
            lambda: _floor9() + _pig9(132, 232, .86, '<path d="M34 122 Q36 96 62 96 Q88 98 88 122 z" fill="#ffd166" stroke="#a87400" stroke-width="2"/><path d="M28 122 H94" stroke="#a87400" stroke-width="5" stroke-linecap="round"/>' + _drop(98, 104)) + _b9(30, 26, ['ומתי אני', 'יוצאת לפנסיה?'], (86, 146))),
    # ---- Amit changes track: start from what is known
    'dw2': (lambda: _floor9() + _p9('m', 125, 156, .84, 'smile', _arm9(-1, -40, -16) + _arm9(1, 40, -16)) + '<path d="M26 140 L125 98 L224 140 z" fill="#c4421f" stroke="#7a2410" stroke-width="2.4" stroke-linejoin="round"/>' + _tx(125, 132, 'הקצבה: ?', 18, '#fff') + _b9(8, 4, ['מתחילים מהסוף.', 'קודם בונים את הגג!'], (125, 96)),
            lambda: _floor9() + _p9('m', 186, 158, .8, 'oh') + '<path d="M118 178 L186 142 L250 178 z" fill="#c4421f" stroke="#7a2410" stroke-width="2.4" stroke-linejoin="round"/>' + _grp('translate(186 148) scale(.8)', _HM[1]) + _star9(150, 132) + _star9(224, 134) + _box(6, 186, 60, 50, '#e7c897', '#94692f', 2, 2) + _tx(36, 207, 'הפקדות', 14.5, '#5b3c29') + _tx(36, 225, '1,000', 15, '#5b3c29') + _p9('r', 92, 148, .78, 'smile', _arm9(-1, -34, 46, _R9)) + _b9(3, 2, ['קודם הקירות, מה שידוע:', 'ההפקדות, מגיל 20.'], (92, 120), 18.5, red=True),
            lambda: _table9(206, 120, 240) + '<path d="M150 204 V160 H212 V204 z" fill="#1b2433" stroke="#000" stroke-width="1.6"/>' + _ln9('M138 160 H224', '#1b2433', 7) + _ln9('M150 172 H212', '#c8102e', 6) + _p9('m', 70, 152, .9, 'oh', _arm9(1, 44, 14) + _ln9('M44 14 L76 -2', '#33405e', 4) + _ln9('M70 1 L78 -3', '#fff', 4) + _arm9(-1, -34, 8)) + _star9(160, 134, 8) + _star9(196, 126, 9) + _star9(226, 142, 6) + _floor9() + _b9(10, 4, ['כתבתי pv של 0.', '25 שנים נעלמו!'], (72, 122))),
    # ---- retiring seven years later: three things change
    'dw3': (lambda: _floor9() + _gift(6, 160, 70, 76, ['?'], '#4a78d0', '#1c4a9c') + _gift(178, 160, 68, 76, ['?'], '#25a65f', '#0c6b39') + _p9('m', 126, 144, .88, 'smile', _arm9(-1, -22, 58) + _arm9(1, 22, 58)) + _gift(94, 176, 66, 44, ['84', 'הפקדות'], '#e0523a', '#8c2413') + _b9(14, 6, ['עוד 7 שנות עבודה?', '84 הפקדות. זה הכול!'], (126, 114)),
            lambda: _floor9() + _p9('r', 44, 148, .8, 'smile', _arm9(1, 42, 20, _R9)) + _grp('translate(158 224) rotate(-8) scale(.7)', _who(0, 0, 1, _HM, '#f3c9a5', '#3a2416', '#f0852d', mouth='oh', brow=3)) + _box(100, 176, 144, 31, '#e0523a', '#8c2413', 4, 2) + _tx(172, 197, '84 הפקדות', 16, '#fff') + _box(106, 145, 136, 31, '#25a65f', '#0c6b39', 4, 2) + _tx(174, 166, 'עוד 7 שנות תשואה', 14.5, '#fff') + _gift(102, 114, 136, 31, ['84 קצבאות פחות'], '#4a78d0', '#1c4a9c') + _b9(3, 2, ['פתחת קופסה אחת', 'מתוך שלוש!'], (46, 120), red=True),
            lambda: _floor9() + _p9('m', 125, 158, .82, 'oh', _arm9(-1, -40, 12) + _arm9(1, 40, 12), look=-2) + ''.join(f'<circle cx="{x}" cy="{y}" r="27" fill="{c}" stroke="#33405e" stroke-width="2"/>' + _tx(x, y + 5, t, 13.5, '#fff') for x, y, c, t in ((44, 134, '#e0523a', 'הפקדות'), (125, 96, '#4a78d0', 'קצבאות'), (206, 134, '#25a65f', 'תשואה'))) + _b9(48, 6, ['שלושה, בבת אחת!'], (120, 66))),
    # ---- Jonathan: the target stands at the end
    'dw4': (lambda: _ln9('M4 236 H246', '#c4421f', 4) + _flagF(26, 234, 74, 'סיום') + _p9('m', 128, 148, .88, 'smile', _arm9(-1, -34, 6) + _arm9(1, 38, 2)) + '<path d="M150 124 h26 v12 q0 12 -13 14 q-13 -2 -13 -14 z" fill="#ffd166" stroke="#a87400" stroke-width="2"/><path d="M163 150 v6 M154 158 h18" stroke="#a87400" stroke-width="4" stroke-linecap="round"/>' + _tx(212, 214, 'גיל 30', 18) + _tx(212, 194, 'זינוק', 18, '#c4421f') + _b9(8, 4, ['הזזתי את קו הסיום', 'לזינוק. ניצחתי!'], (128, 118)),
            lambda: '<path d="M4 236 H120 Q200 232 178 206 Q160 188 216 178" fill="none" stroke="#c9b48a" stroke-width="13" stroke-linecap="round"/><path d="M4 236 H120 Q200 232 178 206 Q160 188 216 178" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="8 8"/>' + _flagF(210, 176, 52, 'fv') .replace('h46', 'h34').replace('h-46', 'h-34').replace(f'x="{230}"', 'x="225"') + _tx(214, 200, 'גיל 67', 15) + _p9('m', 118, 164, .68, 'oh', _arm9(-1, -30, 28) + _arm9(1, 32, 24), 'run', _drop(-28, -12) + _drop(-34, 6)) + _p9('r', 38, 148, .8, 'smile', _arm9(1, 34, 10, _R9)) + _b9(3, 2, ['היעד מחכה בסוף: fv.', 'עוד 37 שנה לרוץ.'], (40, 120), red=True),
            lambda: _floor9() + _flagF(196, 234, 96, 'fv') + _p9('m', 112, 148, .9, 'smile', _arm9(-1, -38, 2) + _arm9(1, 38, 2), extra='<path d="M-15 10 Q-20 46 0 62 Q20 46 15 10 Q0 24 -15 10 z" fill="#e8ecf4" stroke="#8d97ad" stroke-width="1.6"/><path d="M-7 14 Q0 18 7 14" fill="none" stroke="#8c2f2a" stroke-width="2"/>') + _ln9('M40 194 Q112 214 190 192', '#c8102e', 7) + _conf(((36, 120, 20, '#5b3be0'), (60, 104, -30, '#25a65f'), (170, 110, 40, '#f0852d'), (150, 128, -20, '#c8102e'), (30, 150, 60, '#ffd166'), (212, 118, 15, '#4a78d0'))) + _b9(20, 6, ['גיל 67. הגעתי ליעד!', 'לקח רק 37 שנה.'], (112, 116))),
    # ---- the loan: the debt eats interest by its size
    'spz': (lambda: _floor9() + _debt(66, 234, .82, 'full') + _bowl(156, 192, 74, '3,000', 17) + _p9('m', 210, 146, .84, 'smile', _arm9(-1, -36, 40)) + _b9(3, 6, ['בשנה 1 הוא אכל 3,000.', 'הנה, שוב 3,000!'], (206, 118)),
            lambda: _floor9() + _debt(84, 234, .74, 'smile') + _bowl(154, 200, 64, '2,467.81', 13.5) + _p9('r', 212, 148, .82, 'smile', _SIGN9(-1)) + _b9(8, 2, ['החוב כבר קטן יותר,', 'ולכן הוא אוכל פחות.'], (208, 120), red=True),
            lambda: _floor9(150, 4, 470) + ''.join(_debt(x, 150, s, m, l) for x, s, m, l in ((52, .98, 'open', 'שנה 1'), (158, .82, 'open', 'שנה 2'), (246, .66, 'open', 'שנה 3'), (318, .5, 'smile', 'שנה 4'), (374, .34, 'smile', ''))) + _bub(398, 30, 74, [('ביי!', '#c4281e')], (382, 122), 480, 21)),
}


def C_LOAN():
    """Part 5: the money comes with a companion. The debt eats interest by its size, and this is the whole Spitzer schedule."""
    W, Hh = 560, 400; T = _lib._txt
    desk = '<path d="M14 300 H214 V384 H14 z" fill="#c98f4e" stroke="#8a5a2b" stroke-width="2"/><path d="M6 290 H222 V304 H6 z" fill="#e2b071" stroke="#8a5a2b" stroke-width="1.6"/><rect x="52" y="318" width="124" height="38" rx="7" fill="#1b2d55"/>' + T(114, 345, 'הבנק', 23, W, fill='#fff', weight=900)
    clerk = _who(106, 206, 1.7, _SHORT(_dk), '#e8b48f', _dk, '#33405e', '<path d="M-4 27 L0 33 L4 27 L2 50 L0 54 L-2 50 z" fill="#c8102e"/>', mouth='sly')
    bag = '<path d="M14 47 Q26 52 24 62" fill="none" stroke="#f0a040" stroke-width="8" stroke-linecap="round"/><path d="M10 62 Q0 84 10 94 H40 Q50 84 40 62 z" fill="#d9b27c" stroke="#94692f" stroke-width="1.5"/>' + _hand(24, 62) + '<path d="M-14 47 Q-30 50 -40 58" fill="none" stroke="#f0a040" stroke-width="8" stroke-linecap="round"/>' + _hand(-41, 59)
    man = _who(470, 226, 1.7, _CURL('#7a4a26'), '#f6d2b8', '#46301f', '#f0a040', bag, mouth='oh', brow=3, look=-2)
    return _cm(W, Hh, 'קריקטורה: פקיד הבנק נותן 50,000, ואיתם את החוב: מפלצת קטנה שאוכלת 6% מהגודל שלה בכל שנה',
               [_ck(_floor(W, 388) + desk, 800), _ck(clerk, 1200), _ck(man + T(512, 364, '50,000', 17, W, fill='#5b3c29', weight=900), 1400), _ck(_bub(6, 22, 226, ['הנה 50,000 היום.', ('והחוב בא איתם.', _RED)], (108, 150), W, 23)),
                _ck(_ln9('M400 326 Q370 352 336 336', '#5b3c29', 4) + _debt(300, 386, 1.12, 'open'), 1300), _ck(_bub(246, 96, 226, ['אני אוכל ריבית:', ('6% ממה שחייבים.', _RED)], (300, 268), W, 22))])
