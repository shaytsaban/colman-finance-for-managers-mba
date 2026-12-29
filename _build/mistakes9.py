# Lesson 9 (29.12.2026): one common mistake of students on every board, drawn as a comic at the exact step where it happens. First ״מהר״ makes it, and
# the class is asked what is wrong; the next click is the right step of the solution, with ״רגע״ and the reason; the last scene closes the board, beside
# the words on what not to do. The scenes: comics9d.py and comics10.py. (board, words of the right step, the question; None = the board already asks there.)
_MIS = [
    ('rent', 'תקופה אחת לפני הראשון', None),
    ('gap', 'בשיפוץ לא מתקבל דבר', 'בשנים 4 ו-5 אין תקבולים. מהר מציע לוותר על שלב 2. <b>מסכימים?</b> רשמו כן או לא, ולמה.'),
    ('three', 'בחזקה של 1/12, ולא בחילוק', 'הריבית היא 6% לשנה, אפקטיבית. מהר מחלק ב-12. <b>מסכימים?</b> רשמו איך אתם עוברים לריבית חודשית.'),
    ('rchg', 'הסכום לא השתנה, אבל', None),
    ('mchg', 'המרה חדשה', None),
    ('lrc', 'שתי עצירות, <b>שלושה שלבים</b>', 'בזמן 5 הריבית משתנה, וזו עוד עצירה. סך הכול שתיים. <b>כמה שלבים יש?</b> רשמו מספר.'),
    ('all', 'רק התוספת שמחכה', ('בזמן 10 מתקבלים 40,000. מהר כותב את כולם ב-fv של שלב 1. <b>מסכימים?</b> הביטו קודם ב-pmt.', '15,000 מתוך ה-40,000')),
    ('dw1', 'Excel מחלץ את <b>הקצבה</b>', 'מהר מחלק את הצבירה ב-720, ומקבל 2,059.06. <b>הקצבה האמיתית גבוהה יותר או נמוכה יותר?</b> רשמו.'),
    ('dw2', 'לפי סדר הזמן', 'שתי עצירות: גיל 45 וגיל 60. <b>מאיזה צד מתחילים?</b> היכן הסכומים כבר ידועים?'),
    ('dw3', '<b>הקצבה החדשה.</b>', 'דחייה של 7 שנים מוסיפה 84 הפקדות. <b>מה עוד היא משנה?</b> רשמו לפחות דבר אחד.'),
    ('dw4', 'היעד עומד בסוף ההפקדות', 'היעד בגיל 67 ידוע: 1,452,219.68. <b>באיזו שורה של שלב 2 כותבים אותו</b>, pv או fv?'),
    ('ln1', '<b>היתרה:</b> 47,254.74', None),
    ('row', '<b>nper.</b> מהחזר 75 ועד', ('74 החזרים כבר שולמו. מהר אומר: 75 כבר מאחוריי, ולכן נותרו 45. <b>מסכימים?</b> ספרו מ-75 עד 120.', 'סופרים: 120 החזרים')),
    ('pre', '<b>ג. דרך 2:</b>', 'כמה החזרים יישארו? מהר מחלק: 50,000 הם כמעט 17 החזרים, ולכן נשארו 43. <b>מסכימים?</b> חשבו מה קורה לריבית.'),
    ('gr', '<b>החוב גדל:</b>', 'שלושה חודשים בלי החזרים. <b>כמה נתי חייב בסופם:</b> 100,000, או יותר? רשמו.'),
    ('lnr', 'היתרה עדיין לפי', 'היתרה ביום השינוי: <b>לפי 4% או לפי 6%?</b> חשבו באיזו ריבית נוצר החוב עד היום.'),
    ('ref', 'ההלוואה החדשה, בפלוס: 229,844.47', ('<b>pv.</b> כמה לווים מהבנק החדש? מהר כותב 227,344.47, את היתרה בלבד. <b>מה חסר?</b>', 'גם העמלה נכנסת להלוואה')),
    ('ref2', '<b>עוד לא יודעים.</b>', 'ההחזר ירד: <bdi dir="ltr">3,500 - 2,351.96 = 1,148.04</bdi> ש״ח. מהר רוצה לחתום. <b>האם גם ההלוואה זולה יותר?</b> רשמו כן או לא.'),
    ('spz', 'נמוכה יותר, כי חייבים פחות', None)]


SCX = {**globals().get('SC9', {}), **globals().get('SC10', {})}


def MISTAKES():
    seen = set(); have = {b.key for b in PBS}      # each lesson has its own boards
    for key, nd, ask in _MIS:
        if key not in have: continue
        b = next(x for x in PBS if x.key == key); seen.add(key)
        I = [i for i, s in enumerate(b.steps) if nd in s['t']]
        assert len(I) == 1, (key, nd, I)
        i = I[0]; w = i - 1     # i: the right step; w: the step that asks
        if ask:
            t, at = ask if isinstance(ask, tuple) else (ask, nd)      # a side sum may stand between the question and the answer
            w = next(j for j, s in enumerate(b.steps) if at in s['t'])
            b.steps.insert(w, dict(t=t, s=[], h=[], u=[], tmp=0, g=[], q=1)); i += 1
            for c in b.side:
                if c['at'] > w: c['at'] += 1
        assert b.steps[w].get('q'), (key, 'the step before has to ask')
        for c in b.side:      # the card that names the mistake waits for the answer
            if c['k'] == 'mix' and w <= c['at'] <= i: c['at'] = i + 1
        X = AXS.get(key)
        if X: k = 1.13 if X.K < 3 else 1.0; x, y = (X.px if X.K > 1 else 213) - 125 * k, 574 - 250 * k
        else: k, x, y = getattr(b, 'cxp', (.9, 90, 350))
        at_ = lambda x, y, k, sc: [f'<g transform="translate({x:.0f} {y:.0f}) scale({k})">{sc}</g>']
        SC = SCX[key]
        big = (280, 252, 1.29) if key in ('rchg', 'lrc', 'dw2') else (x, y, k)      # there the table is not drawn yet, and the paper is free
        for j, sc in ((w, SC[0]()), (i, SC[1]())): b.steps[j]['cx'] = at_(*big, sc)
        E_ = [q for q in b.steps if q.get('m') == 'tip']      # the end of the story, beside the words on the common mistake
        assert len(E_) == 1, (key, len(E_))
        E_[0]['cx'] = at_(*getattr(b, 'cxe', (x, y, k)), SC[2]())
        if 'ex' in b.steps[i]:      # the comic stands where the explanation would be: the explanation takes the next click
            b.steps.insert(i + 1, dict(t='<b>ומה אומר המספר?</b> קוראים אותו במילים, ולא רק מעתיקים.', s=[], h=[], u=[], tmp=1, g=[], ex=b.steps[i].pop('ex')))
            for c in b.side:
                if c['at'] > i + 1: c['at'] += 1
    assert seen == {b.key for b in PBS}, {b.key for b in PBS} - seen


MISTAKES()
