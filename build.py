#!/usr/bin/env python3
"""Builds the Oskar Cappon portfolio into _site/.

Only needs Python 3 (no packages). Run:  python3 build.py
Then preview:                             python3 -m http.server 8000 --directory _site

Sources (see README.md):
  src/index.html            homepage content
  src/projects/<slug>.html  one file per project: a header block with the facts, then the page body
  src/icons/*.svg           line drawings used in the homepage rows
  src/email.txt             the contact e-mail address (one line), used wherever {{email}} appears
  src/assets/               css, js, favicon and images (made with tools/images.sh)
"""
import html, math, os, re, shutil, struct, sys
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'src')
OUT = os.path.join(ROOT, '_site')

# Full address of the live site, without a trailing slash. Used for the sitemap and social previews.
SITE_URL = os.environ.get('SITE_URL', '').rstrip('/')

SITE_NAME = 'Oskar Cappon'


def read_email():
    path = os.path.join(SRC, 'email.txt')
    if os.path.exists(path):
        value = open(path, encoding='utf-8').read().strip()
        if value:
            return value
    print('Warning: src/email.txt is missing or empty; the site shows [EMAIL] instead.')
    return '[EMAIL]'


EMAIL = read_email()


def asset_version():
    # Changes whenever site.css or site.js changes, so browsers never keep an old copy.
    import hashlib
    h = hashlib.sha1()
    for name in ('site.css', 'site.js'):
        with open(os.path.join(SRC, 'assets', name), 'rb') as f:
            h.update(f.read())
    return h.hexdigest()[:10]


ASSET_VERSION = asset_version()

# The three pillars, in homepage order. The project order here is also the previous/next order.
PILLARS = {
    'artist-projects': {'num': '01', 'name': 'Artist projects',
                        'projects': ['wodiwo', 'nanoca', 'les-amies-de-la-nature', 'nektar-7']},
    'composition': {'num': '02', 'name': 'Composition & sound design',
                    'projects': ['niemandsland', 'angststeen', 'met-ons-komt-alles-goed', 'fonkel', 'zldr', 'ruis', 'ro-man']},
    'socio-artistic': {'num': '03', 'name': 'Socio-artistic',
                       'projects': ['river-studio', 'wodiwo-giorgi-jigania', 'koorunie', 'vibrations']},
}

PLAY = '<svg class="i-play" viewBox="0 0 18 18" aria-hidden="true" focusable="false"><path d="M5 2 L16 9 L5 16 Z"/></svg>'
STAR = ('<svg class="star" viewBox="0 0 140 140" aria-hidden="true" focusable="false"><g stroke="currentColor" stroke-width="18">'
        '<line x1="70" y1="0" x2="70" y2="140"/><line x1="0" y1="70" x2="140" y2="70"/>'
        '<line x1="20" y1="20" x2="120" y2="120"/><line x1="120" y1="20" x2="20" y2="120"/></g></svg>')
PAUSE = '<svg class="i-pause" viewBox="0 0 18 18" aria-hidden="true" focusable="false"><path d="M4 2 H8 V16 H4 Z M10 2 H14 V16 H10 Z"/></svg>'
MARK = ('<svg class="hero-mark" viewBox="0 0 140 140" aria-hidden="true" focusable="false"><g stroke="currentColor" stroke-width="16">'
        '<line x1="70" y1="0" x2="70" y2="140"/><line x1="0" y1="70" x2="140" y2="70"/>'
        '<line x1="20" y1="20" x2="120" y2="120"/><line x1="120" y1="20" x2="20" y2="120"/></g></svg>')

e = lambda s: html.escape(s, quote=True)


# ---------- page shell (shared header and footer) ----------

def layout(*, title, description, body, path, nav, og_image=None):
    url = f'{SITE_URL}/{path}' if SITE_URL else ''
    meta = [
        f'<title>{e(title)}</title>',
        f'<meta name="description" content="{e(description)}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{SITE_NAME}">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(description)}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    if url:
        meta.append(f'<link rel="canonical" href="{e(url)}">')
        meta.append(f'<meta property="og:url" content="{e(url)}">')
    if og_image and SITE_URL:
        meta.append(f'<meta property="og:image" content="{SITE_URL}/assets/img/{og_image}">')
    meta = '\n'.join(meta)
    # On the homepage itself, Home closes every row and scrolls up (site.js).
    home_link = '<a class="nav-home" href="#top" data-home>Home</a>' if path == '' else '<a class="nav-home" href="index.html">Home</a>'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{meta}
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#FFFFFF">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;800&display=swap">
<link rel="stylesheet" href="assets/site.css?v={ASSET_VERSION}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="frame-wrap"><div class="frame">
<header class="site-header">
<div class="brand"><a class="logo" href="index.html">{SITE_NAME}</a>{home_link}</div>
{nav}
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
<span class="label">© {SITE_NAME}</span>
<a class="label" href="mailto:{{{{email}}}}">{{{{email}}}}</a>
</footer>
</div></div>
<script src="assets/site.js?v={ASSET_VERSION}" defer></script>
</body>
</html>
'''


STATUS_ORDER = ('Past', 'Ongoing', 'Upcoming')


def site_nav(prefix=''):
    """The menu on every page. Each pillar has a dropdown with its projects, in homepage order.
    prefix is 'index.html' on every page except the homepage itself."""
    def opens(slug):
        return '' if prefix else f' data-open="{slug}"'

    items = ''
    for slug, p in PILLARS.items():
        projects = [(s, read_project(s)) for s in p['projects']]
        projects.sort(key=lambda x: STATUS_ORDER.index(x[1]['status']))
        rows = ''
        for n, (s, info) in enumerate(projects, 1):
            soon = ' nav-when--soon' if info['status'] == 'Upcoming' else ''
            when = info.get('date') or info['status']
            rows += (f'<a href="{s}.html"><span class="nav-num">{n:02d}/</span><span class="nav-name">{info["title"]}</span>'
                     f'<span class="nav-when{soon}">{when}</span></a>')
        items += (f'<div class="nav-item"><a class="nav-top" href="{prefix}#{slug}"{opens(slug)} aria-expanded="false" aria-controls="menu-{slug}">'
                  f'{e(p["name"])}<svg class="nav-caret" viewBox="0 0 10 6" aria-hidden="true" focusable="false"><path d="M1 1 L5 5 L9 1"/></svg></a>'
                  f'<div class="nav-panel" id="menu-{slug}">{rows}'
                  f'<a class="nav-all" href="{prefix}#{slug}"{opens(slug)}>Open the whole pillar →</a></div></div>')
    return (f'<nav class="site-nav site-nav--main" aria-label="Main">{items}'
            f'<a class="strong" href="{prefix}#contact"{opens("contact")}>Work together</a></nav>')


# ---------- images: <img> becomes <picture> with AVIF, sizes and lazy loading ----------

def jpeg_size(path):
    with open(path, 'rb') as f:
        data = f.read()
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack('>HH', data[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack('>H', data[i + 2:i + 4])[0]
    raise ValueError('no size in ' + path)


def pictures(page):
    """The first image on a page loads at once; the rest load lazily. Add data-eager to force one to load at once."""
    img_dir = os.path.join(SRC, 'assets', 'img')
    first = [True]

    def repl(m):
        tag, name = m.group(0), m.group(1)
        path = os.path.join(img_dir, name + '.jpg')
        if not os.path.exists(path):
            sys.exit(f'Missing image: src/assets/img/{name}.jpg (put the original in images/ and run tools/images.sh)')
        w, h = jpeg_size(path)
        eager = 'data-eager' in tag or first[0]
        first[0] = False
        tag = tag.replace(' data-eager', '')
        sizes = re.search(r' sizes="([^"]*)"', tag)
        sizes = sizes.group(1) if sizes else '100vw'
        tag = re.sub(r' sizes="[^"]*"', '', tag)
        small = os.path.exists(os.path.join(img_dir, name + '-800.jpg'))

        def srcset(ext):
            return f'assets/img/{name}-800.{ext} 800w, assets/img/{name}.{ext} {w}w' if small else f'assets/img/{name}.{ext}'

        extra = f' width="{w}" height="{h}"'
        if small:
            extra += f' srcset="{srcset("jpg")}" sizes="{sizes}"'
        extra += ' fetchpriority="high"' if eager else ' loading="lazy"'
        extra += ' decoding="async"'
        tag = tag[:-1].rstrip('/').rstrip() + extra + '>'
        avif = ''
        if os.path.exists(os.path.join(img_dir, name + '.avif')):
            avif = f'<source type="image/avif" srcset="{srcset("avif")}"' + (f' sizes="{sizes}"' if small else '') + '>'
        return f'<picture>{avif}{tag}</picture>'

    return re.sub(r'<img src="assets/img/([\w-]+)\.jpg"[^>]*>', repl, page)


def first_image(body):
    m = re.search(r'assets/img/([\w-]+)\.jpg', body)
    return m.group(1) + '.jpg' if m else None


# ---------- shortcodes usable inside src files ----------

def wave(seed):
    seed = float(seed)
    bars = ''.join(f'<span style="height:{round(3 + abs(math.sin(k * 0.37 * seed) * 0.6 + math.sin(k * 0.11 + seed) * 0.4) * 17)}px"></span>'
                   for k in range(32))
    return f'<div class="wave" aria-hidden="true">{bars}</div>'


def shortcodes(text):
    text = text.replace('{{play}}', PLAY).replace('{{pause}}', PAUSE).replace('{{mark}}', MARK).replace('{{star}}', STAR).replace('{{email}}', e(EMAIL))
    text = re.sub(r'\{\{wave:([\d.]+)\}\}', lambda m: wave(m.group(1)), text)
    text = re.sub(r'\{\{icon:([\w-]+)\}\}', lambda m: open(os.path.join(SRC, 'icons', m.group(1) + '.svg')).read().strip(), text)
    left = re.findall(r'\{\{[^}]*\}\}', text)
    if left:
        sys.exit(f'Unknown shortcode(s): {left}')
    return text


# ---------- project pages ----------

def read_project(slug):
    raw = open(os.path.join(SRC, 'projects', slug + '.html'), encoding='utf-8').read()
    m = re.match(r'\s*<!--(.*?)-->(.*)', raw, re.S)
    if not m:
        sys.exit(f'{slug}.html: the file must start with a <!-- ... --> header block')
    info, facts = {}, []
    for line in m.group(1).strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith('- '):
            k, v = line[2:].split(':', 1)
            facts.append((k.strip(), v.strip()))
        else:
            k, v = line.split(':', 1)
            info[k.strip()] = v.strip()
    for need in ('title', 'pillar', 'status', 'lead'):
        if need not in info:
            sys.exit(f'{slug}.html: header block needs "{need}:"')
    info['facts'] = facts
    info['body'] = strip_comments(m.group(2)).strip()
    return info


def strip_comments(s):
    return re.sub(r'\s*<!--.*?-->', '', s, flags=re.S)


def plain(s):
    return html.unescape(re.sub('<[^>]+>', '', s))


def project_page(slug, info):
    pillar = PILLARS[info['pillar']]
    order = pillar['projects']
    i = order.index(slug)
    prev_slug = order[i - 1] if i > 0 else None
    next_slug = order[i + 1] if i + 1 < len(order) else None
    pager = '<nav class="pager" aria-label="More projects">'
    if prev_slug:
        pager += f'<a href="{prev_slug}.html" rel="prev">← {read_project(prev_slug)["title"]}</a>'
    if next_slug:
        pager += f'<a href="{next_slug}.html" rel="next">{read_project(next_slug)["title"]} →</a>'
    pager += '</nav>'
    facts = ''.join(f'<div><dt class="label">{k}</dt><dd>{v}</dd></div>' for k, v in info['facts'])
    body = f'''<article>
<header class="p-head">
<div class="p-meta"><a class="label p-back" href="index.html#{info["pillar"]}">← {pillar["num"]}/ {e(pillar["name"])}</a><span class="label tag{' tag--upcoming' if info['status'] == 'Upcoming' else ''}">{info["status"]}</span></div>
<h1 class="p-title">{info["title"]}</h1>
<p class="p-lead">{info["lead"]}</p>
</header>
<dl class="facts lines" style="--n:{len(info["facts"])}">{facts}</dl>
{info["body"]}
</article>
{pager}'''
    page = layout(title=f'{plain(info["title"])} · {SITE_NAME}',
                  description=info.get('description') or plain(info['lead']),
                  body=pictures(body), path=f'{slug}.html', nav=site_nav(prefix='index.html'),
                  og_image=info.get('image') or first_image(info['body']))
    return shortcodes(page)


# ---------- build ----------

def write(name, text):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(text)


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(SRC, 'assets'), os.path.join(OUT, 'assets'))
    pages = []

    home = strip_comments(open(os.path.join(SRC, 'index.html'), encoding='utf-8').read())
    write('index.html', shortcodes(layout(
        title=f'{SITE_NAME} · Musician, composer, sound designer',
        description='Oskar Cappon: musician, composer and sound designer. Artist projects, composition and sound design, and inclusive socio-artistic projects.',
        body=pictures(home), path='', nav=site_nav(), og_image='oskar-cappon.jpg')))
    pages.append('')

    all_slugs = [s for p in PILLARS.values() for s in p['projects']]
    on_disk = {f[:-5] for f in os.listdir(os.path.join(SRC, 'projects')) if f.endswith('.html')}
    for extra in sorted(on_disk - set(all_slugs)):
        print(f'Note: src/projects/{extra}.html is not listed in PILLARS in build.py, so it is not built.')
    for slug in all_slugs:
        info = read_project(slug)
        if info['pillar'] not in PILLARS or slug not in PILLARS[info['pillar']]['projects']:
            sys.exit(f'{slug}.html: pillar "{info["pillar"]}" does not match PILLARS in build.py')
        write(f'{slug}.html', project_page(slug, info))
        pages.append(f'{slug}.html')

    write('404.html', shortcodes(layout(
        title=f'Page not found · {SITE_NAME}', description='This page does not exist.',
        body='<section class="notfound"><span class="label">404</span><h1>This page does not exist.</h1>'
             '<p><a href="index.html">← Back to the homepage</a></p></section>',
        path='404.html', nav=site_nav(prefix='index.html'))))
    write('.nojekyll', '')

    if SITE_URL:
        today = date.today().isoformat()
        urls = ''.join(f'<url><loc>{SITE_URL}/{p}</loc><lastmod>{today}</lastmod></url>' for p in pages)
        write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
        write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n')
    print(f'Built {len(pages)} pages into _site/' + ('' if SITE_URL else ' (no SITE_URL set: sitemap skipped)'))


if __name__ == '__main__':
    main()
