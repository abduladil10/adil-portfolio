(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Top ruler: a tick every 100px across the viewport
  var ruler = document.getElementById('ruler');
  function drawRuler() {
    var html = '';
    for (var x = 0; x <= window.innerWidth; x += 100) {
      html += '<span style="left:' + x + 'px">' + x + '</span>';
    }
    ruler.innerHTML = html;
  }
  drawRuler();
  var rt;
  window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(drawRuler, 150); });

  // Live clock, h:mm:ss AM
  var clock = document.getElementById('clock');
  function tick() {
    clock.textContent = new Date().toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', second: '2-digit' });
  }
  tick();
  setInterval(tick, 1000);

  // Hero animation (Lottie on canvas)
  var canvas = document.getElementById('heroCanvas');
  if (window.lottie && canvas) {
    var anim = window.lottie.loadAnimation({
      container: document.getElementById('heroArt'),
      renderer: 'canvas',
      loop: true,
      autoplay: !reduce,
      path: 'assets/lottie/hero.json',
      rendererSettings: { context: canvas.getContext('2d'), clearCanvas: true, preserveAspectRatio: 'xMidYMid meet' }
    });
    if (reduce) anim.addEventListener('DOMLoaded', function () { anim.goToAndStop(120, true); });
  }

  // One opacity fade per section
  var fades = document.querySelectorAll('.fade');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    fades.forEach(function (el) { io.observe(el); });
  } else {
    fades.forEach(function (el) { el.classList.add('in'); });
  }

  // Seamless marquee: duplicate the logos once
  var track = document.getElementById('toolsTrack');
  if (track) track.innerHTML += track.innerHTML;
})();
