# Lesson 8 (draft, after lesson 7 of 15.12.2026). Lesson 7 stopped after Yuval (slide 25); Noa and the rising rent, rungs 10 and 11 of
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
  + '<div class="row eq2 top" style="margin-top:14px">'
  + '<div class="card"><b class="ct">במפגש 7</b><p class="lg">' + TX('ערך נוכחי של סדרה, בחירה בין חלופות, תשלום אחרון שונה, וסדרה שמתחילה מאוחר. עצרנו אחרי יובל, מדרגה 9.') + '</p></div>'
  + '<div class="card"><b class="ct">היום, מפגש 8</b><p class="lg">' + TX('כלל אחד: עוצרים בכל שינוי. קודם עוד סדרות, אחר כך ריבית שמשתנה באמצע סדרה, ובסוף שאלה שמחברת הכול.') + '</p></div></div>', kick='לפני שמתחילים')

ROUTE = [(1, 'מה למדנו במפגש 7', 'סיכום בשקף אחד, ו״איפה עוצרים?״', 'כ-15 דקות'),
         (2, 'כמה סדרות', 'כלל אחד, ומדרגות 1 עד 4', 'כ-60 דקות'),
         (3, 'ריבית שמשתנה, והכול יחד', 'מדרגות 5 עד 8', 'כ-60 דקות'),
         (4, 'סיכום ותרגול בית', 'סיכום, ושש שאלות לבית', 'עבודה עצמית'),
         (5, 'תרגול עצמי', 'שאלות חדשות, אחרי שקף הסיום', 'תרגול עצמי')]
S('s-route', 'מסלול המפגש', 'מסלול המפגש',
  '<p class="lead">' + TX('שאלה אחת מלווה את השיעור: איפה עוצרים, כשמשהו משתנה בדרך?' + (' לחצו על חלק כדי לעבור אליו.' if MODE == 'deck' else '')) + '</p><div class="route r5">'
  + ''.join(rcard(n, t, d, m, 's-rec7' if n == 1 else f'p-{n}') for n, t, d, m in ROUTE) + '</div>'
  + BAND('note', 'הדקות הן הערכה. השאלות מסודרות מהקלה לקשה, ממוספרות לפי הסדר במצגת, וכל אחת נפתרת בגיליון שלידה.'), kick='לפני שמתחילים')


# ---------------------------------------------------------------- helpers of this lesson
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


def SF(sid, title, h, intro, scen, kick):
    """The interactive "where do we stop?" (l8.js). scen: (letter, story, unit, amounts at the end of periods 1..N, rate of each period)."""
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
    sto = ''.join(f'<button class="sf-s"><span class="l">{l}</span><span class="t">{TX(t)}</span></button>' for l, t, u, f, r in scen)
    S(sid, title, h,
      f'<div class="sf" data-sc="{_html.escape(json.dumps(data, ensure_ascii=False), quote=True)}"><div class="sf-sto">{sto}</div><div class="sf-main">'
      + '<div class="sf-intro"><b>' + TX('איך עובדים') + '</b><ol><li>' + TX('בוחרים שאלה מימין.') + '</li><li>' + TX('לוחצים על כל נקודה על הציר שבה משהו משתנה: סדרה מתחילה או נעצרת, הסכום משתנה, או הריבית משתנה.') + '</li><li>'
      + TX('״בדיקה״: ירוק נכון, כתום חסר, אדום מיותר, ולכל אחד הסבר. ״הראו לי״ מסמן הכול, ובונה את השלבים.') + '</li><li>'
      + TX('חריג אחד: תשלום אחרון שונה אינו נקודת עצירה. ההפרש נכנס ל-fv של שלב 1, כמו אצל יובל.') + '</li></ol><p>' + TX(intro) + '</p></div>'
      + '<div class="sf-qt"></div><div class="sf-ax"></div><div class="sf-fb"></div><div class="sf-tab"></div>'
      + '<div class="sf-bar"><button class="sf-chk">' + TX('בדיקה') + '</button><button class="sf-show">' + TX('הראו לי') + '</button><button class="sf-rst">' + TX('מתחילים מחדש') + '</button></div></div></div>',
      kick=kick)


def _num(x, rates):
    if not isinstance(x, str): return x
    e = x[1:]
    if re.fullmatch(r'[A-Z]2', e): return rates[e[0]]
    return eval(e.replace('%', '/100').replace('^', '**'), {})


def _money(v):
    return ('−' if v < 0 else '') + f'{abs(v):,.2f}'


def SQ(sid, tag, title, stem, task, kicktag, st, plan, done_note='', done=None, xtitle='', traps=None, inotes=None, note=None):
    """A question solved in stages, one column per stage from the end (C, D, E): rate, nper and pmt of each stage, the fv of stage 1,
    and the fv of every later stage linked to the pv of the stage before it. st: dict(h, rate, nper, pmt, fv (stage 1), at, why)."""
    cols = [dict(h=x['h'], rate=x['rate'], nper=x['nper'], pmt=x['pmt'], fv=x.get('fv', 0)) for x in st]
    _d, _s, _f, _o = ft(cols, target='pv')
    rates, pv, steps, hints = {}, None, [], []
    for k, x in enumerate(st):
        L, P = chr(67 + k), chr(66 + k)
        rates[L] = _num(x['rate'], rates)
        fv = _num(x.get('fv', 0), rates) if k == 0 else -pv
        pv = _fin.PV(rates[L], _num(x['nper'], rates), x['pmt'], fv)
        if k:
            del _d[f'{L}6']; _s[f'{L}6'] = f'=-{P}5'
            cells = {f'{L}6': f'=-{P}5'}
            if isinstance(x['rate'], str) and re.fullmatch(r'=[A-Z]2', x['rate']): cells[f'{L}2'] = x['rate']
            steps.append(dict(cells=cells, note=f'<b>המעבר:</b> ה-pv של שלב {k}, בסימן הפוך, הוא ה-fv של שלב {k + 1}.' + (' אותה ריבית: ' + XL(x['rate']) + '.' if f'{L}2' in cells else '')))
        steps.append(dict(cells={f'{L}5': f'=PV({L}2,{L}3,{L}4,{L}6)'}, note=f'<b>שלב {k + 1}:</b> {_money(pv)}, {x["at"]}.' + (' ' + done_note if k == len(st) - 1 and done_note else '')))
        rt = f'{x["rate"] * 100:g}%' if not isinstance(x['rate'], str) else x['rate']
        hints.append(f'שלב {k + 1}: rate {rt}, nper {x["nper"]}, pmt {x["pmt"]:,}, fv ' + (str(x.get('fv', 0)) if k == 0 else f'=-{P}5') + '.')
    widths = {1: [210, 50, 200], 2: [200, 50, 190, 190], 3: [150, 44, 145, 145, 145]}[len(st)]
    inn = dict(inotes or {})
    for k, x in enumerate(st):
        sp = next((q for q in plan['stages'] if q['k'] == k + 1), None)
        if not x.get('why') and sp:
            x['why'] = f'מזמן {sp["b"]} לזמן {sp["a"]}: {sp["a"]} פחות {sp["b"]}, כלומר {sp["a"] - sp["b"]} תקופות.'
        if x.get('why'): inn.setdefault(f'{chr(67 + k)}3', f'<b>nper, שלב {k + 1}:</b> כותבים ' + XL(str(x['nper'])) + '. ' + x['why'])
    QX(sid, tag, title, stem, task, _d, _s, widths, [1], fmt=_f, kicktag=kicktag, qmc=SPLAN(**plan), note=note,
       hints=hints, remind='=PV(C2,C3,C4,C6)', partial=[], traps=traps or {}, inotes=inn, steps=steps,
       done=done or f'{_money(abs(pv))} ש״ח.', xtitle=xtitle)
    AUTOKEY[sid] = (f'{chr(66 + len(st))}5', pv)
    return pv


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
          TX('ענבר, 5,000 משנה 4 עד 9, 4%: שלב 1 נוחת בזמן 3, והשווי היום ') + '<b>' + TX('23,301.20') + '</b>.')
  + '</div>'
  + BAND('note', 'כל השקפים של מפגש 7, ותשע שאלות הבית עם ציר זמן לכל אחת, נמצאים במצגת של מפגש 7 באתר. בשקף הבא: תרגיל אחד שמחבר את כל הכלים: איפה עוצרים?'),
  kick='חלק 1 · מה למדנו')

assert round(_fin.PV(0.03, 10, 4000, 0), 2) == -34120.81 and round(_fin.PV(0.04, 3, 0, -_fin.PV(0.04, 6, 5000, 0)), 2) == -23301.20
SF('s-stops7', 'איפה עוצרים? מפגש 7', 'איפה עוצרים? ארבע שאלות ממפגש 7',
   'במפגש 6 עצרנו בכל סכום. בסדרה, pmt אחד מטפל בכל התשלומים, ולכן עוצרים רק כשסדרה מתחילה, נעצרת או משתנה, או כשהריבית משתנה. כל נקודת עצירה היא גבול בין שתי עמודות.',
   [('א', 'יבגני: 4,000 ש״ח בתום כל שנה, 10 שנים. ריבית 3%.', 'שנה', [4000] * 10, ['3%'] * 10),
    ('ב', 'נכס: 6,000 ש״ח בתום כל שנה, 5 שנים, ובתום שנה 5 מתקבלים 26,000 ש״ח במקום 6,000. ריבית 4%.', 'שנה', [6000] * 4 + [26000], ['4%'] * 5),
    ('ג', 'ענבר: 5,000 ש״ח בתום כל שנה, מתום שנה 4 עד תום שנה 9. ריבית 4%.', 'שנה', [0] * 3 + [5000] * 6, ['4%'] * 9),
    ('ד', 'יובל: 10,000 ש״ח בתום כל שנה, מתום שנה 3 עד תום שנה 8, והאחרון 25,000 ש״ח. ריבית 5%.', 'שנה', [0] * 2 + [10000] * 5 + [25000], ['5%'] * 8)],
   'חלק 1 · תרגיל אינטראקטיבי')
