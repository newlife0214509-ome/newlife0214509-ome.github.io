# -*- coding: utf-8 -*-
"""2026-12-12 가격 인하 3단계: 잔여 문구 정리."""
import sys
import io
import re

DRY = '--write' not in sys.argv

RULES = [
    ('book-cou-kwave-christmas.html', '영문·출력용판은 Gumroad <strong>US$4.99</strong>로',
     '영문·출력용판은 Gumroad <strong>US$3.99</strong>로', 1),
    ('book-cou-pets.html', '국문 PDF 4,900원(유페이퍼) · English printable US$4.99.',
     '국문 PDF 4,900원(유페이퍼) · English printable US$3.99.', 1),
    ('book-cou-pets.html', '·Payhip(https://payhip.com/b/0ZfSd) 각 US$4.99입니다',
     '·Payhip(https://payhip.com/b/0ZfSd)은 Gumroad US$3.99 · Payhip US$4.99입니다', 2),
    ('book-cou-winter.html', 'English printable US$4.99 (Gumroad)', 'English printable US$3.99 (Gumroad)', 1),
    ('book-cou-winter.html', '>Gumroad US$4.99</a>', '>Gumroad US$3.99</a>', 1),
    ('en-cou-winter.html', 'Gumroad · Payhip US$4.99 on sale', 'Gumroad US$3.99 · Payhip US$4.99 on sale', 1),
    ('en-cou-winter.html', '>Gumroad US$4.99</a>', '>Gumroad US$3.99</a>', 1),
    ('en-cou-winter.html', 'Gumroad · US$4.99</a>', 'Gumroad · US$3.99</a>', 1),
    ('en-cou-winter.html', '31 pages, US$4.99 printable PDF.', '31 pages, US$3.99 printable PDF.', 1),
    ('en-cou-winter.html', '32 pages, US$4.99.', '32 pages, US$3.99.', 1),
    ('en-cou-winter.html', 'US$4.99 on Gumroad.</p>', 'US$3.99 on Gumroad.</p>', 1),
    ('en-cou-pets.html', 'sold as a PDF on Gumroad for US$4.99 since', 'sold as a PDF on Gumroad for US$3.99 since', 2),
    ('en-cou-pets.html', '<strong>US$4.99</strong> on Gumroad and Payhip;',
     '<strong>US$3.99</strong> on Gumroad, US$4.99 on Payhip;', 1),
]

ROW = re.compile(r'(<tr>\s*<td>Gumroad</td>(?:(?!</tr>).)*?<td>)US\$4\.99(</td>)', re.S)

total = 0
for path, old, new, want in RULES:
    s = io.open(path, encoding='utf-8').read()
    c = s.count(old)
    if c != want:
        print('COUNT', c, want, path, old)
    total += c
    if c and not DRY:
        io.open(path, 'w', encoding='utf-8').write(s.replace(old, new))

import glob
for f in sorted(glob.glob('en-cou-*.html') + glob.glob('book-cou-*.html')):
    s = io.open(f, encoding='utf-8').read()
    s2, n = ROW.subn(r'\g<1>US$3.99\g<2>', s)
    if n:
        print('row', f, n)
        total += n
        if not DRY:
            io.open(f, 'w', encoding='utf-8').write(s2)
print('total', total)
