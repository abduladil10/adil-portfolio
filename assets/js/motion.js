/* Shared motion for every page. Plain JavaScript, no libraries.
   1. scroll reveals (fade and rise, grouped, staggered)
   2. typewriter eyebrows with a block-glyph tail, like Watershed's hero ticker
   3. a thin scroll-progress line */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;
  var GLYPHS = '▒▀■░▫▪□▄█▓';

  /* ---------- 1. reveal on scroll ---------- */
  // containers whose children appear one after another
  var GROUPS = '.cols,.screens,.devrow,.pers,.map,.phases,.trio3,.heard,.qcards,.impact,.gal6,.sw6,.steps5,.levels,.glass3,.stat5,.duo,.idea,.piles,.states,.three,.probs,.pages12,.hyp,.vs,.twin,.rej3,.chal,.facts6,.kv2,.kv,.syn,.cg,.dsplit,.dec,.dec2,.split,.about,.exam,.watch,.persona-row,.routes,.routes3,.ways,.ways2,.prob,.anno,.zoom,.bento,.rev__list,.stats,.toc,.toc2,.card-grid,.work,.tools,.exp';

  function markReveals() {
    var secs = d.querySelectorAll('.sec');
    secs.forEach(function (sec) {
      var wrap = sec.querySelector(':scope > .wrap') || sec;
      var blocks = wrap === sec ? Array.prototype.slice.call(sec.children) : Array.prototype.slice.call(wrap.children);
      var idx = 0;
      blocks.forEach(function (b) {
        if (b.matches && b.matches(GROUPS)) {
          Array.prototype.slice.call(b.children).forEach(function (c, i) { tag(c, Math.min(i, 5) * 70); });
        } else {
          tag(b, Math.min(idx, 3) * 60); idx++;
        }
      });
    });
  }
  function tag(el, delay) {
    if (el.classList.contains('rv') || el.classList.contains('is-in')) return;
    el.classList.add('rv'); if (delay) el.style.setProperty('--d', delay + 'ms');
  }

  function observeReveals() {
    var els = d.querySelectorAll('.rv');
    if (!hasIO) { els.forEach(function (e) { e.classList.add('is-in'); }); return; }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.08 });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------- 2. typewriter eyebrows ---------- */
  function buildEyebrow(el) {
    if (el.dataset.tw) return null;
    var text = el.textContent.replace(/\s+/g, ' ').trim();
    if (!text || el.children.length) return null;
    el.dataset.tw = '1';
    var sr = d.createElement('span'); sr.className = 'sr'; sr.textContent = text;
    var tw = d.createElement('span'); tw.className = 'tw'; tw.setAttribute('aria-hidden', 'true');
    var cells = [];
    text.split(' ').forEach(function (word, wi, arr) {
      var w = d.createElement('span'); w.className = 'w';
      Array.from(word).forEach(function (ch) {
        var c = d.createElement('span'); c.className = 'c h'; c.textContent = ch; w.appendChild(c); cells.push(c);
      });
      tw.appendChild(w);
      if (wi < arr.length - 1) tw.appendChild(d.createTextNode(' '));
    });
    el.textContent = ''; el.appendChild(sr); el.appendChild(tw);
    return cells;
  }

  function play(cells, done) {
    var n = cells.length, i = 0, step = n > 28 ? 45 : 70, tail = 3;
    var orig = cells.map(function (c) { return c.textContent; });
    var timer = setInterval(function () {
      for (var k = 0; k < n; k++) {
        var c = cells[k];
        if (k < i) { c.textContent = orig[k]; c.className = 'c'; }
        else if (k < i + tail && orig[k] !== ' ') {
          c.textContent = GLYPHS.charAt(Math.floor(Math.random() * GLYPHS.length)); c.className = 'c g';
        } else { c.className = 'c h'; }
      }
      i++;
      if (i > n) {
        clearInterval(timer);
        cells.forEach(function (c, k) { c.textContent = orig[k]; c.className = 'c'; });
        if (done) done();
      }
    }, step);
  }


  /* rotating hero eyebrow: type a phrase, hold, clear, type the next (Watershed's stat ticker) */
  function startTicker(el) {
    var phrases = (el.getAttribute('data-ticker') || '').split('|').map(function (x) { return x.trim(); }).filter(Boolean);
    if (phrases.length < 2) return;
    var idx = 0;
    function show() {
      var text = phrases[idx % phrases.length]; idx++;
      el.dataset.tw = ''; el.textContent = text;
      var cells = buildEyebrow(el); if (!cells) return;
      play(cells, function () { setTimeout(function () { clear(cells, show); }, 2600); });
    }
    function clear(cells, next) {
      var i = cells.length;
      var t = setInterval(function () { i -= 3; cells.forEach(function (c, k) { if (k >= i) c.className = 'c h'; }); if (i <= 0) { clearInterval(t); setTimeout(next, 260); } }, 22);
    }
    show();
  }

  function setupEyebrows() {
    var els = d.querySelectorAll('.eyebrow');
    var jobs = [];
    var tickers = [];
    els.forEach(function (el) { if (el.hasAttribute('data-ticker')) { tickers.push(el); return; } var cells = buildEyebrow(el); if (cells) jobs.push([el, cells]); });
    tickers.forEach(function (el) { setTimeout(function () { startTicker(el); }, 250); });
    if (!hasIO) { jobs.forEach(function (j) { j[1].forEach(function (c) { c.className = 'c'; }); }); return; }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        io.unobserve(e.target);
        var job = jobs.filter(function (j) { return j[0] === e.target; })[0];
        if (job) setTimeout(function () { play(job[1]); }, 160);
      });
    }, { threshold: 0.6 });
    jobs.forEach(function (j) { io.observe(j[0]); });
  }

  /* ---------- 3. scroll line ---------- */
  function progress() {
    var bar = d.createElement('div'); bar.className = 'progress'; bar.setAttribute('aria-hidden', 'true');
    var i = d.createElement('i'); bar.appendChild(i); d.body.appendChild(bar);
    var ticking = false;
    function update() {
      var h = root.scrollHeight - innerHeight; var p = h > 0 ? Math.min(1, Math.max(0, scrollY / h)) : 0;
      i.style.transform = 'scaleX(' + p.toFixed(4) + ')'; ticking = false;
    }
    addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  function init() {
    if (reduce) { root.classList.add('reduce-motion'); return; }
    markReveals(); observeReveals(); setupEyebrows(); progress();
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
})();
