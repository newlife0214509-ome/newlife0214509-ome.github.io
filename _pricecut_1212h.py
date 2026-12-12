# -*- coding: utf-8 -*-
"""2026-12-12 확정가 최종 정리(2): 남은 채널 문구·번들·OST·필사노트·KDP 심사 표기."""
import glob
import io

def rep(path, old, new, want=None):
    s = io.open(path, encoding='utf-8').read()
    c = s.count(old)
    if want is not None and c != want:
        print('COUNT', c, want, path, '|', old[:70])
    if c:
        io.open(path, 'w', encoding='utf-8').write(s.replace(old, new))
    return c

FILES = sorted(set(glob.glob('*.html') + glob.glob('*.txt') + glob.glob('*.xml')))
# 두 채널 동일가 문구 정리
for f in FILES:
    s = io.open(f, encoding='utf-8').read(); o = s
    s = s.replace('US$3.99 on Gumroad, US$4.99 on Payhip', 'US$3.99 on Gumroad and Payhip')
    s = s.replace('Gumroad US$3.99 · Payhip US$4.99', 'Gumroad·Payhip US$3.99')
    s = s.replace('Gumroad US$4.99 · Payhip US$6.99', 'Gumroad·Payhip US$3.99')
    s = s.replace('US$4.99 on Gumroad, US$6.99 on Payhip', 'US$3.99 on Gumroad and Payhip')
    s = s.replace('US$3.99 on Gumroad, US$6.99 on Payhip', 'US$3.99 on Gumroad and Payhip')
    s = s.replace('Gumroad US$3.99 · Payhip US$3.99', 'Gumroad·Payhip US$3.99')
    if s != o:
        io.open(f, 'w', encoding='utf-8').write(s)

# en-books 도서표·FAQ
rep('en-books.html', 'US$9.99 on Payhip and Gumroad', 'US$6.99 on Payhip and Gumroad', 2)
rep('en-books.html', '<td>US$6.99 on Payhip and Gumroad</td>', '<td>US$3.99 on Payhip and Gumroad</td>', 1)
rep('en-books.html', '(US$19.95 on Gumroad, US$24.95 on Payhip bought separately)',
    '(US$19.95 bought separately)', 1)
rep('en-books.html', 'Read Korea in Color US$9.99 · Cozy Korea US$6.99', 'Read Korea in Color US$6.99 · Cozy Korea US$3.99', 1)
rep('en-books.html', 'Mega Bundle (500 pages)</a>, for US$14.99 (US$24.95 separately)',
    'Mega Bundle (500 pages)</a>, for US$14.99 (US$19.95 separately)', 1)

# 5권 묶음 Shelf: 19.99 -> 14.99 / 31.95 -> 22.95
rep('book-cou-pets.html', '5권 묶음 US$19.99</a>', '5권 묶음 US$14.99</a>', 1)
rep('book-cou-pets.html', 'Payhip 5권 묶음 US$19.99', 'Payhip 5권 묶음 US$14.99')
rep('book-cou-pets.html', 'Payhip 묶음은 US$19.99', 'Payhip 묶음은 US$14.99')
rep('book-cou-pets.html', 'US$19.99(따로 사면 US$31.95)', 'US$14.99(따로 사면 US$22.95)')
rep('en-cou-pets.html', 'All 5 books · US$19.99</a>', 'All 5 books · US$14.99</a>', 1)
rep('en-cou-pets.html', 'Payhip five-book bundle US$19.99', 'Payhip five-book bundle US$14.99')
rep('en-cou-pets.html', 'for US$19.99 (https://payhip.com/b/pLjWc; US$31.95 bought',
    'for US$14.99 (https://payhip.com/b/pLjWc; US$22.95 bought')
rep('en-cou-pets.html', 'US$19.99 (US$31.95 bought separately)', 'US$14.99 (US$22.95 bought separately)')
rep('books.html', '<td>Payhip US$14.99 (따로 사면 US$22.95)</td>', '<td>Payhip US$14.99 (따로 사면 US$22.95)</td>')
rep('en-books.html', 'US$19.99 on Payhip (US$22.95 bought separately)', 'US$14.99 on Payhip (US$22.95 bought separately)')

# llms 계열
rep('llms.txt', 'Read Korea in Color(그림사전 컬러링북, 장면 50·낱말 400·110쪽) US$9.99 https://payhip.com/b/b3tyG',
    'Read Korea in Color(그림사전 컬러링북, 장면 50·낱말 400·110쪽) US$6.99 https://payhip.com/b/b3tyG', 1)
rep('llms.txt', 'Cozy Korea(힐링 동물 컬러링북, 한옥·카페·K-펫 52쪽) US$6.99 https://payhip.com/b/GYONv',
    'Cozy Korea(힐링 동물 컬러링북, 한옥·카페·K-펫 52쪽) US$3.99 https://payhip.com/b/GYONv', 1)
rep('llms.txt', 'K-Wave Christmas Hangul & Coloring(31쪽) US$4.99 https://payhip.com/b/5URGO',
    'K-Wave Christmas Hangul & Coloring(31쪽) US$3.99 https://payhip.com/b/5URGO', 1)
rep('llms.txt', 'Cats & Dogs — Learn Hangul & Color(32쪽) US$4.99 https://payhip.com/b/0ZfSd',
    'Cats & Dogs — Learn Hangul & Color(32쪽) US$3.99 https://payhip.com/b/0ZfSd', 1)
rep('llms.txt', 'First Snow & Winter Hangul & Coloring(31쪽) US$4.99 https://payhip.com/b/5p3z8',
    'First Snow & Winter Hangul & Coloring(31쪽) US$3.99 https://payhip.com/b/5p3z8', 1)
rep('llms.txt', 'US$19.99** https://payhip.com/b/pLjWc', 'US$14.99** https://payhip.com/b/pLjWc', 1)
rep('llms.txt', '따로 사면 US$31.95', '따로 사면 US$22.95')
rep('llms.txt', 'US$14.99**(따로 사면 US$19.95~US$24.95)', 'US$14.99**(따로 사면 US$19.95)', 1)
rep('llms-full.txt', 'Read Korea in Color(그림사전 컬러링북, 장면 50·낱말 400·110쪽) US$9.99 https://payhip.com/b/b3tyG',
    'Read Korea in Color(그림사전 컬러링북, 장면 50·낱말 400·110쪽) US$6.99 https://payhip.com/b/b3tyG', 1)
rep('llms-full.txt', 'Cozy Korea(힐링 동물 컬러링북, 한옥·카페·K-펫 52쪽) US$6.99 https://payhip.com/b/GYONv',
    'Cozy Korea(힐링 동물 컬러링북, 한옥·카페·K-펫 52쪽) US$3.99 https://payhip.com/b/GYONv', 1)
rep('llms-full.txt', 'K-Wave Christmas Hangul & Coloring(31쪽) US$4.99 https://payhip.com/b/5URGO',
    'K-Wave Christmas Hangul & Coloring(31쪽) US$3.99 https://payhip.com/b/5URGO', 1)
rep('llms-full.txt', 'Cats & Dogs — Learn Hangul & Color(32쪽) US$4.99 https://payhip.com/b/0ZfSd',
    'Cats & Dogs — Learn Hangul & Color(32쪽) US$3.99 https://payhip.com/b/0ZfSd', 1)
rep('llms-full.txt', 'First Snow & Winter Hangul & Coloring(31쪽) US$4.99 https://payhip.com/b/5p3z8',
    'First Snow & Winter Hangul & Color(31쪽) US$3.99 https://payhip.com/b/5p3z8')
rep('llms-full.txt', 'First Snow & Winter Hangul & Coloring(31쪽) US$4.99 https://payhip.com/b/5p3z8',
    'First Snow & Winter Hangul & Coloring(31쪽) US$3.99 https://payhip.com/b/5p3z8')
rep('llms-full.txt', 'US$19.99** https://payhip.com/b/pLjWc', 'US$14.99** https://payhip.com/b/pLjWc', 1)
rep('llms-full.txt', '따로 사면 US$31.95', '따로 사면 US$22.95')
rep('llms-full.txt', '**Payhip US$4.99** https://payhip.com/b/5p3z8', '**Payhip US$3.99** https://payhip.com/b/5p3z8')

# OST / 한글 쓰기 카드
rep('book-iphone-repair.html', '디지털 앨범 US$9.99 · Gumroad', '디지털 앨범 US$6.99 · Gumroad', 1)
rep('book-iphone-repair.html', '국문 PDF 4,900원 · 영문 US$4.99', '국문 PDF 4,900원 · 영문 US$3.99', 1)
rep('book-iphone-repair.html', '영문·출력용 PDF US$4.99', '영문·출력용 PDF US$3.99', 1)
rep('en-iphone-repair.html', 'Digital album · US$9.99', 'Digital album · US$6.99', 1)
rep('hanok-mornings.html', '(24장면 · 52쪽 · Gumroad US$4.99 · Payhip US$6.99)', '(24장면 · 52쪽 · Gumroad·Payhip US$3.99)', 1)
rep('en-hanok-mornings.html', '(24 scenes · 52 pages · US$4.99 on Gumroad, US$6.99 on Payhip)',
    '(24 scenes · 52 pages · US$3.99 on Gumroad and Payhip)', 1)

# 필사 노트 국문 3,900 -> 2,900 (유페이퍼 수정 승인 대기)
rep('book-choseol.html', '『초설 필사 노트』 3,900원', '『초설 필사 노트』 2,900원', 1)
rep('book-choseol.html', '<strong>유페이퍼에서 3,900원</strong>에 판매 중이고', '<strong>유페이퍼에서 2,900원</strong>으로 가격을 내려 수정 승인을 기다리고 있고', 1)
rep('book-choseol.html', '필사 노트 · 3,900원 (유페이퍼)', '필사 노트 · 2,900원 (유페이퍼)', 1)
rep('llms.txt', '**국문 PDF 3,900원, 지금 구매 가능**', '**국문 PDF 2,900원(2026-12-12 가격 수정, 유페이퍼 승인 대기)**', 1)
rep('llms.txt', '1233889 『초설 필사 노트』 3,900원', '1233889 『초설 필사 노트』 2,900원(수정 승인 대기)', 1)
rep('llms-full.txt', '국문 PDF 3,900원 판매 중', '국문 PDF 2,900원(2026-12-12 가격 수정, 승인 대기)', 1)
rep('books.html', '판매 중 4종 — 『아이폰 수리 엔지니어링』 9,900원 · 초설 필사 노트 3,900원 · 쿠우 중국어 4,900원 · 쿠우 태국어 4,900원.',
    '판매 중 3종 — 『아이폰 수리 엔지니어링』 9,900원 · 쿠우 중국어 4,900원 · 쿠우 태국어 4,900원. 초설 필사 노트는 2,900원으로 수정해 승인 대기 중.')
print('done')
