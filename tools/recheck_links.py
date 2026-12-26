#!/usr/bin/env python3
"""Second look at source links that the site's weekly check reported as dead (standard library only; pdftotext for PDFs when it is installed).
A link can fail from one place and work from another, so each address is opened from here too; then the candidates (possible new addresses of the
same document) and the Internet Archive's own index are asked. Reads official/links-recheck.json, writes official/links-recheck-result.json.
A site that refuses is not worked around: it is reported as refused."""
import concurrent.futures as cf, datetime, html, json, os, re, subprocess, tempfile, urllib.error, urllib.parse, urllib.request
UA = {'User-Agent': 'Mozilla/5.0 (compatible; band-atlas-link-check/1.0; +https://github.com/365724-ctrl/band-atlas-data)', 'Accept': 'text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8', 'Accept-Language': 'en-GB,en;q=0.7'}
def quote(u): return urllib.parse.quote(u, safe="%/:=&?~#+!$,;'@()*[]")
def text_of(body, ctype):
    if body[:4] == b'%PDF':
        with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
            f.write(body); f.flush()
            try: return subprocess.run(['pdftotext', '-layout', '-l', '45', f.name, '-'], capture_output=True, timeout=90).stdout.decode('utf-8', 'replace')
            except Exception: return ''
    t = body.decode('utf-8', 'replace'); t = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', t); t = re.sub(r'(?i)<(?:/?(?:p|div|tr|li|h\d|br|table|section)\b[^>]*)>', '\n', t)
    return html.unescape(re.sub(r'<[^>]+>', ' ', t))
def bands(t):      # the lines that state bands, shortened: enough to compare with the record, not a copy of the page
    out = []
    for l in t.splitlines():
        l = re.sub(r'\s+', ' ', l).strip()
        if len(re.findall(r'\b[Bn]\s?\d{1,3}\b|(?<=[/,])\s?\d{1,2}(?=[/,])', l)) >= 3 or re.search(r'\d{3,4}\s?MHz.*\d{3,4}\s?MHz', l): out.append(l[:170])
    return out[:14]
def look(u):
    r = {'url': u}
    try:
        with urllib.request.urlopen(urllib.request.Request(quote(u), headers=UA), timeout=45) as h:
            body = h.read(30 * 2 ** 20); r.update(status=h.status, type=(h.headers.get('Content-Type') or '').split(';')[0], bytes=len(body))
            if h.geturl().rstrip('/') != quote(u).rstrip('/'): r['to'] = h.geturl()
            t = text_of(body, r['type']); m = re.search(rb'(?is)<title[^>]*>(.*?)</title>', body[:300000]) if body[:4] != b'%PDF' else None
            r['title'] = re.sub(r'\s+', ' ', html.unescape(m.group(1).decode('utf-8', 'replace'))).strip()[:140] if m else (t.strip().splitlines() or [''])[0].strip()[:140]
            r['words'] = len(t.split()); b = bands(t)
            if b: r['bands'] = b
    except urllib.error.HTTPError as e: r['status'] = e.code
    except Exception as e: r['error'] = '%s: %s' % (type(e).__name__, str(e)[:90])
    return r
def archive(u):
    try:
        with urllib.request.urlopen(urllib.request.Request('https://archive.org/wayback/available?url=' + urllib.parse.quote(u, safe=''), headers=UA), timeout=45) as h:
            c = (json.load(h).get('archived_snapshots') or {}).get('closest') or {}
            return {'url': c['url'].replace('http://web.', 'https://web.'), 'date': c['timestamp'][:8], 'status': c.get('status')} if c.get('available') else None
    except Exception as e: return {'error': '%s: %s' % (type(e).__name__, str(e)[:60])}
def one(it):
    return {'id': it['id'], 'ids': it.get('ids'), 'server_said': it.get('server_said'), 'here': look(it['url']), 'archive': archive(it['url']), 'candidates': [look(c) for c in it.get('candidates') or []]}
if __name__ == '__main__':
    its = json.load(open('official/links-recheck.json', encoding='utf-8'))['items']
    with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(one, its))
    ok = sum(1 for r in res if r['here'].get('status') == 200)
    json.dump({'checked': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'n': len(res), 'open_here': ok, 'archived': sum(1 for r in res if (r['archive'] or {}).get('url')), 'items': res}, open('official/links-recheck-result.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('%d links: %d open from here, %d have an archived copy' % (len(res), ok, sum(1 for r in res if (r['archive'] or {}).get('url'))))
