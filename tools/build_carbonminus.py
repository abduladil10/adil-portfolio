#!/usr/bin/env python3
"""Builds works/carbonminus.html on the Watershed-based scale (body.ws)."""
import sys
sys.path.insert(0, '/Users/adil/adil-portfolio-site/tools')
from lib import *

IMG = '/assets/img/carbonminus/'
def sec(inner, cls='', id_='', label=None, style=''):
    i = f' id="{id_}"' if id_ else ''; l = f' aria-label="{label}"' if label else ''; st = f' style="{style}"' if style else ''
    return f'<section class="sec {cls}"{i}{l}{st}>{inner}</section>\n'
def wrap(x): return f'<div class="wrap">{x}</div>'
def head(eb, t, lead=''): return f'<div class="head"><p class="eyebrow">{eb}</p><h2 class="h1">{t}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'
def decision(t): return f'<p class="decision"><b>Decision:</b> {t}</p>'
def img(n, alt, w, h, cls=''): return f'<img src="{IMG}{n}" alt="{alt}" width="{w}" height="{h}" loading="lazy" class="{cls}">'
def fig(n, alt, w, h, card=True): return f'<figure class="fig{" fig--card" if card else ""}">{img(n, alt, w, h)}</figure>'
def chapter(n, title_html, lead, id_, tone=''):
    return sec(wrap(f'<div class="chapter--l"><p class="chapter__n" aria-hidden="true">{n}</p><span class="eyebrow">CHAPTER {int(n)}</span><h2 class="chapter__title">{title_html}</h2><p class="lead" style="margin-top:16px">{lead}</p></div>'), f'chapter {tone}', id_)

out = []

# 01 hero
out.append(sec(wrap(f'''<div class="hero__grid"><p class="brand" aria-label="CarbonMinus">CARBONMINUS</p>
<div><p class="eyebrow" data-ticker="Client project|Designed during my time at Pangolin Marketing|UX research, product UI, design system, website" style="margin-bottom:16px">Client project</p><h1 class="hero__title"><span class="hl">CarbonMinus:</span> making industrial energy and carbon data easy to act on</h1>
<p class="lead">How we redesigned a dense energy analytics product, and the brand around it, for four very different users: the CEO, the sustainability officer, the factory manager and the utility manager.</p></div>
<figure class="fig">{img('hero.jpg', 'A tablet showing the CarbonMinus overview dashboard with emissions cards, a plant map and energy indexing', 1352, 820)}</figure></div>'''), 'hero', 'overview', 'Overview'))

# 02 facts + in short
facts = [('CLIENT', 'CarbonMinus (formerly Enerlly)'), ('INDUSTRY', 'ClimateTech · industrial energy'), ('MY ROLE', 'UI/UX designer'), ('TEAM', 'Pangolin Marketing design team'), ('PLATFORMS', 'Web app (light + dark), website, mobile web'), ('WHAT WE DID', 'UX research, product UI, design system, website')]
short = [('PROBLEM', 'CarbonMinus had outgrown its first product. The dashboard was hard to navigate and did not look like a global sustainability brand.', ''), ('WHAT WE DESIGNED', 'A new marketing website and a refreshed energy and sustainability dashboard, in light and dark.', ''), ('KEY DECISION', 'Refresh the dashboard, but keep it familiar for existing users.', 'key'), ('WHAT WE DELIVERED', '80+ product screens, desktop and mobile web pages, and a design system for both.', ''), ('HOW WE CHECKED IT', 'A product audit, competitor research, 8+ personas and 10+ UX surveys.', '')]
out.append(sec(wrap(f'''<dl class="facts6">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts)}</dl>
<p class="note" style="margin-top:16px">Client work for CarbonMinus, designed during my time at Pangolin Marketing.</p>
<div class="head mt" style="margin-bottom:0"><p class="eyebrow">IN SHORT</p></div>
<dl class="kv2">{''.join(f'<div class="{c}"><dt>{a}</dt><dd>{b}</dd></div>' for a, b, c in short)}</dl>'''), '', 'short'))

# 05 testimonial
out.append(sec(wrap('''<p class="mono-s acc" style="margin-bottom:16px">Client testimonial</p><blockquote class="quote2"><q>Pangolin really grasped the essence of our product. Their strategy has already started catalyzing our early momentum for enduring impact.</q><cite><b>Ashok Ranadive</b>Chief Executive Officer, CarbonMinus</cite></blockquote>'''), 'sec--tint', 'testimonial'))

# Chapter 1 + before/after
out.append(chapter('01', 'A powerful product that was <span class="hl">hard to read</span>', 'CarbonMinus tracks energy, resources and emissions across plants, departments and single machines. The data was all there. Finding the answer in it was the hard part.', 'ch1'))
out.append(sec(wrap(f'''{head('BEFORE AND AFTER', 'From a wall of charts to a clear overview')}
{fig('before-after.png', 'The sustainability page after the redesign on the left and the old plant demand charts on the right', 1288, 753)}
<div class="trio3"><article class="a"><span class="mono-s">Resources metered</span><b>7</b><ul><li>Electrical</li><li>Water</li><li>Air</li><li>Nitrogen</li><li>Steam</li><li>Natural gas</li><li>Ice water</li></ul></article>
<article class="b"><span class="mono-s">Emissions tracked</span><b>3</b><ul><li>Scope 1</li><li>Scope 2</li><li>Scope 3</li></ul></article>
<article class="c"><span class="mono-s">Levels of detail</span><b>4</b><ul><li>All plants</li><li>Plant</li><li>Department</li><li>Application (machine)</li></ul></article></div>'''), 'sec--tint', 'before'))

# problem statements
probs = [('01', 'Insights were hard to find', 'Red routes + simpler navigation', 'CH 04'), ('02', 'Charts overwhelmed people', 'Chart grammar + answer-first cards', 'CH 05'), ('03', 'Four roles, one product', 'Personas + four zoom levels', 'CH 03 · 04'), ('04', 'Don’t lose existing users', 'Same structure, new look', 'CH 04'), ('05', 'Not yet a global brand', 'Visual concept, design system, website', 'CH 06 · 08')]
out.append(sec(wrap(f'''{head('PROBLEM STATEMENTS', 'Five problems, five fixes', 'Each problem is answered later in the case study. Follow the chapter tag.')}
<ul class="probs">{''.join(f'<li><b>{n}</b><h3>{t}</h3><p>→ {f}</p><span class="tag">{c}</span></li>' for n, t, f, c in probs)}</ul>'''), '', 'problems'))

# process
phases = [('PHASE 1', 'UX phase', [('01', 'Current product audit'), ('02', 'Competitor research'), ('03', 'User personas'), ('04', 'UX survey'), ('05', 'Feature prioritisation'), ('06', 'User flows'), ('07', 'Product map')]),
          ('PHASE 2', 'System design', [('08', 'Component library'), ('09', 'Design system')]),
          ('PHASE 3', 'UI design', [('10', 'Lo-fi wireframes'), ('11', 'Hi-fi mockups'), ('12', 'Interactive prototypes')]),
          ('PHASE 4', 'Launch and handoff', [('13', 'Final handoff')])]
out.append(sec(wrap(f'''{head('PANGOLIN’S DESIGN PROCESS', 'Four phases, thirteen steps, one team', 'We used Pangolin’s standard product-transformation process and its terms throughout. Every step left an artefact the next step built on.')}
<div class="phases">{''.join(f'<article><span class="mono-s">{p}</span><h3>{t}</h3><ol>{"".join(f"<li><b>{n}</b>{s}</li>" for n, s in steps)}</ol></article>' for p, t, steps in phases)}</div>'''), 'sec--navy', 'process'))

# Chapter 2 research
out.append(chapter('02', 'We started with what existed, then went to <span class="hl">the people who use it</span>', 'Secondary research showed us where the product stood. Primary research showed us why people struggled with it.', 'ch2'))
out.append(sec(wrap(f'''{head('RESEARCH PLAN', 'Three questions, two kinds of research')}
<div class="cols cols--2"><div><span class="mono-s acc">Three questions</span><ul class="qs mt-s"><li><b>Q1</b><span>How do people browse the product today?</span></li><li><b>Q2</b><span>What motivates them to open it?</span></li><li><b>Q3</b><span>Where does it let them down?</span></li></ul></div>
<div class="cols cols--2"><article class="card"><span class="mono-s acc">Secondary research</span><p style="margin-top:8px;font-weight:500">Desk research, before talking to anyone</p><ol class="list2"><li><b>01</b>Current product audit</li><li><b>02</b>Competitor research</li><li><b>03</b>Regulatory and market scan</li><li><b>04</b>Usage and feedback review</li></ol></article>
<article class="card"><span class="mono-s acc">Primary research</span><p style="margin-top:8px;font-weight:500">Talking to the people who use it</p><ol class="list2"><li><b>01</b>Customer interviews</li><li><b>02</b>UX surveys</li><li><b>03</b>User-flow walkthroughs</li></ol></article></div></div>'''), 'sec--tint', 'plan'))

out.append(sec(wrap(f'''{head('SECONDARY RESEARCH', 'Current product audit and competitor research')}
<div class="cols cols--2"><article class="card"><span class="mono-s acc">Current product audit</span><h3 class="h3" style="margin:8px 0 12px">Eight lenses on the old product</h3><div class="trace" style="gap:8px"><span>General information</span><span>User experience</span><span>User interface</span><span>Functionality</span><span>User feedback</span><span>Analytics</span></div></article>
<article class="card"><span class="mono-s acc">Competitor research</span><h3 class="h3" style="margin:8px 0 12px">8 global sustainability brands, 11 dimensions</h3>{fig('audit.png', 'A competitor research matrix scoring sustainability brands', 544, 320, False)}</article></div>'''), '', 'secondary'))

steps = [('Set goals', 'Turned the three research questions into what we needed to learn from each role.'), ('Recruit by role', 'Picked CarbonMinus customers across leadership, sustainability, the factory floor and utilities.'), ('Write the guide', 'Open questions first, product screens last, so answers were not shaped by the UI.'), ('Run the sessions', 'Asked people to walk us through real tasks in the product they already used.'), ('Synthesise', 'Affinity mapping, then themes, then personas and journeys.')]
out.append(sec(wrap(f'''{head('PRIMARY · CUSTOMER INTERVIEWS', 'How we ran the interviews', 'Pangolin’s brief was simple: build the personas from real customers, not from assumptions. These five steps got us there. Every step left something the next step used.')}
<ol class="steps5">{''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in steps)}</ol>
<div class="mt"><span class="mono-s acc">Session structure · 50 minutes</span><div class="bar5"><span class="w1">Warm-up<small>5 min</small></span><span class="w2">Context<small>10 min</small></span><span class="w3">Deep dive<small>20 min</small></span><span class="w4">Reaction to screens<small>10 min</small></span><span class="w5">Wrap-up<small>5 min</small></span></div></div>'''), 'sec--tint', 'interviews'))

out.append(sec(wrap(f'''{head('PRIMARY · WRITING THE QUESTIONS', 'Every question traces back to a research goal', 'We worked top-down: research question → theme → open interview questions → one survey item to size the answer across more users.')}
<div class="trace"><span>Research question</span><i>→</i><span>Theme</span><i>→</i><span>Interview questions</span><i>→</i><span>Survey item</span><i>→</i><span>Synthesis</span></div>
<div class="qcards mt"><article><span class="mono-s acc">Q1 · Browsing behaviour</span><h3>How do people use the product today?</h3><span class="mono-s">Interview questions</span></article><article><span class="mono-s acc">Q2 · Key motivators</span><h3>Why do they open it at all?</h3><span class="mono-s">Interview questions</span></article><article><span class="mono-s acc">Q3 · Pain points</span><h3>Where does it let them down?</h3><span class="mono-s">Interview questions</span></article></div>
<p class="note mt-s" style="font-size:var(--fs-body)">Example survey item: “What decision did the data help you make most recently?”</p>'''), '', 'questions'))

syn = [('Each role asks a different question', '01', 'Overview of all plants, with a one-plant toggle'), ('Too many charts, too little meaning', '02', 'Answer-first cards: number, then trend, then detail'), ('Alerts need context', '03', 'Alerts that open the machine’s own page'), ('Reporting is a monthly job', '04', 'Saved report settings and one-click download'), ('Don’t move what people know', '05', 'Same structure, new visual system')]
out.append(sec(wrap(f'''{head('SYNTHESIS', 'What the research told us', 'We put every note on one board, grouped the ones that said the same thing, and turned each group into a design decision.')}
<div class="mono-s" style="display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr) auto minmax(0,1.2fr);gap:20px;padding-bottom:12px" aria-hidden="true"><span>What we heard</span><span></span><span>The theme</span><span></span><span>What we built</span></div>
<ul class="syn">{''.join(f'<li><span>{h}</span><i>→</i><span><span class="t">THEME {n}</span></span><i>→</i><span class="built">{b}</span></li>' for h, n, b in syn)}</ul>'''), 'sec--tint', 'synthesis'))

# Chapter 3 users
out.append(chapter('03', 'Four people, four <span class="hl">very different questions</span>', 'We built 8+ personas from the customer interviews. Four of them shaped the product most, because between them they cover every module.', 'ch3'))
pers = [('01', 'CEO / Founder', 'Wants the answer, not the analysis', 'Are we on track this quarter?', 'Totals across all plants', 'Numbers not one screen away', ['Overview', 'Reports']),
        ('02', 'Sustainability Officer', 'Lives in reports and deadlines', 'What drives our Scope 2?', 'Emissions by scope, ready reports', 'Data spread across pages', ['Sustainability', 'Reports']),
        ('03', 'Factory Manager', 'Thinks in machines and shifts', 'Which machine is wasting energy?', 'Catch problems before downtime', 'Alerts without context', ['Performance', 'Applications']),
        ('04', 'Utility Manager', 'Thinks in meters and loads', 'Is the transformer in its optimum band?', 'Power factor and peak demand in range', 'Meter data in different places', ['Monitoring', 'Applications'])]
out.append(sec(wrap(f'''{head('USER PERSONAS', 'Four people, four questions', 'Built from customer interviews. Each persona starts with the question they bring to the product.')}
<div class="pers">{''.join(f'<article class="card"><span class="n">{n}</span><h3>{t}</h3><p class="sub">{s}</p><blockquote>“{q}”</blockquote><h4>Needs</h4><ul class="need"><li>{nd}</li></ul><h4>Frustration</h4><ul class="pain"><li>{fr}</li></ul><div class="mods">{"".join(f"<span>{m}</span>" for m in mods)}</div></article>' for n, t, s, q, nd, fr, mods in pers)}</div>
<p class="note mt-s">4 of 8+ personas shown. Illustrations, not real customers.</p>'''), '', 'personas'))

stg = ['1 · Alert fires', '2 · Find the meter', '3 · Understand it', '4 · Act', '5 · Report']
rowsj = [('Doing', ['Sees “Power factor 0.31, outside 0.98 to -0.98”', 'Opens the plant, then hunts for the transformer', 'Checks live parameters and the loading band', 'Corrects the load and notes the action', 'Brings it to the monthly energy review']),
         ('Thinking', ['“Is this serious?”', '“Where is this meter?”', '“Is it a one-off or a pattern?”', '“Did that fix it?”', '“Will this show up in the report?”']),
         ('Feeling · before', ['Relieved', 'Neutral', 'Worried', 'Unsure', 'Frustrated']),
         ('What we designed', ['Alerts that name the meter, the value and the allowed range', 'The alert links straight to the transformer’s application page', 'Live parameters with an under / optimum / overloading band', 'Alert status updates in the notification panel', 'Energy review alerts feed the monthly report'])]
jrows = ''
for r in rowsj:
    cells = ''.join('<td data-s="' + stg[i] + '">' + c + '</td>' for i, c in enumerate(r[1]))
    jrows += '<tr class="' + ('made' if r[0] == 'What we designed' else '') + '"><th scope="row">' + r[0] + '</th>' + cells + '</tr>'
jhead = ''.join('<th scope="col">' + x + '</th>' for x in stg)
out.append(sec(wrap(f'''{head('USER JOURNEY · PERSONA 04, UTILITY MANAGER', 'One alert, five stages, and where the old product let people down', 'Scenario: a real-time alert says the power factor on the Transformer LT Incomer has dropped to 0.31. We mapped what the utility manager does, thinks and feels, then designed for each step.')}
<table class="jt"><thead><tr><th></th>{jhead}</tr></thead><tbody>{jrows}</tbody></table>'''), 'sec--tint', 'journey'))

# Chapter 4 define
out.append(chapter('04', 'Deciding what had to work, <span class="hl">every single time</span>', 'With the users mapped, we ranked features, found the red routes, and redrew the product map around them.', 'ch4'))
out.append(sec(wrap(f'''{head('UX RED ROUTES', 'Five routes that had to work, every single time', 'A red route is a journey that is frequent, used by most people, and critical to the business. We scored every key task against our four personas. Wherever a task was both common and critical, it became a red route, and every design decision was tested against them.')}
<div class="cols cols--2"><figure>{fig('routes-a.png', 'A feature prioritisation grid using MoSCoW', 444, 314)}<figcaption class="note">Feature prioritisation · MoSCoW. We ranked every feature on user need, business value and feasibility.</figcaption></figure>
<figure>{fig('routes-b.png', 'A task matrix scoring key tasks against the four personas', 644, 360)}<figcaption class="note">UX red routes · task matrix. Every key task, scored against the four personas.</figcaption></figure></div>
<div class="head mt"><p class="eyebrow">RED ROUTES, DESIGNED</p><h3 class="h2">The three busiest routes, screen by screen</h3><p class="lead">Each route takes four screens or fewer, uses the same side panel, and never asks people to leave the page they are on to find context.</p></div>
<div class="routes3"><article class="card"><span class="mono-s acc">RR1</span><h3>Morning check</h3><p class="who">CEO · Sustainability officer</p><ol><li>Log in</li><li>Overview, all plants</li><li>One plant</li><li>Dashboard</li></ol></article>
<article class="card"><span class="mono-s acc">RR2</span><h3>Alert to action</h3><p class="who">Factory manager · Utility manager</p><ol><li>Real-time alert</li><li>Transformer page</li><li>Live parameters and band</li><li>Energy review</li></ol></article>
<article class="card"><span class="mono-s acc">RR3</span><h3>Monthly report</h3><p class="who">Sustainability officer · CEO</p><ol><li>Saved reports</li><li>Report settings</li><li>New report</li><li>Report, ready to download</li></ol></article></div>'''), '', 'redroutes'))

mods = [('01', 'Overview', ['All plants', 'Single plant', 'Total / plant toggle']), ('02', 'Dashboard', ['Consumption + cost + GHG', 'Energy generated']), ('03', 'Sustainability', ['Scope 1, 2, 3', 'Scope emission', 'Reporting frameworks']), ('04', 'Consumption', ['Energy', 'Department share', 'By application']), ('05', 'Performance', ['Plant review', 'Energy review', 'Department review', 'Application'])]
out.append(sec(wrap(f'''{head('SITEMAP · PRODUCT MAP', 'Ten modules, one entry point', 'Everything hangs off the side panel. We grouped pages by the question they answer, not by the data source behind them.')}
<div class="trace" style="margin-bottom:16px"><span>Log in</span><i>→</i><span>Overview (home)</span></div>
<div class="map">{''.join(f'<article><b>{n}</b><h3>{t}</h3><ul>{"".join(f"<li>{s}</li>" for s in subs)}</ul></article>' for n, t, subs in mods)}</div>
<p class="note mt-s">Five of the ten modules shown.</p>'''), 'sec--tint', 'sitemap'))

out.append(sec(wrap(f'''{head('PRODUCT SIMPLIFICATION', 'Three rules that made a dense product feel simple')}
<p class="mono-s acc">Rule 01 · Four levels of zoom</p><p class="lead" style="margin:8px 0 16px">Every number can be followed down the same path, and back up again.</p>
<div class="zoom"><article><b>All plants</b><span>Company totals and the plant map</span></article><article><b>Plant</b><span>One site: cost, energy, emissions</span></article><article><b>Department</b><span>Process-level share and performance</span></article><article><b>Application</b><span>One machine: live parameters and health</span></article></div>
<div class="cols cols--2 mt"><article class="card"><span class="mono-s acc">Rule 02 · One side panel, fixed order</span><p style="margin-top:8px">The panel never changes, so people always know where they are.</p></article>
<article class="card"><span class="mono-s acc">Rule 03 · Merge, don’t add</span><p style="margin-top:8px">Duplicate pages and repeated charts were removed before any new screen was drawn.</p><div class="ba mt-s"><article class="bf"><span class="mono-s">Before</span><p>A demand-profile chart for every plant, empty charts included</p></article><article class="af"><span class="mono-s">After</span><p>One overview, with a toggle between all plants and a single plant</p></article></div></article></div>'''), '', 'simplify'))

# Chapter 5 analytics
out.append(chapter('05', 'Making dense analytics <span class="hl">readable</span>', 'The hardest part of CarbonMinus was not any one screen. It was making dozens of charts feel like one calm, readable product.', 'ch5'))
cg = [('How is it trending?', 'Line area chart'), ('Above or below the baseline?', 'Bi-polar line chart'), ('How do plants compare?', 'Overlapping bars'), ('Several series at once?', 'Multi-line labels'), ('How is it spread across categories?', 'Distributed series')]
out.append(sec(wrap(f'''{head('CHART GRAMMAR', 'Pick the chart from the question, not from the data', 'We matched each question users asked to one chart type from the design system, and used it the same way everywhere.')}
<ul class="cg">{''.join(f'<li><q>{q}</q><i>→</i><span>{c}</span></li>' for q, c in cg)}</ul>
<div class="cols cols--2 mt"><article class="card"><span class="mono-s acc">Rules for every chart</span><ul class="rules mt-s"><li>One question per chart</li><li>A unit on every number</li><li>Change vs the previous day, with direction</li><li>Colour never carries meaning alone: labels and legends too</li><li>“No data” is a state, not an empty chart</li></ul></article>
<article class="card"><span class="mono-s acc">Progressive disclosure</span><p class="lead" style="margin-top:8px">Every card opens with the number that answers the question. The chart sits underneath for context, and the detail lives one tap away in a tooltip or a drill-down.</p></article></div>
<div class="levels mt"><article><h3>Level 1 · The answer</h3><p>A big number, its unit, and the change since yesterday.</p></article><article><h3>Level 2 · The context</h3><p>The trend behind the number, on a simple area chart.</p></article><article><h3>Level 3 · The detail</h3><p>Plant-level breakdowns appear on the map, only when asked for.</p></article></div>'''), 'sec--tint', 'charts'))

out.append(sec(wrap(f'''<div class="dec2"><div class="stack"><p class="eyebrow">OVERVIEW</p><h2 class="h1">Every plant, on one screen</h2><p class="lead">Emissions, GHG reduction and cost up top, a live map of plants, and energy indexing beside it.</p>{decision('A toggle between all plants and one plant, so leaders and plant heads share one home.')}</div>{fig('overview-a.png', 'The overview screen with all plants', 584, 420)}</div>
<div class="dec2 dec2--r mt"><div class="stack"><p class="eyebrow">APPLICATION PAGES</p><h2 class="h1">One template for every machine</h2><p class="lead">Utility, transformer, air compressor, pump and cooling pages share one layout: status, consumption and cost, live parameters.</p>{decision('Every application uses the same page pattern, so operators learn it once.')}</div>{fig('overview-b.png', 'An application page for a machine', 584, 420)}</div>'''), '', 'decisions'))

out.append(sec(wrap(f'''{head('LIGHT AND DARK', 'Every screen, in both modes', 'All 80+ screens were designed in light and dark, from the same components.')}
<div class="duo"><figure>{fig('mode-dark.png', 'The sustainability screen in dark mode', 652, 504)}<figcaption>Dark</figcaption></figure><figure>{fig('mode-light.png', 'The sustainability screen in light mode', 652, 504)}<figcaption>Light</figcaption></figure></div>'''), 'sec--tint', 'modes'))

# Chapter 6 visual concept
out.append(chapter('06', 'From an idea about zero to <span class="hl">a working design system</span>', 'The visual concept came first: a theme, a palette and a type pairing. The design system turned it into tokens and components that 80+ screens could share.', 'ch6'))
out.append(sec(wrap(f'''{head('VISUAL CONCEPT · EXPLORATION', 'Two directions for each visual layer, then one locked into the brand manual')}
<div class="idea"><article class="card"><span class="mono-s acc">The big idea</span><h3>Zero (Shunya)</h3><p>The zero from the Bakhshali manuscript stands for balance and neutrality, the same idea as net zero. It gave the brand a nod to its Indian roots.</p></article>
<article class="card"><span class="chosen">CHOSEN</span><h3>Net Zero for Net Gain</h3><p>The tagline, the logo’s slash through “Carbon”, and the zero all say the same thing: active carbon reduction.</p></article>
<article class="card"><span class="mono-s acc">Screen style</span><h3>Glassy dashboards</h3><p>Two SaaS screen styles were tested for the website. The brand manual fixed the final rules: a glassy effect, a browser frame and the white logo.</p></article>
<article class="card"><span class="mono-s acc">Imagery</span><h3>Business owners, cut out</h3><p>Two imagery styles were tested. The final rule: business owner portraits removed from their background, in colour.</p></article>
<article class="card"><span class="mono-s acc">Icons</span><h3>Thin line, action-led</h3><p>Two icon sets were tested. The final rule: thin, refined line icons, each paired with an action word.</p></article></div>'''), '', 'concept'))

sw = [('DEEP WATER', 'Navy Blue', '#001F3F', 'Primary: headers, side panel, text on light'), ('FLOWING WATER', 'Steel Blue', '#4682B4', 'Active states and highlights'), ('OPEN SKY', 'Sky Blue', '#87CEEB', 'Accents and calls to action on navy'), ('MIST', 'Baby Blue', '#B0E0E6', 'Soft surfaces and tags'), ('THE SUN', 'Sun Energy', '#FFB703', 'Energy highlights in charts'), ('GROWTH', 'Seafoam', '#8FCD6C', 'Savings, success and reductions')]
out.append(sec(wrap(f'''{head('COLOUR · THE WATER CYCLE', 'A palette taken from the water cycle', 'Water renews itself, which made it a natural theme for sustainability: calm, trustworthy and universal. Each colour got a job in the product.')}
<div class="sw6">{''.join(f'<article><div class="c" style="background:{h}"></div><span class="grp">{g}</span><span class="nm">{n}</span><span class="hex">{h}</span><small>{u}</small></article>' for g, n, h, u in sw)}</div>
<div class="mt">{fig('colour-story.png', 'The water cycle that every brand colour comes from', 600, 350)}<p class="note">The water cycle: every brand colour comes from it.</p></div>'''), 'sec--tint', 'colour'))

out.append(sec(wrap(f'''{head('ACCESSIBILITY · WCAG 2.1 CONTRAST CHECK', 'We tested every colour pair against WCAG, and set a fix for each failure', 'Text needs 4.5:1 (AA), large text 3:1, and UI parts like borders and chart lines 3:1. The brand palette is strong on navy, but three colours fail on white, so we set rules for where each one may appear.')}
<table class="wcag"><thead><tr><th>Sample</th><th>Pair</th><th>Ratio</th><th>Result</th><th>Fix or rule</th></tr></thead><tbody>
<tr><td><span class="sam" style="background:#fff;color:#001f3f;border:1px solid #e3e9f0">Aa</span></td><td>Navy Blue on white</td><td>16.56:1</td><td><span class="aa">AAA</span></td><td>Primary text and headers. Use #3A6E9E for buttons and small text (5.38:1)</td></tr>
<tr><td><span class="sam" style="background:#4682b4;color:#fff">Aa</span></td><td>White on Steel Blue</td><td>4.11:1</td><td><span class="aa lg">LARGE ONLY</span></td><td>Large text and UI parts only</td></tr>
<tr><td><span class="sam" style="background:#001f3f;color:#87ceeb">Aa</span></td><td>Sky Blue on navy</td><td>9.51:1</td><td><span class="aa">AAA</span></td><td>Allowed: accents on navy</td></tr></tbody></table>
<p class="note mt-s">Ratios calculated with the WCAG 2.1 relative luminance formula. Pass marks: text 4.5:1 (AA) or 7:1 (AAA); large text and UI parts 3:1.</p>'''), '', 'wcag'))

out.append(sec(wrap(f'''{head('TYPOGRAPHY', 'Two type systems: expressive for the brand, quiet for the data')}
<div class="type2"><article class="card brand-t"><span class="mono-s acc">Brand and website</span><dl><div><dt style="font-size:28px">H1 · 52</dt><dd>Lora</dd></div><div><dt style="font-size:24px">H2 · 44</dt><dd>Lora</dd></div><div><dt style="font-size:20px">H3 · 32</dt><dd>Lora</dd></div></dl><p class="note">Lora · headings. A timeless serif that gives the brand refinement and authority.</p><p class="note">Poppins · reading text. Clear and very readable for B2B content.</p></article>
<article class="card prod-t"><span class="mono-s acc">Product · DM Sans</span><dl><div><dt>H4 · 27</dt><dd>DM Sans</dd></div><div><dt>H5 · 24</dt><dd>DM Sans</dd></div><div><dt>H6 · 20</dt><dd>DM Sans</dd></div><div><dt>Subheader 1 · 16</dt><dd>DM Sans</dd></div><div><dt>Body 1 · 16</dt><dd>DM Sans</dd></div><div><dt>Body 2 · 14</dt><dd>DM Sans</dd></div><div><dt>Caption · 12</dt><dd>DM Sans</dd></div></dl></article></div>'''), 'sec--tint', 'type'))

out.append(sec(wrap(f'''{head('DESIGN LIBRARY', 'Design library: spacing, grid and components', 'Spacing tokens live as Figma variables, so every card, chart and form uses the same rhythm. The grid keeps the side panel fixed and lets content columns flex.')}
<div class="duo"><figure>{fig('grid-a.png', 'The spacing scale and grid', 544, 380)}<figcaption>Spacing and grid · a 4-point spacing scale and one fixed grid</figcaption></figure><figure>{fig('grid-b.png', 'The component library', 544, 380)}<figcaption>Components · 50+ components, each with its states and variants</figcaption></figure></div>'''), '', 'library'))

# Chapter 7 final UI
out.append(chapter('07', 'The <span class="hl">final product</span>', '80+ screens across ten modules, every one in light and dark. Here is a cross-section, and how they reached the developers.', 'ch7'))
gal = [('ui-overview.png', 'Overview'), ('ui-dashboard.png', 'Dashboard'), ('ui-sustain.png', 'Sustainability'), ('ui-compressor.png', 'Application · air compressor'), ('ui-monitor.png', 'Monitoring · single-line diagram'), ('ui-dark.png', 'Dashboard · dark')]
out.append(sec(wrap(f'''{head('FINAL UI SCREENS', 'A cross-section of the 80+ screens')}
<div class="gal6">{''.join(f'<figure>{img(n, t + " screen", 464, 342)}<figcaption>{t}</figcaption></figure>' for n, t in gal)}</div>
<div class="head mt" style="margin-bottom:16px"><p class="eyebrow">HANDOFF</p><h2 class="h1">80+ screens, ready for developers</h2><p class="lead">Final designs, the component library, prototypes and documentation went to the development team together.</p></div>
{fig('handoff.png', 'The handoff package: screens, component library, prototypes and documentation', 1288, 484)}'''), 'sec--tint', 'final'))

# Chapter 8 website
out.append(chapter('08', 'Designing the <span class="hl">website</span>', '', 'ch8'))
pages = ['Home', 'Platform', 'Reach net zero', 'Remain compliant', 'Maximise savings', 'Customers', 'About us', 'Insights', 'Blog', 'ROI calculator', 'Advisory', 'Contact and demo']
out.append(sec(wrap(f'''{head('THE WEBSITE', 'Twelve pages, built around three buyer goals', 'Each solution page answers one goal: reach net zero, remain compliant, or maximise savings.')}
<div class="pages12">{''.join(f'<span>{p}</span>' for p in pages)}</div>
<div class="cols cols--3 mt"><figure>{fig('web-savings.png', 'The Maximise savings page', 856, 610)}</figure><figure>{fig('web-platform.png', 'The Platform page', 440, 317)}</figure><figure>{fig('web-customers.png', 'The Customers page', 440, 317)}</figure></div>'''), '', 'website'))

out.append(sec(wrap(f'''<div class="dec2"><div class="stack"><p class="eyebrow">HOMEPAGE</p><h2 class="h1">Proof first, then the pitch</h2><p class="lead">Client logos and impact figures sit right below the hero: kWh saved, money saved, tCO2e cut.</p>{decision('Lead with numbers and 70+ trusted brands, because buyers are businesses weighing a big change.')}</div>{fig('home-a.png', 'The homepage with logos and impact figures below the hero', 584, 420)}</div>
<div class="dec2 dec2--r mt"><div class="stack"><p class="eyebrow">ROI CALCULATOR</p><h2 class="h1">Let every buyer see their own savings</h2><p class="lead">Pick an industry, add the yearly energy bill, and see savings, payback and emission cuts.</p>{decision('One result shows payback, compliances and solutions, so a CFO and a sustainability lead read the same page.')}</div>{fig('home-b.png', 'The ROI calculator results page', 584, 420)}</div>'''), 'sec--tint', 'homepage'))

# impact
out.append(sec(wrap(f'''{head('IMPACT', 'What changed after launch', 'Business results come from Pangolin Marketing’s published CarbonMinus case study, which covers the rebrand and the website. Product figures come from the UX documentation.')}
<div class="impact"><article><b>42%</b><span>increase in qualified leads</span></article><article><b>60 days</b><span>to a rise in investor enquiries</span></article><article><b>US</b><span>market entry, accelerated</span></article><article><b>↑</b><span>higher engagement from enterprise buyers</span></article></div>
<div class="impact mt"><article><b>80+</b><span>screens handed to developers, light and dark</span></article><article><b>10</b><span>modules behind one side panel</span></article><article><b>5</b><span>red routes, designed before anything else</span></article><article><b>12</b><span>website pages, desktop and mobile</span></article></div>'''), '', 'impact'))

# looking back
out.append(sec(wrap(f'''{head('LOOKING BACK', 'What I would check next')}
<div class="back3"><div><span class="mono-s acc">What we delivered</span><ul class="mt-s"><li>80+ product screens, light and dark</li><li>12 website pages, desktop and mobile</li><li>A brand manual and a design system</li></ul></div>
<div><span class="mono-s acc">What I would measure</span><ul class="mt-s"><li>Time to find a plant’s key numbers</li><li>Demo requests from the website</li><li>Guardrail: support requests after launch</li></ul></div></div>'''), 'sec--tint', 'back'))

out.append(sec(wrap('''<div class="finis"><h2 class="end__title">The End</h2><p>Client work for CarbonMinus, designed during my time at Pangolin Marketing. Dashboard screens show sample data. Research from a product audit, competitor review, 8+ personas and 10+ UX surveys.</p></div>'''), 'sec--photo', 'end', style=f'background-image:url({IMG}end.jpg)'))

nav = [('overview', 'Overview'), ('ch2', 'Research'), ('ch3', 'Users'), ('ch5', 'Analytics'), ('ch6', 'Visual'), ('ch8', 'Website')]
open('/Users/adil/adil-portfolio-site/works/carbonminus.html', 'w').write(page(
    title='CarbonMinus: making industrial energy and carbon data easy to act on | Abdul Adil',
    desc='Case study: redesigning a dense energy analytics product and its brand for four very different users, done during my time at Pangolin Marketing.',
    slug='carbonminus', accent_vars='--accent:#3a6e9e;--accent-soft:#87ceeb', body=''.join(out), nav=nav, dark_top=True,
    css=['/assets/css/ws-scale.css', '/assets/css/carbonminus.css'], body_class='ws tex-tint',
    next_card={'href': '/works/softwarehunt', 'img': IMG + 'next-cover.jpg', 'name': 'SoftwareHunt', 'og': '/assets/img/carbonminus/hero.jpg'}))
print('ok', sum(len(x) for x in out) // 1024, 'KB')
