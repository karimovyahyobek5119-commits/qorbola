# Sayt yasaydi: o'yin + ilgari yuborilgan /s/ havolalar uchun sahifalar (GitHub Actions ishga tushiradi)
import itertools, os, shutil
SITE = 'https://karimovyahyobek5119-commits.github.io/qorbola/'
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '_site')
shutil.rmtree(out, ignore_errors=True); os.makedirs(out + '/s')
for f in ('index.html', 'og.jpg'): shutil.copy(os.path.join(here, f), out)
PAGE = f'''<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sizga qorbola keldi!</title>
<meta property="og:title" content="Sizga qorbola keldi! ⛄"><meta property="og:description" content="Kimdan ekan? Bosib ko'ring"><meta property="og:image" content="{SITE}og.jpg"><meta name="twitter:card" content="summary_large_image">
</head><body style="background:#16244c"><script>location.replace('../' + location.hash)</script></body></html>'''
for c in itertools.product(range(5), range(4), range(5), range(4), range(4)):
    open(f"{out}/s/{''.join(map(str, c))}.html", 'w', encoding='utf-8').write(PAGE)
print('tayyor')
