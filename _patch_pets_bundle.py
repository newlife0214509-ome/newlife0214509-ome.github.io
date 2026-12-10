# -*- coding: utf-8 -*-
"""41차(2026-12-10): 유페이퍼 『고양이·강아지』(1234165) 판매 승인 반영 + Payhip 5권 묶음 + KPopAngel.

실측 근거(2026-12-10 직접 확인):
- https://loveinus.upaper.kr/content/1234165 — 공개 페이지 라이브, '컨텐츠 소장 4,900원 구매' 버튼 노출
  (출판일 2026-12-10 · A4 32쪽 · 3.8MB) → 판매 중
- https://payhip.com/b/pLjWc — The COU Panda & Slow Korea Shelf, US$19.99,
  수록 5권: Read Korea in Color($9.99·110쪽) · First Snow & Winter($4.99·31쪽) ·
  Cats & Dogs($4.99·32쪽) · K-Wave Christmas($4.99·31쪽) · Cozy Korea($6.99·52쪽) = 256쪽,
  따로 사면 $31.95. ※ Hanok Mornings(108쪽)는 이 묶음에 없다 — 혼동 금지.
- https://www.kpopangel.com/independent-musicians/gomgomhi — GOMGOMHI 아티스트 프로필 라이브
금액은 책 정가만 쓴다.
"""
import io, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
def path(f): return os.path.join(ROOT, f)

def rep(f, old, new, count=None):
    p = path(f)
    s = io.open(p, encoding="utf-8").read()
    n = s.count(old)
    if n == 0:
        print("MISS  %s :: %s" % (f, old[:70]))
        return 0
    if count is not None and n != count:
        print("COUNT %s expected %d got %d :: %s" % (f, count, n, old[:60]))
    s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8").write(s)
    print("ok    %s (%d)" % (f, n))
    return n

PAYHIP_BUNDLE = "https://payhip.com/b/pLjWc"

# ============================== 1) book-cou-pets.html (국문) ==============================
F = "book-cou-pets.html"

rep(F,
    '"offers":[{"@type":"Offer","price":"4.99","priceCurrency":"USD","availability":"https://schema.org/InStock","url":"https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda","seller":{"@type":"Organization","name":"Gumroad"}}]}',
    '"offers":[{"@type":"Offer","price":"4900","priceCurrency":"KRW","availability":"https://schema.org/InStock","url":"https://loveinus.upaper.kr/content/1234165","seller":{"@type":"Organization","name":"유페이퍼"}},{"@type":"Offer","price":"4.99","priceCurrency":"USD","availability":"https://schema.org/InStock","url":"https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda","seller":{"@type":"Organization","name":"Gumroad"}},{"@type":"Offer","price":"4.99","priceCurrency":"USD","availability":"https://schema.org/InStock","url":"https://payhip.com/b/0ZfSd","seller":{"@type":"Organization","name":"Payhip"}}]}',
    count=1)

# FAQ '국문판도 있나요?' — JSON-LD와 본문이 같은 문장 (2곳)
rep(F,
    '국문 유페이퍼판은 2026년 12월 10일 4,900원으로 등록·판매신청해 승인을 기다리고 있으며(content/1234165), 승인되면 이 페이지와 공식 사이트에 구매 링크를 답니다.',
    '국문 유페이퍼판도 2026년 12월 10일부터 4,900원에 판매 중입니다(https://loveinus.upaper.kr/content/1234165, 결제 즉시 PDF 내려받기). 영문·출력용 PDF는 Gumroad·Payhip에서 각 US$4.99이고, 쿠우와 Slow Korea 다섯 권을 한 번에 받는 Payhip 묶음은 US$19.99입니다.',
    count=2)

rep(F,
    '<li><b>출간</b><span>2026년 12월 10일 · Gumroad · Payhip(영문·출력용) · 유페이퍼 국문판 승인 대기</span></li>',
    '<li><b>출간</b><span>2026년 12월 10일 · 유페이퍼 국문판 4,900원 · Gumroad·Payhip(영문·출력용) US$4.99 · Payhip 5권 묶음 US$19.99</span></li>',
    count=1)

rep(F,
    '<li><b>구매</b><span><a href="https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda" target="_blank" rel="noopener">Gumroad US$4.99</a> · <a href="https://payhip.com/b/0ZfSd" target="_blank" rel="noopener">Payhip US$4.99</a> · <a href="/books.html">책 목록</a></span></li>',
    '<li><b>구매</b><span><a href="https://loveinus.upaper.kr/content/1234165" target="_blank" rel="noopener">유페이퍼 4,900원</a> · <a href="https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda" target="_blank" rel="noopener">Gumroad US$4.99</a> · <a href="https://payhip.com/b/0ZfSd" target="_blank" rel="noopener">Payhip US$4.99</a> · <a href="' + PAYHIP_BUNDLE + '" target="_blank" rel="noopener">5권 묶음 US$19.99</a> · <a href="/books.html">책 목록</a></span></li>',
    count=1)

rep(F,
    '<li><b>현황</b><span>2026년 12월 10일부터 Gumroad·Payhip 판매 중 · 유페이퍼 국문판 승인 대기</span></li>',
    '<li><b>현황</b><span>2026년 12월 10일부터 유페이퍼(4,900원)·Gumroad·Payhip 판매 중</span></li>',
    count=1)

# 본문 CTA에 묶음 버튼 추가
rep(F,
    '      <a class="btn ghost" href="/book-cou-kwave-christmas.html">크리스마스편 보기</a>',
    '      <a class="btn ghost" href="' + PAYHIP_BUNDLE + '" target="_blank" rel="noopener">5권 묶음 US$19.99</a>\n      <a class="btn ghost" href="/book-cou-kwave-christmas.html">크리스마스편 보기</a>',
    count=1)

# 판매처 표 — 유페이퍼 판매 중 + Payhip 묶음 행
rep(F,
    '<td><a href="https://loveinus.upaper.kr/content/1234165" target="_blank" rel="noopener">content/1234165</a> (2026-12-10 판매신청·승인 대기)</td>',
    '<td><a href="https://loveinus.upaper.kr/content/1234165" target="_blank" rel="noopener">content/1234165</a> (2026-12-10 승인·판매 중)</td>',
    count=1)

rep(F,
    '<tr><td>Payhip</td><td>영문·출력용 PDF · A4 32쪽</td><td>US$4.99</td><td><a href="https://payhip.com/b/0ZfSd" target="_blank" rel="noopener">payhip.com/b/0ZfSd</a></td></tr>',
    '<tr><td>Payhip</td><td>영문·출력용 PDF · A4 32쪽</td><td>US$4.99</td><td><a href="https://payhip.com/b/0ZfSd" target="_blank" rel="noopener">payhip.com/b/0ZfSd</a></td></tr>\n      <tr><td>Payhip 5권 묶음</td><td>The COU Panda &amp; Slow Korea Shelf — Read Korea in Color(110쪽)·첫눈·겨울(31쪽)·K-한류 크리스마스(31쪽)·고양이·강아지(32쪽)·Cozy Korea(52쪽) 합 256쪽 · 인쇄용 PDF 5개</td><td>US$19.99 (따로 사면 US$31.95)</td><td><a href="' + PAYHIP_BUNDLE + '" target="_blank" rel="noopener">payhip.com/b/pLjWc</a></td></tr>',
    count=1)

# FAQ '어디서 사고, 얼마인가요?' — JSON-LD와 본문 (2곳)
rep(F,
    'Gumroad US$4.99입니다(https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda). 결제하면 바로 내려받고, 가격은 판매처 정책에 따라 바뀔 수 있습니다(확인일 2026-12-10).',
    '국문판은 유페이퍼 4,900원(https://loveinus.upaper.kr/content/1234165), 영문·출력용 PDF는 Gumroad(https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda)·Payhip(https://payhip.com/b/0ZfSd) 각 US$4.99입니다. 쿠우와 Slow Korea 다섯 권을 한 번에 받는 Payhip 묶음은 US$19.99(따로 사면 US$31.95)입니다. 결제하면 바로 내려받고, 가격은 판매처 정책에 따라 바뀔 수 있습니다(확인일 2026-12-10).',
    count=2)

# ============================== 2) en-cou-pets.html ==============================
F = "en-cou-pets.html"

rep(F,
    '"offers":[{"@type":"Offer","price":"4.99","priceCurrency":"USD","availability":"https://schema.org/InStock","url":"https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda","seller":{"@type":"Organization","name":"Gumroad"}}]}',
    '"offers":[{"@type":"Offer","price":"4900","priceCurrency":"KRW","availability":"https://schema.org/InStock","url":"https://loveinus.upaper.kr/content/1234165","seller":{"@type":"Organization","name":"Upaper"}},{"@type":"Offer","price":"4.99","priceCurrency":"USD","availability":"https://schema.org/InStock","url":"https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda","seller":{"@type":"Organization","name":"Gumroad"}},{"@type":"Offer","price":"4.99","priceCurrency":"USD","availability":"https://schema.org/InStock","url":"https://payhip.com/b/0ZfSd","seller":{"@type":"Organization","name":"Payhip"}}]}',
    count=1)

rep(F,
    'progress chart and a certificate come with it. <strong>US$4.99</strong> on Gumroad, published\n      <strong>10 December 2026</strong>.',
    'progress chart and a certificate come with it. <strong>US$4.99</strong> on Gumroad and Payhip;\n      the Korean edition is <strong>4,900 KRW</strong> on Upaper. Published <strong>10 December 2026</strong>.',
    count=1)

rep(F,
    '<li><b>Published</b><span>10 December 2026 · Gumroad · Korean edition in preparation on Upaper</span></li>',
    '<li><b>Published</b><span>10 December 2026 · Upaper (Korean, 4,900 KRW) · Gumroad and Payhip (US$4.99) · Payhip five-book bundle US$19.99</span></li>',
    count=1)

rep(F,
    '<li><b>Buy</b><span><a href="https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda" target="_blank" rel="noopener">Gumroad US$4.99</a></span></li>',
    '<li><b>Buy</b><span><a href="https://loveinus.upaper.kr/content/1234165" target="_blank" rel="noopener">Upaper 4,900 KRW</a> · <a href="https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda" target="_blank" rel="noopener">Gumroad US$4.99</a> · <a href="https://payhip.com/b/0ZfSd" target="_blank" rel="noopener">Payhip US$4.99</a> · <a href="' + PAYHIP_BUNDLE + '" target="_blank" rel="noopener">bundle US$19.99</a></span></li>',
    count=1)

rep(F,
    '      <a class="btn ghost" href="/en-cou-kwave-christmas.html">See the Christmas workbook</a>',
    '      <a class="btn ghost" href="' + PAYHIP_BUNDLE + '" target="_blank" rel="noopener">All 5 books · US$19.99</a>\n      <a class="btn ghost" href="/en-cou-kwave-christmas.html">See the Christmas workbook</a>',
    count=1)

rep(F,
    '<tr><td>Upaper</td><td>Korean edition · A4 32 pages</td><td>in preparation</td><td><span style="color:var(--muted)">link will be added when it opens</span></td></tr>',
    '<tr><td>Upaper</td><td>Korean edition · A4 32 pages · 3.8 MB</td><td>4,900 KRW</td><td><a href="https://loveinus.upaper.kr/content/1234165" target="_blank" rel="noopener">content/1234165</a></td></tr>\n      <tr><td>Payhip bundle</td><td>The COU Panda &amp; Slow Korea Shelf — five printable PDFs: Read Korea in Color (110 pp.), First Snow &amp; Winter (31), K-Wave Christmas (31), Cats &amp; Dogs (32) and Cozy Korea (52) — 256 pages</td><td>US$19.99 (US$31.95 bought separately)</td><td><a href="' + PAYHIP_BUNDLE + '" target="_blank" rel="noopener">payhip.com/b/pLjWc</a></td></tr>',
    count=1)

rep(F,
    'On Gumroad for US$4.99: https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda. Checkout gives an instant download; prices follow the store and can change (checked 10 December 2026).',
    'The Korean edition is 4,900 KRW on Upaper (https://loveinus.upaper.kr/content/1234165). The English printable PDF is US$4.99 on Gumroad (https://gomgomhimusic.gumroad.com/l/cats-dogs-learn-hangul-color-cou-panda) and on Payhip (https://payhip.com/b/0ZfSd). Five books — this one, First Snow &amp; Winter, K-Wave Christmas, Read Korea in Color and Cozy Korea — also come as one Payhip bundle for US$19.99 (https://payhip.com/b/pLjWc; US$31.95 bought separately). Checkout gives an instant download; prices follow the store and can change (checked 10 December 2026).',
    count=2)

print("done")
