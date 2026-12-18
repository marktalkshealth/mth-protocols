import html, os, sys, asyncio
from books import BOOKS, PROTEIN, FIBER, COMFORT
from nut import calc

E = html.escape
FD = 'file:///home/claude/cb/fonts/'
CSS = """
@font-face{font-family:'Serif';src:url('FDDMSerifDisplay.ttf')}
@font-face{font-family:'Sans';src:url('FDDMSans.ttf');font-weight:100 900}
@page{size:8in 10in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Sans';color:#1f1d1a;font-size:10.5pt;line-height:1.55}
.pg{width:8in;height:10in;position:relative;overflow:hidden;page-break-after:always;background:#fff}
.in{padding:.75in .8in}
.eyebrow{font-size:7.5pt;letter-spacing:.28em;text-transform:uppercase;font-weight:600;color:var(--c)}
h1,h2,h3{font-family:'Serif';font-weight:400;line-height:1.05;letter-spacing:-.01em}
.rule{width:.5in;height:2px;background:var(--c);margin:.22in 0}
.foot{position:absolute;bottom:.42in;left:.8in;right:.8in;display:flex;justify-content:space-between;font-size:7pt;letter-spacing:.2em;text-transform:uppercase;color:#9a958d}
/* cover */
.cover{background:#faf7f2;display:flex;flex-direction:column;align-items:center;text-align:center;padding:1in .8in}
.cover h1{font-size:46pt;margin-top:.25in}
.cover .sub{font-size:12pt;color:#55504a;max-width:5.4in;margin:0 auto}
.cover .band{margin-top:auto;width:100%;height:4.3in;border-radius:6px;background:var(--c);display:flex;align-items:center;justify-content:center;color:#fff}
.cover .band span{font-family:'Serif';font-size:22pt;opacity:.9;padding:0 .6in}
.cover .by{font-size:9pt;letter-spacing:.3em;text-transform:uppercase;margin-top:.2in}
/* text pages */
.txt h2{font-size:30pt;margin:.12in 0 .1in}
.txt p{font-size:11pt;margin:0 0 .16in;color:#36322d;max-width:5.9in}
.tip{border-top:1px solid #e6e1d8;padding:.14in 0}
.tip b{display:block;font-size:11pt;margin-bottom:2px}
.tip span{color:#4a4640;font-size:10pt}
.toc .row{display:flex;justify-content:space-between;border-bottom:1px solid #eee8de;padding:5px 0;font-size:10pt}
.toc .ch{font-family:'Serif';font-size:15pt;margin:.18in 0 .04in;color:var(--c)}
.toc .row i{font-style:normal;color:#8d877e;font-size:8.5pt}
/* chapter */
.chap{background:var(--c);color:#fff;display:flex;flex-direction:column;justify-content:center;padding:1in}
.chap .eyebrow{color:#fff;opacity:.75}
.chap h2{font-size:48pt;margin-top:.15in}
.chap ul{list-style:none;margin-top:.35in;font-size:11pt;opacity:.9;line-height:1.9}
/* recipe */
.photo{height:3.55in;background:linear-gradient(135deg,var(--c) 0%,var(--c2) 100%);display:flex;align-items:flex-end;padding:.3in .8in;color:#fff}
.photo img{position:absolute;top:0;left:0;width:100%;height:3.55in;object-fit:cover}
.photo .ph{font-size:7pt;letter-spacing:.25em;text-transform:uppercase;opacity:.7}
.rc{padding:.32in .8in 0}
.rc h3{font-size:25pt;margin:.06in 0 .08in}
.meta{display:flex;gap:.22in;font-size:7.6pt;letter-spacing:.16em;text-transform:uppercase;border-top:1px solid #e6e1d8;border-bottom:1px solid #e6e1d8;padding:6px 0;color:#5a554e}
.meta b{color:var(--c);font-weight:700}
.why{font-size:10.2pt;color:#3c3833;margin:.12in 0 .14in}
.cols{display:grid;grid-template-columns:2.55in 1fr;gap:.32in}
.cols h4{font-size:7.4pt;letter-spacing:.24em;text-transform:uppercase;color:var(--c);margin-bottom:4px}
.ing div{border-bottom:1px solid #eee8de;padding:3px 0;font-size:9.2pt;line-height:1.35}
.st{display:flex;gap:9px;margin-bottom:7px;font-size:9.4pt;line-height:1.45}
.st em{font-family:'Serif';font-style:normal;color:var(--c);font-size:13pt;line-height:1}
.mtip{margin-top:.08in;border-top:1px solid #e6e1d8;padding-top:6px;font-size:9.2pt}
.mtip h4{margin-bottom:2px}
/* back */
.back{background:#faf7f2}
.offer{border:1px solid #e3ddd2;border-radius:6px;padding:.16in .2in;margin-bottom:.14in;background:#fff}
.offer b{font-family:'Serif';font-weight:400;font-size:15pt;display:block}
.cta{margin-top:.2in;background:var(--c);color:#fff;border-radius:6px;padding:.24in;text-align:center}
.cta b{font-family:'Serif';font-weight:400;font-size:20pt;display:block}
"""

def shade(hexc, f):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    return '#%02x%02x%02x' % tuple(min(255, int(c + (255 - c) * f)) for c in (r, g, b))

def recipe_page(b, chname, r, pageno, photo=None):
    p, f, k = calc(r['ings'], r['serves'])
    per = r.get('per')
    serves = f"Serves {r['serves']}" + (f" &middot; {E(per)}" if per else '')
    ings = ''.join(f"<div>{E(t)}</div>" for t, _, _ in r['ings'] if t)
    steps = ''.join(f"<div class=st><em>{i}</em><span>{E(s)}</span></div>" for i, s in enumerate(r['steps'], 1))
    img = f"<img src='{photo}'>" if photo else f"<div class=ph>{E(chname)}</div>"
    return f"""<div class=pg><div class=photo>{img}</div><div class=rc>
<div class=eyebrow>{E(chname)}</div><h3>{E(r['name'])}</h3>
<div class=meta><span>{serves}</span><span>{E(r['time'])}</span><span><b>{p} g</b> protein</span><span><b>{f} g</b> fiber</span><span>{k} cal</span></div>
<p class=why>{E(r['why'])}</p>
<div class=cols><div class=ing><h4>Ingredients</h4>{ings}</div><div><h4>Method</h4>{steps}
<div class=mtip><h4>Mark's tip</h4>{E(r['tip'])}</div></div></div></div>
<div class=foot><span>{E(b['title'])}</span><span>{pageno}</span></div></div>"""

def offers(exclude):
    out = ''
    for o in BOOKS:
        if o is exclude: continue
        out += f"<div class=offer><b>{E(o['title'])}</b><span>{E(o['sub'])}</span></div>"
    return out

TREATS = dict(title='5 Viral Treats, Made Healthy', sub='The burger wrap and the desserts everyone is making right now, rebuilt with real protein and fiber.',
  band="Free recipes from Mark's kitchen", back='These 5 come from my 3 cookbooks. Each one is an instant PDF download.', book=None)

def book_html(b, recipes_only=None, lead=False):
    L = lead if isinstance(lead, dict) else TREATS
    c, c2 = b['color'], shade(b['color'], .35)
    pages = []
    if lead:
        pages.append(f"""<div class='pg cover'><div class=eyebrow>Mark Talks Health &middot; Free Recipe Pack</div>
<h1>{E(L['title'])}</h1><div class=rule></div>
<p class=sub>{E(L['sub'])}</p>
<div class=band><span>{E(L['band'])}</span></div><div class=by>Mark Walker</div></div>""")
    else:
        pages.append(f"""<div class='pg cover'><div class=eyebrow>Mark Talks Health</div>
<h1>{E(b['title'])}</h1><div class=rule></div><p class=sub>{E(b['sub'])}</p>
<div class=band><span>{E(b['title'])}</span></div><div class=by>Mark Walker</div></div>""")
        intro = ''.join(f"<p>{E(x)}</p>" for x in b['intro'])
        pages.append(f"""<div class='pg txt'><div class=in><div class=eyebrow>Welcome</div><h2>Real treats, built better</h2><div class=rule></div>{intro}</div>
<div class=foot><span>{E(b['title'])}</span><span>2</span></div></div>""")
        tips = ''.join(f"<div class=tip><b>{E(a)}</b><span>{E(t)}</span></div>" for a, t in b['tips'])
        pages.append(f"""<div class='pg txt'><div class=in><div class=eyebrow>Before you start</div><h2>4 things that make every recipe work</h2><div class=rule></div>{tips}</div>
<div class=foot><span>{E(b['title'])}</span><span>3</span></div></div>""")
    # contents
    chs = b['chapters'] if not recipes_only else [("The Recipes", recipes_only)]
    pn = 5 if not lead else 3
    toc = ''
    for ch, rs in chs:
        if not lead: pn += 1
        toc += f"<div class=ch>{E(ch)}</div>"
        for r in rs:
            toc += f"<div class=row><span>{E(r['name'])}</span><i>{pn}</i></div>"; pn += 1
    pages.append(f"""<div class='pg toc'><div class=in><div class=eyebrow>Contents</div><h2 style='font-size:30pt;margin-top:.1in'>The Recipes</h2>{toc}</div>
<div class=foot><span>{E(b['title'] if not lead else L['title'])}</span><span>{4 if not lead else 2}</span></div></div>""")
    pn = 5 if not lead else 3
    for ch, rs in chs:
        if not lead:
            lis = ''.join(f"<li>{E(r['name'])}</li>" for r in rs)
            pages.append(f"<div class='pg chap'><div class=eyebrow>Chapter</div><h2>{E(ch)}</h2><ul>{lis}</ul></div>"); pn += 1
        for r in rs:
            bk = r.get('_book', b)
            pages.append(recipe_page(bk if lead else b, ch if not lead else bk['title'], r, pn)); pn += 1
    # back page
    if lead:
        pages.append(f"""<div class='pg back'><div class=in><div class=eyebrow>Want more?</div><h2 style='font-size:30pt;margin:.1in 0'>{'The full cookbooks' if not L['book'] else 'The full cookbook'}</h2><div class=rule></div>
<p style='margin-bottom:.2in'>{E(L['back'])}</p>{offers(None) if not L['book'] else f"<div class=offer><b>{E(L['book']['title'])}</b><span>{E(L['book']['sub'])}</span></div>"}
<div class=cta><b>marktalkshealth.com/cookbooks</b>Use your free recipes tonight, and grab the full book when you're ready.</div></div></div>""")
    else:
        pages.append(f"""<div class='pg back'><div class=in><div class=eyebrow>Keep cooking</div><h2 style='font-size:30pt;margin:.1in 0'>More from Mark's kitchen</h2><div class=rule></div>{offers(b)}
<div class=cta><b>marktalkshealth.com/cookbooks</b>Every cookbook is an instant PDF download.</div>
<p style='font-size:8pt;color:#8d877e;margin-top:.3in'>The nutrition numbers are estimates worked out from standard values for each ingredient. This book is for education and enjoyment, not medical advice. If you have a medical condition or food allergy, check with your doctor first.</p></div></div>""")
    css = CSS.replace('FD', FD).replace('var(--c2)', c2).replace('var(--c)', c)
    return f"<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>{''.join(pages)}</body></html>"

async def render(jobs):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await br.new_page()
        for htmlf, pdf in jobs:
            await pg.goto('file://' + htmlf); await pg.wait_for_timeout(400)
            await pg.pdf(path=pdf, width='8in', height='10in', print_background=True, prefer_css_page_size=True)
        await br.close()

if __name__ == '__main__':
    os.makedirs('out', exist_ok=True); jobs = []
    names = {'book-protein': 'The-High-Protein-Dessert-Book', 'book-fiber': 'Gut-Friendly-Desserts', 'book-comfort': 'Weight-Loss-Comfort-Food'}
    for b in BOOKS:
        h = f'/home/claude/cb/out/{b["key"]}.html'; open(h, 'w').write(book_html(b)); jobs.append((h, f'/home/claude/cb/out/{names[b["key"]]}.pdf'))
    pick = [(COMFORT, 'Folded Smash Burger Tortilla Wrap'), (PROTEIN, 'Cookie Dough Protein Dip'), (FIBER, 'Black Bean Fudge Brownies'), (PROTEIN, 'Molten Chocolate Protein Mug Cake'), (PROTEIN, 'Cinnamon Bun Mug Cake')]
    lr = []
    for bk, nm in pick:
        for ch, rs in bk['chapters']:
            for r in rs:
                if r['name'] == nm: lr.append(dict(r, _book=bk))
    h = '/home/claude/cb/out/lead.html'; open(h, 'w').write(book_html(PROTEIN, recipes_only=lr, lead=True)); jobs.append((h, '/home/claude/cb/out/5-Viral-Treats-Made-Healthy.pdf'))
    # Dec 18 2026: one free pack per dessert cookbook (5 recipes each, none repeated from the treats pack)
    PACKS = [
     ('protein-desserts', PROTEIN, dict(title='5 High-Protein Desserts', sub='Cheesecake, cookies, banana bread and ice cream, every one with at least 15 g of protein per serving.',
       band='Free recipes from The High-Protein Dessert Book', back='These 5 come from The High-Protein Dessert Book. The full book has 17 desserts and is an instant PDF download.', book=PROTEIN),
      ['No-Bake Strawberry Cheesecake Cups', 'Soft-Baked Chocolate Chip Protein Cookies', 'Protein Banana Bread', 'Peanut Butter Cup Protein Bars', 'Chocolate Peanut Butter Protein Ice Cream']),
     ('gut-desserts', FIBER, dict(title='5 Desserts Your Gut Will Love', sub='Gluten-free blondies, cookie dough, candy bars, crumble and chia pudding, every one with at least 5 g of fiber per serving.',
       band='Free recipes from Gut-Friendly Desserts', back='These 5 come from Gut-Friendly Desserts. The full book has 16 gluten-free desserts and is an instant PDF download.', book=FIBER),
      ['Fudgy Chickpea Blondies', 'Chickpea Cookie Dough Bites', 'Stuffed Date Candy Bars', 'Baked Apple Crumble', 'Chocolate Chia Pudding']),
    ]
    for slug, bk, L, nms in PACKS:
        rs = [dict(r, _book=bk) for nm in nms for ch, rr in bk['chapters'] for r in rr if r['name'] == nm]
        assert len(rs) == 5, slug
        h = f'/home/claude/cb/out/{slug}.html'; open(h, 'w').write(book_html(bk, recipes_only=rs, lead=L)); jobs.append((h, f'/home/claude/cb/out/{slug}.pdf'))
    asyncio.run(render(jobs)); print('ok')
