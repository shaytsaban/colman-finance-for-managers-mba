# 29.12.2026 (Shay): both groups stopped at slide 19 of lesson 8 (Noa). The deck of the lesson ends there, with the closing slide; what was not
# reached goes, whole and unchanged, to a second deck of the same lesson: lectures/lecture-8/practice.html (python3 build_deck.py 8 practice).
_ids = [s['id'] for s in SL]
_c = _ids.index('p-4')
assert _ids[_c - 1] == 's-close' and _ids[_c - 2] == 'q-noa' and len(SL) == 43
_btn = lambda href, t: f'<a href="{href}" style="display:inline-block;margin:0 0 0 12px;padding:10px 22px;border-radius:999px;background:#7fe3d6;color:#0f1f3d;font-weight:800;font-size:21px;text-decoration:none">{TX(t)}</a>'
OUTF = 'presentation.html'
if 'practice' in sys.argv:
    OUTF = 'practice.html'
    SL[:] = [s for s in SL if s['kind'] == 'title'] + SL[_c:]
    LMETA.update(h1=('מפגש 8:', 'תרגילי הבית ותרגול עצמי'), title='תרגילי הבית ותרגול עצמי',
                 sub='דף דרך, שני חימומים אינטראקטיביים, ושתים עשרה שאלות מהקלה לקשה. אחרי שקף הסיום: ארבע שאלות לתרגול עצמי. ליד כל שאלה גיליון חי, עם רמז ופתרון תא אחר תא.')
    next(s for s in SL if s['id'] == 's-end')['more'] = _btn('presentation.html', 'חזרה למצגת השיעור') + _btn('../lecture-9/presentation.html', 'למצגת מפגש 9')
else:
    _r = next(s for s in SL if s['id'] == 's-route')
    for _n in (4, 5):
        _o = f'data-go="p-{_n}"'
        assert _r['body'].count(_o) == 1
        _r['body'] = _r['body'].replace(_o, f'onclick="location.href=\'practice.html#p-{_n}\'"')
    SL[:] = SL[:_c] + [dict(id='s-end', title='סיום', kind='end', part=None, h='', body='', cls='', kick=None,
                            more=_btn('practice.html', 'תרגילי הבית ותרגול עצמי, במצגת נפרדת') + _btn('../lecture-9/presentation.html', 'ממשיכים במפגש 9'))]
