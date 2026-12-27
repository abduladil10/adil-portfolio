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

  // ---- Contents dropdown in the header. Built from the chapter sections, so each page needs no extra markup.
  var chapters = Array.prototype.slice.call(document.querySelectorAll('main section[id^="chapter-"]'));
  var header = document.querySelector('.site-header__inner');
  if (header && chapters.length > 1) {
    var siteHeader = header.parentElement;
    var names = chapters.map(function (sec) {
      var h = document.getElementById(sec.getAttribute('aria-labelledby'));
      return (h ? h.textContent : sec.id).replace(/\s+/g, ' ').trim();
    });
    var pad = function (n) { return ('0' + n).slice(-2); };

    var toc = document.createElement('div');
    toc.className = 'toc';
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'toc__btn';
    btn.setAttribute('aria-expanded', 'false');
    btn.setAttribute('aria-controls', 'toc-panel');
    btn.innerHTML = '<span>Contents</span><span class="toc__count" aria-hidden="true"></span>' +
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
    var count = btn.querySelector('.toc__count');
    var panel = document.createElement('nav');
    panel.className = 'toc__panel';
    panel.id = 'toc-panel';
    panel.setAttribute('aria-label', 'Chapters');
    panel.hidden = true;
    var list = document.createElement('ol');
    var links = chapters.map(function (sec, i) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + sec.id;
      a.innerHTML = '<b>' + pad(i + 1) + '</b><span></span>';
      a.lastChild.textContent = names[i];
      li.appendChild(a); list.appendChild(li);
      return a;
    });
    panel.appendChild(list);
    toc.appendChild(btn); toc.appendChild(panel);
    header.appendChild(toc);
    siteHeader.classList.add('has-chapters');

    var setOpen = function (open) {
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      panel.hidden = !open;
    };
    btn.addEventListener('click', function () { setOpen(panel.hidden); });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('click', function (e) { if (!toc.contains(e.target)) setOpen(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) { setOpen(false); btn.focus(); } });

    var current = -2;
    var mark = function () {
      var line = window.innerHeight * 0.4, idx = -1;
      chapters.forEach(function (sec, i) { if (sec.getBoundingClientRect().top <= line) idx = i; });
      if (idx !== current) {
        current = idx;
        links.forEach(function (a, i) { if (i === idx) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
        count.textContent = idx < 0 ? '' : pad(idx + 1) + ' / ' + pad(chapters.length);
      }
    };
    var queued = false;
    window.addEventListener('scroll', function () { if (!queued) { queued = true; requestAnimationFrame(function () { queued = false; mark(); }); } }, { passive: true });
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
