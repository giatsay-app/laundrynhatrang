/* Blue Laundry — giatsayblue.com */
(function () {
  var d = document, root = d.documentElement;
  root.classList.add('js');

  // header shadow on scroll + back-to-top
  var header = d.querySelector('.site-header'), toTop = d.querySelector('.to-top');
  function onScroll() {
    var y = window.scrollY || 0;
    if (header) header.classList.toggle('scrolled', y > 10);
    if (toTop) toTop.classList.toggle('show', y > 600);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (toTop) toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });

  // mobile menu
  var burger = d.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = d.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
  });
  d.querySelectorAll('.menu a').forEach(function (a) {
    a.addEventListener('click', function () { d.body.classList.remove('menu-open'); });
  });

  d.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      d.body.classList.remove('menu-open');
      var f = d.querySelector('.fab'); if (f) f.classList.remove('open');
    }
  });

  // floating contact
  var fab = d.querySelector('.fab');
  if (fab) {
    var ft = fab.querySelector('.fab-toggle');
    ft.addEventListener('click', function (e) {
      e.stopPropagation();
      var o = fab.classList.toggle('open');
      ft.setAttribute('aria-expanded', o);
    });
    d.addEventListener('click', function (e) { if (!fab.contains(e.target)) fab.classList.remove('open'); });
  }

  // reveal on scroll
  var els = d.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add('in'); });

  // hero bubbles
  var bub = d.querySelector('.bubbles');
  if (bub && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    for (var i = 0; i < 16; i++) {
      var b = d.createElement('i'), s = 10 + Math.random() * 46;
      b.style.cssText = 'width:' + s + 'px;height:' + s + 'px;left:' + (Math.random() * 100) + '%;animation-duration:' + (9 + Math.random() * 12) + 's;animation-delay:' + (-Math.random() * 18) + 's';
      bub.appendChild(b);
    }
  }

  // smooth FAQ open/close
  d.querySelectorAll('.faq details').forEach(function (det) {
    var sum = det.querySelector('summary'), ans = det.querySelector('.ans');
    if (!sum || !ans || !ans.animate) return;
    sum.addEventListener('click', function (e) {
      e.preventDefault();
      if (det.open) {
        var h = ans.offsetHeight;
        ans.animate([{ height: h + 'px', opacity: 1 }, { height: '0px', opacity: 0 }], { duration: 280, easing: 'ease' }).onfinish = function () { det.open = false; };
      } else {
        det.open = true;
        var h2 = ans.offsetHeight;
        ans.animate([{ height: '0px', opacity: 0 }, { height: h2 + 'px', opacity: 1 }], { duration: 320, easing: 'cubic-bezier(.2,.8,.2,1)' });
      }
    });
  });

  // lazy map
  d.querySelectorAll('.map[data-src]').forEach(function (m) {
    function load() {
      if (m.querySelector('iframe')) return;
      var f = d.createElement('iframe');
      f.src = m.getAttribute('data-src'); f.loading = 'lazy'; f.title = m.getAttribute('data-title') || 'Map';
      f.referrerPolicy = 'no-referrer-when-downgrade'; f.allowFullscreen = true;
      m.appendChild(f);
      f.addEventListener('load', function () { var p = m.querySelector('.map-ph'); if (p) p.remove(); });
    }
    if ('IntersectionObserver' in window) {
      var mo = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { load(); mo.disconnect(); } }, { rootMargin: '300px' });
      mo.observe(m);
    } else load();
  });

  // language dock: remember the choice and gently highlight the visitor's own language
  var dock = d.querySelector('.tb-langs');
  if (dock) {
    var cur = root.lang.slice(0, 2), seen = null;
    try { seen = localStorage.getItem('bl_lang'); } catch (e) {}
    dock.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { try { localStorage.setItem('bl_lang', a.getAttribute('hreflang')); } catch (e) {} });
    });
    var pref = (navigator.languages || [navigator.language || '']).map(function (l) { return (l || '').slice(0, 2).toLowerCase(); });
    for (var k = 0; k < pref.length; k++) {
      if (['vi', 'en', 'ru', 'ko', 'zh', 'ja'].indexOf(pref[k]) >= 0) {
        if (!seen && pref[k] !== cur) { var s2 = dock.querySelector('a[hreflang="' + pref[k] + '"]'); if (s2) s2.classList.add('suggest'); }
        break;
      }
    }
  }
  // Google Analytics: count calls, chats and directions taps
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || !window.gtag) return;
    var h = a.getAttribute('href') || '', ev = null, ch = null;
    if (h.indexOf('tel:') === 0) { ev = 'click_call'; ch = 'phone'; }
    else if (h.indexOf('zalo.me') >= 0) { ev = 'click_chat'; ch = 'zalo'; }
    else if (h.indexOf('wa.me') >= 0) { ev = 'click_chat'; ch = 'whatsapp'; }
    else if (h.indexOf('m.me') >= 0) { ev = 'click_chat'; ch = 'messenger'; }
    else if (h.indexOf('kakao') >= 0) { ev = 'click_chat'; ch = 'kakaotalk'; }
    else if (h.indexOf('google.com/maps') >= 0) { ev = 'click_directions'; ch = 'google_maps'; }
    if (ev) { try { gtag('event', ev, { channel: ch, lang: root.lang.slice(0, 2) }); } catch (x) {} }
  }, true);
  var yr = d.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();
})();
