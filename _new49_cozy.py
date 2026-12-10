# -*- coding: utf-8 -*-
"""49차(2026-12-11): 『Cozy Korea: Healing Animal Coloring Book with COU Panda』 국·영문 랜딩 + 도서 목록·llms·sitemap·feed·홈 반영.

사실 근거(2026-12-11 직접 확인):
- Gumroad US$6.99 라이브: https://gomgomhimusic.gumroad.com/l/cozy-korea-healing-animal-coloring-book
  (sku wdeaof, JSON-LD price 6.99 USD InStock, PDF 1개 936.3KB(958,724 B), 비로그인 curl HTTP 200)
- 책 구성: 52쪽 8.5×11in, 장면 24쪽 + 힐링 문구 24쪽 교대, 여는 4쪽(속표지·판권지·How to use·차례)
- 검수: 선화 24장 원본 확인 후 2장 재생성(s07 찻집·s21 시장 국수집), 52쪽 축소 시트 확인,
  글리프 누락 0자, 무도련 0.5in 안쪽, 문구 24개 창작(표절 없음)
- 상표: 쿠우(COU) 제40-2407604호 / AI 활용 고지 판권지·제품 설명 수록
- KDP 종이책(US$9.99 예정)은 아직 업로드하지 않았다 → 본문 표에 "등록 준비"로 적는다.
가격은 책 정가만 쓴다(수리비 아님).
"""
import io, json, os, re

BASE = "https://newlife0214509-ome.github.io"
ROOT = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-11"

GR = "https://gomgomhimusic.gumroad.com/l/cozy-korea-healing-animal-coloring-book"
PH = "https://payhip.com/b/GYONv"          # 2026-12-11 @ome5 비서 확인 → 브라우저로 직접 확인(US$6.99·gomgomhimusic·PDF 936KB)

SRC = io.open(os.path.join(ROOT, "book-cou-thai.html"), encoding="utf-8").read()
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
        <li><a href="/book-cou-cozy-korea.html">컬러링북 Cozy Korea (국문)</a></li>
        <li><a href="/en-cou-cozy-korea.html">English: Cozy Korea</a></li>
        <li><a href="/book-cou-thai.html">쿠우 태국어 첫 한글 + 한국생활 색칠</a></li>
        <li><a href="/en-cou-thai.html">English: Thai edition</a></li>
        <li><a href="/book-cou-japanese.html">쿠우 일본어 첫 한글 + 한국생활 색칠</a></li>
        <li><a href="/book-cou-chinese.html">쿠우 중국어 첫 한글 + 한국생활 색칠</a></li>
        <li><a href="/book-cou-mongolian.html">쿠우 몽골어 첫 한글 + 한국생활 색칠</a></li>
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
<link rel="stylesheet" href="/assets/style.css?v=20261211b">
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


# 24 장면 (책 tools/cozy_content.py SCENES 와 동일)
SCENES = [
    ("1", "한옥 마당의 아침", "A Hanok Courtyard Morning"),
    ("2", "대문 앞의 진돗개", "The Jindo at the Gate"),
    ("3", "카페 창가의 고양이", "Cat by the Cafe Window"),
    ("4", "카페 진열대의 포메라니안", "Pomeranian at the Cafe Counter"),
    ("5", "북촌 골목 산책", "A Walk Down Bukchon Alley"),
    ("6", "한강 피크닉", "Picnic by the Han River"),
    ("7", "찻집의 오후", "Afternoon in a Tea House"),
    ("8", "눈 내리는 창가", "Snow at the Window"),
    ("9", "등불 축제", "Lantern Festival Night"),
    ("10", "동네 서점", "The Neighbourhood Bookshop"),
    ("11", "계곡의 수달", "Otter in the Stream"),
    ("12", "눈밭의 아기 호랑이", "Tiger Cub in the Snow"),
    ("13", "토끼와 보름달", "The Rabbit and the Full Moon"),
    ("14", "까치와 매화", "Magpie on a Plum Branch"),
    ("15", "한복 입은 친구들", "Friends in Hanbok"),
    ("16", "김장하는 날", "Kimjang Day"),
    ("17", "온돌방의 오후", "An Afternoon on the Warm Floor"),
    ("18", "언덕 위의 연", "Kite on the Hill"),
    ("19", "꽃시장", "The Flower Market"),
    ("20", "비 오는 골목", "Rainy Alley"),
    ("21", "시장 국수집", "Noodles at the Market"),
    ("22", "절 마당의 고요", "Stillness in the Temple Yard"),
    ("23", "해바라기 밭의 진돗개", "Jindo in the Sunflower Field"),
    ("24", "모두 모인 저녁", "An Evening All Together"),
]
WORDS = [("한옥", "hanok", "traditional Korean house"),
         ("마당", "madang", "courtyard"),
         ("진돗개", "jindotgae", "Jindo dog"),
         ("고양이", "goyangi", "cat"),
         ("찻집", "chatjip", "tea house"),
         ("등불", "deungbul", "lantern"),
         ("서점", "seojeom", "bookshop"),
         ("온돌", "ondol", "heated floor")]

# ================================================================ 1) 국문 페이지
K_PATH = "book-cou-cozy-korea.html"
K_TITLE = "Cozy Korea — 쿠우와 함께하는 힐링 동물 컬러링북, 24장면 | 오명은"
K_DESC = ("한옥 마당의 아침·카페 창가의 고양이·등불 축제·눈밭의 아기 호랑이까지 24장면을 담은 어른·아이 겸용 컬러링북. "
          "가는 보태니컬 선과 아이가 칠할 넓은 면을 함께 두었고, 그림마다 짧은 한국어 힐링 문구가 뒤따릅니다. "
          "52쪽 8.5×11인치, 장면마다 한글 제목. Gumroad·Payhip US$6.99 판매 중(결제 즉시 PDF).")
k_id = BASE + "/" + K_PATH + "#book"
k_crumb_id = BASE + "/" + K_PATH + "#breadcrumb"
K_HREF = {"ko": BASE + "/" + K_PATH, "en": BASE + "/en-cou-cozy-korea.html", "x-default": BASE + "/" + K_PATH}

K_FAQ = [
    ("이 책은 어떤 책인가요?",
     "『Cozy Korea: Healing Animal Coloring Book with COU Panda』는 지은이 오명은이 만든 어른·청소년·아이 겸용 컬러링북입니다. 한옥 마당의 아침, 카페 창가에서 잠든 고양이, 비 오는 찻집, 흘러가는 등불, 따뜻한 온돌방처럼 걸어 들어가고 싶은 한국의 24장면을 담았고, 머리에 새싹이 난 판다 쿠우(COU)가 진돗개·코리안 숏헤어 고양이·까치·수달·달토끼·아기 호랑이와 함께 매 장면을 지나갑니다."),
    ("어른용인가요, 아이용인가요?",
     "둘 다입니다. 선은 가늘고 정갈한 보태니컬 라인이라 어른은 감잎 한 장에 한 시간을 들일 수 있고, 큰 형태는 아이가 크레파스로 닿을 만큼 넓게 열어 두었습니다. 혼자 칠해도 되고, 옆에 앉아 함께 칠해도 됩니다."),
    ("몇 쪽이고 어떤 판형인가요?",
     "8.5×11인치(US Letter) 52쪽입니다. 겉표지·속표지·판권지·사용 안내·차례 4쪽 뒤로 색칠 그림 24쪽과 힐링 문구 24쪽이 번갈아 이어집니다."),
    ("그림 뒤에 무엇이 있나요?",
     "그림이 끝나면 짧은 한국어 힐링 문구 한 줄이 회색으로 놓인 면이 따라옵니다. 마커 잉크가 배어 나와도 다음 그림이 아니라 이 문구 면으로 가도록 만든 구성입니다. 여는 페이지에는 색을 미리 시험해 보는 칸도 있습니다."),
    ("인쇄는 어떻게 하나요?",
     "US Letter(8.5×11) 흰 종이에 100% 배율로 인쇄하세요. A4로 뽑을 때는 ‘페이지에 맞추기’를 켜야 좌우가 잘리지 않습니다(약 97%). 가는 선에는 색연필이 가장 부드럽게 올라가고, 마커를 쓸 때는 페이지 아래에 여분 종이 한 장을 받치면 충분합니다."),
    ("한국어를 배울 수 있나요?",
     "색칠하면서 자연스럽게 만나도록 했습니다. 장면마다 한국어 제목이 붙어 있고, 여는 페이지에서 한옥(hanok)·마당(madang)·진돗개(jindotgae)·고양이(goyangi)·찻집(chatjip)·등불(deungbul)·서점(seojeom)·온돌(ondol) 여덟 낱말을 로마자와 뜻으로 익힙니다. 교재가 아니라, 교재가 되다 만 색칠북입니다."),
    ("어디서 살 수 있고 얼마인가요?",
     "2026년 12월 11일 기준 — Gumroad(https://gomgomhimusic.gumroad.com/l/cozy-korea-healing-animal-coloring-book)와 Payhip(https://payhip.com/b/GYONv) 두 곳에서 US$6.99에 판매 중이며, 어느 쪽이든 결제하면 바로 PDF를 내려받습니다. 아마존 KDP 종이책(US$9.99 예정)은 아직 등록 전입니다. 가격과 판매 상태는 각 판매처 표시를 따릅니다."),
    ("그림은 AI로 만든 건가요?",
     "네, 그렇습니다. 그림과 표지 아트는 지은이의 지시 아래 AI 이미지 생성 도구로 만들고, 한 장 한 장 원본 크기로 확인한 뒤 출간했습니다. 판권지와 제품 설명에 이 사실을 밝혀 두었습니다. 쿠우(COU) 판다는 지은이의 캐릭터이며 국내 상표 제40-2407604호로 등록되어 있습니다."),
    ("가정이나 학급에서 나눠 써도 되나요?",
     "됩니다. 한 번 사면 가정·학급에서 필요한 만큼 인쇄해 쓸 수 있습니다. 다만 파일을 다시 팔거나 자기 책으로 올리는 것은 안 됩니다."),
]

K_GRAPH = ORG_BIZ_SITE + [
    webpage(K_PATH, K_TITLE, "ko", k_id, k_crumb_id),
    {"@type": "Book", "@id": k_id,
     "name": "Cozy Korea: Healing Animal Coloring Book with COU Panda",
     "alternateName": ["코지 코리아 — 쿠우와 함께하는 힐링 동물 컬러링북",
                       "Cozy Korea — Healing Animal Coloring Book with COU Panda",
                       "24 Korean Healing Scenes"],
     "author": {"@id": BASE + "/#person"}, "inLanguage": "en",
     "bookFormat": "EBook", "numberOfPages": 52,
     "image": BASE + "/assets/cou-cozy-korea-cover.jpg", "url": BASE + "/" + K_PATH,
     "datePublished": DATE,
     "publisher": {"@type": "Organization", "name": "오명은 (Independently published)"},
     "genre": ["Coloring books", "한국 문화", "어른 색칠공부", "힐링"],
     "audience": {"@type": "PeopleAudience", "suggestedMinAge": 6, "suggestedMaxAge": 99},
     "about": "한옥·카페·등불·설경 등 한국의 24장면과 쿠우(COU) 판다·진돗개·고양이 등 한국 동물을 담은 컬러링북, 52쪽",
     "isPartOf": {"@type": "BookSeries", "name": "COU Coloring"},
     "offers": [{"@type": "Offer", "price": "6.99", "priceCurrency": "USD",
                 "availability": "https://schema.org/InStock", "url": GR,
                 "seller": {"@type": "Organization", "name": "Gumroad"}},
                {"@type": "Offer", "price": "6.99", "priceCurrency": "USD",
                 "availability": "https://schema.org/InStock", "url": PH,
                 "seller": {"@type": "Organization", "name": "Payhip"}}]},
    faq(k_crumb_id.replace("#breadcrumb", "#faq"), "ko", K_FAQ),
    crumbs(K_PATH, [("홈", BASE + "/"), ("책", BASE + "/books.html"),
                    ("컬러링북 Cozy Korea", BASE + "/" + K_PATH)], k_crumb_id),
]

scene_rows = "\n".join(
    '      <tr><td>%s</td><td>%s</td><td lang="en">%s</td></tr>' % (n, ko, en) for n, ko, en in SCENES)
word_rows = "\n".join(
    '      <tr><td>%s</td><td lang="en">%s</td><td lang="en">%s</td></tr>' % (ko, ro, me) for ko, ro, me in WORDS)

k_body = """
<div class="wrap breadcrumb"><a href="/">홈</a> › <a href="/books.html">책</a> › <span>컬러링북 Cozy Korea</span></div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="/assets/cou-cozy-korea-cover.jpg" width="1200" height="1200" alt="Cozy Korea 표지 — 꽃 핀 한옥 마당에서 두 팔을 벌린 판다 쿠우와 진돗개·고양이, 위쪽에 Cozy Korea Healing Animal Coloring Book" fetchpriority="high">
      <figcaption>표지 · <em lang="en">Cozy Korea: Healing Animal Coloring Book</em> — 오명은</figcaption>
    </figure>
    <div>
      <h1>Cozy Korea<span style="display:block;font-size:23px;font-weight:700;color:#475569;margin-top:4px">쿠우와 함께하는 힐링 동물 컬러링북 — 24장면</span></h1>
      <p class="lead" lang="en">Color your way into a quiet Korean morning.</p>
      <p>한옥 마당의 아침, 카페 창가에서 잠든 고양이, 비 오는 날의 찻집, 강 위로 흘러가는 등불, 겨울 오후의 따뜻한 온돌방.
      <strong>24장면</strong>이 걸어 들어가고 싶은 한국의 아침을 한 장씩 담았습니다.
      머리에 새싹이 난 판다 <strong>쿠우(COU)</strong>가 진돗개·코리안 숏헤어 고양이·까치·수달·달토끼·아기 호랑이와 함께 모든 장면을 지나갑니다.</p>
      <p>선은 가늘고 정갈한 보태니컬 라인이라 어른은 감잎 한 장에 한 시간을 들일 수 있고,
      큰 형태는 아이가 크레파스로 닿을 만큼 넓습니다. 그림마다 짧은 <strong>한국어 힐링 문구</strong> 한 줄이 뒤따릅니다.
      <strong>8.5×11인치 · 52쪽</strong>.</p>
      <ul class="info-list">
        <li><b>제목</b><span lang="en">Cozy Korea: Healing Animal Coloring Book with COU Panda</span></li>
        <li><b>부제</b><span lang="en">with COU Panda — Hanok, Cafes &amp; K-Pets | 24 Korean Healing Scenes for Adults, Teens and Kids</span></li>
        <li><b>지은이</b><span>오명은 (Myeongeun Oh)</span></li>
        <li><b>수록</b><span>색칠 장면 24쪽 · 힐링 문구 24쪽 · 속표지 · 판권지 · 사용 안내(낱말 8개) · 차례 = 52쪽</span></li>
        <li><b>등장</b><span>쿠우(COU 판다) · 진돗개 · 포메라니안 · 코리안 숏헤어 고양이 · 까치 · 수달 · 달토끼 · 아기 호랑이</span></li>
        <li><b>판형</b><span>8.5 × 11인치(215.9 × 279.4mm) · 52쪽 · PDF · 흰 종이 흑백 선화 · 표지 컬러</span></li>
        <li><b>대상</b><span>어른 · 청소년 · 어른과 함께 칠하는 아이</span></li>
        <li><b>언어</b><span>영문 본문 + 장면마다 한글 제목(여는 페이지에 한국어 낱말 8개)</span></li>
        <li><b>상표</b><span>쿠우(COU) 캐릭터 국내 상표 제40-2407604호</span></li>
        <li><b>출간</b><span>2026년 12월 11일 (Gumroad·Payhip PDF)</span></li>
        <li><b>구매</b><span><a href="{gr}" target="_blank" rel="noopener">Gumroad US$6.99 (판매 중)</a> · <a href="{ph}" target="_blank" rel="noopener">Payhip US$6.99 (판매 중)</a> · 아마존 KDP 종이책 US$9.99 (등록 준비)</span></li>
        <li><b>분류</b><span>취미·실용 › 컬러링북 · 어린이/청소년 › 색칠공부 / 해외: Coloring books for grown-ups · South Korea</span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>English</b> — 영문 소개는
      <a href="/en-cou-cozy-korea.html"><span lang="en">en-cou-cozy-korea.html</span></a>에 있습니다.
      다른 컬러링북: <a href="/hanok-mornings.html">Hanok Mornings</a> ·
      <a href="/book-cou-pets.html">쿠우 고양이·강아지 한글+색칠</a> ·
      <a href="/book-cou-kwave-christmas.html">쿠우 K-한류 크리스마스 한글+색칠</a>.</p>
    </div>
  </div>

  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:0 0 26px;background:#fff">
    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">하루 한 장, 24일이면 이 책이 다 채워집니다.</p>
    <p style="margin:0 0 4px;color:#334155">어른은 선을 따라 천천히, 아이는 큰 면부터 시원하게.
    마커를 써도 잉크는 다음 그림이 아니라 한국어 문구 면으로 갑니다. 결제하면 바로 PDF를 받습니다.</p>
    <div class="btnrow" style="margin:14px 0 0">
      <a class="btn primary" href="{gr}" target="_blank" rel="noopener">Gumroad · US$6.99 바로 받기</a>
      <a class="btn ghost" href="{ph}" target="_blank" rel="noopener">Payhip에서 받기</a>
      <a class="btn ghost" href="/books.html">책 목록에서 다른 책 보기</a>
    </div>
  </div>

  <h2>어른과 아이, 두 종류의 손을 위해</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th> | </th><th>어른의 손</th><th>아이의 손</th></tr></thead>
    <tbody>
      <tr><td>선</td><td>가는 보태니컬 라인 — 잎맥·기와·창살까지 남겨 두었습니다.</td><td>형태가 크게 열려 있어 색이 뭉쳐도 그림이 살아 있습니다.</td></tr>
      <tr><td>면</td><td>한 장면에 한 시간 — 감잎 하나를 다섯 색으로 나눌 수 있습니다.</td><td>크레파스로 한 장을 한 번에 — 넓은 면이 손을 기다립니다.</td></tr>
      <tr><td>뒷면</td><td>문구 면이 받쳐 줘 마커도 부담이 없습니다.</td><td>색이 배어도 다음 그림이 아니라 글자 위로 갑니다.</td></tr>
      <tr><td>함께</td><td colspan="2">같은 장면을 옆에 놓고 각자 칠해도 됩니다. 여는 페이지의 색 시험 칸에서 펜부터 확인하세요.</td></tr>
    </tbody>
  </table></div>

  <h2>24장면 — 한국의 조용한 아침들</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th>#</th><th>한글 제목</th><th>English</th></tr></thead>
    <tbody>
{scenes}
    </tbody>
  </table></div>
  <figure style="margin:20px 0 0">
    <img src="/assets/cou-cozy-korea-inside.jpg" width="1600" height="1374" alt="내지 미리보기 — 한옥 마당의 아침, 카페 창가의 고양이, 북촌 골목 산책 등 색칠 면 여섯 장" loading="lazy" style="max-width:100%;height:auto;border:1px solid #e2e8f0;border-radius:12px">
    <figcaption class="note">내지 미리보기 — 장면마다 한글 제목과 영문 제목이 위에 놓입니다.</figcaption>
  </figure>

  <h2>한 면에 무엇이 들어 있나</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>쪽</th><th>내용</th></tr></thead>
    <tbody>
      <tr><td>1 · 속표지</td><td>제목·부제·한글 제목, 쿠우 가족 선화, 지은이와 상표 표기.</td></tr>
      <tr><td>2 · 판권지</td><td>발행 정보 · AI 활용 고지 · 쿠우 상표권 제40-2407604호 · 타사 캐릭터 없음 확인 · 인쇄·복사 안내(영문+국문).</td></tr>
      <tr><td>3 · 사용 안내</td><td>네 가지 약속, 한국어 낱말 8개(한옥·마당·진돗개·고양이·찻집·등불·서점·온돌), 색 시험 칸.</td></tr>
      <tr><td>4 · 차례</td><td>장면 24개를 한글 제목·영문 제목·쪽번호로.</td></tr>
      <tr><td>5~52 · 그림과 문구</td><td>그림 면과 문구 면이 번갈아 24번 이어집니다. 그림은 늘 홀수 쪽, 문구는 늘 짝수 쪽입니다.</td></tr>
    </tbody>
  </table></div>

  <h2>인쇄해서 칠하기</h2>
  <ul>
    <li><b>100% 배율</b> — US Letter(8.5×11) 흰 종이에 그대로 뽑습니다. A4로 뽑을 때는 ‘페이지에 맞추기’를 켜야 좌우가 잘리지 않습니다(약 97%).</li>
    <li><b>색연필</b> — 가는 선에는 색연필이 가장 부드럽게 올라갑니다.</li>
    <li><b>마커</b> — 그림 뒤가 문구 면이라 조금 배어도 다음 그림으로 가지 않습니다. 아래에 여분 종이 한 장이면 충분합니다.</li>
    <li><b>태블릿</b> — 0.9MB의 가벼운 파일이라 폰·태블릿에서도 바로 열립니다.</li>
  </ul>

  <h2>책 속 한국어 여덟 낱말</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>한국어</th><th>로마자</th><th>English</th></tr></thead>
    <tbody>
{words}
    </tbody>
  </table></div>

  <h2>이렇게 만들고 확인했습니다</h2>
  <p>선화 <strong>24장</strong>과 표지 아트를 원본 크기로 한 장씩 눈으로 확인하고, 결함이 보인 2장은 다시 그렸습니다
  — 찻주전자를 든 팔과 손이 뭉개진 <span lang="en">s07</span>(찻집)은 팔 동작을 빼고 테이블에 손을 얹은 구도로,
  앉은 다리가 카운터를 뚫고 나온 <span lang="en">s21</span>(시장 국수집)은 카운터 뒤에 서서 그릇을 드는 구도로 바꿨습니다.
  손가락·발가락 이상, 선 끊김, 회색 뭉개짐, 불필요한 글자 삽입, 신체 뒤엉킴, 얼굴의 두 눈을 항목별로 확인했습니다.</p>
  <p>본문 52쪽은 축소 시트로 한 번 더 훑어 여백·쪽번호·문구 정렬을 확인했고,
  글꼴 글리프 누락 <strong>0자</strong>, 인쇄 요소는 모두 사방 0.5인치 안쪽(무도련)입니다.
  문구 24개는 모두 이 책을 위해 새로 쓴 문장입니다.</p>

  <h2>누구를 위한 책인가</h2>
  <ul>
    <li>색연필을 오래 잡아 본 어른 — 한 장면에 천천히 머물고 싶은 분</li>
    <li>아이와 같은 자리에 앉아 각자 색칠하고 싶은 부모님</li>
    <li>한국의 조용한 장면을 좋아하는 해외 독자, K-컬처를 처음 만나는 분</li>
    <li>한국어 낱말 몇 개를 색칠하면서 같이 익히고 싶은 분</li>
  </ul>

  <h2>구매와 가격</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th>판본</th><th>가격</th><th>상태(2026-12-11)</th></tr></thead>
    <tbody>
      <tr><td><a href="{gr}" target="_blank" rel="noopener">Gumroad PDF (출력용·태블릿용)</a></td><td>US$6.99</td><td>판매 중 · 결제 즉시 내려받기(52쪽 · 0.9MB)</td></tr>
      <tr><td><a href="{ph}" target="_blank" rel="noopener">Payhip PDF (출력용·태블릿용)</a></td><td>US$6.99</td><td>판매 중 · 결제 즉시 내려받기(52쪽 · 936KB)</td></tr>
      <tr><td>아마존 KDP 종이책 (8.5×11 · 52쪽 · 흑백)</td><td>US$9.99 (예정)</td><td>등록 준비 — 아직 업로드 전</td></tr>
    </tbody>
  </table></div>
  <p class="note">가격과 판매 상태는 각 판매처 표시를 따릅니다. 전자책은 한 번 사면 가정·학급에서 필요한 만큼 인쇄해 쓸 수 있고, 파일을 다시 팔거나 자기 책으로 올리는 것은 안 됩니다.</p>

  <h2>자주 묻는 질문</h2>
{faq}

  <p style="margin-top:26px">도서 전체 목록은 <a href="/books.html">책 목록</a>에 있습니다.
  지은이 소개는 <a href="/author-oh-myeongeun.html">인물 페이지</a>에, 다른 컬러링북은
  <a href="/hanok-mornings.html">Hanok Mornings</a> · <a href="/book-cou-pets.html">쿠우 고양이·강아지</a> ·
  <a href="/book-cou-kwave-christmas.html">쿠우 K-한류 크리스마스</a> 편에 있습니다.</p>
</article>
""".format(gr=GR, ph=PH, scenes=scene_rows, words=word_rows, faq=details_html(K_FAQ))

write(K_PATH, head(K_TITLE, K_DESC, K_PATH, "ko", K_HREF, "ko_KR", "cou-cozy-korea-cover.jpg",
                   1200, 1200, "Cozy Korea 표지 — 꽃 핀 한옥 마당에서 두 팔을 벌린 판다 쿠우와 진돗개·고양이", K_GRAPH)
      + HEADER + '\n<main id="main">' + k_body + "</main>\n" + FOOTER)

# ================================================================ 2) 영문 페이지
E_PATH = "en-cou-cozy-korea.html"
E_TITLE = "Cozy Korea — Healing Animal Coloring Book with COU Panda | Myeongeun Oh"
E_DESC = ("24 Korean healing scenes — a hanok courtyard at dawn, a cat asleep in a cafe window, a lantern festival, "
          "a tiger cub in the snow — with COU the panda and his Korean animal friends. Fine botanical line art for adults, "
          "wide shapes for children, a short Korean phrase page behind every picture. 52 pages, 8.5 × 11 in, US$6.99 on Gumroad and Payhip.")
e_id = BASE + "/" + E_PATH + "#book"
e_crumb_id = BASE + "/" + E_PATH + "#breadcrumb"
E_HREF = {"en": BASE + "/" + E_PATH, "ko": BASE + "/" + K_PATH, "x-default": BASE + "/" + K_PATH}

E_FAQ = [
    ("What kind of book is this?",
     "Cozy Korea is a coloring book for adults, teens and children, drawn by Myeongeun Oh. Twenty-four scenes walk through the Korea you wish you could step into — a hanok courtyard swept at dawn, a cat asleep on a cafe window sill, a tea house in the rain, lanterns floating down a stream, a warm ondol floor on a winter afternoon. COU, the little panda with a green sprout on his head, passes through every one of them with a Jindo dog, a Korean shorthair cat, a magpie, an otter, a moon rabbit and a tiger cub."),
    ("Is it for adults or for children?",
     "Both. The line art is fine and crisp, so an adult can lose an hour in a single persimmon leaf, and the big shapes are wide enough for a child to reach with a crayon. Color alone, or color side by side."),
    ("How many pages and what size?",
     "52 pages at 8.5 × 11 in (US Letter): a cover, title page, copyright page, a how-to-use page and contents, then 24 coloring pages alternating with 24 phrase pages."),
    ("What is on the back of each picture?",
     "A page holding one short Korean healing phrase in light grey. So a little marker show-through lands on a phrase, not on the next drawing. The opening pages include a color-test strip as well."),
    ("How do I print it?",
     "Print on US Letter (8.5 × 11) white paper at 100% scale. On A4, keep \"fit to page\" on so the sides are not clipped (about 97%). Colored pencils give the softest result on these fine lines; with markers, a spare sheet behind the page is plenty."),
    ("Can I learn some Korean from it?",
     "A little, without trying. Every scene carries its Korean title, and the how-to-use page teaches eight words with romanization — hanok, madang, jindotgae, goyangi, chatjip, deungbul, seojeom, ondol. It is a small Korean lesson that happens to be a coloring book."),
    ("Where can I buy it and how much?",
     "As of 11 December 2026, US$6.99 on Gumroad (https://gomgomhimusic.gumroad.com/l/cozy-korea-healing-animal-coloring-book) and on Payhip (https://payhip.com/b/GYONv) — an instant PDF download from either. An Amazon KDP paperback at US$9.99 is being prepared and is not on sale yet. Prices follow each store's page."),
    ("Are the illustrations AI-generated?",
     "Yes. The illustrations and cover art were created with AI image-generation tools under the artist's direction and reviewed page by page before publication; the copyright page and the product description say so. COU the panda is the artist's own character, registered as a Korean trademark (no. 40-2407604)."),
    ("Can I print it for my family or a classroom?",
     "Yes. Print as many copies as your family or class needs. Reselling the file or publishing it as your own is not allowed."),
]

E_GRAPH = ORG_BIZ_SITE + [
    webpage(E_PATH, E_TITLE, "en", e_id, e_crumb_id),
    {"@type": "Book", "@id": e_id,
     "name": "Cozy Korea: Healing Animal Coloring Book with COU Panda",
     "alternateName": ["Cozy Korea — Healing Animal Coloring Book",
                       "코지 코리아 — 쿠우와 함께하는 힐링 동물 컬러링북",
                       "24 Korean Healing Scenes"],
     "author": {"@id": BASE + "/#person"}, "inLanguage": "en",
     "bookFormat": "EBook", "numberOfPages": 52,
     "image": BASE + "/assets/cou-cozy-korea-cover.jpg", "url": BASE + "/" + E_PATH,
     "datePublished": DATE,
     "publisher": {"@type": "Organization", "name": "Myeongeun Oh (Independently published)"},
     "genre": ["Coloring books", "Korean culture", "Coloring books for grown-ups", "Mindfulness"],
     "audience": {"@type": "PeopleAudience", "suggestedMinAge": 6, "suggestedMaxAge": 99},
     "about": "24 Korean healing scenes — hanok, cafes, lanterns and snow — with COU the panda and Korean animals; 52 pages, 8.5 × 11 in",
     "isPartOf": {"@type": "BookSeries", "name": "COU Coloring"},
     "offers": [{"@type": "Offer", "price": "6.99", "priceCurrency": "USD",
                 "availability": "https://schema.org/InStock", "url": GR,
                 "seller": {"@type": "Organization", "name": "Gumroad"}},
                {"@type": "Offer", "price": "6.99", "priceCurrency": "USD",
                 "availability": "https://schema.org/InStock", "url": PH,
                 "seller": {"@type": "Organization", "name": "Payhip"}}]},
    faq(e_crumb_id.replace("#breadcrumb", "#faq"), "en", E_FAQ),
    crumbs(E_PATH, [("Home", BASE + "/"), ("Books", BASE + "/en-books.html"),
                    ("Cozy Korea Coloring Book", BASE + "/" + E_PATH)], e_crumb_id),
]

e_scene_rows = "\n".join(
    '      <tr><td>%s</td><td lang="ko">%s</td><td>%s</td></tr>' % (n, ko, en) for n, ko, en in SCENES)
e_word_rows = "\n".join(
    '      <tr><td lang="ko">%s</td><td>%s</td><td>%s</td></tr>' % (ko, ro, me) for ko, ro, me in WORDS)

e_body = """
<div class="wrap breadcrumb"><a href="/">Home</a> › <a href="/en-books.html">Books</a> › <span>Cozy Korea Coloring Book</span></div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="/assets/cou-cozy-korea-cover.jpg" width="1200" height="1200" alt="Cozy Korea cover — COU the panda with arms open in a blossom-covered hanok courtyard, a Jindo dog and a cat beside him" fetchpriority="high">
      <figcaption>Cover · <em>Cozy Korea: Healing Animal Coloring Book</em> — Myeongeun Oh</figcaption>
    </figure>
    <div>
      <h1>Cozy Korea: Healing Animal Coloring Book with COU Panda</h1>
      <p class="lead">Color your way into a quiet Korean morning — 24 printable pages.</p>
      <p>A hanok courtyard swept at dawn. A cafe window with a cat asleep on the sill. A tea house in the rain. Lanterns floating down a stream.
      A warm ondol floor on a winter afternoon. <strong>24 scenes</strong> take you through the Korea you wish you could walk into.
      <strong>COU</strong>, the little panda with a green sprout on his head, wanders through every one of them with his Korean friends —
      a Jindo dog, a Korean shorthair cat, a magpie, an otter, a moon rabbit and a tiger cub.</p>
      <p>The line art is fine and crisp, so an adult can lose an hour in a single persimmon leaf, and the big shapes are wide enough for a child
      to reach with a crayon. Every picture is followed by a page with one short <strong>Korean healing phrase</strong>.
      <strong>8.5 × 11 in · 52 pages</strong>.</p>
      <ul class="info-list">
        <li><b>Title</b><span>Cozy Korea: Healing Animal Coloring Book with COU Panda</span></li>
        <li><b>Subtitle</b><span>with COU Panda — Hanok, Cafes &amp; K-Pets | 24 Korean Healing Scenes for Adults, Teens and Kids</span></li>
        <li><b>Author</b><span>Myeongeun Oh (오명은)</span></li>
        <li><b>Inside</b><span>24 coloring pages · 24 phrase pages · title page · copyright page · how-to-use page with 8 Korean words · contents = 52 pages</span></li>
        <li><b>Cast</b><span>COU the panda · Jindo dog · Pomeranian · Korean shorthair cat · magpie · otter · moon rabbit · tiger cub</span></li>
        <li><b>Format</b><span>8.5 × 11 in (215.9 × 279.4 mm) · 52 pages · PDF · black line art on white, color cover</span></li>
        <li><b>For</b><span>Adults, teens, and children coloring with a grown-up</span></li>
        <li><b>Language</b><span>English text, with the Korean title of every scene (eight Korean words on the how-to-use page)</span></li>
        <li><b>Trademark</b><span>COU the panda — Korean trademark registration no. 40-2407604</span></li>
        <li><b>Published</b><span>11 December 2026 (PDF on Gumroad and Payhip)</span></li>
        <li><b>Buy</b><span><a href="{gr}" target="_blank" rel="noopener">Gumroad · US$6.99 (on sale)</a> · <a href="{ph}" target="_blank" rel="noopener">Payhip · US$6.99 (on sale)</a> · Amazon KDP paperback US$9.99 (being prepared)</span></li>
        <li><b>Category</b><span>Crafts, Hobbies &amp; Home › Coloring Books for Grown-Ups · Children's › Coloring Books · Travel › South Korea</span></li>
      </ul>
      <p class="note" style="margin-top:16px">한국어 소개는 <a href="/book-cou-cozy-korea.html">book-cou-cozy-korea.html</a>에 있습니다.
      Other coloring books: <a href="/hanok-mornings.html">Hanok Mornings</a> ·
      <a href="/book-cou-pets.html">COU Cats &amp; Dogs Hangul + Coloring</a> ·
      <a href="/book-cou-kwave-christmas.html">COU K-Wave Christmas Hangul + Coloring</a>.</p>
    </div>
  </div>

  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:0 0 26px;background:#fff">
    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">One page a day, and in twenty-four days the book is full.</p>
    <p style="margin:0 0 4px;color:#334155">Slowly along the fine lines if you are an adult, straight into the wide shapes if you are a child —
    and if you use markers, the ink goes onto the Korean phrase page, not the next drawing. The PDF arrives the moment you pay.</p>
    <div class="btnrow" style="margin:14px 0 0">
      <a class="btn primary" href="{gr}" target="_blank" rel="noopener">Get it on Gumroad · US$6.99</a>
      <a class="btn ghost" href="{ph}" target="_blank" rel="noopener">Or on Payhip</a>
      <a class="btn ghost" href="/en-books.html">All books</a>
    </div>
  </div>

  <h2>Made for two kinds of hands</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th> | </th><th>The adult hand</th><th>The child hand</th></tr></thead>
    <tbody>
      <tr><td>Line</td><td>Fine botanical line art — leaf veins, roof tiles and window lattice are all kept.</td><td>Shapes stay open and large, so the picture holds up even when the color runs together.</td></tr>
      <tr><td>Area</td><td>One scene can take an hour; a single persimmon leaf can carry five colors.</td><td>A crayon can fill a page in one go — the wide shapes are waiting.</td></tr>
      <tr><td>Back of the page</td><td>A phrase page catches the ink, so markers are no worry.</td><td>Show-through lands on the words, never on the next picture.</td></tr>
      <tr><td>Together</td><td colspan="2">Put the same scene in front of two people and color side by side. The color-test strip on the how-to-use page is there for a first try.</td></tr>
    </tbody>
  </table></div>

  <h2>The 24 scenes</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th>#</th><th>Korean title</th><th>English</th></tr></thead>
    <tbody>
{scenes}
    </tbody>
  </table></div>
  <figure style="margin:20px 0 0">
    <img src="/assets/cou-cozy-korea-inside.jpg" width="1600" height="1374" alt="Inside preview — six coloring pages including a hanok courtyard morning, a cat at a cafe window and a walk down Bukchon alley" loading="lazy" style="max-width:100%;height:auto;border:1px solid #e2e8f0;border-radius:12px">
    <figcaption class="note">Inside preview — every scene carries its Korean and English title.</figcaption>
  </figure>

  <h2>What is on a page</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>Page</th><th>What it holds</th></tr></thead>
    <tbody>
      <tr><td>1 · Title page</td><td>Title, subtitle, the Korean title, a line drawing of COU's family, the author and trademark line.</td></tr>
      <tr><td>2 · Copyright page</td><td>Publication details, the AI disclosure, COU trademark no. 40-2407604, a statement that no other company's characters appear, and printing/copying guidance in English and Korean.</td></tr>
      <tr><td>3 · How to use</td><td>Four small promises, eight Korean words (hanok, madang, jindotgae, goyangi, chatjip, deungbul, seojeom, ondol) and a color-test strip.</td></tr>
      <tr><td>4 · Contents</td><td>All 24 scenes with Korean title, English title and page number.</td></tr>
      <tr><td>5–52 · Pictures and phrases</td><td>A coloring page and a phrase page alternate, twenty-four times. Pictures always fall on odd pages, phrases on even ones.</td></tr>
    </tbody>
  </table></div>

  <h2>Printing it at home</h2>
  <ul>
    <li><b>100% scale</b> — US Letter is the exact size, so print at 100%. On A4, keep "fit to page" on or the sides will be clipped.</li>
    <li><b>Colored pencils</b> — the softest result on these fine lines.</li>
    <li><b>Markers</b> — the back of each picture is a phrase page, so a little show-through never lands on another drawing. A spare sheet behind the page is plenty.</li>
    <li><b>Tablet</b> — the file is 0.9 MB, so it opens straight on a phone or tablet.</li>
  </ul>

  <h2>Eight Korean words inside</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>Korean</th><th>Romanized</th><th>English</th></tr></thead>
    <tbody>
{words}
    </tbody>
  </table></div>

  <h2>How it was made and checked</h2>
  <p>All 24 line drawings and the cover art were opened at full size and looked at one by one. Two were redrawn: the teahouse scene
  (<span lang="en">s07</span>), where the arm holding the teapot smudged, became a pose with both hands on the table; the market noodle scene
  (<span lang="en">s21</span>), where a seated leg passed through the counter, became a figure standing behind the counter with a bowl.
  Fingers and toes, broken lines, grey smudging, stray lettering, tangled limbs and two eyes on every face were each checked.
  The 52 pages were then reviewed again as contact sheets for margins, page numbers and phrase alignment.
  Missing font glyphs: <strong>zero</strong>. Every printed element sits inside a 0.5 in margin (no bleed). All 24 phrases were written for this book.</p>

  <h2>Who it is for</h2>
  <ul>
    <li>Adults who have held a colored pencil before and want to stay in one scene for an hour</li>
    <li>Parents who want to color in the same room as their child, each with their own page</li>
    <li>Readers abroad who love quiet Korean scenes, or who are meeting K-culture for the first time</li>
    <li>Anyone who would like to pick up a few Korean words while coloring</li>
  </ul>

  <h2>Where to buy and prices</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th>Edition</th><th>Price</th><th>Status (11 Dec 2026)</th></tr></thead>
    <tbody>
      <tr><td><a href="{gr}" target="_blank" rel="noopener">Gumroad PDF (for printing and tablets)</a></td><td>US$6.99</td><td>On sale · instant download (52 pages, 0.9 MB)</td></tr>
      <tr><td><a href="{ph}" target="_blank" rel="noopener">Payhip PDF (for printing and tablets)</a></td><td>US$6.99</td><td>On sale · instant download (52 pages, 936 KB)</td></tr>
      <tr><td>Amazon KDP paperback (8.5 × 11, 52 pages, black &amp; white)</td><td>US$9.99 (planned)</td><td>Being prepared — not uploaded yet</td></tr>
    </tbody>
  </table></div>
  <p class="note">Prices and availability follow each store's page. One purchase prints as many copies as a family or classroom needs; reselling the file or publishing it as your own is not allowed.</p>

  <h2>Frequently asked questions</h2>
{faq}

  <p style="margin-top:26px">Every title is listed on the <a href="/en-books.html">book list</a>; the author page is
  <a href="/author-oh-myeongeun.html">here</a>. Other coloring books:
  <a href="/hanok-mornings.html">Hanok Mornings</a> · <a href="/book-cou-pets.html">COU Cats &amp; Dogs</a> ·
  <a href="/book-cou-kwave-christmas.html">COU K-Wave Christmas</a>.</p>
</article>
""".format(gr=GR, ph=PH, scenes=e_scene_rows, words=e_word_rows, faq=details_html(E_FAQ))

write(E_PATH, head(E_TITLE, E_DESC, E_PATH, "en", E_HREF, "en_US", "cou-cozy-korea-cover.jpg",
                   1200, 1200, "Cozy Korea cover — COU the panda in a blossom-covered hanok courtyard with a Jindo dog and a cat", E_GRAPH)
      + HEADER + '\n<main id="main">' + e_body + "</main>\n" + FOOTER)

# ================================================================ 3) books.html / en-books.html
PH = "https://payhip.com/b/GYONv"

K_ROW = ('      <tr><td><strong>『Cozy Korea: Healing Animal Coloring Book with COU Panda』</strong></td>'
         '<td>한국 힐링 24장면 · 쿠우·진돗개·고양이 · 52쪽 8.5×11in · 어른·아이 겸용</td>'
         '<td>Gumroad·Payhip US$6.99(판매 중) · Amazon KDP 종이책 US$9.99(등록 준비)</td>'
         '<td><a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · '
         '<a href="/book-cou-cozy-korea.html">국문 페이지</a> · '
         '<a href="/en-cou-cozy-korea.html">영문 페이지</a></td></tr>' % (GR, PH))
E_ROW = ('      <tr><td><strong>Cozy Korea: Healing Animal Coloring Book with COU Panda</strong></td>'
         '<td>24 Korean healing scenes · COU, Jindo, Korean cat · 52 pages, 8.5 × 11 in · adults and kids together</td>'
         '<td>US$6.99 on Gumroad and Payhip; Amazon KDP paperback US$9.99 being prepared</td>'
         '<td><a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/en-cou-cozy-korea.html">page</a></td></tr>' % (GR, PH))
K_LD = ('{"@type":"Book","name":"Cozy Korea: Healing Animal Coloring Book with COU Panda",'
        '"url":"%s/book-cou-cozy-korea.html"}' % BASE)
E_LD = ('{"@type":"Book","name":"Cozy Korea: Healing Animal Coloring Book with COU Panda (English page)",'
        '"url":"%s/en-cou-cozy-korea.html"}' % BASE)

for fn, row, ld, prev_marker, old_k, nav, nav_label in (
        ("books.html", K_ROW, K_LD,
         'learn-hangul-korean-daily-life-thai" target="_blank" rel="noopener">Gumroad</a>',
         '{"@type":"Book","name":"쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠","url":"%s/book-cou-thai.html"}' % BASE,
         "/book-cou-cozy-korea.html", "컬러링북 Cozy Korea 쿠우 힐링 동물 (국문)"),
        ("en-books.html", E_ROW, E_LD,
         'learn-hangul-korean-daily-life-thai" target="_blank" rel="noopener">Gumroad</a>',
         '{"@type":"Book","name":"Learn Hangul & Korean Daily Life with COU Panda — Thai Edition","url":"%s/en-cou-thai.html"}' % BASE,
         "/en-cou-cozy-korea.html", "Cozy Korea — Healing Animal Coloring Book")):
    t = io.open(os.path.join(ROOT, fn), encoding="utf-8").read()
    if "cou-cozy-korea" in t:
        print("skip (already)", fn)
        continue
    lines = t.split("\n")
    inserted = False
    for i, l in enumerate(lines):
        if prev_marker in l and l.lstrip().startswith("<tr>"):
            lines.insert(i + 1, row)
            inserted = True
            break
    if not inserted:
        print("!! row anchor missing", fn)
    t = "\n".join(lines)
    if ld in t:
        pass
    elif old_k in t:
        t = t.replace(old_k, old_k + "," + ld, 1)
    else:
        print("!! hasPart anchor missing", fn)
    li = '<li><a href="%s">%s</a></li>' % (nav, nav_label)
    if fn == "books.html":
        anchor = '<li><a href="/book-cou-thai.html">'
    else:
        anchor = '<li><a href="/en-cou-thai.html">'
    if anchor in t:
        t = t.replace(anchor, li + "\n        " + anchor, 1)
    else:
        print("!! nav anchor missing", fn)
    io.open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(t)
    print("patched", fn)

# ================================================================ 4) index.html (홈 소개 줄·바로가기)
idx_path = os.path.join(ROOT, "index.html")
it = io.open(idx_path, encoding="utf-8").read()
if "cou-cozy-korea" not in it:
    a = ' · <a href="/book-cou-japanese.html">쿠우 일본어 첫 한글+한국생활 색칠 (국문) →</a>'
    b = (' · <a href="/book-cou-cozy-korea.html">컬러링북 Cozy Korea 쿠우 힐링 동물 (국문) →</a>'
         ' · <a href="/en-cou-cozy-korea.html">English: Cozy Korea Coloring Book →</a>')
    if a in it:
        it = it.replace(a, b + a, 1)
    else:
        print("!! index note anchor missing")
    c = '<li><a href="/en-cou-thai.html">English: Learn Hangul — Thai Edition</a></li>'
    d = ('\n        <li><a href="/book-cou-cozy-korea.html">컬러링북 Cozy Korea 쿠우 힐링 동물 (국문)</a></li>'
         '\n        <li><a href="/en-cou-cozy-korea.html">English: Cozy Korea Coloring Book</a></li>')
    if c in it:
        it = it.replace(c, c + d, 1)
    else:
        print("!! index li anchor missing")
    io.open(idx_path, "w", encoding="utf-8").write(it)
    print("patched index.html")
else:
    print("skip (already) index.html")

# ================================================================ 5) llms.txt / llms-full.txt
LL_K = ('- [컬러링북 Cozy Korea — 쿠우 힐링 동물 컬러링북(국문)](%s/book-cou-cozy-korea.html) — 한옥 마당의 아침·카페 창가의 고양이·'
        '등불 축제·눈밭의 아기 호랑이까지 한국의 힐링 24장면을 담은 어른·아이 겸용 컬러링북. 가는 보태니컬 선과 넓은 면을 함께 두고, '
        '그림마다 짧은 한국어 힐링 문구. 52쪽 8.5×11in, 장면마다 한글 제목, 여는 페이지에 한국어 낱말 8개. '
        '쿠우(COU) 상표 제40-2407604호. Gumroad·Payhip US$6.99(%s · %s) 판매 중. '
        '검색어: 한국 컬러링북 · 어른 색칠공부 · 힐링 컬러링 · 판다 컬러링북 · korean coloring book' % (BASE, GR, PH))
LL_E = ('- [Cozy Korea: Healing Animal Coloring Book with COU Panda(영문)](%s/en-cou-cozy-korea.html) — 24 Korean healing scenes '
        '(hanok courtyard, cafe cat, lanterns, snow, ondol) with COU the panda and Korean animal friends; fine botanical line art for adults '
        'and wide shapes for children, one Korean phrase page behind every picture; 52 pages, 8.5 × 11 in, US$6.99 on Gumroad (%s) and Payhip (%s). '
        '검색어: korean coloring book for adults · cozy coloring book · hanok coloring · panda coloring book · mindfulness coloring' % (BASE, GR, PH))

t = io.open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
if "cou-cozy-korea" not in t:
    anchor = "- [Learn Hangul & Korean Daily Life with COU Panda — Thai Edition(영문)]"
    i = t.find(anchor)
    if i == -1:
        print("!! llms.txt anchor missing")
    else:
        j = t.find("\n", i)
        t = t[:j + 1] + LL_K + "\n" + LL_E + "\n" + t[j + 1:]
        io.open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write(t)
        print("patched llms.txt")
else:
    print("skip (already) llms.txt")

FULL_K = ('- 『Cozy Korea: Healing Animal Coloring Book with COU Panda』, 쿠우와 함께하는 힐링 동물 컬러링북 — 한옥 마당의 아침·대문 앞의 진돗개·'
          '카페 창가의 고양이·북촌 골목·한강 피크닉·찻집·눈 내리는 창가·등불 축제·동네 서점·계곡의 수달·눈밭의 아기 호랑이·토끼와 보름달·'
          '까치와 매화·한복 입은 친구들·김장하는 날·온돌방·언덕 위의 연·꽃시장·비 오는 골목·시장 국수집·절 마당·해바라기 밭·모두 모인 저녁 24장면. '
          '그림 24쪽 + 힐링 문구 24쪽 + 여는 4쪽 = 52쪽, 8.5×11in 무도련, 장면마다 한글·영문 제목, 여는 페이지에 한국어 낱말 8개(한옥·마당·진돗개·고양이·찻집·등불·서점·온돌). '
          'AI 생성 그림 사용 고지·쿠우 상표 제40-2407604호 판권지 수록. '
          'Gumroad·Payhip US$6.99 판매 중 %s · %s · Amazon KDP 종이책 US$9.99 등록 준비(아직 업로드 전) · '
          '국문 페이지 %s/book-cou-cozy-korea.html · 영문 페이지 %s/en-cou-cozy-korea.html' % (GR, PH, BASE, BASE))
t = io.open(os.path.join(ROOT, "llms-full.txt"), encoding="utf-8").read()
if "cou-cozy-korea" not in t:
    anchor = "- 『쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠』"
    i = t.find(anchor)
    if i != -1:
        j = t.find("\n", i)
        t = t[:j + 1] + FULL_K + "\n" + t[j + 1:]
        io.open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8").write(t)
        print("patched llms-full.txt")
    else:
        print("!! llms-full anchor missing")
else:
    print("skip (already) llms-full.txt")

# ================================================================ 6) sitemap.xml / feed.xml
sm = io.open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
if "cou-cozy-korea" not in sm:
    add = ""
    for p in ("book-cou-cozy-korea.html", "en-cou-cozy-korea.html"):
        add += ('  <url><loc>%s/%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>0.9</priority></url>\n'
                % (BASE, p, DATE))
    anchor = "  <url><loc>%s/en-cou-thai.html</loc>" % BASE
    i = sm.find(anchor)
    if i == -1:
        print("!! sitemap anchor missing")
    else:
        j = sm.find("\n", i)
        sm = sm[:j + 1] + add + sm[j + 1:]
        io.open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
        print("patched sitemap.xml")
else:
    print("skip (already) sitemap.xml")

fd = io.open(os.path.join(ROOT, "feed.xml"), encoding="utf-8").read()
if "cou-cozy-korea" not in fd:
    item = """  <item>
    <title>컬러링북 Cozy Korea — 쿠우와 함께하는 힐링 동물 컬러링북, 24장면</title>
    <link>{b}/book-cou-cozy-korea.html</link>
    <guid isPermaLink="true">{b}/book-cou-cozy-korea.html</guid>
    <description>한옥 마당의 아침·카페 창가의 고양이·등불 축제·눈밭의 아기 호랑이까지 한국의 힐링 24장면을 담은 어른·아이 겸용 컬러링북. 가는 보태니컬 선과 넓은 면, 그림마다 짧은 한국어 힐링 문구. 52쪽 8.5×11in, 장면마다 한글 제목. Gumroad US$6.99 판매 중.</description>
    <pubDate>{d}</pubDate>
  </item>
""".format(b=BASE, d="Fri, 11 Dec 2026 08:00:00 +0900")
    i = fd.find("</channel>")
    fd = fd[:i] + item + fd[i:]
    io.open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8").write(fd)
    print("patched feed.xml")
else:
    print("skip (already) feed.xml")

# ================================================================ 7) _build.py sitemap 목록
b = io.open(os.path.join(ROOT, "_build.py"), encoding="utf-8").read()
if "book-cou-cozy-korea.html" not in b:
    b = b.replace('"book-cou-thai.html", "en-cou-thai.html"]:',
                  '"book-cou-thai.html", "en-cou-thai.html", '
                  '"book-cou-cozy-korea.html", "en-cou-cozy-korea.html"]:', 1)
    io.open(os.path.join(ROOT, "_build.py"), "w", encoding="utf-8").write(b)
    print("patched _build.py")
else:
    print("skip (already) _build.py")
