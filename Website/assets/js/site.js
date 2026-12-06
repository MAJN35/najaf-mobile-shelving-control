/* Najaf Museum · Mobile Shelving Control — site script (EN + AR). Vanilla JS, no dependencies. */
(function (root) {
  'use strict';

  /* ===================================================================
     Shelving model (pure logic, no DOM) — Group A: 10 aisles, carriages AN..AF
     Units 0..10: 0 = fixed end (left), 1..9 = carriages AN..AF, 10 = fixed end (right).
     Aisle j (1..10) lies between unit j-1 and unit j.
     off[i] = how far unit i is shifted right, 0..1 (in "aisle widths"). off[0] = 0, off[10] = 1.
     Width of aisle j = off[j] - off[j-1]. Exactly one aisle is fully open at rest.
     =================================================================== */
  var NAMES = ['AN', 'AM', 'AL', 'AK', 'AJ', 'AI', 'AH', 'AG', 'AF'];
  var EPS = 1e-6;

  function ShelvingModel(opts) {
    opts = opts || {};
    this.n = 10;
    this.speed = opts.speed || 0.5;          // aisle widths per second
    this.reset(opts.open || 7);
  }
  ShelvingModel.prototype.reset = function (openAisle) {
    this.off = [];
    for (var i = 0; i <= this.n; i++) this.off[i] = i < openAisle ? 0 : 1;
    this.off[0] = 0; this.off[this.n] = 1;
    this.target = null; this.state = 'ready'; this.person = null; this.opening = null;
  };
  ShelvingModel.prototype.width = function (j) { return this.off[j] - this.off[j - 1]; };
  ShelvingModel.prototype.openAisle = function () {
    for (var j = 1; j <= this.n; j++) if (this.width(j) > 1 - EPS) return j;
    return null;
  };
  ShelvingModel.prototype.widest = function () {
    var best = null, w = 0;
    for (var j = 1; j <= this.n; j++) if (this.width(j) > w + EPS) { w = this.width(j); best = j; }
    return { aisle: best, width: w };
  };
  ShelvingModel.prototype.targetFor = function (k) {
    var t = [];
    for (var i = 0; i <= this.n; i++) t[i] = i < k ? 0 : 1;
    t[0] = 0; t[this.n] = 1;
    return t;
  };
  /* Would moving to target t shrink aisle j? */
  ShelvingModel.prototype.shrinks = function (t, j) {
    return (t[j] - t[j - 1]) < this.width(j) - EPS;
  };
  ShelvingModel.prototype.moving = function () {
    var list = [], dir = null;
    if (!this.target) return { list: list, dir: dir };
    for (var i = 1; i < this.n; i++) {
      if (Math.abs(this.off[i] - this.target[i]) > EPS) {
        list.push(i);
        dir = this.target[i] > this.off[i] ? 'right' : 'left';
      }
    }
    return { list: list, dir: dir };
  };
  /* Open aisle k. Returns {ok, reason?} — reasons: invalid, group_busy, already_open, aisle_occupied */
  ShelvingModel.prototype.request = function (k) {
    if (!(k >= 1 && k <= this.n)) return { ok: false, reason: 'invalid' };
    if (this.state === 'moving') return { ok: false, reason: 'group_busy' };
    if (this.width(k) > 1 - EPS) return { ok: false, reason: 'already_open' };
    var t = this.targetFor(k);
    if (this.person && this.shrinks(t, this.person)) return { ok: false, reason: 'aisle_occupied', aisle: this.person };
    this.target = t; this.state = 'moving'; this.opening = k;
    var m = this.moving();
    return { ok: true, list: m.list, dir: m.dir };
  };
  ShelvingModel.prototype.stop = function () {
    var was = this.state === 'moving';
    this.target = null; this.opening = null;
    this.state = was ? 'stopped' : (this.state === 'stopped' ? 'stopped' : 'ready');
    return was;
  };
  /* Advance dt seconds. Returns 'arrived' when a movement finishes. */
  ShelvingModel.prototype.tick = function (dt) {
    if (this.state !== 'moving' || !this.target) return null;
    var step = this.speed * dt, done = true;
    for (var i = 1; i < this.n; i++) {
      var d = this.target[i] - this.off[i];
      if (Math.abs(d) <= step) this.off[i] = this.target[i];
      else { this.off[i] += d > 0 ? step : -step; done = false; }
    }
    if (done) { this.target = null; this.state = 'ready'; var k = this.opening; this.opening = null; return { arrived: k }; }
    return null;
  };
  /* Person enters the widest open aisle (needs >= half width), or leaves. */
  ShelvingModel.prototype.setPerson = function (on) {
    if (!on) { var was = this.person; this.person = null; return { ok: true, aisle: was }; }
    var w = this.widest();
    if (!w.aisle || w.width < 0.5) return { ok: false, reason: 'no_open_aisle' };
    this.person = w.aisle;
    if (this.state === 'moving' && this.shrinks(this.target, w.aisle)) {
      this.stop();
      return { ok: true, aisle: w.aisle, safetyStop: true };
    }
    return { ok: true, aisle: w.aisle };
  };

  root.ShelvingModel = ShelvingModel;
  root.SHELVING_NAMES = NAMES;
  if (typeof module === 'object' && module.exports) module.exports = { ShelvingModel: ShelvingModel, NAMES: NAMES };
  if (typeof document === 'undefined') return;

  /* ===================================================================
     Page behaviour
     =================================================================== */
  var doc = document.documentElement;
  var LANG = doc.lang === 'ar' ? 'ar' : 'en';
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var STORE = 'nmsc-lang';
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }

  /* ---- Header: solid on scroll, mobile menu ---- */
  var header = $('.site-header');
  var nav = $('#site-nav');
  var menuBtn = $('.menu-btn');
  function onScroll() { if (header) header.classList.toggle('is-solid', window.scrollY > 40 || (nav && nav.classList.contains('is-open'))); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false'); onScroll();
    });
    $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { nav.classList.remove('is-open'); menuBtn.setAttribute('aria-expanded', 'false'); onScroll(); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { nav.classList.remove('is-open'); menuBtn.setAttribute('aria-expanded', 'false'); menuBtn.focus(); onScroll(); } });
  }

  /* ---- Language switch: keep section, remember choice, first-visit hint (no auto redirect) ---- */
  var langLinks = $$('a[data-lang-link]');
  langLinks.forEach(function (a) {
    a.addEventListener('click', function () { store(STORE, a.getAttribute('hreflang')); });
  });
  function setLangHash(id) {
    langLinks.forEach(function (a) { a.href = a.getAttribute('data-lang-link') + '#' + id; });
  }
  if (store(STORE) === null || store(STORE) === undefined) {
    store(STORE, LANG);
    var sw = $('.site-header .lang-switch');
    if (sw && sw.getAttribute('data-hint')) {
      sw.classList.add('is-hint');
      setTimeout(function () { sw.classList.remove('is-hint'); }, 6000);
    }
  }

  /* ---- Scrollspy ---- */
  var sections = $$('main [data-spy]');
  var navLinks = nav ? $$('a[href^="#"]', nav) : [];
  if ('IntersectionObserver' in window && sections.length) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = en.target.id;
        setLangHash(id);
        navLinks.forEach(function (a) { a.setAttribute('aria-current', a.getAttribute('href') === '#' + id ? 'true' : 'false'); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach(function (s) { spy.observe(s); });
  }
  if (location.hash) setLangHash(location.hash.slice(1));

  /* ---- Reveal on scroll ---- */
  var reveals = $$('.reveal');
  if ('IntersectionObserver' in window && !reduceMotion) {
    var ro = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); ro.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -40px 0px', threshold: 0.05 });
    reveals.forEach(function (el) { ro.observe(el); });
  } else reveals.forEach(function (el) { el.classList.add('is-in'); });

  /* ---- Generic tabs (interface gallery + code sample) ---- */
  function setupTabs(list) {
    var tabs = $$('[role="tab"]', list);
    function select(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        var p = document.getElementById(t.getAttribute('aria-controls'));
        if (p) p.hidden = !on;
      });
      if (focus) tab.focus();
      list.dispatchEvent(new CustomEvent('tabchange', { detail: tab }));
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var rtl = getComputedStyle(list).direction === 'rtl';
        var next = { ArrowRight: rtl ? -1 : 1, ArrowLeft: rtl ? 1 : -1 }[e.key];
        if (next) { e.preventDefault(); select(tabs[(i + next + tabs.length) % tabs.length], true); }
        if (e.key === 'Home') { e.preventDefault(); select(tabs[0], true); }
        if (e.key === 'End') { e.preventDefault(); select(tabs[tabs.length - 1], true); }
      });
    });
    list._select = function (name) { var t = tabs.filter(function (x) { return x.getAttribute('data-name') === name; })[0]; if (t) select(t); };
  }
  $$('[role="tablist"]').forEach(setupTabs);
  $$('[data-tab]').forEach(function (a) {
    a.addEventListener('click', function () { var l = $('#ui-tabs'); if (l && l._select) l._select(a.getAttribute('data-tab')); });
  });

  /* ---- HMI language toggle (EN / AR screen) ---- */
  $$('.seg[data-target]').forEach(function (seg) {
    var pic = document.getElementById(seg.getAttribute('data-target'));
    $$('button', seg).forEach(function (b) {
      b.addEventListener('click', function () {
        $$('button', seg).forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        var base = b.getAttribute('data-src');
        var src = $('source', pic), img = $('img', pic);
        if (src) src.srcset = base + '.webp';
        img.src = base + '.png';
        img.alt = b.getAttribute('data-alt');
        var btn = img.closest('.zoom'); if (btn) btn.setAttribute('data-full', base + '.png');
      });
    });
  });

  /* ---- Lightbox ---- */
  var lb = $('#lightbox');
  if (lb && typeof lb.showModal === 'function') {
    var lbImg = $('img', lb), lbCap = $('figcaption', lb);
    $$('.zoom').forEach(function (z) {
      z.addEventListener('click', function () {
        var img = $('img', z);
        lbImg.src = z.getAttribute('data-full') || img.currentSrc || img.src;
        lbImg.alt = img.alt;
        var fig = z.closest('figure');
        var cap = fig && $('figcaption', fig);
        lbCap.textContent = cap ? cap.textContent.replace(/\s+/g, ' ').trim() : img.alt;
        lb.showModal();
      });
    });
    $('.lightbox__close', lb).addEventListener('click', function () { lb.close(); });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.tagName === 'FIGURE') lb.close(); });
  }

  /* ---- Code copy ---- */
  $$('.copy').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var box = btn.closest('.code');
      var pre = $$('pre', box).filter(function (p) { return !p.hidden; })[0];
      var text = pre ? pre.textContent : '';
      var label = $('.copy__label', btn), orig = label.textContent;
      function done() { btn.classList.add('is-done'); label.textContent = btn.getAttribute('data-done'); setTimeout(function () { btn.classList.remove('is-done'); label.textContent = orig; }, 1800); }
      function fallback() {
        var ta = document.createElement('textarea'); ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); } catch (e) {} document.body.removeChild(ta); done();
      }
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, fallback); else fallback();
    });
  });

  /* ===================================================================
     Live demo UI
     =================================================================== */
  var T = {
    en: {
      aisle: 'Aisle', fixed: 'Fixed', open: 'Open', opening: 'Opening…', closing: 'Closing…', occupied: 'Person in aisle', partly: 'Partly open',
      ready: 'Ready', moving: 'Moving', stopped: 'Stopped',
      right: 'right', left: 'left',
      movingDesc: function (a, d) { return 'Carriages ' + a + ' moving ' + d; },
      srcScreen: 'Screen', srcSensor: 'Sensor', srcSystem: 'PLC',
      accepted: 'Accepted', rejected: 'Rejected', info: 'Info', done: 'Done',
      reqOpen: function (n) { return 'Aisle ' + n + ' open requested'; },
      arrived: function (n) { return 'Aisle ' + n + ' is open'; },
      stopPressed: 'STOP pressed — all carriages halted',
      stopIdle: 'STOP pressed — nothing was moving',
      already: function (n) { return 'Aisle ' + n + ' is already open'; },
      personIn: function (n) { return 'Person detected in aisle ' + n; },
      personOut: function (n) { return 'Aisle ' + n + ' clear'; },
      noAisle: 'No aisle is open wide enough to walk into',
      safety: function (n) { return 'Safety stop — person entered aisle ' + n; },
      reset: 'Demo reset — aisle 7 open',
      stageLabel: function (s) { return 'Top view of Group A. ' + s; },
      openNow: function (n) { return n ? 'Aisle ' + n + ' is open.' : 'No aisle fully open.'; },
      btnLabel: function (n) { return 'Open aisle ' + n; }
    },
    ar: {
      aisle: 'ممر', fixed: 'ثابت', open: 'مفتوح', opening: 'جارٍ الفتح…', closing: 'جارٍ الإغلاق…', occupied: 'شخص في الممر', partly: 'مفتوح جزئياً',
      ready: 'جاهز', moving: 'تتحرّك', stopped: 'متوقّف',
      right: 'لليمين', left: 'لليسار',
      movingDesc: function (a, d) { return 'العربات ' + a + ' تتحرّك ' + d; },
      srcScreen: 'الشاشة', srcSensor: 'الحسّاس', srcSystem: 'PLC',
      accepted: 'مقبول', rejected: 'مرفوض', info: 'معلومة', done: 'تمّ',
      reqOpen: function (n) { return 'طلب فتح الممر ' + n; },
      arrived: function (n) { return 'الممر ' + n + ' مفتوح'; },
      stopPressed: 'ضُغط زر الإيقاف — توقّفت جميع العربات',
      stopIdle: 'ضُغط زر الإيقاف — لا توجد حركة',
      already: function (n) { return 'الممر ' + n + ' مفتوح أصلاً'; },
      personIn: function (n) { return 'رُصد شخص في الممر ' + n; },
      personOut: function (n) { return 'الممر ' + n + ' خالٍ'; },
      noAisle: 'لا يوجد ممر مفتوح بما يكفي للدخول',
      safety: function (n) { return 'إيقاف أمان — دخل شخص الممر ' + n; },
      reset: 'إعادة ضبط العرض — الممر 7 مفتوح',
      stageLabel: function (s) { return 'منظر علوي للمجموعة A. ' + s; },
      openNow: function (n) { return n ? 'الممر ' + n + ' مفتوح.' : 'لا يوجد ممر مفتوح بالكامل.'; },
      btnLabel: function (n) { return 'فتح الممر ' + n; }
    }
  }[LANG];

  var demo = $('#shelving-demo');
  if (!demo) return;

  var G = 1.5;                 // open aisle width, in carriage widths
  var U = 11 + G;              // total stage width in carriage widths
  var model = new ShelvingModel({ open: 7, speed: 1 / 2.2 });
  var stage = $('.stage', demo);
  var statusEl = $('.demo__status', demo);
  var movingEl = $('.demo__moving', demo);
  var logList = $('.log ol', demo);
  var personSwitch = $('.switch', demo);
  var arrowSvg = '<svg class="arrow" viewBox="0 0 26 16" aria-hidden="true"><path d="M2 8h20M15 2l7 6-7 6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var personSvg = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="7.5" r="4" fill="#3a2c05"/><path d="M4 21c.8-4.4 4-6.5 8-6.5s7.2 2.1 8 6.5z" fill="#3a2c05"/></svg>';

  var units = [], aisles = [], sensors = [], nums = [];
  function el(tag, cls, html) { var e = document.createElement(tag); e.className = cls; if (html) e.innerHTML = html; return e; }
  var floor = el('div', 'stage__floor'); stage.appendChild(floor);
  for (var j = 1; j <= 10; j++) {
    var a = el('div', 'aisle', '<span class="aisle__label"></span><span class="aisle__state"></span><span class="aisle__person">' + personSvg + '</span>');
    stage.appendChild(a); aisles[j] = a;
    var s = el('div', 'sensor'); stage.appendChild(s); sensors[j] = s;
    var nn = el('div', 'aisle-no'); nn.textContent = j; stage.appendChild(nn); nums[j] = nn;
  }
  for (var i = 0; i <= 10; i++) {
    var fixed = i === 0 || i === 10;
    var u = el('div', 'unit' + (fixed ? ' unit--fixed' : ''), fixed ? T.fixed : arrowSvg + '<span>' + NAMES[i - 1] + '</span>');
    u.style.width = 'calc(' + (100 / U) + '% - 4px)';
    stage.appendChild(u); units[i] = u;
  }
  var btns = $$('.aisle-btn', demo);
  btns.forEach(function (b) { b.setAttribute('aria-label', T.btnLabel(b.getAttribute('data-aisle'))); });

  function pct(x) { return (x / U * 100) + '%'; }
  function clock() {
    var d = new Date();
    return [d.getHours(), d.getMinutes(), d.getSeconds()].map(function (v) { return (v < 10 ? '0' : '') + v; }).join(':');
  }
  function log(msg, src, resCls, resText, code) {
    var li = document.createElement('li');
    li.innerHTML = '<time></time><span class="msg"></span><span class="chip"></span><span class="res"></span>';
    li.children[0].textContent = clock();
    li.children[1].textContent = msg;
    li.children[2].textContent = src;
    var r = li.children[3]; r.className = 'res res--' + resCls; r.textContent = resText;
    if (code) { var c = document.createElement('code'); c.textContent = code; c.setAttribute('dir', 'ltr'); r.appendChild(document.createTextNode(' ')); r.appendChild(c); }
    logList.insertBefore(li, logList.firstChild);
    while (logList.children.length > 8) logList.removeChild(logList.lastChild);
  }
  function movingText() {
    var m = model.moving();
    if (!m.list.length) return '';
    var first = NAMES[m.list[0] - 1], last = NAMES[m.list[m.list.length - 1] - 1];
    var names = m.list.length > 1 ? first + '–' + last : first;
    return T.movingDesc(names, T[m.dir]);
  }

  function render() {
    var off = model.off, mv = model.moving(), movingSet = {};
    mv.list.forEach(function (i) { movingSet[i] = true; });
    for (var i = 0; i <= 10; i++) {
      var u = units[i];
      u.style.left = 'calc(' + pct(i + off[i] * G) + ' + 2px)';
      if (i > 0 && i < 10) {
        u.classList.toggle('is-moving', !!movingSet[i]);
        if (movingSet[i]) u.setAttribute('data-dir', mv.dir); else u.removeAttribute('data-dir');
      }
    }
    var open = model.openAisle();
    for (var j = 1; j <= 10; j++) {
      var w = model.width(j), left = j + off[j - 1] * G, a = aisles[j];
      a.style.left = pct(left); a.style.width = pct(w * G);
      a.classList.toggle('is-open', w > 0.04);
      a.classList.toggle('is-narrow', w < 0.62);
      a.classList.toggle('is-occupied', model.person === j);
      var state = model.person === j ? T.occupied
        : (model.state === 'moving' && model.opening === j) ? T.opening
        : (model.state === 'moving' && model.target && model.shrinks(model.target, j)) ? T.closing
        : w > 1 - EPS ? T.open : T.partly;
      a.children[0].textContent = T.aisle + ' ' + j;
      a.children[1].textContent = state;
      var c = pct(left + w * G / 2);
      sensors[j].style.left = c; nums[j].style.left = c;
      sensors[j].classList.toggle('is-on', model.person === j);
      nums[j].classList.toggle('is-open', open === j);
    }
    btns.forEach(function (b) {
      var k = +b.getAttribute('data-aisle');
      var on = model.state === 'moving' ? model.opening === k : open === k;
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.classList.toggle('has-person', model.person === k);
    });
    statusEl.setAttribute('data-state', model.state);
    statusEl.textContent = T[model.state];
    movingEl.textContent = movingText();
    personSwitch.setAttribute('aria-checked', model.person ? 'true' : 'false');
    stage.setAttribute('aria-label', T.stageLabel(T.openNow(open)));
  }

  var raf = null, last = 0;
  function frame(now) {
    var dt = Math.min(0.05, (now - last) / 1000); last = now;
    var r = model.tick(reduceMotion ? 10 : dt);
    render();
    if (r && r.arrived) log(T.arrived(r.arrived), T.srcSystem, 'ok', T.done);
    if (model.state === 'moving') raf = requestAnimationFrame(frame); else raf = null;
  }
  function run() { if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); } }

  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      var k = +b.getAttribute('data-aisle');
      var r = model.request(k);
      if (r.ok) { log(T.reqOpen(k), T.srcScreen, 'ok', T.accepted); run(); }
      else if (r.reason === 'already_open') log(T.already(k), T.srcScreen, 'info', T.info);
      else log(T.reqOpen(k), T.srcScreen, 'no', T.rejected, r.reason);
      render();
    });
  });
  $('.stop-btn', demo).addEventListener('click', function () {
    var was = model.stop();
    log(was ? T.stopPressed : T.stopIdle, T.srcScreen, was ? 'stop' : 'info', was ? T.stopped : T.info);
    render();
  });
  personSwitch.addEventListener('click', function () {
    var want = personSwitch.getAttribute('aria-checked') !== 'true';
    var r = model.setPerson(want);
    if (!want) { if (r.aisle) log(T.personOut(r.aisle), T.srcSensor, 'info', T.info); }
    else if (!r.ok) log(T.noAisle, T.srcSensor, 'info', T.info);
    else {
      log(T.personIn(r.aisle), T.srcSensor, 'info', T.info);
      if (r.safetyStop) log(T.safety(r.aisle), T.srcSystem, 'stop', T.stopped);
    }
    render();
  });
  $('.reset-btn', demo).addEventListener('click', function () {
    model.reset(7); render(); log(T.reset, T.srcSystem, 'info', T.info);
  });

  render();
  log(T.arrived(7), T.srcSystem, 'ok', T.ready);
})(typeof window !== 'undefined' ? window : globalThis);
