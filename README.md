# Abdul Adil T P, portfolio

Hand-coded static site for uxadil.com (GitHub Pages). No build step.

- `index.html` is the homepage, built to match the Framer homepage.
- `assets/css/style.css` has all styles. Fonts (Inter Tight, Inter Display, DM Mono, Caveat) are in `assets/fonts/`.
- `assets/js/main.js` runs the intro (typed words, then slides up, once per visit), clock, ruler, hero animation, section fades and logo marquee.
- `assets/js/lanyard.js` is the ID card: spring physics ported from the Framer homepage (drops in, swings, can be dragged and thrown, tilts to the mouse). The hero animation is a transparent 3D video in `assets/hero/` (WebM, MOV for Safari, `-phone` versions for phones, PNG stills as the fallback), run by `startHero` in `main.js`.
- `CNAME` keeps the custom domain. Do not delete it.
- Case study pages (`works/*.html`) are not rebuilt yet, so the four Work cards link to pages that do not exist.

Preview locally: `python3 -m http.server 8000`, then open http://localhost:8000 (the hero animation needs a server, not a file:// URL).

## Case studies

- `works/carbonminus.html` is the first case study, built from the "CarbonMinus · Case study v2 · Flagship" frames in the Figma file `Portfolio Case studies`.
- Styles are layered, in this order: `assets/css/system/tokens.css` (colour, type scale, spacing, radius, shadow), `base.css` (reset and type classes), `layout.css` (container, section, grid, split), `components.css` (card, chip, figure, device, browser, header and footer), then `assets/css/case-study.css` for the section patterns. A new case study reuses all of them and only adds its own content.
- `assets/js/case-study.js` handles the reading progress bar, one fade per section and the before and after slider.
- `works/softwarehunt.html` is the second, a data-led story. It adds a brand theme, `assets/css/themes/softwarehunt.css`, which re-points the system colour tokens at the client's palette, and one more pattern file, `assets/css/case-study-dataviz.css` (viz cards, meters, funnel, orbit, annotated figures, split panels, colour ramps). Charts are live HTML and SVG, product screens are images inside a CSS browser window, and the audit is a real `<table>`.
- `works/medovia.html` is the third, a showcase story: few words, big statements, handwritten notes and real device renders. It adds a warm-paper theme, `assets/css/themes/medovia.css`, and a pattern file, `assets/css/case-study-showcase.css` (brief, review cards, assumption cards, annotated device, flows that become swipeable on phones, wireframes). Table and list content is real HTML, and the plain wireframe phones are CSS.
- `works/voltnook.html` is the fourth, a dark app story: quiet cards, one green, real iPhone renders. It adds a theme, `assets/css/themes/voltnook.css`, and a pattern file, `assets/css/case-study-app.css` (bento, timelines, phone rows that become swipeable on small screens, pickers, status cards). The comparison is a real `<table>`; phone renders have their baked background removed so they sit on any section colour.
- Images live in `assets/img/<project>/`. Every screen, device layer and illustration is its own file. Device mockups are three layers (shadow, bezel, screen), so a screen can be swapped.

## Hamster game page

- `hamstergame/` is the scrolling page for the game "A Home for Pip", live at uxadil.com/hamstergame. It is a finished copy with its own styles, fonts and pictures. Do not edit it here: change it in the `Game-UI` repository (folder `site`), then copy `index.html`, `pip.js`, `fonts` and `media` from there.
