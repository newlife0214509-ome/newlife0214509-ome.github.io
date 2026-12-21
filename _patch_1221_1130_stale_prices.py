# -*- coding: utf-8 -*-
"""2026-12-21 11:30 회차 — KDP 인하(12-21) 뒤 남은 구버전 가격(2.99·3.99·¥680) 전수 정정 + @officialfixu 반영(멱등).

배경: 11:00 회차가 주요 랜딩(books·en-books·book-choseol·en-choseol)의 KINDLE 가격을 $0.99로
바꿨지만, 서브페이지·책 선반 카드·저자 페이지·ai.txt·llms·feed 에 $2.99/$3.99 가 남아 있었음.
- CHOSEOL Kindle $2.99 → $0.99 (hanok-mornings · en-hanok-mornings · en-iphone-repair shelf card ·
  cou-hangul-fr-es-pt · ai.txt · author-oh-myeongeun · en-founder · channels · llms.txt · llms-full.txt · feed.xml)
- MacBook & iPad Used Buyer Field Kit Kindle $3.99 → $0.99 (book-iphone-repair · en-iphone-repair crosssell)
- en-choseol: "KDP update in review" → 10:22 KST KDP 확인·11:05 실측 $0.99 ; 가격 표기 기준일 12-21로
- author-oh-myeongeun: 유페이퍼 "승인 대기" → 2026-12-18 14:50 승인·판매 중
- llms-full FAQ: 유페이퍼 "심사 중" → 2026-12-18 14:50 승인·판매 중
- channels.html: 공식 채널 표 + 12-21 절에 픽스유 전용 YouTube @officialfixu + 쿠팡 쇼핑쇼츠 5편 추가
"""
import io
import os

ROOT = os.path.dirname(os.path.abspath(__file__))


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub(s, edits, label):
    for old, new in edits:
        if new in s and old not in s:
            continue
        n = s.count(old)
        assert n == 1, "%s: anchor count %d: %r" % (label, n, old[:120])
        s = s.replace(old, new, 1)
    return s


# ---------------------------------------------------------------- hanok-mornings.html
s = read("hanok-mornings.html")
s = sub(s, [
    ("<p>132편을 6부로, 한 줄씩 영역. Kindle US$2.99, 종이책 US$8.99.</p>",
     "<p>132편을 6부로, 한 줄씩 영역. Kindle US$0.99, 종이책 US$8.99.</p>"),
], "hanok-mornings.html")
write("hanok-mornings.html", s)

# ---------------------------------------------------------------- en-hanok-mornings.html
s = read("en-hanok-mornings.html")
s = sub(s, [
    ('<p style="margin:0 0 12px;font-weight:800;font-size:14.5px;line-height:1.45">Kindle US$2.99 · Paperback US$8.99</p>',
     '<p style="margin:0 0 12px;font-weight:800;font-size:14.5px;line-height:1.45">Kindle US$0.99 · Paperback US$8.99</p>'),
], "en-hanok-mornings.html")
write("en-hanok-mornings.html", s)

# ---------------------------------------------------------------- en-iphone-repair.html
s = read("en-iphone-repair.html")
s = sub(s, [
    ('<p style="margin:0 0 12px;font-weight:800;font-size:14.5px;line-height:1.45">Kindle US$2.99 · Paperback US$8.99</p>',
     '<p style="margin:0 0 12px;font-weight:800;font-size:14.5px;line-height:1.45">Kindle US$0.99 · Paperback US$8.99</p>'),
    ("It is also live on Kindle (US$3.99 · ASIN <a href=\"https://www.amazon.com/dp/B0HTQT9R3Y\" target=\"_blank\" rel=\"noopener\">B0HTQT9R3Y</a> · 20 December 2026).",
     "It is also live on Kindle (US$0.99, cut from US$3.99 on 21 December 2026 · ASIN <a href=\"https://www.amazon.com/dp/B0HTQT9R3Y\" target=\"_blank\" rel=\"noopener\">B0HTQT9R3Y</a> · 20 December 2026)."),
], "en-iphone-repair.html")
write("en-iphone-repair.html", s)

# ---------------------------------------------------------------- book-iphone-repair.html
s = read("book-iphone-repair.html")
s = sub(s, [
    ("』</b></a>(US$3.99 · 2026-12-20 라이브)",
     "』</b></a>(US$0.99 · 2026-12-21 $3.99→$0.99 인하 · 2026-12-20 라이브)"),
], "book-iphone-repair.html")
write("book-iphone-repair.html", s)

# ---------------------------------------------------------------- cou-hangul-fr-es-pt.html
s = read("cou-hangul-fr-es-pt.html")
s = sub(s, [
    ("Kindle edition US$2.99 in every Amazon store; paperback US$8.99.",
     "Kindle edition US$0.99 (cut from US$2.99 on 21 December 2026) in every Amazon store; paperback US$8.99."),
    ("Amazon.com (Kindle, US$2.99)",
     "Amazon.com (Kindle, US$0.99)"),
], "cou-hangul-fr-es-pt.html")
write("cou-hangul-fr-es-pt.html", s)

# ---------------------------------------------------------------- ai.txt
s = read("ai.txt")
s = sub(s, [
    ("(ISBN 979-8-14872-663-0 · Kindle ASIN B0HTKHCX8T US$2.99 · Paperback ASIN B0HV2M4N6R US$8.99)",
     "(ISBN 979-8-14872-663-0 · Kindle ASIN B0HTKHCX8T US$0.99 · Paperback ASIN B0HV2M4N6R US$8.99)"),
], "ai.txt")
write("ai.txt", s)

# ---------------------------------------------------------------- author-oh-myeongeun.html
s = read("author-oh-myeongeun.html")
s = sub(s, [
    ("(Kindle $2.99 ASIN B0HTKHCX8T · Paperback $8.99 ASIN B0HV2M4N6R).",
     "(Kindle $0.99 ASIN B0HTKHCX8T · Paperback $8.99 ASIN B0HV2M4N6R)."),
    ("전자책(유페이퍼)은 2026년 12월 15일 132편 시 제목 양식을 통일해 재판매신청(승인 대기)했으며",
     "전자책(유페이퍼)은 2026년 12월 15일 132편 시 제목 양식을 통일해 재판매신청해 2026년 12월 18일 14:50 승인·판매 중이며"),
], "author-oh-myeongeun.html")
write("author-oh-myeongeun.html", s)

# ---------------------------------------------------------------- en-founder.html
s = read("en-founder.html")
s = sub(s, [
    ("a Kindle eBook (US$2.99, enrolled in KDP Select) and a paperback (US$8.99, ISBN",
     "a Kindle eBook (US$0.99, cut from US$2.99 on 21 December 2026; enrolled in KDP Select) and a paperback (US$8.99, ISBN"),
], "en-founder.html")
write("en-founder.html", s)

# ---------------------------------------------------------------- en-choseol.html
s = read("en-choseol.html")
s = sub(s, [
    ("On 21 December 2026 the Kindle edition was cut again to $0.99 (KDP update in review; Amazon can take up to 72 hours to show the new price).",
     "On 21 December 2026 the Kindle edition was cut again to $0.99 (KDP confirmed the change live at 10:22 KST; amazon.com showed $0.99 at 11:05 KST; Amazon can take up to 72 hours to show the new price in the other stores)."),
    ("<li><strong>The price of one coffee.</strong> $0.99 on amazon.com, £2.30 on amazon.co.uk, €2.75 in Germany, and ¥479 for the Kindle edition in Japan. Kindle Unlimited members read the whole collection at no extra cost.</li>",
     "<li><strong>The price of one coffee.</strong> $0.99 on amazon.com — cut from $2.99 on 21 December 2026. Amazon sets every other store's price from the US list price, so the same cut reaches the UK, Germany and Japan within about 72 hours (the store page is the source of truth). Kindle Unlimited members read the whole collection at no extra cost.</li>"),
    ("Prices and editions as of 8 December 2026, in the currency each store shows;",
     "Prices and editions as of 21 December 2026, in the currency each store shows;"),
], "en-choseol.html")
write("en-choseol.html", s)

# ---------------------------------------------------------------- channels.html
s = read("channels.html")
s = sub(s, [
    ("<tr><td><a href=\"https://www.youtube.com/@gomgomhi_music\" target=\"_blank\" rel=\"noopener\">YouTube @gomgomhi_music</a></td><td>자작시를 노래로 만드는 대표 음악 채널</td></tr>",
     "<tr><td><a href=\"https://www.youtube.com/@gomgomhi_music\" target=\"_blank\" rel=\"noopener\">YouTube @gomgomhi_music</a></td><td>자작시를 노래로 만드는 대표 음악 채널</td></tr>\n"
     "<tr><td><a href=\"https://www.youtube.com/@officialfixu\" target=\"_blank\" rel=\"noopener\">YouTube @officialfixu</a></td><td>픽스유 천안 아산 아이폰수리 전용 채널(2026-12-21 개설) — 쿠팡 쇼핑쇼츠 5편 공개 업로드(대가성 문구 첫 줄 · 쿠팡 파트너스 링크 · 픽스유 택배수리 안내)</td></tr>"),
    ("Kindle $2.99·Paperback $8.99",
     "Kindle $0.99·Paperback $8.99"),
    ("</tr>\n</table>\n<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>",
     "</tr>\n"
     "<tr><td><a href=\"https://www.youtube.com/@officialfixu\" target=\"_blank\" rel=\"noopener\">YouTube · 픽스유 천안 아산 아이폰수리 (@officialfixu)</a></td><td>2026-12-21 개설 · 채널 ID <span class=\"mono\">UC4cktkntX-smEiBRjiMH1UQ</span> · 쿠팡 쇼핑쇼츠 5편 공개 업로드(10:03 KST 확인 · 대가성 문구 첫 줄 + 쿠팡 파트너스 링크 · 댓글 1개씩 게시, 고정은 일회성 인증 필요) · <a href=\"https://youtube.com/shorts/2-WrrUSCtb0\" target=\"_blank\" rel=\"noopener\">01 배터리 수명 깎는 충전 습관 3가지</a> · <a href=\"https://youtube.com/shorts/o5nvQvm7aMQ\" target=\"_blank\" rel=\"noopener\">02 중고 아이폰 30초 점검 3가지</a> · <a href=\"https://youtube.com/shorts/BWO6QqL6GGw\" target=\"_blank\" rel=\"noopener\">03 겨울철 갑자기 꺼짐·배터리 광탈</a> · <a href=\"https://youtube.com/shorts/H84KgoyVIjU\" target=\"_blank\" rel=\"noopener\">04 충전 단자 고장의 진짜 이유</a> · <a href=\"https://youtube.com/shorts/tEKrZlTQJEQ\" target=\"_blank\" rel=\"noopener\">05 물에 빠졌을 때 하면 안 되는 행동</a></td></tr>\n"
     "</table>\n<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>"),
], "channels.html")
write("channels.html", s)

# ---------------------------------------------------------------- llms.txt
s = read("llms.txt")
s = sub(s, [
    ("Published on Amazon 2026-12-07: Kindle $2.99 (ASIN B0HTKHCX8T, KDP Select — readable free by Kindle Unlimited members)",
     "Kindle $0.99 (cut from $2.99 on 21 December 2026; ASIN B0HTKHCX8T, KDP Select — readable free by Kindle Unlimited members)"),
    ("아마존 출간(2026-12-07): Kindle US$2.99(ASIN B0HTKHCX8T)",
     "아마존 출간(2026-12-07): Kindle US$0.99(ASIN B0HTKHCX8T · 2026-12-21 $2.99→$0.99)"),
], "llms.txt")
write("llms.txt", s)

# ---------------------------------------------------------------- llms-full.txt
s = read("llms-full.txt")
s = sub(s, [
    ("Kindle $2.99(ASIN B0HTKHCX8T, amazon.com/dp/B0HTKHCX8T), Paperback $8.99(ISBN 979-8-14872-663-0, ASIN B0HV2M4N6R, amazon.com/dp/B0HV2M4N6R)입니다. 국내 종이책은 부크크(A5·160쪽·15,000원), 전자책은 유페이퍼(4,900원)로 2026년 12월 7일 현재 출간 심사를 받고 있고, 승인이 끝나면 상품 페이지 링크를 이 페이지에 답니다. 국내 종이책 ISBN은 부크크에서 승인 뒤 발급받아 판권지와 이 페이지에 함께 넣습니다.",
     "Kindle $0.99(ASIN B0HTKHCX8T, amazon.com/dp/B0HTKHCX8T · 2026-12-21 $2.99→$0.99), Paperback $8.99(ISBN 979-8-14872-663-0, ASIN B0HV2M4N6R, amazon.com/dp/B0HV2M4N6R)입니다. 국내 종이책은 부크크(A5·160쪽·15,000원, ISBN 979-11-12-39743-0, 2026-12-11 판매 중), 전자책은 유페이퍼(4,900원)로 2026-12-18 14:50 승인되어 판매 중이고, 보급판 『초설 : 에센셜』(40편·2,900원·1237183)도 2026-12-21부터 판매 중입니다."),
], "llms-full.txt")
write("llms-full.txt", s)

# ---------------------------------------------------------------- feed.xml
s = read("feed.xml")
s = sub(s, [
    ("Published on Amazon: Kindle US$2.99 (ASIN B0HTKHCX8T) and paperback US$8.99 (ISBN 979-8-14872-663-0, ASIN B0HV2M4N6R).",
     "Published on Amazon: Kindle US$0.99 (cut from US$2.99 on 21 December 2026; ASIN B0HTKHCX8T) and paperback US$8.99 (ISBN 979-8-14872-663-0, ASIN B0HV2M4N6R)."),
], "feed.xml")
write("feed.xml", s)

print("site patch done")
