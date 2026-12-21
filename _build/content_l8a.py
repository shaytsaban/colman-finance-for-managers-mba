# Lesson 8 (draft, after lesson 7 of 15.12.2026). Part 2, a deferred series in two wordings, is in content_l8w.py (Shay, 15.12.2026). Lesson 7 stopped after Yuval (slide 25); Noa and the rising rent, rungs 10 and 11 of
# its ladder, open this lesson. Shay (15.12): push the rest to the next lesson, in a logical structure, with a right effort ramp and
# intensive practice that grows with the number of series and the number of rate changes. Part 1: lesson 7 in one slide and an
# interactive "where do we stop?" on lesson 7 stories. Part 2: one rule (stop at every change), the same exercise on today's stories,
# a ladder of eight rungs, and rungs 1 to 4 (more series). Part 3: rungs 5 to 8 (the rate changes, then all together). All stories are
# fictional. Parts 2-3 are in content_l8b.py, parts 4-5 in content_l8c.py.
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='ערך נוכחי: כמה סדרות וריבית שמשתנה', body='', cls='', kick=None))

MAP = [('1 עד 4', 'מבוא למימון ומטרת הפירמה, ערך הזמן של הכסף וחישובי ערך עתידי', 'done'), ('5 עד 7', 'ערך נוכחי: סכום יחיד, ריבית שמשתנה, סדרה ובחירה בין חלופות', 'done'),
       ('8', 'ערך נוכחי: כמה סדרות, וריבית שמשתנה באמצע סדרה', 'cur'), ('בהמשך', 'הלוואות ולוחות סילוקין, וקריטריונים לבחינת כדאיות השקעות', ''),
       ('בהמשך', 'קיצוב הון ובניית תחזית תזרימי מזומנים לתכניות השקעה', ''), (12, 'דיון אקטואלי: מקרה בוחן (Case Study) ומשמעות מעשית של פרספקטיבה פיננסית', ''), (13, 'חזרה ודיון אינטגרטיבי', '')]
S('s-course', 'מפת הקורס', 'איפה אנחנו בקורס',
  '<div class="lmap">' + ''.join(f'<div class="{c}"><b>{TX(str(i))}</b>{TX(t)}</div>' for i, t, c in MAP) + '</div>'
  + '<div class="row eq2 top lcols" style="margin-top:14px">'
  + '<div class="card"><b class="ct">במפגש 7</b><ul><li>' + TX('ערך נוכחי של סדרה, ובחירה בין חלופות') + '</li><li>' + TX('תשלום אחרון שונה, וסדרה שמתחילה מאוחר') + '</li><li>'
  + TX('סיימנו את המצגת בשאלת יובל, מדרגה 9') + '</li><li>' + TX('קבוצת ') + '<span dir="ltr" style="unicode-bidi:isolate">19:00</span>' + TX(' פתרה גם את שרה ושרי מהקובץ שבכיתה, והן במצגת של מפגש 7') + '</li></ul></div>'
  + '<div class="card"><b class="ct">היום, מפגש 8</b><ul><li>' + TX('סדרה דחויה בשני ניסוחים, ואיך מבדילים ביניהם') + '</li><li>' + TX('כלל אחד: עוצרים בכל שינוי') + '</li><li>'
  + TX('עוד סדרות, וריבית שמשתנה באמצע סדרה') + '</li><li>' + TX('בסוף: שאלה שמחברת הכול') + '</li></ul></div></div>', kick='לפני שמתחילים')

ROUTE = [(1, 'מה למדנו במפגש 7', 'סיכום בשקף אחד, ו״איפה עוצרים?״', 'כ-15 דקות'),
         (2, 'סדרה דחויה: שני ניסוחים', '״הראשון בעוד X״ מול ״X בלי תקבולים״, וארבע שאלות', 'כ-35 דקות'),
         (3, 'כמה סדרות', 'כלל אחד, ומדרגות 1 עד 4', 'כ-50 דקות'),
         (4, 'ריבית שמשתנה, והכול יחד', 'מדרגות 5 עד 8', 'כ-50 דקות'),
         (5, 'סיכום ותרגול בית', 'סיכום, ושמונה שאלות לבית', 'עבודה עצמית'),
         (6, 'תרגול עצמי', 'שאלות חדשות, אחרי שקף הסיום', 'תרגול עצמי')]
S('s-route', 'מסלול המפגש', 'מסלול המפגש',
  '<p class="lead">' + TX('שאלה אחת מלווה את השיעור: איפה עוצרים, כשמשהו משתנה בדרך?' + (' לחצו על חלק כדי לעבור אליו.' if MODE == 'deck' else '')) + '</p><div class="route r6">'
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


def SF(sid, title, h, intro, scen, kick, key='', step2='', bare=False, one=False):
    """The interactive "where do we stop?" (l8.js). scen: (letter, story, unit, amounts at the end of periods 1..N, rate of each period).
    key: the rule of this slide as chips; bare: the period boxes start empty; one: exactly one stop."""
    data = [dict(u=u, f=f, r=r) for l, t, u, f, r in scen]
    if MODE == 'pdf':
        rows = []
        for (l, t, u, f, r), c in zip(scen, data):
            stops, st, extra = _sfplan(c)
            rows.append([f'{l}. {t}', ', '.join(str(x) for x in stops) or 'אין: שלב אחד',
                         ' · '.join(f'שלב {x["k"]}: מזמן {x["frm"]} ל-{x["to"]}, nper {x["n"]}, pmt {x["p"]:,}, rate {x["r"]}, fv {x["fv"]}' for x in st)])
        S(sid, title, h, '<p>' + TX(intro) + '</p>' + TABLE(['השאלה', 'נקודות עצירה', 'השלבים, מהסוף להיום'], rows, cls='tight'), kick=kick)
        return
    NACT[0] += 1
    name = lambda t: f'<b>{TX(t.split(":", 1)[0])}:</b>{TX(t.split(":", 1)[1])}'
    sto = ''.join(f'<button class="sf-s"><span class="l">{l}</span>{TX(t.split(":")[0])}<span class="t">{name(t)}</span></button>' for l, t, u, f, r in scen)
    how = ['קוראים את הסיפור שמעל הציר.', step2 or 'לוחצים על העיגול בכל זמן שבו צריך לעצור. לא משתנה כלום? לא מסמנים.',
           'לוחצים ״בדיקה״, ומקבלים את השלבים ואת עמודות הגיליון.']
    S(sid, title, h,
      f'<div class="sf" data-bare="{int(bare)}" data-one="{int(one)}" data-sc="{_html.escape(json.dumps(data, ensure_ascii=False), quote=True)}">'
      + f'<div class="sf-key">{key}</div>'
      + f'<div class="sf-top"><div class="sf-sto">{sto}</div><div class="sf-bar">'
      + (('<button class="sf-fill">' + TX('מלאו את הציר') + '</button>') if bare else '')
      + '<button class="sf-chk">' + TX('בדיקה') + '</button><button class="sf-show">' + TX('הראו לי') + '</button><button class="sf-rst">' + TX('מחדש') + '</button></div></div>'
      + '<div class="sf-qt"></div><div class="sf-ax"></div><div class="sf-br"></div><div class="sf-fb"></div><div class="sf-tab"></div>'
      + '<div class="sf-how">' + ''.join(f'<div><b>{i}</b><span>{TX(x)}</span></div>' for i, x in enumerate(how, 1)) + '</div>'
      + f'<div class="sf-note">{TX(intro)}</div></div>', kick=kick)


def _chip(icon, text):
    return f'<span class="c"><i>{icon}</i>{TX(text)}</span>'


KEY_STOP = ('<span class="k">' + TX('עוצרים כאשר:') + '</span>' + _chip('1', 'הסכום משתנה') + _chip('2', 'הריבית משתנה') + _chip('3', 'התקבולים מתחילים או נפסקים')
            + '<span class="c no">' + TX('רק האחרון שונה? לא עוצרים: ההפרש ל-fv') + '</span>')


# ================================================================ part 1: lesson 7 in one slide, and "where do we stop?"
CUR[0] = 1   # no opener: the recap goes straight in
S('s-rec7', 'מפגש 7 בשקף אחד', 'מה למדנו במפגש 7, בשקף אחד',
  '<div class="rc4">'
  + _tile(1, '1', 'ערך נוכחי של סדרה', 'אותו סכום בכל תקופה: pmt. פונקציה PV אחת מביאה להיום את כל התשלומים, והיא נוחתת תקופה אחת לפני התשלום הראשון.',
          TX('יבגני, 4,000 בכל שנה, 10 שנים, 3%: ') + '<b>' + TX('34,120.81') + '</b>' + TX('. בגיליון: ') + XL('=PV(3%,10,4000,0)'))
  + _tile(2, '2', 'בוחרים בשקלים של היום', 'כל חלופה מגיעה להיום, ורק אז משווים, בלי הסימן.',
          TX('מקבלים: בוחרים בערך הנוכחי הגבוה. משלמים: בנמוך. רונית: 250,000 במזומן מול ') + '<b>' + TX('266,008.62') + '</b>' + TX(' בתשלומים: מזומן.'))
  + _tile(3, '3', 'תשלום אחרון שונה: מפצלים', 'הקבוע ב-pmt, וההפרש ב-fv. אחרון גדול: ההפרש באותו סימן. אחרון קטן: בסימן הפוך. זו אינה נקודת עצירה.',
          TX('יובל, 25,000 במקום 10,000: ') + XL('=25000-10000') + TX(' ב-fv.'))
  + _tile(4, '4', 'סדרה מאוחרת: שני שלבים', 'שלב 1: הסדרה, נוחתת תקופה לפני התשלום הראשון. שלב 2: הדרך להיום, עם pmt של 0, ו-fv של ' + '=-C5.',
          TX('ענבר, 5,000 משנה 4 עד 9, 4%: שלב 1 נוחת בזמן 3, והשווי היום ') + '<b>' + TX('23,301.20') + '</b>. ' + TX('בקובץ מהכיתה: שרה, ברבעונים: ') + '<b>' + TX('400,157.58') + '</b>.')
  + '</div>'
  + BAND('note', 'כל השקפים של מפגש 7, ותשע שאלות הבית עם ציר זמן לכל אחת, נמצאים במצגת של מפגש 7 באתר. בשקף הבא: תרגיל אחד שמחבר את כל הכלים: איפה עוצרים?'),
  kick='חלק 1 · מה למדנו')

assert round(_fin.PV(0.03, 10, 4000, 0), 2) == -34120.81 and round(_fin.PV(0.04, 3, 0, -_fin.PV(0.04, 6, 5000, 0)), 2) == -23301.20
SF('s-stops7', 'איפה עוצרים? מפגש 7', 'איפה עוצרים? ארבע שאלות ממפגש 7',
   'בסדרה עוצרים רק כשמשהו משתנה, לא בכל תשלום.',
   [('א', 'יבגני: 4,000 ש״ח בתום כל שנה, 10 שנים. ריבית 3%.', 'שנה', [4000] * 10, ['3%'] * 10),
    ('ב', 'נכס: 6,000 ש״ח בתום כל שנה, 5 שנים, ובתום שנה 5 מתקבלים 26,000 ש״ח במקום 6,000. ריבית 4%.', 'שנה', [6000] * 4 + [26000], ['4%'] * 5),
    ('ג', 'ענבר: 5,000 ש״ח בתום כל שנה, מתום שנה 4 עד תום שנה 9. ריבית 4%.', 'שנה', [0] * 3 + [5000] * 6, ['4%'] * 9),
    ('ד', 'יובל: 10,000 ש״ח בתום כל שנה, מתום שנה 3 עד תום שנה 8, והאחרון 25,000 ש״ח. ריבית 5%.', 'שנה', [0] * 2 + [10000] * 5 + [25000], ['5%'] * 8)],
   'חלק 1 · תרגיל אינטראקטיבי', key=KEY_STOP)
