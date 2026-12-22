/* Case study page behaviour: reading progress, one fade per section, and the before / after slider.
   Plain JavaScript, no dependencies. Every enhancement works without it except the slider handle. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- Reading progress in the sticky header
  var bar = document.getElementById('progress');
  if (bar) {
    var ticking = false;
    var update = function () {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      bar.parentElement.style.setProperty('--progress', max > 0 ? Math.min(1, window.scrollY / max).toFixed(4) : 0);
      ticking = false;
    };
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener('resize', update);
    update();
  }

  // ---- Chapter list in the header. Built from the chapter sections, so each page needs no extra markup.
  var chapters = Array.prototype.slice.call(document.querySelectorAll('main section[id^="chapter-"]'));
  var header = document.querySelector('.site-header__inner');
  if (header && chapters.length > 1) {
    var siteHeader = header.parentElement;
    var titleEl = document.querySelector('.site-header__title');
    var base = titleEl ? titleEl.textContent : '';
    var nav = document.createElement('nav');
    nav.className = 'chapter-nav';
    nav.setAttribute('aria-label', 'Chapters');
    var list = document.createElement('ol');
    var names = chapters.map(function (sec) {
      var h = document.getElementById(sec.getAttribute('aria-labelledby'));
      return h ? h.textContent.trim() : sec.id;
    });
    var links = chapters.map(function (sec, i) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + sec.id;
      a.textContent = ('0' + (i + 1)).slice(-2);
      a.setAttribute('aria-label', 'Chapter ' + (i + 1) + ': ' + names[i]);
      a.title = names[i];
      li.appendChild(a); list.appendChild(li);
      return a;
    });
    var now = document.createElement('span');
    now.className = 'chapter-nav__now';
    now.textContent = base;
    nav.appendChild(list); nav.appendChild(now);
    header.appendChild(nav);
    siteHeader.classList.add('has-chapters');

    var current = -2, small = window.matchMedia('(max-width: 48rem)');
    var mark = function () {
      var line = window.innerHeight * 0.4, idx = -1;
      chapters.forEach(function (sec, i) { if (sec.getBoundingClientRect().top <= line) idx = i; });
      if (idx !== current) {
        current = idx;
        links.forEach(function (a, i) { if (i === idx) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      }
      now.textContent = idx < 0 ? base : (small.matches ? 'Chapter ' + (idx + 1) + ' of ' + chapters.length : names[idx]);
    };
    var queued = false;
    window.addEventListener('scroll', function () { if (!queued) { queued = true; requestAnimationFrame(function () { queued = false; mark(); }); } }, { passive: true });
    window.addEventListener('resize', mark);
    mark();
  }

  // ---- One fade per section
  var targets = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-visible'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -10% 0px', threshold: 0.04 });
    targets.forEach(function (el) { io.observe(el); });
  } else {
    targets.forEach(function (el) { el.classList.add('is-visible'); });
  }

  // ---- Before / after comparison: a native range input drives one CSS variable
  document.querySelectorAll('[data-compare]').forEach(function (root) {
    var stage = root.querySelector('.compare__stage');
    var range = root.querySelector('.compare__range');
    if (!stage || !range) return;
    var set = function () { stage.style.setProperty('--split', range.value); };
    range.addEventListener('input', set);
    set();
  });
})();
