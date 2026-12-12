# -*- coding: utf-8 -*-
"""2026-12-12 가격 인하: 문구 단위 명시 치환(1단계).
각 규칙은 (old, new) 쌍이며 치환 횟수를 보고한다. --write 로 실제 기록.
"""
import sys
import glob
import io

DRY = '--write' not in sys.argv

# 1) 쿠우 낱권(단일 상품 페이지 + 목록) : Gumroad 4.99->3.99, Payhip 4.99 유지
RULES = [
    # 단일 상품 페이지(국문)
    ('Gumroad US$4.99 (판매 중)', 'Gumroad US$3.99 (판매 중)'),
    ('Gumroad US$4.99(https://', 'Gumroad US$3.99(https://'),
    ('Gumroad · US$4.99 바로 받기', 'Gumroad · US$3.99 바로 받기'),
    ('Gumroad US$4.99 판매 중', 'Gumroad US$3.99 판매 중'),
    ('Gumroad US$4.99(판매 중)', 'Gumroad US$3.99(판매 중)'),
    ('Gumroad PDF (해외·출력용)</a></td><td>US$4.99</td>',
     'Gumroad PDF (해외·출력용)</a></td><td>US$3.99</td>'),
    # 단일 상품 페이지(영문)
    ('Gumroad · US$4.99 (on sale)', 'Gumroad · US$3.99 (on sale)'),
    ('Get it on Gumroad · US$4.99', 'Get it on Gumroad · US$3.99'),
    ('US$4.99 on Gumroad;', 'US$3.99 on Gumroad;'),
    ('US$4.99 on Gumroad (https://', 'US$3.99 on Gumroad (https://'),
    ('Gumroad PDF</a></td><td>US$4.99</td>', 'Gumroad PDF</a></td><td>US$3.99</td>'),
    # 두 채널을 함께 적은 문구
    ('Gumroad·Payhip US$4.99', 'Gumroad US$3.99 · Payhip US$4.99'),
    ('US$4.99 on Gumroad and Payhip', 'US$3.99 on Gumroad, US$4.99 on Payhip'),
    ('Gumroad US$4.99 · Payhip US$4.99', 'Gumroad US$3.99 · Payhip US$4.99'),
    ('Gumroad·Payhip에서 US$4.99', 'Gumroad US$3.99 · Payhip US$4.99'),
    ('· Gumroad US$4.99</td>', '· Gumroad US$3.99</td>'),
]

TYPO = []


def run(paths):
    total = 0
    for old, new in RULES:
        n = 0
        for p in paths:
            s = io.open(p, encoding='utf-8').read()
            c = s.count(old)
            if not c:
                continue
            n += c
            if not DRY:
                io.open(p, 'w', encoding='utf-8').write(s.replace(old, new))
            print('%4d  %-28s -> %-28s  %s' % (c, old[:28], new[:28], p))
        total += n
        if n == 0:
            TYPO.append(old)
    print('--- total replacements', total)
    if TYPO:
        print('!! 규칙 미적용:', TYPO)


if __name__ == '__main__':
    files = sorted(set(glob.glob('*.html') + glob.glob('*.txt') + glob.glob('*.xml')))
    run(files)
