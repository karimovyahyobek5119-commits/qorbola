# Har bir qorbola uchun rasm va rasmli sahifa yasaydi (GitHub Actions ishga tushiradi)
import itertools, os, shutil, sys
from playwright.sync_api import sync_playwright
SITE = 'https://karimovyahyobek5119-commits.github.io/qorbola/'
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '_site')
shutil.rmtree(out, ignore_errors=True); os.makedirs(out + '/s')
src = open(here + '/index.html', encoding='utf-8').read()
open(out + '/index.html', 'w', encoding='utf-8').write(src)
mark = '// ---- Boshlash ----'; assert mark in src
hook = "window.__n=PARTS.map(q=>q.v.length);window.__m=p=>{got=null;S.n=3;S.p=p;man();return $('man').innerHTML};\n"
PAGE = '''<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sizga qorbola keldi!</title>
<meta property="og:site_name" content="Qorbola yasash"><meta property="og:title" content="Sizga qorbola keldi! ⛄"><meta property="og:description" content="Kimdan ekan? Bosib ko'ring">
<meta property="og:type" content="website"><meta property="og:image" content="%ss/%s.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%ss/%s.jpg">
<style>body{background:#3a3379}</style></head><body><script>location.replace('../' + location.hash)</script></body></html>'''
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': 1200, 'height': 630}, reduced_motion='reduce')
    g.route('https://x.test/', lambda r: r.fulfill(body=src.replace(mark, hook + mark), content_type='text/html; charset=utf-8'))
    g.goto('https://x.test/')
    g.evaluate('''() => {
      const back = document.getElementById('back').innerHTML, f = document.getElementById('front');
      const defs = f.querySelector('defs').outerHTML, ground = f.querySelector('path[fill="url(#gr)"]').outerHTML;
      const d = document.createElement('div'); d.style.cssText = 'position:fixed;inset:0;z-index:99;background:#3a3379';
      d.innerHTML = `<svg width="1200" height="630" viewBox="0 0 800 700" preserveAspectRatio="xMidYMax slice" style="position:absolute">${back}</svg>
      <svg width="1200" height="630" style="position:absolute">${defs}<g transform="translate(560 3) scale(1.5)">${ground}<g id="put"></g></g></svg>
      <div style="position:absolute;inset:0;background:linear-gradient(90deg,#2b2352f2 30%,#2b235200 60%)"></div>
      <div style="position:absolute;left:64px;top:84px;color:#fff;font:600 86px/1.05 Fredoka,sans-serif;text-shadow:0 4px 0 #2b235266">Sizga<br>qorbola<br>keldi!</div>
      <div style="position:absolute;left:64px;top:404px;background:#d8263f;color:#fff;font:500 38px/1 Fredoka,sans-serif;padding:24px 34px;border-radius:24px;box-shadow:0 6px 0 #8f1428">Kimdan? Bosib ko'ring</div>`;
      document.body.append(d);
    }''')
    try: g.evaluate("Promise.all([document.fonts.load('600 86px Fredoka'),document.fonts.load('500 38px Fredoka')])")
    except Exception as e: print('font', e)
    combos = list(itertools.product(*[range(n) for n in g.evaluate('window.__n')]))
    if len(sys.argv) > 1: combos = combos[::int(sys.argv[1])]
    for c in combos:
        g.evaluate("p => { const h = window.__m(p); document.getElementById('put').innerHTML = h; document.getElementById('man').innerHTML = '' }", list(c))
        k = ''.join(map(str, c)); g.screenshot(path=f'{out}/s/{k}.jpg', type='jpeg', quality=74)
        open(f'{out}/s/{k}.html', 'w', encoding='utf-8').write(PAGE % (SITE, k, SITE, k))
    print(len(combos), 'ta qorbola tayyor'); b.close()
