"""Shared helpers for building case-study pages (plain HTML, no framework)."""
import html, re

def esc(s): return html.escape(s, quote=False)

def lerp(c1, c2, t):
    a = [int(c1[i:i+2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i+2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(round(a[i] + (b[i]-a[i])*t) for i in range(3))

def hash01(i, salt=0):
    x = (i * 2654435761 + salt * 40503) & 0xffffffff
    x ^= x >> 15; x = (x * 2246822519) & 0xffffffff; x ^= x >> 13
    return (x % 10000) / 10000.0

CHECK = '<svg viewBox="0 0 16 16" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7"/></svg>'
ARROW = '<svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 14L14 4M6 4h8v8"/></svg>'

def page(*, title, desc, slug, accent_vars, body, dark_top=False, nav=(), email='abduladiltp@outlook.com', next_card=None, css=(), body_class=''):
    nav_html = ''.join(f'<a href="#{i}">{esc(l)}</a>' for i, l in nav)
    nxt = ''
    if next_card:
        nxt = f'''<section class="next" aria-labelledby="next-h">
<div class="wrap"><p class="next__eyebrow" id="next-h">Next case study</p>
<a class="card next__card" href="{next_card['href']}"><img src="{next_card['img']}" alt="" loading="lazy" width="1200" height="675">
<span class="next__row"><strong>{esc(next_card['name'])}</strong><span class="next__arrow">{ARROW}</span></span></a></div></section>'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="https://uxadil.com/works/{slug}">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:type" content="article">
<meta property="og:url" content="https://uxadil.com/works/{slug}">
<meta property="og:image" content="https://uxadil.com{next_card['og'] if next_card and 'og' in next_card else '/assets/img/' + slug + '/hero.jpg'}">
<link rel="icon" href="/framerusercontent.com/images/kb9XhQdwSGZiRR4BvyAeka90.png">
<link rel="preload" href="/assets/fonts/Urbanist-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/case-study.css">
{"".join(f'<link rel="stylesheet" href="{c}">' for c in css)}
<style>:root{{{accent_vars}}}</style>
<script>document.documentElement.classList.add('js')</script>
</head>
<body{' class="'+body_class+'"' if body_class else ''}>
<header class="topbar{' topbar--dark' if dark_top else ''}">
<a class="back" href="/"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 7H2M6 3L2 7l4 4"/></svg>Back to homepage</a>
<nav class="topbar__nav" aria-label="Case study sections">{nav_html}</nav>
<a href="mailto:{email}">{email}</a>
</header>
<main>
{body}
</main>
{nxt}
<footer class="foot"><span>&copy; 2026 Abdul Adil</span><a href="https://www.linkedin.com/in/abduladiltp">LinkedIn</a><a href="mailto:{email}">{email}</a></footer>
<script>
(function(){{var s=[].slice.call(document.querySelectorAll('.sec'));
if(!('IntersectionObserver' in window)){{s.forEach(function(e){{e.classList.add('in')}});return}}
var o=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');o.unobserve(e.target)}}}})}},{{rootMargin:'0px 0px -8% 0px'}});
s.forEach(function(e){{o.observe(e)}});}})();
</script>
</body>
</html>
'''
