# -*- coding: utf-8 -*-
"""2026-12-22 11:30 누락·구멍 회차 패치.
1) Gumroad 런칭 코드 자동 적용가 $0.99 -> $1.99 (Payhip 수동 코드 $0.99 유지) — 14종
2) Amazon KDP CHOSEOL Kindle $2.99 스토어 반영 확인(11:33 KST) 반영 / MacBook & iPad Field Kit $0.99 유지 + $2.99 제출·심사 중 주석
3) 2026-12-22 오전 신규 자산: 유페이퍼 7종 재승인, BookBub 승인, Pinterest 3핀, 크몽 #910599 3단 옵션
4) 판매 돌파: 『初雪』 무료 프로모션(12-22 17:00~12-27 16:59 KST) 상단 배너 + feed item
"""
import re
import sys

FILES = ['books.html', 'en-books.html', 'channels.html', 'cou-stickers.html', 'feed.xml', 'index.html',
         'book-iphone-repair.html', 'en-iphone-repair.html', 'ko-field-kit.html', 'en-field-kit.html',
         'book-choseol.html', 'en-choseol.html', 'cou-hangul-fr-es-pt.html', 'ai.txt',
         'author-oh-myeongeun.html', 'llms.txt', 'llms-full.txt', 'sitemap.xml']
S = {f: open(f, encoding='utf-8').read() for f in FILES}
LOG = []


def rep(f, old, new, n=1, tag=''):
    s = S[f]
    c = s.count(old)
    if c != n:
        raise SystemExit('[FAIL] %s %s expected %d got %d: %r' % (f, tag, n, c, old[:140]))
    S[f] = s.replace(old, new)
    LOG.append('OK %-22s %-28s x%d' % (f, tag, n))


def rx(f, pat, new, n=1, tag=''):
    s = S[f]
    s2, c = re.subn(pat, new, s)
    if c != n:
        raise SystemExit('[FAIL] %s %s expected %d got %d: %r' % (f, tag, n, c, pat[:140]))
    S[f] = s2
    LOG.append('OK %-22s %-28s x%d' % (f, tag, n))


STICKER12 = ['STICKER99', 'XMAS99', 'NEWYEAR99', 'OFFICE99', 'DAILY99', 'LUNAR99', 'MOON99',
             'SPRING99', 'SUMMER99', 'AUTUMN99', 'WINTER99', 'MILITARY99']
STICKER13 = STICKER12 + ['WALL99']

# ============================================================
# 1) Gumroad $0.99 -> $1.99 (Payhip $0.99 유지)
# ============================================================

# books.html
for code in STICKER13:
    rep('books.html',
        '<td>US$2.99 · 코드 <b>%s</b> → <b>US$0.99</b> (선착순 100명)</td>' % code,
        '<td>US$2.99 · 코드 <b>%s</b> → Payhip <b>US$0.99</b> · Gumroad 자동 <b>US$1.99</b> (선착순 100명)</td>' % code,
        1, 'books ' + code)
rep('books.html',
    '<td>Payhip · Gumroad US$3.99 · 코드 <b>CHECK99</b> → <b>US$0.99</b>(선착순 100명) · 크몽 심사요청 15,000원(#952958)</td>',
    '<td>Payhip US$3.99 · 코드 <b>CHECK99</b> → <b>US$0.99</b> · Gumroad US$3.99 → 자동 <b>US$1.99</b> (선착순 100명) · 크몽 심사요청 15,000원(#952958)</td>',
    1, 'books CHECK99')
rep('books.html', '배경화면 30종(US$2.99 → WALL99 US$0.99)', '배경화면 30종(US$2.99 → WALL99 자동 US$1.99)', 1, 'books note134')
rep('books.html', '(US$3.99 → CHECK99 US$0.99 · curl 200)', '(US$3.99 → CHECK99 자동 US$1.99 · curl 200 · Payhip 수동 코드 US$0.99)', 1, 'books note145')
rep('books.html', '쿠우 겨울·온천 스티커팩 US$2.99(WINTER99 자동 적용 US$0.99)', '쿠우 겨울·온천 스티커팩 US$2.99(WINTER99 자동 적용 US$1.99)', 1, 'books 214 WINTER')
rep('books.html', '쿠우 배경화면 30종 US$2.99(WALL99 → US$0.99)', '쿠우 배경화면 30종 US$2.99(WALL99 자동 US$1.99)', 1, 'books 214 WALL')
rep('books.html', '중고 아이폰 30초 체크리스트 US$3.99(CHECK99 → US$0.99)', '중고 아이폰 30초 체크리스트 US$3.99(CHECK99 자동 US$1.99)', 1, 'books 214 CHECK')
rep('books.html', '쿠우 군대·충성 스티커팩 US$2.99(MILITARY99 → US$0.99)', '쿠우 군대·충성 스티커팩 US$2.99(MILITARY99 자동 US$1.99)', 1, 'books 214 MILITARY')

# en-books.html
for code in STICKER13:
    rep('en-books.html',
        '<td>US$2.99 · code <b>%s</b> → <b>US$0.99</b> (first 100 orders)</td>' % code,
        '<td>US$2.99 · code <b>%s</b> → Payhip <b>US$0.99</b> · Gumroad <b>US$1.99</b> (first 100 orders)</td>' % code,
        1, 'en-books ' + code)
rep('en-books.html',
    '<td>US$3.99 · code <b>CHECK99</b> → <b>US$0.99</b> (first 100 buyers)</td>',
    '<td>US$3.99 · code <b>CHECK99</b> → Payhip <b>US$0.99</b> · Gumroad auto <b>US$1.99</b> (first 100 buyers)</td>',
    1, 'en-books CHECK99')
rep('en-books.html', 'the Aesthetic Wallpapers 30-Pack (US$2.99 → US$0.99 with WALL99, first 100 orders)',
    'the Aesthetic Wallpapers 30-Pack (US$2.99 → US$1.99 with WALL99 on Gumroad; the Payhip code stays US$0.99; first 100 orders)', 1, 'en-books note129')
rep('en-books.html', '(US$3.99 → US$0.99 with CHECK99, checked 20 December 2026 15:00 KST)',
    '(US$3.99 → US$1.99 with CHECK99 on Gumroad — the Payhip code stays US$0.99 — re-checked 22 December 2026)', 1, 'en-books note140')
rep('en-books.html', 'US$2.99 (WINTER99 → US$0.99)', 'US$2.99 (WINTER99 → US$1.99)', 1, 'en-books 210 WINTER')
rep('en-books.html', 'US$2.99 (WALL99 → US$0.99)', 'US$2.99 (WALL99 → US$1.99)', 1, 'en-books 210 WALL')
rep('en-books.html', 'US$3.99 (CHECK99 → US$0.99)', 'US$3.99 (CHECK99 → US$1.99)', 1, 'en-books 210 CHECK')
rep('en-books.html', 'US$2.99 (MILITARY99 → US$0.99)', 'US$2.99 (MILITARY99 → US$1.99)', 1, 'en-books 210 MILITARY')

# channels.html
for code in STICKER12:
    rep('channels.html',
        '런칭 코드 <b>%s</b> → <b>US$0.99</b>(선착순 100명)' % code,
        '런칭 코드 <b>%s</b> → <b>US$0.99</b>(Payhip · 선착순 100명)' % code,
        1, 'channels payhip ' + code)
rep('channels.html', ' · Gumroad curl 200 · $2.99 → $0.99</td></tr>', ' · Gumroad curl 200 · $2.99 → 자동 $1.99</td></tr>', 10, 'channels gumroad rows')
rep('channels.html', '(공개 페이지 US$2.99 → $0.99 자동 적용 · curl 200)', '(공개 페이지 US$2.99 → 자동 $1.99 · curl 200)', 1, 'channels 278')
rep('channels.html', '(bgomwd · $2.99 → MILITARY99 $0.99 · ZIP 12.0MB · curl 200)', '(bgomwd · $2.99 → MILITARY99 자동 $1.99 · ZIP 12.0MB · curl 200)', 1, 'channels 279')
rep('channels.html', '정가 <b>$2.99</b> → <b>WINTER99</b> 자동 적용 <b>$0.99</b> ($2 off · 첫 100명 0/100)', '정가 <b>$2.99</b> → <b>WINTER99</b> 자동 적용 <b>$1.99</b> ($1 off · 첫 100명 0/100)', 1, 'channels 347')
rep('channels.html', '정가 <b>$2.99</b> → <b>WALL99</b> <b>$0.99</b> ($2 off · 첫 100명)', '정가 <b>$2.99</b> → <b>WALL99</b> <b>$1.99</b> ($1 off · 첫 100명)', 1, 'channels 348')
rep('channels.html', '정가 <b>$3.99</b> → <b>CHECK99</b> <b>$0.99</b> ($3 off · 첫 100명)', '정가 <b>$3.99</b> → <b>CHECK99</b> <b>$1.99</b> ($2 off · 첫 100명)', 1, 'channels 349')
rep('channels.html', '정가 <b>$2.99</b> → <b>MILITARY99</b> <b>$0.99</b> ($2 off · 첫 100명)', '정가 <b>$2.99</b> → <b>MILITARY99</b> <b>$1.99</b> ($1 off · 첫 100명)', 1, 'channels 352')

# cou-stickers.html
rep('cou-stickers.html',
    'US$2.99 · launch code <b>WINTER99</b> → <span class="cou-99">US$0.99</span> (first 100 orders · applied automatically on Gumroad)',
    'US$2.99 · launch code <b>WINTER99</b> → <span class="cou-99">US$0.99</span> on Payhip · <span class="cou-99">US$1.99</span> applied automatically on Gumroad (first 100 orders)',
    1, 'cou-stickers 261')
for code in STICKER13:
    rep('cou-stickers.html',
        '<td>US$2.99 · code <b>%s</b> → <b>US$0.99</b> (first 100 orders)</td>' % code,
        '<td>US$2.99 · code <b>%s</b> → Payhip <b>US$0.99</b> · Gumroad <b>US$1.99</b> (first 100 orders)</td>' % code,
        1, 'cou-stickers ' + code)
rep('cou-stickers.html', 'the Aesthetic Wallpapers 30-Pack (US$2.99 → US$0.99 with WALL99, first 100 orders)',
    'the Aesthetic Wallpapers 30-Pack (US$2.99 → US$1.99 with WALL99 on Gumroad; the Payhip code stays US$0.99; first 100 orders)', 1, 'cou-stickers note477a')
rep('cou-stickers.html', '(US$3.99 → US$0.99 with CHECK99)', '(US$3.99 → US$1.99 with CHECK99 on Gumroad; the Payhip code stays US$0.99)', 1, 'cou-stickers note477b')

# feed.xml
rep('feed.xml', '<title>쿠우 군대·충성 16종 스티커팩 Gumroad 라이브 — MILITARY99 → US$0.99 (정가 US$2.99)</title>',
    '<title>쿠우 군대·충성 16종 스티커팩 Gumroad 라이브 — MILITARY99 → US$1.99 (정가 US$2.99)</title>', 1, 'feed MIL title')
rep('feed.xml', '정가 US$2.99 → 런칭 코드 MILITARY99 자동 적용 US$0.99(첫 100명)', '정가 US$2.99 → 런칭 코드 MILITARY99 자동 적용 US$1.99(첫 100명)', 1, 'feed MIL desc')
rep('feed.xml', '<title>중고 아이폰 30초 불량 감별 체크리스트 Gumroad 라이브 — CHECK99 → US$0.99 (정가 US$3.99)</title>',
    '<title>중고 아이폰 30초 불량 감별 체크리스트 Gumroad 라이브 — CHECK99 → US$1.99 (정가 US$3.99)</title>', 1, 'feed CHECK title')
rep('feed.xml', '정가 US$3.99 → 런칭 코드 CHECK99 자동 적용 US$0.99(첫 100명)', '정가 US$3.99 → 런칭 코드 CHECK99 자동 적용 US$1.99(첫 100명)', 1, 'feed CHECK desc')
rep('feed.xml', '<title>쿠우 배경화면 30종 팩 Gumroad 라이브 — WALL99 → US$0.99 (정가 US$2.99)</title>',
    '<title>쿠우 배경화면 30종 팩 Gumroad 라이브 — WALL99 → US$1.99 (정가 US$2.99)</title>', 1, 'feed WALL title')
rep('feed.xml', '정가 US$2.99 → 런칭 코드 WALL99 자동 적용 US$0.99(첫 100명)', '정가 US$2.99 → 런칭 코드 WALL99 자동 적용 US$1.99(첫 100명)', 1, 'feed WALL desc')
rep('feed.xml', '<title>쿠우 겨울·온천 16종 스티커팩 Gumroad 라이브 — WINTER99 → US$0.99 (정가 US$2.99)</title>',
    '<title>쿠우 겨울·온천 16종 스티커팩 Gumroad 라이브 — WINTER99 → US$1.99 (정가 US$2.99)</title>', 1, 'feed WIN title')
rep('feed.xml', '정가 US$2.99 → 런칭 코드 WINTER99 자동 적용 US$0.99(첫 100명)', '정가 US$2.99 → 런칭 코드 WINTER99 자동 적용 US$1.99(첫 100명)', 1, 'feed WIN desc')
rep('feed.xml', '<lastBuildDate>Sun, 20 Dec 2026 21:30:00 +0900</lastBuildDate>', '<lastBuildDate>Tue, 22 Dec 2026 11:30:00 +0900</lastBuildDate>', 1, 'feed lastBuild')

# index.html
rep('index.html', '모두 정가 US$2.99이고 결제 화면에 런칭 코드를 넣으면 팩마다 US$0.99(선착순 100명)입니다. 겨울·온천(WINTER99) · 군대·충성(MILITARY99) · 올인원 메가 번들(MEGA399)은 Gumroad에도 라이브입니다.',
    '모두 정가 US$2.99이고 Payhip 결제 화면에 런칭 코드를 넣으면 팩마다 US$0.99(선착순 100명)입니다. 겨울·온천(WINTER99) · 군대·충성(MILITARY99)은 Gumroad에서도 자동 적용 US$1.99로 라이브이고, 올인원 메가 번들(MEGA399 → US$3.99)도 Gumroad에 라이브입니다.',
    1, 'index 502')
rep('index.html', '쿠우 배경화면 30종 팩(US$2.99 · 코드 WALL99 → US$0.99 · Gumroad 라이브)', '쿠우 배경화면 30종 팩(US$2.99 · 코드 WALL99 → Payhip US$0.99 · Gumroad 자동 US$1.99)', 1, 'index 509 WALL')
rep('index.html', '중고 아이폰 30초 불량 감별 체크리스트(US$3.99 · 코드 CHECK99 → US$0.99 · Gumroad 라이브)', '중고 아이폰 30초 불량 감별 체크리스트(US$3.99 · 코드 CHECK99 → Payhip US$0.99 · Gumroad 자동 US$1.99)', 1, 'index 509 CHECK')
rep('index.html', '<p class="cou-price">US$2.99 · 런칭 코드 <b>WINTER99</b> → <span class="cou-99">US$0.99</span> (선착순 100명 · Gumroad 자동 적용)</p>',
    '<p class="cou-price">US$2.99 · 런칭 코드 <b>WINTER99</b> → Payhip <span class="cou-99">US$0.99</span> · Gumroad 자동 <span class="cou-99">US$1.99</span> (선착순 100명)</p>', 1, 'index 731')

# book-iphone-repair.html
rep('book-iphone-repair.html', '(US$0.99 · 2026-12-21 $3.99→$0.99 인하 · 2026-12-20 라이브)', '(US$0.99 · 2026-12-20 라이브 · $2.99 12-22 제출·Updates in review)', 1, 'book-iphone kindle')
rep('book-iphone-repair.html', '(크몽 · 19,000원)', '(크몽 · 10,000원부터)', 1, 'book-iphone kmong')
rep('book-iphone-repair.html', '(코드 <b>CHECK99</b> → US$0.99)', '(Gumroad 자동 적용 <b>CHECK99</b> → US$1.99)', 1, 'book-iphone CHECK')
rep('book-iphone-repair.html',
    '<strong>선착순 30명 Payhip 코드 FIRST99 → US$0.99</strong>(2026-12-15 확인) · Amazon Kindle US$4.99',
    '<strong>선착순 30명 Payhip 코드 FIRST99 → US$0.99</strong>(2026-12-15 확인 · Gumroad는 FIRST99 자동 적용 US$2.99) · Amazon Kindle US$4.99',
    1, 'books fieldkit FIRST99') if False else None

# en-iphone-repair.html
rep('en-iphone-repair.html', '(Kmong, ₩19,000)', '(Kmong, from ₩10,000)', 1, 'en-iphone kmong')
rep('en-iphone-repair.html', 'with code <b>CHECK99</b> (also on <a href="https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check" target="_blank" rel="noopener">Gumroad</a>).',
    'with code <b>CHECK99</b> at Payhip (on <a href="https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check" target="_blank" rel="noopener">Gumroad</a>, the code applies automatically at US$1.99).', 1, 'en-iphone CHECK')
rep('en-iphone-repair.html', 'It is also live on Kindle (US$0.99, cut from US$3.99 on 21 December 2026 · ASIN <a href="https://www.amazon.com/dp/B0HTQT9T3Y" target="_blank" rel="noopener">B0HTQT9R3Y</a> · 20 December 2026).' if False else
    'It is also live on Kindle (US$0.99, cut from US$3.99 on 21 December 2026 · ASIN <a href="https://www.amazon.com/dp/B0HTQT9R3Y" target="_blank" rel="noopener">B0HTQT9R3Y</a> · 20 December 2026).',
    'It is also live on Kindle (US$0.99 · ASIN <a href="https://www.amazon.com/dp/B0HTQT9R3Y" target="_blank" rel="noopener">B0HTQT9R3Y</a> · 20 December 2026 · US$2.99 submitted 22 December 2026, Updates in review for up to 72 hours).', 1, 'en-iphone kindle')

# ko-field-kit.html
rep('ko-field-kit.html',
    'Payhip · <a href="https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check" target="_blank" rel="noopener">Gumroad</a> US$3.99 · 코드 <b>CHECK99</b> → US$0.99(선착순 100명)',
    'Payhip US$3.99 · 코드 <b>CHECK99</b> → US$0.99 · <a href="https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check" target="_blank" rel="noopener">Gumroad</a> US$3.99 → 자동 US$1.99(선착순 100명)',
    1, 'ko-field-kit CHECK')

# en-field-kit.html (Gumroad FIRST99 = $2.99 안내)
rep('en-field-kit.html',
    '<strong>first 30 buyers US$0.99 with code FIRST99</strong> (verified 15 Dec 2026)',
    '<strong>first 30 buyers US$0.99 with code FIRST99 at Payhip</strong> (verified 15 Dec 2026; on Gumroad the same code applies automatically at US$2.99)',
    1, 'en-field-kit price')
rep('en-field-kit.html',
    'first 30 buyers: code <b>FIRST99</b> → US$0.99 at Payhip checkout ·',
    'first 30 buyers: code <b>FIRST99</b> → US$0.99 at Payhip checkout · Gumroad auto-applies US$2.99 ·',
    1, 'en-field-kit buy')

# llms.txt Gumroad
rep('llms.txt', '- **Gumroad 10종 라이브(이쪽 curl 200, 각 $2.99 → 자동 적용 $0.99)** —', '- **Gumroad 10종 라이브(이쪽 curl 200, 각 $2.99 → 자동 적용 $1.99 · 2026-12-22 $0.99→$1.99 정정)** —', 1, 'llms 157')
rep('llms.txt', '정가 $2.99 · `WINTER99` 자동 적용 $0.99 · ZIP 12.2MB', '정가 $2.99 · `WINTER99` 자동 적용 $1.99 · ZIP 12.2MB', 1, 'llms 158a')
rep('llms.txt', '정가 $2.99 → `MILITARY99` $0.99 · ZIP 12.0MB', '정가 $2.99 → `MILITARY99` $1.99 · ZIP 12.0MB', 1, 'llms 158b')
rep('llms.txt', '정가 $2.99 → `WINTER99` 자동 적용 **$0.99**($2 off · 첫 100명 0/100)', '정가 $2.99 → `WINTER99` 자동 적용 **$1.99**($1 off · 첫 100명 0/100)', 1, 'llms 224')
rep('llms.txt', '정가 $2.99 → `WALL99` **$0.99** ($2 off · 첫 100명)', '정가 $2.99 → `WALL99` **$1.99** ($1 off · 첫 100명)', 1, 'llms 239')
rep('llms.txt', '정가 $3.99 → `CHECK99` **$0.99** ($3 off · 첫 100명)', '정가 $3.99 → `CHECK99` **$1.99** ($2 off · 첫 100명)', 1, 'llms 240')
rep('llms.txt', '정가 $2.99 → `MILITARY99` **$0.99** ($2 off · 첫 100명)', '정가 $2.99 → `MILITARY99` **$1.99** ($1 off · 첫 100명)', 1, 'llms 243')
rep('llms.txt', '(WINTER99 → $0.99 · 12:20 KST)', '(WINTER99 → $1.99 · 12:20 KST)', 1, 'llms 713')
rep('llms.txt', '(hgarwm · $2.99 → WALL99 $0.99)', '(hgarwm · $2.99 → WALL99 $1.99)', 1, 'llms 715 WALL')
rep('llms.txt', '(iqude · $3.99 → CHECK99 $0.99)', '(iqude · $3.99 → CHECK99 $1.99)', 1, 'llms 715 CHECK')
rep('llms.txt', '(bgomwd · 14:40 KST · $2.99 → MILITARY99 $0.99)', '(bgomwd · 14:40 KST · $2.99 → MILITARY99 $1.99)', 1, 'llms 715 MIL')

# llms-full.txt Gumroad
rep('llms-full.txt', '**Gumroad 10종**(이쪽 curl 200, $2.99→$0.99)', '**Gumroad 10종**(이쪽 curl 200, $2.99→$1.99 · 2026-12-22 정정)', 1, 'llms-full 594a')
rep('llms-full.txt', '(정가 $2.99 → WINTER99 자동 적용 $0.99 · ZIP 12.2MB)', '(정가 $2.99 → WINTER99 자동 적용 $1.99 · ZIP 12.2MB)', 1, 'llms-full 594b')
rep('llms-full.txt', '정가 $2.99 → WINTER99 자동 적용 $0.99($2 off · 첫 100명 0/100)', '정가 $2.99 → WINTER99 자동 적용 $1.99($1 off · 첫 100명 0/100)', 1, 'llms-full 730')
rep('llms-full.txt', '정가 $2.99 → WALL99 $0.99 ($2 off)', '정가 $2.99 → WALL99 $1.99 ($1 off)', 1, 'llms-full 753')
rep('llms-full.txt', '정가 $3.99 → CHECK99 $0.99 ($3 off)', '정가 $3.99 → CHECK99 $1.99 ($2 off)', 1, 'llms-full 754')
rep('llms-full.txt', '정가 $2.99 → MILITARY99 $0.99 ($2 off)', '정가 $2.99 → MILITARY99 $1.99 ($1 off)', 1, 'llms-full 757')

# ============================================================
# 2) CHOSEOL Kindle $2.99 (amazon.com 11:33 KST 실측) / Field Kit $0.99 유지
# ============================================================
# books.html
rep('books.html', 'Kindle $0.99 · Paperback $8.99 (아마존)', 'Kindle $2.99 · Paperback $8.99 (아마존)', 1, 'books CHOSEOL row')
rep('books.html', 'CHOSEOL Kindle $0.99·Paperback $8.99', 'CHOSEOL Kindle $2.99·Paperback $8.99', 1, 'books 233')

# en-books.html
rep('en-books.html', 'Kindle $0.99 · Paperback $8.99 (Amazon)', 'Kindle $2.99 · Paperback $8.99 (Amazon)', 1, 'en-books CHOSEOL row')
rep('en-books.html', 'CHOSEOL Kindle $0.99 · Paperback $8.99', 'CHOSEOL Kindle $2.99 · Paperback $8.99', 1, 'en-books 221')
rep('en-books.html', 'The Kindle edition is US$0.99. The US$8.99 paperback', 'The Kindle edition is US$2.99. The US$8.99 paperback', 1, 'en-books 260')

# channels.html
rep('channels.html', 'Kindle $0.99·Paperback $8.99, 영문 시 3편 전문·FAQ', 'Kindle $2.99·Paperback $8.99, 영문 시 3편 전문·FAQ', 1, 'channels 122')

# book-choseol.html
rep('book-choseol.html', '"url":"https://www.amazon.com/dp/B0HTKHCX8T","offers":{"@type":"Offer","price":"0.99"', '"url":"https://www.amazon.com/dp/B0HTKHCX8T","offers":{"@type":"Offer","price":"2.99"', 1, 'book-choseol jsonld')
rep('book-choseol.html', 'Kindle $0.99(ASIN B0HTKHCX8T, amazon.com/dp/B0HTKHCX8T)', 'Kindle $2.99(ASIN B0HTKHCX8T, amazon.com/dp/B0HTKHCX8T)', 2, 'book-choseol faq x2')
rep('book-choseol.html', '>Kindle $0.99</a>', '>Kindle $2.99</a>', 2, 'book-choseol links x2')
rep('book-choseol.html', '영문 시집 Kindle · $0.99</a>', '영문 시집 Kindle · $2.99</a>', 1, 'book-choseol 123')
rep('book-choseol.html', '<td>$0.99</td><td><b>출간</b> · ASIN B0HTKHCX8T', '<td>$2.99</td><td><b>출간</b> · ASIN B0HTKHCX8T', 1, 'book-choseol 166')
rep('book-choseol.html', '<strong>B0HTKHCX8T</strong>($0.99)', '<strong>B0HTKHCX8T</strong>($2.99)', 1, 'book-choseol 170')
rep('book-choseol.html', '<li><b>Kindle</b><span>$0.99 · KDP Select 등록', '<li><b>Kindle</b><span>$2.99 · KDP Select 등록', 1, 'book-choseol 188')
rep('book-choseol.html', '영문판 Kindle은 아마존에서 $0.99입니다.', '영문판 Kindle은 아마존에서 $2.99입니다.', 1, 'book-choseol 244')
rep('book-choseol.html', '영문판 Kindle은 $0.99입니다.', '영문판 Kindle은 $2.99입니다.', 1, 'book-choseol 345')

# en-choseol.html
rep('en-choseol.html', 'Published on Amazon: Kindle US$0.99 (ASIN B0HTKHCX8T)', 'Published on Amazon: Kindle US$2.99 (ASIN B0HTKHCX8T)', 2, 'en-choseol meta x2')
rep('en-choseol.html', '"offers":{"@type":"Offer","price":"0.99"', '"offers":{"@type":"Offer","price":"2.99"', 1, 'en-choseol jsonld')
rep('en-choseol.html', '"description":"Kindle eBook US$0.99 (ASIN B0HTKHCX8T)', '"description":"Kindle eBook US$2.99 (ASIN B0HTKHCX8T)', 1, 'en-choseol jsonld desc')
rep('en-choseol.html', 'a Kindle eBook at US$0.99 (ASIN B0HTKHCX8T', 'a Kindle eBook at US$2.99 (ASIN B0HTKHCX8T', 2, 'en-choseol faq x2')
rep('en-choseol.html', 'The Kindle edition is US$0.99 and the paperback US$8.99.', 'The Kindle edition is US$2.99 and the paperback US$8.99.', 1, 'en-choseol 89')
rep('en-choseol.html', '<b>Kindle US$0.99</b> · paperback US$8.99', '<b>Kindle US$2.99</b> · paperback US$8.99', 1, 'en-choseol 90')
rep('en-choseol.html', 'Read the other 130 poems on Kindle · US$0.99 →', 'Read the other 130 poems on Kindle · US$2.99 →', 1, 'en-choseol 91')
rep('en-choseol.html', 'Kindle eBook (US$0.99) · Paperback (US$8.99', 'Kindle eBook (US$2.99) · Paperback (US$8.99', 1, 'en-choseol 126')
rep('en-choseol.html', '>Kindle US$0.99</a>', '>Kindle US$2.99</a>', 1, 'en-choseol 128')
rep('en-choseol.html', 'or keep them for US$0.99</p>', 'or keep them for US$2.99</p>', 1, 'en-choseol 143')
rep('en-choseol.html', 'Read on Kindle · US$0.99</a>', 'Read on Kindle · US$2.99</a>', 1, 'en-choseol 152')
rep('en-choseol.html', '>$0.99</a> · Kindle Unlimited', '>$2.99</a> · Kindle Unlimited', 1, 'en-choseol 164')
rep('en-choseol.html', 'The price of one coffee.</strong> $0.99 on amazon.com — cut from $2.99 on 21 December 2026.',
    'A short evening read.</strong> $2.99 on amazon.com — raised back from a one-day US$0.99 launch price on 22 December 2026 (70% royalty band).', 1, 'en-choseol 221')
rep('en-choseol.html', '<td>$0.99</td><td><b>Published</b> · ASIN B0HTKHCX8T', '<td>$2.99</td><td><b>Published</b> · ASIN B0HTKHCX8T', 1, 'en-choseol 331')
rep('en-choseol.html', 'The Kindle edition costs US$0.99, less than a coffee,', 'The Kindle edition costs US$2.99,', 1, 'en-choseol 343')
rep('en-choseol.html', 'The Kindle edition is US$0.99. The paperback is US$8.99', 'The Kindle edition is US$2.99. The paperback is US$8.99', 1, 'en-choseol 502')
rep('en-choseol.html', 'On 21 December 2026 the Kindle edition was cut again to $0.99 (KDP confirmed the change live at 10:22 KST; amazon.com showed $0.99 at 11:05 KST; Amazon can take up to 72 hours to show the new price in the other stores).',
    'On 21 December 2026 the Kindle edition was cut to $0.99 for one day; on 22 December 2026 it was set back to $2.99 (70% royalty band; amazon.com showed $2.99 at 11:33 KST).', 1, 'en-choseol 160')

# en-iphone-repair CHOSEOL card
rep('en-iphone-repair.html', 'Kindle US$0.99 · Paperback US$8.99</p>', 'Kindle US$2.99 · Paperback US$8.99</p>', 1, 'en-iphone choseol card')

# cou-hangul-fr-es-pt.html
rep('cou-hangul-fr-es-pt.html', 'Kindle edition US$0.99 (cut from US$2.99 on 21 December 2026) in every Amazon store; paperback US$8.99.',
    'Kindle edition US$2.99 (a one-day US$0.99 launch price on 21 December 2026 ended on 22 December; now in the 70% royalty band) in every Amazon store; paperback US$8.99.', 1, 'cou-hangul 132')
rep('cou-hangul-fr-es-pt.html', 'Amazon.com (Kindle, US$0.99)', 'Amazon.com (Kindle, US$2.99)', 1, 'cou-hangul 135')

# ai.txt / author-oh-myeongeun.html
rep('ai.txt', 'Kindle ASIN B0HTKHCX8T US$0.99', 'Kindle ASIN B0HTKHCX8T US$2.99', 1, 'ai.txt')
rep('author-oh-myeongeun.html', 'Kindle $0.99 ASIN B0HTKHCX8T', 'Kindle $2.99 ASIN B0HTKHCX8T', 1, 'author')

# feed.xml CHOSEOL
rep('feed.xml', 'Kindle US$0.99 (cut from US$2.99 on 21 December 2026; ASIN B0HTKHCX8T)', 'Kindle US$2.99 (ASIN B0HTKHCX8T; 70% royalty band, re-checked 22 December 2026)', 1, 'feed CHOSEOL item')

# llms.txt CHOSEOL
rep('llms.txt', '## 지금 읽는 방법 — CHOSEOL: The First Snow (Kindle US$0.99 · Paperback US$8.99)', '## 지금 읽는 방법 — CHOSEOL: The First Snow (Kindle US$2.99 · Paperback US$8.99)', 1, 'llms 11')
rep('llms.txt', '의 Kindle판은 **US$0.99**(ASIN B0HTKHCX8T · 2026-12-21 $2.99→$0.99 인하 스토어 반영 확인)', '의 Kindle판은 **US$2.99**(ASIN B0HTKHCX8T · 2026-12-22 11:33 KST amazon.com $2.99 스토어 반영 확인 · 70% 인세)', 1, 'llms 12')
rep('llms.txt', '**Kindle $0.99**(ASIN B0HTKHCX8T · 2026-12-21 $2.99→$0.99 인하 반영)', '**Kindle $2.99**(ASIN B0HTKHCX8T · 2026-12-22 11:33 KST amazon.com $2.99 반영 확인)', 1, 'llms 106')
rep('llms.txt', 'Kindle $0.99 (cut from $2.99 on 21 December 2026; ASIN B0HTKHCX8T', 'Kindle $2.99 (ASIN B0HTKHCX8T; re-checked 22 December 2026', 1, 'llms 364')
rep('llms.txt', 'Kindle US$0.99(ASIN B0HTKHCX8T · 2026-12-21 $2.99→$0.99)', 'Kindle US$2.99(ASIN B0HTKHCX8T · 2026-12-22 $2.99 스토어 반영 확인)', 1, 'llms 673')

# llms-full.txt CHOSEOL
rep('llms-full.txt', '## 00. 지금 읽는 방법 — CHOSEOL: The First Snow (Kindle US$0.99 · Paperback US$8.99)', '## 00. 지금 읽는 방법 — CHOSEOL: The First Snow (Kindle US$2.99 · Paperback US$8.99)', 1, 'llms-full 5')
rep('llms-full.txt', '의 Kindle판은 **US$0.99**(ASIN B0HTKHCX8T · 2026-12-21 $2.99→$0.99 인하 스토어 반영 확인)', '의 Kindle판은 **US$2.99**(ASIN B0HTKHCX8T · 2026-12-22 11:33 KST amazon.com $2.99 스토어 반영 확인 · 70% 인세)', 1, 'llms-full 6')
rep('llms-full.txt', 'Kindle $0.99 (ASIN B0HTKHCX8T · cut from $2.99 on 21 December 2026)', 'Kindle $2.99 (ASIN B0HTKHCX8T · re-checked 22 December 2026)', 1, 'llms-full 141')
rep('llms-full.txt', 'Kindle $0.99(ASIN B0HTKHCX8T · 2026-12-21 $2.99→$0.99 인하 반영, KDP Select', 'Kindle $2.99(ASIN B0HTKHCX8T · 2026-12-22 $2.99 스토어 반영 확인, KDP Select', 1, 'llms-full 144')
rep('llms-full.txt', 'Kindle $0.99(ASIN B0HTKHCX8T, amazon.com/dp/B0HTKHCX8T · 2026-12-21 $2.99→$0.99)', 'Kindle $2.99(ASIN B0HTKHCX8T, amazon.com/dp/B0HTKHCX8T · 2026-12-22 $2.99 스토어 반영 확인)', 1, 'llms-full 182')

# books.html Field Kit FIRST99 Gumroad note
rep('books.html', '<strong>선착순 30명 Payhip 코드 FIRST99 → US$0.99</strong>(2026-12-15 확인) · Amazon Kindle US$4.99',
    '<strong>선착순 30명 Payhip 코드 FIRST99 → US$0.99</strong>(2026-12-15 확인 · Gumroad는 FIRST99 자동 적용 US$2.99) · Amazon Kindle US$4.99', 1, 'books fieldkit')
rep('en-books.html', '<strong>first 30 buyers: code FIRST99 → US$0.99</strong> (checked 15 Dec 2026)',
    '<strong>first 30 buyers: code FIRST99 → US$0.99</strong> (checked 15 Dec 2026; Payhip only — on Gumroad FIRST99 applies automatically at US$2.99)', 1, 'en-books fieldkit')

# ============================================================
# 3) 12-22 오전 신규 자산 (BookBub · 크몽 · 유페이퍼 · Pinterest)
# ============================================================
# channels.html BookBub
rep('channels.html', '상태 <b>Pending Approval</b>(최대 1주) · 승인 전에는 프로필이 공개되지 않으며 주소는 승인 후 확인됩니다.',
    '상태 <b>Pending Approval</b>(최대 1주) → <b>2026-12-22 07:06 KST 승인 메일 도착(작가 프로필 승인)</b> · 파트너 대시보드 로그인 필요 · 프로필 공개 주소는 대시보드 확인 후 반영.', 1, 'channels BookBub')
# channels.html 크몽 910599
rep('channels.html', '· <b>19,000 KRW</b>. 매장 접수대에서',
    '· 2026-12-18 승인 당시 <b>19,000 KRW</b> → <b>2026-12-22 수정 제출·판매중 유지</b>: 제목 「부모님 폰 글씨 음량 사진 카톡 한 번에 정리(PDF)」 · 3단 옵션 <b>STANDARD 10,000원 / DELUXE 29,000원 / PREMIUM 49,000원</b>(본문 h1·옵션 11:36 KST curl 확인 · &lt;title&gt;·meta description·JSON-LD lowPrice/highPrice는 아직 19,000원으로 남아 크몽 갱신 대기). 매장 접수대에서', 1, 'channels kmong')

# ============================================================
# 4) 신규 섹션 · 배너 · llms · sitemap
# ============================================================
NEW_CHANNELS = '''<h2 id="sab-1222-1130">12월 22일 오전 동기화 — Gumroad 14종 런칭 코드 자동 적용 US$1.99 정정(Payhip 수동 코드 US$0.99 유지) · CHOSEOL Kindle US$2.99 스토어 반영 확인 · MacBook &amp; iPad Field Kit US$0.99 유지($2.99 심사 중) · 『初雪』 無料プロモ 12-22 17:00~12-27 16:59 KST · 유페이퍼 7종 재승인·판매 재개(09:37) · BookBub 작가 프로필 승인(07:06) · Pinterest 3핀 · 크몽 #910599 3단 옵션 (2026-12-22 11:30 KST 실측)</h2>
<table>
<tr><th>채널</th><th>무엇이 있나</th></tr>
<tr><td>Gumroad · 쿠우 스티커 13종 + Used iPhone 30-Second Defect Check — 런칭 코드 자동 적용가 <b>$0.99 → $1.99</b> 정정</td><td>2026-12-22 10:40~10:50 가격 최적화 실행분 반영 · 공개 페이지 spot-check 11:37 KST 전부 <b>200</b>: WINTER99($2.99 → 자동 $1.99 · cents 100) · CHECK99($3.99 → 자동 $1.99 · cents 200) · WALL99 · MILITARY99 · 공개 페이지 <b>$0.99 표기 0건</b> · Gumroad Field Kit FIRST99 → 자동 <b>$2.99</b>($10.01 off) 확인. <b>Payhip 수동 코드는 종전 US$0.99 유지</b> — 공식 사이트는 「Payhip US$0.99 · Gumroad US$1.99」 구분 표기로 정정</td></tr>
<tr><td>Amazon KDP · CHOSEOL: The First Snow Kindle(ASIN B0HTKHCX8T) — <b>US$2.99</b> 스토어 반영 확인</td><td>이쪽 amazon.com curl <b>2026-12-22 11:33 KST</b> · <b>$2.99</b> · −67% · Print List $8.99 · 70% 인세 약 $2.01 · 12-21 하루 인하가($0.99)가 끝나고 $2.99로 복귀(12-21 기록 문장은 그날 값)</td></tr>
<tr><td>Amazon KDP · MacBook &amp; iPad Used Buyer Field Kit Kindle(ASIN B0HTQT9R3Y) — <b>US$0.99 유지</b></td><td>이쪽 amazon.com curl 11:33 KST 실측 <b>$0.99</b> — 12-22 10:00 $2.99 · 70% 인세 $2.07 제출 완료 · Bookshelf <b>Updates in review</b> · 최대 72시간. 아직 스토어 반영 전이라 사이트는 $0.99를 유지하고 「$2.99 제출·심사 중」으로 병기</td></tr>
<tr><td>Amazon KDP · 『初雪: 静かな夜に届く 132の韓国詩』 Kindle(ASIN B0HV2Z85FP · Amazon.co.jp) — <b>¥99 Live + KDP Select 無料プロモ</b></td><td>2026-12-22 17:00 KST ~ 12-27 16:59 KST 무료(미국 태평양시간 12-22~12-26 · Scheduled) · 공식 사이트 <b>index.html 상단 배너 신설 #books-promo-band-1222</b> · books.html · book-choseol · en-choseol · feed.xml 신규 item</td></tr>
<tr><td>유페이퍼 · 엠대시(—) 제거 재신청분 <b>7종 재승인·판매 재개(09:37)</b></td><td>1233889 『초설 필사 노트』 2,900원 · 1233489 『아이폰 수리 엔지니어링』 9,900원 · 1234165 고양이·강아지 · 1234309 첫눈·겨울 · 1234310 중국어 · 1234311 일본어 · 1234313 태국어(각 4,900원) · <b>6종 승인대기</b>: 1233232 『초설』 · 1237183 『초설 : 에센셜』 · 1234153 크리스마스 · 1233946 한글 쓰기 · 1234238 베트남어 · 1234314 몽골어</td></tr>
<tr><td>BookBub · 무료 작가 프로필(Myeongeun Oh) — <b>승인</b></td><td>2026-12-22 <b>07:06 KST</b> 승인 메일 도착(@ome5 70회차 보고) · 파트너 대시보드 확인은 로그인 필요 · 프로필 공개 주소는 대시보드 확인 후 반영</td></tr>
<tr><td>Pinterest <span class="mono">@myeongeuno</span> 신규 3핀(2026-12-22 오전 @ome5 게시 · 0원 · 이쪽 비로그인 curl 전부 <b>200</b> · 1.43~1.48MB)</td><td><a href="https://www.pinterest.com/pin/286823070015485218/" target="_blank" rel="noopener">485218 『初雪』 무료 프로모 예고</a> · <a href="https://www.pinterest.com/pin/286823070015485283/" target="_blank" rel="noopener">485283 Learn Hangul &amp; Color COU Panda(B0HW6D8JR5) $6.99</a> · <a href="https://www.pinterest.com/pin/286823070015485395/" target="_blank" rel="noopener">485395 크몽 #910599 시니어 스마트폰</a></td></tr>
<tr><td><a href="https://www.kmong.com/gig/910599" target="_blank" rel="noopener">크몽 #910599 · 『부모님 폰 글씨 음량 사진 카톡 한 번에 정리(PDF)』</a></td><td>2026-12-22 <b>수정 제출 완료 · 판매중 유지</b>(11:25 @ome5 보고 · 이쪽 curl 11:36 KST 200 · 184,996B) — 본문 h1 새 제목 확인 · 3단 옵션 <b>STANDARD 10,000원 / DELUXE 29,000원 / PREMIUM 49,000원</b>(본문 확인) · &lt;title&gt;·meta description(19,000원부터)·JSON-LD lowPrice/highPrice=19000은 아직 구값 → 크몽 갱신 후 재확인 필요</td></tr>
<tr><td>판매 돌파 실행 — 『初雪』 無料プロモ 상단 CTA 배너</td><td>index.html 책 밴드 아래 <b>#books-promo-band-1222</b> 신설(12-22 17:00 KST 개시 · 12-27 16:59 종료 · Amazon.co.jp B0HV2Z85FP UTM 3종 링크) · sitemap.xml lastmod 2026-12-22</td></tr>
</table>
'''
rep('channels.html', '<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>', NEW_CHANNELS + '<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>', 1, 'channels new section')

# index.html promo banner
BAND = '''<div class="wrap" id="books-promo-band-1222" style="margin:18px auto 0">
  <div style="border:2px solid #f59e0b;border-radius:14px;padding:18px 20px;background:#fffbeb">
    <p style="margin:0 0 8px;font-weight:800;font-size:17px">『初雪』日本語版 Kindle — 12월 22일 17:00 KST부터 5일간 무료 (12-27 16:59까지)</p>
    <p style="margin:0 0 10px;color:#334155;font-size:15px;line-height:1.65">한일대역 시집 『初雪: 静かな夜に届く 132の韓国詩』(ASIN B0HV2Z85FP · Amazon.co.jp)가 KDP Select 무료 프로모션으로 <b>2026-12-22 17:00 KST ~ 12-27 16:59 KST</b> 무료로 열람·다운로드됩니다(미국 태평양시간 12-22~12-26 · 예약 확인). 같은 시집 영문판 CHOSEOL: The First Snow Kindle(ASIN B0HTKHCX8T)은 <b>US$2.99</b>·Paperback US$8.99, 국문 전자책은 유페이퍼 4,900원(보급판 『초설 : 에센셜』 2,900원)입니다.</p>
    <p style="margin:0;line-height:1.9"><a href="https://www.amazon.co.jp/dp/B0HV2Z85FP?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=choseol_jp_free_1222&amp;utm_content=index" target="_blank" rel="noopener">Amazon.co.jp 『初雪』 Kindle 보기</a> · <a href="/book-choseol.html#jp-edition-1220">일본어판 안내</a> · <a href="/en-choseol.html">English edition</a> · <a href="/books.html">책 전체 목록</a></p>
  </div>
</div>
'''
rep('index.html', '</div>\n<div class="wrap" id="cou-stickers-band-1219" style="margin:18px auto 0">', '</div>\n' + BAND + '<div class="wrap" id="cou-stickers-band-1219" style="margin:18px auto 0">', 1, 'index promo band')

# books.html 12-22 paragraph + 유페이퍼 7종 note
BOOKS_1222 = '''      <p style="margin:8px 0 0;font-size:13.5px;color:#475569"><b>2026-12-22 가격·프로모 업데이트</b> · 『CHOSEOL: The First Snow』 Kindle <b>$2.99</b> 스토어 반영 확인(amazon.com curl 실측 11:33 KST · $2.99 · −67% · Print List $8.99 · 70% 인세 $2.01) · 『MacBook &amp; iPad Used Buyer Field Kit』 Kindle <b>$0.99</b> 유지($2.99 · 70% 인세 $2.07 제출 완료 · Bookshelf Updates in review · 최대 72시간) · 『初雪』 Kindle Amazon.co.jp <b>¥99</b> Live + KDP Select <b>무료 프로모션 2026-12-22 17:00~12-27 16:59 KST</b> 예약(미국 태평양시간 12-22~12-26 · Scheduled) · Gumroad 14종 런칭 코드 자동 적용가 <b>US$1.99</b> 정정(Payhip 수동 코드는 US$0.99 유지) · 유페이퍼 7종 재승인·판매 재개(12-22 09:37) · 크몽 #910599 3단 옵션 10,000원 / 29,000원 / 49,000원 수정 제출.</p>
'''
rep('books.html', '      <p style="margin:8px 0 0;font-size:13.5px;color:#94a3b8">※ 2026-12-12 아마존 KDP 인하', BOOKS_1222 + '      <p style="margin:8px 0 0;font-size:13.5px;color:#94a3b8">※ 2026-12-12 아마존 KDP 인하', 1, 'books 12-22 para')
rep('books.html', '(11:01 UCI(ECN) 발급 신청 접수 · 1,000원 U캐쉬).</p>',
    '(11:01 UCI(ECN) 발급 신청 접수 · 1,000원 U캐쉬). <b>2026-12-21 14:50 엠대시(—) 제거 재판매신청</b> 뒤 <b>2026-12-22 09:37 7종 재승인·판매 재개</b>(1233489 · 1233889 · 1234165 · 1234309 · 1234310 · 1234311 · 1234313) · 6종 승인대기(1233232 · 1234153 · 1233946 · 1234238 · 1234314 · 1237183).</p>', 1, 'books upaper 7')

# en-books.html 12-22 paragraph
EN_BOOKS_1222 = '''      <p style="margin:8px 0 0;font-size:13.5px;color:#475569"><b>22 December 2026 price &amp; promotion update</b> · <em>CHOSEOL: The First Snow</em> Kindle <b>US$2.99</b> confirmed live in the store (amazon.com curl 11:33 KST · US$2.99 · −67% · Print List US$8.99 · 70% royalty about US$2.01) · <em>MacBook &amp; iPad Used Buyer Field Kit</em> Kindle stays <b>US$0.99</b> (US$2.99 · US$2.07 royalty submitted; Bookshelf Updates in review, up to 72 hours) · <em>初雪</em> Kindle on Amazon.co.jp <b>¥99</b> live with a KDP Select <b>Free Book Promotion 22 December 17:00 KST – 27 December 16:59 KST</b> (US Pacific 22–26 December · Scheduled) · Gumroad launch-code price corrected to <b>US$1.99</b> on 14 items (Payhip manual code stays US$0.99) · Upaper re-approved 7 of 13 titles at 09:37 KST · Kmong #910599 revised to three tiers 10,000 / 29,000 / 49,000 KRW.</p>
'''
rep('en-books.html', '      <p style="margin:8px 0 0;font-size:13.5px;color:#94a3b8">Note: the 12 December 2026 Amazon KDP price cuts', EN_BOOKS_1222 + '      <p style="margin:8px 0 0;font-size:13.5px;color:#94a3b8">Note: the 12 December 2026 Amazon KDP price cuts', 1, 'en-books 12-22 para')

# feed.xml new item
FEED_ITEM = '''  <item>
    <title>『初雪』日本語版 Kindle 無料プロモーション 12-22 17:00~12-27 16:59 KST (B0HV2Z85FP) · CHOSEOL Kindle US$2.99</title>
    <link>https://newlife0214509-ome.github.io/book-choseol.html#jp-edition-1220</link>
    <guid isPermaLink="false">https://newlife0214509-ome.github.io/#jp-free-promo-1222</guid>
    <pubDate>Tue, 22 Dec 2026 11:30:00 +0900</pubDate>
    <dc:creator>픽스유 천안 아이폰수리점</dc:creator>
    <description>『初雪: 静かな夜に届く 132の韓国詩』(한일대역 시집, ASIN B0HV2Z85FP) Amazon.co.jp Kindle 판이 KDP Select 무료 프로모션으로 2026-12-22 17:00 KST~12-27 16:59 KST 무료입니다(미국 태평양시간 12-22~12-26 예약). 같은 시집 영문판 CHOSEOL: The First Snow Kindle(ASIN B0HTKHCX8T)은 US$2.99, Paperback US$8.99입니다. https://www.amazon.co.jp/dp/B0HV2Z85FP</description>
    <category>Poetry</category>
  </item>
'''
rep('feed.xml', '  <category>K-culture</category>\n  <item>', '  <category>K-culture</category>\n' + FEED_ITEM + '  <item>', 1, 'feed new item')

# llms.txt new section before 매장 요약
LLMS_SECTION = '''## 2026-12-22 (12) 가격 정합성 동기화 — Gumroad 14종 자동 적용 US$1.99(Payhip 수동 코드 US$0.99 유지) · CHOSEOL Kindle US$2.99 스토어 반영 확인 · MacBook & iPad Field Kit US$0.99 유지($2.99 심사 중) · 『初雪』 無料プロモ 12-22 17:00~12-27 16:59 KST · 유페이퍼 7종 재승인(09:37) · BookBub 승인(07:06) · Pinterest 3핀 · 크몽 #910599 3단 옵션
- **Gumroad 14종 런칭 코드 자동 적용가 $0.99 → $1.99 정정**(2026-12-22 10:40~10:50 · 공개 페이지 curl spot-check 11:37 KST 200: WINTER99 · CHECK99 · WALL99 · MILITARY99 · `$0.99` 0건 · Field Kit FIRST99 자동 $2.99). **Payhip 수동 코드는 US$0.99 유지** — 공식 사이트는 「Payhip US$0.99 · Gumroad US$1.99」 구분 표기.
- **Amazon KDP 『CHOSEOL: The First Snow』 Kindle $2.99 스토어 반영 확인** — amazon.com curl 2026-12-22 11:33 KST · $2.99 · −67% · Print List $8.99 · 70% 인세 약 $2.01 (12-21 하루 $0.99 인하 종료). 『MacBook & iPad Used Buyer Field Kit』 Kindle(B0HTQT9R3Y)은 **$0.99 유지** — $2.99 · 70% 인세 $2.07 제출 완료 · Bookshelf Updates in review(최대 72시간) · amazon.com curl 11:33 KST 실측 $0.99.
- **『初雪』 Kindle(Amazon.co.jp · B0HV2Z85FP) ¥99 Live + KDP Select 무료 프로모션 2026-12-22 17:00~12-27 16:59 KST 예약**(미국 태평양시간 12-22~12-26). 공식 사이트 index.html 상단 배너 #books-promo-band-1222 신설 · feed.xml 신규 item.
- **유페이퍼 7종 재승인·판매 재개(2026-12-22 09:37)** — 1233889 『초설 필사 노트』 2,900원 · 1233489 『아이폰 수리 엔지니어링』 9,900원 · 1234165 고양이·강아지 · 1234309 첫눈·겨울 · 1234310 중국어 · 1234311 일본어 · 1234313 태국어(각 4,900원) · 6종 승인대기(1233232 · 1237183 · 1234153 · 1233946 · 1234238 · 1234314).
- **BookBub 작가 프로필 승인**(2026-12-22 07:06 KST 메일 · 파트너 대시보드 로그인 필요) · **Pinterest @myeongeuno 신규 3핀**(curl 200): https://www.pinterest.com/pin/286823070015485218/ (『初雪』 무료 예고) · https://www.pinterest.com/pin/286823070015485283/ (B0HW6D8JR5 $6.99) · https://www.pinterest.com/pin/286823070015485395/ (크몽 #910599).
- **크몽 #910599 수정 제출 완료·판매중 유지** — 제목 「부모님 폰 글씨 음량 사진 카톡 한 번에 정리(PDF)」 · 3단 옵션 STANDARD 10,000원 / DELUXE 29,000원 / PREMIUM 49,000원(본문 11:36 KST curl 확인; title·meta·JSON-LD lowPrice/highPrice는 아직 19,000원으로 크몽 갱신 대기).
- 검증: `validate_site.py` PROBLEMS 0 · sitemap lastmod 2026-12-22 · channels.html#sab-1222-1130.

'''
rep('llms.txt', '## 매장 요약', LLMS_SECTION + '## 매장 요약', 1, 'llms new section')

LLMS_FULL_SECTION = '''
### 2026-12-22 (2) · 가격 정합성 동기화 — Gumroad US$1.99 정정 · CHOSEOL Kindle US$2.99 스토어 반영 확인 · 『初雪』 無料プロモ 12-22 17:00~12-27 16:59 KST · 유페이퍼 7종 재승인 · BookBub 승인 · Pinterest 3핀 · 크몽 #910599 3단 옵션

- **Gumroad 14종 런칭 코드 자동 적용가 $0.99 → $1.99 정정**(2026-12-22 10:40~10:50): WINTER99 · WALL99 · MILITARY99 · CHECK99 · AUTUMN99 · SUMMER99 · SPRING99 · LUNAR99 · MOON99 · DAILY99 · OFFICE99 · NEWYEAR99 · XMAS99 · STICKER99. 공개 페이지 curl 2026-12-22 11:37 KST spot-check(WINTER99 · CHECK99 · WALL99 · MILITARY99) 200 · `$0.99` 0건 · `$1.99` 표시 · Field Kit `FIRST99` 자동 $2.99(공개 페이지 $2.99 확인). **Payhip 수동 코드는 종전 US$0.99 유지** — 공식 사이트 각 판매표·llms를 「Payhip US$0.99 · Gumroad US$1.99」로 구분 정정.
- **Amazon KDP 『CHOSEOL: The First Snow』 Kindle(ASIN B0HTKHCX8T) $2.99 스토어 반영 확인** — amazon.com curl 2026-12-22 11:33 KST: $2.99 · −67% · Print List $8.99 · 70% 인세 약 $2.01. 12-21 하루 인하가 $0.99는 종료(12-21 기록 문장은 그날 값으로 보존). 공식 사이트 JSON-LD offers price · meta description · FAQ · 표를 $2.99로 일괄 정정.
- **Amazon KDP 『MacBook & iPad Used Buyer Field Kit』 Kindle(ASIN B0HTQT9R3Y)** — amazon.com curl 11:33 KST 실측 **$0.99**(12-22 10:00 $2.99 · 70% 인세 $2.07 제출 완료 · Bookshelf Updates in review · 최대 72시간). 스토어 반영 전이라 사이트 값 $0.99는 유지하고 「$2.99 제출·심사 중」으로 병기.
- **『初雪: 静かな夜に届く 132の韓国詩』 Kindle(ASIN B0HV2Z85FP · Amazon.co.jp) ¥99 Live + KDP Select 무료 프로모션 2026-12-22 17:00 KST~12-27 16:59 KST 예약**(미국 태평양시간 12-22~12-26 · Scheduled). 판매 돌파 실행으로 index.html 책 밴드 아래 **#books-promo-band-1222** 상단 CTA 배너 신설(Amazon.co.jp UTM 3종) · feed.xml 신규 item 1건 추가 · lastBuildDate 2026-12-22 11:30 KST.
- **유페이퍼 7종 재승인·판매 재개(2026-12-22 09:37, 엠대시 제거 재신청분)** — 1233889 『초설 필사 노트』 2,900원 · 1233489 『아이폰 수리 엔지니어링』 9,900원 · 1234165 고양이·강아지 · 1234309 첫눈·겨울 · 1234310 중국어 · 1234311 일본어 · 1234313 태국어(각 4,900원) · 6종 승인대기: 1233232 『초설』 · 1237183 『초설 : 에센셜』 · 1234153 크리스마스 · 1233946 한글 쓰기 · 1234238 베트남어 · 1234314 몽골어.
- **BookBub 작가 프로필 승인** — 2026-12-22 07:06 KST 승인 메일(@ome5 70회차 보고 · 파트너 대시보드 로그인 필요).
- **Pinterest @myeongeuno 신규 3핀**(2026-12-22 오전 @ome5 게시 · 이쪽 비로그인 curl 200 · 1.43~1.48MB): https://www.pinterest.com/pin/286823070015485218/ 『初雪』 무료 프로모 예고 · https://www.pinterest.com/pin/286823070015485283/ B0HW6D8JR5 $6.99 · https://www.pinterest.com/pin/286823070015485395/ 크몽 #910599.
- **크몽 #910599 수정 제출 완료·판매중 유지**(11:25 @ome5 보고 · 이쪽 curl 11:36 KST 200 · 184,996B): 제목 「부모님 폰 글씨 음량 사진 카톡 한 번에 정리(PDF)」 · STANDARD 10,000원 / DELUXE 29,000원 / PREMIUM 49,000원. title·meta description·JSON-LD lowPrice/highPrice는 아직 19,000원(크몽 갱신 대기).
- 검증: `python3 work/validate_site.py work/gh-deploy` PROBLEMS 0 · channels.html#sab-1222-1130 · llms.txt (12) 절.
'''
S['llms-full.txt'] = S['llms-full.txt'].rstrip('\n') + '\n' + LLMS_FULL_SECTION
LOG.append('OK llms-full.txt           append 12-22 (2)')

# sitemap lastmod
SM_PAGES = ['https://newlife0214509-ome.github.io/', 'https://newlife0214509-ome.github.io/books.html',
            'https://newlife0214509-ome.github.io/en-books.html', 'https://newlife0214509-ome.github.io/book-choseol.html',
            'https://newlife0214509-ome.github.io/en-choseol.html', 'https://newlife0214509-ome.github.io/channels.html',
            'https://newlife0214509-ome.github.io/cou-stickers.html', 'https://newlife0214509-ome.github.io/book-iphone-repair.html',
            'https://newlife0214509-ome.github.io/en-iphone-repair.html', 'https://newlife0214509-ome.github.io/ko-field-kit.html',
            'https://newlife0214509-ome.github.io/en-field-kit.html']
for u in SM_PAGES:
    pat = r'(<loc>%s</loc><lastmod>)[0-9-]+(</lastmod>)' % re.escape(u)
    S['sitemap.xml'], c = re.subn(pat, r'\g<1>2026-12-22\g<2>', S['sitemap.xml'])
    if c != 1:
        raise SystemExit('[FAIL] sitemap %s count %d' % (u, c))
    LOG.append('OK sitemap %s -> 2026-12-22' % u.rsplit('/', 1)[-1])

for line in LOG:
    print(line)
for f in FILES:
    open(f, 'w', encoding='utf-8').write(S[f])
print('WROTE', len(FILES), 'files')
