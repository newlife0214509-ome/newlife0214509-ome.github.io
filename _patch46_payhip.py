# -*- coding: utf-8 -*-
"""46차 보정(2026-12-10): 일본어 4호 Payhip 상점 등록(https://payhip.com/b/G9TtW, US$4.99, Active) 반영.

대상: book-cou-japanese.html · en-cou-japanese.html · books.html · en-books.html (+ 생성기 _new46.py)
근거: 2026-12-10 20:5x 브라우저로 Payhip 상품 페이지 직접 확인 — 제목 "Learn Hangul & Korean Daily Life
Coloring Workbook (Japanese Edition, 100 Pages)", US$4.99, Buy Now 활성, 판매자 gomgomhimusic, PDF 1MB.
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PAYHIP = "https://payhip.com/b/G9TtW"
B = "https://newlife0214509-ome.github.io"

KO = "book-cou-japanese.html"
EN = "en-cou-japanese.html"

edits = {
    KO: [
        # 1) 정보 목록 구매 줄
        ("Gumroad US$4.99 (판매 중)</a> · 부크크 종이책 15,900원 (등록 준비)",
         "Gumroad US$4.99 (판매 중)</a> · <a href=\"%s\" target=\"_blank\" rel=\"noopener\">Payhip US$4.99 (판매 중)</a> · 부크크 종이책 15,900원 (등록 준비)" % PAYHIP),
        # 2) 구매 표에 Payhip 행
        ("<tr><td><a href=\"https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese\" target=\"_blank\" rel=\"noopener\">Gumroad PDF (해외·출력용)</a></td><td>US$4.99</td><td>판매 중 · 결제 즉시 내려받기</td></tr>",
         "<tr><td><a href=\"https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese\" target=\"_blank\" rel=\"noopener\">Gumroad PDF (해외·출력용)</a></td><td>US$4.99</td><td>판매 중 · 결제 즉시 내려받기</td></tr>\n"
         "      <tr><td><a href=\"%s\" target=\"_blank\" rel=\"noopener\">Payhip PDF (해외·출력용)</a></td><td>US$4.99</td><td>판매 중 · 결제 즉시 내려받기</td></tr>" % PAYHIP),
        # 3) FAQ 6번 답
        ("결제 즉시 PDF 내려받기)입니다. 부크크 종이책",
         "결제 즉시 PDF 내려받기)과 Payhip(https://payhip.com/b/G9TtW, 같은 가격·같은 PDF)에서 판매 중입니다. 부크크 종이책"),
        # 4) 본문 버튼에 Payhip 추가
        ("<a class=\"btn ghost\" href=\"/books.html\">책 목록에서 다른 판본 보기</a>",
         "<a class=\"btn ghost\" href=\"%s\" target=\"_blank\" rel=\"noopener\">Payhip · US$4.99</a>\n      <a class=\"btn ghost\" href=\"/books.html\">책 목록에서 다른 판본 보기</a>" % PAYHIP),
        # 5) JSON-LD offers에 Payhip 추가
        ("\"seller\": {\"@type\": \"Organization\", \"name\": \"Gumroad\"}}]}",
         "\"seller\": {\"@type\": \"Organization\", \"name\": \"Gumroad\"}},\n                 {\"@type\": \"Offer\", \"price\": \"4.99\", \"priceCurrency\": \"USD\",\n                  \"availability\": \"https://schema.org/InStock\", \"url\": \"%s\",\n                  \"seller\": {\"@type\": \"Organization\", \"name\": \"Payhip\"}}]}" % PAYHIP),
    ],
    EN: [
        ("Gumroad · US$4.99 (on sale)</a> · Korean paperback 15,900 KRW (Bookk, being prepared)",
         "Gumroad · US$4.99 (on sale)</a> · <a href=\"%s\" target=\"_blank\" rel=\"noopener\">Payhip · US$4.99 (on sale)</a> · Korean paperback 15,900 KRW (Bookk, being prepared)" % PAYHIP),
        ("<tr><td><a href=\"https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese\" target=\"_blank\" rel=\"noopener\">Gumroad PDF</a></td><td>US$4.99</td><td>On sale · instant download</td></tr>",
         "<tr><td><a href=\"https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese\" target=\"_blank\" rel=\"noopener\">Gumroad PDF</a></td><td>US$4.99</td><td>On sale · instant download</td></tr>\n"
         "      <tr><td><a href=\"%s\" target=\"_blank\" rel=\"noopener\">Payhip PDF</a></td><td>US$4.99</td><td>On sale · instant download</td></tr>" % PAYHIP),
        ("an instant PDF download. A Korean paperback",
         "an instant PDF download, and US$4.99 on Payhip (https://payhip.com/b/G9TtW) for the same PDF. A Korean paperback"),
        ("<a class=\"btn ghost\" href=\"/en-books.html\">All books</a>",
         "<a class=\"btn ghost\" href=\"%s\" target=\"_blank\" rel=\"noopener\">Payhip · US$4.99</a>\n      <a class=\"btn ghost\" href=\"/en-books.html\">All books</a>" % PAYHIP),
        ("\"seller\": {\"@type\": \"Organization\", \"name\": \"Gumroad\"}}]}",
         "\"seller\": {\"@type\": \"Organization\", \"name\": \"Gumroad\"}},\n                 {\"@type\": \"Offer\", \"price\": \"4.99\", \"priceCurrency\": \"USD\",\n                  \"availability\": \"https://schema.org/InStock\", \"url\": \"%s\",\n                  \"seller\": {\"@type\": \"Organization\", \"name\": \"Payhip\"}}]}" % PAYHIP),
    ],
    "books.html": [
        ("<td>Gumroad US$4.99(판매 중) · 부크크 종이책 15,900원(등록 준비)</td>",
         "<td>Gumroad·Payhip US$4.99(판매 중) · 부크크 종이책 15,900원(등록 준비)</td>"),
        ("<a href=\"https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese\" target=\"_blank\" rel=\"noopener\">Gumroad</a> · <a href=\"/book-cou-japanese.html\">국문 페이지</a>",
         "<a href=\"https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese\" target=\"_blank\" rel=\"noopener\">Gumroad</a> · <a href=\"%s\" target=\"_blank\" rel=\"noopener\">Payhip</a> · <a href=\"/book-cou-japanese.html\">국문 페이지</a>" % PAYHIP),
    ],
    "en-books.html": [
        ("<td>US$4.99 on Gumroad; Korean paperback 15,900 KRW being prepared</td>",
         "<td>US$4.99 on Gumroad and Payhip; Korean paperback 15,900 KRW being prepared</td>"),
        ("<a href=\"https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese\" target=\"_blank\" rel=\"noopener\">Gumroad</a> · <a href=\"/en-cou-japanese.html\">page</a>",
         "<a href=\"https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese\" target=\"_blank\" rel=\"noopener\">Gumroad</a> · <a href=\"%s\" target=\"_blank\" rel=\"noopener\">Payhip</a> · <a href=\"/en-cou-japanese.html\">page</a>" % PAYHIP),
    ],
}

for fn, pairs in edits.items():
    p = os.path.join(ROOT, fn)
    t = io.open(p, encoding="utf-8").read()
    for old, new in pairs:
        if new in t:
            print("skip", fn, old[:28])
        elif old in t:
            t = t.replace(old, new, 1)
        else:
            print("!! anchor missing", fn, "|", old[:60])
    io.open(p, "w", encoding="utf-8").write(t)
    print("patched", fn)

# 생성기(_new46.py)도 같은 문구를 쓰도록 맞춘다 — 다음 재생성 때 Payhip이 빠지지 않게.
gen = os.path.join(ROOT, "_new46.py")
g = io.open(gen, encoding="utf-8").read()
gpairs = [
    ('GR_VI = "https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-vietnamese"',
     'GR_VI = "https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-vietnamese"\nPAYHIP = "https://payhip.com/b/G9TtW"  # 2026-12-10 OME(@ome5) Payhip 상점 등록분(US$4.99)'),
    ('<a href="{g}" target="_blank" rel="noopener">Gumroad US$4.99 (판매 중)</a> · 부크크 종이책 15,900원 (등록 준비)',
     '<a href="{g}" target="_blank" rel="noopener">Gumroad US$4.99 (판매 중)</a> · <a href="{p}" target="_blank" rel="noopener">Payhip US$4.99 (판매 중)</a> · 부크크 종이책 15,900원 (등록 준비)'),
    ('      <tr><td>부크크 종이책 (A4 100쪽)</td><td>15,900원</td>',
     '      <tr><td><a href="{p}" target="_blank" rel="noopener">Payhip PDF (해외·출력용)</a></td><td>US$4.99</td><td>판매 중 · 결제 즉시 내려받기</td></tr>\n      <tr><td>부크크 종이책 (A4 100쪽)</td><td>15,900원</td>'),
    ('결제 즉시 PDF 내려받기)입니다. 부크크 종이책', '결제 즉시 PDF 내려받기)과 Payhip({p}, 같은 가격·같은 PDF)에서 판매 중입니다. 부크크 종이책'),
    ('<a class="btn ghost" href="/books.html">책 목록에서 다른 판본 보기</a>',
     '<a class="btn ghost" href="{p}" target="_blank" rel="noopener">Payhip · US$4.99</a>\n      <a class="btn ghost" href="/books.html">책 목록에서 다른 판본 보기</a>'),
    ('<a href="{g}" target="_blank" rel="noopener">Gumroad · US$4.99 (on sale)</a> · Korean paperback 15,900 KRW (Bookk, being prepared)',
     '<a href="{g}" target="_blank" rel="noopener">Gumroad · US$4.99 (on sale)</a> · <a href="{p}" target="_blank" rel="noopener">Payhip · US$4.99 (on sale)</a> · Korean paperback 15,900 KRW (Bookk, being prepared)'),
    ('      <tr><td>Bookk paperback (A4, 100 pages)</td><td>15,900 KRW</td>',
     '      <tr><td><a href="{p}" target="_blank" rel="noopener">Payhip PDF</a></td><td>US$4.99</td><td>On sale · instant download</td></tr>\n      <tr><td>Bookk paperback (A4, 100 pages)</td><td>15,900 KRW</td>'),
    ('an instant PDF download. A Korean paperback', 'an instant PDF download, and US$4.99 on Payhip ({p}) for the same PDF. A Korean paperback'),
    ('<a class="btn ghost" href="/en-books.html">All books</a>',
     '<a class="btn ghost" href="{p}" target="_blank" rel="noopener">Payhip · US$4.99</a>\n      <a class="btn ghost" href="/en-books.html">All books</a>'),
]
for old, new in gpairs:
    if old not in g:
        print("!! gen anchor missing |", old[:60])
    else:
        g = g.replace(old, new, 1)
g = g.replace('""".format(g=GR_JA, faq=details_html(K_FAQ))', '""".format(g=GR_JA, p=PAYHIP, faq=details_html(K_FAQ))')
g = g.replace('""".format(g=GR_JA, faq=details_html(E_FAQ))', '""".format(g=GR_JA, p=PAYHIP, faq=details_html(E_FAQ))')
io.open(gen, "w", encoding="utf-8").write(g)
print("patched _new46.py")
