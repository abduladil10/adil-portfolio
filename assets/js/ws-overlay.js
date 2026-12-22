/* Watershed type layer: sentence-case eyebrows, a real back button and a dotted texture (fonts are pure CSS).
   Runs on the Framer pages without touching their layout. See assets/css/ws-overlay.css. */
(function () {
  'use strict';
  var ACR = { ux: 'UX', ui: 'UI', cv: 'CV', roi: 'ROI', wcag: 'WCAG', ev: 'EV', ai: 'AI', api: 'API', sme: 'SME', smes: 'SMEs', b2b: 'B2B', saas: 'SaaS', seo: 'SEO', kpi: 'KPI', nps: 'NPS', faq: 'FAQ', qa: 'QA', pdf: 'PDF', ios: 'iOS', i: 'I', crm: 'CRM', erp: 'ERP', dha: 'DHA', uae: 'UAE', cta: 'CTA', ia: 'IA', ar: 'AR', vr: 'VR', cms: 'CMS', usp: 'USP', mvp: 'MVP', ocr: 'OCR', iot: 'IoT', bms: 'BMS', esg: 'ESG', co2: 'CO2', gdpr: 'GDPR' };
  var NAMES = { adil: 'Adil', abdul: 'Abdul', pangolin: 'Pangolin', 'pangolin’s': 'Pangolin’s', codler: 'Codler', paragon: 'Paragon', framer: 'Framer', figma: 'Figma', softwarehunt: 'SoftwareHunt', medovia: 'Medovia', voltnook: 'VoltNook', carbonminus: 'CarbonMinus', wazn: 'Wazn', india: 'India', android: 'Android', chatgpt: 'ChatGPT', claude: 'Claude', gemini: 'Gemini', midjourney: 'Midjourney', webflow: 'Webflow', canva: 'Canva', linkedin: 'LinkedIn', google: 'Google', india: 'India' };
  var SKIP = { STYLE: 1, SCRIPT: 1, NOSCRIPT: 1, TITLE: 1, HEAD: 1, TEXTAREA: 1 };
  var eyebrows = new WeakSet();

  function prog() { return Math.min(1, Math.max(0, (window.innerWidth - 390) / 1050)); }
  function px(n) { return Math.round(n * 100) / 100 + 'px'; }

  function kindOf(first) {
    var f = first.toLowerCase().replace(/["']/g, '').trim();
    if (/mono|courier|consolas/.test(f)) return 'mono';
    if (/caveat|handwrit|script|marker/.test(f)) return 'hand';
    if (/^(lora|playfair|merriweather|georgia|times|fraunces|dm serif|libre baskerville|source serif|serif)/.test(f)) return 'serif';
    if (f === 'sans-serif' || f === 'system-ui' || f === '') return 'sans';
    return 'sans';
  }

  // role by original size, using Watershed's scale: hero 40-72, h2 28-48, h3 18-24, lead 18-20, body 14-18, small 12-14, mono 12-14
  function role(kind, s, p) {
    if (kind === 'hand') return null;
    if (kind === 'mono') return s < 10 ? null : { fs: 12 + 2 * p, lh: 1.25, ls: '-0.01em' };
    if (s >= 90) return { fs: 40 + 32 * p, lh: 1, ls: '-0.045em', cap: 0 };
    if (s >= 40) return { fs: 28 + 20 * p, lh: 1.12, ls: '-0.03em', cap: 1.15 };
    if (s >= 26) return { fs: 18 + 6 * p, lh: 1.2, ls: '-0.02em', cap: 1.15 };
    if (s >= 19.5) return { fs: 18 + 2 * p, lh: 1.4, ls: '-0.01em', cap: 1.1 };
    if (s >= 15) return { fs: 14 + 4 * p, lh: 1.5, ls: '-0.01em', cap: 1.1 };
    if (s >= 11.5) return { fs: 12 + 2 * p, lh: 1.5, ls: '-0.01em', cap: 1.1 };
    return null;
  }

  function sentence(t) {
    var parts = t.toLowerCase().split(/(\s+)/), first = true;
    return parts.map(function (w) {
      var core = w.replace(/[^\w’]/g, '');
      if (!core) return w;
      var out = ACR[core] ? w.replace(core, ACR[core]) : NAMES[core] ? w.replace(core, NAMES[core]) : (first ? w.charAt(0).toUpperCase() + w.slice(1) : w);
      first = false;
      return out;
    }).join('');
  }

  function isUpperLabel(t) {
    var letters = t.replace(/[^A-Za-z]/g, '');
    return letters.length >= 3 && letters === letters.toUpperCase() && t.length < 70;
  }

  function collect() {
    var set = [], seen = new Set();
    var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
    var n;
    while ((n = w.nextNode())) {
      if (!n.nodeValue.trim()) continue;
      var el = n.parentElement;
      if (!el || SKIP[el.tagName] || seen.has(el)) continue;
      seen.add(el); set.push(el);
    }
    return set;
  }

  function eyebrows_() {
    collect().forEach(function (el) {
      if (eyebrows.has(el) || el.children.length) return;
      var c = getComputedStyle(el);
      var fam = c.fontFamily.split(',')[0].toLowerCase();
      var s = parseFloat(c.fontSize), ls = parseFloat(c.letterSpacing) || 0;
      var text = el.textContent.trim();
      if (/mono/.test(fam) && s >= 11 && ls >= s * 0.04 && isUpperLabel(text)) {
        eyebrows.add(el);
        for (var k = 0; k < el.childNodes.length; k++) if (el.childNodes[k].nodeType === 3) el.childNodes[k].nodeValue = sentence(el.childNodes[k].nodeValue);
        var d = c.display;
        el.setAttribute('data-ws-eb', d === 'block' || d === 'flex' ? 'b' : '');
      }
    });
  }
  function back() {
    document.querySelectorAll('a[href]').forEach(function (a) {
      if (a.hasAttribute('data-ws-back') || !/^\s*Back to homepage\s*$/i.test(a.textContent)) return;
      a.setAttribute('data-ws-back', '');
      var bg = getComputedStyle(document.body).backgroundColor.match(/\d+/g) || [255, 255, 255];
      var lum = (0.299 * bg[0] + 0.587 * bg[1] + 0.114 * bg[2]) / 255;
      if (lum < 0.4) a.setAttribute('data-ws-dark', '');
    });
  }

  function light(rgb) { return (0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]) / 255; }
  function grids() {
    document.querySelectorAll('div').forEach(function (d) {
      if (d.hasAttribute('data-ws-grid')) return;
      var c = getComputedStyle(d);
      if (c.backgroundSize.indexOf('80px') !== 0 || c.backgroundImage.indexOf('linear-gradient') < 0) return;
      var m = c.backgroundImage.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)/);
      var rgb = m ? [+m[1], +m[2], +m[3]] : [234, 234, 244];
      var lt = light(rgb) > 0.5;
      var f = lt ? 0.8 : 1.35;
      var dot = 'rgba(' + rgb.map(function (v) { return Math.max(0, Math.min(255, Math.round(v * f))); }).join(',') + ',' + (lt ? '.9' : '.7') + ')';
      d.style.setProperty('--ws-dots', 'radial-gradient(circle at center, ' + dot + ' 1.1px, transparent 1.7px)');
      var ln = 'rgb(' + rgb.join(',') + ')';
      // the 80px lines become sparse 320px hairlines; the dots carry the texture
      d.style.setProperty('--ws-lines', 'linear-gradient(to right, ' + ln + ' 1px, transparent 1px), linear-gradient(' + ln + ' 1px, transparent 1px)');
      d.style.setProperty('--ws-lines-size', '320px 320px, 320px 320px');
      d.style.setProperty('--ws-lines-pos', '0 0, 0 0');
      d.setAttribute('data-ws-grid', '');
    });
  }



  // headings: balance the lines so a single word never sits alone on the last line
  function balance() {
    collect().forEach(function (el) {
      var c = getComputedStyle(el);
      if (parseFloat(c.fontSize) < 26) return;
      var b = el, hops = 0;
      while (b && b !== document.body && getComputedStyle(b).display.indexOf('inline') === 0 && hops++ < 4) b = b.parentElement;
      if (b && !b.hasAttribute('data-ws-bal')) b.setAttribute('data-ws-bal', '');
    });
  }

  // ---- accessibility: names, tap targets, contrast ----
  function a11y() {
    document.querySelectorAll('a[href]').forEach(function (a) {
      if (a.textContent.trim() || a.getAttribute('aria-label') || a.querySelector('img[alt]:not([alt=""])')) return;
      var n = a.getAttribute('name') || a.getAttribute('data-framer-name');
      if (n) a.setAttribute('aria-label', n === 'Bottom' ? 'Back to top' : n);
    });
    if (window.innerWidth > 820) return;
    document.querySelectorAll('a[href]').forEach(function (a) {
      if (a.hasAttribute('data-ws-tap') || a.hasAttribute('data-ws-back') || !a.textContent.trim()) return;
      var r = a.getBoundingClientRect();
      if (r.height && r.height < 40 && getComputedStyle(a).position === 'static') a.setAttribute('data-ws-tap', '');
    });
  }

  var bgMemo = new WeakMap();
  function parseRGBA(str) { var m = str.match(/[\d.]+/g) || [0, 0, 0, 0]; return m.map(Number); }
  function bgOf(el) {
    if (!el || el.nodeType !== 1) return [255, 255, 255];
    if (bgMemo.has(el)) return bgMemo.get(el);
    var base = el.parentElement ? bgOf(el.parentElement) : [255, 255, 255];
    var out = base;
    if (base) {
      var c = getComputedStyle(el), col = parseRGBA(c.backgroundColor), a = col.length > 3 ? col[3] : 1;
      if (a > 0) out = [0, 1, 2].map(function (k) { return Math.round(col[k] * a + base[k] * (1 - a)); });
      if (/url\(/.test(c.backgroundImage) && el.getBoundingClientRect().width > 0 && !/gradient/.test(c.backgroundImage)) out = null;
    }
    bgMemo.set(el, out);
    return out;
  }
  function lumOf(rgb) {
    var a = rgb.map(function (v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); });
    return 0.2126 * a[0] + 0.7152 * a[1] + 0.0722 * a[2];
  }
  function ratioOf(f, b) { var x = lumOf(f), y = lumOf(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }
  function contrast() {
    bgMemo = new WeakMap();
    var jobs = [];
    collect().forEach(function (el) {
      if (el.hasAttribute('data-ws-c') || el instanceof SVGElement) return;
      var c = getComputedStyle(el);
      if (c.visibility === 'hidden' || c.display === 'none') return;
      var bg = bgOf(el); if (!bg) return;
      var col = parseRGBA(c.color); if (col.length > 3 && col[3] < 1) return;
      var fg = [col[0], col[1], col[2]];
      var fs = parseFloat(c.fontSize), need = (fs >= 24 || (fs >= 18.66 && parseInt(c.fontWeight, 10) >= 700)) ? 3 : 4.5;
      if (fs < 11 && el.closest('[data-framer-name]') === null) return;
      if (ratioOf(fg, bg) >= need) return;
      var toward = lumOf(bg) > 0.4 ? 0 : 255, t = 0, out = fg;
      while (t < 1 && ratioOf(out, bg) < need) { t += 0.03; out = fg.map(function (v) { return Math.round(v + (toward - v) * t); }); }
      jobs.push([el, out]);
    });
    jobs.forEach(function (j) { j[0].setAttribute('data-ws-c', ''); j[0].style.setProperty('--wsc', 'rgb(' + j[1].join(',') + ')'); });
  }

  var timer = 0;
  function all() { try { eyebrows_(); back(); balance(); grids(); a11y(); contrast(); } catch (e) { if (window.console) console.warn('ws-overlay', e); } }
  function soon(ms) { clearTimeout(timer); timer = setTimeout(all, ms || 200); }

  function start() {
    all();
    setTimeout(all, 800); setTimeout(all, 2500); setTimeout(all, 6000);
    window.addEventListener('resize', function () { soon(250); });
    if (window.MutationObserver) new MutationObserver(function (m) {
      for (var i = 0; i < m.length; i++) if (m[i].addedNodes.length) { soon(400); break; }
    }).observe(document.body, { childList: true, subtree: true });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { soon(100); });
  }
  start();
})();
