import sys, json, html
sys.path.insert(0, '/home/claude/cb')
from books import BOOKS
from nut import calc
E = html.escape
SITE = '/home/claude/mth-site'
MED = {'book-protein': 'protein', 'book-fiber': 'fiber', 'book-comfort': 'comfort'}
PRICE, WAS = '$12', '$19'
STAT = {'book-protein': ('15 g+', 'protein per serving'), 'book-fiber': ('5 g+', 'fiber per serving'), 'book-comfort': ('30 g+', 'protein in most')}
EXTRA = {
 'book-protein': dict(n=3, ticks=["17 dessert recipes, each with at least 15 g of protein per serving", "Protein, fiber and calories worked out for every recipe", "Small batches, most ready in 10 minutes", "Cheesecake, brownies, cookie dough, mug cakes, ice cream and milkshakes"],
   faq="Do I need protein powder?", faqa="Most recipes use 1 scoop of a vanilla or chocolate protein powder. A whey or whey and casein blend works best. The rest is Greek yogurt, cottage cheese, eggs, oats and fruit."),
 'book-fiber': dict(n=3, ticks=["16 gluten-free desserts with at least 5 g of fiber per serving", "Black bean brownies, chickpea cookie dough, crumbles and chocolate pudding", "Fiber, protein and calories worked out for every recipe", "Made with oats, beans, chia, flax, nuts and fruit"],
   faq="Is everything gluten-free?", faqa="Yes, as long as you use oats labelled certified gluten-free. Regular oats are often processed next to wheat."),
 'book-comfort': dict(n=3, ticks=["14 comfort food recipes, most with 30 to 48 g of protein", "The smash burger wrap, crispy quesadilla, tortilla pizza, grilled cheese and fries", "Protein, fiber and calories worked out for every recipe", "Lean protein, more fiber and less oil, without losing the crunch"],
   faq="Is this a diet plan?", faqa="It's a cookbook of the comfort foods people crave, rebuilt with more protein and fiber so they keep you full. Use them in place of the takeout versions."),
}

def page(b):
    k, m, slug = b['key'], MED[b['key']], b['slug']; x = EXTRA[k]
    nrec = sum(len(rs) for _, rs in b['chapters'])
    ticks = ''.join(f'<li>{E(t)}</li>' for t in x['ticks'])
    shots = []
    names = [r['name'] for _, rs in b['chapters'] for r in rs]
    for i, (img, cap) in enumerate([('p1', None), ('p2', None), ('page-contents', 'Every recipe, at a glance'), ('p3', None), ('p4', None), ('p5', None)]):
        shots.append(f'<button data-zoom="/media/cookbooks/{m}/{img}.webp"><img src="/media/cookbooks/{m}/{img}.webp" alt="{E(cap or "A recipe page")}" loading="lazy"><small>{E(cap or "A recipe page")}</small></button>')
    chs = ''
    for i, (ch, rs) in enumerate(b['chapters'], 1):
        lst = ', '.join(r['name'] for r in rs[:4]) + (' and more' if len(rs) > 4 else '')
        chs += f'<article><div class="tx"><div class="n">Chapter {i} · {len(rs)} recipes</div><h3>{E(ch)}</h3><p>{E(lst)}.</p></div></article>'
    rows = ''
    for _, rs in b['chapters']:
        for r in rs[:2]:
            p, f, kc = calc(r['ings'], r['serves'])
            rows += f'<div><h3>{E(r["name"])}</h3><p>{p} g protein · {f} g fiber · {kc} calories per serving</p></div>'
    ld = json.dumps({"@context": "https://schema.org", "@type": "Book", "name": b['title'], "alternativeHeadline": b['sub'], "author": {"@type": "Person", "name": "Mark Walker"}, "bookFormat": "https://schema.org/EBook", "image": f"https://marktalkshealth.com/media/cookbooks/{m}/cover.jpg", "offers": {"@type": "Offer", "price": PRICE[1:], "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": f"https://marktalkshealth.com/cookbooks/{slug}"}})
    intro = ' '.join(b['intro'][:2])
    return f'''<!doctype html>
<html lang="en" class="mx-bare">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(b['title'])} · Mark Talks Health</title>
<meta name="description" content="{E(b['sub'])}. Instant PDF download.">
<meta property="og:title" content="{E(b['title'])}">
<meta property="og:description" content="{E(b['sub'])}.">
<meta property="og:image" content="https://marktalkshealth.com/media/cookbooks/{m}/og.jpg">
<meta property="og:url" content="https://marktalkshealth.com/cookbooks/{slug}">
<meta property="og:type" content="product">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f3ec">
<link rel="canonical" href="https://marktalkshealth.com/cookbooks/{slug}">
<link rel="icon" href="/assets/app-icon-192.png">
<link rel="apple-touch-icon" href="/assets/app-icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&family=DM+Serif+Display&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/cookbooks/cookbooks.css?v=202612021">
<script src="/assets/vendor/supabase-2.118.0.js"></script>
<script src="/assets/mth.js?v=202612021000"></script>
<script src="/cookbooks/cookbooks.js?v=202612171"></script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="cb-top"><div class="wrap">
  <a class="cb-word" href="/">Mark Talks <b>Health</b></a>
  <nav class="cb-nav"><a class="hide-s" href="/cookbooks/">Cookbooks</a><a class="hide-s" href="#inside">Look inside</a><a class="btn" href="#get">Get the book</a></nav>
</div></header>
<section class="cb-hero"><div class="wrap">
  <div class="copy">
    <div class="kick">Mark's Kitchen Cookbooks</div>
    <h1>{E(b['title'])}</h1>
    <p class="sub">{E(b['sub'])}.</p>
    <ul class="cb-ticks">{ticks}</ul>
    <div class="cb-buy" data-hero-buy>
      <div class="cb-price"><s>{WAS}</s><b>{PRICE}</b><small>Instant<br>PDF download</small></div>
      <button class="btn" data-buy="{k}">Get the cookbook</button>
    </div>
    <div class="cb-fine"><span>30-day money-back guarantee</span><span>Read on phone, tablet or print it</span><span>Secure checkout</span></div>
  </div>
  <div class="cb-book">
    <img class="peek" src="/media/cookbooks/{m}/p1.webp" alt="" aria-hidden="true">
    <div class="cover"><img src="/media/cookbooks/{m}/cover.webp" alt="{E(b['title'])} cover" width="1000" height="1250" fetchpriority="high"></div>
    <div class="cb-badge"><div><b>{nrec}</b>recipes</div></div>
  </div>
</div></section>
<div class="cb-stats"><div class="wrap">
  <div><b>{nrec}</b><span>recipes</span></div><div><b>{len(b['chapters'])}</b><span>chapters</span></div><div><b>3</b><span>numbers on every recipe</span></div><div><b>{STAT[k][0]}</b><span>{STAT[k][1]}</span></div>
</div></div>
<section class="cb-sec" id="inside"><div class="wrap">
  <div class="cb-head"><div class="kick">Look inside</div><h2>Simple pages you can cook straight from</h2><p>Tap any page to see it up close.</p></div>
  <div class="cb-inside">{''.join(shots)}</div>
  <div class="cb-arrows"><button data-slide="prev" aria-label="Previous pages">←</button><button data-slide="next" aria-label="Next pages">→</button></div>
</div></section>
<section class="cb-sec warm"><div class="wrap">
  <div class="cb-head"><div class="kick">What's inside</div><h2>{len(b['chapters'])} chapters</h2><p>{E(intro)}</p></div>
  <div class="cb-ch">{chs}</div>
</div></section>
<section class="cb-sec"><div class="wrap">
  <div class="cb-head"><div class="kick">The numbers</div><h2>Protein, fiber and calories on every recipe</h2><p>A few from the book:</p></div>
  <div class="cb-res">{rows}</div>
</div></section>
<section class="cb-sec warm"><div class="wrap">
  <div class="cb-about">
    <img src="/media/site/mark-teal-2.jpg" alt="Mark from Mark Talks Health" loading="lazy">
    <div><div class="kick">From Mark</div><h2>Natural healing meets modern science</h2>
      <p>I spent years going from doctor to specialist before a naturopathic doctor changed the way I saw healing. Since then I've spent my days reading the research on food, fasting and lifestyle.</p>
      <p>This book is the fun side of that work: the food everyone wants to eat, built so it works for your body instead of against it.</p></div>
  </div>
</div></section>
<section class="cb-sec" id="get"><div class="wrap">
  <div class="cb-offer">
    <img src="/media/cookbooks/{m}/cover.webp" alt="{E(b['title'])} cover" loading="lazy">
    <div><div class="kick">Instant download</div><h2>Start cooking tonight</h2>
      <p>The full cookbook as a PDF. Read it on your phone, tablet or computer, or print the recipes you love.</p>
      <div class="cb-buy"><div class="cb-price"><s>{WAS}</s><b>{PRICE}</b></div><button class="btn" data-buy="{k}">Get the cookbook</button></div>
      <div class="cb-fine"><span>30-day money-back guarantee</span><span>Yours to keep</span></div></div>
  </div>
</div></section>
<section class="cb-sec warm" style="padding-top:70px"><div class="wrap">
  <div class="cb-head"><h2>Questions</h2></div>
  <div class="cb-faq">
    <details><summary>Is this a printed book?</summary><p>It's a PDF you download right after checkout. Read it on any device, or print the whole book or just your favorite recipes.</p></details>
    <details><summary>How do I get it after I pay?</summary><p>The download button appears the moment your payment goes through, and I email you the download link too. It's also saved to your Mark Talks Health account, so you can download it again any time from <a href="/cookbooks/#mine">My cookbooks</a>.</p></details>
    <details><summary>{E(x['faq'])}</summary><p>{E(x['faqa'])}</p></details>
    <details><summary>Is this medical advice?</summary><p>It's an educational cookbook. If you have a medical condition or a food allergy, check with your doctor before making big changes to how you eat.</p></details>
    <details><summary>What if I don't like it?</summary><p>Email me within 30 days of buying, from the email you bought with, and I'll refund you in full.</p></details>
  </div>
</div></section>
<footer class="cb-foot"><div class="wrap">
  <p>For education only, not medical advice. I'm a health educator, not a doctor. Talk to your healthcare provider before changing your diet, exercise or medication.</p>
  <p>&copy; <span id="y">2026</span> Mark Talks Health &middot; <a href="/cookbooks/">Cookbooks</a> &middot; <a href="/privacy.html">Privacy</a> &middot; <a href="/terms.html">Terms</a> &middot; <a href="/refunds.html">Refunds</a></p>
</div></footer>
<div class="cb-sticky" aria-hidden="true"><img src="/media/cookbooks/{m}/cover.webp" alt=""><div><b>{E(b['title'])}</b><s>{WAS}</s> {PRICE} · instant PDF</div><button class="btn" data-buy="{k}">Get it</button></div>
<div class="cb-lb" role="dialog" aria-label="Page preview"><img alt="Page preview"></div>
</body>
</html>
'''

for b in BOOKS:
    open(f"{SITE}/cookbooks/{b['slug']}.html", 'w').write(page(b)); print('page', b['slug'])

# cookbooks.js: add the 3 books
js = open(f'{SITE}/cookbooks/cookbooks.js').read()
FILES = {'book-protein': 'The-High-Protein-Dessert-Book', 'book-fiber': 'Gut-Friendly-Desserts', 'book-comfort': 'Weight-Loss-Comfort-Food'}
if 'book-protein' not in js:
    add = ''.join(f',\n    "{b["key"]}":{{ name:"{b["title"]}", page:"/cookbooks/{b["slug"]}", file:"{b["key"]}/{FILES[b["key"]]}.pdf", cover:"/media/cookbooks/{MED[b["key"]]}/cover.webp", price:"{PRICE}", was:"{WAS}" }}' for b in BOOKS)
    anchor = 'price:"$19", was:"$29" }\n  };'
    assert js.count(anchor) == 1
    js = js.replace(anchor, 'price:"$19", was:"$29" }' + add + '\n  };')
    open(f'{SITE}/cookbooks/cookbooks.js', 'w').write(js); print('js ok')

# shelf: a second row "Mark's Kitchen"
ix = open(f'{SITE}/cookbooks/index.html').read()
if 'book-protein' not in ix and 'high-protein-desserts' not in ix:
    cards = ''.join(f'''
    <div class="sh-card">
      <a class="bk" href="/cookbooks/{b['slug']}"><img src="/media/cookbooks/{MED[b['key']]}/cover.webp" alt="{E(b['title'])} cover"></a>
      <span class="sh-tag">New</span>
      <h3>{E(b['title'])}</h3>
      <p>{E(b['sub'])}.</p>
      <a class="btn" href="/cookbooks/{b['slug']}">See inside · <s>{WAS}</s> {PRICE}</a>
    </div>''' for b in BOOKS)
    sec = f'''<section class="cb-sec warm" id="kitchen">
<div class="wrap">
  <div class="cb-head"><div class="kick">Mark's Kitchen</div><h2>The comfort food and dessert cookbooks</h2><p>The treats everyone's making right now, rebuilt with real protein and fiber.</p></div>
  <div class="sh-grid">{cards}
  </div>
</div>
</section>
<footer class="cb-foot">'''
    assert ix.count('<footer class="cb-foot">') == 1
    ix = ix.replace('<footer class="cb-foot">', sec).replace('cookbooks.js?v=202612071', 'cookbooks.js?v=202612171')
    open(f'{SITE}/cookbooks/index.html', 'w').write(ix); print('shelf ok')
