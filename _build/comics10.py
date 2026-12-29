# Lesson 10 (29.12.2026): the drawings of the loans. One character runs through them: ״החוב״, a monster that eats interest by its size (it was introduced in
# lesson 9). Every scene shows what happens, with no play on words. Original drawings. Scenes of the boards: 250 by 250, as in comics9d.py.
_spoon = lambda x, y, r, s, t='': _grp(f'translate({x} {y}) rotate({r}) scale({s})', _ln9('M0 0 V-40', '#8d97ad', 6) + '<ellipse cx="0" cy="-58" rx="17" ry="23" fill="#dfe4f0" stroke="#5d667c" stroke-width="2.4"/>' + (_tx(0, -53, t, 15, '#33405e') if t else ''))
_fee9 = lambda x, y, s=1, t='עמלה': _grp(f'translate({x} {y}) scale({s})', _ln9('M-9 18 L-14 30 M9 18 L16 28', '#a87400', 4.5) + '<circle cx="0" cy="0" r="22" fill="#ffd166" stroke="#a87400" stroke-width="2.4"/><circle cx="-7" cy="-7" r="2.8" fill="#33241b"/><circle cx="7" cy="-7" r="2.8" fill="#33241b"/>' + _tx(0, 9, t, 12.5, '#5b3c00'))
_glass = '<path d="M-16 -6 h13 v8 q-6 5 -13 0 z M3 -6 h13 v8 q-6 5 -13 0 z" fill="#1b2433"/><path d="M-4 -4 h8" stroke="#1b2433" stroke-width="2.4"/>'
_shades = '<path d="M-25 -26 h23 v12 q-11 8 -23 0 z M2 -26 h23 v12 q-11 8 -23 0 z" fill="#1b2433"/><path d="M-3 -23 h6" stroke="#1b2433" stroke-width="3"/>'
_pool = '<path d="M0 226 Q30 218 62 226 T124 226 T186 226 T250 226 V250 H0 z" fill="#8fc7ff" stroke="#3b7fc4" stroke-width="2"/>'
_flag10 = lambda x, y, h, t, c='#c8102e': _ln9(f'M{x} {y} V{y - h}', '#5b3c29', 4) + f'<path d="M{x} {y - h} h42 l-5 12 l5 12 h-42 z" fill="{c}" stroke="#5d0f1a" stroke-width="1.4"/>' + _tx(x + 20, y - h + 17, t, 15, '#fff')
_slip = lambda x, y, t, r=0: _grp(f'translate({x} {y}) rotate({r})', '<path d="M-25 -30 H25 V28 l-6 -5 l-6 5 l-6 -5 l-7 5 l-6 -5 l-6 5 l-6 -5 l-7 5 z" fill="#fff" stroke="#8d97ad" stroke-width="1.6"/>' + _tx(0, -8, 'החזר', 13, '#5d667c') + _tx(0, 12, t, 17))
_roll = lambda x, y: f'<path d="M{x} {y} q-14 18 4 34 q22 16 2 38" fill="none" stroke="#fffef6" stroke-width="30"/>'

SC10 = {
    'ln1': (lambda: _floor9() + _debt(74, 234, .98, 'smile') + _p9('m', 192, 146, .86, 'smile', _arm9(-1, -30, 10) + _arm9(1, 36, 6)) + _slip(166, 146, '36', -10) + _b9(10, 4, ['כבר 36 החזרים מתוך 60!', 'בטח כמעט סיימנו.'], (186, 116)),
            lambda: _floor9() + _debt(88, 234, 1.06, 'open') + _bowl(176, 206, 60, 'ריבית', 14) + _p9('r', 214, 136, .74, 'smile', _SIGN9(-1), legs='') + _b9(6, 2, ['בהתחלה החוב גדול,', 'ואוכל הרבה ריבית.'], (208, 110), red=True) + _bowl(176, 206, 60, 'ריבית', 14),
            lambda: _floor9() + _debt(96, 234, 1.12, 'full') + _bowl(198, 214, 58, '') + _bowl(198, 192, 54, '') + _bowl(198, 172, 50, '') + _b9(20, 24, ['שליש ממה ששילמתם', 'ב-36 החזרים אכלתי אני.'], (108, 128))),
    'row': (lambda: _floor9() + _p9('m', 84, 146, .88, 'smile', _arm9(-1, -34, 8) + _arm9(1, 44, 10)) + _slip(134, 152, '75', 6) + _ln9('M112 126 L158 176 M158 126 L112 176', '#d4281e', 6) + _debt(210, 234, .62, 'sad') + _b9(6, 4, ['75 כבר מאחוריי.', 'נשארו 120 - 75 = 45!'], (86, 116)),
            lambda: _floor9() + _debt(84, 234, .86, 'open') + _slip(150, 172, '75', -8) + _p9('r', 212, 146, .82, 'smile', _SIGN9(-1)) + _b9(6, 2, ['75 עוד לא שולם,', 'ולכן גם הוא נספר: 46.'], (208, 118), red=True),
            lambda: _floor9() + _p9('m', 66, 164, .8, 'oh', legs='', extra=_drop(-26, -10)) + '<path d="M8 236 Q2 196 34 204 Q58 186 88 202 Q122 196 124 236 z" fill="#fffef6" stroke="#8d97ad" stroke-width="1.8"/>' + ''.join(_ln9(f'M{20 + i % 2 * 6} {212 + i * 6} H{104 - i % 3 * 8}', '#b9c2d6', 1.8) for i in range(4)) + _tx(66, 230, 'שורה 58', 14, '#5d667c')
            + _p9('r', 194, 148, .84, 'smile', _arm9(-1, -34, 18) + _arm9(1, 34, 18)) + _box(150, 160, 90, 22, '#fff', '#12908a', 3, 2) + _tx(195, 176, 'שורה 75', 14.5) + _b9(74, 8, ['בונים 74 שורות?', 'כתבתי רק אחת.'], (192, 120))),
    'gr': (lambda: _pool + _p9('m', 96, 142, .88, 'smile', _arm9(-1, -40, 26) + _arm9(1, 36, 14), extra=_glass) + '<ellipse cx="96" cy="204" rx="54" ry="18" fill="#ffd166" stroke="#a87400" stroke-width="2.2"/>' + _debt(206, 214, .5, 'smile', '') + _pool.replace('M0 226', 'M150 226') + _b9(4, 4, ['3 חודשים בלי החזרים.', 'גם החוב נח!'], (98, 112)),
           lambda: _floor9() + _debt(82, 234, .98, 'open') + _bowl(158, 210, 48, '1') + _bowl(158, 188, 44, '2') + _bowl(158, 168, 40, '3') + _p9('r', 212, 146, .82, 'smile', _SIGN9(-1)) + _b9(6, 2, ['החוב לא בחופשה.', 'הוא אוכל בכל חודש.'], (208, 118), red=True),
           lambda: _pool + _debt(126, 232, 1.3, 'smile', extra=_shades) + _b9(30, 12, ['איזו חופשה!', 'עליתי 1,507.51 ש״ח.'], (126, 108))),
    'lnr': (lambda: _floor9() + _p9('m', 190, 146, .86, 'smile', _arm9(-1, -46, 12) + _arm9(1, 34, 12)) + _box(18, 128, 118, 96, '#fff', '#5d667c', 6, 2) + '<path d="M19 146 V134 q0 -5 5 -5 H130 q5 0 5 5 V146 z" fill="#c8102e"/>' + _tx(77, 143, '4 השנים שעברו', 13, '#fff') + _tx(56, 194, '4%', 26, '#8d97ad') + _ln9('M34 186 H80', '#d4281e', 4) + _tx(106, 194, '6%', 26, '#d4281e') + _ln9('M150 156 L128 168', '#d4281e', 6) + _b9(10, 4, ['היום 6%? אז נתקן', 'גם את העבר ל-6%!'], (184, 116)),
            lambda: _floor9() + _debt(84, 234, .92, 'smile') + _spoon(150, 226, 16, .82, '4%') + _p9('r', 212, 146, .82, 'smile', _SIGN9(-1)) + _b9(6, 2, ['מה שכבר נאכל,', 'נאכל לפי 4%.'], (208, 118), red=True),
            lambda: _floor9() + _debt(98, 234, 1.04, 'open') + _spoon(186, 230, 14, 1.35, '6%') + _b9(22, 14, ['מהיום קיבלתי', 'כף גדולה יותר!'], (104, 130))),
    'pre': (lambda: _floor9() + _page9(80, 170, ['60', 'החזרים'], -4, 74, 66, 17) + _p9('m', 176, 146, .86, 'smile', _arm9(-1, -42, 20) + _arm9(1, 38, 2)) + _page9(222, 122, ['17'], 18, 34, 38, 16) + _ln9('M200 104 l-8 -8 M236 96 l5 -9', '#8d97ad', 3) + _b9(4, 4, ['50,000 הם כמעט 17', 'החזרים. נשארו 43!'], (172, 116)),
            lambda: _floor9() + '<path d="M22 228 Q6 168 40 132 L44 106 L64 122 Q80 116 96 122 L116 106 L120 132 Q152 168 138 228 z" fill="none" stroke="#8a63d2" stroke-width="3" stroke-dasharray="8 7"/>' + _debt(80, 234, .7, 'sad') + _p9('r', 212, 146, .82, 'smile', _SIGN9(-1)) + _b9(6, 2, ['החוב קטן יותר,', 'וגם הריבית עליו.'], (208, 118), red=True),
            lambda: _floor9() + _box(6, 120, 62, 114, '#e2b071', '#7d4f1f', 3, 2.2) + '<circle cx="58" cy="180" r="4" fill="#7d4f1f"/>' + _tx(37, 150, 'יציאה', 16, '#5b2c00') + _debt(136, 234, .74, 'smile') + _case(182, 190, 56, 42, ['']) + _b9(56, 14, ['אני הולך 21 חודשים', 'לפני הזמן. ביי!'], (138, 152))),
    'ref': (lambda: _floor9() + _p9('m', 84, 146, .86, 'smile', _arm9(-1, -40, -2) + _arm9(1, 34, 34), 'walk') + _case(94, 178, 82, 50, ['היתרה']) + _fee9(214, 200, 1) + _wind(236, 188) + _b9(4, 4, ['עוברים בנק!', 'לוקחים רק את היתרה.'], (84, 116)),
            lambda: _floor9() + _case(22, 170, 118, 62, ['היתרה', 'ועוד העמלה'], fs=16) + _fee9(82, 146, .95) + _box(23, 170, 116, 14, '#c98f4e', '#7d4f1f', 4, 0) + _p9('r', 204, 146, .82, 'smile', _SIGN9(-1)) + _b9(6, 2, ['גם על העמלה', 'משלמים ריבית.'], (200, 118), red=True),
            lambda: _floor9() + _box(6, 106, 76, 128, '#4a78d0', '#27447f', 5, 2.2) + _tx(44, 130, 'בנק חדש', 15, '#fff') + _box(26, 160, 36, 74, '#27447f', '#1b2d55', 3, 0) + _debt(156, 234, .86, 'sad') + _bowl(222, 212, 38, '4%', 14) + _b9(56, 12, ['בבנק הישן', 'נתנו לי 6%!'], (158, 146))),
    'ref2': (lambda: _floor9() + _p9('m', 104, 142, .9, 'smile', _arm9(-1, -34, 12) + _arm9(1, 40, -12)) + _sack(142, 128, .44, '2,352') + _box(176, 176, 66, 56, '#fff', '#5d667c', 3, 1.8) + _tx(209, 196, 'חוזה', 15) + _ln9('M186 206 H232 M186 216 H216', '#b9c2d6', 2) + _b9(4, 4, ['השק קל יותר!', 'איפה חותמים?'], (102, 112)),
             lambda: '<path d="M4 232 H146 Q236 228 210 198 Q190 178 236 168" fill="none" stroke="#c9b48a" stroke-width="14" stroke-linecap="round"/><path d="M4 232 H146 Q236 228 210 198 Q190 178 236 168" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="8 8"/>' + _flag10(112, 226, 58, '60', '#25a65f') + _flag10(206, 166, 50, '96')
             + _p9('r', 52, 142, .82, 'smile', _SIGN9(1)) + _b9(4, 2, ['השק קל, והדרך ארוכה:', '96 חודשים, ולא 60.'], (54, 114), red=True),
             lambda: _floor9() + _flag10(6, 234, 84, '60', '#25a65f') + _p9('m', 128, 146, .9, 'flat', _arm9(1, 38, 6), 'walk', '<path d="M-15 10 Q-20 46 0 62 Q20 46 15 10 Q0 24 -15 10 z" fill="#e8ecf4" stroke="#8d97ad" stroke-width="1.6"/><path d="M-7 14 Q0 18 7 14" fill="none" stroke="#8c2f2a" stroke-width="2"/>') + _sack(172, 150, .4, '2,352') + _b9(46, 6, ['כולם סיימו ב-60.', 'לי נשארו עוד 36.'], (128, 116))),
}


def A_DUO10():
    W, Hh = 290, 184
    return _cm(W, Hh, 'איור: מהר ממהר, רגע עוצרת עם תמרור', [_ck(_mahar(72, 112, 1.12), 1500), _ck(_bub(4, 2, 134, ['נשארו 14,391!'], (72, 68), W, 17), 600),
                                                       _ck(_rega(218, 114, 1.12, -1), 1600), _ck(_bub(150, 2, 136, ['רגע! והריבית?'], (222, 70), W, 17), 600)], .8)


def C_HOOK10():
    """Three payments were made, and the balance is higher than what is left by a simple subtraction. The empty bowls say who ate the difference."""
    W, Hh = 640, 520; T = _lib._txt
    desk = '<path d="M350 330 H624 V500 H350 z" fill="#c98f4e" stroke="#8a5a2b" stroke-width="2"/><path d="M340 316 H634 V334 H340 z" fill="#e2b071" stroke="#8a5a2b" stroke-width="1.8"/><rect x="440" y="358" width="110" height="42" rx="7" fill="#1b2d55"/>' + T(495, 387, 'הבנק', 25, W, fill='#fff', weight=900)
    clerk = _who(500, 222, 1.8, _SHORT(_dk), '#e8b48f', _dk, '#33405e', '<path d="M-4 27 L0 33 L4 27 L2 50 L0 54 L-2 50 z" fill="#c8102e"/>', mouth='flat')
    hat = '<path d="M-19 -13 V-26 Q-32 -30 -26 -41 Q-18 -50 -8 -43 Q0 -53 9 -43 Q20 -50 26 -40 Q31 -29 19 -26 V-13 z" fill="#fff" stroke="#8d97ad" stroke-width="1.4"/>'
    apron = '<path d="M-10 26 V34 H10 V26 M-13 34 H13 V58 H-13 z" fill="#fff" stroke="#8d97ad" stroke-width="1.3"/>' + _ARM('M19 41 Q34 40 40 24', '#e07a9a') + _hand(41, 21, '#f6d2b8')
    owner = _who(112, 268, 1.9, (_LONG('#7a4a26')[0], _LONG('#7a4a26')[1] + hat) if isinstance(_LONG('#7a4a26'), tuple) else _LONG('#7a4a26'), '#f6d2b8', '#46301f', '#e07a9a', apron, mouth='smile', brow=1)
    slips = ''.join(_slip(x, y, t, r) for x, y, t, r in ((176, 256, '1', -12), (204, 246, '2', 2), (232, 256, '3', 14)))
    bowls = ''.join(_bowl(x, y, 58, 'ריבית', 14).split('/>', 1)[1] for x, y in ((348, 470), (350, 446), (352, 422)))
    return _cm(W, Hh, 'קריקטורה: בעלת המאפייה עם שלוש קבלות, הבנק אומר שנשארו 21,762, והחוב, מפלצת עגולה, עומד ליד שלוש קערות ריבית ריקות ומעמיד פנים שאינו יודע דבר',
               [_ck(_floor(W, 504) + desk, 1000), _ck(clerk, 1200), _ck(owner + slips, 2000), _ck(_bub(6, 8, 286, ['שילמתי 35,609.', ('נשארו 14,391!', _RED)], (112, 190), W, 25)), _ck(_bub(368, 34, 262, ['אצלנו רשום', ('שנשארו 21,762.', _RED)], (500, 156), W, 25)),
                _ck(_debt(262, 502, 1.42, 'full') + bowls, 1600), _ck(_bub(24, 392, 158, ['אני?', 'לא יודע כלום.'], (212, 452), W, 21))], 1)


def C_BYE10():
    """The end: the debt gets smaller with every question that is solved."""
    W, Hh = 900, 190
    return _cm(W, Hh, 'קריקטורה: החוב הולך וקטן, מפלצת אחרי מפלצת, והקטנה ביותר נפרדת לשלום', [_ck(_floor(W, 178) + ''.join(_debt(x, 176, s, m, '') for x, s, m in ((816, .9, 'open'), (676, .76, 'smile'), (554, .62, 'smile'), (450, .48, 'smile'), (366, .36, 'sad'))), 1700),
               _ck(_debt(280, 176, .27, 'sad', '') + _bub(20, 14, 214, ['שש שאלות,', ('ואני נעלם!', _RED)], (262, 142), W, 23))])


def C_CHG():
    """Part 2: the rate changes in the middle, and the monster gets a bigger spoon."""
    W, Hh = 560, 400; T = _lib._txt
    sign = _ln9('M94 236 V384', '#5b3c29', 9) + '<rect x="14" y="152" width="162" height="92" rx="12" fill="#fff" stroke="#1b2d55" stroke-width="3"/>' + T(95, 180, 'ריבית לשנה', 19, W, fill=_INK, weight=800) + T(58, 224, '4%', 31, W, fill='#8d97ad', weight=900) + _ln9('M32 213 H84', '#d4281e', 5) + T(130, 225, '6%', 35, W, fill='#c4281e', weight=900)
    man = _who(470, 232, 1.7, _CURL('#3a2416'), '#edbd98', '#46301f', '#25a65f', _ARM('M-19 41 Q-32 30 -20 14', '#25a65f') + _hand(-19, 12) + _ARM('M19 41 Q32 30 20 14', '#25a65f') + _hand(19, 12), mouth='oh', brow=3, look=-2) + _ln9('M452 328 V380 M488 328 V380', '#33405e', 15) + _ln9('M446 384 h-12 M494 384 h12', '#7a3f22', 11)
    return _cm(W, Hh, 'קריקטורה: הריבית בשלט עולה מ-4% ל-6%, החוב מקבל כף גדולה יותר, והלווה תופס את הראש',
               [_ck(_floor(W, 388) + sign, 1300), _ck(_debt(272, 386, 1.4, 'open') + _spoon(196, 380, -10, 1.7, '6%'), 1700), _ck(_bub(196, 60, 164, ['איזה יופי.', ('כף גדולה!', _RED)], (272, 244), W, 23)), _ck(man, 1400), _ck(_bub(366, 16, 188, ['ומה יקרה', 'להחזר שלי?'], (470, 164), W, 23))])


def C_REF():
    """Part 3: another bank. The debt comes along, and the fee gets on without being asked."""
    W, Hh = 560, 400; T = _lib._txt
    bank = lambda x, t, r, c: f'<path d="M{x} 212 H{x + 128} V386 H{x} z" fill="{c}" stroke="#1b2d55" stroke-width="2"/><path d="M{x - 8} 212 L{x + 64} 164 L{x + 136} 212 z" fill="{c}" stroke="#1b2d55" stroke-width="2"/><rect x="{x + 42}" y="312" width="44" height="74" fill="#1b2d55"/>' + T(x + 64, 242, t, 19, W, fill='#fff', weight=900) + T(x + 64, 284, r, 33, W, fill='#ffd166', weight=900)
    man = _who(300, 226, 1.45, _LONG('#5b3c29'), '#edbd98', '#46301f', '#4a78d0', _ARM('M-19 41 Q-34 44 -40 56', '#4a78d0') + _hand(-41, 58) + _ARM('M19 41 Q34 44 42 56', '#4a78d0') + _hand(43, 58), mouth='smile') + _ln9('M290 310 L270 380 M312 310 L334 380', '#33405e', 14) + _ln9('M266 384 h-13 M336 384 h-13', '#7a3f22', 10)
    return _cm(W, Hh, 'קריקטורה: לווה עוברת מבנק של 6% לבנק של 4%. החוב בא איתה, והעמלה מצטרפת',
               [_ck(_floor(W, 388) + bank(424, 'הבנק הישן', '6%', '#7d88a3') + bank(10, 'בנק חדש', '4%', '#2f8f6b'), 1600), _ck(man + _case(206, 312, 68, 46, ['']), 1500), _ck(_bub(196, 24, 178, [('עוברים בנק!', _INK)], (300, 160), W, 24)),
                _ck(_ln9('M362 308 Q378 330 366 342', '#5b3c29', 4) + _debt(392, 386, .84, 'sad'), 1200), _ck(_bub(382, 88, 170, ['גם אני בא.', ('אבל שם רק 4%!', _RED)], (396, 296), W, 21)), _ck(_fee9(184, 352, .95), 800), _ck(_bub(26, 88, 158, ['וגם אני,', ('העמלה!', _RED)], (184, 328), W, 21))])
