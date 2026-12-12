# -*- coding: utf-8 -*-
"""2026-12-12 가격 인하 5단계: 도서 목록 2페이지(books.html, en-books.html)."""
import sys
import io
import re

DRY = '--write' not in sys.argv

SIMPLE = [
    # ---------- books.html ----------
    ('books.html', 'US$4.99~US$9.99에 팝니다', 'US$2.99~US$19.99에 팝니다', 2),
    ('books.html', 'Gumroad 인쇄용 PDF US$6.99', 'Gumroad 인쇄용 PDF US$4.99', 1),
    ('books.html', 'Payhip US$9.99 · Gumroad US$9.99', 'Payhip US$9.99 · Gumroad US$6.99', 1),
    ('books.html', '<td>Payhip US$6.99</td>', '<td>Payhip US$6.99 · Gumroad US$4.99</td>', 1),
    ('books.html', 'Gumroad·Payhip US$6.99(판매 중)', 'Gumroad US$4.99 · Payhip US$6.99(판매 중)', 1),
    ('books.html', '<td>Payhip · Gumroad US$14.99</td>', '<td>Payhip · Gumroad US$13</td>', 1),
    ('books.html', '<td>Payhip · Gumroad US$11.99</td>', '<td>Payhip · Gumroad US$9.99</td>', 1),
    ('books.html', '영문 US$3.99(Gumroad)', '영문 US$2.99(Gumroad)', 1),
    ('books.html', '키트 소개 보기 · US$11.99 →', '키트 소개 보기 · US$9.99 →', 1),
    ('books.html', 'Used iPhone Field Kit US$14.99 · 중고폰 실전 키트 US$11.99',
     'Used iPhone Field Kit US$13 · 중고폰 실전 키트 US$9.99', 1),
    ('books.html', '9곡 OST(US$9.99, Gumroad)', '9곡 OST(US$6.99, Gumroad)', 1),
    ('books.html', '"price":"14.99"', '"price":"13.00"', 1),
    ('books.html', '"price":"11.99"', '"price":"9.99"', 1),
    # ---------- en-books.html ----------
    ('en-books.html', 'from US$4.99 to US$19.99 — the two multi-book bundles are US$19.99 each',
     'from US$2.99 to US$19.99 — the two multi-book bundles are US$19.99 and US$14.99', 2),
    ('en-books.html', 'US$9.99 on Payhip and Gumroad.', 'US$6.99 on Gumroad, US$9.99 on Payhip.', 2),
    ('en-books.html', 'Each is US$4.99.', 'Each is US$3.99 on Gumroad and US$4.99 on Payhip.', 1),
    ('en-books.html', 'Mega Bundle for US$19.99, against US$24.95 bought separately.',
     'Mega Bundle for US$14.99, against US$19.95 on Gumroad or US$24.95 on Payhip bought separately.', 1),
    ('en-books.html', 'PDF US$6.99 (Gumroad, Payhip)', 'PDF US$4.99 (Gumroad, Payhip)', 1),
    ('en-books.html', '<td>US$6.99 on Payhip</td>', '<td>US$6.99 on Payhip · US$4.99 on Gumroad</td>', 1),
    ('en-books.html', 'US$19.99 on Gumroad and Payhip (US$24.95 bought separately)',
     'US$14.99 on Gumroad and Payhip (US$19.95 on Gumroad, US$24.95 on Payhip bought separately)', 1),
    ('en-books.html', 'US$6.99 on Gumroad and Payhip; Amazon KDP',
     'US$4.99 on Gumroad, US$6.99 on Payhip; Amazon KDP', 1),
    ('en-books.html', 'US$4.99 on Gumroad</td>', 'US$3.99 on Gumroad</td>', 1),
    ('en-books.html', 'US$14.99 on Payhip · 20% off with code FIELDKIT20 (US$11.99)',
     'US$13 on Payhip · 20% off with code FIELDKIT20 (US$10.40)', 1),
    ('en-books.html', 'US$11.99 on Payhip</td>', 'US$9.99 on Payhip</td>', 1),
    ('en-books.html', 'US$3.99 on Gumroad</td>', 'US$2.99 on Gumroad</td>', 1),
    ('en-books.html', 'Used iPhone Field Kit US$14.99 (20% off with code FIELDKIT20) · Korean used-phone kit US$11.99',
     'Used iPhone Field Kit US$13 (20% off with code FIELDKIT20 — US$10.40) · Korean used-phone kit US$9.99', 1),
    ('en-books.html', ', for US$19.99 (US$24.95 separately)', ', for US$14.99 (US$24.95 separately)', 1),
    ('en-books.html', '(US$9.99 on Gumroad)', '(US$6.99 on Gumroad)', 1),
]

# 줄바꿈이 낀 문단 (정규식)
REGEX = [
    ('books.html',
     r'First Snow &amp; Winter US\$4\.99 · Read Korea in Color US\$9\.99 · Hanok Mornings US\$6\.99 ·\s+쿠우 워크북 2종 각 US\$4\.99 · 초설 필사 노트 US\$3\.99\.',
     'First Snow &amp; Winter US$3.99 · Read Korea in Color US$6.99 · Hanok Mornings US$4.99 · '
     '5개국어 메가 번들 US$14.99 · 쿠우 워크북 각 US$3.99 · 초설 필사 노트 US$2.99.', 1),
    ('en-books.html',
     r'Printable English PDFs: First Snow &amp; Winter US\$4\.99 · Read Korea in Color US\$9\.99 ·\s+Hanok Mornings US\$6\.99 · two COU workbooks at US\$4\.99 · the transcription notebook US\$3\.99 ·\s+the five-language 500-page (.*?)Mega Bundle</a> US\$19\.99\.',
     'Printable English PDFs: First Snow &amp; Winter US$3.99 · Read Korea in Color US$6.99 · '
     'Hanok Mornings US$4.99 · COU workbooks at US$3.99 · the transcription notebook US$2.99 · '
     'the five-language 500-page \\1Mega Bundle</a> US$14.99.', 1),
]

total = 0
for path, old, new, want in SIMPLE:
    s = io.open(path, encoding='utf-8').read()
    c = s.count(old)
    if c != want:
        print('COUNT', c, want, path, '|', old)
    total += c
    if c and not DRY:
        io.open(path, 'w', encoding='utf-8').write(s.replace(old, new))

for path, pat, repl, want in REGEX:
    s = io.open(path, encoding='utf-8').read()
    s2, n = re.subn(pat, repl, s)
    if n != want:
        print('REGEX COUNT', n, want, path)
    total += n
    if n and not DRY:
        io.open(path, 'w', encoding='utf-8').write(s2)
print('total', total)
