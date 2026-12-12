# -*- coding: utf-8 -*-
"""2026-12-12 가격 인하 4단계: OST·필사 노트·키트 CTA."""
import sys
import io

DRY = '--write' not in sys.argv

RULES = [
    # hanok-mornings.html — OST 표기
    ('hanok-mornings.html', '31분 59초. US$9.99.', '31분 59초. US$6.99.', 1),
    # en-hanok-mornings.html — OST + 쿠우 한글 쓰기 카드
    ('en-hanok-mornings.html', 'Digital album · US$9.99', 'Digital album · US$6.99', 1),
    ('en-hanok-mornings.html', 'Buy the album · US$9.99', 'Buy the album · US$6.99', 1),
    ('en-hanok-mornings.html', 'Printable PDF · US$4.99', 'Printable PDF · US$3.99', 1),
    ('en-hanok-mornings.html', 'Get the workbook · US$4.99', 'Get the workbook · US$3.99', 1),
    # book-choseol.html
    ('book-choseol.html', 'Gumroad에서 US$3.99입니다', 'Gumroad에서 US$2.99입니다', 1),
    ('book-choseol.html', 'Transcription Notebook · US$3.99', 'Transcription Notebook · US$2.99', 1),
    ('book-choseol.html', 'Gumroad에서 US$9.99에 팔고 있습니다', 'Gumroad에서 US$6.99에 팔고 있습니다', 1),
    ('book-choseol.html', 'OST 1집 구매 · $9.99', 'OST 1집 구매 · $6.99', 2),
    ('book-choseol.html', '디지털 앨범 US$9.99 · Gumroad', '디지털 앨범 US$6.99 · Gumroad', 1),
    # en-choseol.html
    ('en-choseol.html', 'printable PDF on Gumroad for US$3.99', 'printable PDF on Gumroad for US$2.99', 1),
    ('en-choseol.html', 'Transcription Notebook · US$3.99', 'Transcription Notebook · US$2.99', 1),
    ('en-choseol.html', 'sold on Gumroad for US$9.99 since', 'sold on Gumroad for US$6.99 since', 1),
    ('en-choseol.html', 'Buy the OST album · US$9.99', 'Buy the OST album · US$6.99', 1),
    ('en-choseol.html', 'Digital album · US$9.99', 'Digital album · US$6.99', 1),
    # 키트 CTA (여러 페이지 공통)
    ('index.html', '키트 소개 보기 · US$11.99 →', '키트 소개 보기 · US$9.99 →', 1),
    ('official-vs-private.html', '키트 소개 보기 · US$11.99 →', '키트 소개 보기 · US$9.99 →', 1),
    ('iphone-repair-cost.html', '키트 소개 보기 · US$11.99 →', '키트 소개 보기 · US$9.99 →', 1),
    ('used-iphone-check.html', '키트 소개 보기 · US$11.99 →', '키트 소개 보기 · US$9.99 →', 1),
    ('used-iphone-check.html', 'Payhip US$11.99', 'Payhip US$9.99', 1),
    ('used-iphone-check.html', 'Payhip US$14.99', 'Payhip US$13', 1),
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
