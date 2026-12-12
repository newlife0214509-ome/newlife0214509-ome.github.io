# -*- coding: utf-8 -*-
"""2026-12-12 12:10 @ome5 확정 가격표 반영 (전 채널 동일가)."""
import glob
import io
import re

def rep(path, old, new, want=None):
    s = io.open(path, encoding='utf-8').read()
    c = s.count(old)
    if want is not None and c != want:
        print('COUNT', c, want, path, '|', old[:60])
    if c:
        io.open(path, 'w', encoding='utf-8').write(s.replace(old, new))
    return c

# ---------- P1. 쿠우 낱권·계절/동물 낱권: Payhip 4.99 -> 3.99 ----------
cou = sorted(glob.glob('book-cou-*.html') + glob.glob('en-cou-*.html'))
for f in cou:
    if 'cozy' in f:
        continue
    s = io.open(f, encoding='utf-8').read()
    s = s.replace('"price":"4.99"', '"price":"3.99"')
    s = s.replace('US$4.99', 'US$3.99')
    # 두 채널이 같은 값이 됐으므로 문장 정리
    s = s.replace('Gumroad US$3.99 · Payhip US$3.99', 'Gumroad·Payhip US$3.99')
    s = s.replace('US$3.99 on Gumroad, US$4.99 on Payhip', 'US$3.99 on Gumroad and Payhip')
    s = s.replace('US$3.99 on Gumroad and US$3.99 on Payhip', 'US$3.99 on Gumroad and Payhip')
    s = s.replace('Gumroad (US$3.99) and Payhip (US$3.99)', 'Gumroad and Payhip (US$3.99)')
    s = s.replace('Gumroad US$3.99 · Payhip US$3.99', 'Gumroad·Payhip US$3.99')
    io.open(f, 'w', encoding='utf-8').write(s)

# ---------- P2. Cozy Korea: Gumroad 4.99 / Payhip 6.99 -> 3.99 ----------
for f in ['book-cou-cozy-korea.html', 'en-cou-cozy-korea.html']:
    s = io.open(f, encoding='utf-8').read()
    s = s.replace('"price":"6.99"', '"price":"3.99"')
    s = s.replace('US$6.99', 'US$3.99')
    s = s.replace('US$4.99', 'US$3.99')
    s = s.replace('Gumroad US$3.99 · Payhip US$3.99', 'Gumroad·Payhip US$3.99')
    s = s.replace('US$3.99 on Gumroad, US$3.99 on Payhip', 'US$3.99 on Gumroad and Payhip')
    s = s.replace('두 곳에서 Gumroad US$3.99 · Payhip US$3.99에 판매 중이며', 'Gumroad·Payhip 두 곳에서 US$3.99에 판매 중이며')
    io.open(f, 'w', encoding='utf-8').write(s)

# ---------- P3. 도서 목록 2페이지 ----------
B = 'books.html'
E = 'en-books.html'
rep(B, 'Payhip US$9.99 · Gumroad US$6.99', 'Payhip·Gumroad US$6.99', 1)
rep(B, '<td>Payhip US$6.99 · Gumroad US$4.99</td>', '<td>Payhip·Gumroad US$3.99</td>', 1)
rep(B, 'Gumroad US$4.99 · Payhip US$6.99(판매 중)', 'Gumroad·Payhip US$3.99(판매 중)', 1)
rep(B, 'Read Korea in Color US$9.99 · Cozy Korea US$6.99 · Used iPhone Field Kit US$13 · 중고폰 실전 키트 US$9.99 · 쿠우 3종 각 US$4.99.',
    'Read Korea in Color US$6.99 · Cozy Korea US$3.99 · Hanok Mornings US$4.99 · Used iPhone Field Kit US$13 · 중고폰 실전 키트 US$9.99 · 쿠우 낱권 각 US$3.99.')
rep(B, 'US$19.99(따로 사면 US$31.95)', 'US$14.99(따로 사면 US$22.95)', 1)
rep(B, '<td>Payhip US$19.99 (따로 사면 US$31.95)</td>', '<td>Payhip US$14.99 (따로 사면 US$22.95)</td>', 1)
rep(B, '5개국어 메가 번들 US$14.99', '5개국어 메가 번들 US$14.99', 1)
rep(B, 'US$2.99~US$19.99에 팝니다', 'US$2.99~US$14.99에 팝니다', 2)
rep(B, '국문 PDF 3,900원(유페이퍼) · 영문 US$2.99(Gumroad)',
    '국문 PDF 2,900원(유페이퍼, 수정 승인 대기) · 영문 US$2.99(Gumroad)', 1)

rep(E, 'US$6.99 on Gumroad, US$9.99 on Payhip.', 'US$6.99 on Gumroad and Payhip.', 2)
rep(E, '<td>US$6.99 on Payhip · US$4.99 on Gumroad</td>', '<td>US$6.99 on Payhip and Gumroad</td>', 1)
rep(E, 'US$4.99 on Gumroad, US$6.99 on Payhip; Amazon KDP', 'US$3.99 on Gumroad and Payhip; Amazon KDP', 1)
rep(E, 'Each is US$3.99 on Gumroad and US$4.99 on Payhip.', 'Each is US$3.99 on Gumroad and Payhip.', 2)
rep(E, 'from US$2.99 to US$19.99 — the two multi-book bundles are US$19.99 and US$14.99',
    'from US$2.99 to US$14.99 — the two multi-book bundles are US$14.99 each', 2)
rep(E, 'for US$19.99 (US$31.95 separately)', 'for US$14.99 (US$22.95 separately)', 1)
rep(E, 'US$19.99 on Payhip (US$31.95 bought separately)', 'US$14.99 on Payhip (US$22.95 bought separately)', 1)
rep(E, 'three COU workbooks at US$4.99 each', 'the COU workbooks at US$3.99 each', 1)

# ---------- P4. 제품 페이지 JSON-LD offers ----------
rep('en-field-kit.html', '"price":"14.99"', '"price":"13.00"', 1)
rep('en-field-kit.html', '"price":"11.99"', '"price":"9.99"', 1)
rep('ko-field-kit.html', '"price":"14.99"', '"price":"13.00"', 1)
rep('ko-field-kit.html', '"price":"11.99"', '"price":"9.99"', 2)
rep('hanok-mornings.html', '"price":"6.99"', '"price":"4.99"', 1)
rep('en-hanok-mornings.html', '"price":"6.99"', '"price":"4.99"', 1)

# 다국어·동물 페이지의 Payhip 잔여 표기 정리
for f in cou:
    if 'cozy' in f:
        continue
    s = io.open(f, encoding='utf-8').read()
    s = s.replace('Payhip US$4.99', 'Payhip US$3.99')
    s = s.replace('Payhip · US$4.99', 'Payhip · US$3.99')
    s = s.replace('<td>US$4.99</td>', '<td>US$3.99</td>')
    io.open(f, 'w', encoding='utf-8').write(s)
print('done')
