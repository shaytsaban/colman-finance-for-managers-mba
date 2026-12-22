# Lesson 8 (draft, after lesson 7 of 15.12.2026). Part 2, a deferred series in two wordings, is in content_l8w.py (Shay, 15.12.2026). Lesson 7 stopped after Yuval (slide 25); Noa and the rising rent, rungs 10 and 11 of
# its ladder, open this lesson. Shay (15.12): push the rest to the next lesson, in a logical structure, with a right effort ramp and
# intensive practice that grows with the number of series and the number of rate changes. Part 1: lesson 7 in one slide and an
# interactive "where do we stop?" on lesson 7 stories. Part 2: one rule (stop at every change), the same exercise on today's stories,
# a ladder of eight rungs, and rungs 1 to 4 (more series). Part 3: rungs 5 to 8 (the rate changes, then all together). All stories are
# fictional. Parts 2-3 are in content_l8b.py, parts 4-5 in content_l8c.py.
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='כמה סדרות, קצבאות והלוואות', body='', cls='', kick=None))

MAP = [('1 עד 4', 'מבוא למימון ומטרת הפירמה, ערך הזמן של הכסף וחישובי ערך עתידי', 'done'), ('5 עד 7', 'ערך נוכחי: סכום יחיד, ריבית שמשתנה, סדרה ובחירה בין חלופות', 'done'),
       ('8', 'כמה סדרות וריבית שמשתנה, הפקדות ומשיכות, הלוואות ולוח שפיצר', 'cur'), ('בהמשך', 'קריטריונים לבחינת כדאיות השקעות', ''),
       ('בהמשך', 'קיצוב הון ובניית תחזית תזרימי מזומנים לתכניות השקעה', ''), (12, 'דיון אקטואלי: מקרה בוחן (Case Study) ומשמעות מעשית של פרספקטיבה פיננסית', ''), (13, 'חזרה ודיון אינטגרטיבי', '')]
S('s-course', 'מפת הקורס', 'איפה אנחנו בקורס',
  '<div class="lmap">' + ''.join(f'<div class="{c}"><b>{TX(str(i))}</b>{TX(t)}</div>' for i, t, c in MAP) + '</div>'
  + '<div class="row eq2 top lcols" style="margin-top:14px">'
  + '<div class="card"><b class="ct">במפגש 7</b><ul><li>' + TX('ערך נוכחי של סדרה, ובחירה בין חלופות') + '</li><li>' + TX('תשלום אחרון שונה, וסדרה שמתחילה מאוחר') + '</li><li>'
  + TX('סיימנו את המצגת בשאלת יובל, מדרגה 9') + '</li><li>' + TX('קבוצת ') + '<span dir="ltr" style="unicode-bidi:isolate">19:00</span>' + TX(' פתרה גם את שרה ושרי מהקובץ שבכיתה, והן במצגת של מפגש 7') + '</li></ul></div>'
  + '<div class="card"><b class="ct">היום, מפגש 8</b><ul><li>' + TX('סדרה דחויה בשני ניסוחים, ואיך מבדילים ביניהם') + '</li><li>' + TX('כמה סדרות, וריבית שמשתנה: עוצרים בכל שינוי') + '</li><li>'
  + TX('הפקדות ומשיכות: איזו קצבה החיסכון מממן') + '</li><li>' + TX('הלוואות: לוח שפיצר, יתרה, ריבית שמשתנה ומיחזור') + '</li></ul></div></div>', kick='לפני שמתחילים')

ROUTE = [(1, 'מה למדנו במפגש 7', 'סיכום בשקף אחד, ו״איפה עוצרים?״', 'כ-15 דקות'),
         (2, 'סדרה דחויה: שני ניסוחים', '״הראשון בעוד X״ מול ״X בלי תקבולים״, וארבע שאלות', 'כ-35 דקות'),
         (3, 'כמה סדרות', 'כלל אחד, ומדרגות 1 עד 4', 'כ-50 דקות'),
         (4, 'ריבית שמשתנה, והכול יחד', 'מדרגות 5 עד 8, וסיכום ביניים', 'כ-50 דקות'),
         (5, 'הפקדות ומשיכות', 'איזון אקטוארי: צבירה, ואז קצבה', 'כ-35 דקות'),
         (6, 'הלוואות', 'לוח שפיצר, יתרה, שינוי ריבית ומיחזור', 'כ-60 דקות'),
         (7, 'תרגילי בית', 'לפי סדר המפגש, מהקל אל הכבד', 'עבודה עצמית'),
         (8, 'תרגול עצמי', 'שאלות חדשות, אחרי שקף הסיום', 'תרגול עצמי')]
S('s-route', 'מסלול המפגש', 'מסלול המפגש',
  '<p class="lead">' + TX('שאלה אחת מלווה את השיעור: איפה עוצרים, כשמשהו משתנה בדרך?' + (' לחצו על חלק כדי לעבור אליו.' if MODE == 'deck' else '')) + '</p><div class="route r7">'
  + ''.join(rcard(n, t, d, m, 's-rec7' if n == 1 else f'p-{n}') for n, t, d, m in ROUTE) + '</div>'
  + BAND('note', 'הדקות הן הערכה. השאלות מסודרות מהקלה לקשה, ממוספרות לפי הסדר במצגת, וכל אחת נפתרת בגיליון שלידה.'), kick='לפני שמתחילים')


# ---------------------------------------------------------------- helpers of this lesson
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


# ================================================================ part 1: lesson 7 in one slide, and "where do we stop?"
CUR[0] = 1   # no opener: the recap goes straight in
S('s-rec7', 'מפגש 7 בשקף אחד', 'מה למדנו במפגש 7, בשקף אחד',
  '<div class="rc4">'
  + _tile(1, '1', 'ערך נוכחי של סדרה', 'פונקציה PV אחת, עם אותו pmt בכל תקופה. היא נוחתת תקופה אחת לפני התקבול הראשון.',
          AX8([0, 1, 2, '...', 10], {1: '4,000', 2: '4,000', 10: '4,000'}, [(1, 0, '1')], None, W=690, fs=20, aria='יבגני: נוחתים בזמן 0')
          + '<p class="rv">' + TX('יבגני, 3%: ') + XL('=PV(3%,10,4000,0)') + TX(' שווי היום: ') + '<b>34,120.81</b></p>')
  + _tile(2, '2', 'בוחרים בשקלים של היום', 'מביאים כל חלופה להיום, ורק אז משווים, בלי הסימן.',
          TABLE(['', 'בוחרים', 'הדוגמה'], [['מקבלים', 'בערך הנוכחי הגבוה', 'חוזה, מכירה או השכרה'], ['משלמים', 'בערך הנוכחי הנמוך', 'רונית: 250,000 במזומן מול 266,008.62 בתשלומים. עדיף מזומן']], cls='tight'))
  + _tile(3, '3', 'תקבול אחרון שונה: מפצלים', 'הסכום הקבוע ב-pmt, ורק ההפרש ב-fv. זו אינה נקודת עצירה.',
          AX8([0, '...', 2, 3, '....', 8], {3: '10,000', 8: '25,000'}, [(3, 2, '1')], None, W=690, fs=20, cap='25,000 = 10,000 + 15,000', aria='יובל: 15,000 ב-fv')
          + '<p class="rv">' + TX('יובל, שלב 1: pmt של 10,000, ו-fv של ') + XL('=25000-10000') + '</p>')
  + _tile(4, '4', 'סדרה דחויה (מאוחרת): שני שלבים', 'שלב 1: הסדרה. שלב 2: הדרך להיום, עם pmt של 0. ב-fv נכנסת התוצאה של שלב 1, בסימן הפוך.',
          AX8([0, '...', 3, 4, '....', 9], {4: '5,000', 9: '5,000'}, [(4, 3, '1')], None, [(3, 0, '2')], W=690, fs=20, aria='ענבר: נוחתים בזמן 3, ואז בזמן 0')
          + '<p class="rv">' + TX('ענבר, 4%. בשלב 2: ') + XL('=-C5') + TX(' שווי היום: ') + '<b>23,301.20</b></p>')
  + '</div>', kick='חלק 1 · מה למדנו')

assert round(_fin.PV(0.03, 10, 4000, 0), 2) == -34120.81 and round(_fin.PV(0.04, 3, 0, -_fin.PV(0.04, 6, 5000, 0)), 2) == -23301.20
SF('s-stops7', 'איפה עוצרים? מפגש 7', 'איפה עוצרים? ארבע שאלות ממפגש 7',
   'בסדרה עוצרים רק כשמשהו משתנה, לא בכל תשלום.',
   [('א', 'יבגני', 'יבגני צפוי לקבל 4,000 ש״ח בתום כל שנה, במשך 10 שנים. הריבית השנתית האלטרנטיבית היא 3%.', 'מהו הערך הנוכחי של התקבולים?', 'שנה', [4000] * 10, ['3%'] * 10),
    ('ב', 'נכס', 'נכס צפוי להניב לבעליו 6,000 ש״ח בתום כל שנה, במשך 5 שנים. בתום שנה 5 יתקבלו 26,000 ש״ח במקום 6,000 ש״ח. הריבית השנתית האלטרנטיבית היא 4%.', 'מהו שווי הנכס היום?', 'שנה', [6000] * 4 + [26000], ['4%'] * 5),
    ('ג', 'ענבר', 'ענבר שוקלת נכס שיניב לה 5,000 ש״ח בתום כל שנה, במשך 6 שנים. התקבול הראשון יתקבל בתום שנה 4, והאחרון בתום שנה 9. הריבית השנתית האלטרנטיבית היא 4%.', 'מהו שווי הנכס היום?', 'שנה', [0] * 3 + [5000] * 6, ['4%'] * 9),
    ('ד', 'יובל', 'רשת חנויות תשלם ליובל דמי זיכיון של 10,000 ש״ח בתום כל שנה, מתום שנה 3 עד תום שנה 8. בתום שנה 8 התשלום יהיה 25,000 ש״ח במקום 10,000 ש״ח. הריבית השנתית האלטרנטיבית היא 5%.', 'מהו הערך הנוכחי של דמי הזיכיון?', 'שנה', [0] * 2 + [10000] * 5 + [25000], ['5%'] * 8)],
   'חלק 1 · תרגיל אינטראקטיבי',
   learn={'א': 'סדרה שמתחילה בתום שנה 1 נוחתת היום. לכן מספיקה עמודה אחת.',
          'ב': 'התקבול האחרון שונה? מפצלים אותו לשני חלקים. חלק 1, pmt: הסכום של הסדרה, 6,000. חלק 2, fv: ההפרש בין התקבול האחרון ל-pmt, כלומר 20,000.',
          'ג': 'nper של שלב 2 עונה על השאלה: כמה שנים נוספות אחורה מביאים את התוצאה של שלב 1? ו-fv של שלב 2 הוא אותה תוצאה, מתא C5, בסימן הפוך.',
          'ד': 'שני הכללים יחד. בשלב 1 מפצלים את התקבול האחרון, ובשלב 2 מביאים את התוצאה עוד שנתיים אחורה, להיום.'})
