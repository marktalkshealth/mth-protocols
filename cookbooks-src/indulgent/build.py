"""Mark's Kitchen indulgent cookbooks. Same premium white look as The Anti-Cancer Diet (Dec 2 engine).
Usage: python3 build.py            -> out/<key>.html + out/<key>.pdf for every book, prompts.json
Photos go in photos/<key>/cover.jpg, ch1.jpg.., r01.jpg.. (any of jpg/png/webp). Missing photos get a soft placeholder."""
import os, re, sys, html, json, base64, glob
B = os.path.dirname(os.path.abspath(__file__))
E = html.escape
ORDER = ['desserts', 'savory', 'light', 'protein', 'fiber']
BRAND = "Mark's Kitchen"; AUTHOR = 'Mark Walker'

def parse(path):
    b = dict(chapters=[]); cur = None; r = None
    for line in open(path, encoding='utf-8').read().split('\n'):
        line = line.rstrip()
        if not line: continue
        if line.startswith('## '):
            name, intro = [x.strip() for x in line[3:].split('|', 1)]
            cur = dict(name=name, intro=intro, photo='', recipes=[]); b['chapters'].append(cur); r = None; continue
        k, v = line.split(':', 1); v = v.strip()
        if cur is None:
            b[k.lower()] = v; continue
        if k == 'CH': cur['photo'] = v
        elif k == 'T': r = dict(title=v); cur['recipes'].append(r)
        elif k == 'M': r['yield'], r['time'] = [x.strip() for x in v.split('|')]
        elif k == 'W': r['why'] = v
        elif k == 'I': r['ings'] = [x.strip() for x in v.split(';') if x.strip()]
        elif k == 'S': r['steps'] = [x.strip() for x in v.split('||')]
        elif k == 'P': r['tip'] = v
        elif k == 'F': r['photo'] = v
        elif k == 'N': r['n'] = v
        else: raise SystemExit('bad line: ' + line)
    b['welcome'] = b['welcome'].split('||')
    b['tips'] = [t.split('|') for t in b['tips'].split('||')]
    n = 0
    for c in b['chapters']:
        for r in c['recipes']:
            n += 1; r['id'] = 'r%02d' % n
            for f in ('yield', 'time', 'why', 'ings', 'steps', 'tip', 'photo'): assert f in r, (r['title'], f)
    b['n'] = n
    return b

BOOKS = {k: parse(os.path.join(B, k + '.txt')) for k in ORDER}

STYLE = "Bright premium editorial cookbook photograph, modern British cookbook style. "
END = " Shot close at a 45-degree angle so the whole dish is visible, with some white marble kitchen countertop showing and a folded linen napkin. Soft natural window daylight from the left, gentle shadows, shallow depth of field, rich and appetizing, true-to-life colors, hyper-realistic food photography. Portrait orientation. No text, no logos, no brand names, no hands, no people."
CEND = " Shot from a slightly raised angle, the food sits in the lower half of the frame with clean empty white marble across the top 40 percent of the picture for a title. Soft natural daylight, crisp, rich and appetizing, true-to-life colors, hyper-realistic food photography. Portrait orientation. No text, no logos, no brand names, no hands, no people."
HEND = " Shot at a 45-degree angle across a white marble table with linen napkins, generous and inviting. Soft natural window daylight from the left, gentle shadows, true-to-life colors, hyper-realistic food photography. Landscape orientation. No text, no logos, no brand names, no hands, no people."

def prompts():
    out = []
    for k in ORDER:
        b = BOOKS[k]
        out.append(dict(id='%s-cover' % k, prompt=STYLE + b['cover'] + '.' + CEND))
        for i, c in enumerate(b['chapters'], 1):
            out.append(dict(id='%s-ch%d' % (k, i), prompt=STYLE + c['photo'] + '.' + HEND))
            for r in c['recipes']:
                out.append(dict(id='%s-%s' % (k, r['id']), title=r['title'], prompt=STYLE + r['photo'] + '.' + END))
    return out

def photo(k, name):
    for ext in ('jpg', 'jpeg', 'png', 'webp'):
        p = os.path.join(B, 'photos', k, name + '.' + ext)
        if os.path.exists(p):
            return 'data:image/%s;base64,%s' % ('jpeg' if ext in ('jpg', 'jpeg') else ext, base64.b64encode(open(p, 'rb').read()).decode())
    return None

def shade(hexc, f):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02x%02x%02x' % tuple(min(255, int(c + (255 - c) * f)) for c in (r, g, b))

EXTRA = """
:root{--terra:@C;--sage:@C;--gold:@C}
.cover{background:#f3f1ec}
.cover .safe{inset:0 !important}
.cover .ft{position:absolute;left:.6in;right:.6in;top:.62in;text-align:center}
.cover .brand{font-size:10pt;letter-spacing:.45em;text-transform:uppercase;color:@C;font-weight:600}
.cover .t{font-family:'Serif';font-size:55pt;line-height:.98;margin-top:16px;color:#1C1C1A}
.cover .r{width:60px;height:3px;background:@C;margin:16px auto 14px}
.cover .s{font-size:12pt;line-height:1.45;color:#333;max-width:5.3in;margin:0 auto}
.cover .au{margin-top:16px;font-size:11pt;letter-spacing:.4em;text-transform:uppercase;font-weight:600;color:#1C1C1A}
.cover .fade{position:absolute;left:0;right:0;top:0;height:50%;background:linear-gradient(180deg,rgba(255,255,255,.96) 0%,rgba(255,255,255,.9) 62%,rgba(255,255,255,0) 100%)}
.cover.noimg{background:linear-gradient(180deg,#fff 0%,#fff 46%,@L 46%,@L 100%)}
.phph{background:@L;color:#fff}
.phph span{color:#fff;opacity:.8}
.chapter .chimg{background:@L}
.tipsl .t1{border-top:1px solid #e6e6e0;padding:13px 0}
.tipsl .t1 b{display:block;font-family:'Serif';font-weight:400;font-size:15pt;color:#1C1C1A;margin-bottom:2px}
.tipsl .t1 span{color:#444;font-size:10.6pt}
.chapter ul{columns:2;margin-top:16px;font-size:9.6pt}
.rec h2{font-size:31pt}
.rec.long h2{font-size:27pt}
.ing li.sub{border:0;padding:10px 0 1px;font-size:7.6pt;letter-spacing:.2em;text-transform:uppercase;color:@C;font-weight:700}
.rec.long .ing ul{font-size:9.7pt}.rec.long .ing li{padding:4.2px 0}
.rec.long .steps ol{font-size:10.3pt}.rec.long .steps li{margin-bottom:10px}
.rec.long .why{margin-bottom:16px;font-size:11pt}.rec.long .chips{margin-bottom:16px}
.more{border:1px solid #e6e6e0;border-left:3px solid @C;padding:12px 16px;margin-bottom:10px;background:#fafaf7}
.more b{font-family:'Serif';font-weight:400;font-size:15pt;display:block;color:#1C1C1A}
.more span{font-size:9.8pt;color:#555}
ul.toc li.ch{border:0;padding-top:14px;font-family:'Serif';font-size:15pt;color:@C}
ul.toc li.rc{font-size:9pt;padding:2.4px 0}
ul.toc li.ch{padding-top:9px !important;font-size:13.5pt !important}
.toc2{columns:2;column-gap:28px}
.toc2 li{break-inside:avoid}
"""

def ing_html(ings):
    out = []
    for x in ings:
        m = re.match(r'^([A-Z][A-Za-z ]{2,22}):\s+(.*)$', x)
        if m:
            out.append('<li class="sub">%s</li>' % E(m.group(1))); x = m.group(2)
        out.append('<li>%s</li>' % E(x))
    return ''.join(out)

def book_html(k):
    b = BOOKS[k]; C = b['color']; L = shade(C, .55); T = b['title']
    pages = []
    def page(inner, cls=''): pages.append((cls, inner))
    def odd():
        if len(pages) % 2 == 1: page('<div class="orn">&#10070;</div>', 'filler')
    def even():
        if len(pages) % 2 == 0: page('<div class="orn">&#10070;</div>', 'filler')
    cv = photo(k, 'cover')
    page(('<img class="full" src="%s"><div class="fade"></div>' % cv if cv else '') + '<div class="ft"><div class="brand">%s</div><div class="t">%s</div><div class="r"></div><div class="s">%s</div><div class="au">%s</div></div>' % (E(BRAND), b['covertitle'].replace('&', '&amp;'), E(b['sub']), AUTHOR), 'cover' + ('' if cv else ' noimg'))
    page('<div class="copy"><p><b>%s</b><br>%s</p><p>Copyright &copy; 2026 Mark Walker. All rights reserved. No part of this book may be reproduced or shared without written permission, except for brief quotations in reviews.</p><p>Published by Mark Talks Health &middot; marktalkshealth.com</p><h3>A few notes</h3><p>These are treats, made for sharing and for special days. Oven, air fryer and microwave times vary, so use the times as a guide and trust what you see. Take care with hot oil, hot sugar and hot pans.</p><p>If you have a food allergy, check every label. Many recipes contain wheat, milk, eggs, peanuts or tree nuts.</p><p>Brand names in this book are trademarks of their owners. They are used only to describe the ingredients you can buy. This book is not affiliated with, sponsored by or endorsed by any of those companies.</p></div>' % (E(T), E(b['sub'])), 'copyright')
    page('@@TOC@@', 'toc')
    odd()
    page('<h1>Welcome</h1><div class="rule"></div>%s<p class="sig">Mark</p>' % ''.join('<p>%s</p>' % E(x) for x in b['welcome']), 'text')
    page('<h1>Before You Start</h1><div class="rule"></div><p class="lead">%d small things that make every recipe in this book work.</p><div class="tipsl">%s</div>' % (len(b['tips']), ''.join('<div class="t1"><b>%s</b><span>%s</span></div>' % (E(a), E(t)) for a, t in b['tips'])), 'text')
    toc = []
    for ci, c in enumerate(b['chapters'], 1):
        odd()
        toc.append(('ch', c['name'], len(pages) + 1))
        cp = photo(k, 'ch%d' % ci)
        lis = ''.join('<li>%s</li>' % E(r['title']) for r in c['recipes'])
        page(('<div class="chimg"><img class="full" src="%s"></div>' % cp if cp else '<div class="chimg"></div>') + '<div class="chap"><div class="chap-k">Chapter %d &middot; %d recipes</div><div class="chap-t">%s</div><div class="chap-rule"></div><p>%s</p><ul>%s</ul></div>' % (ci, len(c['recipes']), E(c['name']), E(c['intro']), lis), 'chapter')
        for r in c['recipes']:
            even()
            ph = photo(k, r['id'])
            page('<img class="full" src="%s">' % ph if ph else '<div class="phph"><div>%s</div><span>photo</span></div>' % E(r['title']), 'photo')
            r['page'] = len(pages) + 1
            toc.append(('rc', r['title'], r['page']))
            nlines = len(r['ings']) + sum(1 for x in r['ings'] if re.match(r'^[A-Z][A-Za-z ]{2,22}:\s', x)) + sum(len(x) // 30 for x in r['ings'])
            long = nlines > 13 or sum(len(s) for s in r['steps']) > 560 or len(r['title']) > 34
            page('''<div class="rec%s"><div class="kick">%s</div><h2>%s</h2>
<div class="chips"><span>%s</span><span>%s</span>%s</div>
<div class="why">%s</div>
<div class="cols"><div class="ing"><h4>Ingredients</h4><ul>%s</ul></div><div class="steps"><h4>Method</h4><ol>%s</ol></div></div>
<div class="tip"><b>Mark's tip</b> %s</div></div>''' % (' long' if long else '', E(c['name']), E(r['title']), E(r['yield']), E(r['time']), ''.join('<span>%s</span>' % E(x.strip()) for x in r.get('n', '').split('|') if x.strip()), E(r['why']), ing_html(r['ings']), ''.join('<li>%s</li>' % E(s) for s in r['steps']), E(r['tip'])), 'recipe')
    odd()
    toc.append(('ch', 'Recipe Index', len(pages) + 1))
    allr = sorted((r for c in b['chapters'] for r in c['recipes']), key=lambda r: r['title'])
    half = (len(allr) + 1) // 2
    il = lambda xs: '<ul class="idx">%s</ul>' % ''.join('<li><span>%s</span><b>%d</b></li>' % (E(r['title']), r['page']) for r in xs)
    page('<h1>Recipe Index</h1><div class="rule"></div><div class="idxcols">%s%s</div>' % (il(allr[:half]), il(allr[half:])), 'text')
    more = ''.join('<div class="more"><b>%s</b><span>%s.</span></div>' % (E(BOOKS[o]['title']), E(BOOKS[o]['sub'])) for o in ORDER if o != k)
    page('<h1>More from Mark\'s Kitchen</h1><div class="rule"></div><p class="lead">If you liked this book, the rest of the collection is made the same way: one photo, one page, one treat.</p>%s<div class="next"><div class="next-k">Get them all</div><p>marktalkshealth.com/cookbooks</p></div>' % more, 'text')
    even()
    items = ''.join('<li class="%s"><span>%s</span>%s</li>' % (kind, E(t), '<b>%d</b>' % p if kind == 'rc' or t == 'Recipe Index' else '') for kind, t, p in toc)
    tochtml = '<h1>Contents</h1><div class="rule"></div><ul class="toc toc2">%s</ul>' % items
    css = open(os.path.join(B, 'base.css')).read().replace('@@FONTS@@', B + '/fonts') + EXTRA.replace('@C', C).replace('@L', L)
    out = []
    for i, (cls, inner) in enumerate(pages):
        n = i + 1; side = 'right' if n % 2 else 'left'
        inner = inner.replace('@@TOC@@', tochtml)
        base = cls.split()[0] if cls else ''
        bare = base in ('cover', 'chapter', 'photo', 'filler', 'copyright')
        folio = '' if bare else '<div class="folio">%d</div>' % n
        run = '' if bare or base == 'toc' else '<div class="runhead">%s</div>' % E(T)
        out.append('<section class="pg %s %s"><div class="safe">%s</div>%s%s</section>' % (side, cls, inner, run, folio))
    return '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (css, ''.join(out)), len(pages)

FILES = {'desserts': 'Over-the-Top-Desserts', 'savory': 'Over-the-Top-Comfort-Food', 'light': 'Weight-Loss-Comfort-Food', 'protein': 'The-High-Protein-Dessert-Book', 'fiber': 'Gut-Friendly-Desserts'}

if __name__ == '__main__':
    os.makedirs(os.path.join(B, 'out'), exist_ok=True)
    json.dump(prompts(), open(os.path.join(B, 'prompts.json'), 'w'), indent=1)
    which = sys.argv[1:] or ORDER
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = br.new_page()
        for k in which:
            h, n = book_html(k); src = os.path.join(B, 'out', k + '.html'); open(src, 'w').write(h)
            pg.goto('file://' + src); pg.wait_for_timeout(600)
            over = pg.evaluate("""()=>[...document.querySelectorAll('section.pg')].map((s,i)=>{const sf=s.querySelector('.safe');return sf&&sf.scrollHeight>sf.clientHeight+2?[i+1,sf.scrollHeight-sf.clientHeight,s.className]:null}).filter(Boolean)""")
            pg.pdf(path=os.path.join(B, 'out', FILES[k] + '.pdf'), width='8.125in', height='10.25in', print_background=True, prefer_css_page_size=True)
            print(k, 'pages', n, 'recipes', BOOKS[k]['n'], 'overflow', over)
        br.close()
