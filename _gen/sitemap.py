# Regenera sitemap.xml con todas las páginas publicadas (index.html) de maresme.si.
import os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
urls = []
for d, dirs, fs in os.walk(ROOT):
    rel = os.path.relpath(d, ROOT)
    if rel.split(os.sep)[0] in ('_gen', '.git', 'img'): dirs[:] = []; continue
    if 'index.html' in fs: urls.append('https://maresme.si/' + ('' if rel == '.' else rel.replace(os.sep, '/') + '/'))
today = datetime.date.today().isoformat()
open(f'{ROOT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in sorted(urls)) + '</urlset>\n')
print('sitemap', len(urls))
