# Abdul Adil T P, portfolio

Hand-coded static site for uxadil.com (GitHub Pages). No build step.

- `index.html` is the homepage, built to match the Framer homepage.
- `assets/css/style.css` has all styles. Fonts (Inter Tight, Inter Display, DM Mono, Caveat) are in `assets/fonts/`.
- `assets/js/main.js` runs the clock, ruler, section fades and logo marquee. The hero animation is `assets/lottie/hero.json`, played by `assets/js/vendor/lottie_canvas.min.js` (lottie-web 5.13.0, MIT).
- `CNAME` keeps the custom domain. Do not delete it.
- Case study pages (`works/*.html`) are not rebuilt yet, so the four Work cards link to pages that do not exist.

Preview locally: `python3 -m http.server 8000`, then open http://localhost:8000 (the hero animation needs a server, not a file:// URL).
