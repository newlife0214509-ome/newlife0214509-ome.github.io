#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-17 12:45 — KDP Select 독점 안전 조치(EPUB+PDF $1+ 안내 제거) + SEO/GEO 메타 보강
import io, sys, json, re

def rep(path, pairs):
    s = io.open(path, encoding='utf-8').read()
    for old, new, n in pairs:
        c = s.count(old)
        if c != n:
            print(f'!! {path}: expected {n} got {c} :: {old[:90]!r}')
            sys.exit(1)
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8').write(s)
    print('ok', path)

# ---------------- en-choseol.html: $1+ 안내 제거 ----------------
rep('en-choseol.html', [
 ('<b>Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST) — Free on Kindle ($2.99 after)</b> · paperback US$8.99 · DRM-free EPUB + PDF from US$1 on Gumroad',
  '<b>Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST) — Free on Kindle ($2.99 after)</b> · paperback US$8.99', 1),
 ('<a href="https://www.amazon.com/dp/B0HV2M4N6R" target="_blank" rel="noopener">Paperback US$8.99</a> · <a href="https://gomgomhimusic.gumroad.com/l/choseol-first-snow-pay-what-you-want" target="_blank" rel="noopener">Pay what you want, US$1+ (EPUB + PDF)</a></span></li>',
  '<a href="https://www.amazon.com/dp/B0HV2M4N6R" target="_blank" rel="noopener">Paperback US$8.99</a></span></li>', 1),
 ('  A pin added to the poetry board on 15 December 2026, <a href="https://kr.pinterest.com/pin/286823070015340580/" target="_blank" rel="noopener">Read a Korean poetry collection for $1</a>, points at the pay-what-you-want Gumroad edition — 132 poems, DRM-free EPUB and PDF, from $1.\n', '', 1),
 (' The DRM-free EPUB and PDF start at US$1, and they stay in your own library in the years the internet forgets.', '', 1),
])

s = io.open('en-choseol.html', encoding='utf-8').read()
# DRM-free EPUB + PDF 행 삭제
lines = s.split('\n')
out = []
removed = 0
for ln in lines:
    if '<tr><td><b>DRM-free EPUB + PDF</b></td><td>Gumroad</td>' in ln:
        removed += 1
        continue
    out.append(ln)
assert removed == 1, removed
s = '\n'.join(out)
# hreflang x-default
old = '<link rel="alternate" hreflang="x-default" href="https://newlife0214509-ome.github.io/book-choseol.html">'
new = '<link rel="alternate" hreflang="x-default" href="https://newlife0214509-ome.github.io/en-choseol.html">'
assert s.count(old) == 1
s = s.replace(old, new)
# og:site_name
old = '<meta property="og:site_name" content="픽스유 천안 아이폰수리점">'
new = '<meta property="og:site_name" content="CHOSEOL — Myeongeun Oh (Gomgomhi)">'
assert s.count(old) == 1
s = s.replace(old, new)
# 첫 문단 GEO 정의 문장
old = '''      <p class="lead"><strong>CHOSEOL: The First Snow</strong> (<em>A Collection of Poems</em>) is the English
      edition of <em>초설</em> by the Korean poet <strong>Myeongeun Oh</strong>, pen name <strong>Gomgomhi</strong>,
      translated line for line by Gomgomhi — <strong>contemporary Korean poetry in English</strong> (K-poetry),
      not a classic and not a translation of a bestseller. <strong>132 poems in six parts</strong>, 178 pages,
      with the Korean title kept beside every English one.</p>'''
new = '''      <p class="lead"><strong>CHOSEOL: The First Snow is a collection of 132 contemporary Korean poems by Myeongeun Oh (Gomgomhi), translated line for line into English.</strong> It is the English
      edition of <em>초설</em> by the Korean poet <strong>Myeongeun Oh</strong>, pen name <strong>Gomgomhi</strong>,
      translated line for line by Gomgomhi — <strong>contemporary Korean poetry in English</strong> (K-poetry),
      not a classic and not a translation of a bestseller. <strong>132 poems in six parts</strong>, 178 pages,
      with the Korean title kept beside every English one.</p>'''
assert s.count(old) == 1, 'lead para not found'
s = s.replace(old, new)
io.open('en-choseol.html', 'w', encoding='utf-8').write(s)
print('ok en-choseol.html (block edits)')

# ---------------- JSON-LD en-choseol ----------------
s = io.open('en-choseol.html', encoding='utf-8').read()
m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
assert m
data = json.loads(m.group(2))
graph = data['@graph']
PERSON_ID = 'https://newlife0214509-ome.github.io/#person'
VERIFIED_SAMEAS = [
    'https://www.amazon.com/author/myeongeunoh',
    'https://www.goodreads.com/author/show/74564527.Myeongeun_Oh',
    'https://openlibrary.org/authors/OL16892153A/Myeongeun_Oh',
    'https://www.youtube.com/@gomgomhi_music',
    'https://www.reddit.com/user/MyeongeunOh',
    'https://hardcover.app/@gomgomhi',
]
person = {
    '@type': 'Person', '@id': PERSON_ID,
    'name': 'Myeongeun Oh',
    'alternateName': ['오명은', 'Gomgomhi', '곰곰히'],
    'description': 'Korean poet writing in Asan, South Korea; author of CHOSEOL: The First Snow.',
    'url': 'https://newlife0214509-ome.github.io/en-founder.html',
    'image': {'@type': 'ImageObject', 'url': 'https://newlife0214509-ome.github.io/assets/author-oh-myeongeun.jpg'},
    'sameAs': VERIFIED_SAMEAS,
}
if not any(x.get('@id') == PERSON_ID for x in graph):
    graph.insert(0, person)
for x in graph:
    if x.get('@type') == 'WebPage' and isinstance(x.get('author'), dict):
        x['author'] = {'@id': PERSON_ID}
    if x.get('@type') == 'FAQPage':
        qs = []
        for q in x.get('mainEntity', []):
            nm = q.get('name', '')
            if nm.strip().lower() == 'was ai used to make the book?':
                continue  # 사용자 금지 FAQ — 절대 넣지 않음
            ans = q.get('acceptedAnswer', {})
            if 'text' in ans:
                ans['text'] = ans['text'].replace('He has posted poems on Threads under the name @5loveinus since 2024', 'He has posted poems on Threads since 2024')
                ans['text'] = ans['text'].replace('under the name @5loveinus ', '')
            qs.append(q)
        x['mainEntity'] = qs
new_ld = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
s = s[:m.start(2)] + new_ld + s[m.end(2):]
io.open('en-choseol.html', 'w', encoding='utf-8').write(s)
print('ok en-choseol.html JSON-LD')

# ---------------- book-choseol.html hreflang ----------------
rep('book-choseol.html', [
 ('<link rel="alternate" hreflang="x-default" href="https://newlife0214509-ome.github.io/book-choseol.html">',
  '<link rel="alternate" hreflang="x-default" href="https://newlife0214509-ome.github.io/en-choseol.html">', 1),
])

# ---------------- books / en-books / cou page ----------------
rep('books.html', [
 (' · <a href="https://gomgomhimusic.gumroad.com/l/choseol-first-snow-pay-what-you-want" target="_blank" rel="noopener">Gumroad $1+ EPUB·PDF</a>', '', 1),
])
rep('en-books.html', [
 (' · <a href="https://gomgomhimusic.gumroad.com/l/choseol-first-snow-pay-what-you-want" target="_blank" rel="noopener">Pay what you want $1+ (EPUB+PDF)</a>', '', 1),
])
rep('cou-hangul-fr-es-pt.html', [
 (' A DRM-free EPUB + PDF is on Gumroad at “pay what you want, from US$1”.', '', 1),
 ('    <a class="btn ghost" href="https://gomgomhimusic.gumroad.com/l/choseol-first-snow-pay-what-you-want" target="_blank" rel="noopener">Gumroad (EPUB + PDF, US$1+)</a>\n', '', 1),
])
