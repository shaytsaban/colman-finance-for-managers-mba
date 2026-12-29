# The two decks of lesson 8 against the deck shown in class (commit 9ada6f0): every slide is still there, with the same text.
import re, os, subprocess, html
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(H, '..', 'lectures', 'lecture-8')
old = subprocess.run(['git', '-C', H, 'show', '9ada6f0:lectures/lecture-8/presentation.html'], capture_output=True, text=True, check=True).stdout
def slides(t):
    t = t[:t.index('<script>\n(function')]
    out = {}
    for m in re.finditer(r'<section class="slide[^"]*"[^>]*id="([^"]+)".*?</section>', t, re.S): out[m.group(1)] = m.group(0)
    return out
o = slides(old); a = slides(open(os.path.join(L, 'presentation.html'), encoding='utf8').read()); b = slides(open(os.path.join(L, 'practice.html'), encoding='utf8').read())
miss = [k for k in o if k not in a and k not in b]
diff = [k for k in o if o[k] not in (a.get(k), b.get(k))]
print('old', len(o), 'lesson', len(a), 'practice', len(b), 'missing', miss, 'changed', diff)
assert not miss and set(diff) <= {'s-title', 's-route', 's-end', 's-close'} and list(a)[:20] == list(o)[:20]
