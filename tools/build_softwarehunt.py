#!/usr/bin/env python3
"""Builds works/softwarehunt.html as hand-written semantic HTML + CSS.
Boxes, cards, pills, meters, ramps and charts are real markup. Raster images are only
used for photos and product screens."""
import sys, re
sys.path.insert(0, '/Users/adil/adil-portfolio-site/tools')
from lib import *

IMG = '/assets/img/softwarehunt/'
A, S = '#56047e', '#c29ed4'

def sec(inner, cls='', id_='', label=None):
    i = f' id="{id_}"' if id_ else ''
    l = f' aria-label="{label}"' if label else ''
    return f'<section class="sec {cls}"{i}{l}>{inner}</section>\n'

def wrap(inner, cls=''): return f'<div class="wrap {cls}">{inner}</div>'

def head(eyebrow, title_html, lead='', center=False):
    c = ' head--center' if center else ''
    ld = f'<p class="lead">{lead}</p>' if lead else ''
    return f'<div class="head{c}"><p class="eyebrow">{eyebrow}</p><h2 class="h1">{title_html}</h2>{ld}</div>'

def decision(t): return f'<p class="decision"><b>Decision:</b> {t}</p>'

# ---------------------------------------------------------------- charts
def bars33():
    n = 33
    return '<div class="bars" role="img" aria-label="One bar per year, 1991 to 2026">' + ''.join(
        f'<i style="background:{lerp("#d9c8e6", A, i/(n-1))}"></i>' for i in range(n)) + '</div>'

def dots200():
    pal = ['#e6d6f0', '#c9a6dc', '#a06bbf', '#7a2d9c', A]
    out = []
    for i in range(200):
        out.append(f'<i style="background:{pal[int(hash01(i, 3) * 5) % 5]}"></i>')
    return '<div class="dotgrid" role="img" aria-label="One dot is 100 businesses">' + ''.join(out) + '</div>'

def radial(n=56):
    import math
    ls = []
    for i in range(n):
        a = i / n * 2 * math.pi
        r0 = 34; r1 = r0 + 12 + hash01(i, 5) * 22
        c = lerp('#d9c8e6', A, hash01(i, 9))
        ls.append(f'<line x1="{60 + r0*math.cos(a):.1f}" y1="{60 + r0*math.sin(a):.1f}" x2="{60 + r1*math.cos(a):.1f}" y2="{60 + r1*math.sin(a):.1f}" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>')
    return f'<svg viewBox="0 0 120 120" class="radial" role="img" aria-label="14 industries, one per arc">{"".join(ls)}</svg>'

def meter(n, tone=1.0):
    """n filled cells out of 6, colours step from light to dark"""
    cells = []
    for i in range(6):
        if i < n:
            c = lerp('#b58acb', A, i / 5 * tone) if n < 6 or tone < 1 else lerp('#a06bbf', A, i / 5)
            cells.append(f'<i class="f" style="--c:{c}"></i>')
        else: cells.append('<i></i>')
    return f'<span class="meter" aria-label="{n} of 6">{"".join(cells)}</span>'

def funnel_scatter():
    cards = []
    for i in range(46):
        x = 12 + hash01(i, 1) * 250; y = 30 + hash01(i, 2) * 300
        # denser toward the funnel mouth
        r = (hash01(i, 3) - .5) * 28
        cards.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})"><rect width="26" height="30" rx="5" fill="rgba(255,255,255,.07)" stroke="rgba(255,255,255,.2)"/><rect x="5" y="6" width="7" height="7" rx="2" fill="rgba(255,255,255,.3)"/><rect x="5" y="18" width="16" height="2.5" rx="1.2" fill="rgba(255,255,255,.28)"/><rect x="5" y="23" width="11" height="2.5" rx="1.2" fill="rgba(255,255,255,.2)"/></g>')
    return f'''<svg viewBox="0 0 420 360" aria-hidden="true">
<defs><linearGradient id="fn" x1="0" x2="1"><stop offset="0" stop-color="#b57ad6" stop-opacity="0"/><stop offset="1" stop-color="#b57ad6" stop-opacity=".75"/></linearGradient></defs>
<path d="M230 60 C 310 90 330 150 400 170 L400 190 C 330 210 310 270 230 300 Z" fill="url(#fn)"/>
{''.join(cards)}</svg>'''

# ---------------------------------------------------------------- sections
out = []

# 1 HERO
out.append(sec(wrap(f'''
<p class="eyebrow" data-ticker="Client project, live|Designed during my time at Pangolin|Research to dev hand-off">Client project, live</p>
<h1 class="hero__title">Building <span class="hl">SoftwareHunt</span>: a guided way for Indian SMEs to pick software</h1>
<dl class="meta"><div><dt>ROLE</dt><dd>UI/UX designer</dd></div><div><dt>SCOPE</dt><dd>Research to Dev Hand-off</dd></div><div><dt>PLATFORMS</dt><dd>Desktop web</dd></div><div><dt>TYPE</dt><dd class="hl">Client project, live</dd></div></dl>
<p class="credit">Designed during my time at <b>Pangolin</b> · live at softwarehunt.com</p>
<figure class="photo"><img src="{IMG}hero.jpg" alt="A laptop on a lap showing the SoftwareHunt home page" width="1800" height="740" fetchpriority="high"></figure>'''), 'hero', 'overview', 'Overview'))

# 2 CLIENT
out.append(sec(wrap(f'''
{head('THE CLIENT', '33 years of advice, <span class="hl">stuck</span> in one-to-one calls.')}
<div class="cols cols--3">
<article class="card stat"><p class="mono">Years of advice</p><p class="stat__num">33+</p><div class="stat__viz">{bars33()}<div class="stat__ends"><span>1991</span><span>2026</span></div></div><p class="stat__cap">One cell per year since Software@Work began.</p></article>
<article class="card stat"><p class="mono">Businesses served</p><p class="stat__num">20,000+</p><div class="stat__viz">{dots200()}</div><p class="stat__cap">One dot = 100 businesses.</p></article>
<article class="card stat"><p class="mono">Industries covered</p><p class="stat__num">14</p><div class="stat__viz">{radial()}</div><p class="stat__cap">Retail to logistics, one per arc.</p></article>
</div>
<h3 class="h3" style="margin-top:clamp(2.5rem,6vw,5rem)">How owners say it, <span style="color:var(--muted)">and how a marketplace files it.</span></h3>
<div class="join">
<ul class="join__in"><li class="pill">“Late billing causing overdue payments”</li><li class="pill">“Loss in input tax credit”</li><li class="pill">“Manual payment process”</li></ul>
<svg viewBox="0 0 200 160" preserveAspectRatio="none" aria-hidden="true" fill="none" stroke="{S}" stroke-width="1.5" vector-effect="non-scaling-stroke"><path d="M0 22 C 100 22 100 80 200 80" vector-effect="non-scaling-stroke"/><path d="M0 80 L200 80" vector-effect="non-scaling-stroke"/><path d="M0 138 C 100 138 100 80 200 80" vector-effect="non-scaling-stroke"/></svg>
<div class="join__out"><span class="pill pill--accent"><span style="opacity:.65">Filed under</span> Accounting &amp; financial automation</span><small>Three different problems. One category name.</small></div>
</div>
<p class="note" style="margin-top:clamp(1.5rem,4vw,3rem)">Sources: softwarehunt.com and its vendor listings, November 2026. Pain points are copied from the live product.</p>'''), 'sec--grid', 'client'))

# 3 ABOUT
out.append(sec(wrap(f'''
<h2 class="h1" style="text-align:center;max-width:22ch;margin-inline:auto;margin-bottom:clamp(1.5rem,4vw,3rem)">SoftwareHunt matches owners with software, <span class="hl">starting from what is going wrong in their business.</span></h2>
<div class="card strip">
<div><p class="stat__num">17</p><p class="stat__cap">platforms in the competitive audit</p><div class="strip__viz">{''.join(f'<i style="width:7px;height:20px;border-radius:2px;background:{lerp("#c9b0da", A, i/16)}"></i>' for i in range(17))}</div></div>
<div><p class="stat__num">4</p><p class="stat__cap">personas from buyer interviews</p><div class="strip__viz"><span class="initials">FB</span><span class="initials">OO</span><span class="initials">SA</span><span class="initials initials--on">AO</span></div></div>
<div><p class="stat__num">4</p><p class="stat__cap">steps from problem to shortlist</p><div class="strip__viz"><svg width="120" height="16" viewBox="0 0 120 16" aria-hidden="true"><path d="M6 8H114" stroke="{S}" stroke-width="2"/>{''.join(f'<circle cx="{6 + i*36}" cy="8" r="{4 + i*.6:.1f}" fill="{lerp("#c9b0da", A, i/3)}"/>' for i in range(4))}</svg></div></div>
</div>
<figure class="photo" style="margin-top:var(--gap)"><img src="{IMG}about.jpg" alt="A laptop on a wooden table showing the comparison page" width="1800" height="1120" loading="lazy"></figure>'''), 'sec--tint', 'about'))

# 4 OBJECTIVE (dark)
out.append(sec(wrap(f'''
<div class="split">
<div><p class="eyebrow">OBJECTIVE</p><h2 class="h1" style="margin-top:.75rem">Turn the advisors’ know-how into a flow <span class="hl">an owner can finish alone.</span></h2>
<p class="eyebrow" style="margin-top:clamp(2rem,5vw,3.5rem)">WHAT I WOULD MEASURE</p>
<ul class="measure"><li><div><b>Flow completion</b><span>Share of visitors who finish all 4 steps</span></div><i></i><span class="pill pill--glass">Not public</span></li>
<li><div><b>Demo requests</b><span>Requests per shortlist shown</span></div><i></i><span class="pill pill--glass">Not public</span></li></ul>
<p class="note" style="margin-top:1.5rem">The product is live. Its numbers are not public, so none are claimed here.</p></div>
<figure class="photo"><img src="{IMG}monitor.jpg" alt="The SoftwareHunt home page on a desk monitor" width="1200" height="1000" loading="lazy"></figure>
</div>'''), 'sec--dark', 'objective'))

# 5 AUDIT
need = ['Starts from<br>your problem', 'A ranking<br>you can trust', 'Explains why<br>it matches', 'Works without<br>a call', 'Made for<br>non-experts']
rows = [('Global review sites', [0, 0, 0, 0, 0], '1.5'), ('Indian listing sites', [0, 0, 0, 6, 3], '1.5'), ('Human consultants', [6, 6, 6, 0, 6], '4'), ('SoftwareHunt', [6, 6, 6, 6, 6], '5')]
rows[0] = ('Global review sites', [0, 3, 0, 6, 0], '1.5')
rows[1] = ('Indian listing sites', [0, 0, 0, 6, 3], '1.5')
trs = ''
for name, vals, sc in rows:
    us = ' class="us"' if name == 'SoftwareHunt' else ''
    tds = ''.join(f'<td data-need="{re.sub("<br>", " ", n)}">{meter(v, 1.0)}</td>' for n, v in zip(need, vals))
    trs += f'<tr{us}><td>{name}</td>{tds}<td>{sc} <small>/ 5</small></td></tr>'
out.append(sec(wrap(f'''
{head('COMPETITIVE AUDIT', '17 platforms audited. <span class="hl">Most sold the top spot.</span>', 'Static catalogues, paid listings, and filters that assume you already know the category.')}
<div class="audit"><table><thead><tr><th scope="col">Platform group</th>{''.join(f'<th scope="col">{n}</th>' for n in need)}<th scope="col">Score</th></tr></thead><tbody>{trs}</tbody></table></div>
<p class="note" style="margin-top:1.5rem">Each need is a 6-cell meter: full means the group does it, half means partly. Audit of 17 platforms done with my UX teammate at Pangolin, shown as groups, not brand names.</p>'''), 'sec--grid', 'audit'))

# 6 FUNNEL (dark)
out.append(sec(wrap(f'''
<h2 class="h1" style="text-align:center;max-width:20ch;margin-inline:auto">If owners can describe the problem, <span class="hl">the product can name the software.</span></h2>
<div class="funnel fn">
<div class="fn__in">{funnel_scatter()}<p class="mono">Hundreds of tools,<br>sorted by who paid</p></div>
<div class="fn__mid"><span class="fn__bar" aria-hidden="true"></span><p class="mono">4 questions</p></div>
<div class="fn__out"><div class="fn__beam" aria-hidden="true"></div>
<div class="card card--glass fn__card"><p class="mono">A ranked shortlist</p>
<ul>{''.join(f'<li><span>Software {l}</span><i style="--w:{w}%"></i><b>{w}%</b></li>' for l, w in zip('ABCD', (95, 93, 83, 73)))}</ul></div></div>
</div>
<p class="note" style="text-align:center;margin-inline:auto;margin-top:2rem">Sample data from the design file. Scores show how the match is explained, not real rankings.</p>'''), 'sec--dark', 'hypothesis'))

# 7 FLOW
steps = [('01', 'Symptom intake', 'Industry, needs and pain points, in plain words', 'flow1'), ('02', 'Needs profiling', 'Four short questions narrow the need', 'flow2'), ('03', 'Curated shortlist', 'A ranked list with a match score', 'flow3'), ('04', 'Vendor demo', 'A demo with the vendor, only once you agree', 'flow4')]
out.append(sec(wrap(f'''
{head('THE FLOW', 'Four steps from a vague problem <span class="hl">to a vendor demo.</span>')}
<div class="track"><ol>{''.join(f'<li><article class="card step"><p class="step__n">{n}</p><h3>{t}</h3><p>{d}</p><img src="{IMG}{im}.jpg" alt="" loading="lazy" width="700" height="460"></article></li>' for n, t, d, im in steps)}</ol></div>'''), 'sec--tint sec--grid', 'flow'))

# 8 STRATEGY
chk = f'<span class="opt__check" aria-label="Chosen">{CHECK}</span>'
out.append(sec(wrap(f'''
{head('PRODUCT STRATEGY', 'Questions sit on the results page, <span class="hl">not before it.</span>')}
<div class="cols cols--2">
<article class="card opt"><p class="opt__tag">A · Quiz first, results after</p>
<div class="wire wire--quiz"><div><span class="bar bar--m"></span><div class="dots"><i class="on"></i><i></i><i></i><i></i></div><span class="bar"></span><span class="bar"></span><span class="bar"></span><span class="bar bar--btn"></span></div></div>
<p>Every answer comes before a single result. It feels like a form.</p></article>
<article class="card opt is-chosen">{chk}<p class="opt__tag">B · Questions on the results page</p>
<div class="wire wire--results"><div class="span"><span class="bar bar--m"></span><div class="dots"><i class="on"></i><i></i><i></i><i></i></div><span class="bar bar--btn"></span></div>{''.join('<div class="tile"><i></i><i class="g"></i><i></i><i></i></div>' for _ in range(4))}</div>
<p>Every answer narrows a list you can already see.</p></article>
</div>
<div style="margin-top:clamp(1.5rem,4vw,3rem)">{decision('Put the 4 steps on the results page, so every answer visibly narrows the list.')}</div>'''), '', 'strategy'))

# 9 CHALLENGES
ch = [('01', 'Owners describe problems, not software categories', 'Wrote every option as a real situation, like late billing, never “Do you need an ERP?”'), ('02', 'A wrong pick feels expensive and hard to undo', 'Added an “I’m not sure” answer, so nobody guesses just to move on'), ('03', 'Paid listings made every ranking feel bought', 'Showed a match score and a SoftwareHunt rating, never a sponsored order')]
out.append(sec(wrap(f'''
{head('CHALLENGES', 'Three things buyers <span class="hl">told us in interviews.</span>')}
<ol class="chal">{''.join(f'<li><div class="chal__q"><span class="chal__n">{n}</span><p>{q}</p><span class="pill pill--tag">From buyer interviews</span></div><div class="chal__a"><span class="dot">{i+1}</span><span class="mono">SO I</span><p>{a}</p></div></li>' for i, (n, q, a) in enumerate(ch))}</ol>'''), 'sec--tint', 'challenges'))

# 10 PERSONAS
pers = [('n', 'FB', 'First-time buyer', 'Cautious, new to software categories', ''), ('w', 'AO', 'Ambitious owner', 'Growth-driven and tech-forward', ' initials--on'), ('e', 'OO', 'Over-extended operator', 'Multitasking and decision-fatigued', ''), ('s', 'SA', 'Sceptical accountant', 'Risk-averse, focused on compliance', '')]
out.append(sec(wrap(f'''
{head('PERSONAS', 'The four buyers we <span class="hl">designed for.</span>')}
<div class="orbit">
<svg class="orbit__rings" viewBox="0 0 1000 640" aria-hidden="true" fill="none"><circle cx="500" cy="320" r="270" stroke="{S}" stroke-opacity=".5"/><circle cx="500" cy="320" r="190" stroke="{S}" stroke-opacity=".6" stroke-dasharray="3 5"/></svg>
<div class="orbit__core">SME owner in a Tier II or III city</div>
{''.join(f'<article class="card persona persona--{p}"><span class="initials{on}">{ini}</span><div><b>{t}</b><span>{d}</span></div></article>' for p, ini, t, d, on in pers)}
</div>
<p class="note" style="margin-top:2rem">From buyer interviews done with my UX teammate at Pangolin.</p>'''), '', 'personas'))

# 11 INDEX
out.append(sec(wrap(f'''
<h2 class="h1" style="text-align:center;margin-bottom:clamp(1.5rem,4vw,3rem)">In this case study <span class="hl">we’ll see:</span></h2>
<nav class="toc" aria-label="Chapters"><a href="#ch1"><span>01</span>Find my fit</a><a href="#ch2"><span>02</span>Compare side by side</a><span class="toc__item"><a class="on" href="#ch3"><span>03</span>The admin panel</a><span class="toc__cap">The side buyers never see</span></span><a href="#ch4"><span>04</span>The design system</a></nav>
<figure class="photo" style="margin-top:clamp(2rem,5vw,4rem)"><img src="{IMG}tablet.jpg" alt="A tablet on a stand showing a SoftwareHunt product page" width="1800" height="1170" loading="lazy"></figure>'''), 'sec--tint sec--grid', 'index'))

# 12 CHAPTER 1
def chapter(n, line1, line2, path, tone='', id_='', muted=True):
    base, rest = path
    return sec(wrap(f'''<p class="chapter__n" aria-hidden="true">{n}</p><span class="eyebrow">CHAPTER {int(n)}</span>
<h2 class="chapter__title">{line1} <span class="hl">{line2}</span></h2>
<p class="addr">softwarehunt.com<em>{rest}</em></p>'''), f'chapter {tone}', id_)
out.append(chapter('01', 'Start with the problem,', 'not the category.', ('softwarehunt.com', ''), 'sec--grid', 'ch1'))

# annotated screens
def annot(img, w, h, items, pcts, alt, cls=''):
    lis = ''.join(f'<li style="top:{p*100:.1f}%"><span class="dot">{i+1}</span>{t}</li>' for i, (t, p) in enumerate(zip(items, pcts)))
    return f'<div class="annot {cls}"><figure><img src="{IMG}{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></figure><ol>{lis}</ol></div>'

out.append(sec(wrap(f'''<div class="annot__head"><p class="eyebrow">FIND MY FIT</p></div>
{annot('find.png', 1800, 1622, ['Or skip to a ready-made list', 'Four dots, so it never feels long', 'One question per step', 'Back is always one click away', 'The list narrows as you answer'], [.145, .312, .411, .512, .615], 'The CRM category page with the four-step question card above a live results list')}'''), 'sec--grid', 'find'))

# decision splits
def dsplit(eyebrow, title, lead, dec, img, w, h, alt, id_=''):
    return sec(f'''<div class="dsplit"><div class="dsplit__copy"><p class="eyebrow">{eyebrow}</p><h2 class="h1">{title}</h2><p class="lead">{lead}</p>{decision(dec)}</div>
<div class="dsplit__panel"><img src="{IMG}{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></div></div>''', 'sec--flush', id_)

out.append(dsplit('QUESTION WRITING', 'Nobody searches for ERP. They search for <span class="hl">late payments.</span>', 'Interviews showed owners start with symptoms, so the questions do too.', 'Phrase every option as a business situation, so owners answer without knowing software names.', 'split-home.png', 1200, 975, 'The SoftwareHunt home page search bar with business needs and pain points'))

# explorations (dark)
out.append(sec(wrap(f'''
{head('EXPLORATIONS', 'Three ways to ask, <span class="hl">one that stayed short.</span>')}
<div class="cols cols--3">
<article class="card card--glass opt"><p class="opt__tag">Option 01 · One long form</p><div class="wire">{''.join('<span class="bar"></span>' for _ in range(7))}<span class="bar bar--btn"></span></div><p>Everything at once. Quick to build, tiring to face.</p></article>
<article class="card card--glass opt"><p class="opt__tag">Option 02 · A chat</p><div class="wire wire--chat"><span class="bar"></span><span class="bar me"></span><span class="bar"></span><span class="bar me"></span><span class="bar"></span></div><p>One question at a time. Friendly, but slow to look back on.</p></article>
<article class="card card--glass card--on opt is-chosen">{chk}<p class="opt__tag">Option 03 · A 4-step wizard</p><div class="wire"><div class="dots"><i class="on"></i><i></i><i></i><i></i></div><span class="bar bar--m"></span><span class="bar bar--l"></span><span class="bar bar--l"></span><span class="bar bar--btn"></span></div><p>Five inputs at most per step. Short and easy to change.</p></article>
</div>
<div style="margin-top:clamp(1.5rem,4vw,3rem)">{decision('Four steps of five inputs at most, so each screen is answerable at a glance.')}</div>'''), 'sec--dark', 'explorations'))

# chapter 2 (dark)
out.append(chapter('02', 'Make the ranking', 'explain itself.', ('softwarehunt.com', '/category/manufacturing-and-industrial'), 'sec--dark', 'ch2'))

out.append(sec(wrap(f'''<div class="annot__head"><p class="eyebrow">COMPARE</p></div>
{annot('compare.png', 1800, 1622, ['Best fit or lowest price', 'A list to skim, a table to check', 'Filter by what you actually need', 'Share it with your partner', 'Match %, not who paid most', 'One rating, same rows for all'], [.103, .2, .30, .404, .505, .606], 'The comparison table with four software products side by side')}'''), 'sec--grid', 'compare'))

out.append(dsplit('HEAD TO HEAD', 'Two tools, one screen, <span class="hl">the same rows.</span>', 'Ticks and crosses line up, so the gap shows before you read a word.', 'Compare two products row by row with ticks and crosses, so differences show without reading.', 'split-compare.png', 1200, 1100, 'A feature comparison with ticks and crosses and a pricing row'))

out.append(sec(wrap(f'''
{head('TWO PERSONAS', 'The same results, <span class="hl">read two different ways.</span>')}
<div class="duo"><figure><figcaption>First-time buyer · <b>List view</b></figcaption><img src="{IMG}persona-list.jpg" alt="Results as a list" width="1200" height="890" loading="lazy"></figure>
<figure><figcaption>Sceptical accountant · <b>Table view</b></figcaption><img src="{IMG}persona-table.jpg" alt="Results as a table" width="1200" height="890" loading="lazy"></figure></div>
<div style="margin-top:clamp(1.5rem,4vw,3rem)">{decision('Keep both views, because our personas scan and verify in very different ways.')}</div>'''), 'sec--dark', 'personas-two'))

# chapter 3 (accent)
out.append(chapter('03', 'The side buyers', 'never see.', ('softwarehunt.com', '/admin'), 'sec--accent', 'ch3'))

out.append(sec(wrap(f'''<div class="annot__head"><p class="eyebrow">ADMIN PANEL</p></div>
{annot('admin.png', 1800, 1312, ['Listings, visits and leads at a glance', 'Vendors and partner requests in one place', 'Trending industries from real searches', 'Blogs without a developer'], [.164, .297, .43, .565], 'The blurred admin dashboard with a sidebar, stat cards and trending industries', 'annot--blur')}
<p class="note" style="margin-top:2rem">Dummy numbers, blurred on purpose. The real admin panel is under NDA.</p>'''), 'sec--tint sec--grid', 'admin'))

# chapter 4
out.append(chapter('04', 'One kit for both sides', 'of the product.', ('figma.com', '/softwarehunt-design-system'), 'sec--grid', 'ch4'))

# design-system bento
ramp1 = [lerp('#f5ecfb', A, i / 9) for i in range(10)]
ramp2 = [lerp('#fbe6f1', '#8a0a4f', i / 9) for i in range(10)]
out.append(sec(wrap(f'''
{head('DESIGN SYSTEM', 'Everything the screens <span class="hl">are made of.</span>')}
<div class="bento">
<article class="card"><p class="mono">Colour</p><div class="swatches"><div><div class="sw" style="background:#56047e"></div><p class="swname">Indigo</p><p class="swhex">#56047E</p></div><div><div class="sw" style="background:#c1096c"></div><p class="swname">Magenta dye</p><p class="swhex">#C1096C</p></div><div><div class="sw" style="background:#2c2c2c"></div><p class="swname">Jet black</p><p class="swhex">#2C2C2C</p></div></div>
<div class="ramp">{''.join(f'<i style="background:{c}"></i>' for c in ramp1)}</div><div class="ramp">{''.join(f'<i style="background:{c}"></i>' for c in ramp2)}</div></article>
<article class="card"><p class="mono">Type · Open Sans · base 20 · scale 1.333</p><div class="typeb"><span class="aa" aria-hidden="true">Aa</span><dl><div><dt>Display</dt><dd>84</dd></div><div><dt>Heading 1</dt><dd>63</dd></div><div><dt>Heading 2</dt><dd>47</dd></div><div><dt>Heading 3</dt><dd>36</dd></div><div><dt>Title</dt><dd>27</dd></div><div><dt>Body</dt><dd>20</dd></div></dl></div></article>
<article class="card b-wide"><p class="mono">Navigation</p><div class="navdemo"><span class="logo">SOFTWARE<b>HUNT</b></span><span>Industries ⌄</span><span>About Us</span><span>For Partners</span><span class="pill pill--accent">Contact Us</span></div></article>
<article class="card"><p class="mono">Product cards · match badge</p><img src="{IMG}bento-cards.png" alt="Product cards with a match badge and a price" width="1000" height="450" loading="lazy"></article>
<article class="card"><p class="mono">Comparison rows</p><img src="{IMG}bento-rows.png" alt="Comparison table rows" width="1000" height="450" loading="lazy"></article>
</div>
<p class="note" style="margin-top:1.5rem">Built on shadcn/ui · Open Sans · 2 brand ramps of 10 steps</p>'''), 'sec--lilac sec--grid', 'system'))

out.append(dsplit('FOUNDATIONS', 'Built on shadcn/ui, <span class="hl">styled to feel like SoftwareHunt.</span>', 'Familiar parts for the developers, in SoftwareHunt colours and type.', 'Start from shadcn/ui components, so the developers built with parts they already knew.', 'split-nav.png', 1200, 1100, 'The shadcn/ui navigation menu component in the Figma kit'))

# colour ramps dark
def ramp_col(colors, widths, label, hexv, line, dot=True):
    lis = ''.join(f'<li style="--c:{c};--w:{w}%"></li>' for c, w in zip(colors, widths))
    return f'<div><ol class="{"" if dot else "nodot"}">{lis}</ol><div class="ramps__lab"><b>{label}</b><span>{hexv}</span><em>{line}</em></div></div>'
w10 = [11 + i * 8.6 for i in range(10)]
grey = ['#f4f4f4', '#e4e4e4', '#d6d6d6', '#5a5a5a', '#3a3a3a', '#1c1c1c']
out.append(sec(wrap(f'''
{head('COLOUR', 'Each brand colour got <span class="hl">exactly one job.</span>')}
<div class="ramps">{ramp_col(ramp1[::-1][::-1], w10, 'Indigo', '#56047E · base of 10 steps', 'Actions and trust')}{ramp_col(ramp2, w10, 'Magenta dye', '#C1096C · base of 10 steps', 'Energy, used sparingly')}{ramp_col(grey, [w10[i+3] for i in range(6)], 'Jet black', '#2C2C2C · 6 neutrals', 'Text and depth', False)}</div>
{decision('Give each colour one job, so indigo always means you can act on it.')}'''), 'sec--dark', 'colour'))

# page wall
labels = ['HOME', 'CATEGORY', 'LIST VIEW', '1:1 COMPARE', 'PRODUCT', 'VENDOR', 'ABOUT', 'BLOG']
out.append(sec(wrap(f'''
{head('EVERY PAGE', 'Eight of the desktop pages, <span class="hl">one kit.</span>')}
<div class="wall" tabindex="0" role="group" aria-label="Eight desktop pages, scroll sideways on small screens"><div class="wall__in"><img src="{IMG}pagewall.png" alt="Eight SoftwareHunt desktop pages shown side by side at small scale" width="1600" height="928" loading="lazy">
<div class="wall__labels">{''.join(f'<span style="--x:{x}%">{l}</span>' for l, x in zip(labels, (5.7, 18.3, 31, 43.8, 56.5, 69.2, 81.8, 94.4)))}</div></div></div>'''), 'sec--tint sec--grid', 'pages'))

# THE END
out.append(sec(wrap(f'''<div class="end">
<svg class="end__heart" viewBox="0 0 24 22" aria-hidden="true"><path d="M12 21C5 15 1 11.5 1 7a5.5 5.5 0 0 1 11-1 5.5 5.5 0 0 1 11 1c0 4.500-4 8-11 14z" fill="#c1096c"/></svg>
<p class="logo-pill">SOFTWARE<b>HUNT</b></p>
<h2 class="end__title">The End</h2>
<p class="end__credit">Client project, designed during my time at Pangolin. Live at softwarehunt.com.<br>UX with one teammate, UI by me. Screens use sample data; the admin panel is blurred under NDA.</p>
<div class="pills"><span class="pill pill--glass">UI/UX designer</span><span class="pill pill--glass">Desktop web</span><span class="pill pill--glass">Live product</span></div></div>'''), 'sec--dark', 'end'))

body = ''.join(out)
nav = [('overview', 'Overview'), ('ch1', 'Find my fit'), ('ch2', 'Compare'), ('ch3', 'Admin'), ('ch4', 'Design system')]
open('/Users/adil/adil-portfolio-site/works/softwarehunt.html', 'w').write(page(
    title='SoftwareHunt: guided software discovery for Indian SMEs | Abdul Adil',
    desc='Case study: how I designed a guided way for Indian SMEs to find the right software, during my time at Pangolin.',
    slug='softwarehunt', accent_vars='--accent:#56047e;--accent-soft:#c29ed4;--accent-tint:#f4eff9;--accent-glow:rgba(150,70,190,.24)',
    body=body, nav=nav, dark_top=False, css=['/assets/css/ws-scale.css'], body_class='ws',
    next_card={'href': '/works/medovia', 'img': IMG + 'next-cover.jpg', 'name': 'Medovia', 'og': '/assets/img/softwarehunt/hero.jpg'}))
print('ok', len(body) // 1024, 'KB html')
