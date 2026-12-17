#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the static Blue Laundry website into ./build  (python3 gen.py [--preview])."""
import html, json, os, re, sys, posixpath
from content import *
from articles import A, DATE as ADATE, IMG as AIMG

PREVIEW = '--preview' in sys.argv      # links end in index.html so the site works from any host
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preview' if PREVIEW else 'build')
VERSION = '20261217'
TODAY = '2026-12-10'
ARTICLES = ['a1', 'a2', 'a3']
E = html.escape

SEARCH_META = '<meta name="claude:search" content="Website preview for Blue Laundry, a laundry shop in Nha Trang, Vietnam. Multi-page site in six languages with prices, online booking form, FAQ, blog and contact details. Blue and coral design with animations.">'
# ---------------- helpers ----------------
def path_of(page, lang):
    s = SLUG[page][lang]
    p = ('' if lang == 'vi' else lang + '/') + (s + '/' if s else '')
    return p  # '' = site root

def abs_url(page, lang):
    return SITE + '/' + path_of(page, lang)

def rel(frm, to):
    """relative link from page directory `frm` ('' or 'en/prices/') to directory or file `to`."""
    r = posixpath.relpath(to.rstrip('/') or '.', frm.rstrip('/') or '.')
    if to == '' or to.endswith('/'):
        r = './' if r == '.' else r + '/'
        if PREVIEW:
            r += 'index.html'
    return r

def asset(frm, p):
    return rel(frm, 'assets/' + p) + '?v=' + VERSION if p.endswith(('.css', '.js')) else rel(frm, 'assets/' + p)

def fill(s, lang, frm):
    d = {k: money(v, lang) for k, v in PRICE.items()}
    d['ex4kg'] = money(PRICE['over2'] * 4, lang)
    d['phone'] = PHONE_VN if lang == 'vi' else PHONE_INTL
    for pg in ['book', 'prices', 'contact', 'faq']:
        d[pg] = rel(frm, path_of(pg, lang))
    return s.format(**d)

DFMT = {'vi': lambda y, m, d: f'{d}/{m}/{y}', 'en': lambda y, m, d: f'{['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(m)-1]} {int(d)}, {y}',
        'ru': lambda y, m, d: f'{d}.{m}.{y}', 'ko': lambda y, m, d: f'{y}. {int(m)}. {int(d)}.', 'zh': lambda y, m, d: f'{y}年{int(m)}月{int(d)}日', 'ja': lambda y, m, d: f'{y}年{int(m)}月{int(d)}日'}
def fdate(s, lang):
    y, m, d = s.split('-'); return DFMT[lang](y, m, d)

def picture(frm, name, alt, cls='', w=None, h=None, eager=False, sizes=None):
    sm = ''
    if name == 'hero-laundry':
        sm = f'<source type="image/webp" media="(max-width:700px)" srcset="{asset(frm, "img/hero-laundry-sm.webp")}">'
    return (f'<picture>{sm}<source type="image/webp" srcset="{asset(frm, "img/" + name + ".webp")}">'
            f'<img src="{asset(frm, "img/" + name + ".jpg")}" alt="{E(alt)}"' + (f' class="{cls}"' if cls else '') +
            (f' width="{w}" height="{h}"' if w else '') + (' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"') + '></picture>')

IMG_SIZE = {'hero-laundry': (1600, 841), 'machine-room': (1400, 700), 'folding': (1400, 788)}

# ---------------- icons (own line icons) ----------------
I = {
 'basket': '<path d="M3 9h18l-1.6 10.2A2 2 0 0 1 17.4 21H6.6a2 2 0 0 1-2-1.8L3 9z"/><path d="M8 9l4-6 4 6"/><path d="M9 13v4M15 13v4"/>',
 'scale': '<rect x="3" y="4" width="18" height="17" rx="3"/><path d="M8 4a4 4 0 0 0 8 0"/><circle cx="12" cy="13" r="4"/><path d="M12 13l2-2"/>',
 'bed': '<path d="M3 18V8M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="2"/>',
 'iron': '<path d="M3 17h17v-3a6 6 0 0 0-6-6H8"/><path d="M8 8l-1 4H4l-1 5"/><path d="M7 20h0M12 20h0M17 20h0"/>',
 'shoe': '<path d="M3 16V9l4 1 3 3 5 1 5 2v2H3z"/><path d="M3 19h18"/><path d="M9 12l1-2M12 13l1-2"/>',
 'scooter': '<circle cx="6" cy="17" r="3"/><circle cx="18" cy="17" r="3"/><path d="M6 17h7l3-7h3"/><path d="M14 6h3l2 4"/><path d="M9 11h4"/>',
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 'pin': '<path d="M12 21s-7-6.1-7-11.5A7 7 0 0 1 19 9.5C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'chat': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1.1-4.4A8 8 0 1 1 21 12z"/><path d="M8 11h.01M12 11h.01M16 11h.01"/>',
 'x': '<path d="M6 6l12 12M18 6L6 18"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'chev': '<path d="M6 9l6 6 6-6"/>',
 'up': '<path d="M12 19V5M5 12l7-7 7 7"/>',
 'tag': '<path d="M3 12V4h8l10 10-8 8L3 12z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
 'truck': '<path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 'sparkle': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 17l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>',
 'drop': '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
 'leaf': '<path d="M5 19c8 0 14-6 14-14-8 0-14 6-14 14z"/><path d="M5 19l8-8"/>',
 'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-4.5"/>',
 'smile': '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5a4.5 4.5 0 0 0 7 0M9 9.5h.01M15 9.5h.01"/>',
 'lang': '<path d="M4 5h9M8.5 3v2M6 5c0 4 3 7 7 8M11 5c0 4-3 8-7 9"/><path d="M13 21l4-9 4 9M14.5 18h5"/>',
}
def icon(n, cls=''):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true"' + (f' class="{cls}"' if cls else '') + f'>{I[n]}</svg>')

KAKAO_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 4C6.9 4 3 7.2 3 11.1c0 2.5 1.6 4.7 4.1 5.9l-.9 3.3c-.1.3.3.6.6.4l3.9-2.6c.4 0 .8.1 1.3.1 5.1 0 9-3.2 9-7.1S17.1 4 12 4z"/></svg>'

# ---------------- layout ----------------
def hreflangs(page):
    out = [f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{abs_url(page, l)}">' for l in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{abs_url(page, "en")}">')
    return '\n'.join(out)

def head(lang, page, frm, title, desc, img='og-image.jpg', ld=None, ogtype='website', noindex=False):
    can = abs_url(page, lang) if page else SITE + '/404.html'
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld or []))
    return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
{SEARCH_META if PREVIEW else ''}
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'}
<link rel="canonical" href="{can}">
{hreflangs(page) if page else ''}
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Blue Laundry">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{can}">
<meta property="og:image" content="{SITE}/assets/img/{img}">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B3954">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="{rel(frm, 'favicon.ico')}" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{asset(frm, 'img/icon-32.png')}">
<link rel="apple-touch-icon" href="{asset(frm, 'img/icon-180.png')}">
<link rel="manifest" href="{rel(frm, 'site.webmanifest')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap">
<link rel="stylesheet" href="{asset(frm, 'css/site.css')}">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA_ID}');</script>
{lds}</head>
'''

def header(lang, page, frm):
    u = UI[lang]
    items = ''
    for p in MENU:
        cur = ' aria-current="page"' if p == page or (page in ARTICLES and p == 'blog') else ''
        items += f'<li><a href="{rel(frm, path_of(p, lang))}"{cur}>{E(u["nav"][p])}</a></li>'
    items += f'<li class="menu-cta"><a href="{rel(frm, path_of("book", lang))}">{E(u["book_now"])}</a></li>'
    langs = ''
    for l in LANGS:
        tgt = page if page else 'home'
        cur = ' aria-current="true"' if l == lang else ''
        langs += f'<a href="{rel(frm, path_of(tgt, l))}" hreflang="{l}" lang="{HTML_LANG[l]}" title="{LANG_NAME[l]}"{cur}>{LANG_SHORT[l]}</a>'
    return f'''<body>
<a class="skip" href="#main">{E(u['skip'])}</a>
<header class="site-header">
 <div class="topbar"><div class="container tb-in">
  <span class="tb-info">{icon('clock')}{E(u['hours'])}<a href="tel:{PHONE}">{icon('phone')}{PHONE_VN if lang == 'vi' else PHONE_INTL}</a></span>
  <nav class="tb-langs" aria-label="{E(u['lang_label'])}">{icon('globe')}{langs}</nav>
 </div></div>
 <div class="container nav">
  <a class="brand" href="{rel(frm, path_of('home', lang))}" aria-label="Blue Laundry">
   <picture><source type="image/webp" srcset="{asset(frm, 'img/logo-sm.webp')}"><img src="{asset(frm, 'img/logo-sm.png')}" alt="Blue Laundry" width="44" height="49"></picture>
   <span class="bn">Blue Laundry<small>{E(u['brand_sub'])}</small></span>
  </a>
  <nav aria-label="Menu" style="margin-left:auto"><ul class="menu" id="menu">{items}</ul></nav>
  <div class="nav-actions">
   <a class="btn btn-primary btn-sm btn-book" href="{rel(frm, path_of('book', lang))}">{E(u['book_now'])}</a>
   <button class="burger" type="button" aria-label="{E(u['menu'])}" aria-controls="menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
 </div>
</header>
'''

def footer(lang, page, frm):
    u = UI[lang]
    links = ''.join(f'<li><a href="{rel(frm, path_of(p, lang))}">{E(u["nav"][p])}</a></li>' for p in ['home', 'about', 'prices', 'book', 'blog', 'faq', 'contact', 'policy'])
    svcs = ''.join(f'<li><a href="{rel(frm, path_of("prices", lang))}">{E(s["name"][lang])}</a></li>' for s in SERVICES)
    tgt = page if page else 'home'
    fl = ''.join(f'<a href="{rel(frm, path_of(tgt, l))}" hreflang="{l}" lang="{HTML_LANG[l]}">{LANG_NAME[l]}</a>' for l in LANGS)
    phone_disp = PHONE_VN if lang == 'vi' else PHONE_INTL
    fab_items = [
        ('tel:' + PHONE, f'<span class="bub phone">{icon("phone")}</span>', u['call']),
        (ZALO, f'<span class="bub zalo"><img src="{asset(frm, "img/zalo.png")}" alt="" width="30" height="30"></span>', 'Zalo'),
        (WHATSAPP, f'<span class="bub wa"><img src="{asset(frm, "img/whatsapp.png")}" alt="" width="30" height="30"></span>', 'WhatsApp'),
        (KAKAO, f'<span class="bub kakao">{KAKAO_SVG}</span>', 'KakaoTalk'),
        (MESSENGER, f'<span class="bub ms"><img src="{asset(frm, "img/messenger.png")}" alt="" width="30" height="30"></span>', 'Messenger'),
        (DIRECTIONS, f'<span class="bub maps">{icon("pin")}</span>', u['directions']),
    ]
    fab = ''.join(f'<li><a href="{h}"' + ('' if h.startswith('tel:') else ' target="_blank" rel="noopener"') + f'><span class="lbl">{E(l)}</span>{b}</a></li>' for h, b, l in fab_items)
    return f'''<footer class="site-footer">
 <div class="container foot-grid">
  <div class="foot-brand">
   <picture><source type="image/webp" srcset="{asset(frm, 'img/logo-sm.webp')}"><img src="{asset(frm, 'img/logo-sm.png')}" alt="Blue Laundry" width="64" height="72" loading="lazy"></picture>
   <p>{E(u['foot_about'])}</p>
   <div class="foot-langs">{fl}</div>
  </div>
  <div><h3>{E(u['foot_links'])}</h3><ul>{links}</ul></div>
  <div><h3>{E(u['foot_services'])}</h3><ul>{svcs}</ul></div>
  <div><h3>{E(u['foot_contact'])}</h3><ul>
   <li>{E(u['address'])}</li>
   <li>{E(u['hours_label'])}: {E(u['hours'])}</li>
   <li>{E(u['phone_label'])}: <a href="tel:{PHONE}">{phone_disp}</a></li>
   <li>{E(u['email_label'])}: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
   <li><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a></li>
  </ul></div>
 </div>
 <div class="container foot-bottom"><span>© <span id="yr">2026</span> Blue Laundry · {E(u['rights'])}</span><a href="{APP_URL}" rel="nofollow">{E(u['staff_app'])}</a></div>
</footer>
<div class="fab" id="floatContact">
 <ul class="fab-list">{fab}</ul>
 <button class="fab-toggle" type="button" aria-expanded="false" aria-label="{E(u['contact_us'])}">{icon('chat', 'chat')}{icon('x', 'x')}</button>
</div>
<button class="to-top" type="button" aria-label="{E(u['to_top'])}">{icon('up')}</button>
<script src="{asset(frm, 'js/site.js')}" defer></script>
<script src="{asset(frm, 'js/holiday.js')}" defer></script>
'''

def wave():
    return '<div class="wave" aria-hidden="true"><svg viewBox="0 0 1440 70" preserveAspectRatio="none"><path d="M0,40 C240,80 480,0 720,30 C960,60 1200,10 1440,35 L1440,70 L0,70 Z"/></svg></div>'

def page_hero(lang, page, frm, h1, lead, crumbs, cls=''):
    u = UI[lang]
    cr = f'<li><a href="{rel(frm, path_of("home", lang))}">{E(u["home_crumb"])}</a></li>'
    for p, name in crumbs:
        cr += f'<li><a href="{rel(frm, path_of(p, lang))}">{E(name)}</a></li>' if p else f'<li aria-current="page">{E(name)}</li>'
    return f'''<section class="page-hero {cls}">
 <div class="bubbles" aria-hidden="true"></div>
 <div class="container">
  <ol class="crumbs reveal">{cr}</ol>
  <h1 class="reveal">{h1}</h1>
  {f'<p class="reveal">{lead}</p>' if lead else ''}
 </div>
 {wave()}
</section>'''

def breadcrumb_ld(lang, trail):
    items = [{'@type': 'ListItem', 'position': 1, 'name': UI[lang]['home_crumb'], 'item': abs_url('home', lang)}]
    for i, (p, name) in enumerate(trail, 2):
        items.append({'@type': 'ListItem', 'position': i, 'name': name, 'item': abs_url(p, lang)})
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}

def business_ld(lang):
    return {
        '@context': 'https://schema.org', '@type': 'DryCleaningOrLaundry', '@id': SITE + '/#business',
        'name': 'Blue Laundry', 'url': abs_url('home', lang), 'image': SITE + '/assets/img/og-image.jpg',
        'logo': SITE + '/assets/img/icon-512.png', 'telephone': PHONE, 'email': EMAIL, 'priceRange': '₫',
        'description': HOME[lang]['desc'],
        'address': {'@type': 'PostalAddress', 'streetAddress': '37 Tôn Đản, Phường Lộc Thọ', 'addressLocality': 'Nha Trang',
                    'addressRegion': 'Khánh Hòa', 'addressCountry': 'VN'},
        'geo': {'@type': 'GeoCoordinates', 'latitude': GEO[0], 'longitude': GEO[1]},
        'hasMap': MAPS,
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
            'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], 'opens': '07:00', 'closes': '22:00'}],
        'sameAs': [FACEBOOK],
        'areaServed': 'Nha Trang', 'availableLanguage': ['vi', 'en', 'ru', 'ko', 'zh', 'ja'],
        'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['name'][lang]},
                        'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': PRICE[s['price']], 'priceCurrency': 'VND',
                                               'unitText': s['unit'][lang]}} for s in SERVICES],
    }

def write(path, content):
    fp = os.path.join(OUT, path, 'index.html') if not path.endswith('.html') else os.path.join(OUT, path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    content = re.sub(r'\n\s*\n', '\n', content)
    open(fp, 'w', encoding='utf-8').write(content)

def svc_cards(lang, frm, limit=None):
    out = ''
    for s in SERVICES[:limit]:
        price = money(PRICE[s['price']], lang)
        frm_txt = (FROM[lang] + ' ') if s.get('from_') and lang not in ('ko', 'zh', 'ja') else ''
        suf = (' ' + FROM[lang]) if s.get('from_') and lang in ('ko', 'zh') else ('' if not s.get('from_') or lang != 'ja' else FROM[lang])
        tag = f'<span class="tag">{"Hot" if lang != "vi" else "Phổ biến"}</span>' if s.get('tag') else ''
        out += f'''<article class="card svc reveal">{tag}<div class="icon">{icon(s['icon'])}</div><h3>{E(s['name'][lang])}</h3><p>{E(s['desc'][lang])}</p>
<div class="price">{E(frm_txt)}{E(price)}{E(suf)} <small>/ {E(s['unit'][lang])}</small></div></article>'''
    return out

def faq_html(lang, frm, items):
    return '<div class="faq">' + ''.join(
        f'<details class="reveal"><summary>{E(q)}</summary><div class="ans"><div>{fill(a, lang, frm)}</div></div></details>' for q, a in items) + '</div>'

def faq_ld(lang, frm, items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', fill(a, lang, frm))}} for q, a in items]}

def cta(lang, frm):
    h = HOME[lang]; u = UI[lang]
    return f'''<section class="section" style="padding-top:20px"><div class="container"><div class="cta-band reveal zoom">
 <div><h2>{E(h['cta_h2'])}</h2><p>{E(h['cta_p'])}</p></div>
 <div class="acts"><a class="btn btn-light" href="{rel(frm, path_of('book', lang))}">{E(u['book_now'])}</a>
 <a class="btn btn-ghost" style="background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.6)" href="tel:{PHONE}">{icon('phone')}{E(u['call_now'])}</a></div>
</div></div></section>'''

def map_block(lang):
    u = UI[lang]
    return (f'<div class="map reveal from-right" data-src="{MAP_EMBED}&hl={lang}" data-title="{E(u["map_title"])}">'
            f'<div class="map-ph"><div><div class="spinner"></div>{E(u["map_loading"])}</div></div>'
            f'<a class="map-go" href="{DIRECTIONS}" target="_blank" rel="noopener" aria-label="{E(MAP_CTA[lang])}">'
            f'<span class="map-cta">{icon("pin")}{E(MAP_CTA[lang])}<span class="arr">→</span></span></a></div>')

def post_cards(lang, frm, items):
    u = UI[lang]; out = ''
    for a in items:
        art = A[a][lang]; link = rel(frm, path_of(a, lang)); w, h = IMG_SIZE[AIMG[a]]
        out += f'''<article class="card post-card reveal"><a class="thumb" href="{link}" tabindex="-1" aria-hidden="true">{picture(frm, AIMG[a], art['title'], w=w, h=h)}</a>
<div class="body"><div class="meta"><time datetime="{ADATE[a]}">{fdate(ADATE[a], lang)}</time> · {art['mins']} {E(u['min_read'])}</div><h3><a href="{link}">{E(art['title'])}</a></h3><p>{E(art['desc'])}</p><a class="more" href="{link}">{E(u['read_more'])}</a></div></article>'''
    return out

# ---------------- pages ----------------
def build_home(lang):
    page = 'home'; frm = path_of(page, lang); h = HOME[lang]; u = UI[lang]
    chips_ic = ['truck', 'tag', 'lang']
    chips = ''.join(f'<li>{icon(chips_ic[i])}{E(c)}</li>' for i, c in enumerate(h['chips']))
    h1 = h['h1'].replace('</span>', '<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M4 14 C80 4 200 2 296 12"/></svg></span>')
    steps = ''.join(f'<div class="step reveal"><div class="num">{i}</div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(h['steps'], 1))
    why = ''.join(f'<li>{icon("check")}<span>{E(w)}</span></li>' for w in h['why'])
    w, hh = IMG_SIZE['hero-laundry']
    body = f'''<main id="main">
<section class="hero">
 <div class="bubbles" aria-hidden="true"></div>
 <div class="container hero-grid">
  <div>
   <div class="eyebrow reveal"><span class="dot"></span>{E(h['eyebrow'])}</div>
   <h1 class="reveal">{h1}</h1>
   <p class="lead reveal">{E(h['lead'])}</p>
   <div class="hero-ctas reveal">
    <a class="btn btn-primary" href="#dat-lich">{icon('basket')}{E(u['book_now'])}</a>
    <a class="btn btn-ghost" href="tel:{PHONE}">{icon('phone')}{PHONE_VN if lang == 'vi' else PHONE_INTL}</a>
   </div>
   <ul class="chips reveal">{chips}</ul>
  </div>
  <div class="hero-visual reveal zoom">
   <div class="blob">{picture(frm, 'hero-laundry', h['fc1'][0] + ' – Blue Laundry Nha Trang', w=w, h=hh, eager=True)}</div>
   <div class="float-card fc-1"><span class="ic">{icon('scale')}</span><span>{E(h['fc1'][0])}<small>{E(h['fc1'][1])}</small></span></div>
   <div class="float-card fc-2"><span class="ic">{icon('sparkle')}</span><span>{E(h['fc2'][0])}<small>{E(h['fc2'][1])}</small></span></div>
  </div>
 </div>
 {wave()}
</section>

<section class="section home-book" id="dat-lich">
 <div class="container">
  <div class="section-head reveal"><span class="kicker">{E(HOME_BOOK[lang][0])}</span><h2>{E(HOME_BOOK[lang][1])}</h2><p>{E(HOME_BOOK[lang][2])}</p></div>
  <div id="bl-booking" data-src="{rel(frm, 'assets/booking/form.html')}?v={VERSION}" data-lang="{lang}">
   <div class="bl-skel"><div><div class="spinner"></div>{E(BOOK[lang]['loading'])}</div></div>
   <p class="bl-fallback" hidden style="padding:40px 20px;text-align:center">{E(fill(BOOK[lang]['fallback'], lang, frm))}</p>
  </div>
 </div>
</section>

<section class="section" id="services">
 <div class="container">
  <div class="section-head reveal"><span class="kicker">{E(h['svc_kicker'])}</span><h2>{E(h['svc_h2'])}</h2><p>{E(h['svc_p'])}</p></div>
  <div class="grid g-3 stagger">{svc_cards(lang, frm)}</div>
  <p style="text-align:center;margin-top:34px" class="reveal"><a class="btn btn-ghost" href="{rel(frm, path_of('prices', lang))}">{E(h['see_prices'])} →</a></p>
 </div>
</section>

<section class="section section-alt">
 <div class="container">
  <div class="section-head reveal"><span class="kicker">{E(h['how_kicker'])}</span><h2>{E(h['how_h2'])}</h2></div>
  <div class="steps stagger">{steps}</div>
 </div>
</section>

<section class="section">
 <div class="container split">
  <div class="reveal from-left">{picture(frm, 'folding', h['why_h2'], w=1400, h=788)}</div>
  <div class="reveal from-right">
   <span class="kicker" style="color:var(--coral-2);font-weight:800;letter-spacing:.12em;text-transform:uppercase;font-size:.8rem">{E(h['why_kicker'])}</span>
   <h2>{E(h['why_h2'])}</h2><p style="color:var(--muted)">{E(h['why_p'])}</p>
   <ul class="checks">{why}</ul>
   <p style="margin-top:24px"><a href="{rel(frm, path_of('about', lang))}">{E(u['nav']['about'])} →</a></p>
  </div>
 </div>
</section>

<section class="section section-sky">
 <div class="container split">
  <div class="reveal from-left">
   <span class="kicker" style="color:var(--coral-2);font-weight:800;letter-spacing:.12em;text-transform:uppercase;font-size:.8rem">{E(h['area_kicker'])}</span>
   <h2>{E(h['area_h2'])}</h2><p style="color:var(--muted)">{E(h['area_p'])}</p>
   <ul class="contact-list">
    <li><a href="{DIRECTIONS}" target="_blank" rel="noopener"><span class="ci-ic">{icon('pin')}</span><span><b>{E(u['address_short'])}</b><span>{E(u['address'])}</span></span></a></li>
    <li><div class="ci"><span class="ci-ic">{icon('clock')}</span><span><b>{E(u['hours_label'])}</b><span>{E(u['hours'])}</span></span></div></li>
    <li><a href="tel:{PHONE}"><span class="ci-ic">{icon('phone')}</span><span><b>{E(u['phone_label'])}</b><span>{PHONE_VN if lang == 'vi' else PHONE_INTL}</span></span></a></li>
   </ul>
  </div>
  {map_block(lang)}
 </div>
</section>

<section class="section">
 <div class="container">
  <div class="section-head reveal"><span class="kicker">{E(h['faq_kicker'])}</span><h2>{E(h['faq_h2'])}</h2></div>
  {faq_html(lang, frm, FAQ[lang][:4])}
  <p style="text-align:center;margin-top:28px" class="reveal"><a class="btn btn-ghost" href="{rel(frm, path_of('faq', lang))}">{E(h['faq_more'])} →</a></p>
 </div>
</section>

<section class="section section-alt">
 <div class="container">
  <div class="section-head reveal"><span class="kicker">{E(h['blog_kicker'])}</span><h2>{E(h['blog_h2'])}</h2></div>
  <div class="grid g-3 stagger">{post_cards(lang, frm, ARTICLES)}</div>
 </div>
</section>
{cta(lang, frm)}
</main>'''
    site_ld = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Blue Laundry', 'url': abs_url('home', lang), 'inLanguage': HTML_LANG[lang]}
    write(frm, head(lang, page, frm, h['title'], h['desc'], ld=[business_ld(lang), site_ld, faq_ld(lang, frm, FAQ[lang][:4])]) +
          header(lang, page, frm) + body + footer(lang, page, frm) +
          f'<script src="{asset(frm, "booking/loader.js")}" defer></script>\n' + '</body>\n</html>\n')

def build_prices(lang):
    page = 'prices'; frm = path_of(page, lang); P = PRICES[lang]; u = UI[lang]
    rows = ''
    for s in SERVICES:
        pr = money(PRICE[s['price']], lang)
        if s.get('from_'):
            pr = (FROM[lang] + ' ' + pr) if lang not in ('ko', 'zh', 'ja') else (pr + ' ' + FROM[lang] if lang != 'ja' else pr + FROM[lang])
        rows += f'<tr><td><b>{E(s["name"][lang])}</b><small>{E(s["desc"][lang])}</small></td><td class="u">{E(s["unit"][lang])}</td><td class="p">{E(pr)}</td></tr>'
        if s['id'] == 'shoes':
            rows += f'<tr><td><b>{E(WHITES[lang])}</b><small>{E(WHITES_DESC[lang])}</small></td><td class="u">{E(SERVICES[0]["unit"][lang])}</td><td class="p">+{E(money(PRICE["whites"], lang))}</td></tr>'
    notes = ''.join(f'<li>{E(fill(n, lang, frm))}</li>' for n in P['notes'])
    body = f'''<main id="main">
{page_hero(lang, page, frm, E(P['h1']), E(P['lead']), [(None, u['nav']['prices'])])}
<section class="section" style="padding-top:30px"><div class="container" style="max-width:920px">
 <div class="reveal" style="overflow-x:auto"><table class="ptable"><thead><tr><th>{E(P['th'][0])}</th><th class="u">{E(P['th'][1])}</th><th class="p">{E(P['th'][2])}</th></tr></thead><tbody>{rows}</tbody></table></div>
 <div class="note reveal" style="margin-top:28px"><b>{E(P['notes_h'])}</b><ul>{notes}</ul></div>
</div></section>
<section class="section section-alt"><div class="container">
 <div class="section-head reveal"><h2>{E(P['book_h'])}</h2><p>{E(fill(P['book_p'], lang, frm))}</p></div>
 <div class="grid g-3 stagger">{svc_cards(lang, frm)}</div>
</div></section>
{cta(lang, frm)}
</main>'''
    offers = {'@context': 'https://schema.org', '@type': 'OfferCatalog', 'name': P['h1'], 'itemListElement': business_ld(lang)['makesOffer']}
    write(frm, head(lang, page, frm, P['title'], P['desc'], ld=[breadcrumb_ld(lang, [(page, u['nav']['prices'])]), offers]) +
          header(lang, page, frm) + body + footer(lang, page, frm) + '</body>\n</html>\n')

def build_book(lang):
    page = 'book'; frm = path_of(page, lang); B = BOOK[lang]; u = UI[lang]
    body = f'''<main id="main" class="book-wrap">
<h1 class="sr-only">{E(B['h1'])}</h1>
<div class="container" style="padding:28px 0 60px">
 <div id="bl-booking" data-src="{rel(frm, 'assets/booking/form.html')}?v={VERSION}" data-lang="{lang}">
  <div class="bl-skel"><div><div class="spinner"></div>{E(B['loading'])}</div></div>
  <p class="bl-fallback" hidden style="padding:40px 20px;text-align:center">{E(fill(B['fallback'], lang, frm))}<br><br><a class="btn btn-primary" href="tel:{PHONE}">{icon('phone')}{E(u['call_now'])}</a></p>
 </div>
</div>
</main>'''
    write(frm, head(lang, page, frm, B['title'], B['desc'], ld=[breadcrumb_ld(lang, [(page, u['nav']['book'])])]) +
          header(lang, page, frm) + body + footer(lang, page, frm) +
          f'<script src="{asset(frm, "booking/loader.js")}" defer></script>\n</body>\n</html>\n')

def build_about(lang):
    page = 'about'; frm = path_of(page, lang); Ab = ABOUT[lang]; u = UI[lang]; h = HOME[lang]
    vic = ['drop', 'leaf', 'sparkle', 'shield']
    vals = ''.join(f'<article class="card reveal"><div class="icon">{icon(vic[i])}</div><h3>{E(t)}</h3><p>{E(d)}</p></article>' for i, (t, d) in enumerate(Ab['values']))
    story = ''.join(f'<p>{E(p)}</p>' for p in Ab['story'])
    steps = ''.join(f'<div class="step reveal"><div class="num">{i}</div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(h['steps'], 1))
    body = f'''<main id="main">
{page_hero(lang, page, frm, E(Ab['h1']), E(Ab['lead']), [(None, u['nav']['about'])])}
<section class="section"><div class="container split">
 <div class="reveal from-left"><h2>{E(Ab['story_h'])}</h2>{story}
  <ul class="checks">{''.join(f'<li>{icon("check")}<span>{E(w)}</span></li>' for w in h['why'])}</ul></div>
 <div class="reveal from-right">{picture(frm, 'machine-room', Ab['h1'], w=1400, h=700)}</div>
</div></section>
<section class="section section-alt"><div class="container">
 <div class="section-head reveal"><h2>{E(Ab['values_h'])}</h2></div>
 <div class="grid g-4 stagger">{vals}</div>
</div></section>
<section class="section"><div class="container">
 <div class="section-head reveal"><span class="kicker">{E(h['how_kicker'])}</span><h2>{E(h['how_h2'])}</h2></div>
 <div class="steps stagger">{steps}</div>
</div></section>
{cta(lang, frm)}
</main>'''
    write(frm, head(lang, page, frm, Ab['title'], Ab['desc'], ld=[breadcrumb_ld(lang, [(page, u['nav']['about'])]), business_ld(lang)]) +
          header(lang, page, frm) + body + footer(lang, page, frm) + '</body>\n</html>\n')

def build_contact(lang):
    page = 'contact'; frm = path_of(page, lang); C = CONTACT[lang]; u = UI[lang]
    ways = [('phone', 'tel:' + PHONE, icon('phone')), ('zalo', ZALO, f'<img src="{asset(frm, "img/zalo.png")}" alt="" width="28" height="28">'),
            ('whatsapp', WHATSAPP, f'<img src="{asset(frm, "img/whatsapp.png")}" alt="" width="28" height="28">'),
            ('kakao', KAKAO, f'<span style="color:#3c1e1e;background:#FEE500;border-radius:10px;display:grid;place-items:center;width:100%;height:100%">{KAKAO_SVG.replace("<svg", "<svg width=24 height=24")}</span>'),
            ('messenger', MESSENGER, f'<img src="{asset(frm, "img/messenger.png")}" alt="" width="28" height="28">'),
            ('email', 'mailto:' + EMAIL, icon('mail'))]
    order = {'ko': ['kakao', 'phone', 'whatsapp', 'zalo', 'messenger', 'email'], 'vi': ['phone', 'zalo', 'messenger', 'whatsapp', 'kakao', 'email']}.get(lang, ['whatsapp', 'phone', 'zalo', 'kakao', 'messenger', 'email'])
    wd = {k: (h, ic) for k, h, ic in ways}
    lis = ''
    for k in order:
        h, ic = wd[k]; lab, sub = CONTACT_WAYS[k][lang]
        ext = '' if h.startswith(('tel:', 'mailto:')) else ' target="_blank" rel="noopener"'
        lis += f'<li><a href="{h}"{ext}><span class="ci-ic ci-{k}">{ic}</span><span><b>{E(lab)}</b><span>{E(sub)}</span></span></a></li>'
    body = f'''<main id="main">
{page_hero(lang, page, frm, E(C['h1']), E(C['lead']), [(None, u['nav']['contact'])])}
<section class="section" style="padding-top:30px"><div class="container split" style="align-items:start">
 <div class="reveal from-left"><h2>{E(C['ways_h'])}</h2><ul class="contact-list">{lis}</ul>
  <div class="card" style="margin-top:22px;display:flex;gap:18px;align-items:center"><div style="width:130px;flex:none">{picture(frm, 'zalo-qr', 'Zalo QR Blue Laundry', w=420, h=447)}</div><p>{E(C['zalo_qr'])}</p></div>
 </div>
 <div class="reveal from-right"><h2>{E(C['visit_h'])}</h2>
  <ul class="contact-list" style="margin-bottom:18px">
   <li><a href="{DIRECTIONS}" target="_blank" rel="noopener"><span class="ci-ic">{icon('pin')}</span><span><b>{E(u['address_short'])}</b><span>{E(u['address'])}</span></span></a></li>
   <li><div class="ci"><span class="ci-ic">{icon('clock')}</span><span><b>{E(u['hours_label'])}</b><span>{E(u['hours'])}</span></span></div></li>
  </ul>
  {map_block(lang)}
 </div>
</div></section>
{cta(lang, frm)}
</main>'''
    write(frm, head(lang, page, frm, C['title'], C['desc'], ld=[breadcrumb_ld(lang, [(page, u['nav']['contact'])]), business_ld(lang)]) +
          header(lang, page, frm) + body + footer(lang, page, frm) + '</body>\n</html>\n')

def build_faq(lang):
    page = 'faq'; frm = path_of(page, lang); F = FAQ_PAGE[lang]; u = UI[lang]
    body = f'''<main id="main">
{page_hero(lang, page, frm, E(F['h1']), E(fill(F['lead'], lang, frm)), [(None, u['nav']['faq'])])}
<section class="section" style="padding-top:30px"><div class="container">{faq_html(lang, frm, FAQ[lang])}</div></section>
{cta(lang, frm)}
</main>'''
    write(frm, head(lang, page, frm, F['title'], F['desc'], ld=[breadcrumb_ld(lang, [(page, u['nav']['faq'])]), faq_ld(lang, frm, FAQ[lang])]) +
          header(lang, page, frm) + body + footer(lang, page, frm) + '</body>\n</html>\n')

def build_blog(lang):
    page = 'blog'; frm = path_of(page, lang); Bl = BLOG[lang]; u = UI[lang]
    body = f'''<main id="main">
{page_hero(lang, page, frm, E(Bl['h1']), E(Bl['lead']), [(None, u['nav']['blog'])])}
<section class="section" style="padding-top:30px"><div class="container"><div class="grid g-3 stagger">{post_cards(lang, frm, ARTICLES)}</div></div></section>
{cta(lang, frm)}
</main>'''
    lst = {'@context': 'https://schema.org', '@type': 'Blog', 'name': Bl['title'], 'url': abs_url(page, lang), 'inLanguage': HTML_LANG[lang],
           'blogPost': [{'@type': 'BlogPosting', 'headline': A[a][lang]['title'], 'url': abs_url(a, lang), 'datePublished': ADATE[a]} for a in ARTICLES]}
    write(frm, head(lang, page, frm, Bl['title'], Bl['desc'], ld=[breadcrumb_ld(lang, [(page, u['nav']['blog'])]), lst]) +
          header(lang, page, frm) + body + footer(lang, page, frm) + '</body>\n</html>\n')

def build_article(lang, a):
    page = a; frm = path_of(page, lang); art = A[a][lang]; u = UI[lang]
    w, h = IMG_SIZE[AIMG[a]]
    others = [x for x in ARTICLES if x != a]
    body = f'''<main id="main">
{page_hero(lang, page, frm, E(art['title']), f"{fdate(ADATE[a], lang)} · {art['mins']} {E(u['min_read'])} · Blue Laundry", [('blog', u['nav']['blog']), (None, art['title'])])}
<section class="section" style="padding-top:30px"><article class="article reveal">
<figure>{picture(frm, AIMG[a], art['title'], w=w, h=h)}</figure>
{fill(art['body'], lang, frm)}
</article></section>
<section class="section section-alt"><div class="container"><div class="grid g-2 stagger">{post_cards(lang, frm, others)}</div></div></section>
{cta(lang, frm)}
</main>'''
    ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': art['title'], 'description': art['desc'],
          'image': SITE + '/assets/img/' + AIMG[a] + '.jpg', 'datePublished': ADATE[a], 'dateModified': ADATE[a], 'inLanguage': HTML_LANG[lang],
          'author': {'@type': 'Organization', 'name': 'Blue Laundry', 'url': SITE + '/'},
          'publisher': {'@type': 'Organization', 'name': 'Blue Laundry', 'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/img/icon-512.png'}},
          'mainEntityOfPage': abs_url(a, lang)}
    write(frm, head(lang, page, frm, art['title'] + ' | Blue Laundry', art['desc'], img=AIMG[a] + '.jpg', ogtype='article',
                    ld=[breadcrumb_ld(lang, [('blog', u['nav']['blog']), (a, art['title'])]), ld]) +
          header(lang, page, frm) + body + footer(lang, page, frm) + '</body>\n</html>\n')

def build_policy(lang):
    page = 'policy'; frm = path_of(page, lang); Po = POLICY[lang]; u = UI[lang]
    secs = ''.join(f'<h2>{E(t)}</h2><ul>' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>' for t, items in Po['sections'])
    contact = f'<div class="box">{E(u["address"])}<br>{E(u["phone_label"])}: <a href="tel:{PHONE}">{PHONE_VN if lang == "vi" else PHONE_INTL}</a> · {E(u["email_label"])}: <a href="mailto:{EMAIL}">{EMAIL}</a></div>'
    body = f'''<main id="main">
{page_hero(lang, page, frm, E(Po['h1']), E(u['updated']) + ': ' + fdate(TODAY, lang), [(None, u['nav']['policy'])])}
<section class="section" style="padding-top:30px"><article class="article reveal">{secs}{contact}</article></section>
</main>'''
    write(frm, head(lang, page, frm, Po['title'], Po['desc'], ld=[breadcrumb_ld(lang, [(page, u['nav']['policy'])])]) +
          header(lang, page, frm) + body + footer(lang, page, frm) + '</body>\n</html>\n')

def build_404():
    lang = 'vi'; frm = ''
    links = ''.join(f'<a class="btn btn-ghost btn-sm" href="/{path_of("home", l)}">{LANG_NAME[l]}</a>' for l in LANGS)
    body = f'''<main id="main"><section class="nf"><div class="container">
<div class="big">404</div><h1 style="font-size:1.8rem">{E(NOT_FOUND['h1'])}</h1><p style="color:var(--muted)">{E(NOT_FOUND['p'])}</p>
<p style="margin:26px 0"><a class="btn btn-primary" href="/">{E(UI['vi']['nav']['home'])} / Home</a></p>
<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center">{links}</div>
</div></section></main>'''
    # 404 is served from any folder by GitHub Pages, so it uses root-absolute asset paths
    page = head(lang, None, frm, NOT_FOUND['title'], NOT_FOUND['p'], noindex=True) + header(lang, None, frm) + body + footer(lang, None, frm) + '</body>\n</html>\n'
    page = re.sub(r'(href|src|srcset)="(?!https?:|tel:|mailto:|/|#)(\./)?', r'\1="/', page)
    write('404.html', page)

def build_redirects():
    old = {'giao-nhan-tan-noi': 'dat-dich-vu/', 'dat-dich-vu-2': 'dat-dich-vu/', '925-2': 'en/', 'tai-khoan': '', 'gio-hang': '',
           'thanh-toan': '', 'hap-ao-vest': '', 'cua-hang': '', 'trang-chu': '',
           'giat-say-cao-cap-gia-re-tai-nha-trang-laundry-service-in-nha-trang': SLUG['a1']['vi'] + '/'}
    for o, n in old.items():
        target = SITE + '/' + n
        write(o + '/', f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Blue Laundry</title><link rel="canonical" href="{target}">'
                       f'<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={target}"></head>'
                       f'<body><a href="{target}">{target}</a><script>location.replace("{target}")</script></body></html>\n')

def build_misc():
    pages = ['home', 'prices', 'book', 'about', 'contact', 'faq', 'blog', 'policy'] + ARTICLES
    prio = {'home': '1.0', 'book': '0.9', 'prices': '0.9', 'contact': '0.8', 'about': '0.7', 'faq': '0.7', 'blog': '0.6', 'policy': '0.3'}
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in pages:
        for l in LANGS:
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{HTML_LANG[x]}" href="{abs_url(p, x)}"/>' for x in LANGS)
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url(p, "en")}"/>'
            xml.append(f'<url><loc>{abs_url(p, l)}</loc><lastmod>{TODAY}</lastmod><priority>{prio.get(p, "0.6")}</priority>{alts}</url>')
    xml.append('</urlset>')
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('\n'.join(xml) + '\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /app/\n\nSitemap: {SITE}/sitemap.xml\n')
    open(os.path.join(OUT, 'CNAME'), 'w').write('laundrynhatrang.com\n')
    open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    json.dump({'name': 'Blue Laundry Nha Trang', 'short_name': 'Blue Laundry', 'start_url': '/', 'display': 'standalone',
               'background_color': '#ffffff', 'theme_color': '#0B3954',
               'icons': [{'src': '/assets/img/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                         {'src': '/assets/img/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]},
              open(os.path.join(OUT, 'site.webmanifest'), 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    for lang in LANGS:
        build_home(lang); build_prices(lang); build_book(lang); build_about(lang); build_contact(lang)
        build_faq(lang); build_blog(lang); build_policy(lang)
        for a in ARTICLES:
            build_article(lang, a)
    build_404(); build_redirects(); build_misc()
    n = sum(1 for r, _, fs in os.walk(OUT) for f in fs if f.endswith('.html'))
    print('built', n, 'html files', '(preview links)' if PREVIEW else '')
