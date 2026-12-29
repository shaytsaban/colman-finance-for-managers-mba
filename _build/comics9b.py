# Lesson 9 (29.12.2026): the two companions of the pencil. ״מהר״ makes the mistakes that students really make; ״רגע״ holds a stop sign, which is the
# rule of the whole lesson: stop at every change. Original drawings, kind, fictional. Each board gets one scene at the point of its common mistake.
_tx = lambda x, y, t, fs, c=_INK, w=900: f'<text x="{x}" y="{y}" font-size="{fs}" text-anchor="middle" fill="{c}" font-weight="{w}"' + (' direction="rtl"' if re.search('[א-ת]', str(t)) else '') + f'>{t}</text>'
_HM = ('', '<path d="M-20 0 Q-22 -20 -8 -25 L10 -34 L7 -26 L25 -31 L18 -22 L34 -20 L22 -13 L32 -7 L20 -1 Q16 -13 2 -15 Q-13 -13 -20 0 z" fill="#3a2416"/>')
_HR = ('<path d="M-22 -4 Q-28 24 -20 30 L20 30 Q28 24 22 -4 z" fill="#7a3f22"/>', '<path d="M-20 3 Q-24 -28 0 -28 Q24 -28 20 3 Q17 -8 12 -13 Q-4 -9 -14 -14 Q-18 -8 -20 3 z" fill="#7a3f22"/><path d="M-20 -13 Q0 -29 20 -13" fill="none" stroke="#12908a" stroke-width="4.5" stroke-linecap="round"/>')
_oct = lambda x, y, r: 'M' + ' L'.join(f'{x + r * math.cos(math.pi * (2 * i + 1) / 8):.1f} {y + r * math.sin(math.pi * (2 * i + 1) / 8):.1f}' for i in range(8)) + ' z'
_ARM = lambda d, c: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="8.5" stroke-linecap="round"/>'


def _mahar(x, y, k, mood='smile', arm='up', extra=''):
    """מהר: the hair is blown back, because the answer came before the question."""
    a = {'up': _ARM('M-19 41 Q-34 36 -37 17', '#f0852d') + _hand(-37, 15, '#f3c9a5') + '<path d="M-37 10 V1" stroke="#b97f5a" stroke-width="3.4" stroke-linecap="round"/>',
         'head': _ARM('M19 41 Q36 30 23 8', '#f0852d') + _hand(21, 5, '#f3c9a5'), 'down': ''}[arm]
    return _who(x, y, k, _HM, '#f3c9a5', '#3a2416', '#f0852d', _tx(0, 51, 'מהר', 14, '#fff') + a + extra, mouth=mood, brow={'oh': 3, 'smile': 1}.get(mood, 0), look=-1.2 if mood != 'oh' else 1.2)


def _rega(x, y, k, side=-1, mood='smile', sign=True, extra=''):
    """רגע: calm, with a stop sign."""
    s = side
    g = (f'<path d="M{s * 41} 34 V-10" stroke="#8d97ad" stroke-width="4" stroke-linecap="round"/>' + _ARM(f'M{s * 19} 41 Q{s * 32} 42 {s * 40} 30', '#12908a') + _hand(s * 41, 28, '#e3ad86')
         + f'<path d="{_oct(s * 41, -22, 21)}" fill="#d4281e" stroke="#8c1a12" stroke-width="1.6"/>' + _tx(s * 41, -17.5, 'עצור', 13, '#fff')) if sign else ''
    return _who(x, y, k, _HR, '#e3ad86', '#4a2616', '#12908a', _tx(0, 51, 'רגע', 14, '#fff') + '<circle cx="-8" cy="1.5" r="6.4" fill="none" stroke="#33405e" stroke-width="1.3"/><circle cx="8" cy="1.5" r="6.4" fill="none" stroke="#33405e" stroke-width="1.3"/>' + g + extra, mouth=mood)


_wind = lambda x, y, c='#b9c2d6': ''.join(f'<path d="M{x + d} {y + i * 17} h{w}" stroke="{c}" stroke-width="3.4" stroke-linecap="round" fill="none"/>' for i, (d, w) in enumerate(((0, 26), (6, 30), (0, 20))))
_drop = lambda x, y: f'<path d="M{x} {y} q-6 9 0 12 q6 -3 0 -12 z" fill="#8fc7ff" stroke="#3b7fc4" stroke-width="1"/>'

# ---------------- the props, on a board of about 80 by 120: every mistake has a thing of its own
_box = lambda x, y, w, h, f, s, r=5, sw=1.6: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
P_CALC = lambda t: _box(4, 14, 74, 96, '#33405e', '#1b2433', 9) + _box(11, 22, 60, 27, '#dff3e6', '#7fa08b', 4) + _tx(41, 43, t, 20, '#0c5f38') + ''.join(_box(12 + a * 20, 56 + b * 17, 15, 12, '#f0852d' if a == 2 else '#fff', '#8d97ad', 3, 1) for b in range(3) for a in range(3))
P_TRAY = ''.join(f'<path d="M{x} {y} l17 -25 l17 25 z" fill="#e9b04c" stroke="#9a6414" stroke-width="1.6"/><path d="M{x + 13} {y - 8} h1 M{x + 20} {y - 6} h1 M{x + 17} {y - 14} h1" stroke="#fff4d6" stroke-width="3" stroke-linecap="round"/>' for x, y in ((2, 88), (44, 88), (23, 64))) + '<path d="M-4 90 H86 L78 100 H4 z" fill="#c3cad6" stroke="#6b7690" stroke-width="1.6"/><path d="M28 30 q-6 -8 0 -15 M42 26 q-6 -8 0 -15 M56 30 q-6 -8 0 -15" fill="none" stroke="#b9c2d6" stroke-width="3" stroke-linecap="round"/>'
P_PAINT = _box(6, 10, 60, 19, '#4a78d0', '#27447f', 8) + '<path d="M66 19 H78 V42 H40 V58" fill="none" stroke="#5d667c" stroke-width="4" stroke-linejoin="round"/>' + _box(34, 56, 12, 26, '#f0852d', '#a3541a', 4) + '<path d="M10 78 H36 M10 78 L14 110 H54 L58 78 z" fill="#dfe4f0" stroke="#5d667c" stroke-width="1.8"/><path d="M10 78 H58 Q52 92 44 80 Q34 98 26 80 Q18 90 10 78 z" fill="#4a78d0" stroke="#27447f" stroke-width="1.2"/>'
P_THERM = lambda lo, hi: _box(14, 4, 20, 82, '#fff', '#5d667c', 10, 2) + '<circle cx="24" cy="94" r="16" fill="#d4281e" stroke="#8c1a12" stroke-width="1.8"/><path d="M24 90 V26" stroke="#d4281e" stroke-width="9" stroke-linecap="round"/><path d="M36 26 H44 M36 62 H44" stroke="#5d667c" stroke-width="2.4"/>' + _tx(62, 32, hi, 19, '#c4281e') + _tx(62, 68, lo, 19, '#1c4a9c')
P_STAMP = lambda t: '<path d="M30 6 Q42 -4 54 6 Q58 22 48 32 V46 H36 V32 Q26 22 30 6 z" fill="#a9713a" stroke="#5b3c29" stroke-width="1.6"/>' + _box(12, 46, 60, 15, '#5b3c29', '#33251e', 4) + f'<g transform="rotate(-7 42 90)">{_box(2, 74, 80, 32, "#fff", "#c8102e", 5, 2.6)}{_tx(42, 97, t, 19, "#c8102e")}</g>'
P_CUTS = '<path d="M2 58 Q0 38 16 38 H68 Q84 38 82 58 V84 H2 z" fill="#c98f4e" stroke="#7d4f1f" stroke-width="1.8"/><path d="M2 60 H82" stroke="#7d4f1f" stroke-width="1.4"/><path d="M29 30 V92 M56 30 V92" stroke="#d4281e" stroke-width="3" stroke-dasharray="6 5"/><path d="M29 26 L22 2 H36 z" fill="#dfe4f0" stroke="#5d667c" stroke-width="1.5"/><path d="M56 26 L49 2 H63 z" fill="#dfe4f0" stroke="#5d667c" stroke-width="1.5"/>' + ''.join(_tx(x, 112, str(n), 18, '#5b3be0') for x, n in ((15, 3), (42, 2), (69, 1)))
P_BAG = lambda t: '<path d="M30 26 Q42 34 54 26 Q84 56 78 88 Q74 106 42 106 Q10 106 6 88 Q0 56 30 26 z" fill="#d9b27c" stroke="#94692f" stroke-width="2"/><path d="M28 24 L24 8 Q34 14 42 7 Q50 14 60 8 L56 24 Q42 32 28 24 z" fill="#e7c897" stroke="#94692f" stroke-width="1.8"/><path d="M28 25 Q42 33 56 25" fill="none" stroke="#c8102e" stroke-width="4" stroke-linecap="round"/>' + _tx(42, 78, t, 20, '#5b3c29')
P_SIGNS = '<path d="M42 4 V112" stroke="#7d4f1f" stroke-width="6" stroke-linecap="round"/><path d="M12 14 H72 L84 26 L72 38 H12 z" fill="#5b3be0" stroke="#3a219f" stroke-width="1.6"/><path d="M72 50 H12 L0 62 L12 74 H72 z" fill="#12908a" stroke="#0a5e5a" stroke-width="1.6"/>' + _tx(41, 33, '120', 19, '#fff') + _tx(43, 69, '20', 19, '#fff')
P_CALND = lambda t, c: _box(6, 16, 72, 78, '#fff', '#5d667c', 7, 2) + '<path d="M7 26 Q7 17 14 17 H70 Q77 17 77 26 V36 H7 z" fill="#c8102e" stroke="#8c1a12" stroke-width="1"/><path d="M24 10 V24 M60 10 V24" stroke="#33405e" stroke-width="4.5" stroke-linecap="round"/>' + _tx(42, 70, t, 32, _INK) + _tx(42, 88, c, 13.5, '#5d667c')
P_TARGET = '<circle cx="42" cy="56" r="38" fill="#fff" stroke="#c8102e" stroke-width="8"/><circle cx="42" cy="56" r="20" fill="#fff" stroke="#c8102e" stroke-width="8"/><circle cx="42" cy="56" r="5" fill="#c8102e"/><path d="M42 56 L78 14 M78 14 l-2 -10 l10 8 z" fill="#ffd166" stroke="#7a5200" stroke-width="2.6" stroke-linejoin="round"/>' + _tx(42, 116, 'היעד', 17, '#c8102e')
P_PIE = '<circle cx="42" cy="58" r="38" fill="#cfe0ff" stroke="#27447f" stroke-width="2"/><path d="M42 58 V20 A38 38 0 0 1 64.300 88.700 z" fill="#f0852d" stroke="#a3541a" stroke-width="2"/>' + _tx(60, 57, '40%', 15.5, '#fff') + _tx(42, 116, '24 מתוך 60', 15, _INK)
P_UMB = '<path d="M46 20 L38 108" stroke="#7d4f1f" stroke-width="5" stroke-linecap="round"/><path d="M2 46 Q10 6 48 6 Q84 10 86 50 Q74 38 64 48 Q56 36 44 46 Q34 36 24 46 Q14 36 2 46 z" fill="#ffd166" stroke="#a87400" stroke-width="1.8"/><path d="M24 46 Q28 16 47 7 Q62 20 64 48" fill="none" stroke="#c8102e" stroke-width="3"/><path d="M-2 110 Q20 98 42 108 Q64 98 88 110 z" fill="#f3dfa9" stroke="#c9a95c" stroke-width="1.5"/>'
P_BASKET = '<path d="M4 52 Q8 28 26 34 Q34 10 52 24 Q74 18 80 52 z" fill="#cfe0ff" stroke="#27447f" stroke-width="1.8"/><path d="M14 50 Q22 36 34 48 M40 30 Q50 38 46 50 M60 30 Q70 40 66 50" fill="none" stroke="#27447f" stroke-width="1.6" stroke-linecap="round"/><path d="M0 52 H84 L75 110 H9 z" fill="#f0c987" stroke="#94692f" stroke-width="2"/><path d="M4 64 H80 M6 76 H78 M22 54 L26 109 M62 54 L58 109" stroke="#c79a55" stroke-width="1.6"/>' + _box(18, 78, 48, 23, '#fff', '#94692f', 4) + _tx(42, 95, 'החוב', 17, '#c8102e')
P_MENU = _box(4, 6, 76, 104, '#7a2430', '#4e141d', 7, 2) + _box(11, 13, 62, 90, '#fff9ec', '#e6cf8a', 4) + _tx(42, 34, 'תפריט', 17, '#7a2430') + '<path d="M20 41 H64" stroke="#e6cf8a" stroke-width="2"/>' + _tx(27, 63, 'C2', 17, '#1c4a9c') + _tx(57, 63, '7%', 17, '#c4281e') + _tx(27, 88, 'D2', 17, '#1c4a9c') + _tx(57, 88, '?', 17, '#c4281e')
_STAR = '<path d="M70 -2 L75 9 L87 10 L78 18 L81 30 L70 24 L59 30 L62 18 L53 10 L65 9 z" fill="#ffd166" stroke="#a87400" stroke-width="1.6" stroke-linejoin="round"/>'
_FACE = '<circle cx="18.500" cy="90" r="2.600" fill="#fff"/><circle cx="29.500" cy="90" r="2.600" fill="#fff"/><circle cx="18.500" cy="90" r="1.200" fill="#1b2433"/><circle cx="29.500" cy="90" r="1.200" fill="#1b2433"/><ellipse cx="24" cy="100" rx="3.600" ry="4.400" fill="#5b0f0a"/>' + _drop(43, 72)
_KEY = '<g transform="rotate(14 74 12)"><circle cx="72" cy="4" r="8" fill="none" stroke="#c58a12" stroke-width="4"/><path d="M72 12 V34 M72 26 H80 M72 33 H79" stroke="#c58a12" stroke-width="4" stroke-linecap="round"/></g>' + _box(80, 14, 24, 17, '#fff', '#8a5a00', 4, 1.4) + _tx(92, 27, 'fv', 13, '#c8102e')
P_PAPER = lambda t, c='#0c5f38': '<path d="M6 8 H62 L78 24 V108 H6 z" fill="#fff" stroke="#5d667c" stroke-width="2"/><path d="M62 8 V24 H78" fill="#e6ebf6" stroke="#5d667c" stroke-width="1.6"/><path d="M16 34 H66 M16 46 H60" stroke="#b9c2d6" stroke-width="3" stroke-linecap="round"/>' + _tx(42, 72, t, 16.5, c) + '<path d="M16 94 q6 -12 11 0 q5 -9 9 0 h12" fill="none" stroke="#5b3be0" stroke-width="2.600" stroke-linecap="round"/><path d="M54 104 L78 76 L85 82 L61 110 L52 112 z" fill="#f5b92e" stroke="#8a5a00" stroke-width="1.5"/>'


def SC_WRONG(claim, prop):
    """The mistake, said out loud and with confidence."""
    return (_mahar(165, 158, 1.42, 'smile') + _wind(214, 152) + f'<g transform="translate(6 122)">{prop}</g>' + _bub(4, 4, 242, claim, (158, 106), 250, 20.5))


_KNOW = '<path d="M-31 60 L-14 44" stroke="#f0852d" stroke-width="8.5" stroke-linecap="round" fill="none"/>'


def SC_STOP(right, v=0):
    """The stop: why it is not so. Three endings, in turn: מהר is surprised, writes it down, or has understood."""
    f = -1 if v % 2 else 1          # every second scene is mirrored
    xr, xm = (178, 50) if f > 0 else (72, 200)
    if v % 3 == 0: m = _mahar(xm, 184, 1.12, 'oh', 'head', _drop(-25, -14))
    elif v % 3 == 1: m = _mahar(xm, 164, 1.12, 'flat', 'down', '<path d="M-21 58 L15 54 L18 74 L-18 78 z" fill="#fff" stroke="#5d667c" stroke-width="1.5"/><path d="M-13 64 L8 62 M-12 70 L4 68.500" stroke="#5b3be0" stroke-width="2" stroke-linecap="round"/>' + _ARM('M21 42 Q31 54 17 63', '#f0852d') + _hand(15, 63, '#f3c9a5') + '<path d="M13 63 L6 71" stroke="#8a5a00" stroke-width="3" stroke-linecap="round"/>')
    else: m = _mahar(xm, 184, 1.12, 'smile', 'down', _ARM('M-19 41 Q-33 38 -34 22', '#f0852d') + _hand(-34, 19, '#f3c9a5') + '<path d="M-34 15 V6" stroke="#f3c9a5" stroke-width="5" stroke-linecap="round"/><path d="M-37 15 V7 Q-34 3 -31.500 7 V15" fill="none" stroke="#b97f5a" stroke-width="1.1"/>')
    return _rega(xr, 161, 1.38, -f, ('smile', 'sly')[v % 2]) + m + _bub(4, 2, 242, [(right[0], '#c4281e')] + list(right[1:]), (xr + 4, 112), 250, 19.3)
