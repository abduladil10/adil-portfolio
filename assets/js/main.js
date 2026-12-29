(function () {
  'use strict';
  var html = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var first = html.classList.contains('intro-on');   // first visit in 30 minutes: the loader plays

  // ---- Rulers: the same as the Framer MouseRuler. Ticks every 10px, a label every 100,
  //      and the whole strip slides with the mouse on a spring. The bottom one is flipped and runs the other way.
  function Ruler(el, flip, reverse) {
    if (!el) return;
    var NS = 'http://www.w3.org/2000/svg', PAD = 300, H = 28, RANGE = 220;
    var svg = document.createElementNS(NS, 'svg');
    el.appendChild(svg);
    var x = 0, v = 0, target = 0, raf = 0, last = 0;

    function build() {
      var w = Math.round(el.clientWidth) || 1200, out = '';
      svg.setAttribute('width', w + PAD * 2);
      svg.setAttribute('height', H);
      for (var n = -PAD; n <= w + PAD; n += 10) {
        var major = n % 100 === 0, mid = !major && n % 50 === 0, len = major ? 12 : mid ? 8 : 4;
        out += '<line x1="' + (n + PAD + 0.5) + '" x2="' + (n + PAD + 0.5) + '" y1="' + (flip ? H : 0) + '" y2="' + (flip ? H - len : len) + '" stroke="#dadae7" stroke-width="1"/>';
        if (major) out += '<text x="' + (n + PAD + 4) + '" y="' + (flip ? H - 12 : 22) + '">' + n + '</text>';
      }
      svg.innerHTML = out;
    }
    function draw() { svg.style.transform = 'translateX(' + x.toFixed(2) + 'px)'; }
    function step(now) {
      var dt = Math.min((now - last) / 1000, 1 / 30); last = now;
      var k = 90, c = 22, m = 0.7, sub = 4, h = dt / sub;
      for (var i = 0; i < sub; i++) { v += ((-k * (x - target) - c * v) / m) * h; x += v * h; }
      draw();
      if (Math.abs(v) > 0.02 || Math.abs(x - target) > 0.02) raf = requestAnimationFrame(step); else raf = 0;
    }
    build();
    draw();
    var rt;
    window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(build, 150); });
    if (!reduce) {
      window.addEventListener('pointermove', function (e) {
        target = (reverse ? -1 : 1) * (e.clientX / window.innerWidth - 0.5) * RANGE;
        if (!raf) { last = performance.now(); raf = requestAnimationFrame(step); }
      }, { passive: true });
    }
  }
  Ruler(document.getElementById('ruler'), false, false);
  Ruler(document.getElementById('rulerB'), true, true);

  // ---- Clock: the visitor's time (24-hour) on three rolling drums, each in its own outlined cell
  var clock = document.getElementById('clock');
  if (clock) {
    var STEP = 37, RADIUS = 36;   // degrees between numbers on a drum, and its radius in px
    var drums = [24, 60, 60].map(function (size, i) {
      var well = document.createElement('span');
      well.className = 'clock__well' + (i === 2 ? ' clock__well--s' : '');
      well.innerHTML = '<span class="clock__window"><span class="clock__drum"></span></span>';
      clock.appendChild(well);
      return { el: well.querySelector('.clock__drum'), size: size, value: -1 };
    });
    var roll = function (drum, value, ms) {
      if (drum.value === value) return;
      var first = drum.value < 0, out = '';
      drum.value = value;
      for (var k = -1; k <= 1; k++) {
        var n = (value + k + drum.size) % drum.size;
        out += '<span style="transform:rotateX(' + k * STEP + 'deg) translateZ(' + RADIUS + 'px)">' + (n < 10 ? '0' : '') + n + '</span>';
      }
      drum.el.innerHTML = out;
      if (first || reduce || !drum.el.animate) return;
      var back = 'translateZ(' + -RADIUS + 'px) ';
      drum.el.animate([{ transform: back + 'rotateX(' + STEP + 'deg)' }, { transform: back + 'rotateX(0deg)' }], { duration: ms, easing: 'cubic-bezier(.3, 0, .2, 1)' });
    };
    var tick = function () {
      var d = new Date();
      roll(drums[0], d.getHours(), 700);
      roll(drums[1], d.getMinutes(), 700);
      roll(drums[2], d.getSeconds(), 380);
      setTimeout(tick, 1000 - Date.now() % 1000 + 5);   // stay in step with the real second
    };
    tick();
  }

  // ---- Hero animation: a transparent 3D video. Safari and every iPhone/iPad browser get the HEVC .mov, the rest the VP9 .webm.
  //      Phones get their own mirrored version, with the portal on the left in line with the title.
  //      The file is requested after the page has loaded and pauses off screen. A still image replaces it on slow
  //      connections, with reduced motion, or when the browser refuses to autoplay (such as iPhone Low Power Mode).
  function startHero() {
    var box = document.getElementById('heroArt');
    if (!box) return;
    var phone = window.matchMedia('(max-width: 809.98px)');
    var apple = (navigator.vendor || '').indexOf('Apple') === 0;
    var net = navigator.connection;
    // Once the video has played in this tab it is in the browser cache, so a passing "3g" reading no longer matters.
    function wantStill() {
      if (reduce || (net && net.saveData)) return true;
      var played = false;
      try { played = !!sessionStorage.getItem('adil-hero-played'); } catch (e) {}
      return !!net && (played ? /2g/ : /2g|3g/).test(net.effectiveType || '');
    }
    var SLOW = 6000, STALL = 3000;   // ms to wait for the first frame, or for a playing video to catch up
    var ready = false, inView = false, stop = null;

    function base() { return 'assets/hero/hero' + (phone.matches ? '-phone' : ''); }
    function dropVideos() { Array.prototype.slice.call(box.querySelectorAll('video')).forEach(function (v) { box.removeChild(v); }); }
    function showStill() {
      if (stop) stop();
      dropVideos();
      if (box.querySelector('img')) return;
      var img = new Image();
      img.alt = '';
      img.src = base() + '.png';
      box.appendChild(img);
    }
    function showVideo() {
      var el = document.createElement('video'), alive = true, started = false, stall = 0, giveUp = 0;
      el.muted = el.defaultMuted = el.loop = el.playsInline = true;
      el.setAttribute('muted', '');
      el.setAttribute('playsinline', '');
      el.preload = 'auto';
      el.disablePictureInPicture = true;
      el.tabIndex = -1;
      el.src = base() + (apple ? '.mov' : '.webm');
      function play() {
        var p = el.play();
        if (!p) return;
        p.then(function () {
          if (!alive) return;
          if (ready && inView) {
            started = true;
            el.classList.add('on');
            Array.prototype.slice.call(box.children).forEach(function (c) { if (c !== el) box.removeChild(c); });
            try { sessionStorage.setItem('adil-hero-played', '1'); } catch (e) {}
            return;
          }
          el.pause();                              // loaded early: wait on the first frame
          if (!started) el.currentTime = 0;
          started = true;
        }).catch(function (e) { if (alive && e && e.name === 'NotAllowedError') showStill(); });
      }
      function sync() {
        if (ready && inView) play(); else if (started) el.pause();
      }
      function check() {
        if (!alive || started) return;
        if (document.visibilityState === 'hidden') giveUp = setTimeout(check, SLOW); else showStill();
      }
      function clear() { clearTimeout(stall); }
      el.addEventListener('error', function () { if (alive) showStill(); });
      el.addEventListener('waiting', function () { clear(); if (started && ready && inView && !document.hidden) stall = setTimeout(showStill, STALL); });
      el.addEventListener('playing', clear);
      el.addEventListener('pause', clear);
      stop = function () { alive = false; stop = null; update = null; clear(); clearTimeout(giveUp); el.pause(); el.removeAttribute('src'); el.load(); };
      update = sync;
      box.appendChild(el);                         // a still already showing stays until the video plays
      giveUp = setTimeout(check, SLOW);
      play();                                      // iPhones only load a video once play() is called
    }
    var update = null;
    function load() {
      if (stop) stop();
      dropVideos();
      if (wantStill()) showStill(); else showVideo();
    }
    // Coming back from a case study or another tab: browsers can leave the video paused or frozen, so restart it,
    // and load it afresh if it is still not moving a moment later (or if the still had replaced it).
    var recheck = 0;
    function resume() {
      clearTimeout(recheck);
      if (document.hidden) return;
      var v = box.querySelector('video');
      if (!v) { load(); return; }
      if (update) update();
      var from = v.currentTime;
      recheck = setTimeout(function () {
        if (!document.hidden && ready && inView && box.contains(v) && v.classList.contains('on') && v.currentTime === from) load();
      }, 1000);
    }
    function begin() {
      load();
      if (phone.addEventListener) phone.addEventListener('change', function () { box.textContent = ''; load(); });
      document.addEventListener('visibilitychange', resume);
      window.addEventListener('pageshow', function (e) { if (e.persisted) { clearTimeout(recheck); load(); } });
      if (!('IntersectionObserver' in window)) { inView = true; return; }
      new IntersectionObserver(function (e) { inView = e[e.length - 1].isIntersecting; if (update) update(); }, { threshold: 0.05 }).observe(box);
    }
    // on a first visit it starts as the loader slides away
    setTimeout(function () { ready = true; if (update) update(); }, first ? 2200 : 0);
    if (document.readyState === 'complete') begin(); else window.addEventListener('load', begin, { once: true });
  }
  startHero();

  // ---- Entrances, timed like the Framer page.
  //      First visit: everything starts at 2.5s, while the loader is sliding away.
  //      Returning visit: almost at once (heading 100ms, words 250ms, rises 150ms).
  var EASE = 'cubic-bezier(0.22, 1, 0.36, 1)';

  // Soft reveal: fade in, rise 6px, un-blur (Framer's withScrambleHeading / withScrambleBody)
  function reveal(targets, delay, stagger, duration) {
    targets.forEach(function (el, i) {
      el.animate(
        [{ opacity: 0, transform: 'translateY(6px)', filter: 'blur(4px)' }, { opacity: 1, transform: 'translateY(0px)', filter: 'blur(0px)' }],
        { duration: duration, delay: delay + i * stagger, easing: EASE, fill: 'both' }
      );
    });
  }

  // Spring rise (Framer's withIntroFromTop / withIntroRise / withIntroRiseLarge): spring, 0.8s, bounce 0.2
  var SPRING = (function () {
    var w0 = 2 * Math.PI / 0.8, z = 0.8, wd = w0 * Math.sqrt(1 - z * z), N = 48, T = 1.3, p = [];
    for (var i = 0; i <= N; i++) {
      var t = T * i / N;
      p.push(1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t)));
    }
    return p;
  })();
  function spring(el, fromY, delay) {
    var frames = SPRING.map(function (p, i) {
      return { offset: i / (SPRING.length - 1), opacity: Math.min(1, Math.max(0, p)), transform: 'translateY(' + (fromY * (1 - p)).toFixed(2) + 'px)' };
    });
    el.animate(frames, { duration: 1300, delay: delay, easing: 'linear', fill: 'both' });
  }

  if (!reduce) {
    var lede = document.getElementById('lede');
    var words = Array.prototype.slice.call(lede.children).filter(function (el) { return !el.classList.contains('br'); });
    var rise = first ? 2500 : 150;
    reveal([document.getElementById('hero-title')], first ? 2500 : 100, 0, 900);
    reveal(words, first ? 2750 : 250, 45, 700);
    spring(document.querySelector('.me'), -100, rise);
    spring(lede, 20, rise);
    spring(document.querySelector('.cue'), 20, rise);
    spring(document.getElementById('ctas'), 20, rise);
    spring(document.getElementById('work'), 80, rise);
  }

  // ---- Intro: type the words, hold, delete, type the next, then slide the cover up
  function finishIntro() {
    try {
      localStorage.setItem('adil-intro-seen', String(Date.now()));
      sessionStorage.setItem('adil-intro-seen', '1');
    } catch (e) {}
  }
  var intro = document.getElementById('intro');
  var textEl = document.getElementById('introText');
  if (first) {
    var cues = ['Hey there!', 'Welcome'], TYPE = 55, HOLD = 350, DEL = 24;
    var t = 250;
    var at = function (ms, fn) { setTimeout(fn, ms); };
    at(30, function () { intro.classList.add('in'); });
    cues.forEach(function (w, wi) {
      var chars = Array.from(w);
      for (var i = 1; i <= chars.length; i++) {
        (function (s) { at(t, function () { textEl.textContent = s; }); })(chars.slice(0, i).join(''));
        t += TYPE;
      }
      t += HOLD;
      if (wi < cues.length - 1) {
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

  // ---- One opacity fade per lower section (0.4s, when 10% is in view, once)
  var fades = document.querySelectorAll('.fade');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.1 });
    fades.forEach(function (el) { io.observe(el); });
  } else {
    fades.forEach(function (el) { el.classList.add('in'); });
  }

  // ---- Nav, top right: stays put, and marks the section you are in
  var sitenav = document.getElementById('sitenav');
  if (sitenav) {
    var navLinks = Array.prototype.slice.call(sitenav.querySelectorAll('a[href^="#"]'));
    var navTargets = navLinks.map(function (a) { return document.querySelector(a.getAttribute('href')); });
    var navTick = false;
    var navUpdate = function () {
      navTick = false;
      // Phones and tablets: the menu stays away until the hero has scrolled off the screen
      var hero = document.querySelector('.hero');
      if (hero) sitenav.classList.toggle('show', hero.getBoundingClientRect().bottom <= 60);
      var line = window.innerHeight * 0.4, cur = -1;
      navTargets.forEach(function (t, i) { if (t && t.getBoundingClientRect().top <= line) cur = i; });
      navLinks.forEach(function (a, i) { if (i === cur) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    };
    window.addEventListener('scroll', function () { if (!navTick) { navTick = true; requestAnimationFrame(navUpdate); } }, { passive: true });
    window.addEventListener('resize', navUpdate);
    // Phones can report a taller screen while the page is still loading and then settle without a resize event,
    // which left the menu showing over the header. Measure again once loaded and whenever the layout changes size.
    window.addEventListener('pageshow', navUpdate);
    if ('ResizeObserver' in window) new ResizeObserver(navUpdate).observe(document.documentElement);
    navUpdate();
  }

  // ---- Work: on roomy screens the section pins and shows one project at a time.
  //      The image wipes up to the next one and the text fades over; scrolling back reverses it.
  //      On narrow or short screens, or with reduced motion, it stays a simple stacked list.
  var work = document.getElementById('work');
  if (work) {
    var slides = Array.prototype.slice.call(work.querySelectorAll('.proj'));
    var bars = Array.prototype.slice.call(work.querySelectorAll('.work__bar'));
    var nowEl = document.getElementById('workNow');
    var N = slides.length, pinned = false, queued = false;
    var roomy = window.matchMedia('(min-width: 1000px) and (min-height: 700px)');
    var clamp01 = function (v) { return Math.min(1, Math.max(0, v)); };
    var ease = function (t) { return t * t * (3 - 2 * t); };
    // The frame stays put. A project is revealed by a wipe up over the previous one (enter), and its picture
    // zooms in slowly inside the frame as you scroll (zoom): fully zoomed out when it has arrived, then zooming in until the next one turns over it.
    var enter = function (k, u) { return k === 0 ? 1 : ease(clamp01((u - (k - 0.35)) / 0.35)); };
    var zoom = function (k, u) { return ease(clamp01((u - k) / 0.55)); };
    var ZOOM = 0.1;

    // The scroll position is followed with a little easing, so the wipe glides even when the wheel moves in steps.
    var uCur = 0, started = false, raf = 0, lastT = 0;
    var targetU = function () {
      var unit = window.innerHeight * 1.2;
      return Math.min(N - 1 + 0.7, Math.max(0, -work.getBoundingClientRect().top / unit));
    };
    var paint = function (u) {
      var e = slides.map(function (_, k) { return enter(k, u); });
      var best = 0, bestO = -1;
      slides.forEach(function (el, k) {
        var x = k < N - 1 ? e[k + 1] : 0;                                  // how far the next project has turned over this one
        var inT = k === 0 ? 1 : clamp01((e[k] - 0.5) * 2);                 // new text fades in in the second half
        var outT = clamp01(x * 2);                                         // old text fades out in the first half
        var o = inT * (1 - outT);
        var media = el.querySelector('.proj__media'), img = media.querySelector('img'), text = el.querySelector('.proj__text');
        if (k > 0) media.style.clipPath = 'inset(' + ((1 - e[k]) * 100).toFixed(2) + '% 0 0 0 round 28px)';
        img.style.transform = 'scale(' + (1 + ZOOM * zoom(k, u)).toFixed(4) + ')';
        text.style.opacity = o.toFixed(3);
        text.style.transform = 'translate3d(0,' + (((1 - inT) - outT) * 18).toFixed(2) + 'px,0)';
        text.style.visibility = o < 0.01 ? 'hidden' : 'visible';
        if (o > bestO) { bestO = o; best = k; }
        if (bars[k]) bars[k].style.setProperty('--fill', e[k].toFixed(3));
      });
      slides.forEach(function (el, k) {
        el.querySelector('.proj__text').inert = k !== best;
        el.querySelector('.proj__media').style.pointerEvents = k === best ? 'auto' : 'none';
      });
      if (nowEl) nowEl.textContent = ('0' + (best + 1)).slice(-2);
    };
    var frame = function (now) {
      raf = 0;
      if (!pinned) return;
      var t = targetU(), dt = Math.min((now - lastT) / 1000, 0.05);
      lastT = now;
      if (!started) { uCur = t; started = true; } else { uCur += (t - uCur) * (1 - Math.exp(-dt * 9)); }
      if (Math.abs(t - uCur) < 0.0005) uCur = t;
      paint(uCur);
      if (uCur !== t) raf = requestAnimationFrame(frame);
    };
    var queue = function () { if (!raf) { lastT = performance.now(); raf = requestAnimationFrame(frame); } };

    var reset = function () {
      slides.forEach(function (el) {
        var media = el.querySelector('.proj__media'), text = el.querySelector('.proj__text');
        media.style.clipPath = ''; media.style.pointerEvents = ''; media.querySelector('img').style.transform = ''; text.style.opacity = ''; text.style.transform = ''; text.style.visibility = ''; text.inert = false;
      });
      bars.forEach(function (b) { b.style.removeProperty('--fill'); });
    };
    var setMode = function () {
      var want = roomy.matches && !reduce;
      if (want === pinned) { if (pinned) queue(); return; }
      pinned = want; started = false;
      work.classList.toggle('work--pinned', pinned);
      if (pinned) queue(); else reset();
    };
    setMode();
    window.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', setMode);
    if (roomy.addEventListener) roomy.addEventListener('change', setMode);

    bars.forEach(function (b, k) {
      b.addEventListener('click', function () {
        var top = work.getBoundingClientRect().top + window.scrollY;
        window.scrollTo({ top: top + (k + 0.55) * window.innerHeight * 1.2, behavior: 'smooth' });
      });
    });
  }

  // ---- Contact: a soft light follows the mouse inside the card (mouse only, not touch)
  var card = document.getElementById('contact');
  if (card) {
    var lx = 0, ly = 0, lightQueued = false;
    var light = function () {
      lightQueued = false;
      var b = card.getBoundingClientRect(), inside = lx >= b.left && lx <= b.right && ly >= b.top && ly <= b.bottom;
      card.classList.toggle('lit', inside);
      if (inside) { card.style.setProperty('--mx', (lx - b.left) + 'px'); card.style.setProperty('--my', (ly - b.top) + 'px'); }
    };
    var hasMouse = false;
    var queueLight = function () { if (hasMouse && !lightQueued) { lightQueued = true; requestAnimationFrame(light); } };
    window.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') { hasMouse = true; lx = e.clientX; ly = e.clientY; queueLight(); } }, { passive: true });
    window.addEventListener('scroll', queueLight, { passive: true });
    document.documentElement.addEventListener('mouseleave', function () { hasMouse = false; card.classList.remove('lit'); });
  }

  // ---- Contact: the boy's and the kitten's eyes follow the pointer (or the last touch). Nothing else moves.
  var duo = document.getElementById('duo');
  if (duo) {
    var irises = Array.prototype.slice.call(duo.querySelectorAll('.duo__iris'));
    var px = null, py = 0, lookQueued = false;
    var look = function () {
      lookQueued = false;
      var box = duo.getBoundingClientRect();
      if (box.bottom < 0 || box.top > window.innerHeight) return;
      ['boy', 'cat'].forEach(function (who) {
        var pair = irises.filter(function (el) { return el.dataset.who === who; });
        var mid = function (side) { return (parseFloat(pair[0].style[side]) + parseFloat(pair[1].style[side])) / 200; };
        var cx = box.left + box.width * mid('left'), cy = box.top + box.height * mid('top');
        // both eyes turn together, from the point between them, so they never cross
        var dx = (px === null ? cx + 400 : px) - cx, dy = (px === null ? cy : py) - cy;
        var k = box.width / 100 / (Math.sqrt(dx * dx + dy * dy) + 90);   // turns less when the pointer is close
        pair.forEach(function (el) {
          el.style.transform = 'translate(-50%, -50%) translate(' + (dx * k * el.dataset.x).toFixed(2) + 'px,' + (dy * k * el.dataset.y).toFixed(2) + 'px)';
        });
      });
    };
    var queueLook = function () { if (!lookQueued) { lookQueued = true; requestAnimationFrame(look); } };
    var point = function (e) { px = e.clientX; py = e.clientY; queueLook(); };
    window.addEventListener('pointermove', point, { passive: true });
    window.addEventListener('pointerdown', point, { passive: true });
    window.addEventListener('scroll', queueLook, { passive: true });
    window.addEventListener('resize', queueLook);
    look();
  }

  // ---- Contact: he waves when the mouse reaches him, and the kitten's tail sways while the mouse is on it.
  //      A few drawn poses of just the arm and just the tail, laid over the still. Fetched only once a mouse is
  //      inside the card, so phones and visitors who never get here download nothing.
  if (duo && card && !reduce) {
    var still = duo.querySelector('.duo__body'), W0 = 1120, H0 = 1236;
    var acts = {   // where each part sits on the still, its poses (degrees per step, index of the still pose), and where the mouse counts
      wave: { src: 'assets/img/duo-wave.webp', x: 42, y: 336, w: 292, h: 390, n: 10, step: -3, rest: 4, hit: [0.12, 0.02, 0.62, 1] },
      tail: { src: 'assets/img/duo-tail.webp', x: 820, y: 994, w: 196, h: 226, n: 9, step: 4, rest: 4, hit: [0.64, 0.6, 0.95, 1] }
    };
    var names = ['wave', 'tail'], sheets = null, ready = false, moving = false, out = null, mix = null, prev = 0;
    var fetchPoses = function () {
      sheets = names.map(function (n) { var i = new Image(); i.src = acts[n].src; acts[n].img = i; return i.decode(); });
      sheets.push(still.decode());
      Promise.all(sheets).then(function () {
        mix = document.createElement('canvas'); mix.width = W0; mix.height = H0;
        mix.getContext('2d').drawImage(still, 0, 0, W0, H0);
        out = document.createElement('canvas'); out.className = 'duo__move'; still.after(out);
        ready = true;
        names.forEach(function (n) { if (acts[n].on) begin(n); });
      }).catch(function () {});   // no poses, no motion: the still stays
    };
    var begin = function (n) {
      var a = acts[n];
      if (!ready || a.live) return;
      a.live = true; a.t = 0; a.amp = 0;
      if (!moving) {
        moving = true; prev = 0;
        var k = Math.min(window.devicePixelRatio || 1, 2);
        out.width = Math.round(duo.clientWidth * k); out.height = Math.round(duo.clientHeight * k);
        requestAnimationFrame(play);
      }
    };
    var play = function (now) {
      var dt = prev ? Math.min((now - prev) / 1000, 0.05) : 0, dirty = !prev; prev = now;
      names.forEach(function (n) {
        var a = acts[n], deg = 0;
        if (a.live) {
          a.t += dt;
          if (n === 'wave') {   // three swings, then the arm settles where it was
            var up = Math.min(1, a.t / 0.25, (1.95 - a.t) / 0.4);
            if (up <= 0 && a.t > 0) a.live = false;
            else { up = Math.max(0, up); deg = up * up * (3 - 2 * up) * (-1.5 - 13.5 * Math.sin(a.t * 10.7)); }
          } else {              // slow sway that eases in and out with the mouse
            a.amp += ((a.on ? 1 : 0) - a.amp) * Math.min(1, dt * 4);
            if (!a.on && a.amp < 0.06) a.live = false;
            else deg = 14 * a.amp * Math.sin(a.t * 5.2);
          }
        }
        var p = Math.max(0, Math.min(a.n - 1, a.rest + Math.round(deg / a.step)));
        if (p !== a.pose) {
          var c = mix.getContext('2d');
          c.clearRect(a.x, a.y, a.w, a.h);
          c.drawImage(a.img, (p % 5) * (a.w + 16) + 8, Math.floor(p / 5) * (a.h + 16) + 8, a.w, a.h, a.x, a.y, a.w, a.h);   // 8px margin around each pose
          a.pose = p; dirty = true;
        }
      });
      if (dirty) {
        var o = out.getContext('2d');
        o.imageSmoothingQuality = 'high';
        o.clearRect(0, 0, out.width, out.height);
        o.drawImage(mix, 0, 0, out.width, out.height);
      }
      moving = acts.wave.live || acts.tail.live;
      duo.classList.toggle('duo--moving', moving);
      if (moving) requestAnimationFrame(play);
    };
    var hover = function (e) {
      if (e.pointerType !== 'mouse') return;
      var c = card.getBoundingClientRect(), b = duo.getBoundingClientRect();
      if (!sheets && e.clientX >= c.left && e.clientX <= c.right && e.clientY >= c.top && e.clientY <= c.bottom) fetchPoses();
      var u = (e.clientX - b.left) / b.width, v = (e.clientY - b.top) / b.height;
      names.forEach(function (n) {
        var a = acts[n], h = a.hit, was = a.on;
        a.on = u >= h[0] && u <= h[2] && v >= h[1] && v <= h[3];
        if (a.on && !was) begin(n);
      });
    };
    window.addEventListener('pointermove', hover, { passive: true });
    document.documentElement.addEventListener('mouseleave', function () { acts.wave.on = acts.tail.on = false; });
  }

  // ---- Seamless logo marquee
  var track = document.getElementById('toolsTrack');
  if (track) track.innerHTML += track.innerHTML;
})();
