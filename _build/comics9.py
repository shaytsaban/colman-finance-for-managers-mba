# Lesson 9 (29.12.2026): original cartoons, drawn by the pencil (draw9.js). The stall and its seller, Mika, and the closing slide of a choice are
# taken from lesson 8 as they are; the people of the new scenes are simple cartoon heads. In every scene the joke is the concept itself.
import ast as _ast, math


def _borrow(f, names=(), sid=None):
    """Definitions, and one slide, of another lesson's content file, without running the rest of it."""
    src = R(f); out = []
    for nd in _ast.parse(src).body:
        seg = _ast.get_source_segment(src, nd)
        if isinstance(nd, _ast.FunctionDef) and nd.name in names: out.append(seg)
        elif isinstance(nd, _ast.Assign) and getattr(nd.targets[0], 'id', None) in names: out.append(seg)
        elif sid and seg.startswith(f"S('{sid}'"): out.append(seg)
    assert len(out) == len(names) + bool(sid), (f, len(out))
    return '\n\n'.join(out)


exec(_borrow('content_l8w.py', ('_ARMC', '_bkseller')))
_INK, _RED, _PUR = '#1b2d55', '#c8102e', '#5b3be0'
_ck = lambda s, d=None, w=None: '<g class="ck"' + (f' data-d="{d}"' if d else '') + (f' data-w="{w}"' if w else '') + f'>{s}</g>'


def _cm(W, Hh, aria, groups, pk=1, cls=''):
    return f'<svg class="tl cmk {cls}" dir="ltr" viewBox="0 0 {W} {Hh}" data-pk="{pk}" role="img" aria-label="{aria}"><title>{aria}</title>{"".join(groups)}</svg>'


def _stall(x, y, k, W, sign=('בורקס ניסימיקו', 19)):
    """The stall of lesson 8, without its own frame: placed at (x, y), scaled by k."""
    s = _bkseller(W, 200, '', _ARMC, '', k=1, sign=sign)
    s = s[s.index('<g transform="scale(1)">'):s.rindex('</svg>')]
    return f'<g transform="translate({x} {y}) scale({k})">{s}</g>'


def _who(x, y, k, hair, skin, line, top, extra='', mouth='smile', age=False, brow=0, look=0):
    """A cartoon person, from the waist up. hair: (behind, in front), drawn in the grid of the head: a head of 38 x 48 around (0, 0)."""
    M = {'smile': '<path d="M-8 12 Q0 21 8 12 Q0 14.500 -8 12 z" fill="#c0463f" stroke="#8c2f2a" stroke-width=".9"/>', 'oh': '<ellipse cx="0" cy="14" rx="4.200" ry="5" fill="#8c2f2a"/>',
         'flat': '<path d="M-6 14 H6" fill="none" stroke="#8c2f2a" stroke-width="2.200" stroke-linecap="round"/>', 'sly': '<path d="M-7 13 Q2 18 8 10" fill="none" stroke="#8c2f2a" stroke-width="2.400" stroke-linecap="round"/>'}[mouth]
    wr = '<path d="M-16 5 q3 2 5 1 M16 5 q-3 2 -5 1 M-7 -12 q7 -3 14 0" fill="none" stroke="#b97f5a" stroke-width="1"/>' if age else ''
    return (f'<g transform="translate({x} {y}) scale({k})">' + hair[0] + f'<path d="M-27 62 Q-28 29 -9 25 H9 Q28 29 27 62 z" fill="{top}" stroke="#5d667c" stroke-width="1.3"/><rect x="-6" y="16" width="12" height="12" rx="5" fill="{skin}"/>'
            f'<path d="M-19 -1 Q-20 -22 0 -23 Q20 -22 19 -1 Q18 14 9 21 Q0 26 -9 21 Q-18 14 -19 -1 z" fill="{skin}" stroke="#b97f5a" stroke-width="1.3"/>' + hair[1]
            + f'<path d="M-12.500 {-6 - brow} Q-8 {-9.5 - brow} -3.500 -6.500 M3.500 -6.500 Q8 {-9.5 - brow} 12.500 {-6 - brow}" fill="none" stroke="{line}" stroke-width="2.200" stroke-linecap="round"/>'
            '<ellipse cx="-8" cy="1.500" rx="3.900" ry="4.300" fill="#fff" stroke="#c9a58a" stroke-width=".5"/><ellipse cx="8" cy="1.500" rx="3.900" ry="4.300" fill="#fff" stroke="#c9a58a" stroke-width=".5"/>'
            f'<circle cx="{-8 + look}" cy="2" r="2.300" fill="#33241b"/><circle cx="{8 + look}" cy="2" r="2.300" fill="#33241b"/><path d="M-1 4 q-2 5 1.800 5" fill="none" stroke="#b97f5a" stroke-width="1.4" stroke-linecap="round"/>' + M + wr + extra + '</g>')


_dk, _br, _gr = '#33251e', '#5b3c29', '#d5d9e2'
_LONG = lambda c: (f'<path d="M12 -14 Q30 -10 27 14 Q25 24 20 26 Q23 8 14 -2 z" fill="{c}"/>', f'<path d="M-20 1 Q-23 -27 1 -27 Q24 -26 20 1 Q18 -11 9 -16 Q-2 -12 -13 -14 Q-19 -9 -20 1 z" fill="{c}"/>')
_BUN = lambda c: (f'<path d="M-9 -25 Q-12 -38 1 -38 Q14 -38 10 -25 z" fill="{c}"/>', f'<path d="M-20 6 Q-25 -27 0 -28 Q25 -27 20 6 Q17 -4 15 -10 Q8 -14 1 -22 Q-6 -13 -15 -10 Q-17 -4 -20 6 z" fill="{c}"/>')
_SHORT = lambda c: ('', f'<path d="M-19.500 -2 Q-22 -27 1 -27 Q22 -26 19.500 -2 Q17 -13 8 -15 Q-6 -13 -13 -17 Q-18 -11 -19.500 -2 z" fill="{c}"/>')
_CURL = lambda c: (''.join(f'<circle cx="{a}" cy="{b}" r="8" fill="{c}"/>' for a, b in ((-19, 0), (-21, 10), (19, 0), (21, 10))), ''.join(f'<circle cx="{a}" cy="{b}" r="7.500" fill="{c}"/>' for a, b in ((-15, -15), (-6, -22), (5, -22), (14, -15))))
_shelly = lambda x, y, k, extra='', **kw: _who(x, y, k, _LONG(_dk), '#f6d2b8', _dk, '#f4f6fb', extra, **kw)
_sari = lambda x, y, k, extra='', **kw: _who(x, y, k, _BUN(_br), '#edbd98', '#46301f', '#8b93a1', '<path d="M-7 25 L0 50 L7 25 z" fill="#fff"/>' + extra, **kw)
_hand = lambda x, y, c='#edbd98': f'<circle cx="{x}" cy="{y}" r="5" fill="{c}" stroke="#b97f5a" stroke-width="1.1"/>'


def _bub(x, y, w, lines, tip, W, fs=21, thought=False):
    """A speech bubble; tip = (x, y) of its pointer. lines: texts, or (text, colour)."""
    T = _lib._txt; lh = fs * 1.32; h = 16 + lh * len(lines); tx, ty = tip
    if ty > y + h: a = min(max(tx, x + 24), x + w - 24); tail = f'L{a + 11} {y + h} L{tx} {ty} L{a - 11} {y + h}'; d = f'M{x + 10} {y} H{x + w - 10} Q{x + w} {y} {x + w} {y + 10} V{y + h - 10} Q{x + w} {y + h} {x + w - 10} {y + h} {tail} H{x + 10} Q{x} {y + h} {x} {y + h - 10} V{y + 10} Q{x} {y} {x + 10} {y} z'
    else:
        m = min(max(ty, y + 20), y + h - 20); lft = tx < x
        side = (f'V{y + h - 10} Q{x + w} {y + h} {x + w - 10} {y + h} H{x + 10} Q{x} {y + h} {x} {y + h - 10} ' + (f'V{m + 9} L{tx} {ty} L{x} {m - 9} ' if lft else '') + f'V{y + 10}')
        rt = '' if lft else f'V{m - 9} L{tx} {ty} L{x + w} {m + 9} '
        d = f'M{x + 10} {y} H{x + w - 10} Q{x + w} {y} {x + w} {y + 10} {rt}{side} Q{x} {y} {x + 10} {y} z'
    out = f'<path d="{d}" fill="#fff" stroke="{_INK}" stroke-width="2.200"/>'
    for i, l in enumerate(lines):
        t, c = l if isinstance(l, tuple) else (l, _INK)
        out += T(x + w / 2, y + 8 + lh * (i + .74), t, fs, W, fill=c, weight=800)
    return out


_name = lambda x, y, t, W: _lib._txt(x, y, t, 19, W, fill=_PUR, weight=900)
_floor = lambda W, y: f'<path d="M8 {y} H{W - 8}" fill="none" stroke="#c9b48a" stroke-width="3" stroke-linecap="round"/>'


def C_HOOK():
    """The opening: everybody adds 60 rents into one long strip of paper; one question is missing."""
    T = _lib._txt; W, Hh = 640, 520
    tape = ('<path d="M332 346 V424 Q332 432 324 432 H40 Q14 432 14 467 Q14 502 40 502 H620 V474 H40 Q34 474 34 467 Q34 458 40 458 H330 Q352 458 352 436 V346 z" fill="#fffef6" stroke="#8d97ad" stroke-width="1.8"/>'
            + ''.join(T(84 + i * 74, 451, '5,000 +', 18, W, fill='#5d667c', weight=700) for i in range(4)) + ''.join(T(84 + i * 74, 494, '6,000 +', 18, W, fill='#5d667c', weight=700) for i in range(3))
            + T(300, 494, '...', 18, W, fill='#5d667c', weight=700) + T(396, 494, '= 336,000', 20, W, fill=_RED, weight=900))
    case = ('<path d="M-12 47 Q-30 50 -33 62" fill="none" stroke="#f4f6fb" stroke-width="9" stroke-linecap="round"/><path d="M-41 66 V60 H-27 V66" fill="none" stroke="#5b3c29" stroke-width="2.500"/><rect x="-57" y="65" width="46" height="31" rx="4" fill="#a9713a" stroke="#5b3c29" stroke-width="1.6"/><path d="M-57 78 H-11" stroke="#5b3c29" stroke-width="1.2"/>' + _hand(-34, 62, '#f6d2b8'))
    cal = ('<rect x="0" y="31" width="42" height="35" rx="4" fill="#fff" stroke="#5d667c" stroke-width="1.5"/><path d="M1 37 H41" stroke="#c8102e" stroke-width="7"/>'
           + ''.join(f'<circle cx="{9 + a * 8}" cy="{46 + b * 7}" r="2" fill="#8d97ad"/>' for a in range(4) for b in range(3)) + _hand(43, 58) + _hand(-1, 58))
    g = [_ck(_floor(W, 508) + _stall(10, 112, 1.72, W), 2600),
         _ck(_bub(10, 10, 330, ['336,000 יותר מ-290,000.', ('נגמר הדיון!', _RED)], (196, 142), W, 23)),
         _ck(tape, 1200),
         _ck(_shelly(454, 298, 1.75, case, mouth='sly') + _name(476, 428, 'שלילילי', W) + T(395, 446, '290,000', 18, W, fill='#fff', weight=900), 1500),
         _ck(_bub(386, 164, 120, ['במזומן.', 'היום.'], (450, 250), W, 22)),
         _ck(_sari(562, 298, 1.75, cal, mouth='flat', brow=1) + _name(562, 428, 'שרי', W), 1500),
         _ck(_bub(420, 52, 210, ['ומתי כל שקל', ('מגיע?', _RED)], (566, 224), W, 27))]
    return _cm(W, Hh, 'קריקטורה: ניסימיקו מסכם 60 דמי שכירות על סרט נייר ארוך, שלילילי עם מזוודה של 290,000 ש״ח, ושרי עם לוח שנה: ומתי כל שקל מגיע?', g, 1)


def C_TWOCOL():
    """Part 2: the amount changes, so a second column."""
    W, Hh = 560, 400; T = _lib._txt
    sheet = ('<rect x="392" y="196" width="150" height="132" rx="8" fill="#fff" stroke="#8d97ad" stroke-width="2"/><path d="M392 226 H542 M467 196 V328" stroke="#8d97ad" stroke-width="1.8"/>'
             '<rect x="394" y="198" width="72" height="27" fill="#e4f7f3"/><rect x="468" y="198" width="72" height="27" fill="#ece8ff"/>' + T(430, 218, 'שלב 2', 16, W, fill='#0c7f73', weight=900) + T(504, 218, 'שלב 1', 16, W, fill=_PUR, weight=900)
             + T(430, 262, '5,000', 20, W, fill='#0c7f73', weight=800) + T(504, 262, '6,000', 20, W, fill=_PUR, weight=800) + '<path d="M492 296 Q466 318 440 300 M440 300 l11 -2 M440 300 l5 10" fill="none" stroke="#c8102e" stroke-width="3" stroke-linecap="round"/>')
    return _cm(W, Hh, 'קריקטורה: ניסימיקו רוצה שני מחשבונים, ולפי שרי מספיקים מחשבון אחד ושתי עמודות',
               [_ck(_floor(W, 388) + _stall(4, 88, 1.42, W), 2200), _ck(_bub(8, 4, 306, ['5,000, ואחר כך 6,000?', 'אצטרך שני מחשבונים!'], (164, 116), W, 21)),
                _ck(_sari(346, 270, 1.6, '<path d="M14 47 Q24 40 28 30" fill="none" stroke="#8b93a1" stroke-width="8" stroke-linecap="round"/>' + _hand(28, 28)) + _name(346, 384, 'שרי', W), 1300),
                _ck(_bub(330, 62, 214, ['מחשבון אחד.', ('שתי עמודות.', _RED)], (350, 206), W, 23)), _ck(sheet, 900)])


def _ronen(x, y, k):
    """Ronen, dressed for two rates: a winter half for 4% and a beach half for 6%. An original cartoon, drawn at the request of the lecturer."""
    H_ = '#2b1b14'; S_ = '#e6b692'
    hair = ('', f'<path d="M-19.500 -3 Q-20 -14 -15 -17 Q-14 -33 6 -31 Q24 -30 19.500 -3 Q18 -12 13 -15 Q2 -12 -12 -16 Q-17 -12 -19.500 -3 z" fill="{H_}"/>'
                f'<path d="M-19.200 -3 Q-20 15 -9 22.500 Q0 28 9 22.500 Q20 15 19.200 -3 Q17 7 11 8.500 Q5 6 0 8 Q-5 6 -11 8.500 Q-17 7 -19.200 -3 z" fill="{H_}"/>')
    flower = lambda a, b, c: ''.join(f'<circle cx="{a + 2.6 * math.cos(q * 1.257):.1f}" cy="{b + 2.6 * math.sin(q * 1.257):.1f}" r="1.9" fill="{c}"/>' for q in range(5)) + f'<circle cx="{a}" cy="{b}" r="1.5" fill="#fff"/>'
    legs = ('<path d="M-11 60 V88" stroke="#33405e" stroke-width="15"/><path d="M-19 84 H-3 V97 H-25 Q-26 90 -19 89 z" fill="#7a3f22" stroke="#4a2412" stroke-width="1.2"/><path d="M-20 84 H-2" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M11 70 V94" stroke="{S_}" stroke-width="8"/><path d="M1 58 H26 L23 77 H3 z" fill="#e0523a" stroke="#8c2413" stroke-width="1.2"/><path d="M3 96 H22" stroke="#12908a" stroke-width="4" stroke-linecap="round"/><path d="M8 95 Q12 88 16 95" fill="none" stroke="#12908a" stroke-width="2"/>')
    mug = '<rect x="-47" y="27" width="15" height="15" rx="2.5" fill="#fff" stroke="#8d97ad" stroke-width="1.3"/><path d="M-43 23 q-3 -4 0 -8 M-37 23 q-3 -4 0 -8" fill="none" stroke="#8d97ad" stroke-width="1.6" stroke-linecap="round"/>'
    drink = '<path d="M34 16 H50 L46 34 H38 z" fill="#ffb347" stroke="#a85b00" stroke-width="1.2"/><circle cx="50" cy="17" r="5" fill="#ffe066" stroke="#c98a00" stroke-width="1.2"/><path d="M50 12 V22 M45 17 H55" stroke="#c98a00" stroke-width=".8"/><path d="M40 16 L38 9" stroke="#c8102e" stroke-width="1.6" stroke-linecap="round"/>'
    winter = ('<path d="M0 25 H-9 Q-29 29 -28 63 H0 z" fill="#2f5fa8" stroke="#1b3a6d" stroke-width="1.3"/><path d="M-26 40 H0 M-28 51 H0" stroke="#1b3a6d" stroke-width="1.2"/><path d="M-21 38 Q-33 46 -36 42" fill="none" stroke="#2f5fa8" stroke-width="10.500" stroke-linecap="round"/>' + mug + '<circle cx="-33" cy="39" r="5.500" fill="#c8102e"/>'
              '<path d="M0 21 Q-13 20 -14 27 Q-8 34 0 32 z" fill="#c8102e" stroke="#8a0c1f" stroke-width="1"/><path d="M-13 29 L-15 50 H-7 L-5 31 z" fill="#c8102e" stroke="#8a0c1f" stroke-width="1"/>'
              '<path d="M0 -37 Q-26 -36 -23 -10 H0 z" fill="#4a78d0" stroke="#1b3a6d" stroke-width="1.2"/><path d="M-6 -36 Q-9 -24 -8 -15 M-14 -33 Q-17 -24 -16 -15" fill="none" stroke="#1b3a6d" stroke-width="1.1"/><path d="M-25 -16 H0 V-8 H-25 z" rx="3" fill="#8fb4f0" stroke="#1b3a6d" stroke-width="1.1"/><path d="M-20 -16 V-8 M-14 -16 V-8 M-8 -16 V-8" stroke="#1b3a6d" stroke-width=".9"/><path d="M-22 -9 Q-27 2 -23 10 Q-17 10 -18 -8 z" fill="#4a78d0" stroke="#1b3a6d" stroke-width="1"/>')
    summer = ('<path d="M0 25 H9 Q28 29 27 60 H0 z" fill="#ffd166" stroke="#a87400" stroke-width="1.2"/>' + flower(9, 38, '#e0523a') + flower(19, 47, '#12908a') + flower(7, 53, '#8a63d2') + f'<path d="M20 38 Q33 44 40 34" fill="none" stroke="{S_}" stroke-width="7.500" stroke-linecap="round"/>' + drink + f'<circle cx="41" cy="31" r="4.500" fill="{S_}" stroke="#b97f5a" stroke-width="1"/>'
              '<path d="M0 -4 H20" stroke="#e0523a" stroke-width="2.6"/><path d="M2 -5 H17 Q18 6 9.500 7.500 Q2 6.500 2 -5 z" fill="#ffb347" stroke="#e0523a" stroke-width="2.2"/><path d="M5 2 L10 -3 M8 4.500 L14 -2" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>')
    line = '<path d="M0 -44 V98" stroke="#c8102e" stroke-width="1.5" stroke-dasharray="5 4" opacity=".55"/>'
    return f'<g transform="translate({x} {y}) scale({k})">{legs}</g>' + _who(x, y, k, hair, S_, H_, '#2f5fa8', winter + summer + line, mouth='smile')


def C_WEATHER():
    """Part 3: a forecast of the interest rate, and the one who dressed for both of its parts (Shay, 29.12.2026: add Ronen)."""
    W, Hh = 640, 520; T = _lib._txt
    sun = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd166" stroke="#d99a00" stroke-width="1.6"/>' + ''.join(f'<path d="M{x + math.cos(a) * (r + 5):.1f} {y + math.sin(a) * (r + 5):.1f} L{x + math.cos(a) * (r + 13):.1f} {y + math.sin(a) * (r + 13):.1f}" stroke="#d99a00" stroke-width="3" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
    cloud = '<path d="M66 128 q-20 0 -20 -18 q0 -18 20 -18 q6 -20 28 -18 q18 2 22 18 q20 0 20 18 q0 18 -20 18 z" fill="#dbe8ff" stroke="#4a78d0" stroke-width="1.8"/>'
    board = ('<rect x="10" y="16" width="352" height="226" rx="14" fill="#fff" stroke="#1b2d55" stroke-width="3"/><path d="M186 58 V496" stroke="#c8102e" stroke-width="3" stroke-dasharray="9 8"/>'
             + T(186, 46, 'תחזית הריבית', 24, W, fill=_INK, weight=900) + cloud + T(98, 174, '4%', 42, W, fill='#1c4a9c', weight=900) + T(98, 216, 'שנים 1 עד 3', 23, W, fill=_INK, weight=700)
             + sun(274, 104, 24) + T(274, 174, '6%', 42, W, fill='#a83217', weight=900) + T(274, 216, 'שנים 4 עד 6', 23, W, fill=_INK, weight=700))
    arm = '<path d="M-16 47 Q-37 34 -38 -2" fill="none" stroke="#8b93a1" stroke-width="8" stroke-linecap="round"/><path d="M-38 -6 L-76 -36" stroke="#5b3c29" stroke-width="2.600" stroke-linecap="round"/>' + _hand(-38, -6)
    desk = '<path d="M484 398 H632 V496 H484 z" fill="#c98f4e" stroke="#8a5a2b" stroke-width="2"/><path d="M476 386 H638 V402 H476 z" fill="#e2b071" stroke="#8a5a2b" stroke-width="1.8"/>' + T(558, 454, 'שרי', 26, W, fill='#fff', weight=900)
    return _cm(W, Hh, 'קריקטורה: שרי מציגה את תחזית הריבית, 4% ואחר כך 6%. רונן עומד בדיוק על הקו: חצי ממנו במעיל וכובע צמר, וחצי ממנו בבגד ים ובמשקפי שמש',
               [_ck(_floor(W, 496) + board, 1800), _ck(_sari(558, 280, 1.75, arm) + desk, 1400), _ck(_bub(374, 14, 260, ['משנה 4: מתחמם.', 'הסכום זהה, הריבית לא.', ('לא לשכוח עמודה נוספת!', _RED)], (558, 214), W, 22)),
                _ck(_ronen(186, 332, 1.62) + _name(186, 516, 'רונן', W), 2200), _ck(_bub(262, 250, 206, ['מעיל לשנים 1 עד 3,', 'בגד ים לשנים 4 עד 6.', ('אני מוכן!', _RED)], (222, 340), W, 20.5))])


def C_PENSION():
    """Part 4: the young saver and the pensioner are the same person."""
    W, Hh = 560, 400; T = _lib._txt
    coin = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="13" ry="13" fill="#ffd166" stroke="#a87400" stroke-width="1.8"/>' + T(x, y + 6, '₪', 16, W, fill='#7a5200', weight=900)
    yng = _who(92, 236, 1.75, _CURL('#6b3f22'), '#edbd98', '#46301f', '#25a65f', '<path d="M14 47 Q30 44 38 30" fill="none" stroke="#25a65f" stroke-width="8" stroke-linecap="round"/>' + _hand(38, 30))
    old = _who(456, 236, 1.75, _CURL(_gr), '#edbd98', '#9aa3b5', '#4a78d0', '<circle cx="-8" cy="1.500" r="6.500" fill="none" stroke="#33405e" stroke-width="1.4"/><circle cx="8" cy="1.500" r="6.500" fill="none" stroke="#33405e" stroke-width="1.4"/><path d="M-1.500 1 H1.500" stroke="#33405e" stroke-width="1.4"/><path d="M-20 47 Q-30 52 -34 60" fill="none" stroke="#4a78d0" stroke-width="8" stroke-linecap="round"/>' + _hand(-34, 61), mouth='oh', age=True, brow=2)
    axis = '<path d="M40 356 H520 M520 356 l-12 -7 M520 356 l-12 7" fill="none" stroke="#1b2d55" stroke-width="3" stroke-linecap="round"/><path d="M92 348 V364 M274 348 V364 M456 348 V364" stroke="#1b2d55" stroke-width="3"/>' + T(92, 386, 'גיל 20', 19, W, fill=_INK, weight=800) + T(274, 386, 'יום הפרישה', 19, W, fill=_INK, weight=800) + T(456, 386, 'גיל 80', 19, W, fill=_INK, weight=800)
    fly = coin(196, 262) + coin(236, 238) + coin(280, 230) + ''.join(coin(330 + (i % 3) * 27 - (i // 3) * 4, 330 - (i // 3) * 24) for i in range(8))
    return _cm(W, Hh, 'קריקטורה: עמית בגיל 20 שולחת כסף לעמית בגיל 80. הגיע הרבה יותר, כי התשואה עבדה בדרך',
               [_ck(axis, 700), _ck(yng, 1200), _ck(_bub(8, 28, 238, ['שלחתי לך 1,000', 'בכל חודש!'], (104, 176), W, 22)), _ck(fly, 1300), _ck(old, 1200),
                _ck(_bub(312, 14, 236, ['הגיע הרבה יותר!', 'מה עשית בדרך?'], (456, 172), W, 22)), _ck(_bub(158, 122, 196, ['כלום.', ('התשואה עבדה.', _RED)], (140, 222), W, 22))])


def C_LOAN():
    """Part 5: the money comes first, the payments after it."""
    W, Hh = 560, 400; T = _lib._txt
    desk = '<path d="M20 300 H250 V384 H20 z" fill="#c98f4e" stroke="#8a5a2b" stroke-width="2"/><path d="M12 290 H258 V304 H12 z" fill="#e2b071" stroke="#8a5a2b" stroke-width="1.6"/><rect x="70" y="318" width="130" height="38" rx="7" fill="#1b2d55"/>' + T(135, 345, 'הבנק', 23, W, fill='#fff', weight=900)
    clerk = _who(120, 206, 1.7, _SHORT(_dk), '#e8b48f', _dk, '#33405e', '<path d="M-4 27 L0 33 L4 27 L2 50 L0 54 L-2 50 z" fill="#c8102e"/>', mouth='sly')
    bag = '<path d="M-14 47 Q-26 52 -24 62" fill="none" stroke="#f0a040" stroke-width="8" stroke-linecap="round"/><path d="M-40 62 Q-50 84 -40 94 H-10 Q0 84 -10 62 z" fill="#d9b27c" stroke="#94692f" stroke-width="1.5"/><path d="M-36 62 Q-25 54 -14 62" fill="none" stroke="#94692f" stroke-width="2"/>' + _hand(-24, 62)
    man = _who(424, 226, 1.75, _CURL('#7a4a26'), '#f6d2b8', '#46301f', '#f0a040', bag, mouth='smile', brow=1)
    papers = ''.join(f'<rect x="{478 + i * 3}" y="{372 - i * 7}" width="62" height="8" rx="2" fill="#fff" stroke="#8d97ad" stroke-width="1.1"/>' for i in range(9))
    return _cm(W, Hh, 'קריקטורה: הלווה מקבל 100,000 ואומר להתראות. הבנק: להתראות ב-60 ההחזרים הבאים',
               [_ck(_floor(W, 388) + desk, 800), _ck(clerk, 1200), _ck(man + T(380, 368, '100,000', 17, W, fill='#5b3c29', weight=900), 1400), _ck(_bub(316, 22, 236, ['100,000 היום?', 'תודה, ולהתראות!'], (424, 168), W, 23)),
                _ck(_bub(10, 36, 262, ['להתראות', ('ב-60 ההחזרים הבאים.', _RED)], (122, 152), W, 23)), _ck(papers, 900)])


exec(_borrow('content_l8b.py', ('_nn',)))


# ---- 29.12.2026, asked by Shay after the lesson: two small caricatures that stand beside the question of a board (slides 14 and 15). Original drawings.
def _car(W, Hh, aria, s):
    return f'<svg dir="ltr" viewBox="0 0 {W} {Hh}" role="img" aria-label="{aria}">{s}</svg>'


def _cbub(x, y, w, lines, tip, fs):
    """A bubble whose words are centred here: _txt would move a long line to the edge of the drawing."""
    return re.sub(r'<text[^>]*></text>', '', _bub(x, y, w, [''] * len(lines), tip, 9999, fs)) + ''.join(_tx(x + w / 2, round(y + 8 + fs * 1.32 * (i + .74), 1), l[0] if isinstance(l, tuple) else l, fs, l[1] if isinstance(l, tuple) else _INK, 800) for i, l in enumerate(lines))


def _pot(x, y, k, c, d):
    """A pot on a shelf; (x, y): the middle of its bottom."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-24 -20 H24 V-5 Q24 0 18 0 H-18 Q-24 0 -24 -5 z" fill="{c}" stroke="{d}" stroke-width="1.8"/><path d="M-26 -20 H26 Q22 -29 0 -30 Q-22 -29 -26 -20 z" fill="{c}" stroke="{d}" stroke-width="1.8"/>'
            f'<circle cx="0" cy="-33" r="3.4" fill="{d}"/><path d="M-24 -14 h-8 M24 -14 h8" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/></g>')


def CAR_SARI():
    """Slide 14: Sari with her back to us, solving at the kitchen shelf. The solution is on our side, and she does not turn round."""
    W, Hh = 440, 176; T = _lib._txt; H_, D_ = '#c79257', '#8f5f2c'
    shelf = '<path d="M168 66 H434 V75 H168 z" fill="#fff" stroke="#8d97ad" stroke-width="1.8"/>' + _pot(204, 66, .92, '#33405e', '#1b2433') + _pot(392, 66, 1.05, '#c8321e', '#7a1711') + '<path d="M250 66 V40 h20 V66 z" fill="#e9b04c" stroke="#9a6414" stroke-width="1.6"/><path d="M247 34 h26 v7 h-26 z" fill="#9a6414"/>'
    back = ('<g transform="translate(318 74) scale(1.5)"><path d="M-27 66 Q-28 29 -9 25 H9 Q28 29 27 66 z" fill="#2f3a55" stroke="#1b2433" stroke-width="1.3"/>'
            + '<path d="M20 40 Q36 36 38 16" fill="none" stroke="#2f3a55" stroke-width="9" stroke-linecap="round"/>' + _hand(38, 14) + '<path d="M36 18 L46 -6" stroke="#e8960c" stroke-width="3.2" stroke-linecap="round"/><path d="M46 -6 L47.5 -10" stroke="#33241b" stroke-width="2.2" stroke-linecap="round"/>'
            + '<rect x="-6" y="14" width="12" height="14" rx="5" fill="#edbd98"/><path d="M-19 1 q-5 -1 -4 4 q1 5 5 4 M19 1 q5 -1 4 4 q-1 5 -5 4" fill="#edbd98" stroke="#b97f5a" stroke-width="1.2"/>'
            + f'<path d="M-20 4 Q-24 -27 0 -28 Q24 -27 20 4 Q17 19 0 20 Q-17 19 -20 4 z" fill="{H_}" stroke="{D_}" stroke-width="1.3"/><path d="M-14 10 Q-12 -6 -3 -12 M14 10 Q12 -6 3 -12 M-17 -4 Q-10 -14 -3 -14 M17 -4 Q10 -14 3 -14" fill="none" stroke="{D_}" stroke-width="1.1" stroke-linecap="round"/>'
            + f'<path d="M-5 -13 Q-15 8 -9 26 Q-5 38 3 44 Q2 36 8 28 Q15 10 5 -13 z" fill="{H_}" stroke="{D_}" stroke-width="1.3"/><path d="M-2 -8 Q-7 12 -2 32 M3 -8 Q8 10 4 27" fill="none" stroke="{D_}" stroke-width="1" stroke-linecap="round"/><rect x="-6.500" y="-17" width="13" height="6" rx="3" fill="#c8102e" stroke="#7a1711" stroke-width="1"/></g>')
    sheet = '<g transform="translate(62 148) rotate(-5)"><path d="M-44 -22 H44 V24 H-44 z" fill="#fff" stroke="#5d667c" stroke-width="1.8"/><path d="M-34 8 H34 M-34 16 H18" stroke="#b9c2d6" stroke-width="2.4" stroke-linecap="round"/></g>' + T(62, 146, 'הפתרון', 20, W, fill='#c8102e', weight=900)
    return _car(W, Hh, 'קריקטורה: שרי עם הגב אלינו, מול מדף סירים, בלי להציץ בדף הפתרון שמונח מאחור', shelf + '<path d="M4 173 H436" stroke="#c9b48a" stroke-width="2.6" stroke-linecap="round"/>' + sheet + back
                + '<rect x="341" y="146" width="44" height="24" rx="8" fill="#fff" stroke="#5b3be0" stroke-width="1.6"/>' + T(363, 164, 'שרי', 18, W, fill=_PUR, weight=900) + _cbub(112, 84, 146, ['פותרים לבד,', ('בלי להציץ!', _RED)], (288, 104), 20))


def CAR_MIKA():
    """Slide 15: Mika and one thousand yogurts, one at the end of every day: a series."""
    W, Hh = 440, 176; T = _lib._txt; H_, S_ = '#9a6a3c', '#f3cba8'
    cup = lambda x, y, k=1, c='#4a78d0': f'<g transform="translate({x} {y}) scale({k})"><path d="M-13 -22 H13 L10 0 H-10 z" fill="#fff" stroke="#5d667c" stroke-width="1.5"/><path d="M-12 -15 H12 L11 -6 H-11 z" fill="{c}"/><path d="M-14.500 -25 H14.500 V-21 H-14.500 z" fill="{c}" stroke="#33405e" stroke-width="1"/></g>'
    C_ = ('#4a78d0', '#e07a9a', '#25a65f', '#8a63d2', '#e8960c')
    tower = lambda x, n, s=0: ''.join(cup(x + (1.6 if i % 2 else -1.6), 172 - i * 25, 1, C_[(i + s) % 5]) for i in range(n))
    left = tower(192, 5, 1) + tower(161, 3, 3)
    right = tower(304, 4, 2) + tower(336, 6, 0) + tower(368, 7, 3) + tower(400, 6, 1) + tower(430, 7, 4)
    arms = ('<path d="M-19 42 Q-34 46 -26 55 L-10 53" fill="none" stroke="#e07a9a" stroke-width="8.500" stroke-linecap="round" stroke-linejoin="round"/><path d="M19 42 Q36 44 27 27" fill="none" stroke="#e07a9a" stroke-width="8.500" stroke-linecap="round"/>' + f'<path d="M27 24 L10 14.500" stroke="#8d97ad" stroke-width="2.600" stroke-linecap="round"/><ellipse cx="7" cy="13.500" rx="5.500" ry="3.400" fill="#fff" stroke="#8d97ad" stroke-width="1.2"/>' + _hand(27, 25, S_)
            + '<g transform="translate(-3 62) scale(.95)"><path d="M-13 -22 H13 L10 0 H-10 z" fill="#fff" stroke="#5d667c" stroke-width="1.5"/><path d="M-12 -15 H12 L11 -5 H-11 z" fill="#4a78d0"/></g>' + _hand(-15, 53, S_) + '<circle cx="-13" cy="9" r="3.600" fill="#f0a58c" opacity=".7"/><circle cx="14" cy="8" r="3.600" fill="#f0a58c" opacity=".7"/>')
    who = _who(248, 74, 1.5, (_LONG(H_)[0] + f'<path d="M-12 -14 Q-30 -10 -27 16 Q-26 30 -20 34 Q-22 10 -14 -2 z" fill="{H_}"/>', _LONG(H_)[1]), S_, '#5b3c29', '#e07a9a', arms, mouth='oh', brow=2)
    flag = '<path d="M368 0 V-1" stroke="none"/><rect x="316" y="146" width="104" height="26" rx="8" fill="#c8102e" stroke="#fff" stroke-width="2"/>' + T(368, 165, 'יוגורט 1,000', 17, W, fill='#fff', weight=900)
    return _car(W, Hh, 'קריקטורה: מיקה אוכלת יוגורט, מוקפת במגדלים של גביעים. אלף יוגורטים, אחד בתום כל יום: זו סדרה', '<path d="M4 173 H436" stroke="#c9b48a" stroke-width="2.6" stroke-linecap="round"/>' + left + right + flag + who
                + '<rect x="224" y="150" width="50" height="22" rx="8" fill="#fff" stroke="#5b3be0" stroke-width="1.6"/>' + T(249, 167, 'מיקה', 17, W, fill=_PUR, weight=900) + _cbub(4, 6, 174, ['יוגורט אחד בכל יום,', '1,000 ימים.', ('זו סדרה!', _RED)], (226, 82), 18))


CAR9 = {'mchg': CAR_SARI, 'lrc': CAR_MIKA}      # key of a board: the caricature beside its question
