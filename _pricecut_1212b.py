# -*- coding: utf-8 -*-
"""2026-12-12 가격 인하 2단계: 남은 문구 명시 치환. --write 로 기록."""
import sys
import io
import re

DRY = '--write' not in sys.argv

# (파일, old, new, 기대 횟수)
RULES = [
    # ---------- ko-field-kit.html ----------
    ('ko-field-kit.html', 'US$11.99', 'US$9.99', 12),
    ('ko-field-kit.html', 'US$14.99', 'US$13', 3),
    # ---------- en-field-kit.html ----------
    ('en-field-kit.html', 'US$14.99', 'US$13', 9),
    ('en-field-kit.html', 'for US$11.99 at', 'for US$9.99 at', 2),
    ('en-field-kit.html', 'Korean edition US$11.99', 'Korean edition US$9.99', 1),
    ('en-field-kit.html', 'Korean edition · US$11.99', 'Korean edition · US$9.99', 1),
    ('en-field-kit.html', '(US$11.99) ·', '(US$10.40) ·', 1),
    ('en-field-kit.html', 'Full kit, 20% off · US$11.99</a>', 'Full kit, 20% off · US$10.40</a>', 1),
    ('en-field-kit.html', 'checkout — US$11.99, applied', 'checkout — US$10.40, applied', 1),
    ('en-field-kit.html', '중고폰 실전 키트, US$11.99', '중고폰 실전 키트, US$9.99', 1),
    # ---------- hanok-mornings.html ----------
    ('hanok-mornings.html', '인쇄용 PDF US$6.99 · Payhip', '인쇄용 PDF US$4.99 · Payhip', 1),
    ('hanok-mornings.html', '(24장면 · 52쪽 · Gumroad·Payhip US$6.99)',
     '(24장면 · 52쪽 · Gumroad US$4.99 · Payhip US$6.99)', 1),
    # ---------- en-hanok-mornings.html ----------
    ('en-hanok-mornings.html', 'Printable PDF US$6.99 on Payhip', 'Printable PDF US$4.99 on Payhip', 1),
    ('en-hanok-mornings.html', '(24 scenes · 52 pages · US$6.99 on Gumroad and Payhip)',
     '(24 scenes · 52 pages · US$4.99 on Gumroad, US$6.99 on Payhip)', 1),
    # ---------- book-cou-cozy-korea.html ----------
    ('book-cou-cozy-korea.html', 'Gumroad·Payhip US$6.99 판매 중(결제 즉시 PDF)',
     'Gumroad US$4.99 · Payhip US$6.99 판매 중(결제 즉시 PDF)', 2),
    ('book-cou-cozy-korea.html', '두 곳에서 US$6.99에 판매 중이며',
     '두 곳에서 Gumroad US$4.99 · Payhip US$6.99에 판매 중이며', 2),
    ('book-cou-cozy-korea.html', 'Gumroad US$6.99 (판매 중)</a>', 'Gumroad US$4.99 (판매 중)</a>', 1),
    ('book-cou-cozy-korea.html', 'Gumroad · US$6.99 바로 받기', 'Gumroad · US$4.99 바로 받기', 1),
    ('book-cou-cozy-korea.html', 'Gumroad PDF (출력용·태블릿용)</a></td><td>US$6.99</td>',
     'Gumroad PDF (출력용·태블릿용)</a></td><td>US$4.99</td>', 1),
    # ---------- en-cou-cozy-korea.html ----------
    ('en-cou-cozy-korea.html', 'US$6.99 on Gumroad and Payhip.', 'US$4.99 on Gumroad, US$6.99 on Payhip.', 2),
    ('en-cou-cozy-korea.html', 'US$6.99 on Gumroad (https://', 'US$4.99 on Gumroad (https://', 2),
    ('en-cou-cozy-korea.html', 'Gumroad · US$6.99 (on sale)', 'Gumroad · US$4.99 (on sale)', 1),
    ('en-cou-cozy-korea.html', 'Get it on Gumroad · US$6.99', 'Get it on Gumroad · US$4.99', 1),
    ('en-cou-cozy-korea.html', 'Gumroad PDF (for printing and tablets)</a></td><td>US$6.99</td>',
     'Gumroad PDF (for printing and tablets)</a></td><td>US$4.99</td>', 1),
    # ---------- 쿠우 낱권 국문: 남은 Gumroad 표기 ----------
    ('book-cou-kwave-christmas.html', 'Gumroad US$4.99</a>', 'Gumroad US$3.99</a>', 2),
    ('book-cou-kwave-christmas.html', 'English printable US$4.99 (Gumroad)', 'English printable US$3.99 (Gumroad)', 1),
    ('book-cou-pets.html', 'English printable US$4.99 (Gumroad)', 'English printable US$3.99 (Gumroad)', 1),
    ('book-cou-pets.html', 'PDF · US$4.99</a>', 'PDF · US$3.99</a>', 1),
    ('book-cou-pets.html', 'English printable US$4.99 ·', 'English printable US$3.99 ·', 1),
    ('book-cou-pets.html', 'Gumroad·Payhip 영문·출력용 PDF US$4.99 판매 중',
     'Gumroad US$3.99 · Payhip US$4.99 영문·출력용 PDF 판매 중', 2),
    ('book-cou-pets.html', 'Gumroad·Payhip에서 각 US$4.99이고', 'Gumroad US$3.99 · Payhip US$4.99이고', 2),
    ('book-cou-pets.html', 'Gumroad에서 영문·출력용 PDF US$4.99로', 'Gumroad에서 영문·출력용 PDF US$3.99로', 2),
    ('book-cou-pets.html', 'Gumroad·Payhip(영문·출력용) US$4.99', 'Gumroad US$3.99 · Payhip US$4.99(영문·출력용)', 1),
    ('book-cou-pets.html', 'Gumroad US$4.99</a>', 'Gumroad US$3.99</a>', 1),
    ('book-cou-winter.html', 'Gumroad · Payhip US$4.99 판매 중', 'Gumroad US$3.99 · Payhip US$4.99 판매 중', 1),
    ('book-cou-winter.html', 'Gumroad · US$4.99</a>', 'Gumroad · US$3.99</a>', 1),
    ('book-cou-winter.html', 'Gumroad와 Payhip에서 US$4.99로 판매를 시작했습니다',
     'Gumroad US$3.99 · Payhip US$4.99로 판매를 시작했습니다', 2),
    ('book-cou-winter.html', 'English printable US$4.99.', 'English printable US$3.99.', 1),
    ('book-cou-winter.html', 'English printable US$4.99 ·', 'English printable US$3.99 ·', 1),
    # ---------- 쿠우 낱권 영문: 남은 Gumroad 표기 ----------
    ('en-cou-chinese.html', 'US$4.99 on Gumroad.', 'US$3.99 on Gumroad.', 2),
    ('en-cou-japanese.html', 'US$4.99 on Gumroad.', 'US$3.99 on Gumroad.', 2),
    ('en-cou-thai.html', 'US$4.99 on Gumroad.', 'US$3.99 on Gumroad.', 2),
    ('en-cou-pets.html', 'US$4.99 on Gumroad.', 'US$3.99 on Gumroad.', 2),
    ('en-cou-kwave-christmas.html', '<strong>US$4.99</strong> on Gumroad', '<strong>US$3.99</strong> on Gumroad', 1),
    ('en-cou-kwave-christmas.html', 'Gumroad US$4.99</a>', 'Gumroad US$3.99</a>', 1),
    ('en-cou-kwave-christmas.html', 'Printable PDF · US$4.99</a>', 'Printable PDF · US$3.99</a>', 1),
    ('en-cou-kwave-christmas.html', 'Sold as a PDF on Gumroad for US$4.99', 'Sold as a PDF on Gumroad for US$3.99', 2),
    ('en-cou-pets.html', 'Sold as a PDF on Gumroad for US$4.99', 'Sold as a PDF on Gumroad for US$3.99', 2),
    ('en-cou-pets.html', 'Gumroad and Payhip (US$4.99)', 'Gumroad (US$3.99) and Payhip (US$4.99)', 1),
    ('en-cou-pets.html', 'Gumroad US$4.99</a>', 'Gumroad US$3.99</a>', 1),
    ('en-cou-pets.html', 'Printable PDF · US$4.99</a>', 'Printable PDF · US$3.99</a>', 1),
]

# 표 안의 Gumroad 행 가격(구조 동일): <tr><td>Gumroad</td> ... <td>US$4.99</td>
ROW = re.compile(r'(<tr><td>Gumroad</td>(?:(?!</tr>).)*?<td>)US\$4\.99(</td>)', re.S)

bad = []
total = 0
for path, old, new, want in RULES:
    s = io.open(path, encoding='utf-8').read()
    c = s.count(old)
    if c != want:
        bad.append((path, old, c, want))
    if c:
        total += c
        if not DRY:
            io.open(path, 'w', encoding='utf-8').write(s.replace(old, new))

# 표 행 처리
rowfiles = ['book-cou-winter.html', 'book-cou-kwave-christmas.html', 'book-cou-pets.html']
for f in rowfiles:
    s = io.open(f, encoding='utf-8').read()
    s2, n = ROW.subn(r'\g<1>US$3.99\g<2>', s)
    print('row', f, n)
    total += n
    if not DRY and n:
        io.open(f, 'w', encoding='utf-8').write(s2)

print('total', total)
for b in bad:
    print('COUNT MISMATCH', b)
