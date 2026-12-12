# -*- coding: utf-8 -*-
"""2026-12-12 가격 인하 6단계: llms.txt·llms-full.txt·ai.txt·feed.xml."""
import sys
import io

DRY = '--write' not in sys.argv

RULES = [
    # llms.txt
    ('llms.txt', '**인쇄용 PDF US$6.99**', '**인쇄용 PDF US$4.99**', 1),
    ('llms.txt', '영문판 US$3.99', '영문판 US$2.99', 1),
    ('llms.txt', '영문·출력용 PDF판 US$4.99 판매 중', '영문·출력용 PDF판 US$3.99 판매 중', 1),
    ('llms.txt', '영문·출력용 PDF US$4.99', '영문·출력용 PDF US$3.99', 2),
    ('llms.txt', '**Gumroad US$4.99**', '**Gumroad US$3.99**', 1),
    ('llms.txt', '**US$19.99**(따로 사면 US$24.95)', '**US$14.99**(따로 사면 US$19.95~US$24.95)', 1),
    ('llms.txt', 'Read Korea in Color US$9.99 https://gomgomhimusic', 'Read Korea in Color US$6.99 https://gomgomhimusic', 1),
    ('llms.txt', 'US$6.99 https://gomgomhimusic', 'US$4.99 https://gomgomhimusic', 1),
    ('llms.txt', '9곡 OST(US$9.99', '9곡 OST(US$6.99', 1),
    ('llms.txt', 'US$14.99 https://payhip.com/b/8enUt', 'US$13 https://payhip.com/b/8enUt', 1),
    ('llms.txt', 'US$11.99 https://payhip.com/b/H8aAS', 'US$9.99 https://payhip.com/b/H8aAS', 1),
    ('llms.txt', 'FIELDKIT20(US$14.99→US$11.99)', 'FIELDKIT20(US$13→US$10.40)', 1),
    ('llms.txt', 'Gumroad·Payhip US$6.99', 'Gumroad US$4.99 · Payhip US$6.99', 1),
    ('llms.txt', 'US$4.99 on Gumroad', 'US$3.99 on Gumroad', 3),
    ('llms.txt', 'US$4.99(Gumroad·Payhip)', 'Gumroad US$3.99 · Payhip US$4.99', 2),
    # llms-full.txt
    ('llms-full.txt', '영문판 US$3.99', '영문판 US$2.99', 1),
    ('llms-full.txt', '영문·출력용 PDF판 US$4.99 판매 중', '영문·출력용 PDF판 US$3.99 판매 중', 1),
    ('llms-full.txt', '영문·출력용 PDF US$4.99', '영문·출력용 PDF US$3.99', 2),
    ('llms-full.txt', '**US$19.99 판매 중**(따로 사면 US$24.95, 각 US$4.99)',
     '**US$14.99 판매 중**(따로 사면 Gumroad US$19.95 · Payhip US$24.95)', 1),
    ('llms-full.txt', 'Read Korea in Color US$9.99 https://gomgomhimusic', 'Read Korea in Color US$6.99 https://gomgomhimusic', 1),
    ('llms-full.txt', 'US$6.99 https://gomgomhimusic', 'US$4.99 https://gomgomhimusic', 1),
    ('llms-full.txt', '9곡 OST(US$9.99', '9곡 OST(US$6.99', 1),
    ('llms-full.txt', 'US$14.99 https://payhip.com/b/8enUt', 'US$13 https://payhip.com/b/8enUt', 1),
    ('llms-full.txt', 'US$11.99 https://payhip.com/b/H8aAS', 'US$9.99 https://payhip.com/b/H8aAS', 1),
    ('llms-full.txt', 'FIELDKIT20(US$14.99→US$11.99', 'FIELDKIT20(US$13→US$10.40', 2),
    ('llms-full.txt', 'Gumroad·Payhip US$6.99 판매 중', 'Gumroad US$4.99 · Payhip US$6.99 판매 중', 1),
    ('llms-full.txt', '**Gumroad US$4.99**', '**Gumroad US$3.99**', 1),
    # ai.txt
    ('ai.txt', 'Gumroad US$9.99 판매 중', 'Gumroad US$6.99 판매 중', 1),
    # feed.xml
    ('feed.xml', 'Gumroad와 Payhip에서 US$4.99에 판매를 시작했고',
     'Gumroad US$3.99 · Payhip US$4.99에 판매를 시작했고', 1),
    ('feed.xml', '(영문판 US$3.99)', '(영문판 US$2.99)', 1),
    ('feed.xml', 'Gumroad에서 US$3.99입니다', 'Gumroad에서 US$2.99입니다', 1),
]

total = 0
for path, old, new, want in RULES:
    s = io.open(path, encoding='utf-8').read()
    c = s.count(old)
    if c != want:
        print('COUNT', c, want, path, '|', old)
    total += c
    if c and not DRY:
        io.open(path, 'w', encoding='utf-8').write(s.replace(old, new))
print('total', total)
