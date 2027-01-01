# Course hub. Run: python3 build_hub.py  ->  ../index.html
import os, re
H = os.path.dirname(os.path.abspath(__file__))
n = lambda s: f'<span class="n">{s}</span>'
UP = [('בהמשך', 'קריטריונים לבחינת כדאיות השקעות'), ('בהמשך', 'קיצוב הון ובניית תחזית תזרימי מזומנים לתכניות השקעה'), (12, 'דיון אקטואלי: מקרה בוחן (Case Study) ומשמעות מעשית של פרספקטיבה פיננסית'), (13, 'חזרה ודיון אינטגרטיבי')]
D = open(os.path.join(H, '..', 'lectures', 'lecture-1', 'presentation.html'), encoding='utf8').read()
NS, NX, NM = D.count('<section class="slide'), D.count('act xlq'), D.count('class="mc"')
D2 = open(os.path.join(H, '..', 'lectures', 'lecture-2', 'presentation.html'), encoding='utf8').read()
NS2, NX2 = D2.count('<section class="slide'), D2.count('act xlq')
D3 = open(os.path.join(H, '..', 'lectures', 'lecture-3', 'presentation.html'), encoding='utf8').read()
NS3, NX3 = D3.count('<section class="slide'), D3.count('act xlq')
D4 = open(os.path.join(H, '..', 'lectures', 'lecture-4', 'presentation.html'), encoding='utf8').read()
NS4, NX4 = D4.count('<section class="slide'), D4.count('act xlq')
D5 = open(os.path.join(H, '..', 'lectures', 'lecture-5', 'presentation.html'), encoding='utf8').read()
NS5, NX5 = D5.count('<section class="slide'), D5.count('act xlq')
D6 = open(os.path.join(H, '..', 'lectures', 'lecture-6', 'presentation.html'), encoding='utf8').read()
NS6, NX6 = D6.count('<section class="slide'), D6.count('act xlq')
D7 = open(os.path.join(H, '..', 'lectures', 'lecture-7', 'presentation.html'), encoding='utf8').read()
NS7, NX7 = D7.count('<section class="slide'), D7.count('act xlq')
I7 = lambda sid: 1 + re.findall(r'<section class="slide[^"]*"[^>]*id="([^"]+)"', D7).index(sid)
D8 = open(os.path.join(H, '..', 'lectures', 'lecture-8', 'presentation.html'), encoding='utf8').read()
NS8, NX8 = D8.count('<section class="slide'), D8.count('act xlq')
I8 = lambda sid: 1 + re.findall(r'<section class="slide[^"]*"[^>]*id="([^"]+)"', D8).index(sid)
D8P = open(os.path.join(H, '..', 'lectures', 'lecture-8', 'practice.html'), encoding='utf8').read()      # 29.12.2026: the homework of lesson 8, a second deck
NS8P, NX8P = D8P.count('<section class="slide'), D8P.count('act xlq')
I8P = lambda sid: 1 + re.findall(r'<section class="slide[^"]*"[^>]*id="([^"]+)"', D8P).index(sid)
D9 = open(os.path.join(H, '..', 'lectures', 'lecture-9', 'presentation.html'), encoding='utf8').read()
NS9, NX9 = D9.count('<section class="slide'), D9.count('act xlq')
D10 = open(os.path.join(H, '..', 'lectures', 'lecture-10', 'presentation.html'), encoding='utf8').read()
NS10, NX10 = D10.count('<section class="slide'), D10.count('act xlq')
ups = ''.join(f'<li><span class="un">{n(i) if isinstance(i, int) else i if i == "בהמשך" else n(i.replace(" ו-", "-").replace(" עד ", "-"))}</span><span>{t}</span><em>בקרוב</em></li>' for i, t in UP)
src = open(os.path.join(H, '..', '..', 'finance-for-managers', 'index.html'), encoding='utf8').read()
css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
css += '''
.cgrid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}
.cnote{font-size:15px;color:var(--mut);margin-top:8px}
.grp{margin-bottom:14px}.grp h5{font-size:15.5px;font-weight:800;color:var(--navy2);margin:0 0 8px}
@media (max-width:760px){.cgrid{grid-template-columns:1fr}}
.contact{margin-top:14px;background:#fff7e0;border:2px solid #f0b429;border-radius:18px;padding:16px 24px;display:flex;gap:16px;align-items:center}
.contact .ic{font-size:34px;flex:none}
.contact h2{font-size:20px;font-weight:800;line-height:1.3;color:var(--navy2)}
.contact h2 a{direction:ltr;unicode-bidi:isolate;display:inline-block;text-decoration:underline;overflow-wrap:anywhere}
.contact p{font-size:16.5px;line-height:1.45;margin-top:3px;color:#4a4130}
@media (max-width:760px){.contact{padding:14px 16px}.contact .ic{display:none}.contact h2{font-size:18px}}
.live{margin-top:-26px;position:relative;z-index:2;background:linear-gradient(120deg,#ff6a4d,#ff8f5a);color:#fff;border-radius:20px;padding:22px 28px;display:flex;gap:20px;align-items:center;box-shadow:0 14px 34px rgba(255,106,77,.35)}
.live .ic{font-size:44px;flex:none}
.live h2{font-size:26px;font-weight:800;line-height:1.2}
.live p{font-size:16.5px;margin-top:4px;line-height:1.4}
.live p a{text-decoration:underline;font-weight:700}
.live .go{flex:none;margin-right:auto;background:#fff;color:#c4421f;font-weight:800;font-size:19px;padding:14px 26px;border-radius:14px;text-align:center;transition:transform .15s}
.live .go:hover{transform:translateY(-2px)}
.live .go small{display:block;font-weight:600;font-size:13px;color:#5d6a86}
@media (max-width:760px){.live{flex-direction:column;align-items:stretch;padding:20px 18px;margin-top:-18px}.live .ic{display:none}.live .go{margin-right:0}}
.solutions{margin-top:18px;background:#fff;border-radius:20px;padding:24px 28px;display:flex;gap:22px;align-items:flex-start;box-shadow:0 2px 0 var(--line),0 10px 30px rgba(22,33,58,.07);border-right:8px solid #6d4df2}
.solutions .ic{font-size:44px;flex:none}
.solutions h3{font-size:22px;font-weight:800;line-height:1.25}
.solutions .tag{display:inline-block;background:#ece8ff;color:#4f33c9;border-radius:99px;padding:2px 14px;font-weight:700;font-size:14px;margin-bottom:6px}
.solutions p{font-size:16px;color:var(--ink2);margin-top:6px}
.solutions .warn{margin-top:12px;background:#fff7e0;border-right:5px solid #f0b429;border-radius:10px;padding:10px 14px;font-size:15px;color:#4a4130}
.solutions .btn2{flex:none;margin-right:auto;align-self:center;background:#6d4df2;color:#fff;font-weight:800;font-size:17px;padding:12px 22px;border-radius:14px;text-align:center;transition:transform .15s}
.solutions .btn2:hover{transform:translateY(-2px)}
.solutions .btn2 small{display:block;font-weight:500;font-size:13px;opacity:.9}
.lk.x .e{background:#e3f6ea}.lk.r .e{background:#fff0d2}
.rec{margin:0 30px 26px;background:#f4f6fb;border:1px solid var(--line);border-radius:18px;padding:18px 22px 22px}
.rec h4{font-size:19px;font-weight:800;color:var(--navy2);margin:0 0 12px;display:flex;gap:10px;align-items:center}
.rec h4::before{content:"🎬";font-size:22px}
.rec .recnote{font-size:16.5px;line-height:1.65;margin:0 0 6px;color:var(--navy2)}
.rec .rech{font-size:17px;font-weight:800;color:var(--navy2);margin:16px auto 8px;max-width:880px}
.recbox{position:relative;width:100%;max-width:880px;margin:0 auto;aspect-ratio:16/9;background:#0b1326;border-radius:14px;overflow:hidden;border:4px solid var(--navy2);box-shadow:0 12px 30px rgba(22,33,58,.22)}
.recbox iframe{position:absolute;inset:0;width:100%;height:100%;border:0;display:block}
@media (max-width:760px){.rec{margin:0 18px 22px;padding:14px 14px 16px}.rec h4{font-size:17px}.recbox{border-width:3px;border-radius:12px}}
.todo{margin:0 30px 26px;background:#fff7e0;border:2px solid #f0b429;border-radius:18px;padding:18px 22px}
.todo h4{font-size:18px;color:var(--navy2);margin-bottom:8px}
.todo ol{padding-inline-start:22px;font-size:16px;line-height:1.6}
.ups{list-style:none;margin-top:18px;background:var(--card);border-radius:18px;box-shadow:0 2px 0 var(--line);overflow:hidden}
.ups li{display:flex;gap:14px;align-items:center;padding:11px 22px;border-bottom:1px solid var(--line);font-size:16.5px;font-weight:600}
.ups li:last-child{border:0}
.ups .un{flex:none;min-width:34px;padding:0 6px;white-space:nowrap;height:34px;border-radius:10px;background:#eef0f6;color:var(--navy2);display:grid;place-items:center;font-weight:800}
.ups em{margin-right:auto;font-style:normal;color:var(--mut);font-size:14px;font-weight:500}
@media (max-width:760px){.solutions{flex-direction:column;padding:20px 18px}.solutions .btn2{margin-right:0;width:100%}.todo{margin:0 18px 22px;padding:14px 16px}.ups li{padding:10px 14px}}
'''
page = f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>מימון למנהלות ומנהלים | אתר הקורס</title>
<meta name="description" content="אתר הקורס מימון למנהלות ומנהלים, המסלול האקדמי המכללה למנהל, MBA: מצגות אינטראקטיביות עם גיליונות Excel חיים, סיכומים וקובצי תרגול.">
<link rel="stylesheet" href="assets/fonts.css">
<style>{css}</style>
</head>
<body>
<header class="hero"><div class="wrap">
<div class="kick"><span>המסלול האקדמי המכללה למנהל · MBA · סמסטר א׳ תשפ״ז</span></div>
<h1>מימון למנהלות ומנהלים</h1>
<p class="lead">הקורס עוסק בערך הזמן של הכסף, בחישובי ריבית ושווי, בהלוואות ובבחינת כדאיות של השקעות. הבחינה ב-Excel, ולכן כל שאלה נפתרת בגיליון. לכל שיעור באתר: מצגת אינטראקטיבית עם גיליונות Excel חיים שבודקים את הנוסחה שלכם, סיכום כתוב, וקובץ תרגול עם קובץ פתרונות נפרד.</p>
<p class="meta">ד״ר שי צבאן</p>
</div></header>
<main class="wrap">
<section class="live" id="live">
<div class="ic">🎥</div>
<div><h2>המפגשים החיים ב-Zoom</h2><p>כל המפגשים של הקורס מתקיימים בקישור הזה.</p></div>
<a class="go" href="https://hdq-colman-ac.zoom.us/j/3160447945" target="_blank" rel="noopener">כניסה למפגש החי<small>Zoom</small></a>
</section>
<section class="contact" id="contact">
<div class="ic">✉️</div>
<div><h2>פניות לד״ר שי צבאן במייל: <a href="mailto:shay.tsaban@gmail.com">shay.tsaban@gmail.com</a></h2>
<p><b>חובה לרשום בכל פנייה את שם המוסד ואת שם הקורס.</b></p></div>
</section>
<section class="block" id="course-files">
<h2 class="sec">קובצי הקורס</h2>
<div class="cgrid">
<a class="lk s" href="materials/syllabus.pdf" target="_blank" rel="noopener"><span class="e">📋</span><span><b>סילבוס הקורס (PDF)</b><span class="d">נושאי השיעורים, קריאה, ודרישות הקורס: בחינה ב-Excel, {n('100%')} מהציון.</span></span></a>
</div>
</section>
<section class="block">
<h2 class="sec">השיעורים</h2>
<article class="lec" id="lesson-1">
<div class="lec-head"><div class="lec-n">1</div><div><h3>מבוא למימון ומטרת הפירמה, וערך עתידי</h3><div class="sub">מפגש {n(1)} · {n("3.11.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>מימון: השקעות וגיוס משאבים, ומטרת הפירמה</li>
<li>ערך כפונקציה של תזרים, עיתוי וסיכון: למה רווח הוא לא עושר</li>
<li>ריבית בפועל מול ריבית אלטרנטיבית: כמה מצטבר, ומה כדאי</li>
<li>ערך עתידי של סכום יחיד: ריבית דריבית והפונקציה FV</li>
<li>ריבית משתנה: חישוב בשלבים</li>
<li>תרגול עצמי: שש שאלות על סכום יחיד, כל אחת עם גיליון חי</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-1/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX)} גיליונות), עם בדיקה, רמזים ופתרון צעד אחר צעד.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-1/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, השאלות והפתרון שלהן בגיליון, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-1.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">כל {n(NX)} השאלות של המצגת, באותן כתובות תאים. התאים הצהובים ריקים: כותבים בהם את הנתונים ואת הנוסחאות.</span></span></a>
<a class="lk r" href="materials/practice-1-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
</div>
</div>
<div class="rec"><h4>הקלטת השיעור, מהמפגש של {n("3.11.2026")}</h4>
<div class="recbox" id="rec-1">
<iframe src="https://www.youtube-nocookie.com/embed/HJ6kjmwDoTI" title="הקלטת שיעור 1" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div></div>
<div class="todo"><h4>📝 מה עושים בשיעור {n(1)}</h4><ol>
<li><b>בשיעור:</b> עובדים במצגת, בגיליונות שבתוך השקפים.</li>
<li><b>אחרי השיעור:</b> פותרים בקובץ התרגול את כל השאלות, בלי להסתכל בפתרונות. בסוף הקובץ: שני תרגילים בסגנון הבחינה.</li>
<li><b>בדיקה:</b> רק אחרי שפתרתם, בקובץ הפתרונות. אין חובת הגשה.</li>
</ol></div>
</article>
<article class="lec" id="lesson-2">
<div class="lec-head"><div class="lec-n">2</div><div><h3>ערך עתידי של סדרה</h3><div class="sub">מפגש {n(2)} · {n("10.11.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>תזכורת למפגש 1: ערך, ריבית, FV של סכום יחיד וחישוב בשלבים</li>
<li>ערך עתידי של סדרה: אותו סכום בכל תקופה, והארגומנט pmt</li>
<li>הפקדה בסוף התקופה או בתחילתה: הארגומנט type</li>
<li>יעד מאוחר מההפקדה האחרונה: הסדרה, ואחריה צבירה</li>
<li>ריבית שמשתנה באמצע סדרה: עמודה לכל מקטע</li>
<li>אחרי שקף הסיום: {n(13)} שאלות לתרגול עצמי, וסיכום תהליכי העבודה בתרשימי זרימה</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-2/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS2)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX2)} גיליונות), עם בדיקה, רמזים, ו״הצעד הבא״ שמראה את הפתרון תא אחר תא.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-2/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, השאלות והפתרון שלהן בגיליון, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-2.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">{n(NX2)} גיליונות: כל שאלות המצגת, שאלות הבית ו-{n(13)} שאלות התרגול העצמי. רק מה שהספקנו במפגש. התאים הצהובים ריקים: כותבים בהם את הנתונים ואת הנוסחאות.</span></span></a>
<a class="lk r" href="materials/practice-2-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
</div>
</div>
<div class="rec"><h4>הקלטת השיעור, מהמפגש של {n("10.11.2026")}</h4>
<div class="recbox" id="rec-2">
<iframe src="https://www.youtube-nocookie.com/embed/0VpZ6A8-keg" title="הקלטת שיעור 2" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div></div>
<div class="todo"><h4>📝 תרגילי הבית של שיעור {n(2)}: מה פותרים, ובאיזה סדר</h4>
<p style="font-size:16px;margin:0 0 8px">במפגש הגענו עד שאלה {n(7)} של המחברת (מר דל ביוב). כל התרגילים כאן עוסקים רק במה שהספקנו, ונמצאים ב<b>קובץ התרגול</b>: לכל שאלה גיליון משלה, לפי סדר המצגת. אין חובת הגשה.</p>
<ol>
<li><b>קודם, שאלות הבית של המחברת</b> (חלק {n(5)} במצגת): שאלה {n(3)}, שי, ושאלה {n(5)}, טל (סכום יחיד בריבית משתנה, חזרה על מפגש {n(1)}). שאלה {n(2)}, דין רובינזון (ריבית שמשתנה באמצע סדרה, ואחריה צבירה).</li>
<li><b>אחר כך, התרגיל המסכם</b> (חלק {n(5)}): אור ים בע״מ, שתי תוכניות חיסכון.</li>
<li><b>תרגול עצמי</b> (חלק {n(6)}, אחרי שקף הסיום): {n(13)} שאלות, מהקלה למורכבת. סדרה, הפקדה ראשונית, type, יעד מאוחר, ריבית שמשתנה, והשוואה בין תוכניות.</li>
<li><b>איך פותרים:</b> כותבים בתאים הצהובים את נתוני השאלה ואת הנוסחאות. נתקעתם? חוזרים לשאלה במצגת: שם יש ציר זמן, רמז, תזכורת נוסחה, ו״הצעד הבא״ שממלא תא אחד בכל לחיצה ומסביר אותו.</li>
<li><b>בדיקה:</b> רק אחרי שפתרתם, מול קובץ הפתרונות, תא אחר תא.</li>
<li><b>לסיום:</b> שלושת שקפי ״סיכום בזרימה״ בסוף המצגת מסכמים את תהליך העבודה לכל סוג שאלה.</li>
</ol></div>
</article>
<article class="lec" id="lesson-3">
<div class="lec-head"><div class="lec-n">3</div><div><h3>מקטעים מורכבים, חילוץ ההפקדה והתאמת ריבית</h3><div class="sub">מפגש {n(3)} · {n("17.11.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>חיבור למפגשים {n(1)} ו-{n(2)}: המסע עד כאן, המהות, ושלושה חיזוקים</li>
<li>מקטעים מסוגים שונים: סדרה ואחריה צבירה, שלושה מקטעים, והפסקה בהפקדות</li>
<li>חילוץ ההפקדה: היעד ידוע, כמה להפקיד? הפונקציה PMT</li>
<li>התאמת ריבית לתקופת התשלום: ריבית נקובה וריבית אפקטיבית</li>
<li>סכום חד פעמי באמצע הדרך</li>
<li>אחרי שקף הסיום: {n(10)} שאלות לתרגול עצמי, וסיכום תהליכי העבודה בתרשימי זרימה</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-3/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS3)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX3)} גיליונות), עם בדיקה, רמזים, ו״הצעד הבא״ שמראה את הפתרון תא אחר תא. קו מקווקו אדום פותח הסבר נוסף.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-3/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, השאלות והפתרון שלהן בגיליון, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-3.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">{n(NX3)} גיליונות: כל שאלות המצגת, שאלות הבית ו-{n(10)} שאלות התרגול העצמי. התאים הצהובים ריקים: כותבים בהם את הנתונים ואת הנוסחאות.</span></span></a>
<a class="lk r" href="materials/practice-3-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
</div>
</div>
<div class="rec"><h4>הקלטת השיעור, מהמפגש של {n("17.11.2026")}</h4>
<div class="recbox" id="rec-3">
<iframe src="https://www.youtube-nocookie.com/embed/jpPcq3Ujquo" title="הקלטת שיעור 3" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div></div>
<div class="todo"><h4>📝 תרגילי הבית של שיעור {n(3)}: מה פותרים, ובאיזה סדר</h4>
<p style="font-size:16px;margin:0 0 8px">כל התרגילים נמצאים ב<b>קובץ התרגול</b>: לכל שאלה גיליון משלה, לפי סדר המצגת. אין חובת הגשה.</p>
<ol>
<li><b>קודם, שאלות הבית של המחברת</b> (חלק {n(5)} במצגת): שאלה {n(2)}, נעמה, ושאלה {n(3)}, שי (חילוץ ההפקדה עם התאמת ריבית). טלטול {n(1)}, מסלולים {n(4)} ו-{n(5)} (מקטעים).</li>
<li><b>אחר כך, התרגיל המסכם</b> (חלק {n(5)}): גפן בע״מ. שני סכומים חד פעמיים, יעד, והפקדה רבעונית.</li>
<li><b>תרגול עצמי</b> (חלק {n(6)}, אחרי שקף הסיום): {n(10)} שאלות, מהקלה למורכבת.</li>
<li><b>איך פותרים:</b> כותבים בתאים הצהובים את נתוני השאלה ואת הנוסחאות. את המרת הריבית כותבים בתוך התא של rate. נתקעתם? חוזרים לשאלה במצגת: שם יש רמז, תזכורת נוסחה, ו״הצעד הבא״.</li>
<li><b>בדיקה:</b> רק אחרי שפתרתם, מול קובץ הפתרונות, תא אחר תא.</li>
<li><b>לסיום:</b> שלושת שקפי ״סיכום בזרימה״ בסוף המצגת מסכמים את תהליכי העבודה.</li>
</ol></div>
</article>
<article class="lec" id="lesson-4">
<div class="lec-head"><div class="lec-n">4</div><div><h3>חילוץ מספר התקופות וחילוץ הריבית</h3><div class="sub">מפגש {n(4)} · {n("24.11.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>רענון של מפגש {n(3)}: חמש שורות, חילוץ ההפקדה, והתאמת ריבית</li>
<li>חילוץ מספר התקופות: כמה זמן ייקח להגיע ליעד? הפונקציה NPER</li>
<li>חילוץ הריבית: איזו ריבית מגולמת בעסקה? הפונקציה RATE, והמרה לריבית שנתית</li>
<li>״תשלומים ללא ריבית״ והלוואה: הריבית שמסתתרת בעסקה</li>
<li>תרשים החלטה: איזו פונקציה, לפי השורה שחסרה</li>
<li>אחרי שקף הסיום: {n(6)} שאלות לתרגול עצמי</li>
<li><b>חדש, אחרי המפגש:</b> חלק {n(7)}, תרגול מודרך בהסדרי מימון. למה המחיר במזומן, למה בפלוס, מתי fv הוא {n(0)}, ומה עושים עם מקדמה ותשלום בסוף</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-4/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS4)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX4)} גיליונות), עם בדיקה, רמזים, ו״הצעד הבא״ שמראה את הפתרון תא אחר תא. קו מקווקו אדום פותח הסבר נוסף.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-4/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, השאלות והפתרון שלהן בגיליון, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-4.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">{n(NX4)} גיליונות: כל שאלות המצגת, שאלות הבית, {n(6)} שאלות התרגול העצמי ו-{n(12)} שאלות התרגול המודרך בהסדרי מימון. ליד כל גיליון: השאלה ורמזים. התאים הצהובים ריקים: כותבים בהם את הנתונים ואת הנוסחאות.</span></span></a>
<a class="lk r" href="materials/practice-4-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">אותם גיליונות עם נוסחאות חיות, וליד כל גיליון הפתרון מוסבר תא אחר תא. פותחים רק אחרי שפותרים.</span></span></a>
</div></div>
</div>
</div>
<div class="rec"><h4>הקלטת השיעור, מהמפגש של {n("24.11.2026")}</h4>
<div class="recbox" id="rec-4">
<iframe src="https://www.youtube-nocookie.com/embed/g6drYrgCcnY" title="הקלטת שיעור 4" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div></div>
<div class="todo"><h4>📝 תרגילי הבית של שיעור {n(4)}: מה פותרים, ובאיזה סדר</h4>
<p style="font-size:16px;margin:0 0 8px">כל התרגילים נמצאים ב<b>קובץ התרגול</b>: לכל שאלה גיליון משלה, לפי סדר המצגת. אין חובת הגשה.</p>
<ol>
<li><b>קודם, התרגול המודרך בהסדרי מימון</b> (חלק {n(7)}, בסוף המצגת): {n(10)} שאלות ו-{n(2)} בדיקות הבנה. בכל שאלה עונים קודם על ארבע שאלות: מה מקבלים היום (המחיר במזומן), באיזה סימן (פלוס), מה נשאר בסוף (fv), והאם יש מקדמה.</li>
<li><b>אחר כך, שש שאלות הבית</b> (חלק {n(5)}): חיסכון מול הלוואה, ספה עם מקדמה, רכב בהלוואת בלון, אייפון מהמחברת, טלפון עם תשלום ראשון ביום הקנייה, וכמה תשלומים עד שהחוב נגמר.</li>
<li><b>תרגול עצמי</b> (חלק {n(6)}, אחרי שקף הסיום): {n(6)} שאלות, מהקלה למורכבת. בכל אחת מזהים קודם איזו שורה חסרה.</li>
<li><b>איך פותרים:</b> כותבים בתאים הצהובים את נתוני השאלה ואת הנוסחה. מה שיוצא במינוס, מה שמתקבל בפלוס. נתקעתם? הרמזים כתובים ליד כל גיליון, ובמצגת יש ״הצעד הבא״.</li>
<li><b>בדיקה:</b> רק אחרי שפתרתם, מול קובץ הפתרונות, תא אחר תא.</li>
</ol></div>
</article>
<article class="lec" id="lesson-5">
<div class="lec-head"><div class="lec-n">5</div><div><h3>הסדרי מימון וערך נוכחי של סכום יחיד</h3><div class="sub">מפגש {n(5)} · {n("1.12.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>fv: מציבים או מניחים {n(0)}? הסדרי השקעה מול הסדרי מימון, הלוואות רכב בבלון מהעולם האמיתי, והנחות סמויות שמשנות את ה-pv</li>
<li>מערך עתידי לערך נוכחי: אותו ציר, בכיוון ההפוך</li>
<li>הפונקציה PV, ריבית אלטרנטיבית, ומה השווי אומר</li>
<li>שש שאלות בית עם פתרון מפורט, ו-{n(4)} שאלות לתרגול עצמי</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-5/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS5)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX5)} גיליונות), עם בדיקה, רמזים, ו״הצעד הבא״ שמראה את הפתרון תא אחר תא.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-5/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, השאלות והפתרון שלהן בגיליון.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-5.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">{n(NX5)} גיליונות: שאלות המצגת, שאלות הבית ותרגול עצמי. ליד כל גיליון: השאלה ורמזים.</span></span></a>
<a class="lk r" href="materials/practice-5-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">נוסחאות חיות, וליד כל גיליון הפתרון מוסבר תא אחר תא.</span></span></a>
</div></div>
</div>
</div>
<div class="rec"><h4>הקלטת השיעור, מהמפגש של {n("1.12.2026")}</h4>
<div class="recbox" id="rec-5">
<iframe src="https://www.youtube-nocookie.com/embed/mUXkGvzxMQg" title="הקלטת שיעור 5" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div></div>
<div class="todo"><h4>📝 תרגילי הבית של שיעור {n(5)}: מה פותרים, ובאיזה סדר</h4>
<p style="font-size:16px;margin:0 0 8px">כל התרגילים נמצאים ב<b>קובץ התרגול</b>, לפי סדר המצגת, והם עוסקים רק במה שלמדנו עד שקף {n(27)}. אין חובת הגשה.</p>
<ol>
<li><b>קודם, שש שאלות הבית</b> (חלק {n(4)} במצגת): מטבח במימון מול מטבח אחרי חיסכון, רכב עם בלון והנחה סמויה, הלוואה עם עמלה ותשלום בחתימה, מענק עתידי בשתי ריביות, איגרת חוב מול המחיר המבוקש, ורכב תמורת שיק דחוי.</li>
<li><b>אחר כך, תרגול עצמי</b> (חלק {n(5)}, אחרי שקף הסיום): {n(4)} שאלות על ערך נוכחי והסדרי מימון.</li>
<li><b>בכל שאלה, לפני הנוסחה:</b> מה מקבלים היום (pv, בפלוס במימון), מה יוצא בכל תקופה (pmt), ומה קורה ביום האחרון (fv: {n(0)}, יעד, או תשלום בסוף).</li>
<li><b>בדיקה:</b> רק אחרי שפתרתם, מול קובץ הפתרונות, תא אחר תא.</li>
<li><b>מה נשאר פתוח:</b> בכיתה עצרנו בשאלה על הנכס של ד״ר צבאן, אחרי סעיפים א ו-ב. סעיף ג, ריבית שעולה, נפתר בפתיחת מפגש {n(6)}.</li>
</ol></div>
</article>
<article class="lec" id="lesson-6">
<div class="lec-head"><div class="lec-n">6</div><div><h3>ערך נוכחי בשלבים: ריבית שמשתנה וכמה סכומים</h3><div class="sub">מפגש {n(6)} · {n("8.12.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>ממשיכים מהשאלה שבה עצרנו במפגש {n(5)}: הנכס של ד״ר צבאן, סעיף ג, והריבית עולה</li>
<li>למה גם ציפיות לריבית, ולא רק הריבית בפועל, משנות את השווי</li>
<li>ריבית שמשתנה: מהסוף להתחלה, תחנה אחר תחנה, ובדיקת סבירות לתשובה</li>
<li>ריבית שנתונה בטבלה, שנה אחרי שנה: מסמנים איפה היא משתנה, וכל קבוצה היא שלב (רונן שורן)</li>
<li>כמה סכומים בעתיד: כל תקבול עומד בפני עצמו, ובתחנה שלו מוסיפים אותו</li>
<li>איך קוראים כל סוג של שאלה, ובמה הוא שונה משאלות קודמות</li>
<li>תשע שאלות בית, ואחרי שקף הסיום {n(7)} שאלות לתרגול עצמי</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-6/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS6)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX6)} גיליונות), עם בדיקה, רמזים, ו״הצעד הבא״ שמראה את הפתרון תא אחר תא.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-6/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, השאלות והפתרון שלהן בגיליון.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-6.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">{n(NX6)} גיליונות: שאלות המצגת, שאלות הבית ותרגול עצמי. ליד כל גיליון: השאלה ורמזים.</span></span></a>
<a class="lk r" href="materials/practice-6-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">נוסחאות חיות, וליד כל גיליון הפתרון מוסבר תא אחר תא.</span></span></a>
</div></div>
</div>
</div>
<div class="rec"><h4>הקלטות השיעור, מהמפגש של {n("8.12.2026")}</h4>
<p class="recnote">לאור הקושי שביטאו חלק מהסטודנטים, העליתי את הקלטות שתי הקבוצות בנפרד. מי שהתבלבל בהקלטת קבוצת {n("16:00")} יכול לעיתים להיעזר בהקלטת קבוצת {n("19:00")}, שבה חזרתי על הדברים, לעיתים באופן מעט שונה.</p>
<h5 class="rech">קבוצת {n("16:00")}</h5>
<div class="recbox" id="rec-6">
<iframe src="https://www.youtube-nocookie.com/embed/ufmUcmuSoF8" title="הקלטת שיעור 6, קבוצת 16:00" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>
<h5 class="rech">קבוצת {n("19:00")}</h5>
<div class="recbox" id="rec-6b">
<iframe src="https://www.youtube-nocookie.com/embed/oVhzMbImjoQ" title="הקלטת שיעור 6, קבוצת 19:00" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div></div>
<div class="todo"><h4>📝 תרגילי הבית של שיעור {n(6)}: מה פותרים, ובאיזה סדר</h4>
<p style="font-size:16px;margin:0 0 8px">בכיתה, בשתי הקבוצות, עצרנו אחרי שאלת אילנה, בסוף חלק {n(3)}. שאלת עדיאל לא נפתרה בכיתה, והיא חלק מתרגול הבית. שקפי התוכן שלא הספקנו נמצאים במלואם במצגת הזו, ועיקריהם מסוכמים בפתיחת מפגש {n(7)}. המצגת עודכנה אחרי השיעור: בכל סוג של שאלה, איך קוראים אותה, ציר זמן שנפתח בלחיצות (שלב, nper ו-rate מתחת לכל חץ, והשווי בכל נקודת עצירה), חץ בגיליון מה-pv של שלב ל-fv של השלב הבא, והסבר לכל צעד. כל התרגילים נמצאים ב<b>קובץ התרגול</b>, לפי סדר המצגת. אין חובת הגשה.</p>
<ol>
<li><b>קודם, שאלת עדיאל</b> (סוף חלק {n(3)}): שלושה סכומים ושלוש ריביות. לא הספקנו אותה בכיתה, ויש לה פתרון מלא בגיליון.</li>
<li><b>תשע שאלות הבית</b> (חלק {n(4)}), מהקלה למורכבת: אורית (ריבית שעולה), טובולינה (שלוש ריביות), מלון בוטיק (שני תקבולים), שירה בשני סעיפים (שלושה תקבולים, ואותו סכום כולו בסוף), חוות שמש (תקבול בנקודת השינוי), זכויות יוצרים (שינוי ריבית בין שני תקבולים), איפה הטעות (שני תקבולים), ואיגרת חוב (ריבית שנתונה בטבלה).</li>
<li><b>אחר כך, תרגול עצמי</b> (חלק {n(5)}, אחרי שקף הסיום): {n(7)} שאלות, עד ארבע עמודות, והאחרונה עם ריבית מטבלה.</li>
<li><b>בכל שאלה, לפני הגיליון:</b> ״איך קוראים את השאלה?״ וציר הזמן: איפה כל סכום, איפה משתנה הריבית, וכמה עמודות.</li>
<li><b>בדיקה:</b> הכפתור ״בדיקה״ בגיליון, או קובץ הפתרונות, תא אחר תא.</li>
<li><b>מה במפגש {n(7)}:</b> סיכום קצר של שקפי התוכן שלא הספקנו (״איך קוראים״, ״כל תקבול עומד בפני עצמו״, ״ולדי על ציר הזמן״ ו״השווי מגיב לציפיות״) ומפת החלטות, ואחריהם ערך נוכחי של סדרה, ובחירה בין חלופות. את השקפים המלאים קוראים במצגת של מפגש {n(6)}.</li>
</ol></div>
</article>
<article class="lec" id="lesson-7">
<div class="lec-head"><div class="lec-n">7</div><div><h3>ערך נוכחי של סדרה ובחירה בין חלופות</h3><div class="sub">מפגש {n(7)} · {n("15.12.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>פותחים בסיכום של מפגש {n(6)} בשקף אחד, ובמפת החלטות אינטראקטיבית: איזו שאלה לפניי, ואיך פותרים אותה</li>
<li>ערך נוכחי של סדרה: כל תשלום חוזר להיום לחוד, ו-PV אחת מביאה את כולם יחד</li>
<li>מהניסוח לחמש השורות: מה נכנס ל-pmt, ומה ל-fv</li>
<li>סולם של {n(9)} שאלות, מהקל אל הכבד: סדרה שנתית, סדרה חודשית, בחירה בין חלופות, תשלום אחרון שונה (ולדי ורונית), סדרה שמתחילה מאוחר, ויובל: סדרה מאוחרת שהתקבול האחרון בה שונה</li>
<li>מהקובץ שבכיתה: שרה (סדרה רבעונית דחויה) ושרי (סדרה חצי שנתית דחויה, והתקבול האחרון שונה). לכל אחת שקף הסבר עם ציר זמן וגרף, וגיליון עם הטעויות הנפוצות</li>
<li>תשע שאלות בית באותו סדר, ולצד כל אחת ציר זמן שנפתח בלחיצות, עם הסבר מאחורי כל קישור</li>
<li>ההמשך: נועה במפגש {n(8)}, וכמה סדרות וריבית שמשתנה במפגשים {n(8)} ו-{n(9)}</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-7/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS7)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX7)} גיליונות). ליד כל סדרה: ציר זמן שנפתח בלחיצות, עם הסברים.</span></span></a>
<a class="lk x" href="materials/l7-class-file.xlsx" download><span class="e">📊</span><span><b>הקובץ מהשיעור (Excel)</b><span class="d">שרה ושרי, כפי שנפתרו בכיתה (שקפים {n(I7('s-sara'))} עד {n(I7('q-shari'))}).</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-7/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-7.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">{n(NX7)} גיליונות: שאלות המצגת, תשע שאלות הבית ותרגול עצמי, לפי סדר המצגת. ליד כל גיליון: השאלה ורמזים.</span></span></a>
<a class="lk r" href="materials/practice-7-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">נוסחאות חיות, וליד כל גיליון הפתרון מוסבר תא אחר תא.</span></span></a>
</div></div>
</div>
</div>
<div class="rec"><h4>הקלטת השיעור, מהמפגש של {n("15.12.2026")}, קבוצת {n("19:00")}</h4>
<p class="recnote">בהקלטה: השיעור עד שאלת יובל, ואחריה שרה ושרי בקובץ ה-Excel מהכיתה. ההסבר המלא של שתיהן, צעד אחר צעד, נמצא במצגת בשקפים {n(I7("s-sara"))} עד {n(I7("q-shari"))}.</p>
<div class="recbox" id="rec-7">
<iframe src="https://www.youtube-nocookie.com/embed/b2pJv1sEA_8" title="הקלטת שיעור 7, קבוצת 19:00" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div></div>
<div class="todo"><h4>📝 תרגילי הבית של שיעור {n(7)}: מה פותרים, ובאיזה סדר</h4>
<p style="font-size:16px;margin:0 0 8px">סיימנו את המצגת: בשתי הקבוצות השאלה האחרונה בכיתה הייתה שאלת יובל, מדרגה {n(9)} בסולם (שקף {n(I7("q-yuval"))}). בקבוצת {n("19:00")} פתרנו אחריה גם את שרה ושרי מהקובץ שבכיתה. שתיהן נמצאות במצגת מיד אחרי יובל (שקפים {n(I7("s-sara"))} עד {n(I7("q-shari"))}), לכל הסטודנטים. אחריהן: שקף סיכום של המפגש, ותשע שאלות בית רק על מה שלמדנו. נועה (מדרגה {n(10)}) עברה למפגש {n(8)}, ודמי השכירות (מדרגה {n(11)}) למפגש {n(9)}. כל התרגילים נמצאים ב<b>קובץ התרגול</b>, לפי סדר המצגת. אין חובת הגשה.</p>
<ol>
<li><b>תשע שאלות הבית</b> (חלק {n(5)}), באותו סדר כמו הסולם: מלגה (סדרה שנתית), חוזה שירות (סדרה חודשית), רכב (מזומן מול תשלומים), דירה להשקעה (fv כתוספת), ליסינג (תשלום אחרון גדול), קורס (תשלום אחרון קטן), בית מרקחת (סדרה מאוחרת), תמלוגים (סדרה מאוחרת, בחודשים), ופטנט (סדרה מאוחרת, והתקבול האחרון שונה).</li>
<li><b>בכל שאלה, לפני הגיליון:</b> ציר הזמן שליד השאלה. כל לחיצה מוסיפה שלב, ומאחורי כל קישור מקווקו יש הסבר: למה השלב נוחת שם, ומה נכנס ל-fv.</li>
<li><b>אחר כך, תרגול עצמי</b> (חלק {n(6)}, אחרי שקף הסיום): מאיה (חזרה על מפגש {n(6)}), ועוד שמונה שאלות מהקל אל הכבד: קצבה, פיצוי, זיכיון רבעוני, רכב, מענק שהתקבול האחרון בו קטן, ושלוש סדרות דחויות. בכל אחת פתרון מלא, תא אחר תא.</li>
<li><b>בדיקה:</b> הכפתור ״בדיקה״ בגיליון, או קובץ הפתרונות, תא אחר תא.</li>
</ol></div>
</article>
<article class="lec" id="lesson-8">
<div class="lec-head"><div class="lec-n">8</div><div><h3>סדרה דחויה, עצירה בכל שינוי ובחירה בין חלופות</h3><div class="sub">מפגש {n(8)} · {n("22.12.2026")}</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>פותחים במפגש {n(7)} בשקף אחד, ובתרגיל אינטראקטיבי: ״איפה עוצרים?״. בכל שלב מסמנים על הציר את התקבול הראשון, ממלאים pmt, ‏nper, ‏rate ו-fv, ובודקים לאן נוחתים: תקופה אחת לפני התקבול הראשון</li>
<li>סדרה דחויה בשני ניסוחים: ״התקבול הראשון בעוד 3 שנים״, מול ״משך העסקה 10 שנים, וב-3 הראשונות אין תקבולים״. שני צירים, ואותה שאלה בשני הניסוחים: אותם מספרים, ושתי תשובות</li>
<li>כלל אחד: עוצרים בכל שינוי. כשהריבית משתנה באמצע סדרה, התקבולים עד מועד השינוי, כולל התקבול שבו, הם סדרה אחת, והתקבולים שאחריו הם סדרה אחרת</li>
<li>בחירה בין חלופות, עד הסוף: PV לכל חלופה, ערך מוחלט, מקבלים או משלמים, ולכן גבוה או נמוך, ולמה. שאלת נועה בכיתה, ושקף שמסכם את ארבעת הצעדים</li>
<li>תרגילי הבית: דף דרך, שני חימומים אינטראקטיביים, ושתים עשרה שאלות באותה רמה, מהקל אל הכבד. ליד כל שאלה: ציר זמן שנפתח בלחיצות, גיליון Excel חי עם רמז ופתרון תא אחר תא, וקישורי ״טעות״</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-8/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS8)} שקפים, עד המקום שבו עצרנו, וגיליון Excel חי ליד כל שאלה ({n(NX8)} גיליונות).</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-8/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk p" href="lectures/lecture-8/practice.html"><span class="e">🏠</span><span><b>מצגת תרגילי הבית</b><span class="d">{n(NS8P)} שקפים: דף דרך, שני חימומים, שתים עשרה שאלות ותרגול עצמי, וגיליון חי ליד כל שאלה.</span></span></a>
<a class="lk x" href="materials/practice-8.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">{n(NX8 + NX8P)} גיליונות: שאלות המצגת, שתים עשרה שאלות הבית ותרגול עצמי, לפי סדר המצגת. ליד כל גיליון: השאלה ורמזים.</span></span></a>
<a class="lk r" href="materials/practice-8-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">נוסחאות חיות, וליד כל גיליון הפתרון מוסבר תא אחר תא.</span></span></a>
</div></div>
</div>
</div>
<div class="rec"><h4>הקלטת השיעור, מהמפגש של {n("22.12.2026")}, קבוצת {n("19:00")}</h4>
<p class="recnote">בהקלטה: השיעור עד שאלת נועה (שקף {n(I8("q-noa"))}), כולל הפתרון המלא והבחירה. שאלות {n(3)} ו-{n(4)} (שקפים {n(I8("q-wc"))} ו-{n(I8("q-wd"))}) לא נפתרו בהקלטה. כדאי לפתור אותן לפני תרגילי הבית: לכל אחת יש במצגת גיליון חי, עם רמז ופתרון מלא.</p>
<div class="recbox" id="rec-8">
<iframe src="https://www.youtube-nocookie.com/embed/8fGNxy-dcKU" title="הקלטת שיעור 8, קבוצת 19:00" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div></div>
<div class="todo"><h4>📝 תרגילי הבית של שיעור {n(8)}: מה פותרים, ובאיזה סדר</h4>
<p style="font-size:16px;margin:0 0 8px">בשתי הקבוצות הגענו לשאלת נועה (שקף {n(I8("q-noa"))}). ההמשך, כמה סדרות, קצבאות והלוואות, במפגש {n(9)}. כל תרגילי הבית הם על מה שלמדנו, באותה רמה, והם במצגת נפרדת: <a href="lectures/lecture-8/practice.html">מצגת תרגילי הבית</a>. מספרי השקפים כאן הם במצגת הזו. אין חובת הגשה.</p>
<ol>
<li><b>לפני שמתחילים:</b> שקף הסיכום של הבחירה (שקף {n(I8("s-close"))} במצגת השיעור) ודף הדרך (שקף {n(I8P("s-how8"))}): חמש שאלות ששואלים לפני שפותחים גיליון.</li>
<li><b>שני חימומים:</b> ״איפה עוצרים?״ בחמש שאלות חדשות (שקף {n(I8P("s-stopsh"))}), ו״סוגרים את הבחירה״ בשש שאלות קצרות (שקף {n(I8P("s-closeh"))}).</li>
<li><b>ארבע שאלות על סדרות</b> (שקפים {n(I8P("u-w1"))} עד {n(I8P("h-w2"))}): סדנה, שלט פרסום, ושני הניסוחים של הסדרה הדחויה.</li>
<li><b>ארבע שאלות בחירה</b> (שקפים {n(I8P("h-c1"))} עד {n(I8P("h-c4"))}): בשתיים מקבלים כסף (שטח חקלאי, חנות), ובשתיים משלמים (מתקני חצר, מדפסות). כל אחת נסגרת בערך מוחלט, בבחירה ובנימוק.</li>
<li><b>ארבע שאלות מאתגרות</b> (שקפים {n(I8P("h-1"))} עד {n(I8P("h-c5"))}): סדרה ואחריה סדרה, ריבית שמשתנה, סדרה מאוחרת עם ריבית שמשתנה, ומגרש: הכול יחד, ובחירה.</li>
<li><b>מי שרוצה עוד:</b> ארבע שאלות לתרגול עצמי (שקפים {n(I8P("u-w3"))} עד {n(I8P("u-3"))}).</li>
<li><b>בדיקה:</b> הכפתור ״בדיקה״ בגיליון, או קובץ הפתרונות, תא אחר תא.</li>
</ol></div>
</article>
<article class="lec" id="lesson-9">
<div class="lec-head"><div class="lec-n">9</div><div><h3>ערך נוכחי בשלבים: סדרות, קצבאות והלוואות</h3><div class="sub">מפגש {n(9)} · {n("29.12.2026")} <strong style="display:inline-block;margin:4px 8px 0 0;padding:4px 14px;border-radius:10px;background:#ffe08a;border:2px solid #d99a00;color:#4a2c00;font-weight:800;line-height:1.45">📌 לשתי הקבוצות, {n("16:00")} וגם {n("19:00")}: במפגש הבא נתחיל את נושא ההלוואות מחדש, מאפס.</strong></div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>השיעור נפתח בדוכן של ניסימיקו: {n("290,000")} ש״ח היום, או {n("336,000")} לאורך {n(5)} שנים? התשובה בשאלה {n(1)}</li>
<li>ממשיכים מהמקום שעצרנו: איך סוגרים שאלת בחירה עד הסוף, ושני חימומים אינטראקטיביים</li>
<li>סולם של {n(7)} שאלות, מהקל אל הכבד: סדרה ואחריה סדרה, הפסקה בין סדרות, שלוש סדרות, ריבית שמשתנה באמצע סדרה שנתית וחודשית, סדרה מאוחרת בריבית משתנה, ושאלה שמחברת הכול ומסתיימת בבחירה</li>
<li>הפקדות ומשיכות (איזון אקטוארי): הצבירה ביום הפרישה, והקצבה שהיא מממנת. מסלול אחד, החלפת מסלול, דחיית פרישה, והשאלה ההפוכה: כמה להפקיד לקצבה רצויה</li>
<li>הלוואות: לוח שפיצר שורה אחר שורה, כמה מכל החזר הוא ריבית, כמה קרן, וכמה עוד חייבים</li>
<li>{n(D9.count(' data-bk="'))} שאלות נפתרות בעיפרון שכותב ומצייר צעד אחר צעד: הציר, הקשתות, נקודות העצירה והטבלה. אחר כך אותה שאלה בגיליון חי</li>
<li>{n(11)} שאלות לתרגול עצמי, רק על מה שנלמד, עם מפה: באיזו שאלה מתרגלים מה</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-9/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור</b><span class="d">{n(NS9)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX9)} גיליונות).</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-9/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-9.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">{n(NX9)} גיליונות: שאלות המצגת ו-{n(11)} שאלות לתרגול עצמי, לפי סדר המצגת. ליד כל גיליון: השאלה ורמזים.</span></span></a>
<a class="lk r" href="materials/practice-9-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">נוסחאות חיות, וליד כל גיליון הפתרון מוסבר תא אחר תא.</span></span></a>
</div></div>
</div>
</div>
<div class="rec"><h4>הקלטות השיעור, מהמפגש של {n("29.12.2026")}</h4>
<h5 class="rech">קבוצת {n("16:00")}</h5>
<div class="recbox" id="rec-9">
<iframe src="https://www.youtube-nocookie.com/embed/vbmW2tmqTVg" title="הקלטת שיעור 9, קבוצת 16:00" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div>
<h5 class="rech">קבוצת {n("19:00")}</h5>
<div class="recbox" id="rec-9b">
<iframe src="https://www.youtube-nocookie.com/embed/UGr5d5MGznQ" title="הקלטת שיעור 9, קבוצת 19:00" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
</div></div>
</article>
<article class="lec" id="lesson-10">
<div class="lec-head"><div class="lec-n">10</div><div><h3>הלוואות לעומק: שורה אחת בלוח, שינויים ומיחזור (טיוטה)</h3><div class="sub">מפגש {n(10)} · טיוטה, עוד תתעדכן לפני השיעור</div></div></div>
<div class="lec-body">
<div><h4>מה לומדים בשיעור</h4><ul class="learn">
<li>השיעור נפתח במאפייה של מפגש {n(9)}: שולמו {n(3)} החזרים מתוך {n(5)}, והבנק אומר שנותר יותר ממה שחשבתם. לאן נעלמו {n("7,371.50")} ש״ח?</li>
<li>שורה אחת בלוח שפיצר, בלי לבנות את כולו: כמה חייבים היום, וכמה מההחזר הבא הוא ריבית</li>
<li>התנאים משתנים: החזרים שמתחילים מאוחר, ריבית שעולה באמצע, ופירעון חלקי בשתי דרכים</li>
<li>מיחזור: היתרה, העמלה, ולמה החזר נמוך יותר אינו בהכרח הלוואה זולה יותר</li>
<li>{n(D10.count(' data-bk="'))} שאלות נפתרות בעיפרון, צעד אחר צעד, ולכל אחת גיליון חי</li>
<li>{n(6)} שאלות לתרגול עצמי, עם מפה: באיזו שאלה מתרגלים מה</li>
</ul></div>
<div><h4>חומרי השיעור</h4>
<div class="grp"><h5>1. בשיעור</h5><div class="links">
<a class="lk p" href="lectures/lecture-10/presentation.html"><span class="e">🖥️</span><span><b>מצגת השיעור (טיוטה)</b><span class="d">{n(NS10)} שקפים, וגיליון Excel חי ליד כל שאלה ({n(NX10)} גיליונות).</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי השיעור, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-10/summary.pdf"><span class="e">📄</span><span><b>סיכום השיעור (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk x" href="materials/practice-10.xlsx" download><span class="e">📊</span><span><b>קובץ התרגול (Excel)</b><span class="d">{n(NX10)} גיליונות: שאלות המצגת ו-{n(6)} שאלות לתרגול עצמי, לפי סדר המצגת. ליד כל גיליון: השאלה ורמזים.</span></span></a>
<a class="lk r" href="materials/practice-10-solutions.xlsx" download><span class="e">✅</span><span><b>קובץ הפתרונות (Excel)</b><span class="d">נוסחאות חיות, וליד כל גיליון הפתרון מוסבר תא אחר תא.</span></span></a>
</div></div>
</div>
</div>
</article>
<h2 class="sec" style="margin-top:36px">השיעורים הבאים</h2>
<ul class="ups">{ups}</ul>
</section>
<footer>ד״ר שי צבאן · פניות במייל: <a href="mailto:shay.tsaban@gmail.com">shay.tsaban@gmail.com</a>, עם שם המוסד ושם הקורס</footer>
</main>
</body>
</html>
'''
assert '—' not in page and '־' not in page
open(os.path.join(H, '..', 'index.html'), 'w', encoding='utf8').write(page)
print('hub', len(page))
