# -*- coding: utf-8 -*-
"""45차(2026-12-10): 『쿠우와 함께하는 중국어 첫 한글 + 한국생활 색칠』 국·영문 랜딩 + 도서 목록·llms·sitemap·feed 반영.

사실 근거(2026-12-10 직접 확인):
- Gumroad US$4.99 라이브: https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-mongolian (상품 ID bejxls, PDF 1.47MB 100쪽)
- 부크크 종이책 도서번호 **726940** (2026.12.10 접수, 심사요청, 15,900원, A4 100쪽)
- 유페이퍼는 오늘 무료 등록 한도를 넘겨 이번에 올리지 않았다(별도 승인 전 결제·등록 금지).
- 검수·대조 기록: work/cou-mongolian-hangul/mongolian-crosscheck-report.md · out/등록문구.md
가격은 책 정가만 쓴다(수리비 아님).
"""
import io, json, os, re

BASE = "https://newlife0214509-ome.github.io"
ROOT = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-10"

GR_MN = "https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-mongolian"
GR_VI = "https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-vietnamese"
BOOKK_NO = "726940"

SRC = io.open(os.path.join(ROOT, "book-cou-pets.html"), encoding="utf-8").read()
HEADER = SRC[SRC.index('<a class="skip"'):SRC.index("</header>") + len("</header>")]
ORG_BIZ_SITE = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>',
                                    SRC, re.S).group(1))["@graph"][:3]

FOOTER = """<footer class="site">
  <div class="wrap fgrid">
    <div>
      <strong style="font-size:17px">픽스유 천안 아이폰수리점</strong>
      <p style="margin:8px 0 0">아이폰·아이패드·맥북 수리 전문점<br>
      충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호<br>
      전화 <a href="tel:+821082228289">010-8222-8289</a></p>
      <p style="margin:12px 0 0;font-size:13.5px;color:#93a1bb">사업자등록번호 709-66-00651 · 대표 오명은</p>
    </div>
    <div>
      <strong>영업시간</strong>
      <ul style="margin-top:8px">
        <li>연중무휴 (공휴일 포함)</li>
        <li>평일 10:30 ~ 20:00</li>
        <li>주말·공휴일 13:00 ~ 18:00</li>
        <li>주말·공휴일은 예약 손님 우선 수리</li>
      </ul>
    </div>
    <div>
      <strong>바로가기</strong>
      <ul style="margin-top:8px">
        <li><a href="/books.html">책 목록 (도서 전체)</a></li>
        <li><a href="/book-cou-chinese.html">쿠우 중국어 첫 한글 + 한국생활 색칠</a></li>
        <li><a href="/en-cou-chinese.html">English: Simplified Chinese edition</a></li>
        <li><a href="/book-cou-mongolian.html">쿠우 몽골어 첫 한글 + 한국생활 색칠</a></li>
        <li><a href="/en-cou-mongolian.html">English: Mongolian edition</a></li>
        <li><a href="/book-cou-vietnamese.html">쿠우 베트남어 첫 한글 + 한국생활 색칠</a></li>
        <li><a href="/book-cou-pets.html">쿠우 고양이·강아지 한글+색칠 (국문)</a></li>
        <li><a href="/book-cou-kwave-christmas.html">쿠우 K-한류 크리스마스 한글+색칠 (국문)</a></li>
        <li><a href="/hanok-mornings.html">컬러링북 Hanok Mornings (국문)</a></li>
        <li><a href="/book-choseol.html">시집 『초설』(Choseol)</a></li>
        <li><a href="/book-iphone-repair.html">책 『아이폰 수리 엔지니어링』</a></li>
        <li><a href="/author-oh-myeongeun.html">대표 소개(오명은)</a></li>
        <li><a href="https://gomgomhimusic.gumroad.com" target="_blank" rel="noopener">Gumroad 스토어</a></li>
        <li><a href="/visit.html">오시는 길·주차</a></li>
        <li><a href="/channels.html">공식 채널 모아보기</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap copy">
    수리 비용은 기종·증상·부품 수급에 따라 달라 매장에서 확인 후 안내드립니다. 본 사이트에는 금액을 표시하지 않습니다. 책 가격은 각 판매처의 표시를 따릅니다.<br>
    이 홈페이지는 회원가입이나 개인정보 입력 없이 이용할 수 있습니다. 예약은 네이버 예약, 문의는 전화로 받습니다.<br>
    © 2026 픽스유 천안 아이폰수리점. All rights reserved.
  </div>
</footer>
</body>
</html>
"""


def head(title, desc, path, lang, hreflang, og_locale, og_image, og_w, og_h, og_alt, graph):
    alt = "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (k, v) for k, v in hreflang.items())
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph},
                    ensure_ascii=False, separators=(",", ":"))
    return """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="naver-site-verification" content="e2c8c50f26d2cc87e76d83005b07d8d50dc9e3f7" />
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{alt}
<link rel="alternate" type="application/rss+xml" title="픽스유 천안 아이폰수리점 RSS" href="{base}/feed.xml">
<link rel="me" href="https://www.threads.com/@5loveinus">
<link rel="me" href="https://www.threads.net/@5loveinus">
<link rel="author" href="/author-oh-myeongeun.html">
<meta name="robots" content="index,follow">
<meta property="og:type" content="book">
<meta property="og:locale" content="{og_locale}">
<meta property="og:site_name" content="픽스유 천안 아이폰수리점">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{base}/assets/{og_image}">
<meta property="og:image:alt" content="{og_alt}">
<meta property="og:image:width" content="{og_w}">
<meta property="og:image:height" content="{og_h}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{base}/assets/{og_image}">
<meta name="geo.region" content="KR-44">
<meta name="geo.placename" content="아산시 배방읍">
<meta name="geo.position" content="36.797896;127.105141">
<link rel="icon" href="/images/fixu-logo.jpg">
<link rel="apple-touch-icon" href="/images/fixu-logo.jpg">
<link rel="stylesheet" href="/assets/style.css?v=20261204a">
<script type="application/ld+json">
{ld}
</script>
</head>
""".format(lang=lang, title=title, desc=desc, url=BASE + "/" + path, alt=alt, base=BASE,
           og_locale=og_locale, og_image=og_image, og_w=og_w, og_h=og_h, og_alt=og_alt, ld=ld)


def webpage(path, title, lang, main_id, crumb_id):
    return {"@type": "WebPage", "@id": BASE + "/" + path + "#webpage", "url": BASE + "/" + path,
            "name": title, "inLanguage": lang, "isPartOf": {"@id": BASE + "/#website"},
            "author": {"@id": BASE + "/#person"}, "mainEntity": {"@id": main_id},
            "breadcrumb": {"@id": crumb_id}}


def crumbs(path, items, cid):
    return {"@type": "BreadcrumbList", "@id": cid,
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(items)]}


def faq(cid, lang, qa):
    return {"@type": "FAQPage", "@id": cid, "inLanguage": lang,
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}


def details_html(qa):
    out = ['  <div class="faq">']
    for i, (q, a) in enumerate(qa):
        out.append('    <details%s><summary>%s</summary><p>%s</p></details>'
                   % (" open" if i == 0 else "", q, a))
    out.append("  </div>")
    return "\n".join(out)


def write(path, text):
    io.open(os.path.join(ROOT, path), "w", encoding="utf-8").write(text)
    print("wrote", path, len(text.encode()), "bytes")


