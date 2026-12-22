#!/usr/bin/env python3
"""Builds index.html and 404.html in the shared system (Geist, Watershed scale, shared motion)."""
import html

FI = '/framerusercontent.com/images/'
def head(title, desc, canon, extra=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://uxadil.com/assets/img/softwarehunt/hero.jpg">
<link rel="icon" href="{FI}kb9XhQdwSGZiRR4BvyAeka90.png">
<link rel="preload" href="/assets/fonts/Geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/GeistMono.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/case-study.css">
<link rel="stylesheet" href="/assets/css/ws-scale.css">
<link rel="stylesheet" href="/assets/css/texture.css">
<link rel="stylesheet" href="/assets/css/home.css">
<link rel="stylesheet" href="/assets/css/motion.css">
<script>document.documentElement.classList.add('js')</script>
{extra}</head>
'''

SITE = f'''<header class="site"><a class="site__id" href="/"><img src="{FI}kb9XhQdwSGZiRR4BvyAeka90.png" alt="" width="36" height="36"><span><b>Abdul Adil T P</b><span>abduladiltp@outlook.com</span></span></a>
<nav aria-label="Sections"><a href="/#about">About</a><a href="/#work">Work</a><a href="/#contact">Contact</a></nav><span class="clock" id="clock" aria-label="Local time"></span></header>'''

FOOT = '''<footer class="foot"><span>&copy; 2026 Abdul Adil T P</span><a href="https://www.linkedin.com/in/abduladiltp">LinkedIn</a><a href="mailto:abduladiltp@outlook.com">abduladiltp@outlook.com</a></footer>
<script>(function(){var c=document.getElementById('clock');if(!c)return;function t(){c.textContent=new Date().toLocaleTimeString([], {hour:'2-digit',minute:'2-digit',second:'2-digit'})}t();setInterval(t,1000)})()</script>
<script src="/assets/js/motion.js" defer></script>
</body>
</html>
'''

def sec(inner, cls='', id_=''):
    i = f' id="{id_}"' if id_ else ''
    return f'<section class="sec {cls}"{i}><div class="wrap">{inner}</div></section>\n'

work = [('carbonminus', 'CarbonMinus', 'Industrial energy and carbon data, easy to act on', 'WNgYpSGM6nIWhuFAjLRkS4aMJQ.jpg'),
        ('softwarehunt', 'SoftwareHunt', 'A guided way for Indian SMEs to pick software', '0E7LyuBjkHfH11fAhMWjFbWk.jpg'),
        ('medovia', 'Medovia', 'Exam prep for doctors who study between shifts', 'm7JIL8DrL7XIz5yIRJUGrKVrNU.jpg'),
        ('voltnook', 'VoltNook', 'Fair EV charging for shared apartment bays', 'K8PWnZP8oxyBs0iHAIOx679aX0.jpg')]
tools = [('Figma', 'aJQ4AhadL8KWnjA0QlMb3G9ew.png'), ('Canva', 'FZm0cKci6RypUefcJZHvuXQEeQ.png'), ('Photoshop', 'W2HxZ9rFlqHut6hwgtx2GSiUvHQ.png'), ('Illustrator', 'dghGCdZOKcLC7UkbI57gX1PSQg.png'), ('ChatGPT', 'AKHFTKqpwJbaRh5XPF85xs9ybw.png'), ('Claude', 'sYN78b9jPzfGnt4LPuZkpzeKRh0.png'), ('Gemini', 'gauFtJNynG9Y5CRRGOoRXJh0cM.png'), ('Midjourney', 'AzIVCarnkqHv310F6QOSWIwtoj8.png'), ('Grok', 'vp9oJlIGJHTnAFhr6N974aqFnTM.png'), ('Framer', 'FgCokljGVT19mYEkg42gSMJcwA.png'), ('Webflow', 'WCvlgm9uqsFjbcgIbC1JeUdd2DE.png'), ('DaVinci Resolve', 'rccUOXAYWXyZh90ECuXAEBZ8Nq0.png')]
exp = [('2023 – 2026', 'UX Designer', 'Pangolin Marketing'), ('2021 – 2023', 'Product Designer', 'Codler Solutions'), ('2021', 'Creative Auditing', 'Paragon Digital Services')]
CV = 'https://drive.google.com/file/d/1XuRNlvItTwCT47iEWq19IUiQ9JON1WX4/view?usp=sharing'
marq = ''.join('<span>Adil · Product designer</span>' for _ in range(8))

body = '<body class="ws">\n' + SITE + '\n<main>\n'
body += f'''<section class="sec home-hero" id="top"><div class="wrap">
<p class="eyebrow" data-ticker="Product designer, India|Designing for real people since 2021|Research to UI">Product designer, India</p>
<h1 class="home-hero__title">Product<br>Designer</h1>
<p class="home-hero__lead"><b>Curious</b> about problems. <b>Obsessed</b> with possibilities. <b>Driven</b> by design.</p></div>
<div><div class="wrap"><div class="home-hero__foot"><span class="scrollhint">Scroll to explore</span><span>Based in India</span></div></div>
<div class="marquee" aria-hidden="true"><div class="marquee__track">{marq}{marq}</div></div></div></section>
'''
body += sec(f'''<div class="about2"><div><p class="eyebrow">About</p><h2 class="h1" style="margin-top:12px">I’m interested in what technology can do, but even more in what it can do for people.</h2>
<p class="big">Technology is the means. <span>People are the reason.</span></p></div>
<div><p class="lead" style="max-width:none;color:var(--ink)">As a Designer, I enjoy understanding people’s needs, uncovering meaningful problems, and turning ideas into useful experiences.</p>
<p>With AI and emerging technologies opening up new possibilities, I’m curious about how we can use them to build smarter products, simplify complexity, and create lasting impact.</p>
<div class="passwrap" style="margin-top:48px"><article class="pass" aria-label="Portfolio pass for Abdul Adil T P"><div><div class="pass__top"><span>PORTFOLIO PASS</span><span>ALL ACCESS</span></div><p class="pass__t">PRODUCT DESIGNER</p><div class="pass__top" style="margin-top:6px"><span>NO. 2021</span></div></div>
<img src="{FI}MdW5JzZrZbxw6Sl4DaNJ0QDYIi8.jpg" alt="Sketch portrait of Abdul Adil T P" width="178" height="197" loading="lazy">
<dl><div><dt>NAME</dt><dd>Abdul Adil T P</dd></div><div><dt>ROLE</dt><dd>Product Designer</dd></div><div><dt>BASED IN</dt><dd>India</dd></div><div><dt>SINCE</dt><dd>2021</dd></div></dl><small>The holder of this card designs for real people.</small></article><span class="hand">yep, that’s me</span></div></div></div>''', 'sec--white sec--grid', 'about')
body += sec(f'''<div class="head"><p class="eyebrow">Experience</p></div>
<ul class="exp">{''.join(f'<li><time>{t}</time><b>{r}</b><span>{c}</span></li>' for t, r, c in exp)}</ul>
<p style="margin-top:32px"><a class="btn btn--line" href="{CV}">Download CV <i>↓</i></a></p>''', '', 'experience')
body += sec(f'''<div class="head"><p class="eyebrow">Work</p></div>
<div class="work">{''.join(f'<a href="/works/{s}"><figure><img src="{FI}{im}" alt="" width="860" height="484" loading="lazy"></figure><div><h3>{t}<i>↗</i></h3><p>{d}</p></div></a>' for s, t, d, im in work)}</div>''', 'sec--white sec--grid', 'work')
body += sec(f'''<div class="head"><p class="eyebrow">Tools</p></div><ul class="tools">{''.join(f'<li><img src="{FI}{im}" alt="{n}" width="52" height="52" loading="lazy"></li>' for n, im in tools)}</ul>''', '', 'tools')
body += sec(f'''<div class="contact"><p class="eyebrow">Contact</p><h2 class="h1" style="margin-top:12px">Let’s create something meaningful together.</h2><p class="lead">Have a project or opportunity in mind? I’d love to hear from you.</p>
<a class="btn" href="mailto:abduladiltp@outlook.com">Get in touch <i>→</i></a></div>
<dl class="reach"><div><dt>Email</dt><dd><a href="mailto:abduladiltp@outlook.com">abduladiltp@outlook.com</a></dd></div><div><dt>Phone</dt><dd><a href="tel:+916282496552">+91 6282 496 552</a></dd></div><div><dt>LinkedIn</dt><dd><a href="https://www.linkedin.com/in/abduladiltp">linkedin.com/in/abduladiltp</a></dd></div><div><dt>CV</dt><dd><a href="{CV}">Download CV ↓</a></dd></div></dl>''', 'sec--white sec--grid', 'contact')
body += '</main>\n' + FOOT

open('/Users/adil/adil-portfolio-site/index.html', 'w').write(head('Abdul Adil T P · Product designer', 'Portfolio of Abdul Adil T P, a product designer in India. Case studies on CarbonMinus, SoftwareHunt, Medovia and VoltNook.', 'https://uxadil.com/') + body)

nf = '<body class="ws">\n' + SITE + '\n<main><section class="sec"><div class="wrap nf"><p class="eyebrow">404</p><h1 class="hero__title" style="text-align:left;max-width:none;font-size:var(--fs-hero)">This page does not exist</h1><p class="lead">The link may be old or mistyped.</p><a class="btn" href="/">Back to the homepage <i>→</i></a></div></section></main>\n' + FOOT
open('/Users/adil/adil-portfolio-site/404.html', 'w').write(head('Page not found · Abdul Adil T P', 'This page does not exist.', 'https://uxadil.com/404') + nf)
print('ok')
