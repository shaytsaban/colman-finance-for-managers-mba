# Lesson 8, part 3 (22.12.2026: lesson 8 stopped after Noa, slide 19; the other seven rungs moved to lesson 9, content_l9b.py): one rule (stop at
# every change), "where do we stop?" on today's stories, the ladder of the homework, Noa, and how a choice between alternatives is closed.
# Fictional stories. Every value is checked by an assert.
_m = lambda r: (1 + r) ** (1 / 12) - 1
assert round(_fin.PV(_m(0.07), 60, 3000, 0), 2) == -152284.99 and round(_fin.PV(_m(0.07), 12, 0, -_fin.PV(_m(0.07), 48, 4000, 0)), 2) == -156765.17

# ================================================================ part 3: stop at every change; a choice, closed to the end
opener(3, 'עוצרים בכל שינוי, ובוחרים', 'שאלת החלק: מה עושים כשמשהו משתנה בדרך, ואיך בוחרים בין שתי חלופות?',
       ['כלל אחד: עוצרים בכל שינוי', '״איפה עוצרים?״: חמש שאלות קצרות', 'נועה: חוזה שמתחיל מיד, מול חוזה שמתחיל מאוחר', 'בחירה עד הסוף: ערך מוחלט, גבוה או נמוך, ומדוע'], 50,
       note='במפגש 7 היו לכל היותר שני שלבים: הסדרה, והדרך להיום. היום יש עמודה לכל קטע של הציר שבו לא משתנה כלום.')

# Shay in class, 22.12.2026: the seller of slide 11 with Mika, 8, who buys from him. An original cartoon, no photo. Deck only. Their talk is the
# rule of the slide: one a day until day 3, two a day from day 4, so the stop is day 3.
def _mika():
    T = _lib._txt; W, Hh = 470, 182
    arm = ('<path d="M148 122 Q174 130 196 121" fill="none" stroke="#b9c1d4" stroke-width="15" stroke-linecap="round"/><path d="M148 122 Q174 130 196 121" fill="none" stroke="#fff" stroke-width="12.500" stroke-linecap="round"/>'
           '<circle cx="202" cy="118" r="7.500" fill="#e8b48f" stroke="#b97f5a" stroke-width="1.4"/>')
    hair, line = '#c79a5b', '#94692f'
    girl = (# hair behind, body, arms
            f'<path d="M238 96 Q234 72 262 70 Q290 72 286 96 L290 134 Q276 142 262 141 Q248 142 234 134 z" fill="{hair}" stroke="{line}" stroke-width="1.4"/>'
            '<path d="M246 160 Q245 134 256 130 H268 Q279 134 278 160 z" fill="#7c5cf0" stroke="#5b3be0" stroke-width="1.4"/><path d="M262 141 l2.200 4.400 4.800 .7 -3.500 3.400 .8 4.800 -4.300 -2.300 -4.300 2.300 .8 -4.800 -3.500 -3.400 4.800 -.7 z" fill="#ffd45c"/>'
            '<path d="M250 138 Q236 138 226 127" fill="none" stroke="#7c5cf0" stroke-width="9" stroke-linecap="round"/><circle cx="224" cy="124" r="5" fill="#f3c9a8" stroke="#b97f5a" stroke-width="1.2"/>'
            '<path d="M275 138 Q284 146 280 154" fill="none" stroke="#7c5cf0" stroke-width="9" stroke-linecap="round"/><circle cx="279" cy="156" r="4.800" fill="#f3c9a8" stroke="#b97f5a" stroke-width="1.2"/><circle cx="279" cy="156" r="3.200" fill="#f0b429" stroke="#a8731a" stroke-width="1"/>'
            '<rect x="257" y="122" width="10" height="11" rx="4" fill="#e9b995"/>'
            # face
            '<path d="M242 100 Q242 80 262 79 Q282 80 282 100 Q281 116 271 123 Q262 128 253 123 Q243 116 242 100 z" fill="#f8d5b8" stroke="#b97f5a" stroke-width="1.4"/>'
            f'<path d="M262 74 Q240 76 240 104 Q246 98 249 90 Q258 86 262 77 Q266 86 275 90 Q278 98 284 104 Q284 76 262 74 z" fill="{hair}" stroke="{line}" stroke-width="1"/>'
            f'<path d="M250 96 Q254 93.500 258 96 M266 96 Q270 93.500 274 96" fill="none" stroke="{line}" stroke-width="2" stroke-linecap="round"/>'
            '<ellipse cx="254" cy="103" rx="3.800" ry="4.400" fill="#fff"/><ellipse cx="270" cy="103" rx="3.800" ry="4.400" fill="#fff"/><circle cx="253.200" cy="103.500" r="2.500" fill="#3a5a7c"/><circle cx="269.200" cy="103.500" r="2.500" fill="#3a5a7c"/><circle cx="254" cy="102.500" r=".9" fill="#fff"/><circle cx="270" cy="102.500" r=".9" fill="#fff"/>'
            '<path d="M261 107 q-2 4 1.500 4" fill="none" stroke="#c98f68" stroke-width="1.4" stroke-linecap="round"/><path d="M253.500 112.500 Q262 122 270.500 112.500 Q262 116 253.500 112.500 z" fill="#c0463f" stroke="#8c2f2a" stroke-width="1"/>'
            '<circle cx="248" cy="110.500" r="2.800" fill="#f5a99a" opacity=".6"/><circle cx="276" cy="110.500" r="2.800" fill="#f5a99a" opacity=".6"/>'
            '<path d="M283 104 q3 0 3 3 v6" fill="none" stroke="#fff" stroke-width="3.200" stroke-linecap="round"/><circle cx="283" cy="105" r="2.600" fill="#fff" stroke="#b9c1d4" stroke-width=".8"/>')
    bk1 = '<g transform="translate(213 121)"><path d="M-13 0 Q-14 -3 -11 -6 L-3 -17 Q0 -21 3 -17 L11 -6 Q14 -3 13 0 Q0 4 -13 0 z" fill="#eeb04c" stroke="#a8641c" stroke-width="1.6"/><g fill="#fff3d0"><ellipse cx="-3" cy="-8" rx="1.600" ry="1"/><ellipse cx="4" cy="-7" rx="1.600" ry="1"/><ellipse cx="0" cy="-13" rx="1.400" ry="1"/></g></g>'
    bub = lambda d: f'<path d="{d}" fill="#fff" stroke="#1b2d55" stroke-width="2.200"/>'
    talk = (bub('M228 5 H456 Q466 5 466 15 V45 Q466 55 456 55 H228 Q218 55 218 45 V44 L156 82 L218 28 V15 Q218 5 228 5 z') + T(342, 37, 'אחד בכל יום, כרגיל?', 20, W, fill='#1b2d55', weight=800)
            + bub('M322 66 H456 Q466 66 466 76 V122 Q466 132 456 132 H322 Q312 132 312 122 V118 L290 113 L312 106 V76 Q312 66 322 66 z')
            + T(389, 93, 'מיום 4, שניים', 19.5, W, fill='#1b2d55', weight=800) + T(389, 118, 'בכל יום!', 19.5, W, fill='#1b2d55', weight=800)
            + '<rect x="306" y="142" width="160" height="34" rx="9" fill="#c8102e"/>' + T(386, 165, 'עוצרים ביום 3', 20, W, fill='#fff', weight=900) + T(258, 177, 'מיקה, בת 8', 18, W, fill='#5b3be0', weight=900))
    return _bkseller(W, Hh, 'קריקטורה: מיקה, בת 8, קונה בורקס מניסימיקו', arm, girl + bk1 + talk)


_mk = '' if MODE == 'pdf' else '<div class="card nsmk">' + _mika() + '</div>'

S('s-rule8', 'עוצרים בכל שינוי', 'כלל אחד: עוצרים בכל שינוי',
  '<div class="row eq3 top rule3" style="gap:12px">'
  + ST(1, '<b class="ct">' + TX('הסכום משתנה') + '</b><p class="lg">' + TX('סדרה נגמרת, ואחרת מתחילה. עוצרים תקופה אחת לפני התשלום הראשון של הסדרה החדשה.') + '</p>'
       + AX8([0, 1, '...', 24, 25, '....', 60], {1: '5,000', 24: '5,000', 25: '6,000', 60: '6,000'}, [(25, 24, '1')], aria='הסכום משתנה בחודש 24') + '<div class="rc-x">'
       + TX('שכירות חודשית: התשלום הראשון של 6,000 הוא בחודש 25, ולכן עוצרים בחודש 24.') + '</div>', cls='card')
  + ST(2, '<b class="ct">' + TX('הריבית משתנה') + '</b><p class="lg">' + TX('גם באמצע סדרה. אותו pmt משני הצדדים, אבל כל ריבית בעמודה משלה.') + '</p>'
       + AX8([0, 1, '...', 3, 4, '....', 6], {1: '10,000', 3: '10,000', 4: '10,000', 6: '10,000'}, [(4, 3, '1')], ['4%', '4%', '6%', '6%'], aria='הריבית משתנה בזמן 3') + '<div class="rc-x">'
       + TX('4% בשנים 1 עד 3, ו-6% בשנים 4 עד 6: עוצרים בזמן 3.') + '</div>', cls='card')
  + ST(3, '<b class="ct">' + TX('קטע בלי תשלומים') + '</b><p class="lg">' + TX('סדרה שמתחילה מאוחר, או הפסקה בין סדרות: הקטע בלי תשלומים הוא שלב עם pmt של 0. כמו ענבר.') + '</p>'
       + AX8([0, 1, '..', 3, '...', 5, 6, '....', 9], {1: '6,000', 3: '6,000', 6: '9,000', 9: '9,000'}, [(6, 5, '1')], None, [(5, 3, '2')], aria='הפסקה בין זמן 3 לזמן 5') + '<div class="rc-x">'
       + TX('בשנים 4 ו-5 אין תקבולים: עוצרים בזמן 5, ושוב בזמן 3.') + '</div>', cls='card')
  + '</div>'
  + '<div class="r8x"><div>' + BAND('dg', 'בכל עמודה: rate ו-pmt של הקטע, ו-nper כמספר התקופות בקטע. fv של שלב 1: 0, או ההפרש של תשלום אחרון שונה. fv של שלב 2: ה-pv של שלב 1 בסימן הפוך, =-C5. וכך הלאה.', 4)
  + BAND('trap', 'תשלום אחרון שונה אינו נקודת עצירה: ההפרש נכנס ל-fv של שלב 1, כמו אצל יובל.', 5) + '</div>' + _mk + '</div>', kick='חלק 3 · העיקרון')

SF('s-stops8', 'איפה עוצרים? חמש שאלות', 'איפה עוצרים? חמש שאלות, מהקל אל הכבד',
   'מספר העמודות בגיליון: מספר נקודות העצירה ועוד אחת.',
   [('א', 'מחסן', 'חברה משכירה מחסן ותקבל 5,000 ש״ח בתום כל שנה בשנתיים הראשונות, ו-6,000 ש״ח בתום כל שנה בשנים 3 עד 5. הריבית השנתית האלטרנטיבית היא 5%.', 'מהו הערך הנוכחי של דמי השכירות?', 'שנה', [5000] * 2 + [6000] * 3, ['5%'] * 5),
    ('ב', 'עמותה', 'עמותה צפויה לקבל תרומה של 8,000 ש״ח בתום כל שנה, במשך 5 שנים. הריבית השנתית האלטרנטיבית היא 3% בשנים 1 ו-2, ו-5% בשנים 3 עד 5.', 'מהו הערך הנוכחי של התרומות?', 'שנה', [8000] * 5, ['3%'] * 2 + ['5%'] * 3),
    ('ג', 'אולם', 'אולם אירועים צפוי להניב לבעליו 4,000 ש״ח בתום כל שנה בשנים 1 ו-2. בשנים 3 ו-4 האולם סגור, ואין תקבולים. בשנים 5 עד 7 יתקבלו 7,000 ש״ח בתום כל שנה. הריבית השנתית האלטרנטיבית היא 4%.', 'מהו הערך הנוכחי של כל התקבולים?', 'שנה', [4000] * 2 + [0] * 2 + [7000] * 3, ['4%'] * 7),
    ('ד', 'קיוסק', 'קיוסק ייפתח בעוד שנתיים ויניב 10,000 ש״ח בתום כל שנה, מתום שנה 3 עד תום שנה 6. הריבית השנתית האלטרנטיבית היא 4% בשנים 1 עד 4, ו-6% בשנים 5 ו-6.', 'מהו שווי הקיוסק היום?', 'שנה', [0] * 2 + [10000] * 4, ['4%'] * 4 + ['6%'] * 2),
    ('ה', 'מגרש', 'מגרש חניה יניב 5,000 ש״ח בתום כל שנה, מתום שנה 2 עד תום שנה 7. בתום שנה 7 יתקבלו 12,000 ש״ח במקום 5,000 ש״ח. הריבית השנתית האלטרנטיבית היא 5% בשנים 1 עד 3, ו-7% בשנים 4 עד 7.', 'מהו שווי המגרש היום?', 'שנה',
     [0] + [5000] * 5 + [12000], ['5%'] * 3 + ['7%'] * 4)],
   'חלק 3 · תרגיל אינטראקטיבי',
   # Shay in class, 22.12.2026 (his remark on the kiosk, on this slide): a rate change in the middle of a series
   learn={'א': 'הסכום משתנה, ולכן אלה שתי סדרות. עוצרים בזמן 2: תקופה אחת לפני התקבול הראשון של 6,000.',
          'ב': 'הריבית משתנה אחרי זמן 2. התקבולים עד זמן 2, כולל, הם סדרה אחת. התקבולים 3 עד 5 הם סדרה אחרת.',
          'ג': 'שנתיים בלי תקבולים הן שלב משלהן, עם pmt של 0. השלב הזה רק מביא את התוצאה אחורה, מזמן 4 לזמן 2.',
          'ד': 'זיהינו סדרה רציפה, והריבית משתנה מיד אחרי אחד התזרימים שלה? כל התזרימים עד מועד השינוי, כולל התזרים שרגע לפניו, הם סדרה אחת: עד זמן 4, כולל. רק התזרימים שאחרי השינוי הם סדרה אחרת: כאן, תזרימים 5 ו-6.',
          'ה': 'שלושה כללים יחד. האחרון שונה: ההפרש ב-fv. הריבית משתנה: התזרים של זמן 3 עוד שייך לסדרה המוקדמת. הסדרה מתחילה מאוחר: שלב אחרון, עם pmt של 0.'})

_LAD8 = [('נועה', 'חוזה מיידי מול חוזה מאוחר', 'q-noa', 'בכיתה'), ('סדרות', 'האחרון שונה, ושני הניסוחים', 'u-w1', 'קל'),
         ('בחירה: מקבלים', 'מתי מתחיל, וכל כמה זמן', 'h-c1', 'קל'), ('בחירה: משלמים', 'מזומן, תשלומים וספקים', 'h-c2', 'בינוני'),
         ('שתי סדרות', 'הסכום משתנה', 'h-1', 'בינוני'), ('ריבית משתנה', 'באמצע הסדרה', 'h-3', 'מאתגר'),
         ('מאוחרת וריבית', 'שתי נקודות עצירה', 'h-5', 'מאתגר'), ('הכול יחד', 'ריבית משתנה, ובחירה', 'h-c5', 'הכי קשה')]
_LC8 = ['#0f9d90', '#1f7f9c', '#27447f', '#3d3f9c', '#6a48c4', '#8e4bb8', '#cf4e36', '#e0523a']
if MODE == 'pdf':
    S('s-ladder8', 'סולם התרגול', 'סולם התרגול: נועה בכיתה, והמשך בבית', TABLE(['מדרגה', 'הנושא', 'מה מתרגלים', 'רמה'], [[str(k + 1), n, d, lv] for k, (n, d, g, lv) in enumerate(_LAD8)]))
else:
    S('s-ladder8', 'סולם התרגול', 'סולם התרגול: נועה בכיתה, והמשך בבית',
      '<p class="lead">' + TX('את המדרגה הראשונה, נועה, פותרים יחד. שבע המדרגות שאחריה הן תרגילי הבית: אותה רמה, צעד אחר צעד. בכל מדרגה נוסף דבר אחד. לחיצה עוברת לשאלה הראשונה של המדרגה.') + '</p>'
      + '<div class="lad" style="grid-template-columns:repeat(8,1fr);gap:8px">'
      + ''.join(ST(k, f'<span class="k">{k}</span><b>{TX(n)}</b><span>{TX(d)}</span><em>{TX(lv)}</em>', 'button', 'rung')
                .replace('<button class="st rung"', f'<button data-go="{g}" style="background:{_LC8[k - 1]};min-height:{150 + 30 * k}px" class="st rung"') for k, (n, d, g, lv) in enumerate(_LAD8, 1))
      + '</div><div class="lad-ax"><span>' + TX('קל: מתחילים כאן') + '</span><span>' + TX('קשה: מסיימים כאן') + '</span></div>'
      + BAND('tip', 'מי שמסתבך: מסמן קודם על הציר את נקודות העצירה, כמו ב״איפה עוצרים?״, ורק אז פותח עמודות.', 9), kick='חלק 3 · סולם התרגול')

# Noa, closed to the end as in class (22.12.2026): his column heads, his rows 8 and 9, and his remark behind the link
CHQ('q-noa', 'שאלה', 'נועה: חוזה שמתחיל מיד, או חוזה שמתחיל מאוחר?',
    ['נועה, ספורטאית, בוחרת בין שני חוזי חסות. חוזה א: 3,000 ש״ח בתום כל חודש, במשך 5 שנים, החל מהחודש הראשון. חוזה ב: 48 תשלומים של 4,000 ש״ח, בתום כל חודש, מתום חודש 13 עד תום חודש 60. הריבית השנתית האפקטיבית היא 7%.',
     '<b>נדרש:</b> איזה חוזה עדיף לנועה?'],
    'מסבירים יחד. עמודה לחוזה א, שתי עמודות לחוזה ב, ובסוף: ערך מוחלט ובחירה.', 'מסבירים יחד',
    [dict(h='חוזה א', rate='=(1+7%)^(1/12)-1', nper=60, pmt=3000, note='<b>חוזה א, היום:</b> {v}.'),
     dict(h='חוזה ב, לזמן 12', rate='=C2', nper=48, pmt=4000, why='4 שנים של תשלומים חודשיים.', note='<b>חוזה ב, שלב 1:</b> {v}, בחודש 12.'),
     dict(h='חוזה ב, מ-12 ל-0', rate='=C2', nper=12, pmt=0, link=True, why='הסדרה נוחתת בחודש 12, חודש לפני התשלום הראשון.', note='<b>חוזה ב, היום:</b> {v}. עכשיו שני החוזים בשקלים של היום.')],
    [('חוזה א', 'C'), ('חוזה ב', 'E')], 'get',
    SPLAN([0, 12, 13, '...', 60], [dict(a=13, b=60, amts={13: '4,000', 60: '4,000'})],
          [dict(k=1, a=60, b=12, lines=['nper=48', 'pmt=4,000', 'fv=0']), dict(k=2, a=12, b=0, lines=['nper=12', 'pmt=0', 'fv=-D5'])], title='חוזה ב, שלב אחר שלב', rr=['7% לשנה'] * 2,
          read='חוזה א הוא סדרה רגילה: עמודה אחת. חוזה ב הוא סדרה מאוחרת, כמו ענבר: 48 תשלומים, מתום חודש 13 עד תום חודש 60. שתי עמודות.',
          links=[(1, 'למה עד חודש 12?', 'התשלום הראשון של חוזה ב בתום חודש 13. הסדרה נוחתת חודש אחד לפניו: בחודש 12.'),
                 (2, 'איך בוחרים?', 'לבחור בין חלופות כספיות, לקבל מוקדם או מאוחר, לקבל כל חודש או כל שנה: מחשבים PV לכל חלופה. כשמדובר בכסף שצפויים לקבל, בוחרים בחלופה שהערך המוחלט שלה הוא הגבוה ביותר.'),
                 (2, 'טעות: nper של 13 בשלב 2', 'התשלום הראשון בתום חודש 13, אבל הסדרה כבר נחתה בחודש 12. התוצאה 155,883.78, במקום 156,765.17.')]),
    (152284.99, 156765.17), who='נועה מקבלת כסף', hints=['חוזה א: rate =(1+7%)^(1/12)-1, nper 60, pmt 3,000.', 'חוזה ב: שלב 1 nper 48, pmt 4,000. שלב 2 nper 12, pmt 0, fv =-D5.'],
    traps={'E5': [('=PV(E2,13,E4,E6)', 'התשלום הראשון בתום חודש 13, ולכן הסדרה נוחתת בחודש 12: 12 תקופות להיום.')]}, xtitle='נועה')
assert round(_fin.PV(_m(.07), 13, 0, -_fin.PV(_m(.07), 48, 4000, 0)), 2) == -155883.78

# Shay in class, 22.12.2026: a choice is closed to the end: the absolute value, the higher or the lower, and why
_nn = lambda k, t, n: ST(n, f'<span class="nn">{k}</span><span>{t}</span>', cls='card')
# Shay in class, 22.12.2026: two more buyers at the stall, on Noa's slide, in the free corner beside the title. Original cartoons, no photo. Deck only.
# Their talk is the question itself: contract A is less and at once, contract B is more and after a year. It does not give the answer.
def _buyers():
    T = _lib._txt; W, Hh = 450, 100
    def who(x, hair, front, skin, line, top, neck, lips, hand):
        return (f'<g transform="translate({x} 34) scale(.86)">' + hair
                + f'<path d="M-24 52 Q-25 28 -9 25 H9 Q25 28 24 52 z" fill="{top}" stroke="#5d667c" stroke-width="1.3"/>' + neck
                + f'<rect x="-6" y="16" width="12" height="12" rx="5" fill="{skin}"/>'
                + f'<path d="M-19 -1 Q-20 -22 0 -23 Q20 -22 19 -1 Q18 14 9 21 Q0 26 -9 21 Q-18 14 -19 -1 z" fill="{skin}" stroke="#b97f5a" stroke-width="1.3"/>' + front
                + f'<path d="M-12.500 -5 Q-8 -8.500 -3.500 -5.500 M3.500 -5.500 Q8 -8.500 12.500 -5" fill="none" stroke="{line}" stroke-width="2.200" stroke-linecap="round"/>'
                '<ellipse cx="-8" cy="1.500" rx="3.900" ry="4.200" fill="#fff"/><ellipse cx="8" cy="1.500" rx="3.900" ry="4.200" fill="#fff"/><circle cx="-8.300" cy="2" r="2.500" fill="#33241b"/><circle cx="7.700" cy="2" r="2.500" fill="#33241b"/><circle cx="-7.500" cy="1" r=".9" fill="#fff"/><circle cx="8.500" cy="1" r=".9" fill="#fff"/>'
                '<path d="M-1 4 q-2 5 1.800 5" fill="none" stroke="#b97f5a" stroke-width="1.4" stroke-linecap="round"/>'
                f'<path d="M-8.500 12 Q0 22 8.500 12 Q0 15 -8.500 12 z" fill="{lips}" stroke="#8c2f2a" stroke-width=".9"/><path d="M-6.500 12.900 Q0 15.600 6.500 12.900 L5.500 14.600 Q0 16.600 -5.500 14.600 z" fill="#fff"/>' + hand + '</g>')
    bk = lambda x, y, k: f'<g transform="translate({x} {y}) scale({k})"><path d="M-13 0 Q-14 -3 -11 -6 L-3 -17 Q0 -21 3 -17 L11 -6 Q14 -3 13 0 Q0 4 -13 0 z" fill="#eeb04c" stroke="#a8641c" stroke-width="1.600"/><g fill="#fff3d0"><ellipse cx="-3" cy="-8" rx="1.600" ry="1"/><ellipse cx="4" cy="-7" rx="1.600" ry="1"/></g></g>'
    dk, br = '#33251e', '#5b3c29'
    shelly = who(149, f'<path d="M12 -14 Q30 -10 27 14 Q25 24 20 26 Q23 8 14 -2 z" fill="{dk}"/>',
                 f'<path d="M-20 1 Q-23 -27 1 -27 Q24 -26 20 1 Q18 -11 9 -16 Q-2 -12 -13 -14 Q-19 -9 -20 1 z" fill="{dk}"/>', '#f6d2b8', dk, '#f4f6fb', '<path d="M-9 25 Q0 33 9 25" fill="none" stroke="#b9c1d4" stroke-width="1.6"/>', '#c0463f',
                 bk(-14, 48, .95) + '<circle cx="-14" cy="50" r="4.600" fill="#f6d2b8" stroke="#b97f5a" stroke-width="1.1"/>')
    sari = who(318, f'<path d="M-9 -25 Q-12 -38 1 -38 Q14 -38 10 -25 z" fill="{br}" stroke="#3f291b" stroke-width="1"/>',
               f'<path d="M-20 6 Q-25 -27 0 -28 Q25 -27 20 6 Q17 -4 15 -10 Q8 -14 1 -22 Q-6 -13 -15 -10 Q-17 -4 -20 6 z" fill="{br}"/><path d="M-19 -2 Q-23 8 -19 17 M19 -2 Q23 8 19 17" fill="none" stroke="{br}" stroke-width="2.600" stroke-linecap="round"/>', '#edbd98', '#46301f',
               '#8b93a1', '<path d="M-7 25 L0 50 L7 25 z" fill="#fff"/><path d="M-9 25 L-3 52 M9 25 L3 52" stroke="#5d667c" stroke-width="1.6" fill="none"/>', '#b8443d',
               '<path d="M8 36 H27 L25 53 H10 z" fill="#d9b27c" stroke="#94692f" stroke-width="1.2"/>' + bk(14, 38, .7) + bk(21, 38, .7) + '<path d="M8 38 H27 L25 53 H10 z" fill="#d9b27c" stroke="#94692f" stroke-width="1.2"/>')
    def bub(x, w, tip, l1, l2):
        d = f'M{x + 8} 10 H{x + w - 8} Q{x + w} 10 {x + w} 18 V56 Q{x + w} 64 {x + w - 8} 64 H{x + 8} Q{x} 64 {x} 56 V47 L{tip} 43 L{x} 37 V18 Q{x} 10 {x + 8} 10 z'
        return f'<path d="{d}" fill="#fff" stroke="#1b2d55" stroke-width="1.800"/>' + T(x + w / 2, 33, l1, 16, W, fill='#1b2d55', weight=800) + T(x + w / 2, 54, l2, 16, W, fill='#c8102e', weight=900)
    talk = bub(184, 104, 174, 'פחות בורקס', 'אבל מיד!') + bub(351, 97, 341, 'יותר בורקס', 'אחרי שנה!')
    tag = T(149, 96, 'שלילילי', 16, W, fill='#5b3be0', weight=900) + T(316, 96, 'שרי', 16, W, fill='#5b3be0', weight=900)
    return _bkseller(W, Hh, 'קריקטורה: שלילילי ושרי קונות בורקס מניסימיקו', _ARMC, shelly + sari + talk + tag, k=.56, sign=('ניסימיקו', 29))


if MODE != 'pdf':
    assert SL[-1]['id'] == 'q-noa'
    SL[-1]['body'] = '<div class="nsk3">' + _buyers() + '</div>' + SL[-1]['body']

S('s-close', 'בחירה בין חלופות: עד הסוף', 'בחירה בין חלופות: סוגרים את השאלה עד הסוף',
  '<div class="clo4">' + _nn(1, '<b>' + TX('PV לכל חלופה.') + '</b> ' + TX('כולן לאותו יום: היום.'), 1) + _nn(2, '<b>' + TX('ערך מוחלט.') + '</b> ' + TX('המספר בלי הסימן: ') + XL('=-C5') + TX('. ה-pv כבר בפלוס? משאירים אותו.'), 2)
  + _nn(3, '<b>' + TX('מקבלים או משלמים?') + '</b> ' + TX('חוזרים לשאלה, ולא לסימן.'), 3) + _nn(4, '<b>' + TX('בוחרים, ומנמקים.') + '</b> ' + TX('מקבלים: בגבוה. משלמים: בנמוך.'), 4) + '</div>'
  + '<div class="clo2">'
  + ST(5, '<b class="ct">' + TX('מקבלים כסף: בוחרים בגבוה') + '</b><table><tr><th>' + TX('נועה') + '</th><th><bdi dir="ltr">pv</bdi></th><th>' + TX('ערך מוחלט') + '</th></tr><tr><td>' + TX('חוזה א') + '</td><td><bdi dir="ltr">−152,284.99</bdi></td><td>152,284.99</td></tr>'
       + '<tr class="win"><td>' + TX('חוזה ב') + ' ✓</td><td><bdi dir="ltr">−156,765.17</bdi></td><td>156,765.17</td></tr></table><p><b>' + TX('למה הגבוה?') + '</b> ' + TX('הערך המוחלט הוא השווי היום של מה שנועה תקבל. ככל שהוא גבוה יותר, היא מקבלת יותר.') + '</p>', cls='card get')
  + ST(6, '<b class="ct">' + TX('משלמים כסף: בוחרים בנמוך') + '</b><table><tr><th>' + TX('רונית, ממפגש 7') + '</th><th><bdi dir="ltr">pv</bdi></th><th>' + TX('ערך מוחלט') + '</th></tr><tr class="win"><td>' + TX('מזומן') + ' ✓</td><td>' + TX('סכום של היום') + '</td><td>250,000.00</td></tr>'
       + '<tr><td>' + TX('תשלומים') + '</td><td>266,008.62</td><td>266,008.62</td></tr></table><p><b>' + TX('למה הנמוך?') + '</b> ' + TX('הערך המוחלט הוא העלות היום של מה שרונית תשלם. ככל שהוא נמוך יותר, היא משלמת פחות.') + '</p>', cls='card pay')
  + '</div>'
  + BAND('trap', 'מי שמשווה עם המינוס, טועה: הסדר מתהפך. −152,284.99 הוא המספר הגדול יותר, כי הוא קרוב יותר ל-0, ונדמה שחוזה א עדיף. לכן קודם מורידים את הסימן, ורק אז משווים.', 7), kick='חלק 3 · מה לומדים מהשאלה של נועה')
