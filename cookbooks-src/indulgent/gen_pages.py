"""Landing pages + cookbooks.js + shelf for the Dec 18 photo cookbooks (Over-the-Top Desserts, Over-the-Top Comfort Food, Weight Loss Comfort Food)."""
import sys, json, html, re
sys.path.insert(0, '/home/claude/books')
import build
E = html.escape
SITE = '/home/claude/mth-site'
KEY = {'desserts': 'book-desserts', 'savory': 'book-savory', 'light': 'book-comfort'}
MED = {'desserts': 'over-desserts', 'savory': 'over-comfort', 'light': 'comfort'}
PRICE = {'desserts': ('$19', '$29'), 'savory': ('$19', '$29'), 'light': ('$12', '$19')}
X = {
 'desserts': dict(ticks=["44 normal, full-butter dessert recipes, with a photo on every one", "Stuffed cookies, fudgy brownies, pancake towers, cinnamon rolls and banana bread", "Easy air fryer, mug and no-bake treats for busy nights", "The little tricks that make them viral: frozen fillings, flaky salt, the heavy cream trick"],
   stat=('Real', 'butter, sugar and chocolate'), favh='A few favorites', favp='Real butter, real sugar, real chocolate. These are the showstoppers:',
   faq="Are these healthy desserts?", faqa="No, and that's the point. These are the real, normal versions for birthdays, holidays and weekends. If you want lighter treats, look at The High-Protein Dessert Book and Gut-Friendly Desserts.",
   about="This book is the fun side of my kitchen: the desserts people stop scrolling for, written so anyone can make them at home."),
 'savory': dict(ticks=["31 savory comfort food recipes, with a photo on every one", "Smash burger wraps, crunch wraps, three-cheese grilled cheese, panini and waffle iron hacks", "Crispy chicken tenders, hot honey chicken sandwiches and loaded fries", "One internet trick in every recipe: mayo on the outside, a fried cheese crust, three cheeses instead of one"],
   stat=('1', 'internet trick in every recipe'), favh='A few favorites', favp='Every one has one small trick that makes it better than the usual version:',
   faq="Is there a lighter version?", faqa="Yes. Weight Loss Comfort Food has lighter, gluten-free versions of these meals, made high-protein with cooking spray instead of butter.",
   about="This book is the fun side of my kitchen: the wraps, melts and crispy food everyone wants the second they see it."),
 'light': dict(ticks=["20 comfort food recipes, all gluten-free, with a photo on every one", "No butter: a light coat of cooking spray gives you the crunch", "Smash burger wraps, crunch wraps, Philly melts, hot honey chicken sandwiches and fries", "Protein, fiber and calories worked out for every recipe, most over 30 g of protein"],
   stat=('30 g+', 'protein in most'), favh='Protein, fiber and calories on every recipe', favp='A few from the book:',
   faq="Is everything gluten-free?", faqa="Yes, as long as you buy gluten-free tortillas, bread and buns, and oats labelled certified gluten-free. Check the labels on sauces and seasonings too.",
   about="This book is the healthy side of that work: the food everyone wants to eat, built so it works for your body instead of against it."),
}

def page(k):
    b = build.BOOKS[k]; key, m, slug = KEY[k], MED[k], b['slug']; x = X[k]; price, was = PRICE[k]
    sub = b['sub']; nrec = b['n']
    ticks = ''.join(f'<li>{E(t)}</li>' for t in x['ticks'])
    shots = ''.join(f'<button data-zoom="/media/cookbooks/{m}/{img}.webp"><img src="/media/cookbooks/{m}/{img}.webp" alt="{E(cap)}" loading="lazy"><small>{E(cap)}</small></button>'
                    for img, cap in [('p1', 'A photo for every recipe'), ('p2', 'A recipe page'), ('page-contents', 'Every recipe, at a glance'), ('p3', 'A photo for every recipe'), ('p4', 'A recipe page'), ('p5', 'A photo for every recipe')])
    chs = ''
    for i, c in enumerate(b['chapters'], 1):
        rs = c['recipes']; lst = ', '.join(r['title'] for r in rs[:4]) + (' and more' if len(rs) > 4 else '')
        chs += f'<article><div class="tx"><div class="n">Chapter {i} · {len(rs)} recipes</div><h3>{E(c["name"])}</h3><p>{E(lst)}.</p></div></article>'
    rows = ''
    for c in b['chapters']:
        for r in c['recipes'][:2 if len(b['chapters']) < 4 else 1 if len(b['chapters']) == 5 else 2][:2]:
            if r.get('n'):
                p, f, kc = [s.strip() for s in r['n'].split('|')]
                line = f'{p} · {f} · {kc.replace("cal", "calories")} per serving'
            else:
                line = r['why']
            rows += f'<div><h3>{E(r["title"])}</h3><p>{E(line)}</p></div>'
    ld = json.dumps({"@context": "https://schema.org", "@type": "Book", "name": b['title'], "alternativeHeadline": sub, "author": {"@type": "Person", "name": "Mark Walker"}, "bookFormat": "https://schema.org/EBook", "image": f"https://marktalkshealth.com/media/cookbooks/{m}/cover.jpg", "offers": {"@type": "Offer", "price": price[1:], "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": f"https://marktalkshealth.com/cookbooks/{slug}"}})
    intro = ' '.join(b['welcome'][:2])
    return f'''<!doctype html>
<html lang="en" class="mx-bare">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(b['title'])} · Mark Talks Health</title>
<meta name="description" content="{E(sub)}. Instant PDF download.">
<meta property="og:title" content="{E(b['title'])}">
<meta property="og:description" content="{E(sub)}.">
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
<script src="/cookbooks/cookbooks.js?v=202612181"></script>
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
    <p class="sub">{E(sub)}.</p>
    <ul class="cb-ticks">{ticks}</ul>
    <div class="cb-buy" data-hero-buy>
      <div class="cb-price"><s>{was}</s><b>{price}</b><small>Instant<br>PDF download</small></div>
      <button class="btn" data-buy="{key}">Get the cookbook</button>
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
  <div><b>{nrec}</b><span>recipes</span></div><div><b>{nrec}</b><span>full-page photos</span></div><div><b>{len(b['chapters'])}</b><span>chapters</span></div><div><b>{x['stat'][0]}</b><span>{x['stat'][1]}</span></div>
</div></div>
<section class="cb-sec" id="inside"><div class="wrap">
  <div class="cb-head"><div class="kick">Look inside</div><h2>A photo for every recipe</h2><p>Tap any page to see it up close.</p></div>
  <div class="cb-inside">{shots}</div>
  <div class="cb-arrows"><button data-slide="prev" aria-label="Previous pages">←</button><button data-slide="next" aria-label="Next pages">→</button></div>
</div></section>
<section class="cb-sec warm"><div class="wrap">
  <div class="cb-head"><div class="kick">What's inside</div><h2>{len(b['chapters'])} chapters</h2><p>{E(intro)}</p></div>
  <div class="cb-ch">{chs}</div>
</div></section>
<section class="cb-sec"><div class="wrap">
  <div class="cb-head"><div class="kick">The recipes</div><h2>{E(x['favh'])}</h2><p>{E(x['favp'])}</p></div>
  <div class="cb-res">{rows}</div>
</div></section>
<section class="cb-sec warm"><div class="wrap">
  <div class="cb-about">
    <img src="/media/site/mark-teal-2.jpg" alt="Mark from Mark Talks Health" loading="lazy">
    <div><div class="kick">From Mark</div><h2>Natural healing meets modern science</h2>
      <p>I spent years going from doctor to specialist before a naturopathic doctor changed the way I saw healing. Since then I've spent my days reading the research on food, fasting and lifestyle.</p>
      <p>{E(x['about'])}</p></div>
  </div>
</div></section>
<section class="cb-sec" id="get"><div class="wrap">
  <div class="cb-offer">
    <img src="/media/cookbooks/{m}/cover.webp" alt="{E(b['title'])} cover" loading="lazy">
    <div><div class="kick">Instant download</div><h2>Start cooking tonight</h2>
      <p>The full cookbook as a PDF, with a photo for every recipe. Read it on your phone, tablet or computer, or print the recipes you love.</p>
      <div class="cb-buy"><div class="cb-price"><s>{was}</s><b>{price}</b></div><button class="btn" data-buy="{key}">Get the cookbook</button></div>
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
<div class="cb-sticky" aria-hidden="true"><img src="/media/cookbooks/{m}/cover.webp" alt=""><div><b>{E(b['title'])}</b><s>{was}</s> {price} · instant PDF</div><button class="btn" data-buy="{key}">Get it</button></div>
<div class="cb-lb" role="dialog" aria-label="Page preview"><img alt="Page preview"></div>
</body>
</html>
'''

for k in build.ORDER:
    open(f"{SITE}/cookbooks/{build.BOOKS[k]['slug']}.html", 'w').write(page(k)); print('page', build.BOOKS[k]['slug'])

js = open(f'{SITE}/cookbooks/cookbooks.js').read()
for k in ['desserts', 'savory']:
    key = KEY[k]; b = build.BOOKS[k]; price, was = PRICE[k]
    if f'"{key}"' in js: continue
    add = f',\n    "{key}":{{ name:"{b["title"]}", page:"/cookbooks/{b["slug"]}", file:"{key}/{build.FILES[k]}.pdf", cover:"/media/cookbooks/{MED[k]}/cover.webp", price:"{price}", was:"{was}" }}'
    anchor = '\n  };\n  window.MTH_BOOKS'
    assert js.count(anchor) == 1
    js = js.replace(anchor, add + anchor)
open(f'{SITE}/cookbooks/cookbooks.js', 'w').write(js); print('js ok')
