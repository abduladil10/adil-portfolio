#!/usr/bin/env python3
"""Builds works/voltnook.html. Uses the Watershed-based type and spacing scale (body.ws)."""
import sys
sys.path.insert(0, '/Users/adil/adil-portfolio-site/tools')
from lib import *

IMG = '/assets/img/voltnook/'
def sec(inner, cls='', id_='', label=None, style=''):
    i = f' id="{id_}"' if id_ else ''; l = f' aria-label="{label}"' if label else ''; st = f' style="{style}"' if style else ''
    return f'<section class="sec {cls}"{i}{l}{st}>{inner}</section>\n'
def wrap(x, c=''): return f'<div class="wrap {c}">{x}</div>'
def head(eb, t, lead=''):
    return f'<div class="head"><p class="eyebrow">{eb}</p><h2 class="h1">{t}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'
def decision(t): return f'<p class="decision"><b>Decision:</b> {t}</p>'
def hand(t, cls=''): return f'<p class="hand {cls}">{t}</p>'
def img(name, alt='', w=600, h=900, cls='', lazy=True):
    return f'<img src="{IMG}{name}" alt="{alt}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""} class="{cls}">'

out = []

# V01 hero
out.append(sec(wrap(f'''<p class="eyebrow" data-ticker="Self-initiated concept, 2026|Product design for iOS|Research to UI">Self-initiated concept, 2026</p>
<h1 class="hero__title">EV charging for <span class="hl">shared apartment bays</span></h1>
<dl class="meta"><div><dt>ROLE</dt><dd>Product designer</dd></div><div><dt>SCOPE</dt><dd>Research to UI</dd></div><div><dt>PLATFORMS</dt><dd>iOS, light and dark</dd></div><div><dt>TYPE</dt><dd class="hl">Self-initiated, 2026</dd></div></dl>
<figure class="photo">{img('hero.jpg', 'A hand holding a phone showing the VoltNook home screen with 11 of 14 bays free', 1600, 1094, lazy=False)}</figure>'''), 'hero', 'overview', 'Overview'))

# V03 problem
out.append(sec(wrap(f'''{head('THE PROBLEM', 'Apartments are where EV charging gets <span class="hl">hard</span>')}
<div class="prob"><article class="card"><p class="mono-s">Can charge at home, US EV drivers</p>
<div class="bar2"><div><span>Houses</span><b>94%</b><i style="--w:94%"></i></div><div class="g"><span>Apartments</span><b>About half</b><i style="--w:50%"></i></div></div>
<p class="note" style="margin-top:24px">Source: Energy Innovation, multifamily EV charging report</p></article>
<div class="prob__side"><article class="card stat3"><b>1 in 3</b><p>EV owners in China rely on shared residential chargers</p><small>IEA Global EV Outlook 2026 (2025 survey)</small></article>
<article class="card stat3"><b>1 in 3</b><p>US households live in multifamily buildings</p><small>Harvard Salata Institute, 2026</small></article></div></div>
<div class="cols cols--3 mt">
<article class="card news"><span class="mono-s">India · 2022</span><p>A couple took their owners’ association to court over a blocked charger.</p><small>Onmanorama · Kerala, India · Aug 2022</small></article>
<article class="card news"><span class="mono-s">USA · 2026</span><p>Apartment buildings now share Level 2 bays through reservation software.</p><small>California Energy Commission · 2026</small></article>
<article class="card news"><span class="mono-s">India</span><p>Cars stay plugged in long after they are full, and block the next driver.</p><small>NoBrokerHood · India</small></article></div>
<div style="display:flex;justify-content:flex-end;margin-top:16px">{hand('real sources, paraphrased')}</div>'''), 'sec--grid', 'problem'))

# V04 about
out.append(sec(wrap(f'''<h2 class="h1" style="max-width:22ch">VoltNook books shared EV bays in apartment buildings<span style="color:var(--muted)">, so neighbours stop guessing</span> <span class="hl">who is next.</span></h2>
<div class="card setting mt"><div><b>200</b><span>flats in one building</span></div><div><b>32</b><span>EVs, cars and scooters</span></div><div><b>8</b><span>shared bays</span></div></div>
<p class="mono-s mt" style="margin-bottom:12px">The setting is an assumption</p>
<figure class="photo">{img('garage.jpg', 'A black SUV charging in an apartment basement bay marked 04', 1600, 680)}</figure>'''), 'sec--alt', 'about'))

# V05 objective
out.append(sec(wrap(f'''<div class="twin"><article class="card"><p class="eyebrow">OBJECTIVE</p><h2 class="h2" style="font-size:var(--fs-h1)">Let any resident see, book and hand over a bay <span class="hl">without a group chat.</span></h2></article>
<article class="card"><p class="eyebrow">WHAT I WOULD MEASURE</p><h2 class="h2" style="font-size:var(--fs-h1)">Task success, time to book, errors and <span class="hl">ease,</span> 1 to 7.</h2><p class="note" style="margin-top:12px">Results pending until real sessions run.</p></article></div>'''), '', 'objective'))

# V06 why another booking app
rows = [('Built for', 'Finding a plug across a city', 'Reserving a shared bay in a building', 'Clubhouse and court booking', 'Fair turns at shared bays'),
        ('Where it works', 'Public networks', 'Mostly US and UK buildings', 'Housing-society apps', 'Any building with shared bays'),
        ('What it misses here', 'Neighbours and turns', 'Scooters on wall sockets', 'Live charger state', 'Ready by, a queue, an offline code')]
out.append(sec(wrap(f'''{head('WHY ANOTHER BOOKING APP', 'Charging apps find a plug. None of them <span class="hl">share</span> one.')}
<table class="cmp"><thead><tr><th></th><th>Public charging apps</th><th>Residential booking tools</th><th>Community apps</th><th class="us">VoltNook</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td data-l="Public charging apps">{b}</td><td data-l="Residential booking tools">{c}</td><td data-l="Community apps">{d}</td><td class="us" data-l="VoltNook">{e}</td></tr>' for a, b, c, d, e in rows)}</tbody></table>
<p class="note" style="margin-top:16px">Sources: public product pages and the California Energy Commission 2026 report. Feature detail still to verify hands-on.</p>'''), 'sec--alt sec--grid', 'why'))

# V07 hypothesis
out.append(sec(wrap(f'''<div class="head" style="text-align:center;justify-items:center"><p class="eyebrow">FEATURE HYPOTHESIS</p><h2 class="h1" style="max-width:18ch">For a shared bay, <span class="hl">one finish time</span> beats four time slots.</h2></div>
<div class="vs"><article class="card"><span class="mono-s">What others give</span><ul class="slots"><li>22:00 – 00:00</li><li>00:00 – 02:00</li><li>02:00 – 04:00</li><li>04:00 – 06:00</li></ul></article>
<article class="card on"><span class="mono-s acc">What we give</span><p style="font-weight:500;font-size:var(--fs-lead);color:var(--muted);margin-top:12px">Ready by</p><p class="giant">07:00</p></article></div>
<div style="display:flex;justify-content:flex-end;margin-top:16px">{hand('one question,<br>not four bookings')}</div>'''), '', 'hypothesis'))

# V08 two ways in
def way(tag, cols, acc=True):
    return f'<article class="card way"><span class="mono-s {"acc" if acc else ""}">{tag}</span><dl>{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in cols)}</dl></article>'
out.append(sec(wrap(f'''{head('TWO WAYS IN', 'Book for tonight, or wait in line <span class="hl">right now</span>')}
<div class="ways2"><div>{way('Book ahead', [('When', 'Tonight, or up to 48 h ahead'), ('You pick', 'A finish time: ready by 07:00'), ('If you are late', '10 minutes of grace'), ('It ends', 'When the charger sees the cable out')])}
{way('No bay free', [('When', 'Right now, every bay taken'), ('You pick', 'Join the line, see your place'), ('If you are late', '10 minutes to accept an offer'), ('It ends', 'With an offer, or you leave the line')], False)}</div>
<div class="phones2">{img('dev-a.png', 'The bay list on a phone', 500, 955)}{img('dev-b.png', 'The queue on a phone', 500, 955)}</div></div>'''), 'sec--alt', 'ways'))

# V09 product strategy
out.append(sec(wrap(f'''{head('PRODUCT STRATEGY', 'Two-hour slots were easier to build, and <span class="hl">wrong</span> for overnight')}
<div class="vs"><article class="card"><span class="mono-s acc">Approach 1 · Two-hour blocks</span><p class="giant giant--m">2h × 4</p><p class="note" style="font-size:var(--fs-body)">Four bookings for one night</p></article>
<article class="card on"><span class="mono-s acc">Approach 2 · Ready by</span><p class="giant">07:00</p><p class="note" style="font-size:var(--fs-body)">One question, the app fits the night</p></article></div>
<div class="mt">{decision('ready by is the default, with slots one tap away, because overnight sessions run 6 to 9 hours.')}</div>'''), '', 'strategy'))

# V10 challenges
pr = [('PROBLEM 01', 'Nobody can see when a bay frees up.', 'Gave every bay a 24-hour strip you read before walking down.'), ('PROBLEM 02', 'Basements lose signal just as you plug in.', 'Added a six-digit bay code that works offline.'), ('PROBLEM 03', 'Full cars stay parked and block the next neighbour.', 'Freed the bay only when the charger sees the cable out.')]
out.append(sec(wrap(f'''{head('CHALLENGES', 'Three problems every shared basement <span class="hl">keeps throwing</span>')}
<div class="cols cols--3 prob3">{''.join(f'<article class="card"><span class="mono-s acc">{a}</span><h3>{b}</h3><span class="mono-s acc so">SO I</span><p>{c}</p></article>' for a, b, c in pr)}</div>'''), 'sec--alt', 'challenges'))

# V11 index
out.append(sec(wrap(f'''<div class="head" style="text-align:center;justify-items:center"><h2 class="h1">In this case study we’ll <span class="hl">see:</span></h2></div>
<nav class="toc2" aria-label="Chapters"><a href="#ch1">Ready by, not slots</a><a href="#ch2">A queue that asks first</a><a href="#ch3">When a bay fails</a><a href="#appflow">The whole app, start to end</a></nav>'''), '', 'index'))

def chapter(n, l1, l2, tone, id_, devimg=None):
    d = f'<img src="{IMG}{devimg}" alt="" width="700" height="1400" loading="lazy">' if devimg else ''
    inner = f'<div><p class="chapter__n" aria-hidden="true">{n}</p><span class="eyebrow">CHAPTER {int(n)}</span><h2 class="chapter__title">{l1} <span class="hl">{l2}</span></h2></div>{d}'
    return sec(wrap(f'<div class="{"chapter--split" if devimg else ""}">{inner}</div>'), f'chapter {tone}', id_)

def screens(items, n=None):
    n = n or len(items)
    return f'<div class="screens" style="--n:{n}">' + ''.join(f'<figure><img src="{IMG}{s}.png" alt="{t} screen" width="291" height="541" loading="lazy"><figcaption><b>{i+1:02d}</b>{t}</figcaption></figure>' for i, (s, t) in enumerate(items)) + '</div>'

def anno(src, alts, left, right):
    return f'<div class="anno"><div class="anno__col anno__col--l">{"".join(hand(t) for t in left)}</div>{img(src, alts, 581, 1081)}<div class="anno__col">{"".join(hand(t) for t in right)}</div></div>'

def dec(eb, title, lead, d, panel, alt):
    return sec(wrap(f'''<div class="dec"><div class="stack"><p class="eyebrow">{eb}</p><h2 class="h1">{title}</h2><p class="lead">{lead}</p>{decision(d)}</div>{img(panel, alt, 900, 1200)}</div>'''), '', '')

# Chapter 1
out.append(chapter('01', 'Ready by,', 'not time slots', '', 'ch1', 'dev-ch1.png'))
out.append(sec(wrap(f'''{head('THE FLOW', 'From the bay list to a booked night')}{screens([('app-bays', 'Bays'), ('app-bay04', 'Bay 04'), ('app-pick', 'Pick a time'), ('app-review', 'Review'), ('app-booked', 'Booked')])}'''), 'sec--alt', 'flow1'))
out.append(sec(f'<figure class="photo" style="border-radius:0">{img("mock-pick.jpg", "A hand holding a phone outdoors showing the Pick a time screen with ready by 07:00", 1800, 1200)}</figure>', 'fullimg', 'mock1'))
out.append(sec(wrap(anno('hi-pick.png', 'The Pick a time screen on a phone', ['slots stay one<br>tap away', 'one finish time,<br>the app does the maths', 'only bays that fit<br>your vehicle'], ['48 hours ahead,<br>no further', 'the night as one<br>block, not four'])), 'sec--grid', 'annot1'))
dd = dec('REVIEW', 'Every rule shows up <span class="hl">before you confirm</span>', 'Grace period, cancel deadline and price sit on one card.', 'show the grace rule at review, so a late arrival is never a surprise.', 'dec1.png', 'The Review booking screen with bay, date, ready by, price, cancel and grace period'); out.append(dd)
# three ways
out.append(sec(wrap(f'''{head('THREE WAYS TO PICK A TIME', 'Three pickers, one of them asks what residents <span class="hl">actually know</span>')}
<div class="cols cols--3 pick"><article class="pick"><div class="wf"><div class="grid24" aria-hidden="true">{''.join('<i class="a"></i>' if i < 8 else '<i></i>' for i in range(24))}</div></div><span class="mono-s">Option 1</span><h3>A 24-slot grid</h3></article>
<article class="pick"><div class="wf"><div class="range" aria-hidden="true"><span>22:00</span><i>→</i><span>07:00</span></div><div class="rbar"></div></div><span class="mono-s">Option 2</span><h3>A time range picker</h3></article>
<article class="pick"><div class="wf on"><span class="badge" aria-label="Chosen"><svg viewBox="0 0 16 16" fill="none" stroke="#07140e" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 8.5l3 3 6-7"/></svg></span><div class="ready"><span style="color:var(--muted)">Ready by</span><span class="big">07:00</span><div class="cells" aria-hidden="true">{''.join('<i class="g"></i>' if 3 <= i < 11 else '<i></i>' for i in range(14))}</div></div></div><span class="mono-s acc">Option 3</span><h3>Ready by</h3></article></div>
<div class="mt">{decision('ready by, because it asks the one thing residents know: when they leave.')}</div>'''), 'sec--alt', 'three'))

# Chapter 2
out.append(chapter('02', 'A queue that', 'asks first', 'sec--green', 'ch2', 'dev-ch2.png'))
out.append(sec(wrap(f'''{head('THE FLOW', 'From a full building to your turn')}{screens([('app-nobays', 'No bays free'), ('app-queue', 'In the queue'), ('app-turn', 'Your turn'), ('app-booked', 'Booked')])}'''), 'sec--alt', 'flow2'))
out.append(sec(wrap(anno('hi-turn.png', 'The Your turn screen with a ten-minute timer', ['home stays<br>underneath', 'a timer you can<br>read from the door', 'the rule, in<br>one line'], ['your turn, said<br>plainly first', 'pass without<br>any guilt'])), 'sec--grid', 'annot2'))
out.append(dec('IN THE QUEUE', 'No fake estimates, just <span class="hl">your place in line</span>', 'Position is certain. A guessed wait time is not.', 'show position and hold a bay for 10 minutes, so offers stay fair when nobody can predict a finish.', 'dec2.png', 'The queue screen showing your place in line'))
out.append(sec(wrap(f'''{head('REJECTED FLOW 1/1', 'Auto-assigning a bay at 02:00 <span class="hl">wastes it</span>')}
<div class="rej3"><article class="card"><span class="mono-s">Step 1</span><div class="notif"><small>VoltNook · now</small><b>Bay 06 assigned to you</b></div><p class="big">02:04</p><p class="note" style="font-size:var(--fs-body)">Bay 06 assigned to you</p></article>
<article class="card"><span class="mono-s">Step 2</span><p class="zzz" aria-hidden="true">zzz</p><p class="big">02:04</p><p class="note" style="font-size:var(--fs-body)">The resident is asleep</p></article>
<article class="card"><span class="mono-s">Step 3</span><div class="bay"><b>Bay 06</b><small>empty · 5 h</small></div><p class="big">07:00</p><p class="note" style="font-size:var(--fs-body)">Bay 06 sat empty all night</p></article></div>
<div class="mt">{decision('ask first, because a bay given to someone asleep is a bay wasted.')}</div>'''), 'sec--alt', 'rejected'))

# Chapter 3
out.append(chapter('03', 'When a bay', 'fails at 2 am', '', 'ch3'))
out.append(sec(wrap(f'''{head('THE FLOW', 'From a running session to a safe move')}{screens([('app-live', 'Charging'), ('app-extend', 'Extend, blocked'), ('app-fault', 'Bay fault'), ('app-booked', 'Moved, booked'), ('app-done', 'Session done')])}'''), 'sec--alt', 'flow3'))
out.append(sec(f'<figure class="photo" style="border-radius:0">{img("mock-live.jpg", "A phone showing a live charging session", 1800, 1200)}</figure>', 'fullimg', 'mock3'))
out.append(sec(wrap(anno('hi-fault.png', 'The Bay fault screen offering the nearest bay', ['never counted as<br>a no-show', 'building management<br>is told for you'], ['says what happened,<br>in plain words', 'the nearest bay<br>that fits your car'])), 'sec--grid', 'annot3'))
out.append(dec('RELEASE', 'A bay frees when the cable is out, <span class="hl">not when you tap</span>', 'Full, still parked sits between charging and free.', 'wait for the charger, so the next neighbour never finds a blocked bay.', 'dec3.png', 'The session done screen with the full, still parked status'))

# app flow
parts = [('01', 'Find and book', [('app-home', 'Home'), ('app-bays', 'Bays on B1'), ('app-bay04', 'Bay 04'), ('app-pick', 'Pick a time'), ('app-review', 'Review')]),
         ('02', 'After booking', [('app-taken', 'Slot just taken'), ('app-booked', 'Booked'), ('app-details', 'Booking details'), ('app-cancel', 'Cancel')]),
         ('03', 'Charge', [('app-start', 'Start at the bay'), ('app-live', 'Live session'), ('app-extend', 'Extend, blocked'), ('app-done', 'Session done')]),
         ('04', 'No bay free', [('app-nobays', 'No bays free'), ('app-queue', 'In the queue'), ('app-turn', 'Your turn'), ('app-expired', 'Offer expired')]),
         ('05', 'Faults and you', [('app-fault', 'Bay fault'), ('app-activity', 'Activity'), ('app-profile', 'Profile')])]
out.append(sec(wrap(f'''<div class="head"><p class="eyebrow">THE APP FLOW</p><h2 class="h1" style="max-width:20ch;font-size:var(--fs-chapter)">One resident, start to end: twenty screens in five parts</h2><p class="lead" style="max-width:56ch">Each part follows the same evening for Arjun and Bay 04. Edge cases sit where they happen.</p></div>
<div class="parts">{''.join(f'<div class="part"><h3><b>{n}</b>{t}</h3>{screens(s, len(s))}</div>' for n, t, s in parts)}</div>'''), 'sec--alt', 'appflow'))

# watch
out.append(sec(wrap(f'''<div class="watch"><figure class="photo">{img("watch.jpg", "An Apple Watch showing Charging at 64 percent for Bay 04, ready by 07:00", 1800, 1350)}</figure><div class="head"><p class="eyebrow">ON THE WRIST</p><h2 class="h1">A glance at 2 am, <span class="hl">no phone needed</span></h2></div></div>'''), '', 'watch'))

# every status
ic = lambda p: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
stat = [('s-av', 'Available', 'Book now', ic('<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>')), ('s-ch', 'Charging', 'Free at 23:30', ic('<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>')), ('s-re', 'Reserved', 'From 22:00', ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')), ('s-fu', 'Full, still parked', 'Move by 07:15', ic('<rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 17v2M18 17v2"/>')), ('s-un', 'Unavailable', 'Fault, moved you', ic('<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>'))]
out.append(sec(wrap(f'''{head('EVERY STATUS', 'Each status says what <span class="hl">happens next</span>')}
<div class="stat5">{''.join(f'<article class="card {c}">{i}<h3>{t}</h3><p>{d}</p></article>' for c, t, d, i in stat)}</div>
<p class="note mt" style="font-size:var(--fs-body)">Every status pairs an icon with a word, never colour alone.</p>'''), 'sec--alt', 'status'))

# the end
out.append(sec(wrap('''<div class="finis"><p class="heart" aria-hidden="true">♥</p><h2 class="end__title">The <span class="hl">End</span></h2><p class="wm">voltnook</p><p>Self-initiated concept. Screens use sample data; people, buildings and prices are illustrative. Research from IEA, Energy Innovation, Harvard Salata Institute and public news coverage; usability results pending.</p></div>'''), '', 'end'))

nav = [('overview', 'Overview'), ('ch1', 'Ready by'), ('ch2', 'Queue'), ('ch3', 'Faults'), ('appflow', 'App flow')]
open('/Users/adil/adil-portfolio-site/works/voltnook.html', 'w').write(page(
    title='VoltNook: fair EV charging for shared apartment bays | Abdul Adil',
    desc='Case study: a self-initiated app for booking shared EV charging bays in apartment buildings, designed around a finish time instead of time slots.',
    slug='voltnook', accent_vars='--accent:#00df81;--accent-soft:#2cc295', body=''.join(out), nav=nav, dark_top=True,
    css=['/assets/css/ws-scale.css', '/assets/css/voltnook.css'], body_class='ws',
    next_card={'href': '/works/medovia', 'img': IMG + 'next-cover.jpg', 'name': 'Medovia', 'og': '/assets/img/voltnook/hero.jpg'}))
print('ok', sum(len(x) for x in out) // 1024, 'KB')
