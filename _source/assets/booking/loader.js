/* Blue Laundry — mounts the booking form directly in the page (no iframe). */
(function () {
  var P = '#bl-booking';
  var host = document.getElementById('bl-booking');
  if (!host || host.getAttribute('data-loaded')) return;
  host.setAttribute('data-loaded', '1');
  var SRC = host.getAttribute('data-src');
  var LANGS = ['vi', 'en', 'ko', 'ru', 'zh', 'ja'];
  var lang = (host.getAttribute('data-lang') || document.documentElement.lang || 'vi').slice(0, 2);
  window.__blLang = LANGS.indexOf(lang) >= 0 ? lang : 'en';

  function scopeSel(sel) {
    return sel.split(',').map(function (s) {
      s = s.trim();
      if (!s) return s;
      if (/^(:root|html|body)$/.test(s)) return P;
      s = s.replace(/^(html\s+body|html|body|:root)\s+/, '');
      return P + ' ' + s;
    }).join(', ');
  }
  function walk(rules) {
    var out = '';
    for (var i = 0; i < rules.length; i++) {
      var r = rules[i];
      if (r.type === 1) out += scopeSel(r.selectorText) + '{' + r.style.cssText + '}\n';
      else if (r.type === 4) out += '@media ' + r.media.mediaText + '{' + walk(r.cssRules) + '}\n';
      else if (r.type === 12) out += '@supports ' + r.conditionText + '{' + walk(r.cssRules) + '}\n';
      else if (r.type !== 5) out += r.cssText + '\n';
    }
    return out;
  }
  // site classes that share a name with form classes are reset inside the form
  function siteResets(classes) {
    var out = {};
    function scan(list) {
      for (var i = 0; i < list.length; i++) {
        var r = list[i];
        if (r.cssRules && !r.selectorText) { scan(r.cssRules); continue; }
        if (!r.selectorText || !r.style) continue;
        r.selectorText.split(',').forEach(function (s) {
          var last = s.trim().split(/[\s>+~]+/).pop();
          var pm = last.match(/::?(before|after)\b/);
          (last.match(/\.([\w-]+)/g) || []).forEach(function (c) {
            c = c.slice(1);
            if (classes.indexOf(c) < 0) return;
            var key = P + ' .' + c + (pm ? '::' + pm[1] : '');
            out[key] = out[key] || {};
            for (var p = 0; p < r.style.length; p++) out[key][r.style[p]] = 1;
          });
        });
      }
    }
    for (var i = 0; i < document.styleSheets.length; i++) {
      var sh = document.styleSheets[i];
      if (sh.ownerNode && sh.ownerNode.id === 'bl-booking-style') continue;
      try { scan(sh.cssRules); } catch (e) {}
    }
    var css = '';
    for (var key in out) css += key + '{' + Object.keys(out[key]).map(function (p) { return p + ':revert'; }).join(';') + '}\n';
    return css;
  }

  fetch(SRC, { cache: 'no-cache' }).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.text();
  }).then(function (html) {
    var d = new DOMParser().parseFromString(html, 'text/html');
    var css = Array.prototype.map.call(d.querySelectorAll('style'), function (s) { return s.textContent; }).join('\n');
    css = css.replace(/@import[^;]+;/g, '');
    var sheet = new CSSStyleSheet();
    sheet.replaceSync(css);
    var classes = [];
    html.replace(/class(?:Name)?\s*[=:]\s*["'`]([^"'`]+)["'`]/g, function (m, v) { classes = classes.concat(v.split(/\s+/)); return m; });
    html.replace(/classList\.(?:add|toggle|remove)\(\s*['"]([\w-]+)/g, function (m, v) { classes.push(v); return m; });
    classes = classes.filter(function (c) { return /^[a-z][\w-]*$/i.test(c); });
    var st = document.createElement('style');
    st.id = 'bl-booking-style';
    st.textContent = siteResets(classes) + walk(sheet.cssRules) +
      P + '{font-size:16px;text-align:left;--font-display:var(--font);--font-body:var(--font);font-family:var(--font)}\n' +
      P + ' .service-card-top{padding-right:44px}\n' +
      P + ' .service-check{pointer-events:none}\n' +
      P + ' .modal-overlay{z-index:100000}\n' +
      P + ' .mobile-bar{z-index:1450}\n';
    document.head.appendChild(st);

    host.innerHTML = '';
    host.classList.add('notranslate');
    host.setAttribute('translate', 'no');
    Array.prototype.forEach.call(d.body.children, function (el) {
      if (el.tagName !== 'SCRIPT') host.appendChild(document.importNode(el, true));
    });
    Array.prototype.forEach.call(d.querySelectorAll('script'), function (s) {
      var n = document.createElement('script');
      n.textContent = s.textContent;
      host.appendChild(n);
    });
    if (typeof window.setLanguage === 'function') window.setLanguage(window.__blLang);
    host.animate && host.animate([{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], { duration: 500, easing: 'cubic-bezier(.2,.8,.2,1)' });
  }).catch(function () {
    var f = host.querySelector('.bl-fallback');
    if (f) f.hidden = false;
    var s = host.querySelector('.bl-skel');
    if (s) s.remove();
  });
})();
