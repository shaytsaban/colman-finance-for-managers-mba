# Lesson 9 (29.12.2026, asked by Shay): four people of the class, drawn so that they can be recognised, in the slides of the actuarial balance (18, 20, 21, 24, 25).
# Original drawings. What identifies each one is hair, clothes and the pose of that evening; first names only. A head is about 52 by 76, centred at (0, 0).
_f9LN = '#7a4a34'
_f9fp = lambda d, f='none', s='none', w=1.2, x='': f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'


def _f9eye(x, y, iris, k=1, look=(0, 0), low=False, lash=1):
    """One eye. low: looking down, only the lid and the lashes are seen."""
    s = 1 if x > 0 else -1
    if low:
        return _f9fp(f'M{x - 7 * k:.1f} {y} Q{x} {y + 5 * k:.1f} {x + 7 * k:.1f} {y}', 'none', '#2b1a14', 2) + _f9fp(f'M{x - 6 * k:.1f} {y - 4} Q{x} {y - 6.5} {x + 6 * k:.1f} {y - 4}', 'none', _f9LN, .9) + _f9fp(f'M{x + s * 5 * k:.1f} {y + 1.5} l{s * 2.4} 2.6 M{x + s * 1.5 * k:.1f} {y + 2.8} l{s * 1.2} 2.8', 'none', '#2b1a14', 1.1)
    a = f'M{x - 7 * k:.1f} {y + (1 if s > 0 else -.6)} Q{x - 1} {y - 6.4 * k:.1f} {x + 7 * k:.1f} {y + (-.6 if s > 0 else 1)}'
    return (_f9fp(a + f' Q{x} {y + 4.6 * k:.1f} {x - 7 * k:.1f} {y + (1 if s > 0 else -.6)} z', '#fff', '#8a6a5c', .6) + f'<circle cx="{x + look[0]}" cy="{y - .6 + look[1]}" r="{3.3 * k:.1f}" fill="{iris}"/><circle cx="{x + look[0]}" cy="{y - .6 + look[1]}" r="{1.6 * k:.1f}" fill="#120c0a"/><circle cx="{x + 1 + look[0]}" cy="{y - 1.8 + look[1]}" r=".9" fill="#fff"/>'
            + _f9fp(a, 'none', '#2b1a14', 1.7 * lash) + _f9fp(f'M{x - 6 * k:.1f} {y - 4.6 * k:.1f} Q{x} {y - 9 * k:.1f} {x + 6 * k:.1f} {y - 4.6 * k:.1f}', 'none', _f9LN, .7))


def _f9skull(w, h, skin, jaw=.55):
    return _f9fp(f'M{-w} -9 Q{-w - 1} -38 0 -39 Q{w + 1} -38 {w} -9 C{w} {h * .32:.1f} {w * (jaw + .3):.1f} {h - 12} {w * jaw:.1f} {h - 5} Q{w * .22:.1f} {h + 1} 0 {h + 1} Q{-w * .22:.1f} {h + 1} {-w * jaw:.1f} {h - 5} C{-w * (jaw + .3):.1f} {h - 12} {-w} {h * .32:.1f} {-w} -9 z', skin, _f9LN, 1.1)


_f9nose = lambda y, w=4, l=13, sh='#d99a78': _f9fp(f'M-1.5 {y - l} Q-3.6 {y - 4} {-w} {y - 1.5} Q{-w + .6} {y + 1.6} 0 {y + 1.4} Q{w - .6} {y + 1.6} {w} {y - 1.5}', 'none', sh, 1.5)
_f9neck = lambda skin, y=26, w=9: _f9fp(f'M{-w} {y} V48 Q0 58 {w} 48 V{y} z', skin, _f9LN, 1) + _f9fp(f'M{-w + 1} 36 Q0 44 {w - 1} 36 V31 H{-w + 1} z', '#c98d6c', 'none', 0, 'opacity=".45"')
_f9fing = lambda x, y, skin, r=0, s=1: f'<g transform="translate({x} {y}) rotate({r}) scale({s} 1)">' + _f9fp('M-8 6 Q-10 -4 -4 -7 L10 -9 Q14 -8 11 -5 L4 -4 L14 -4 Q17 -2 13 0 L5 .5 L14 1.5 Q16 4 12 4.500 L4 5 L10 7 Q11 10 7 9.500 Q-3 11 -8 6 z', skin, _f9LN, 1) + '</g>'


def F_MIKA(arms='head', mouth='worry', look=(0, 0)):
    """Mika: long light hair with a parting, a striped shirt, a hoop earring; both hands on the head, the elbows wide."""
    sk, H1, H2, H3 = '#f2c3a2', '#b8894f', '#dcb77f', '#8a6335'
    back = _f9fp('M-6 -44 Q-34 -44 -34 -8 Q-34 30 -42 78 Q-30 88 -16 80 L-12 30 H12 L16 80 Q30 88 42 78 Q34 30 34 -8 Q34 -44 6 -44 z', H1, H3, 1.3) + _f9fp('M-31 6 Q-32 44 -36 76 M-26 20 Q-27 50 -28 80 M31 6 Q32 44 36 76 M26 20 Q27 50 28 80', 'none', H2, 2.6) + _f9fp('M-34 20 Q-35 50 -39 76 M34 20 Q35 50 39 76', 'none', H3, 1.2)
    body = _f9fp('M-52 96 Q-50 56 -26 50 L-9 46 Q0 58 9 46 L26 50 Q50 56 52 96 z', '#23222a', '#121116', 1.3)
    st = ''.join(_f9fp(f'M{-49 + i * 1.2:.0f} {y} Q0 {y + 9} {49 - i * 1.2:.0f} {y}', 'none', '#efe6d4', 3.4) for i, y in enumerate((88, 79, 70, 61)))
    front = _f9fp('M0 -33 Q-20 -30 -24.500 -6 Q-27 14 -24 30 Q-36 20 -33 -8 Q-31 -44 0 -45 Q31 -44 33 -8 Q36 20 24 30 Q27 14 24.500 -6 Q20 -30 0 -33 z', H1, H3, 1.2) + _f9fp('M-2 -42 Q-24 -40 -28 -8 Q-30 10 -28 22 M2 -42 Q24 -40 28 -8 Q30 10 28 22', 'none', H2, 2.2)
    br = _f9fp('M-18.500 -13 Q-12 -18.500 -5 -14.500 M18.500 -13 Q12 -18.500 5 -14.500' if mouth == 'worry' else 'M-18 -16 Q-12 -20 -5 -16.500 M18 -16 Q12 -20 5 -16.500', 'none', '#7d5a34', 2.6)
    m = {'worry': _f9fp('M-8 20 Q0 15.500 8 20 Q7 26 0 26 Q-7 26 -8 20 z', '#6b231f', '#b5594f', 1.6) + _f9fp('M-5.500 19.200 Q0 17 5.500 19.200 L4.800 21 Q0 19.800 -4.800 21 z', '#fff'), 'eat': _f9fp('M-6 20 Q0 15 6 20 Q5 27 0 27 Q-5 27 -6 20 z', '#6b231f', '#b5594f', 1.6)}[mouth]
    face = _f9skull(24.5, 37, sk, .5) + '<ellipse cx="-14" cy="8" rx="6" ry="4" fill="#ec8f78" opacity=".5"/><ellipse cx="14" cy="8" rx="6" ry="4" fill="#ec8f78" opacity=".5"/>' + _f9eye(-11, -4, '#66757f', look=look) + _f9eye(11, -4, '#66757f', look=look) + br + _f9nose(11) + m
    ring = '<circle cx="-26.500" cy="17" r="5" fill="none" stroke="#d9a520" stroke-width="1.8"/>'
    if arms != 'head':      # slide 15: a white shirt, white earbuds, a yellow spoon and a cup
        body, st = _f9fp('M-52 96 Q-50 56 -26 50 L-9 46 Q0 58 9 46 L26 50 Q50 56 52 96 z', '#fbfbf8', '#8d97ad', 1.5), ''
        ring = ''.join(f'<ellipse cx="{s * 25}" cy="5" rx="3" ry="3.600" fill="#fff" stroke="#8d97ad" stroke-width="1"/>' + _f9fp(f'M{s * 25} 8 v7', 'none', '#fff', 2.6) for s in (-1, 1)) if arms == 'eat' else ring
    a = ''
    if arms == 'eat':
        a = (_f9slv('M40 66 Q60 74 44 44', '#fbfbf8', '#8d97ad') + _f9fp('M44 42 L12 24', 'none', '#b97d00', 5) + _f9fp('M44 42 L12 24', 'none', '#ffc928', 3) + '<ellipse cx="6" cy="21.500" rx="8" ry="5" fill="#fff" stroke="#b97d00" stroke-width="1.6"/>' + _f9hnd(43, 41, sk)
             + '<g transform="translate(-14 92) scale(1.5)"><path d="M-13 -22 H13 L10 0 H-10 z" fill="#fff" stroke="#5d667c" stroke-width="1.3"/><path d="M-12 -15 H12 L11 -5 H-11 z" fill="#4a78d0"/></g>' + _f9slv('M-42 68 Q-60 84 -40 82', '#fbfbf8', '#8d97ad') + _f9hnd(-34, 79, sk))
    if arms == 'head':
        for s in (-1, 1):
            a += (_f9fp(f'M{s * 40} 62 Q{s * 66} 40 {s * 74} 8 L{s * 24} -36', 'none', _f9LN, 14.5) + _f9fp(f'M{s * 40} 62 Q{s * 66} 40 {s * 74} 8 L{s * 24} -36', 'none', sk, 12.4)
                  + _f9fp(f'M{s * 30} 52 Q{s * 50} 52 {s * 61} 45 L{s * 49} 76 Q{s * 40} 70 {s * 34} 74 z', '#23222a', '#121116', 1.2) + _f9fp(f'M{s * 44} 52 L{s * 44} 71 M{s * 52} 49.500 L{s * 48} 72', 'none', '#efe6d4', 2.8) + _f9fing(s * 17, -40, sk, -14 * s, -s))
        a += _f9fp('M41 -31 l8 12', 'none', '#2a2220', 3.4) + _f9fp('M47 -27 l7 11', 'none', '#c0c6cf', 2.2)
    return back + body + st + _f9neck(sk) + face + front + ring + a


def F_SARA(arms='', mouth='smile'):
    """Sara: brown wavy hair to the shoulders, strong brows, an emerald hood with tied strings."""
    sk, H1, H2, H3, G, GD = '#eebd9c', '#6a3f29', '#9a6440', '#43261a', '#0f9f80', '#0a6a55'
    back = _f9fp('M0 -45 Q-37 -44 -35 -6 Q-34 18 -43 34 Q-46 46 -34 46 Q-26 52 -18 44 H18 Q26 52 34 46 Q46 46 43 34 Q34 18 35 -6 Q37 -44 0 -45 z', H1, H3, 1.3)
    body = _f9fp('M-54 96 Q-52 56 -30 50 Q0 40 30 50 Q52 56 54 96 z', G, GD, 1.4) + _f9fp('M-27 51 Q-22 36 -12 40 Q0 56 12 40 Q22 36 27 51 Q14 68 0 68 Q-14 68 -27 51 z', '#13b291', GD, 1.3)
    bow = _f9fp('M0 68 Q-14 58 -15 68 Q-14 77 0 68 Q14 58 15 68 Q14 77 0 68 M-1 69 Q-6 80 -7 90 M1 69 Q6 80 8 88', 'none', GD, 2.6)
    front = _f9fp('M-1 -33 Q-19 -28 -26 -7 Q-27 14 -31 30 Q-42 26 -36 -6 Q-36 -45 0 -46 Q36 -45 36 -6 Q42 26 31 30 Q27 14 26 -7 Q19 -28 -1 -33 z', H1, H3, 1.2) + _f9fp('M-6 -42 Q-28 -36 -30 -6 Q-30 12 -35 26 M6 -42 Q28 -36 30 -6 Q30 12 35 26', 'none', H2, 2.2) + _f9fp('M-36 30 Q-34 40 -40 42 M36 30 Q34 40 40 42', 'none', H2, 2)
    m = {'smile': _f9fp('M-9 19 Q0 27 9 19 Q0 21.500 -9 19 z', '#b9544f', '#8f3b38', 1.2), 'big': _f9fp('M-11 17 Q0 19 11 17 Q9 29 0 29 Q-9 29 -11 17 z', '#6b231f', '#a8453f', 1.5) + _f9fp('M-9 18 Q0 20 9 18 L8 21.500 Q0 22.500 -8 21.500 z', '#fff')}[mouth]
    face = _f9skull(26.5, 35, sk, .62) + '<ellipse cx="-16" cy="10" rx="5.500" ry="3.600" fill="#e08a76" opacity=".45"/><ellipse cx="16" cy="10" rx="5.500" ry="3.600" fill="#e08a76" opacity=".45"/>' + _f9eye(-11.5, -4, '#4a2a18', 1.08) + _f9eye(11.5, -4, '#4a2a18', 1.08) + _f9fp('M-20 -14.500 Q-13 -19.500 -5 -15 M20 -14.500 Q13 -19.500 5 -15', 'none', '#33190f', 3.4) + _f9nose(10, 4.6) + m
    return back + _f9neck(sk) + body + bow + face + front + arms


def F_SHELLY(arms='', mouth='flat', look=(0, 0)):
    """Shelly: black hair pulled back with a parting on the side, two loose strands, arched brows, a dark shirt."""
    sk, H1, H2, H3 = '#eebfa2', '#231b1f', '#57464d', '#120d10'
    back = _f9fp('M-17 30 Q-28 14 -27 -16 Q-22 -46 4 -46 Q30 -43 28 -12 Q28 14 17 30 Q12 38 0 38 Q-12 38 -17 30 z', H1, H3, 1.2)
    body = _f9fp('M-50 96 Q-48 58 -27 52 L-10 47 Q0 62 10 47 L27 52 Q48 58 50 96 z', '#3a3f55', '#1d2030', 1.4) + _f9fp('M-10 47 Q0 66 10 47', 'none', '#1d2030', 2)
    front = _f9fp('M-10 -32 Q-21 -24 -25 -5 Q-31 -26 -21 -37 Q-10 -48 5 -46 Q28 -43 28 -10 Q28 -4 26 2 Q24 -16 12 -24 Q1 -30 -10 -32 z', H1, H3, 1.2) + _f9fp('M-6 -39 Q14 -39 24 -20 M-3 -43 Q18 -42 26 -24 M-14 -34 Q-22 -27 -25 -14', 'none', H2, 1.4)
    strand = _f9fp('M-24.500 -10 Q-29 10 -25 28 M25.500 -4 Q29 12 24 30', 'none', H1, 2.6)
    m = {'flat': _f9fp('M-8 20.500 Q-3 18 0 19.200 Q3 18 8 20.500 Q0 25.500 -8 20.500 z', '#c0635e', '#8f3b38', 1) + _f9fp('M-8 20.500 Q0 21.500 8 20.500', 'none', '#7a302d', 1), 'smile': _f9fp('M-9 18.500 Q0 27 9 18.500 Q0 21 -9 18.500 z', '#c0635e', '#8f3b38', 1.2)}[mouth]
    face = _f9skull(25, 37, sk, .48) + _f9fp('M-19 9 Q-15 16 -13 20 M19 9 Q15 16 13 20', 'none', '#dda386', 1.2) + _f9eye(-11, -4, '#38241c', 1.02, look, lash=1.25) + _f9eye(11, -4, '#38241c', 1.02, look, lash=1.25) + _f9fp('M-19 -12 Q-14 -19 -5 -14 M19 -12 Q14 -19 5 -14', 'none', '#1f1516', 2.3) + _f9nose(11, 3.8) + m
    ears = ''.join(f'<ellipse cx="{s * 26}" cy="-1" rx="3.600" ry="7" fill="{sk}" stroke="{_f9LN}" stroke-width="1"/>' for s in (-1, 1))
    return back + body + _f9neck(sk) + ears + face + front + strand + arms


def F_SARI(arms='', tilt=0):
    """Sari: very long straight brown hair, a dark shirt, the head bent down and the eyes on the page."""
    sk, H1, H2, H3 = '#eab892', '#5f3f2c', '#8d6243', '#3b251a'
    back = _f9fp('M0 -46 Q-33 -45 -32 -6 L-38 92 Q-24 98 -12 92 L-10 30 H10 L12 92 Q24 98 38 92 L32 -6 Q33 -45 0 -46 z', H1, H3, 1.3)
    body = _f9fp('M-52 96 Q-50 58 -27 52 L-9 47 Q0 56 9 47 L27 52 Q50 58 52 96 z', '#3d4554', '#222836', 1.4)
    front = (_f9fp('M-3 -31 Q-17 -26 -22 -3 Q-24 20 -21 40 L-24 92 Q-32 95 -38 92 L-33 -6 Q-33 -46 0 -47 Q33 -46 33 -6 L38 92 Q32 95 24 92 L21 40 Q24 20 22 -3 Q18 -26 -3 -31 z', H1, H3, 1.2)
             + _f9fp('M-6 -43 Q-25 -36 -27 -6 L-31 88 M4 -43 Q25 -36 27 -6 L31 88', 'none', H2, 2.2) + _f9fp('M-29 20 L-34 86 M29 20 L34 86', 'none', H3, 1.1))
    face = _f9skull(22.5, 40, sk, .5) + '<ellipse cx="-13" cy="14" rx="5" ry="3.400" fill="#dd8a70" opacity=".45"/><ellipse cx="13" cy="14" rx="5" ry="3.400" fill="#dd8a70" opacity=".45"/>' + _f9eye(-10, 3, '', .92, low=True) + _f9eye(10, 3, '', .92, low=True) + _f9fp('M-17 -7 Q-11 -11 -4.500 -8 M17 -7 Q11 -11 4.500 -8', 'none', '#3b251a', 2.5) + _f9nose(18, 4, 16) + _f9fp('M-7 26 Q-2 24.500 0 25.500 Q2 24.500 7 26 Q0 30.500 -7 26 z', '#bb6058', '#8f3b38', .9)
    return back + body + _f9neck(sk, 30) + f'<g transform="rotate({tilt} 0 40)">' + face + front + '</g>' + arms


_f9at = lambda s, x, y, k=1: f'<g transform="translate({x} {y}) scale({k})">{s}</g>'


# ---- the scenes. W is the width of the drawing: _txt and _cbub keep the words inside it.
def _f9tag(x, y, t, w=0):
    w = w or 16 + 11 * len(t)
    return f'<rect x="{x - w / 2}" y="{y - 17}" width="{w}" height="23" rx="8" fill="#fff" stroke="#5b3be0" stroke-width="1.6"/>' + _tx(x, y, t, 17, _PUR, 900)


_f9line9 = lambda W, y=187: _f9fp(f'M4 {y} H{W - 4}', 'none', '#c9b48a', 2.6)
_f9hnd = lambda x, y, c: f'<circle cx="{x}" cy="{y}" r="7" fill="{c}" stroke="{_f9LN}" stroke-width="1.2"/>'


def _f9slv(d, c, e, w=15):
    return _f9fp(d, 'none', e, w + 2.4) + _f9fp(d, 'none', c, w)


def CAR_DW1():
    """Slide 20: a pension until the age of 120, and the fund is empty exactly after the last payment."""
    W, Hh = 440, 190
    cake = ('<g transform="translate(222 150)"><path d="M-38 0 H38 V34 H-38 z" fill="#f6c3d0" stroke="#a8506a" stroke-width="1.8"/><path d="M-38 0 H38 V9 Q31 17 25 9 Q19 17 12 9 Q6 17 0 9 Q-6 17 -12 9 Q-19 17 -25 9 Q-31 17 -38 9 z" fill="#fff" stroke="#a8506a" stroke-width="1.4"/></g>'
            + _tx(222, 147, '120', 36, '#c8102e', 900) + ''.join(_f9fp(f'M{x} 116 q-5 -7 0 -13 q5 6 0 13 z', '#ffb52e', '#d97a06', 1) for x in (201, 222, 243)))
    pig = _pig9(70, 187, .72, eyes=False) + _coin(140, 166, 11)
    arm = _f9slv('M-33 62 Q-52 78 -62 66', '#0f9f80', '#0a6a55') + _f9hnd(-65, 62, '#eebd9c')
    return _car(W, Hh, 'קריקטורה: שרה בגיל 120, ליד עוגת יום הולדת, מקבלת את המטבע האחרון, והקופה מתרוקנת בדיוק', _f9line9(W) + pig + cake + _f9at(F_SARA(arm, 'big'), 350, 96, .98) + _f9tag(350, 183, 'שרה')
                + _cbub(4, 4, 158, ['זו הקצבה האחרונה.', ('הקופה ריקה!', _RED)], (56, 94), 17.5) + _cbub(196, 12, 92, ['מדויק!'], (316, 62), 20))


def CAR_DW2():
    """Slide 21: from the age of 45 the yield is lower. Mika sees the 8% come down to 5%."""
    W, Hh = 440, 190
    steps = '<path d="M14 78 H104 V122 H176 V187 H14 z" fill="#dbe8ff" stroke="#27447f" stroke-width="2"/>' + _tx(58, 112, '8%', 27, '#12804c', 900) + _tx(132, 160, '5%', 27, '#c8102e', 900) + _tx(58, 172, 'עד גיל 45', 15, '#27447f') + _tx(143, 180, 'אחר כך', 14, '#27447f')
    coin = '<g transform="rotate(24 128 96)">' + _coin(128, 96, 17) + '<circle cx="122" cy="92" r="2" fill="#33241b"/><circle cx="134" cy="92" r="2" fill="#33241b"/></g>' + _f9fp('M84 58 Q112 50 122 72 M92 68 Q106 64 113 78', 'none', '#8d97ad', 2.4)
    return _car(W, Hh, 'קריקטורה: מיקה עם שתי הידיים על הראש, מול מדרגה שיורדת מתשואה של 8% לתשואה של 5%', _f9line9(W) + steps + coin + _f9at(F_MIKA(), 344, 92, 1) + _f9tag(344, 183, 'מיקה') + _cbub(4, 4, 148, ['8% ירדו ל-5%!'], (256, 34), 19))


def CAR_DW3():
    """Slide 24: retirement put off from 60 to 67. Shelly stays at work, under the air conditioner."""
    W, Hh = 440, 190
    ac = '<rect x="146" y="6" width="112" height="34" rx="7" fill="#fff" stroke="#8d97ad" stroke-width="2"/><path d="M154 31 H250" stroke="#8d97ad" stroke-width="2.4"/><circle cx="246" cy="15" r="2.600" fill="#25a65f"/>' + _f9fp('M172 50 q-6 9 8 18 q14 9 8 18 M208 50 q-6 9 12 18 q16 8 14 18 M244 48 q2 10 20 16 q18 6 24 16', 'none', '#6fa8dc', 2.6)
    cal = '<g transform="translate(-176 0)">' + _box(188, 104, 78, 78, '#fff', '#5d667c', 7, 2) + '<path d="M189 122 V111 q0 -6 6 -6 H259 q6 0 6 6 V122 z" fill="#c8102e"/>' + _tx(227, 119, 'פרישה', 13, '#fff') + _tx(210, 151, '60', 23, '#8d97ad', 900) + _f9fp('M194 154 L227 134', 'none', '#c8102e', 3.4) + _tx(238, 175, '67', 29, '#1b2d55', 900) + '</g>'
    arm = _f9fp('M9 52 L18 90 H3 L-1 56 z', '#e9b04c', '#9a6414', 1.4) + _f9fp('M5 82 H16 M4 75 H15', 'none', '#c8102e', 2.4) + _f9fp('M-18 37 Q0 47 18 37 Q25 44 20 53 Q0 65 -20 53 Q-25 44 -18 37 z', '#e9b04c', '#9a6414', 1.4) + _f9fp('M-12 42 L-15 56 M-1 45 V60 M11 42 L14 57', 'none', '#c8102e', 2.4)
    return _car(W, Hh, 'קריקטורה: שלילילי עם צעיף מתחת למזגן, ליד לוח שנה שבו גיל הפרישה 60 נמחק ובמקומו נכתב 67', _f9line9(W) + ac + cal + _f9at(F_SHELLY(arm, look=(-2.4, -.6)), 356, 94, .98) + _f9tag(356, 183, 'שלילילי')
                + _cbub(102, 104, 160, ['עוד 7 שנות עבודה?', ('המזגן נשאר דלוק!', _RED)], (322, 112), 17.5))


def CAR_DW4():
    """Slide 25: the wished pension is 8,000 a month, and there is one coin on the table."""
    W, Hh = 440, 190
    pile = ''.join(_coin(x, y, 10) for x, y in ((62, 84), (84, 84), (106, 84), (73, 68), (95, 68), (84, 52)))
    cloud = '<path d="M34 104 Q4 100 12 74 Q0 46 34 40 Q42 8 84 16 Q120 2 140 28 Q176 30 166 62 Q178 92 144 100 Q92 114 34 104 z" fill="#fff" stroke="#8d97ad" stroke-width="2"/><circle cx="184" cy="84" r="7" fill="#fff" stroke="#8d97ad" stroke-width="2"/><circle cx="204" cy="80" r="4.500" fill="#fff" stroke="#8d97ad" stroke-width="2"/>'
    table = _f9fp('M196 164 H436 V174 H196 z', '#c98f4e', '#7d4f1f', 1.8) + _f9fp('M212 175 V187 M420 175 V187', 'none', '#7d4f1f', 6)
    arm = _f9slv('M-34 66 Q-54 80 -40 74', '#3d4554', '#222836')
    return _car(W, Hh, 'קריקטורה: שרי מסתכלת למטה על מטבע אחד שמונח על השולחן, וחולמת על קצבה של 8,000 ש״ח בחודש', _f9line9(W) + cloud + pile + _tx(88, 36, '8,000 בחודש', 17, '#12804c', 900) + _f9at(F_SARI(tilt=-7), 330, 78, .96) + table + _coin(262, 152, 12) + _f9tag(330, 183, 'שרי')
                + _cbub(6, 126, 172, ['מפקידים מטבע אחד.', ('זה יספיק?', _RED)], (296, 118), 17.5))


def CAR_BAL():
    """Slide 18: the balance itself. Deposits on one side, withdrawals on the other, and the day of retirement in the middle."""
    W, Hh = 560, 204
    beam = _f9fp('M280 150 L254 198 H306 z', '#5b3be0', '#33208c', 2) + _f9fp('M10 142 H550 V152 H10 z', '#c98f4e', '#7d4f1f', 2) + _f9line9(W, 200)
    lab = lambda x, t, c: f'<rect x="{x - 62}" y="160" width="124" height="28" rx="9" fill="{c}"/>' + _tx(x, 181, t, 19, '#fff', 900)
    P = _f9at(F_SARI(), 62, 72, .74) + _f9at(F_SARA(), 162, 72, .74) + _f9at(F_MIKA(), 392, 72, .74) + _f9at(F_SHELLY(mouth='smile'), 500, 72, .74)
    cl = '<clipPath id="blc9"><path d="M0 -20 H560 V142 H0 z"/></clipPath>'
    names = ''.join(_f9tag(x, 135, t) for x, t in ((62, 'שרי'), (162, 'שרה'), (392, 'מיקה'), (500, 'שלילילי')))
    return _car(W, Hh, 'קריקטורה: שרי ושרה בצד ההפקדות של הנדנדה, שלילילי ומיקה בצד המשיכות, והנדנדה מאוזנת ביום הפרישה', cl + beam + f'<g clip-path="url(#blc9)">{P}</g>' + names + lab(112, 'הפקדות', '#2050c0') + lab(446, 'משיכות', '#c26a05')
                + _tx(280, 134, 'יום הפרישה', 15, _PUR, 900) + _cbub(214, 8, 112, ['לא לזוז!', ('יש איזון!', _RED)], (366, 88), 19))


CAR9.update(dw1=CAR_DW1, dw2=CAR_DW2, dw3=CAR_DW3, dw4=CAR_DW4)
