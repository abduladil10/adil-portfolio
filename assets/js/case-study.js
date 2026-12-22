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
