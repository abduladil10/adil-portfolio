# Abdul Adil T P, portfolio

Hand-coded static site for uxadil.com (GitHub Pages). No build step.

- `index.html` is the homepage, built to match the Framer homepage.
- `assets/css/style.css` has all styles. Fonts (Inter Tight, Inter Display, DM Mono, Caveat) are in `assets/fonts/`.
- `assets/js/main.js` runs the intro (typed words, then slides up, once per visit), clock, ruler, hero animation, section fades and logo marquee.
- `assets/js/lanyard.js` is the ID card: spring physics ported from the Framer homepage (drops in, swings, can be dragged and thrown, tilts to the mouse). The hero animation is `assets/lottie/hero.json`, played by `assets/js/vendor/lottie_canvas.min.js` (lottie-web 5.13.0, MIT).
- `CNAME` keeps the custom domain. Do not delete it.
- Case study pages (`works/*.html`) are not rebuilt yet, so the four Work cards link to pages that do not exist.

Preview locally: `python3 -m http.server 8000`, then open http://localhost:8000 (the hero animation needs a server, not a file:// URL).
