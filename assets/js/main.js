(function () {
  'use strict';
  var html = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- Top ruler: a tick every 100px, labels as on the Framer page
  var ruler = document.getElementById('ruler');
  function drawRuler() {
    var out = '';
    for (var x = 0; x * 100 + 29 <= window.innerWidth; x++) {
      out += '<span style="left:' + (x * 100 + 29) + 'px">' + x * 100 + '</span>';
    }
    ruler.innerHTML = out;
  }
  drawRuler();
  var rt;
  window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(drawRuler, 150); });

  // ---- Live clock (visitor's time), h:mm:ss AM
  var clock = document.getElementById('clock');
  function tick() {
    clock.textContent = new Date().toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', second: '2-digit' });
  }
  tick();
  setInterval(tick, 1000);

  // ---- Stagger index for the hero lede words and icons
  document.querySelectorAll('#lede > *').forEach(function (el, i) { el.style.setProperty('--i', i); });

  // ---- Hero animation (Lottie, canvas). Lottie sizes the canvas itself, so it is never stretched.
  function startHero() {
    var box = document.getElementById('heroArt');
    if (!window.lottie || !box) return;
    var anim = window.lottie.loadAnimation({
      container: box,
      renderer: 'canvas',
      loop: true,
      autoplay: !reduce,
      path: 'assets/lottie/hero.json',
      rendererSettings: { preserveAspectRatio: 'xMidYMid meet', clearCanvas: true }
    });
    if (reduce) anim.addEventListener('DOMLoaded', function () { anim.goToAndStop(150, true); });
  }
  startHero();

  // ---- Intro: type the words, hold, delete, type the next, then slide the cover up
  function finishIntro() {
    try {
      localStorage.setItem('adil-intro-seen', String(Date.now()));
      sessionStorage.setItem('adil-intro-seen', '1');
    } catch (e) {}
  }
  var intro = document.getElementById('intro');
  var textEl = document.getElementById('introText');
  if (html.classList.contains('intro-on')) {
    var words = ['Hey there!', 'Welcome'], TYPE = 55, HOLD = 350, DEL = 24;
    var t = 250, timers = [];
    function at(ms, fn) { timers.push(setTimeout(fn, ms)); }
    at(30, function () { intro.classList.add('in'); });
    words.forEach(function (w, wi) {
      var chars = Array.from(w);
      for (var i = 1; i <= chars.length; i++) {
        (function (s) { at(t, function () { textEl.textContent = s; }); })(chars.slice(0, i).join(''));
        t += TYPE;
      }
      t += HOLD;
      if (wi < words.length - 1) {
        for (var j = chars.length - 1; j >= 0; j--) {
          (function (s) { at(t, function () { textEl.textContent = s; }); })(chars.slice(0, j).join(''));
          t += DEL;
        }
        t += 80;
      }
    });
    at(t, function () { intro.classList.add('gone'); });
    at(t + 150, function () { html.classList.add('intro-out'); html.classList.add('go'); });
    at(t + 900, function () { html.classList.remove('intro-on'); html.classList.add('intro-done'); finishIntro(); });
  } else {
    finishIntro();
  }

  // ---- One opacity fade per lower section
  var fades = document.querySelectorAll('.fade');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    fades.forEach(function (el) { io.observe(el); });
  } else {
    fades.forEach(function (el) { el.classList.add('in'); });
  }


  // ---- Work thumbnails: the picture eases from 1.25x down to 1x as its card scrolls up the screen
  var thumbs = Array.prototype.slice.call(document.querySelectorAll('.pcard__img img'));
  if (thumbs.length) {
    var state = thumbs.map(function () { return 1.25; });
    var ticking = false;
    function targetFor(img) {
      var top = img.parentElement.getBoundingClientRect().top, vh = window.innerHeight;
      var p = Math.min(1, Math.max(0, (top - 0.6 * vh) / (0.5 * vh)));
      return 1 + 0.25 * p;
    }
    function update() {
      var busy = false;
      thumbs.forEach(function (img, i) {
        var t = reduce ? 1 : targetFor(img);
        state[i] += (t - state[i]) * (reduce ? 1 : 0.14);
        if (Math.abs(t - state[i]) > 0.001) busy = true; else state[i] = t;
        img.style.transform = 'scale(' + state[i].toFixed(4) + ')';
      });
      if (busy) requestAnimationFrame(update); else ticking = false;
    }
    function kick() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
    window.addEventListener('scroll', kick, { passive: true });
    window.addEventListener('resize', kick);
    kick();
  }

  // ---- Seamless logo marquee
  var track = document.getElementById('toolsTrack');
  if (track) track.innerHTML += track.innerHTML;
})();
