/* Watershed-style type layer: font family, sizes, spacing, sentence-case eyebrows and a dotted texture.
   Runs on the Framer pages without touching their layout. See assets/css/ws-overlay.css. */
(function () {
  'use strict';
  var ACR = { ux: 'UX', ui: 'UI', cv: 'CV', roi: 'ROI', wcag: 'WCAG', ev: 'EV', ai: 'AI', api: 'API', sme: 'SME', smes: 'SMEs', b2b: 'B2B', saas: 'SaaS', seo: 'SEO', kpi: 'KPI', nps: 'NPS', faq: 'FAQ', qa: 'QA', pdf: 'PDF', ios: 'iOS', i: 'I', crm: 'CRM', erp: 'ERP', dha: 'DHA', uae: 'UAE', cta: 'CTA', ia: 'IA', ar: 'AR', vr: 'VR', cms: 'CMS', usp: 'USP', mvp: 'MVP', ocr: 'OCR', iot: 'IoT', bms: 'BMS', esg: 'ESG', co2: 'CO2', gdpr: 'GDPR' };
  var NAMES = { adil: 'Adil', abdul: 'Abdul', pangolin: 'Pangolin', 'pangolin’s': 'Pangolin’s', codler: 'Codler', paragon: 'Paragon', framer: 'Framer', figma: 'Figma', softwarehunt: 'SoftwareHunt', medovia: 'Medovia', voltnook: 'VoltNook', carbonminus: 'CarbonMinus', wazn: 'Wazn', india: 'India', android: 'Android', chatgpt: 'ChatGPT', claude: 'Claude', gemini: 'Gemini', midjourney: 'Midjourney', webflow: 'Webflow', canva: 'Canva', linkedin: 'LinkedIn', google: 'Google', india: 'India' };
  var SKIP = { STYLE: 1, SCRIPT: 1, NOSCRIPT: 1, TITLE: 1, HEAD: 1, TEXTAREA: 1 };
  var marked = [];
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

  function type() {
    var p = prog();
    marked.forEach(function (el) {
      el.removeAttribute('data-ws'); el.removeAttribute('data-ws-s');
      el.style.removeProperty('--wsfs'); el.style.removeProperty('--wslh'); el.style.removeProperty('--wsls');
    });
    var els = collect(), info = [];
    els.forEach(function (el) {
      var c = getComputedStyle(el);
      var blk = null;
      if (c.display.indexOf('inline') === 0) {
        var b = el.parentElement, hops = 0;
        while (b && b !== document.body && hops++ < 4) {
          var bc = getComputedStyle(b);
          if (bc.display.indexOf('inline') !== 0) { if (parseFloat(bc.fontSize) === parseFloat(c.fontSize)) blk = b; break; }
          b = b.parentElement;
        }
      }
      info.push({ el: el, blk: blk, fam: c.fontFamily.split(',')[0], s: parseFloat(c.fontSize), ls: parseFloat(c.letterSpacing) || 0, text: el.textContent.trim() });
    });
    marked = [];
    info.forEach(function (i) {
      var kind = kindOf(i.fam);
      if (kind === 'hand') return;
      var el = i.el;
      el.setAttribute('data-ws', kind);
      marked.push(el);
      // eyebrow: tracked, upper-case mono label
      if (kind === 'mono' && i.s >= 11 && i.ls >= i.s * 0.04 && isUpperLabel(i.text) && el.children.length === 0) {
        if (!eyebrows.has(el)) {
          eyebrows.add(el);
          for (var k = 0; k < el.childNodes.length; k++) if (el.childNodes[k].nodeType === 3) el.childNodes[k].nodeValue = sentence(el.childNodes[k].nodeValue);
          var disp = getComputedStyle(el).display;
          if (disp === 'block' || disp === 'flex') el.setAttribute('data-ws-eb', 'b'); else el.setAttribute('data-ws-eb', '');
        }
      }
      var r = role(kind, i.s, p);
      if (!r) return;
      var fs = r.fs;
      if (r.cap) fs = Math.min(fs, i.s * r.cap);
      [el, i.blk].forEach(function (t) {
        if (!t) return;
        if (t !== el) { t.setAttribute('data-ws', kind); marked.push(t); }
        t.setAttribute('data-ws-s', '');
        t.style.setProperty('--wsfs', px(fs));
        t.style.setProperty('--wslh', String(r.lh));
        t.style.setProperty('--wsls', r.ls);
      });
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
      d.style.setProperty('--ws-lines', c.backgroundImage);
      d.style.setProperty('--ws-lines-size', c.backgroundSize);
      d.style.setProperty('--ws-lines-pos', c.backgroundPosition);
      d.setAttribute('data-ws-grid', '');
    });
  }

  var timer = 0;
  function all() { try { type(); grids(); } catch (e) { if (window.console) console.warn('ws-overlay', e); } }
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
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
