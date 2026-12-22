/* Lanyard ID card.
   A plain-JS port of the spring physics on the Framer homepage: the card drops in when scrolled to,
   swings on the strap, can be dragged and thrown, and tilts toward the mouse. */
(function () {
  'use strict';
  var badge = document.getElementById('badge');
  var pivot = document.getElementById('pivot');
  var card = document.getElementById('card');
  var shine = document.getElementById('shine');
  var note = document.getElementById('note');
  var strap = document.getElementById('strapPath');
  if (!badge || !pivot || !card || !strap) return;

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var clamp = function (v, lo, hi) { return Math.min(hi, Math.max(lo, v)); };

  // ---- geometry per breakpoint, as set on the Framer page:
  //      desktop scale 1 (hang 300, anchor 260), tablet .85 (255, 221), phone .62 (186, 138)
  var M = 1, N = 300, AX = 260;
  var strapText = badge.querySelector('.lanyard__strap text');
  function measure() {
    var w = window.innerWidth;
    if (w >= 1200) { M = 1; N = 300; AX = 260; }
    else if (w >= 810) { M = 0.85; N = 255; AX = 221; }
    else { M = 0.62; N = 186; AX = 138; }
    strap.setAttribute('stroke-width', 28 * M);
    if (strapText) strapText.style.fontSize = (10 * M) + 'px';
  }

  // ---- a damped spring: x follows target; set .x directly to hold it
  function Spring(x, k, c) { this.x = x; this.v = 0; this.t = x; this.k = k; this.c = c; this.hold = false; }
  Spring.prototype.step = function (dt) {
    if (this.hold) return;
    var a = -this.k * (this.x - this.t) - this.c * this.v;
    this.v += a * dt;
    this.x += this.v * dt;
  };
  Spring.prototype.idle = function () { return this.hold || (Math.abs(this.v) < 0.02 && Math.abs(this.x - this.t) < 0.01); };

  measure();
  var P = new Spring(0, 90, 8);      // horizontal offset of the pivot
  var F = new Spring(0, 120, 18);    // vertical offset of the pivot
  var I = new Spring(0, 90, 6);      // swing kick
  var R = new Spring(-3, 200, 20);   // card rotation, follows its target
  var TX = new Spring(0, 260, 22);   // tilt X
  var TY = new Spring(0, 260, 22);   // tilt Y
  var LIFT = new Spring(0, 260, 22);
  var SC = new Spring(1, 260, 22);
  var noteIn = 0;                    // 0..1, fades in after the drop
  var noteAnim = null;

  var hovered = false, dragging = false, started = false;
  var prevP = 0, velP = 0, shineX = 50, shineY = 30;
  var raf = 0, last = 0;

  var dropFrom = -(N + 760 * M);
  var drops = !reduce;
  if (drops) { F.x = dropFrom; F.t = 0; F.hold = true; } else { noteIn = 1; }

  function render() {
    var a = N + F.x, o = Math.hypot(P.x, a);
    var s = a > 1 ? -Math.atan2(P.x, a) * 180 / Math.PI : 0;
    var c = Math.pow(clamp(o / N, 0, 1), 2);
    var l = reduce ? 0 : clamp(velP * 0.02, -25, 25);
    R.t = -3 + s * c + l + I.x;

    var r = R.x * Math.PI / 180;
    var ix = AX + P.x + 76 * M * Math.sin(r);
    var iy = N + F.x - 76 * M * Math.cos(r);
    var sl = Math.hypot(ix - AX, iy + 24);
    var slack = Math.max(0, N - 76 * M + 24 - sl);
    var sign = Math.sign(ix - AX) || 1;
    strap.setAttribute('d', 'M ' + AX + ' -24 Q ' + ((AX + ix) / 2 + slack * 0.35 * sign) + ' ' + ((-24 + iy) / 2 + slack * 0.6) + ' ' + ix + ' ' + iy);

    // the card eases in as it falls past the top edge instead of being cut off
    pivot.style.opacity = clamp((N + F.x + 560 * M) / 110, 0, 1);
    pivot.style.transform = 'translate(' + (AX + P.x) + 'px,' + (N + F.x) + 'px) rotate(' + R.x + 'deg) scale(' + M + ')';
    card.style.transform = 'translateY(' + LIFT.x + 'px) scale(' + SC.x + ') rotateX(' + TX.x + 'deg) rotateY(' + TY.x + 'deg)';
    note.style.left = (AX + 100 * M) + 'px';
    note.style.top = (N + 165 * M) + 'px';
    note.style.transform = 'scale(' + M + ')';
    note.style.transformOrigin = '0 0';
    note.style.opacity = noteIn * Math.max(0, 1 - Math.hypot(P.x, F.x) / 80);
  }

  function frame(now) {
    var dt = Math.min((now - last) / 1000, 1 / 30);
    last = now;
    var sub = 4, h = dt / sub;
    for (var i = 0; i < sub; i++) {
      P.step(h); F.step(h); I.step(h); R.step(h); TX.step(h); TY.step(h); LIFT.step(h); SC.step(h);
    }
    if (dt > 0) velP = velP * 0.6 + ((P.x - prevP) / dt) * 0.4;
    prevP = P.x;
    render();
    var springs = [P, F, I, R, TX, TY, LIFT, SC];
    var moving = dragging || springs.some(function (s) { return !s.idle(); }) || Math.abs(velP) > 1 || !!noteAnim;
    if (moving) raf = requestAnimationFrame(frame); else { raf = 0; velP = 0; }
  }
  function wake() { if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); } }

  function hoverTargets() {
    var te = hovered && !dragging;
    LIFT.t = te ? -6 : 0;
    SC.t = dragging ? 1.03 : te ? 1.02 : 1;
    card.classList.toggle('hover', te);
    card.classList.toggle('drag', dragging);
    shine.style.opacity = te && !reduce ? 1 : 0;
    wake();
  }

  // ---- drop in when the badge is first mostly in view
  function startDrop() {
    if (started) return;
    started = true;
    if (!drops) { render(); return; }
    F.hold = false; F.t = 0; F.k = 120; F.c = 18;
    wake();
    setTimeout(function () {
      I.x = 0; I.v = 60; I.t = 0; I.k = 90; I.c = 6;
      var t0 = performance.now();
      noteAnim = true;
      (function fade(now) {
        var p = clamp((now - t0 - 500) / 500, 0, 1);
        noteIn = p;
        if (p < 1) requestAnimationFrame(fade); else noteAnim = null;
        wake();
      })(t0);
      wake();
    }, 450);
  }

  render();
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { startDrop(); io.disconnect(); } });
    }, { threshold: 0.35 });
    io.observe(badge);
  } else { startDrop(); }

  // ---- pointer: hover tilt, drag, throw
  var drag = null;
  card.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { hovered = true; hoverTargets(); } });
  card.addEventListener('pointerleave', function () { hovered = false; TX.t = 0; TY.t = 0; hoverTargets(); });

  card.addEventListener('pointerdown', function (e) {
    if (e.button !== 0) return;
    e.preventDefault();
    card.setPointerCapture(e.pointerId);
    P.hold = true; F.hold = true;
    P.v = 0; F.v = 0;
    drag = { id: e.pointerId, sx: e.clientX, sy: e.clientY, ox: P.x, oy: F.x, lx: e.clientX, ly: e.clientY, lt: performance.now(), vx: 0, vy: 0 };
    TX.t = 0; TY.t = 0;
    dragging = true;
    hoverTargets();
  });

  card.addEventListener('pointermove', function (e) {
    if (drag && drag.id === e.pointerId && e.pointerType === 'mouse' && e.buttons === 0) { release(e); return; }
    if (drag && drag.id === e.pointerId) {
      var n = drag.ox + (e.clientX - drag.sx);
      var r = N + drag.oy + (e.clientY - drag.sy);
      var i = Math.hypot(n, r), lim = Math.max(N * 1.3, 420 * M);
      if (i > lim) { var k = (lim + (i - lim) * 0.15) / i; n *= k; r *= k; }
      var rect = badge.getBoundingClientRect(), vw = document.documentElement.clientWidth;
      n = clamp(n, -rect.left - AX + 140 * M, vw - rect.left - AX - 140 * M);
      r = clamp(r, 90 * M, Math.max(90 * M, badge.offsetHeight - 120 * M));
      var now = performance.now(), dt = Math.max(1, now - drag.lt) / 1000;
      drag.vx = drag.vx * 0.5 + ((n - P.x) / dt) * 0.5;
      drag.vy = drag.vy * 0.5 + (((r - N) - F.x) / dt) * 0.5;
      drag.lt = now;
      P.x = n; F.x = r - N;
      wake();
      return;
    }
    if (reduce || e.pointerType !== 'mouse') return;
    var b = card.getBoundingClientRect();
    var px = (e.clientX - b.left) / b.width - 0.5, py = (e.clientY - b.top) / b.height - 0.5;
    TY.t = clamp(px * 16, -8, 8);
    TX.t = clamp(-py * 16, -8, 8);
    shine.style.background = 'radial-gradient(circle at ' + (px + 0.5) * 100 + '% ' + (py + 0.5) * 100 + '%, rgba(255,255,255,0.6), rgba(255,255,255,0) 55%)';
    wake();
  });

  function release(e) {
    if (!drag || drag.id !== e.pointerId) return;
    var vx = drag.vx, vy = drag.vy;
    drag = null; dragging = false;
    P.hold = false; F.hold = false;
    P.t = 0; F.t = 0; P.k = 90; P.c = 8; F.k = 90; F.c = 8;
    P.v = vx; F.v = vy;
    hoverTargets();
  }
  card.addEventListener('pointerup', release);
  card.addEventListener('pointercancel', release);
  card.addEventListener('lostpointercapture', release);
  // If the button is let go outside the window (or the tab loses focus), still let the card swing back.
  function letGo() { if (drag) release({ pointerId: drag.id }); }
  window.addEventListener('pointerup', letGo);
  window.addEventListener('blur', letGo);
  document.addEventListener('visibilitychange', function () { if (document.hidden) letGo(); });
  document.addEventListener('mouseleave', letGo);

  var rz;
  window.addEventListener('resize', function () {
    clearTimeout(rz);
    rz = setTimeout(function () { measure(); if (!started && drops) { F.x = -(N + 760 * M); } render(); }, 120);
  });
})();
