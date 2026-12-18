import sys, os, subprocess, re
sys.path.insert(0, '/home/claude/books')
import build
from PIL import Image, ImageFilter
OUT = '/home/claude/books/out'; SITE = '/home/claude/mth-site/media/cookbooks'
MED = {'desserts': 'over-desserts', 'savory': 'over-comfort', 'light': 'comfort'}
def pages(pdf):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.check_output(['pdfinfo', pdf]).decode()).group(1))
    return [subprocess.check_output(['pdftotext', '-f', str(i), '-l', str(i), pdf, '-']).decode() for i in range(1, n+1)]
def render(pdf, i, w=1000):
    tmp = '/tmp/pg'; subprocess.run(['pdftoppm', '-f', str(i), '-l', str(i), '-scale-to-x', str(w), '-scale-to-y', '-1', '-jpeg', '-jpegopt', 'quality=92', '-singlefile', pdf, tmp], check=True)
    return Image.open(tmp + '.jpg').convert('RGB')
for k in build.ORDER:
    b = build.BOOKS[k]; pdf = f"{OUT}/{build.FILES[k]}.pdf"; d = f"{SITE}/{MED[k]}"; os.makedirs(d, exist_ok=True)
    tx = pages(pdf)
    cov = render(pdf, 1); cov.save(d + '/cover.jpg', quality=90); cov.save(d + '/cover.webp', quality=86)
    ci = next(i for i, t in enumerate(tx, 1) if t.strip().startswith('Contents'))
    render(pdf, ci).save(d + '/page-contents.webp', quality=86)
    picks = [c['recipes'][0]['title'] for c in b['chapters']]
    while len(picks) < 3: picks.append(b['chapters'][0]['recipes'][1]['title'])
    shots = []
    for t in picks[:3]:
        ri = next(i for i, x in enumerate(tx, 1) if t in x.replace('\n', ' ') and 'INGREDIENTS' in x)
        shots += [ri - 1, ri]
    # p1 photo A, p2 recipe A, p3 photo B, p4 recipe B, p5 photo C
    for n, i in enumerate(shots[:5], 1):
        render(pdf, i).save(f"{d}/p{n}.webp", quality=86)
    # og 1200x630: blurred recipe photo bg + cover
    bg = render(pdf, shots[0], 1200); bg = bg.crop((0, (bg.height - 630) // 2, 1200, (bg.height - 630) // 2 + 630)).filter(ImageFilter.GaussianBlur(18))
    c2 = cov.resize((440, 550)); bg.paste(c2, ((1200 - 440) // 2, 40)); bg.save(d + '/og.jpg', quality=88)
    print(k, d, 'contents', ci, 'shots', shots)
