# Practice workbook and solutions workbook, built from the same sheet specs as the deck (same cell addresses).
# Run: python3 build_xlsx.py 1  ->  ../materials/practice-1.xlsx and practice-1-solutions.xlsx
# practice: yellow cells are empty. solutions: the same cells hold live formulas. Every answer is checked three ways:
# the Python evaluator (fin.py), the deck's own engine (xl.js in node) and a LibreOffice recalculation.
import json, os, re, shutil, subprocess, sys, tempfile
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import ScatterChart, Reference, Series
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
R = lambda f: open(os.path.join(H, f), encoding='utf8').read()
MODE = 'pdf'
LESSON = int(sys.argv[1]) if len(sys.argv) > 1 else 1
exec(R('content_a.py'))
OUT = os.path.join(H, '..', 'materials')   # published: the practice workbook and its solutions, linked from the hub
NAVY, YEL, GRN, GIV = '1B2D55', 'FFF4C2', 'DDF5E6', 'EEF2FF'
thin = Side(style='thin', color='D9D2C3'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
NOTE = 'הנתונים בגיליון לקוחים מהשאלות של הקורס ואינם נתוני שוק.'


def xfmt(f):
    m = re.fullmatch(r'(pct|num)(\d)', f or '')
    if not m: return None
    d = int(m.group(2)); z = ('.' + '0' * d) if d else ''
    return ('0' + z + '%') if m.group(1) == 'pct' else ('#,##0' + z)


_NAMES = {}


def sname(sp):
    # a unique, legal sheet name from the slide title (Excel: at most 31 characters, no : / \\ ? * [ ])
    if sp['sid'] not in _NAMES:
        n = re.sub(r'[:\\/?*\[\]]', '', sp['title']).replace('  ', ' ').strip()[:31].strip()
        k, base = 2, n
        while n in _NAMES.values():
            n = base[:28].strip() + f' {k}'; k += 1
        _NAMES[sp['sid']] = n
    return _NAMES[sp['sid']]


def build(path, solved):
    wb = Workbook(); w0 = wb.active; w0.title = 'הוראות'; w0.sheet_view.rightToLeft = True; w0.column_dimensions['A'].width = 100
    lines = [f'{COURSE}, שיעור {LESSON}: ' + ('קובץ פתרונות' if solved else 'קובץ תרגול'), f'{INST} · ד״ר שי צבאן · {SEM}', '',
             ('התאים הירוקים מכילים נוסחאות חיות. שנו נתון בתא כחול, והתוצאות יתעדכנו.' if solved else 'התאים הצהובים ריקים: כתבו בהם נוסחאות. התאים הכחולים הם הנתונים.'),
             'כל גיליון כאן הוא גיליון מהמצגת, באותן כתובות תאים. כתבו נוסחאות עם הפניות לתאים, ולא מספרים. קבעו תאים עם $ לפני גרירה.',
             ('השוו לקובץ שלכם רק אחרי שפתרתם, נוסחה מול נוסחה (Ctrl+`).' if solved else 'רק אחרי שפתרתם: משווים לקובץ הפתרונות.'),
             'כל נוסחה נכונה מתקבלת. בקובץ הפתרונות מופיעה דרך אחת בלבד.', NOTE, '', 'הגיליונות:'] + [sname(s) + ': ' + s['title'].split(':', 1)[-1].strip() for s in XSPECS]
    for i, t in enumerate(lines, 1):
        c = w0.cell(i, 1, t); c.alignment = Alignment(horizontal='right', wrap_text=True); c.font = Font(name='Arial', size=16 if i == 1 else 12, bold=i == 1, color=NAVY if i == 1 else '16213A')
    for s in XSPECS:
        ws = wb.create_sheet(sname(s)); ws.sheet_view.rightToLeft = True
        for j, px in enumerate(s['widths']): ws.column_dimensions[chr(65 + j)].width = max(8, round(px / 7))
        # the title and task sit above the table when there is room (as in the lesson file), else beside it
        if s['r0'] >= 4:
            tc, tr = 'A', 1
        else:
            tc, tr = chr(65 + s['cols'] + 1), 1
            ws.column_dimensions[tc].width = 70
        ws[f'{tc}{tr}'] = s['title']; ws[f'{tc}{tr}'].font = Font(name='Arial', size=14, bold=True, color=NAVY)
        ws[f'{tc}{tr + 1}'] = re.sub(r'</?b>', '', s['qtext']) if LESSON >= 9 else s['qtext']; ws[f'{tc}{tr + 1}'].font = Font(name='Arial', size=11)
        if tc != 'A': ws[f'{tc}{tr + 1}'].alignment = Alignment(wrap_text=True, vertical='top', horizontal='right')
        for a, v in s['data'].items():
            c = ws[a]; r = int(re.sub('[A-Z]', '', a)); c.value = v; c.font = Font(name='Arial', size=12)
            if r in s['head']:
                c.fill = PatternFill('solid', fgColor=NAVY); c.font = Font(name='Arial', size=12, bold=True, color='FFFFFF'); c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True); c.border = BOX
            elif isinstance(v, str) and not v.startswith('='):
                c.font = Font(name='Arial', size=12, bold=True); c.alignment = Alignment(horizontal='right')
            else:
                c.fill = PatternFill('solid', fgColor=GIV); c.border = BOX; c.alignment = Alignment(horizontal='center')
            if xfmt(s['fmt'].get(a)): c.number_format = xfmt(s['fmt'][a])
        for a, f in s['sol'].items():
            c = ws[a]; c.fill = PatternFill('solid', fgColor=GRN if solved else YEL); c.border = BOX; c.alignment = Alignment(horizontal='center'); c.font = Font(name='Arial', size=12)
            c.number_format = xfmt(s['fmt'].get(a)) or '#,##0.00'
            if solved:
                if f.startswith('='): c.value = f
                elif f.endswith('%'): c.value = float(f[:-1]) / 100
                else: c.value = float(f) if re.fullmatch(r'-?\d+(\.\d+)?', f) else f
        if solved and s['sid'] == 'x-simple':
            ch = ScatterChart(); ch.style = 13; ch.title = 'ריבית פשוטה מול ריבית דריבית'; ch.height = 9; ch.width = 15
            ch.x_axis.title = 'שנה'; ch.y_axis.title = 'ש״ח'; ch.x_axis.delete = False; ch.y_axis.delete = False
            for col in (2, 3):
                se = Series(Reference(ws, min_col=col, min_row=4, max_row=15), Reference(ws, min_col=1, min_row=5, max_row=15), title_from_data=True); se.marker.symbol = 'circle'; ch.series.append(se)
            ws.add_chart(ch, 'E5')
        ws[f'{tc}{tr + 2}'] = NOTE; ws[f'{tc}{tr + 2}'].font = Font(name='Arial', size=10, italic=True, color='5D6A86')
        if LESSON >= 4 and tc != 'A':
            # as in the options course files: the hints beside the practice sheet, and the full solution, cell by cell, beside the solved sheet
            rr = tr + 4
            def _put(t, bold=False, col='16213A'):
                nonlocal rr
                c = ws[f'{tc}{rr}']; c.value = t; c.font = Font(name='Arial', size=11, bold=bold, color=col); c.alignment = Alignment(wrap_text=True, vertical='top', horizontal='right'); rr += 1
            if not solved:
                _put('רמזים (פותחים רק כשנתקעים):', True, NAVY)
                for k, h in enumerate(s['hints'], 1): _put(f'{k}. {h}')
                _put('את הפתרון המלא, תא אחר תא, תמצאו בקובץ הפתרונות ובמצגת (״הצעד הבא״).', False, '5D6A86')
            else:
                _put('הפתרון, תא אחר תא:', True, NAVY)
                for cells, note in s['xsteps']:
                    if note: _put(f"{', '.join(cells)}: {note}")
                if s['done']: _put('התשובה: ' + s['done'], True, '0F7A4A')
    wb.calculation.fullCalcOnLoad = True
    wb.save(path)


def engine_values():
    """The deck's engine on every spec: data plus solution, recalculated in node."""
    js = ("const fs=require('fs');eval(fs.readFileSync(process.argv[1],'utf8')+';global.XL=XL;');const P=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));"
          "const out=P.map(p=>{const S=new XL.Sheet(p.rows,p.cols);for(const k in p.data)S.set(k,String(p.data[k]));for(const k in p.sol)S.set(k,p.sol[k]);S.recalc();const o={};for(const k in p.sol){const v=S.val[k];o[k]=v&&v.err?v.err:v;}return o;});console.log(JSON.stringify(out));")
    d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
    try:
        f = os.path.join(d, 'p.json'); json.dump([dict(rows=s['rows'], cols=s['cols'], data=s['data'], sol=s['sol']) for s in XSPECS], open(f, 'w'), ensure_ascii=False)
        return json.loads(subprocess.run(['node', '-e', js, os.path.join(H, 'xl.js'), f], capture_output=True, text=True, check=True).stdout)
    finally:
        shutil.rmtree(d, True)


os.makedirs(OUT, exist_ok=True)
pr, so = f'practice-{LESSON}.xlsx', f'practice-{LESSON}-solutions.xlsx'
build(os.path.join(OUT, pr), False)
raw = os.path.join(OUT, so)
build(raw, True)
d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
pr_ = subprocess.Popen(['soffice', '--headless', f'-env:UserInstallation=file://{d}/lo', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', d, raw], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    pr_.wait(timeout=900)
except subprocess.TimeoutExpired:
    pr_.kill(); shutil.rmtree(d, True); raise SystemExit('LibreOffice did not finish')
rec = os.path.join(d, so)
V = load_workbook(rec, data_only=True); FM = load_workbook(rec)
EV = engine_values()
errs, nform, worst = [], 0, 0.0
for s, ev in zip(XSPECS, EV):
    n = sname(s)
    for a in s['sol']:
        if a in s.get('pick', ()):      # lesson 8 on: a written decision, the same text in the three places
            assert V[n][a].value == s['vals'][a] == ev[a] == s['sol'][a], (n, a); continue
        nform += 1
        lo, py, js = V[n][a].value, s['vals'][a], ev[a]
        if s['sol'][a].startswith('=') and not str(FM[n][a].value).startswith('='): errs.append((n, a, 'lost formula'))
        if not isinstance(lo, (int, float)) or isinstance(lo, bool): errs.append((n, a, 'LibreOffice', lo)); continue
        for who, x in (('python', py), ('engine', js)):
            if not isinstance(x, (int, float)): errs.append((n, a, who, x)); continue
            rel = abs(x - lo) / max(1, abs(lo)); worst = max(worst, rel)
            if rel > (1e-8 if abs(lo) < 1e-6 else 1e-9): errs.append((n, a, who, x, lo))   # a rate of 0% is a root found by iteration: noise of 1e-9
print('sheets', len(XSPECS), 'formulas', nform, 'largest relative gap (python, engine vs LibreOffice)', f'{worst:.1e}', 'errors', errs[:10])
print('rtl', all(FM[sname(s)].sheet_view.rightToLeft for s in XSPECS), '| charts', sum(len(FM[sname(s)]._charts) for s in XSPECS))
KEY = {1: {'q-1': ('C7', 57881.25), 'q-dand': ('D6', 76153.6325971544), 'q-valdi': ('E6', 169017.739749039), 'q-taltul': ('G6', -91625.2486808057), 'q-2': ('C6', -463709.62972)},
       # lesson 2: the answers as the coursebook prints them (sheet "Lecture 2"), to the cent where it gives cents
       2: {'q-del': ('D6', 37150.96), 'q-dean': ('F6', 157694.37), 't-1': ('C6', 152959.12), 'q-tal': ('E6', 173048.10), 'q-makc': ('C6', 136170.57), 'q-4': ('C6', 50931.21), 'q-5': ('C6', 192731.46)},
       # lesson 3: sheets "Lecture 2" and "Lecture 3 New". Questions 1.1 and 2 are checked against the coursebook's formulas, not its printed text
       3: {'q-zer': ('D6', 378863.90), 'q-ts': ('E6', 315865.08), 'q-tal2': ('C8', 22453.87), 'q-makd': ('C4', -4230.45), 'q-asaf': ('C4', -738.99), 'q-poz': ('C4', -224868.95),
           'q-coral': ('C4', -3133.59), 'q-ts2': ('C4', -1265.94), 'q-naama': ('C4', -9819.42), 'q-shai3': ('C4', -1010.86), 'q-tal1': ('G6', 469500.43)},
       # lesson 4: new questions; the expected values come from fin.py, checked here against Excel's own engines
       4: {'k-1': ('C4', -1683.91), 'q-n1': ('C3', 52.60), 'q-n2': ('C3', 96.61), 'q-n3': ('C3', 17.67), 'q-n4': ('C3', 121.53),
           'q-r1': ('C2', 0.081484), 'q-r3': ('C7', 0.218341), 'q-r4': ('C7', 0.121423), 'h-1': ('C6', 25431.96), 'u-6': ('C4', -1551.28),
           # part 7 and home: three questions of the coursebook (sheet "Lecture 3 New": ״מגה לבית״, question 15, question 16, home question 6)
           'f-2': ('C2', 0.0193350544), 'f-6': ('C2', 0.00948005244), 'f-8': ('C2', 0.28376303), 'h-4': ('C2', 0.012604970)},
       # lesson 5 (cut after slide 27): sheet "Lecture 4 New", the coursebook's own formula results
       5: {'q-yarom': ('D5', -81629.79), 'q-land': ('C5', -783526.17), 'q-ts7': ('C5', -232769.99)},
       # lesson 6 (pushed from lesson 5): the same sheet
       6: {'q-ronen': ('F5', -352933.17), 'q-ts7c': ('C5', -232769.99), 'q-shmuel': ('D5', -285715.39), 'q-zarov': ('D5', -398357.06), 'q-ts7b': ('D5', -216000.83), 'q-hadil': ('E5', -167526.33), 'q-valdi': ('E5', -878595.25),
           'q-ilana': ('E5', -151444.97), 'q-adiel': ('E5', -803709.04), 'h-2': ('E5', -190536.10)},
       # lesson 7 (moved from lesson 6 on 8.12.2026): sheet "Lecture 5 Final" (Moshe left out: the coursebook's formula types 6.616778% where its text says 6.16778%)
       7: {'q-bal': ('E5', -197408.63), 'q-yev': ('C5', -34120.81), 'q-grace': ('C5', -4741476.24), 'q-valm': ('C5', 817814.13), 'm-fvx': ('C5', -106199.64), 'q-inbar': ('D5', -23301.20), 'q-late': ('D5', -1834788.41)},
       # lesson 8 (draft 15.12.2026): no coursebook sheet; every stage question is checked through AUTOKEY (SQ, content_l8a.py)
       8: {},
       # lesson 9 (draft, moved from lesson 8 on 22.12.2026): checked in the same way
       9: {},
       # lesson 10 (draft, 29.12.2026): checked in the same way
       10: {}}[LESSON]
NB = len(KEY)
# lesson 6 on: every question built from its story (content_kit6.py) is checked too, against the value computed in Python
for _k, _v in globals().get('AUTOKEY', {}).items():
    KEY.setdefault(_k, _v)
for s in XSPECS:
    if s['sid'] in KEY:
        a, e = KEY[s['sid']]; v = V[sname(s)][a].value
        assert abs(v - e) < 0.006, (s['sid'], a, v, e)
print(f'key answers match the coursebook (Lecture {LESSON}):', NB, '· generated questions checked:', len(KEY) - NB)
assert not errs
shutil.copy(rec, raw)   # ship the recalculated copy, so values also show in Protected View
shutil.rmtree(d, True)
P = load_workbook(os.path.join(OUT, pr))
leak = sum(1 for s in XSPECS for a in s['sol'] if P[sname(s)][a].value is not None)
print(pr, os.path.getsize(os.path.join(OUT, pr)), so, os.path.getsize(raw), 'answers leaked into practice:', leak)
assert leak == 0
