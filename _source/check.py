import os, re, html, collections
B = 'build'; bad = []; titles = collections.Counter(); descs = collections.Counter(); n = 0
for root, _, fs in os.walk(B):
    for f in fs:
        if not f.endswith('.html') or 'assets/booking' in root: continue
        p = os.path.join(root, f); s = open(p, encoding='utf-8').read(); n += 1
        rel = os.path.relpath(p, B)
        if 'http-equiv="refresh"' in s: continue
        t = re.search(r'<title>(.*?)</title>', s).group(1); titles[t] += 1
        d = re.search(r'<meta name="description" content="(.*?)"', s).group(1); descs[d] += 1
        if len(html.unescape(d)) > 175: bad.append((rel, 'desc long', len(d)))
        if s.count('<h1') != 1: bad.append((rel, 'h1 count', s.count('<h1')))
        for m in re.finditer(r'<img [^>]*>', s):
            if 'alt=' not in m.group(0): bad.append((rel, 'img no alt'))
        for m in re.finditer(r'(?:href|src|srcset|data-src)="([^"]+)"', s):
            u = html.unescape(m.group(1)).split('?')[0].split('#')[0]
            if not u or re.match(r'^(https?:|tel:|mailto:|data:)', u): continue
            if u.startswith('/'): tgt = os.path.join(B, u.lstrip('/'))
            else: tgt = os.path.normpath(os.path.join(os.path.dirname(p), u))
            if u.endswith('/') or os.path.isdir(tgt): tgt = os.path.join(tgt, 'index.html')
            if not os.path.exists(tgt): bad.append((rel, 'broken', u))
        for m in re.finditer(r'id="([^"]+)"', s): pass
        for m in re.finditer(r'href="#([^"]+)"', s):
            if f'id="{m.group(1)}"' not in s: bad.append((rel, 'anchor', m.group(1)))
print('pages', n)
print('dup titles', [t for t, c in titles.items() if c > 1])
print('dup descs', len([d for d, c in descs.items() if c > 1]))
print('problems', len(bad)); [print(b) for b in bad[:30]]
