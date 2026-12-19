# -*- coding: utf-8 -*-
"""2026-12-19 16:30 회차 판매 돌파 — 쿠우 스티커팩 전용 공식 랜딩 페이지 `cou-stickers.html` 생성.

- 12팩 표: Payhip·Gumroad 링크에 UTM 부착 (utm_source=official_site, utm_medium=referral,
  utm_campaign=cou_stickers_page_1219, utm_content=cou-stickers)
- JSON-LD: ipad-cheonan.html의 Organization/LocalBusiness/WebSite 노드를 그대로 쓰고
  WebPage(#person author) + ItemList(12팩) + BreadcrumbList를 더한다.
- 멱등: 매번 같은 파일을 다시 만든다.
"""
import io, json, os, re

D = os.path.dirname(os.path.abspath(__file__))
BASE = "https://newlife0214509-ome.github.io"
PERSON_ID = BASE + "/#person"
PAGE = BASE + "/cou-stickers.html"
CAMPAIGN = "cou_stickers_page_1219"
UTM = "utm_source=official_site&utm_medium=referral&utm_campaign=%s&utm_content=cou-stickers" % CAMPAIGN

src = io.open(os.path.join(D, "ipad-cheonan.html"), encoding="utf-8").read()
m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', src, re.S)
graph = json.loads(m.group(1))["@graph"]
org, lb, site = graph[0], graph[1], graph[2]
assert org["@type"] == "Organization" and lb["@type"] == "LocalBusiness" and site["@type"] == "WebSite"

# (name, inside, payhip code, gumroad slug or None, launch code)
PACKS = [
    ("Cou Panda Digital Sticker Pack — 38 stickers",
     "23 full-color stickers (New Year · cafe · work · seasonal friends) + 15 color-your-own line-art stickers · 1024 px PNG + 512 px white-border die-cut (38 each)",
     "snRYM", "cou-panda-digital-sticker-pack", "STICKER99"),
    ("Cou Panda Christmas Digital Sticker Pack — 16 Kawaii Korean Panda PNGs",
     "Santa hat, tree decorating, snowman, reindeer headband, hot chocolate, Christmas cake, sledding, candle wish",
     "JUiy1", "cou-panda-christmas-sticker-pack", "XMAS99"),
    ("Cou Panda Japanese New Year (Oshogatsu) Digital Sticker Pack — 16 Kawaii PNGs",
     "Haregi kimono, kagami mochi, kotatsu and mikan, omikuji, otoshidama, first sunrise over Mt. Fuji, maneki-neko, daruma",
     "HMI8Q", "cou-panda-oshogatsu-sticker-pack", "NEWYEAR99"),
    ("Cou Panda Kawaii Office &amp; Toilet Reaction Sticker Pack — 16 PNGs",
     "10 office scenes (Monday morning, meeting sweat, payday, overtime collapse, vacation) + 6 toilet scenes",
     "4Mu39", "cou-panda-office-reaction-sticker-pack", "OFFICE99"),
    ("Cou Panda Kawaii Convenience Store &amp; Daily Sticker Pack — 16 PNGs",
     "Rice ball, cup noodles, soft-serve, snack basket, clear umbrella, tangerines, parcel, laundry, kitten cuddle",
     "f6TJe", "cou-panda-convenience-daily-sticker-pack", "DAILY99"),
    ("Cou Panda Kawaii Lunar New Year &amp; Seollal Sticker Pack — 16 PNGs",
     "Sebae bow, lucky pouch, rice cake soup, red envelope, lantern, yutnori, dumplings, yuja tea",
     "ZCl8B", "cou-panda-lunar-new-year-sticker-pack", "LUNAR99"),
    ("Cou Panda Korean Autumn Moon (Chuseok) Digital Sticker Pack — 16 Kawaii PNGs",
     "Full moon wish, songpyeon, hanbok big bow, ganggangsullae, jeon frying, cheongsachorong lantern, cosmos walk",
     "1EF3m", "cou-panda-chuseok-sticker-pack", "MOON99"),
    ("Cou Panda Kawaii Spring &amp; Sakura Picnic Sticker Pack — 16 PNGs",
     "Sakura bento, strawberry parfait, picnic mat, matcha latte, three-color dango, cherry tree nap, night sakura lanterns",
     "3a7Uf", "cou-panda-spring-sakura-picnic-sticker-pack", "SPRING99"),
    ("Cou Panda Kawaii Summer &amp; Beach Vacation Sticker Pack — 16 PNGs",
     "Watermelon bite, kakigori, round uchiwa fan, wind chime, ramune, yukata and fireworks, swim ring, sandcastle, hammock nap",
     "A6spm", "cou-panda-summer-beach-fireworks-sticker-pack", "SUMMER99"),
    ("Cou Panda Kawaii Autumn Maple &amp; Reading Sticker Pack — 16 PNGs",
     "Maple leaves, roasted sweet potato, pumpkin spice latte, plaid scarf, acorn basket, mont blanc cake, moon gazing",
     "QIR8P", "cou-panda-autumn-maple-reading-sticker-pack", "AUTUMN99"),
    ("Cou Panda Kawaii Winter Snow &amp; Onsen Sticker Pack — 16 PNGs",
     "Snowman, yuzu onsen, kotatsu with mandarin, taiyaki, steamed bun, knit socks, snow angel, aurora wish",
     "AptBj", None, "WINTER99"),
    ("Cou Panda Kawaii Military &amp; Salute Sticker Pack — 16 PNGs",
     "Beret salute, helmet wave, mess tin ramen, choco pie, PX snack basket, night watch, discharge bouquet",
     "9JMaV", None, "MILITARY99"),
]

TITLE = "COU Panda Digital Sticker Packs — 12 packs for GoodNotes, iPad and chat | Gomgomhi"
DESC = ("12 COU Panda digital sticker packs by Myeongeun Oh (Gomgomhi): a 38-sticker pack and eleven 16-sticker "
        "seasonal editions — US$2.99 on Payhip and Gumroad, US$0.99 with the launch code at checkout. "
        "Transparent PNG + white-border die-cut sets for GoodNotes, iPad and dark-mode chat.")
OGIMG = BASE + "/assets/cou-sticker-pack-preview.png"

rows = []
for name, inside, ph, gm, code in PACKS:
    pay = "https://payhip.com/b/%s?%s" % (ph, UTM)
    if gm:
        g = ('<a href="https://gomgomhimusic.gumroad.com/l/%s?%s" target="_blank" rel="noopener">Gumroad</a>' % (gm, UTM))
    else:
        g = '<span style="color:#64748b">Gumroad: scheduled 20 Dec 2026, %s KST</span>' % ("12:10" if code == "WINTER99" else "12:15")
    rows.append(
        '      <tr><td><strong>%s</strong></td><td>%s</td><td>US$2.99 · code <b>%s</b> → <b>US$0.99</b> (first 100 orders)</td>'
        '<td><a href="%s" target="_blank" rel="noopener">Payhip</a> · %s</td></tr>' % (name, inside, code, pay, g)
    )
rows_html = "\n".join(rows)

items = []
for i, (name, inside, ph, gm, code) in enumerate(PACKS, 1):
    nm = re.sub("&amp;", "&", name)
    items.append({"@type": "ListItem", "position": i, "name": nm,
                  "url": "https://payhip.com/b/%s" % ph})

webpage = {"@type": "WebPage", "@id": PAGE + "#webpage", "name": TITLE.split(" | ")[0],
           "inLanguage": "en", "isPartOf": {"@id": BASE + "/#website"},
           "about": {"@id": PAGE + "#stickers"},
           "author": {"@type": "Person", "@id": PERSON_ID, "name": "오명은", "alternateName": "곰곰히"}}
itemlist = {"@type": "ItemList", "@id": PAGE + "#stickers", "name": "COU Panda Digital Sticker Packs",
            "numberOfItems": len(PACKS), "itemListElement": items}
crumbs = {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
    {"@type": "ListItem", "position": 2, "name": "Book list", "item": BASE + "/en-books.html"},
    {"@type": "ListItem", "position": 3, "name": "COU Panda digital sticker packs", "item": PAGE},
]}
ld = json.dumps({"@context": "https://schema.org", "@graph": [org, lb, site, webpage, itemlist, crumbs]},
                ensure_ascii=False, separators=(",", ":"))

HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(page)s">
<link rel="alternate" type="application/rss+xml" title="FIX U RSS" href="%(base)s/feed.xml">
<link rel="author" href="/author-oh-myeongeun.html">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="FIX U — 픽스유 천안 아이폰수리점">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(page)s">
<meta property="og:image" content="%(ogimg)s">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/images/fixu-logo.jpg">
<link rel="apple-touch-icon" href="/images/fixu-logo.jpg">
<link rel="stylesheet" href="/assets/style.css?v=20261204a">
<script type="application/ld+json">%(ld)s</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <div class="wrap hd">
    <a class="brand" href="/">
      <img class="mark" src="/images/fixu-logo.jpg" alt="FIX U logo" width="38" height="38">
      <span><b>FIX U</b><span>픽스유 천안 아이폰수리점</span></span>
    </a>
    <nav class="main" aria-label="Main menu"><a href="/">홈</a><a href="/services.html">수리 항목</a><a href="/books.html">책</a><a href="/en-books.html">Books (EN)</a><a href="/channels.html">채널</a></nav>
    <a class="call" href="tel:+821082228289">📞 010-8222-8289</a>
  </div>
</header>
<main id="main">
<div class="wrap breadcrumb"><a href="/">Home</a> › <a href="/en-books.html">Books</a> › COU Panda digital sticker packs</div>
<article class="wrap">

<h1>COU Panda Digital Sticker Packs — 12 packs for GoodNotes, iPad and chat</h1>
<p class="lead">Twelve digital sticker packs made from the COU Panda illustrations, released on 19 December 2026: the 38-sticker <b>Cou Panda Digital Sticker Pack</b> and eleven 16-sticker seasonal and everyday editions — Christmas, Oshogatsu (Japanese New Year), Office &amp; Toilet reactions, Convenience Store &amp; Daily, Lunar New Year &amp; Seollal, Chuseok, Spring Sakura Picnic, Summer Beach &amp; Fireworks, Autumn Maple &amp; Reading, Winter Snow &amp; Onsen and Military &amp; Salute. Each pack is <b>US$2.99</b> on Payhip and Gumroad; the launch code entered at checkout brings it to <b>US$0.99</b> (first 100 orders, one code per pack).</p>
<p style="margin:10px 0 0"><img src="/assets/cou-sticker-pack-preview.png" width="1200" height="800" loading="lazy" alt="Preview sheet of the 38-sticker Cou Panda digital sticker pack — 23 full-color and 15 color-your-own line-art panda stickers" style="max-width:100%;height:auto;border:1px solid #e2e8f0;border-radius:12px"></p>
<div style="overflow-x:auto"><table class="tbl" style="min-width:640px">
  <thead><tr><th>Sticker pack</th><th>What's inside</th><th>Price · launch code</th><th>Buy</th></tr></thead>
  <tbody>
%(rows)s
  </tbody>
</table></div>
<p class="note" style="margin-top:12px">Prices and codes are as displayed on the live product pages on 19 December 2026 (checked 16:30 KST). Each pack holds transparent 1024 × 1024 px PNG stickers (300 dpi) plus a 512 px white-border die-cut set for dark-mode chat, with a preview sheet. The stickers carry no text, so they work in any language; the art is AI-generated, then cut out and cleaned by hand. Cou Panda is Myeongeun Oh's registered trademark character (Korean trademark registration no. 40-2407604). Links from this page carry UTM tags so the owner can see which page sends the visits.</p>

<h2>Also submitted for review — not on sale yet (19 December 2026)</h2>
<ul>
  <li><b>LINE Creators Market</b> — 13 packs 審査待ち (under review): the 12 still packs plus the animated <b>Cou Panda Animated Everyday</b> (16 APNG stickers, sticker ID 50335645, KRW 2,500+ tier).</li>
  <li><b>Stipop Studio</b> — 3 packs Reviewing: Cou Panda Office Reaction (ID 30321 · US$0.99), Cou Panda Convenience Daily (ID 30346 · US$0.99) and Cou Panda Animated Everyday (ID 30373 · US$1.99).</li>
  <li><b>NAVER OGQ Market</b> — seven 24-sticker packs (168 stickers: six still packs and the animated Cou Panda Animated Moments) under review.</li>
</ul>
<p class="note">None of these are on sale on those platforms until approved. Status details are kept on the <a href="/channels.html">channels page</a>.</p>

<h2>More</h2>
<ul>
  <li><a href="/en-books.html#cou-sticker-packs">Full English book and sticker list</a> — every edition, price and storefront</li>
  <li><a href="/books.html#cou-sticker-packs">국문 판매처·가격 안내</a></li>
  <li><a href="/channels.html">Official channels</a> · <a href="/author-oh-myeongeun.html">About the author (Myeongeun Oh)</a></li>
</ul>
</article>
</main>
<footer class="site">
  <div class="wrap fgrid">
    <div>
      <strong style="font-size:17px">픽스유 천안 아이폰수리점</strong>
      <p style="margin:8px 0 0">충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호<br>전화 <a href="tel:+821082228289">010-8222-8289</a></p>
      <p style="margin:12px 0 0;font-size:13.5px;color:#93a1bb">사업자등록번호 709-66-00651 · 대표 오명은</p>
    </div>
    <div>
      <strong>바로가기</strong>
      <ul style="margin-top:8px">
        <li><a href="/books.html">책 전체 목록</a></li>
        <li><a href="/en-books.html">Books (English)</a></li>
        <li><a href="/channels.html">공식 채널 모아보기</a></li>
        <li><a href="/author-oh-myeongeun.html">대표 소개(오명은)</a></li>
        <li><a href="/visit.html">오시는 길·주차</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap copy">
    수리 비용은 기종·증상·부품 수급에 따라 달라 매장에서 확인 후 안내드립니다. 본 사이트에는 수리 금액을 표시하지 않습니다. 책·스티커 가격은 각 판매처의 표시를 따릅니다.<br>
    © 2026 픽스유 천안 아이폰수리점. All rights reserved.
  </div>
</footer>
</body>
</html>
'''
for _k, _v in {"title": TITLE, "desc": DESC, "page": PAGE, "base": BASE, "ogimg": OGIMG, "ld": ld, "rows": rows_html}.items():
    HTML = HTML.replace("%(" + _k + ")s", _v)

out = os.path.join(D, "cou-stickers.html")
io.open(out, "w", encoding="utf-8", newline="\n").write(HTML)
head = HTML.split("</head>")[0].encode()
print("wrote", out, len(HTML.encode()), "bytes · head", len(head), "bytes")
