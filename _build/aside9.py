# Lesson 9 (29.12.2026): illustrations that the pencil draws inside the ordinary slides, each one just before the sentence that it carries.
def AS9(svg, n10=0, style='', cls=''):
    """The drawing over a free part of its slide; n10: its click (between the others). The printed summary stays without it."""
    if MODE == 'pdf': return ''
    return f'<div class="{"st " if n10 else ""}as9 {cls}"' + (f' data-n="{n10}"' if n10 else '') + f' style="{style}">{svg}</div>'


def A_DUO():
    """The route: the two companions of the lesson."""
    W, Hh = 290, 184
    return _cm(W, Hh, 'איור: מהר טועה, רגע עוצרת עם תמרור', [_ck(_mahar(72, 112, 1.12), 1500), _ck(_bub(4, 2, 128, ['קל! 336,000.'], (72, 68), W, 17), 600),
                                                       _ck(_rega(218, 114, 1.12, -1), 1600), _ck(_bub(158, 2, 128, ['רגע! מתי?'], (222, 70), W, 18), 600)], .8)


def _runner(x, y, k, c, num, hair):
    """A runner to the left, with the number of the stage."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M6 30 L26 44 L40 36" fill="none" stroke="#e8b48f" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-2 30 L-14 46 L-30 48" fill="none" stroke="#e8b48f" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-30 48 l-8 -4 M40 36 l5 -6" stroke="#33405e" stroke-width="6" stroke-linecap="round"/><path d="M-8 4 Q6 -2 12 8 L10 32 H-8 z" fill="{c}" stroke="#5d667c" stroke-width="1.4"/>{_tx(1, 23, num, 15, "#fff")}'
            f'<circle cx="-4" cy="-12" r="12" fill="#f3c9a5" stroke="#b97f5a" stroke-width="1.3"/><path d="M-13 -20 Q-4 -30 8 -20 L18 -22 L9 -13 L14 -8 Q2 -14 -13 -20 z" fill="{hair}"/><circle cx="-10" cy="-13" r="1.8" fill="#33241b"/><path d="M-13 -6 q4 3 7 0" fill="none" stroke="#8c2f2a" stroke-width="1.800" stroke-linecap="round"/></g>')


def A_RELAY():
    """Between the stages: the pv is the baton, and its sign turns over on the way."""
    T, W, Hh = _lib._txt, 1100, 206
    box = lambda x, k, col: (f'<rect x="{x}" y="6" width="236" height="56" rx="10" fill="#fff" stroke="#6d4df2" stroke-width="2"/>' + T(x + 118, 31, f'שלב {k}', 19, W, fill='#4b32b8', weight=800) + T(x + 118, 54, f'עמודה {col}', 17, W, fill='#4f586e', weight=700))
    def hand(a, f1, f2, c1, c2, n1, n2, lab):
        """a: the middle of the passage; the runner of stage n1 comes from the right."""
        arm = lambda x1, y1, x2, y2, c: f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="8" stroke-linecap="round" fill="none"/>'
        return (_runner(a + 62, 112, 1.25, c1, n1, f1) + _runner(a - 66, 112, 1.25, c2, n2, f2) + arm(a + 54, 124, a + 16, 118, '#e8b48f') + arm(a - 56, 124, a - 20, 118, '#e8b48f')
                + f'<rect x="{a - 22}" y="{108}" width="42" height="12" rx="6" fill="#ffd166" stroke="#8a5a00" stroke-width="1.8"/>'
                + f'<path d="M{a + 74} 34 H{a - 66}" stroke="#6d4df2" stroke-width="3" fill="none"/><path d="M{a - 76} 34 l14 -7 v14 z" fill="#6d4df2"/>' + T(a, 24, lab, 19, W, fill='#b8391f', weight=800) + T(a, 58, 'pv הופך ל-fv', 16.5, W, fill='#4f586e', weight=700))
    track = '<path d="M20 182 H1078" stroke="#1b2d55" stroke-width="3" fill="none"/><path d="M1092 182 l-15 -7 v14 z" fill="#1b2d55"/>' + T(34, 203, 'היום', 17, W, weight=800) + T(1050, 203, 'הסוף', 17, W, weight=800)
    return _cm(W, Hh, 'איור: מרוץ שליחים. הרץ של שלב 1 מעביר את ה-pv לרץ של שלב 2, והוא לרץ של שלב 3', [
        _ck(box(836, 1, 'C') + box(432, 2, 'D') + box(28, 3, 'E') + track, 1200), _ck(hand(752, '#3a2416', '#7a3f22', CS9[0], CS9[1], '1', '2', '=-C5'), 2400), _ck(hand(348, '#7a3f22', '#c98f4e', CS9[1], CS9[2], '2', '3', '=-D5'), 2400)], .8)


CS9 = ['#5b3be0', '#0f7a6e', '#c4421f']


def A_LADDER():
    W, Hh = 372, 172
    jump = '<path d="M20 60 Q60 8 118 34" fill="none" stroke="#f0852d" stroke-width="3" stroke-dasharray="7 7" stroke-linecap="round"/>'
    return _cm(W, Hh, 'איור: מהר רוצה לקפוץ ישר למדרגה 7. רגע: קודם 1 ו-2', [_ck(_mahar(120, 110, 1.0, 'smile', 'up'), 1300), _ck(_bub(4, 2, 158, ['קופצים ישר ל-7!'], (112, 74), W, 18), 700),
                                                                        _ck(_rega(308, 112, 1.0, -1), 1300), _ck(_bub(190, 2, 178, ['רגע! קודם 1 ו-2.'], (308, 76), W, 18), 700)], .7)


def A_PIG():
    """The balance: the fund keeps working while it pays."""
    W, Hh = 210, 232
    pig = ('<ellipse cx="104" cy="164" rx="56" ry="40" fill="#f7b7c0" stroke="#b05a68" stroke-width="2"/><path d="M70 196 V216 H84 V200 M124 200 V216 H138 V194" fill="#f7b7c0" stroke="#b05a68" stroke-width="2"/><path d="M160 158 q16 -4 12 -16 q-8 -6 -10 4" fill="none" stroke="#b05a68" stroke-width="3" stroke-linecap="round"/>'
           '<circle cx="60" cy="142" r="27" fill="#f7b7c0" stroke="#b05a68" stroke-width="2"/><ellipse cx="42" cy="150" rx="10" ry="8" fill="#ee95a3" stroke="#b05a68" stroke-width="1.5"/><circle cx="39" cy="150" r="1.8" fill="#7d3341"/><circle cx="45" cy="150" r="1.8" fill="#7d3341"/><circle cx="54" cy="136" r="3" fill="#33241b"/><circle cx="68" cy="136" r="3" fill="#33241b"/><path d="M52 160 q8 6 15 -1" fill="none" stroke="#7d3341" stroke-width="2.200" stroke-linecap="round"/>')
    hat = '<path d="M34 122 Q36 96 62 96 Q88 98 88 122 z" fill="#ffd166" stroke="#a87400" stroke-width="2"/><path d="M28 122 H94" stroke="#a87400" stroke-width="5" stroke-linecap="round"/><path d="M61 96 V112" stroke="#a87400" stroke-width="3"/>'
    sh = '<path d="M122 118 L150 186" stroke="#7d4f1f" stroke-width="5" stroke-linecap="round"/><path d="M142 184 L160 178 L170 200 L154 208 z" fill="#c3cad6" stroke="#5d667c" stroke-width="1.8"/><path d="M112 112 L130 106" stroke="#7d4f1f" stroke-width="6" stroke-linecap="round"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="#ffd166" stroke="#a87400" stroke-width="1.6"/>' for x, y in ((178, 216), (193, 208), (190, 222)))
    small = lambda g: f'<g transform="translate(32 14) scale(.64)">{g}</g>'
    return _cm(178, 158, 'איור: הקופה בקסדת עובד. משלמת קצבה, וממשיכה לעבוד', [_ck(small(pig), 1500), _ck(small(hat), 700), _ck(small(sh), 900), _ck(_bub(3, 2, 172, ['משלמת קצבה,', ('וממשיכה לעבוד!', _RED)], (74, 74), 178, 18), 900)], .8)


def A_SNOW():
    """An early high return: the ball is already big when it reaches the end of the slope."""
    W, Hh = 340, 168; T = _lib._txt
    hill = '<path d="M326 58 Q270 66 205 88 Q100 122 8 152 L8 164 H34 Q120 138 208 104 Q276 80 326 72 z" fill="#e9f2ff" stroke="#9db8e0" stroke-width="2"/>'
    def ball(x, y, r, sq=True):
        q = f'<path d="M{x - r * .5:.0f} {y - r * .1:.0f} q{r * .3:.0f} {r * .5:.0f} {r * .8:.0f} {r * .35:.0f} M{x - r * .1:.0f} {y - r * .5:.0f} q{r * .4:.0f} 0 {r * .5:.0f} {r * .4:.0f}" fill="none" stroke="#b9cfee" stroke-width="2" stroke-linecap="round"/>' if sq else ''
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#6f95cf" stroke-width="2.200"/>' + q
    amit = _who(288, 24, .58, _CURL('#6b3f22'), '#edbd98', '#46301f', '#25a65f', _ARM('M-19 41 Q-34 42 -44 50', '#25a65f') + _hand(-46, 51))
    return _cm(W, Hh, 'איור: עמית מגלגלת כדור שלג. ב-8% הוא גדל מוקדם', [_ck(hill, 700), _ck(amit, 900), _ck(ball(244, 66, 9) + T(226, 50, 'גיל 20', 15, W, fill=_INK, weight=800), 500), _ck(ball(168, 79, 20) + T(168, 53, 'גיל 45', 15, W, fill=_INK, weight=800), 700),
                                                                     _ck(ball(60, 90, 45, False) + T(60, 87, 'התשואה', 16.5, W, fill='#27447f', weight=900) + T(60, 106, 'צוברת תשואה', 13.5, W, fill='#27447f', weight=800) + T(60, 38, 'גיל 60', 15, W, fill=_INK, weight=800), 1100)], .7)


def A_SLIDE():
    """The balance curve is a slide: almost flat at first, and steep at the end. In the coordinates of the graph (560 by 330)."""
    legs = '<path d="M-10 58 Q8 60 34 74" fill="none" stroke="#33405e" stroke-width="12" stroke-linecap="round"/><path d="M34 74 l12 -3" stroke="#7a3f22" stroke-width="9" stroke-linecap="round"/>'
    return _cm(560, 330, 'איור: מהר יושב על עקומת היתרה כמו על מגלשה: למה החוב לא יורד מהר?', [_ck(_mahar(170, 46, .74, 'oh', 'down', legs), 1700), _ck(_bub(262, 28, 232, ['למה החוב שלי', ('לא יורד מהר?', _RED)], (188, 56), 560, 20.5), 1000)], .8)


def A_LOOK(back):
    """Two ways to the same balance: a telescope to the payments that are left, or a look back at those that were made."""
    W, Hh = 150, 128
    if not back:
        ex = '<path d="M13 1 L52 -14" stroke="#33405e" stroke-width="13" stroke-linecap="butt"/><path d="M44 -11 L66 -19.500" stroke="#f0b429" stroke-width="18" stroke-linecap="butt"/>' + _ARM('M19 41 Q40 30 36 4', '#12908a') + _hand(36, -1, '#e3ad86')
        g = _rega(56, 56, 1.12, -1, 'smile', False, ex)
    else:
        ex = '<path d="M-17 -7 h34 v15 h-34 z" fill="#33405e" stroke="#1b2433" stroke-width="1"/><circle cx="-9" cy="1" r="9" fill="#9fc4ff" stroke="#1b2433" stroke-width="3"/><circle cx="9" cy="1" r="9" fill="#9fc4ff" stroke="#1b2433" stroke-width="3"/><path d="M-13 -2 l5 -3 M5 -2 l5 -3" stroke="#fff" stroke-width="2" stroke-linecap="round"/>' + _ARM('M-19 41 Q-36 34 -21 12', '#f0852d') + _hand(-20, 9, '#f3c9a5') + _ARM('M19 41 Q36 34 21 12', '#f0852d') + _hand(20, 9, '#f3c9a5')
        g = _who(82, 54, 1.12, _HM, '#f3c9a5', '#3a2416', '#f0852d', _tx(0, 53, 'מהר', 14, '#fff') + ex, brow=2)
    return _cm(W, Hh, 'איור: מביטים אחורה, במשקפת' if back else 'איור: מביטים קדימה, בטלסקופ', [_ck(g, 2000)], .7)


def A_FEE():
    """Refinancing: the fee travels inside the new loan."""
    W, Hh = 300, 180; T = _lib._txt; _dn = '<g transform="translate(0 20)">'
    man = _who(56, 70, 1.12, _LONG('#5b3c29'), '#edbd98', '#46301f', '#4a78d0', _ARM('M19 41 Q36 48 46 58', '#4a78d0') + _hand(48, 60))
    case = '<path d="M130 82 V70 H176 V82" fill="none" stroke="#5b3c29" stroke-width="5"/><rect x="108" y="82" width="92" height="62" rx="8" fill="#c98f4e" stroke="#7d4f1f" stroke-width="2.200"/><path d="M108 104 H200" stroke="#7d4f1f" stroke-width="1.6"/>' + T(154, 130, 'הלוואה חדשה', 14, W, fill='#fff', weight=900)
    fee = '<circle cx="186" cy="68" r="19" fill="#ffd166" stroke="#a87400" stroke-width="2.200"/><circle cx="180" cy="64" r="2.400" fill="#33241b"/><circle cx="192" cy="64" r="2.400" fill="#33241b"/><path d="M178 72 q8 7 15 -1" fill="none" stroke="#7a5200" stroke-width="2.400" stroke-linecap="round"/><path d="M168 84 q2 -8 6 -8 M200 84 q2 -8 0 -12" stroke="#a87400" stroke-width="4" stroke-linecap="round" fill="none"/>'
    return _cm(W, Hh, 'איור: העמלה מציצה מהמזוודה של ההלוואה החדשה: גם אני באה', [_ck(_dn + man + '</g>', 1300), _ck(_dn + case + '</g>', 800), _ck(_dn + fee + '</g>', 700), _ck(_bub(120, 2, 176, ['אני העמלה.', 'נפגשים בשאלה 15.'], (196, 68), W, 16), 700)], .7)
