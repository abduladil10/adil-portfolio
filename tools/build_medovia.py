#!/usr/bin/env python3
"""Builds works/medovia.html: hand-written semantic HTML + CSS.
Photos and device mockups are images (exported from the Figma file); everything else is markup."""
import sys
sys.path.insert(0, '/Users/adil/adil-portfolio-site/tools')
from lib import *

IMG = '/assets/img/medovia/'
ARW = '<svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 20C14 20 26 14 36 4M29 3l8 0-1 8"/></svg>'

def sec(inner, cls='', id_='', label=None, style=''):
    i = f' id="{id_}"' if id_ else ''
    l = f' aria-label="{label}"' if label else ''
    st = f' style="{style}"' if style else ''
    return f'<section class="sec {cls}"{i}{l}{st}>{inner}</section>\n'
def wrap(x, c=''): return f'<div class="wrap {c}">{x}</div>'
def head(eb, t, lead='', center=False, lead_cls=''):
    c = ' head--center' if center else ''
    ld = f'<p class="lead {lead_cls}">{lead}</p>' if lead else ''
    return f'<div class="head{c}"><p class="eyebrow">{eb}</p><h2 class="h1">{t}</h2>{ld}</div>'
def decision(t): return f'<p class="decision"><b>Decision:</b> {t}</p>'
def hand(t, cls='', arrow=False): return f'<p class="hand {cls}">{t}{ARW if arrow else ""}</p>'
def quote(tag, text, who, cls='', acc=False):
    tg = f'<span class="quote__tag">{tag}</span>' if tag else ''
    return f'<figure class="quote {cls}{" quote--acc" if acc else ""}">{tg}<q>{text}</q><cite>{who}</cite></figure>'
def dev(name, w=22, alt='', cls=''):
    return f'<img class="dev {cls}" src="{IMG}dev-{name}.png" style="--w:{w}rem" alt="{alt}" width="760" loading="lazy">'

out = []

# B01 hero
out.append(sec(wrap(f'''<p class="eyebrow" data-ticker="Self-initiated concept, 2026|Foldable, phone and web|Research to UI">Self-initiated concept, 2026</p>
<h1 class="hero__title">Building <span class="hl">Medovia</span>: exam prep for doctors who study between shifts</h1>
<dl class="meta"><div><dt>ROLE</dt><dd>Product designer</dd></div><div><dt>SCOPE</dt><dd>Research to UI</dd></div><div><dt>PLATFORMS</dt><dd>Foldable, phone, web</dd></div><div><dt>TYPE</dt><dd class="hl">Self-initiated, 2026</dd></div></dl>
<figure class="photo"><img src="{IMG}hero.jpg" alt="Two hands holding a foldable phone showing a Medovia question about the heart" width="1800" height="1092" fetchpriority="high"></figure>'''), 'hero', 'overview', 'Overview'))

# B02 in short
rows = [('PROBLEM', 'Doctors in the UAE prepare for long, timed licensing exams in the gaps between shifts.', ''),
        ('WHAT I DESIGNED', 'A learning app that covers the DHA syllabus topic by topic, saves your place, and puts the reason on the option you picked.', ''),
        ('KEY DECISION', 'Short sessions that remember, over full mock exams.', 'key'),
        ('WHAT I WOULD MEASURE', 'Questions finished per session, and mistakes revisited within a week.', ''),
        ('HOW I CHECKED IT', 'Interviews with three GPs. A five-person prototype test is planned.', '')]
out.append(sec(wrap(f'''<p class="eyebrow">IN SHORT</p><dl class="kv card" style="margin-top:1.25rem;padding-block:.5rem">{''.join(f'<div class="{c}"><dt>{a}</dt><dd>{b}</dd></div>' for a, b, c in rows)}</dl>'''), 'sec--grid', 'short'))

# B03 index
out.append(sec(wrap(f'''<h2 class="h1" style="text-align:center;margin-bottom:clamp(1.5rem,4vw,3rem)">In this case study we’ll see:</h2>
<div class="rows"><a class="row" href="#ch1" style="text-decoration:none">The question screen</a><a class="row" href="#ch2" style="text-decoration:none">Today and revision</a><a class="row" href="#ch3" style="text-decoration:none">Ask without leaving</a></div>
<div style="display:flex;justify-content:center;margin-top:1.25rem">{hand('the newest part,<br>still a proposal', 'hand--ink', True)}</div>'''), 'sec--yellow', 'index'))

# B04 the exam
out.append(sec(wrap(f'''<div class="exam"><div><p class="eyebrow">THE EXAM</p><h2 class="h1" style="margin-top:.75rem">Long, timed and in English</h2>
<div class="stats"><div><b>150</b><span>MCQs in one DHA GP sitting</span></div><div><b>3 h</b><span>including check-in</span></div><div><b>72 s</b><span>a question, at most</span></div></div>
<p class="note" style="margin-top:2rem">Sources: DHA CBT Guideline, Unified PQR 2025</p></div>
<div class="exam__cards">
{quote('3 stars · App Store', 'very difficult for us who are working full time and prepare for the exam whenever we get time; during breaks, public transport etc.', 'Pastest · India · Jan 2026', 'quote--tilt-r')}
{quote('1 star · App Store', 'for wrong options it just says that answer is right', 'Pastest · India · Jan 2026', 'quote--tilt-l')}
{quote('1 star · App Store', 'If you have to see a patient and minimize the app then attempt to resume your block, it will allow you to keep answering questions BUT WILL CRASH', 'UWorld · US · Dec 2024', 'quote--tilt-r')}
{hand('real reviews,<br>not my guesses', '', False)}</div></div>'''), 'sec--cream', 'exam'))

# B05 about
out.append(sec(wrap(f'''<div class="about"><div><p class="eyebrow">ABOUT MEDOVIA</p><h2 class="h1" style="margin-top:.75rem">Medovia helps doctors learn the UAE licensing syllabus, <span style="color:var(--muted)">one practice question at a time.</span></h2>
<div class="card trio"><div><b>3</b><span>licensing authorities</span></div><div><b>12</b><span>topic domains in the DHA syllabus</span></div><div><b>EN</b><span>English only, like the exam</span></div></div></div>
<img src="{IMG}tablet.png" alt="A tablet showing a wrong answer with the reason on the option picked" width="855" height="1116" loading="lazy"></div>'''), 'sec--grid', 'about'))

# B06 reviews
src_cards = ''.join(f'<g transform="translate({10 + (i % 2) * 70 + hash01(i, 4) * 40:.0f} {10 + i * 34 + hash01(i, 6) * 10:.0f}) rotate({(hash01(i, 8) - .5) * 10:.0f})"><rect width="92" height="46" rx="6" fill="#fff" stroke="#e2ddd2"/><rect x="8" y="9" width="30" height="4" rx="2" fill="#d8d3c7"/><rect x="8" y="19" width="70" height="3.5" rx="1.7" fill="#e6e2da"/><rect x="8" y="27" width="55" height="3.5" rx="1.7" fill="#e6e2da"/></g>' for i in range(10))
funnel_svg = f'''<svg viewBox="0 0 200 360" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><defs><linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#ffd43b" stop-opacity="0"/><stop offset="1" stop-color="#ffd43b" stop-opacity=".7"/></linearGradient></defs>{src_cards}<path d="M120 40C150 90 150 140 168 180C150 220 150 270 120 320Z" fill="url(#gl)"/><rect x="164" y="30" width="7" height="300" rx="3.5" fill="#ffd43b"/></svg>'''
revs = [('01 LOSES MY PLACE', 'An interruption ends the session, and sometimes the progress.', ('1 star · App Store', 'If you have to see a patient and minimize the app then attempt to resume your block, it will allow you to keep answering questions BUT WILL CRASH', 'UWorld · US · Dec 2024')),
        ('02 NO REASON FOR WRONG OPTIONS', 'Apps confirm the right answer and stop there.', ('1 star · App Store', 'for wrong options it just says that answer is right', 'Pastest · India · Jan 2026')),
        ('03 CONTENT I CAN’T TRUST', 'Gulf sets often come from recalled questions, with no source or date.', None),
        ('04 STUDY TIME IN SCRAPS', 'People study in breaks and on public transport, not at a desk.', ('3 stars · App Store', 'very difficult for us who are working full time and prepare for the exam whenever we get time; during breaks, public transport etc.', 'Pastest · India · Jan 2026'))]
out.append(sec(wrap(f'''{head('WHAT THE REVIEWS SAID', 'Four complaints kept coming back, across every app', 'App Store listings, reviews and vendor sites, 2024 to 2026.')}
<div class="rev"><div class="rev__src">{funnel_svg}</div><div class="rev__list">
{''.join(f'<article class="card rev__item"><div><h3>{t}</h3><p>{d}</p></div>{quote(*q[:1], q[1], q[2]) if q else ""}</article>' for t, d, q in revs)}</div></div>
<div style="margin-top:1.5rem">{hand('real reviews,<br>sorted by what hurt')}</div>'''), 'sec--tint', 'reviews'))

# B07 what I heard
heard = [('A reason on every option is worth a longer screen.', 'Held', 'v-held', 'I think understanding why the remaining options are incorrect is equally important.', 'P2 · GP, passed DHA', ''),
         ('Losing your place hurts more than lacking a timed mock.', 'Partly', 'v-partly', 'Knowing the answer and answering within the given time are two different things.', 'P2 · GP, passed DHA', 'Neither doctor still preparing had a full-length mock routine yet. The doctor who passed started mocks once the syllabus was covered.'),
         ('Listening helps with long English cases.', 'Wrong', 'v-wrong', 'The challenge wasn’t really the language. It was identifying the important information in the case.', 'P2 · GP, passed DHA', 'None of the three used audio regularly. Two saw it as an extra, for travel or revision.')]
out.append(sec(wrap(f'''{head('WHAT I HEARD', 'I asked three doctors. <span class="hl">One of my guesses was wrong.</span>', 'Three GPs, 20 minutes each: two preparing for DHA, one who passed.')}
<ul class="who"><li>P1 · GP, preparing, working in India · Oct 2026</li><li>P2 · GP, passed DHA, working in Dubai · Oct 2026</li><li>P3 · GP, preparing, not working, Saudi Arabia · Oct 2026</li></ul>
<div class="heard">{''.join(f'<article><span class="mono">I ASSUMED</span><h3>{a}</h3><p class="verdict"><span class="mono">VERDICT</span><b class="{vc}">{v}</b></p><blockquote>“{q}”<small>{w}</small></blockquote>{f"<p class=after>{n}</p>" if n else ""}</article>' for a, v, vc, q, w, n in heard)}</div>
<div style="display:flex;justify-content:flex-end;margin-top:1.25rem">{hand('the wrong guess<br>taught me the most')}</div>'''), 'sec--dark', 'heard'))

# B08 three more things
out.append(sec(wrap(f'''<p class="eyebrow">THREE MORE THINGS I HEARD</p>
<div class="cols cols--3 mt">{quote('Mistakes fade', 'I solve a lot of questions, but after a few days, I forget some of them.', 'P1 · GP, preparing, working in India', 'quote--tilt-l', True)}{quote('Too many sources', 'Sometimes I have too many resources and don’t know which topic to focus on next.', 'P3 · GP, preparing, not working, Saudi Arabia', 'quote--tilt-r', True)}<figure class="quote quote--acc"><span class="quote__tag">AI, but checked</span><p style="margin-top:.55rem">All three use ChatGPT to explain concepts, and all three cross-check it.</p><q style="margin-top:.9rem">Sometimes AI gives an answer confidently even when the information needs checking.</q><cite>P2 · GP, passed DHA, working in Dubai</cite></figure></div>
<div class="mt">{hand('every one of these<br>is a screen in chapter 2 or 3')}</div>'''), 'sec--grid', 'more'))

# B09 between shifts
out.append(sec(wrap(f'''<h2 class="h1" style="max-width:20ch;margin-bottom:clamp(1.5rem,4vw,3rem)">The study time is real. It just comes in pieces.</h2>
<div class="persona-row"><div><figure class="persona-card"><img src="{IMG}persona.jpg" alt="A doctor on a phone call, illustrative" width="660" height="900" loading="lazy"></figure>
<dl class="facts"><div><dt>Preparing for</dt><dd>DHA GP licensing</dd></div><div><dt>Studies</dt><dd>On a phone, after shifts and on weekends</dd></div><div><dt>Biggest worry</dt><dd>Forgetting the questions she got wrong</dd></div></dl></div>
<div class="card tl"><div><h4>Weekday</h4><div class="tl__bar"><i style="--l:8%;--w:12%"></i><i style="--l:42%;--w:10%"></i><em style="--l:44%"></em><i style="--l:68%;--w:20%"></i></div>
<ul><li><b>Lunch break</b><span>A few questions, place saved</span></li><li><b>Unexpected duty</b><span>Stops mid-case, nothing lost</span></li><li><b>Evening, after the hospital</b><span>30 to 40 minutes, back on the same question</span></li></ul></div>
<div><h4>Weekend</h4><div class="tl__bar"><i style="--l:6%;--w:62%"></i></div><ul><li><b>Weekend</b><span>Revision that is due, then a longer set</span></li></ul></div>
<p class="legend"><span><i></i>Shift</span><span><i class="y"></i>Study window</span><span><i class="r"></i>Pulled away</span></p>
{hand('windows the doctors<br>actually described', '', True)}</div></div>
<div class="band" style="background-image:url({IMG}doctor.jpg)"><div><p class="mono">WHO IT IS FOR</p><h3>Ananya</h3><small>GP · a composite of the interviews</small></div><div><p class="mono">NOT EVERYONE STUDIES IN SCRAPS</p><p>P3 isn’t working and studies 3 to 4 hours at home, yet still finds it hard to know what to study next.</p><p>More time didn’t mean more structure, so Today picks the next step for you.</p></div></div>'''), '', 'shifts'))

# B10 objective
out.append(sec(wrap(f'''<div style="max-width:46rem"><p class="eyebrow">OBJECTIVE</p><h2 class="h1" style="margin-top:.75rem">Help a working doctor finish one question properly, in whatever time they have</h2>
<p class="eyebrow" style="margin-top:clamp(2rem,5vw,4rem)">WHAT I WOULD MEASURE</p><h2 class="h2" style="margin-top:.75rem;font-size:var(--fs-h3)">Questions finished per session, and mistakes revisited within a week</h2></div>'''), 'sec--photo', 'objective', style=f'background-image:url({IMG}objective-bg.jpg);--shade:.8'))

# B11 why another prep app
cmp_rows = [('Follows the UAE syllabus', 'No', 'Yes', 'Yes, topic by topic'), ('Where the content comes from', 'Expert-written, not UAE-specific', 'Often recalled exam questions', 'Original, sourced and dated'), ('A reason for every option', 'Yes', 'Some', 'Yes'), ('Questions read aloud', 'Library only', 'No', 'Yes'), ('Keeps your place', 'Reviews say no', 'PDFs', 'Yes, offline too')]
heart = f'<figure class="sticker" aria-hidden="true"><img src="{IMG}persona.jpg" alt="" style="display:none"><span class="hand">every picture explains</span></figure>'
out.append(sec(wrap(f'''{head('WHY ANOTHER PREP APP?', 'Each piece exists somewhere. <span style="color:var(--muted)">The combination doesn’t, in this review.</span>')}
<table class="cmp"><thead><tr><th></th><th>Global QBanks</th><th>Gulf prep</th><th class="us">Medovia</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td data-l="Global QBanks">{b}</td><td data-l="Gulf prep">{c}</td><td class="us" data-l="Medovia">{d}</td></tr>' for a, b, c, d in cmp_rows)}</tbody></table>
<p class="note" style="margin-top:1.25rem">From App Store listings, reviews and vendor sites, 2024 to 2026. UWorld and AMBOSS as global; Neelim, Medical MCQ 4 All and recall sets as Gulf.</p>
<div class="split split--wide mt" style="align-items:end"><div>{hand('a doctor asked for<br>the positioning rule', '', True)}</div>{quote('Interview · P3', 'I would feel more comfortable using a platform that explains its content sources and clearly mentions that the questions are for practice rather than claiming they are actual exam questions.', 'P3 · GP, preparing, not working, Saudi Arabia · Oct 2026', 'quote--tilt-r')}</div>'''), 'sec--tint sec--grid', 'why'))

# B12 challenges
ch = [('PROBLEM 01', 'Long cases hide what the question is really asking', 'Kept listening as an extra, at a speed you control, for travel and revision'), ('PROBLEM 02', 'Apps skip why the other options are wrong', 'Gave every option one short line, after the concept'), ('PROBLEM 03', 'A patient walks in and the app loses your place', 'Saved every answer on the phone and reopen on the same question')]
out.append(sec(wrap(f'''<p class="eyebrow">CHALLENGES</p><h2 class="h1" style="margin-top:.75rem">Three things that made this harder than it looks</h2>
<div class="glass3">{''.join(f'<article><span class="mono">{a}</span><p>{b}</p><span class="mono acc" style="margin-top:1.25rem">SO I</span><p>{c}</p></article>' for a, b, c in ch)}</div>'''), 'sec--photo', 'challenges', style=f'background-image:url({IMG}challenges-bg.jpg);--shade:.55'))

# B13 hypothesis
out.append(sec(wrap(f'''<p class="eyebrow" style="text-align:center">FEATURE HYPOTHESIS</p><h2 class="h1" style="text-align:center;max-width:22ch;margin:.75rem auto 0">For a doctor with ten minutes, one explained question beats ten bare ones.</h2>
<div class="hyp"><div class="hyp__a"><h3>Answer: C.</h3><ul><li>Recall PDF</li><li>Answer key only</li></ul></div><div class="hyp__b"><p>The RCA feeds the inferior wall, so B is wrong here.</p><span>Medovia · every option</span></div></div>
<div style="display:flex;justify-content:flex-end;margin-top:1.25rem">{hand('the reason sits on<br>the option you picked', '', True)}</div>'''), 'sec--dark', 'hypothesis'))

# B14 product strategy
out.append(sec(wrap(f'''<div class="split split--top"><div>{head('PRODUCT STRATEGY', 'A full mock exam, or short sessions that remember?', 'Losing your place is the loudest complaint about the leading apps.')}{decision('I chose approach 2, short sessions that save your place.')}</div>
<div class="mini"><figure><div class="ph"><small>9:41</small><span>150 questions</span><span class="t">Timer 3:00:00</span><span>Question 1 of 150</span></div>Approach 1</figure>
<figure><div class="ph"><small>9:41</small><span class="y">Continue · 3 of 10</span><span class="t">6 due for revision</span><span class="t">Quick review</span><span>Your progress</span></div>Approach 2 <span class="tick" aria-label="chosen">✓</span></figure></div></div>
<figure class="photo mt"><img src="{IMG}desk.jpg" alt="A tablet on a stand on a wooden desk showing the explained answer screen" width="1800" height="1246" loading="lazy"></figure>'''), '', 'strategy'))

# B15 the clock
out.append(dsplit := sec(f'''<div class="dsplit"><div class="dsplit__copy"><p class="eyebrow">EXAM PACE · PROPOSED</p><h2 class="h1">The clock is there whenever you want it</h2><p class="lead">Learning stays untimed. Timed sets at 72 seconds a question, and full 150-question mocks, are always one tap away.</p>{decision('Made timing a choice, never a gate, because the doctors started the clock at different points in their preparation.')}{hand('two of three<br>hadn’t started the clock yet')}</div>
<div class="dsplit__panel dsplit__panel--yellow">{dev('S07t', 17, 'The start session sheet with a timer toggle and a full mock option')}</div></div>''', 'sec--flush', 'clock'))

# B16 red routes
out.append(sec(wrap(f'''{head('RED ROUTES', 'Two routes that had to work, every single time')}
<div class="routes"><div style="display:grid;gap:var(--gap)">
<div class="route"><h3>Route 1 · Study</h3><div class="flow"><span>Open</span><i>→</i><span>Continue</span><i>→</i><span>Answer</span><i>→</i><span>Read the why</span></div>
<dl class="modes"><div><dt>Focus</dt><dd>One question at a time, with voice, pictures and the reason on your pick. Best for learning a topic.</dd></div><div><dt>Quick review</dt><dd>Scroll the whole set and reveal answers when you want. Best for a fast pass before the exam.</dd></div></dl></div>
<div class="route"><h3>Route 2 · Resume</h3><div class="flow"><span>Pulled away</span><i>→</i><span>Come back</span><i>→</i><span>Same question</span><i>→</i><span>Keep going</span></div></div>
<p class="lead">Every other feature was judged by one test: does it slow these down?</p>{hand('if these break,<br>nothing else matters')}</div>
<div class="devrow" style="--n:1">{'<figure>'+dev('S08', 15, 'Focus mode on a phone')+'<span class="hand hand--ink">Focus</span></figure>'}</div></div>
<div class="mt">{hand('near the exam, people asked for<br>fast revision of weak spots', 'hand--acc')}</div>'''), 'sec--tint sec--grid', 'routes'))

# B17 structure
out.append(sec(wrap(f'''{head('STRUCTURE', 'Three tabs, one job each, and the question above them')}
<div class="diag"><div class="diag__top"><div><span class="mono">LAYER ABOVE</span><h3 style="margin-top:.5rem">Question screen</h3></div><div class="diag__in"><span class="mono">INSIDE THE QUESTION</span><div><b>Ask</b><em>PROPOSED</em></div></div></div>
<div class="diag__tabs"><div><span class="mono">TABS</span><b>Today</b><span>what is next</span></div><div><span class="mono" aria-hidden="true">&nbsp;</span><b>Revision</b><span>what you got wrong</span></div><div><span class="mono" aria-hidden="true">&nbsp;</span><b>Progress</b><span>where to look next</span></div><div><span class="mono" aria-hidden="true">&nbsp;</span><b style="color:#6c6d72">Chat tab</b></div></div></div>
<div style="display:flex;justify-content:flex-end;margin-top:1rem">{hand('chat was a tab once,<br>see chapter 3')}</div><div class="mt">{decision('Kept studying on one screen, so no tab ever pulls you out of a case.')}</div>'''), 'sec--dark', 'structure'))

# chapters
def chapter(n, l1, l2, tone, id_, extra='', style=''):
    return sec(wrap(f'''<p class="chapter__n" aria-hidden="true">{n}</p><span class="eyebrow">CHAPTER {int(n)}</span><h2 class="chapter__title">{l1} <span class="hl">{l2}</span></h2>'''), f'chapter {tone}', id_, style=style)
out.append(chapter('01', 'Designing the', 'question screen', 'sec--grid', 'ch1'))

# B18 annotated question screen
out.append(sec(wrap(f'''<div class="anno"><div class="anno__col anno__col--l">{hand('the picture stays neutral<br>until you answer', '', True)}{hand('your pick, with<br>its own reason', '', True)}</div>{dev('S12', 21, 'The question screen after a wrong answer: your pick, the answer and the reason')}<div class="anno__col">{hand('the why, read in<br>the same voice', '', True)}{hand('mistakes file<br>themselves')}</div></div>'''), 'sec--grid', 'qscreen'))

# decision splits
def dsplit(eb, title, lead, dec, devname, alt, id_, dark=False, extra=''):
    return sec(f'''<div class="dsplit"><div class="dsplit__copy"><p class="eyebrow">{eb}</p><h2 class="h1">{title}</h2><p class="lead">{lead}</p>{decision(dec)}{extra}</div><div class="dsplit__panel dsplit__panel--yellow">{dev(devname, 17, alt)}</div></div>''', 'sec--flush', id_)
out.append(dsplit('QUESTION SCREEN', 'Designed so the reason lands where your eye already is', 'Your pick carries its own line. Then the answer. Then every other option, one line each.', 'Concept first, then one line per option. Reviews punish both missing and crowded explanations.', 'S13', 'The answer screen with one line of reasoning under each option', 'reason'))

# B20 three ways (dark)
def opts(kind):
    if kind == 1: return '<div class="o">A<i></i></div><div class="o">B<i></i></div><div class="o">C<i></i></div><div class="o">D<i></i></div><div class="btn">Answers at the end</div>'
    if kind == 2: return '<div class="o">A<i></i></div><div class="o bad">B<i></i></div><div class="o">C<i></i></div><div class="o">D<i></i></div><div class="btn btn--ghost">See explanation →</div>'
    return '<div class="o bad">B<span><i></i><i></i></span></div><div class="o ok">C<span><i></i><i></i></span></div><div class="o">A<span><i></i><i></i></span></div><div class="o">D<span><i></i><i></i></span></div>'
ways = [('1. Answer key at the end', 'Fast, but the why arrives too late to stick.', 1), ('2. A separate explanation screen', 'Every reason costs a tap and your place.', 2), ('3. The reason on the option', 'Read the case once. The why sits where you looked.', 3)]
out.append(sec(wrap(f'''<div class="ways">{''.join(f'<article><div class="opts" aria-hidden="true">{opts(k)}</div><h3>{t}</h3><p>{d}</p></article>' for t, d, k in ways)}</div><div class="mt">{decision('Kept the reason on the option you picked, so the eye never leaves the question.')}</div>'''), 'sec--dark', 'ways'))

# chapter 2 (yellow, hand mockup)
out.append(sec(wrap(f'''<div class="chapter--split"><div><p class="chapter__n" aria-hidden="true" style="font-size:clamp(4rem,2rem+8vw,8rem)">02</p><span class="eyebrow">CHAPTER 2</span><h2 class="chapter__title">Designing Today <span class="hl">and Revision</span></h2></div><img src="{IMG}hand.png" alt="A hand holding a phone showing the Today screen" width="941" height="960" loading="lazy"></div>'''), 'chapter sec--yellow', 'ch2'))

# B21 today annotated
out.append(sec(wrap(f'''<div class="anno"><div class="anno__col anno__col--l">{hand('one goal,<br>not a feed', '', True)}{hand('mistakes come back,<br>spaced over days', '', True)}</div>{dev('S04', 21, 'The Today screen with a goal card, a due-for-revision card and a recommendation')}<div class="anno__col">{hand('back on the exact<br>question you left')}{hand('two minutes?<br>a quick pass instead')}{hand('bookmarks never<br>become homework')}</div></div>'''), 'sec--grid', 'today'))

# B22 resume flow
out.append(sec(wrap(f'''<p class="eyebrow">RED ROUTE 2 · FLOW</p><h2 class="h1" style="margin:.75rem 0 clamp(1.5rem,4vw,3rem)">A patient walks in. The question waits.</h2>
<div class="devrow">{''.join(f'<figure>{dev(d, 13, alt)}<figcaption>{c}</figcaption>{hand(n)}</figure>' for d, alt, c, n in [('S08p', 'The question screen while the voice is playing', '1 · Mid-question, listening', 'halfway through<br>the case'), ('LK', 'A locked phone showing 10:14', '2 · Phone locked, app closed', 'a patient<br>walks in'), ('S08o', 'The question screen offline with answers saved on the phone', '3 · No signal on the ward', 'the answer is already<br>saved on the phone'), ('S08b', 'The question screen back on question 3 with the voice resuming', '4 · Continue · question 3 of 10', 'same question,<br>the voice picks up mid-sentence')])}</div>
<div class="mt">{decision('Saved each answer on the phone the moment it is picked, so a lost signal or a closed app never costs progress.')}</div>'''), 'sec--tint sec--grid', 'resume'))

# B23 confidence check
out.append(dsplit('AFTER EACH SET', 'One tap to say if you were sure', 'Right answers you guessed come back, so “learned” means learned.', 'Asked once per set, not per question, so it never interrupts a case.', 'S14c', 'The “Were you sure?” sheet after a set', 'sure', extra=f'<aside class="card" style="margin-top:.5rem"><p class="mono" style="color:var(--accent)">WHY “GUESSED” IS THE DEFAULT</p><p style="margin-top:.5rem;font-size:var(--fs-small);color:#5e5e63">A wrongly “learned” question disappears and is never seen again, while a wrongly “guessed” one just comes back once in Revision. The safe mistake is the cheap one, and it matches the page’s own rule, “a lucky guess is not learning”.</p></aside>{hand("skipped? it counts<br>as a guess")}'))

# B24 piles
out.append(sec(wrap(f'''<div style="text-align:center;margin-bottom:clamp(1.5rem,4vw,3rem)"><h2 class="h1">Every answer finds its pile</h2><p class="lead" style="margin:.75rem auto 0;max-width:46ch">A one-tap check after each set decides where a question goes next.</p></div>
<div class="piles" style="margin-inline:auto"><article class="pile pile--ok"><h3>Correct and sure</h3><b>7</b><span>Counted as learned</span><p>Learned</p></article><article class="pile pile--warn"><h3>Correct but guessed</h3><b>1</b><span>Comes back in Revision</span><p>Lucky guess</p></article><article class="pile pile--bad"><h3>Incorrect</h3><b>2</b><span>Added to Revision</span><p>Mistake</p></article><article class="pile pile--none"><h3>Bookmarked</h3><b>1</b><span>Saved to revisit, not due</span><p>Saved</p></article></div>
<div class="split mt" style="align-items:center"><div>{hand('a lucky guess is not<br>learning, so it comes back', '', True)}</div>{quote('Interview · P1', 'I solve a lot of questions, but after a few days, I forget some of them.', 'P1 · GP, preparing, working in India · Oct 2026', 'quote--tilt-r')}</div>
<div style="display:flex;justify-content:flex-end;margin-top:1rem">{hand('the piles exist<br>for this')}</div>'''), '', 'piles'))

# B25 design system
ic = lambda p: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
out.append(sec(wrap(f'''<p class="eyebrow">DESIGN SYSTEM</p><h2 class="h1" style="margin:.75rem 0 clamp(1.5rem,4vw,3rem);max-width:16ch">A small system built around four answer states</h2>
<div class="card states"><span class="state state--ok">{ic('<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>')}Correct and sure</span><span class="state state--warn">{ic('<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.4-1 1-1 1.7M12 17h.01"/>')}Correct but guessed</span><span class="state state--bad">{ic('<circle cx="12" cy="12" r="9"/><path d="M9 9l6 6M15 9l-6 6"/>')}Incorrect</span><span class="state state--none">{ic('<path d="M7 4h10v16l-5-3-5 3z"/>')}Saved</span></div>
<div style="display:flex;justify-content:flex-end;margin-top:.75rem">{hand('colour helps,<br>words decide')}</div>
<div class="three"><div><span class="mono">NEVER COLOUR ALONE</span><p>Every state has an icon and a word.</p></div><div><span class="mono">READABLE</span><p>State text passes WCAG AA contrast.</p></div><div><span class="mono">REACHABLE</span><p>Answers and the voice player are full-size touch targets in the thumb zone.</p></div></div>'''), 'sec--tint sec--grid', 'system'))

# B26 three tabs (dark)
out.append(sec(wrap(f'''<div class="devrow devrow--dark" style="--n:3">{''.join(f'<figure>{dev(d, 14, alt)}<figcaption>{t}<small>{s}</small></figcaption></figure>' for d, alt, t, s in [('S04', 'The Today tab', 'Today', 'what is next'), ('S19', 'The Revision tab', 'Revision', 'what you got wrong'), ('S20', 'The Progress tab', 'Progress', 'where to look next')])}</div>
<div class="mt">{decision('Revision keeps mistakes apart from bookmarks, so saved questions never become due.')}</div>'''), 'sec--dark', 'tabs'))

# chapter 3 (photo)
out.append(sec(wrap(f'''<p class="chapter__n" aria-hidden="true">03</p><span class="eyebrow">CHAPTER 3</span><h2 class="chapter__title" style="max-width:12em">Clearing a doubt without leaving the question</h2>'''), 'chapter sec--photo', 'ch3', style=f'background-image:url({IMG}ask-bg.jpg);--shade:.8'))

# B27 ask flow
out.append(sec(wrap(f'''<p class="mono">FLOW · PROPOSED</p><h2 class="sr-only">Ask flow</h2>
<div class="devrow" style="margin-top:clamp(1.5rem,4vw,3rem)">{''.join(f'<figure>{dev(d, 13, alt)}{hand(n)}</figure>' for d, alt, n in [('S08', 'A question on the phone with an Ask button', 'stuck on a term?<br>one tap, no leaving'), ('S08a', 'The Ask sheet explaining the case', 'explains the case,<br>never hints the answer'), ('S12', 'After answering, Ask explains on your pick', 'answer, then the why<br>on your pick'), ('S13a', 'Ask again with a cited source', 'still unsure? ask again,<br>answers cite a source')])}</div>
<div class="split mt"><div></div><p class="note" style="font-size:var(--fs-small)">“ask follow-up questions until I understand the topic” · P3</p></div>'''), 'sec--tint sec--grid', 'askflow'))

# B28 ask decision
out.append(sec(f'''<div class="dsplit"><div class="dsplit__copy"><h2 class="h1">The goal of Ask is to clear a doubt and go back, <span style="color:var(--muted)">mostly.</span></h2><p class="lead">It knows the question you are on, explains terms before you answer, and never gives away the option.</p><p class="lead">All three doctors I spoke to already ask ChatGPT, and all three check what it says.</p>{decision('Answers cite their source, because general AI gets about 1 in 5 licensing questions wrong.')}{hand('labelled as a proposal<br>inside the product too')}</div><div class="dsplit__panel dsplit__panel--yellow">{dev('S08a', 17, 'The Ask sheet')}</div></div>''', 'sec--flush', 'askdecision'))

out.append(dsplit('TRUST · PROPOSED', 'When there is no source, Ask says so', 'A confident wrong answer costs more than “I’m not sure”.', 'No source, no answer, because every doctor I spoke to already double-checks what AI tells them.', 'S13n', 'Ask saying it does not know when it has no source', 'asknone'))

# B30 rejected flow
out.append(sec(wrap(f'''<div class="split split--top"><div>{head('REJECTED FLOW', 'A chat tab was easier to build, and worse to use', 'A doubt meant leaving the question, and the case you were reading.')}{decision('Ask lives inside the question and answers only about that question.')}</div>
<div class="rej"><figure><div class="ph2"><small>9:41</small><div class="b r" style="margin-top:2rem">What is ABPM?</div><div class="b y">It is 24-hour blood pressure…</div><div class="b r" style="margin-top:1rem">Wait, which question was I on?</div><nav aria-hidden="true"><span>Today</span><span>Library</span><b>Chat</b><span>Progress</span></nav></div>Chat as its own tab</figure>
<figure><div class="ph2"><small>9:41</small><div class="q"><b>Question 1 of 10</b><span>Your place was not saved</span></div></div>Back to the question{hand('the place you were in<br>is gone')}</figure></div></div>'''), 'sec--dark', 'rejected'))

# B31 testing
tasks = [('TASK 1', 'Answer a question, then find why your pick was wrong', 'Does the reason land where the eye is?'), ('TASK 2', 'Get interrupted, then continue', 'Does red route 2 hold?'), ('TASK 3', 'Find a question you got right but guessed', 'Do the piles make sense?')]
out.append(sec(wrap(f'''{head('TESTING · PLANNED', 'Five people, three tasks, both red routes', 'A phone prototype for doctors and final-year students, thinking aloud.')}
<div style="display:flex;justify-content:flex-end;margin:-1rem 0 1rem">{hand('results replace this<br>module, good or bad')}</div>
<div class="tasks">{''.join(f'<article><span class="mono">{a}</span><p>{b}</p><small>{c}</small></article>' for a, b, c in tasks)}</div>
<div class="problem"><span class="mono">WHAT COUNTS AS A PROBLEM</span><p>Anything that trips up two or more of the five gets redesigned.</p></div>'''), 'sec--grid', 'testing'))

# B32 looking back
out.append(sec(wrap(f'''<p class="eyebrow">LOOKING BACK</p><h2 class="h1" style="margin:.75rem 0 clamp(1.5rem,4vw,3rem)">What I would check first if this shipped</h2>
<div class="back3"><div><span class="mono">WHAT I LEARNED</span><p>I designed voice for long English cases. The doctors said English wasn’t the problem: finding what the case asks was, and so was the clock. Reviews found the pain. Talking to people showed me which pain was real.</p></div>
<div><span class="mono">WHAT I WOULD MEASURE</span><ul><li>Questions finished per session</li><li>Mistakes revisited within a week</li><li>Guardrail: sessions left mid-question</li></ul></div>
<div><span class="mono">RISKS</span><ul><li>Keeping every source current takes real editorial time.</li><li>An AI that explains medicine has to be right, or say it does not know.</li><li>Short sessions still have to build exam stamina.</li></ul></div></div>'''), 'sec--dark', 'back'))

# B33 end
out.append(sec(wrap(f'''<div class="finis"><h2 class="end__title" style="font-size:var(--fs-chapter)">The End</h2><p>Self-initiated concept, not affiliated with DHA, DOH or MOHAP. Practice questions are original and written to the published syllabus; they are not real exam questions. Screens use sample data; people and names are illustrative. Research from interviews with three GPs, public reviews, official exam documents and published studies. A prototype test is planned.</p></div>'''), 'sec--photo', 'end', style=f'background-image:url({IMG}end-bg.jpg);--shade:.7'))

nav = [('overview', 'Overview'), ('ch1', 'Question screen'), ('ch2', 'Today'), ('ch3', 'Ask'), ('testing', 'Testing')]
open('/Users/adil/adil-portfolio-site/works/medovia.html', 'w').write(page(
    title='Medovia: exam prep for doctors who study between shifts | Abdul Adil',
    desc='Case study: a self-initiated learning app for doctors preparing for the DHA licensing exam, designed around short sessions that remember.',
    slug='medovia', accent_vars='--accent:#9a6700;--accent-soft:#ffd43b;--accent-glow:rgba(255,212,59,.3)',
    body=''.join(out), nav=nav, css=['/assets/css/medovia.css', '/assets/css/ws-scale.css'], body_class='ws',
    next_card={'href': '/works/voltnook', 'img': IMG + 'next-cover.jpg', 'name': 'VoltNook', 'og': '/assets/img/medovia/hero.jpg'}))
print('ok', sum(len(x) for x in out) // 1024, 'KB')
