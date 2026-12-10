# -*- coding: utf-8 -*-
"""40차(2026-12-10): 도서 채널 확장 반영 — 『첫눈·겨울』 국·영문 랜딩과 도서 목록(books.html) 신설.

사실 근거(2026-12-10 직접 확인):
- Gumroad 『First Snow & Winter Hangul & Coloring with COU Panda』 US$4.99
  https://gomgomhimusic.gumroad.com/l/first-snow-winter-hangul-coloring (A4 31쪽, 1.4MB PDF)
- Payhip 5종(상점 https://payhip.com/gomgomhimusic)
  · Read Korea in Color US$9.99 (110쪽) https://payhip.com/b/b3tyG
  · Cozy Korea US$6.99 (52쪽)            https://payhip.com/b/GYONv
  · K-Wave Christmas US$4.99 (31쪽)      https://payhip.com/b/5URGO
  · Cats & Dogs US$4.99 (32쪽)           https://payhip.com/b/0ZfSd
  · First Snow & Winter US$4.99          https://payhip.com/b/5p3z8
- 무료 샘플 3쪽: https://telegra.ph/Free-Korean-Winter-Coloring-Pages---COU-Panda-A4-printable-PDF-12-10
- Gumroad 『Read Korea in Color』 US$9.99 https://gomgomhimusic.gumroad.com/l/read-korea-in-color
- Gumroad 『Hanok Mornings』 US$6.99 https://gomgomhimusic.gumroad.com/l/hanok-mornings-coloring-book
- 유페이퍼 『쿠우와 함께하는 고양이·강아지 한글 + 색칠』 content/1234165 (4,900원, 2026-12-10 등록·판매신청)
금액은 책 정가만 쓰고 수리비·추정치는 쓰지 않는다.
"""
import io, json, os, re

BASE = "https://newlife0214509-ome.github.io"
ROOT = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-10"

PAYHIP = "https://payhip.com/gomgomhimusic"
PH = {
    "read": "https://payhip.com/b/b3tyG",
    "cozy": "https://payhip.com/b/GYONv",
    "kwave": "https://payhip.com/b/5URGO",
    "pets": "https://payhip.com/b/0ZfSd",
    "winter": "https://payhip.com/b/5p3z8",
}
GR = "https://gomgomhimusic.gumroad.com"
G = {
    "winter": GR + "/l/first-snow-winter-hangul-coloring",
    "read": GR + "/l/read-korea-in-color",
    "hanok": GR + "/l/hanok-mornings-coloring-book",
    "kwave": GR + "/l/kwave-christmas-hangul-coloring",
    "pets": GR + "/l/cats-dogs-learn-hangul-color-cou-panda",
    "hangul": GR + "/l/learn-hangul-color-cou-panda",
    "notebook": GR + "/l/choseol-transcription-notebook",
}
SAMPLE = "https://telegra.ph/Free-Korean-Winter-Coloring-Pages---COU-Panda-A4-printable-PDF-12-10"
SAMPLE5 = "https://files.catbox.moe/sqby0t.pdf"          # 5쪽 샘플 v2(2026-12-10, 첫눈·겨울)
BUNDLE = "https://payhip.com/b/pLjWc"  # Payhip 5권 묶음 US$19.99
KPOPANGEL = "https://www.kpopangel.com/independent-musicians/gomgomhi"
UP = {
    "kwave": "https://loveinus.upaper.kr/content/1234153",
    "pets": "https://loveinus.upaper.kr/content/1234165",
    "repair": "https://loveinus.upaper.kr/content/1233489",
    "notebook": "https://loveinus.upaper.kr/content/1233889",
}
BOOKK = "https://bookk.co.kr/bookStore/6b16740d4d859fcafaa265a8"
AMZ = {
    "choseol_k": "https://www.amazon.com/dp/B0HTKHCX8T",
    "choseol_p": "https://www.amazon.com/dp/B0HV2M4N6R",
    "tech_k": "https://www.amazon.com/dp/B0HV891G4Q",
    "tech_p": "https://www.amazon.com/dp/B0HV8KN116",
    "hanok": "https://www.amazon.com/dp/B0HV5G8HG6",
}

# ---------------------------------------------------------------- 공통 머리·꼬리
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
        <li><a href="/book-cou-winter.html">쿠우 첫눈·겨울 한글+색칠 (국문)</a></li>
        <li><a href="/en-cou-winter.html">English: First Snow &amp; Winter</a></li>
        <li><a href="/book-cou-pets.html">쿠우 고양이·강아지 한글+색칠 (국문)</a></li>
        <li><a href="/book-cou-kwave-christmas.html">쿠우 K-한류 크리스마스 한글+색칠 (국문)</a></li>
        <li><a href="/hanok-mornings.html">컬러링북 Hanok Mornings (국문)</a></li>
        <li><a href="/book-choseol.html">시집 『초설』(Choseol)</a></li>
        <li><a href="/book-iphone-repair.html">책 『아이폰 수리 엔지니어링』</a></li>
        <li><a href="/author-oh-myeongeun.html">대표 소개(오명은)</a></li>
        <li><a href="https://payhip.com/gomgomhimusic" target="_blank" rel="noopener">Payhip 스토어</a></li>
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


# ================================================================ 1) book-cou-winter.html
W_TITLE = "쿠우 첫눈·겨울 한글 + 색칠 — 겨울 낱말 20개, 하루 한 장 | 오명은"
W_DESC = ("첫눈·함박눈·고드름부터 군밤·호빵·겨울잠까지, 겨울 낱말 20개를 한 쪽에 하나씩 따라 쓰고 색칠하는 "
          "A4 31쪽 워크북. 로마자·영어 뜻·4주 계획·수료증. Gumroad·Payhip US$4.99, 표지와 3쪽 무료 공개.")
W_PATH = "book-cou-winter.html"
w_id = BASE + "/" + W_PATH + "#book-cou-winter"
w_crumb = BASE + "/" + W_PATH + "#breadcrumb"
W_FAQ = [
    ("이 책은 어떤 책인가요?",
     "겨울 낱말 20개를 하루 한 장씩 읽고, 따라 쓰고, 색칠하는 A4 31쪽 프린터블 워크북입니다. 한 면에 큰 낱말·로마자·영어 뜻·짧은 한/영 문장·따라 쓰기 두 줄·색칠 그림 하나가 들어 있고, 다섯 낱말씩 4주로 나눠 쓸 수 있게 진도 점을 찍어 두었습니다. 2026년 12월 10일 Gumroad와 Payhip에서 US$4.99로 판매를 시작했습니다."),
    ("어떤 낱말 20개가 들어 있나요?",
     "첫눈 · 함박눈 · 눈꽃 · 고드름 · 발자국 · 썰매 · 눈싸움 · 스키 · 스케이트 · 빙어 · 장갑 · 목도리 · 털모자 · 난로 · 온천 · 어묵 · 군밤 · 호빵 · 코코아 · 겨울잠입니다. 색칠 그림도 스무 장이고, 크리스마스편과 겹치는 낱말은 하나도 없습니다."),
    ("크리스마스편과 무엇이 다른가요?",
     "『K-한류 크리스마스 한글 + 색칠』은 산타·트리·떡국처럼 명절과 한류 소재를 다루고, 이 책은 첫눈·고드름·썰매·군밤처럼 겨울 자체의 장면을 다룹니다. 낱말 20개가 서로 겹치지 않아 두 권을 이어서 쓰면 겨울 동안 마흔 낱말을 만나게 됩니다."),
    ("몇 살부터 쓸 수 있나요?",
     "4~9세, 한글을 처음 시작하는 아이와 이중언어 가정에 맞췄습니다. 한 면에 낱말 하나, 따라 쓰기 두 줄이라 손에 아직 힘이 없는 아이도 하루 10분이면 한 장을 끝낼 수 있습니다."),
    ("먼저 무료로 볼 수 있나요?",
     "표지와 첫 두 낱말(첫눈·함박눈)을 3쪽으로 공개했습니다. 가입이나 이메일 없이 인쇄할 수 있습니다 — https://telegra.ph/Free-Korean-Winter-Coloring-Pages---COU-Panda-A4-printable-PDF-12-10"),
    ("어디서 사고, 얼마인가요?",
     "Gumroad US$4.99(https://gomgomhimusic.gumroad.com/l/first-snow-winter-hangul-coloring)와 Payhip US$4.99(https://payhip.com/b/5p3z8)에서 판매 중입니다. 결제하면 바로 내려받고, 한 번 사면 우리 아이·우리 학급에서는 필요한 만큼 인쇄해 쓸 수 있습니다. 가격은 판매처 정책에 따라 바뀔 수 있습니다(확인일 2026-12-10)."),
    ("인쇄해서 학급에서 써도 되나요?",
     "됩니다. A4 PDF라 집 프린터로 뽑고, US Letter로 인쇄할 때는 '페이지에 맞추기'를 고르면 됩니다. 학급·형제끼리 나눠 쓰는 것은 괜찮지만, 파일을 다시 팔거나 자기 작품으로 올리는 것은 안 됩니다."),
]
W_GRAPH = ORG_BIZ_SITE + [
    webpage(W_PATH, W_TITLE, "ko", w_id, w_crumb),
    {"@type": "Book", "@id": w_id,
     "name": "쿠우와 함께하는 첫눈·겨울 한글 + 색칠",
     "alternateName": ["First Snow & Winter Hangul & Coloring with COU Panda", "쿠우 겨울 한글 워크북"],
     "author": {"@id": BASE + "/#person"}, "inLanguage": "ko", "bookFormat": "EBook",
     "numberOfPages": 31, "image": BASE + "/assets/cou-winter-cover.jpg",
     "url": BASE + "/" + W_PATH, "datePublished": DATE,
     "publisher": {"@type": "Organization", "name": "Slow Korea Learning"},
     "genre": ["한글 학습", "색칠공부", "겨울"], "audience": {"@type": "PeopleAudience", "suggestedMinAge": 4, "suggestedMaxAge": 9},
     "about": "겨울 낱말 20개를 한 쪽에 하나씩 따라 쓰고 색칠하는 A4 31쪽 프린터블 워크북",
     "isPartOf": {"@type": "BookSeries", "name": "쿠우(COU)와 함께하는 한글"},
     "offers": [
         {"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
          "availability": "https://schema.org/InStock", "url": G["winter"],
          "seller": {"@type": "Organization", "name": "Gumroad"}},
         {"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
          "availability": "https://schema.org/InStock", "url": PH["winter"],
          "seller": {"@type": "Organization", "name": "Payhip"}},
     ]},
    faq(BASE + "/" + W_PATH + "#faq", "ko", W_FAQ),
    crumbs(W_PATH, [("홈", BASE + "/"), ("책", BASE + "/books.html"),
                    ("쿠우 첫눈·겨울 한글 + 색칠", BASE + "/" + W_PATH)], w_crumb),
]

w_body = """
<div class="wrap breadcrumb"><a href="/">홈</a> › <a href="/books.html">책</a> › <span>쿠우 첫눈·겨울 한글 + 색칠</span></div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="/assets/cou-winter-cover.jpg" width="1200" height="1200" alt="쿠우와 함께하는 첫눈·겨울 한글 + 색칠 표지 — 빨간 모자와 목도리를 한 판다 쿠우와 첫눈" fetchpriority="high">
      <figcaption>표지 · <em>쿠우와 함께하는 첫눈·겨울 한글 + 색칠</em> — 오명은(곰곰히)</figcaption>
    </figure>
    <div>
      <h1>쿠우와 함께하는 첫눈·겨울 한글 + 색칠 — 겨울 낱말 20개, 하루 한 장</h1>
      <p class="lead">첫눈 오는 날부터 겨울이 끝날 때까지, <strong>하루 한 장</strong>이면 됩니다.
      처마 끝 고드름, 언덕 위 썰매, 종이봉투에 담긴 따뜻한 군밤, 온천에서 오르는 김이 한 쪽에 하나씩 들어 있습니다.
      큰 낱말 하나, 로마자와 영어 뜻, 짧은 한국어·영어 문장, 따라 쓰기 두 줄, 그리고 쿠우와 함께 색칠하는 그림 한 장.
      A4 <strong>31쪽</strong>.</p>
      <p>다섯 낱말씩 <strong>4주</strong>로 나눠 놓아 오늘 몇 장째인지 아이가 스스로 압니다.
      스무 칸 진도 점, 첫눈 편지 쓰기, 수료증, 받침 설명이 붙은 겨울 낱말 사전까지 들어 있습니다.
      지은이는 시인 <strong>오명은</strong>(필명 곰곰히)입니다.</p>
      <ul class="info-list">
        <li><b>제목</b><span>쿠우와 함께하는 첫눈·겨울 한글 + 색칠</span></li>
        <li><b>부제</b><span>첫눈부터 겨울잠까지, 겨울 낱말 20개를 하루 한 장 20일에</span></li>
        <li><b>지은이</b><span>오명은 (Myeongeun Oh)</span></li>
        <li><b>시리즈</b><span>쿠우(COU)와 함께하는 한글 · 시즌편 2탄 (크리스마스편 다음)</span></li>
        <li><b>수록</b><span>겨울 낱말 20개 · 색칠 그림 20장 · 4주 계획 · 첫눈 편지 · 수료증 · 낱말 사전</span></li>
        <li><b>판형</b><span>A4(210 × 297mm) · 31쪽 · PDF · 흑백 선화 · 표지 컬러</span></li>
        <li><b>대상</b><span>4~9세 · 한글을 처음 시작하는 아이 · 이중언어 가정 · 한국어 교사</span></li>
        <li><b>형식</b><span>PDF 내려받기(인쇄용) · DRM 미적용</span></li>
        <li><b>출간</b><span>2026년 12월 10일 · Gumroad · Payhip (국문 유페이퍼판은 준비 중)</span></li>
        <li><b>구매</b><span><a href="{g}" target="_blank" rel="noopener">Gumroad US$4.99</a> · <a href="{p}" target="_blank" rel="noopener">Payhip US$4.99</a></span></li>
        <li><b>무료 샘플</b><span><a href="{s}" target="_blank" rel="noopener">표지 + 첫눈·함박눈 3쪽 인쇄용 PDF</a> (가입 없음)</span></li>
        <li><b>분류</b><span>유아·아동 › 한글 학습 · 색칠공부 · 겨울 / 해외: Korean alphabet workbook</span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>English</b> — 영문 소개 페이지는
      <a href="/en-cou-winter.html"><span lang="en">en-cou-winter.html</span></a>에 있습니다.
      같은 시리즈: <a href="/book-cou-kwave-christmas.html">K-한류 크리스마스 한글 + 색칠</a> ·
      <a href="/book-cou-pets.html">고양이·강아지 한글 + 색칠</a> ·
      <a href="{h}" target="_blank" rel="noopener">한글 쓰기 + 색칠</a>.</p>
    </div>
  </div>

  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:0 0 26px;background:#fff">
    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">겨울은 아이가 가장 좋아하는 계절입니다. 그 계절에 한글을 얹었습니다.</p>
    <p style="margin:0 0 4px;color:#334155">창밖에 첫눈이 내리고, 처마 끝에 고드름이 달리고, 군밤에서 김이 오릅니다.
    아이가 이미 본 장면이라 낱말이 낯설지 않고, 색칠하면서 그 낱말을 한 번 더 씁니다.
    사기 전에 표지와 세 쪽을 먼저 인쇄해 보세요.</p>
    <div class="btnrow" style="margin:14px 0 0">
      <a class="btn primary" href="{g}" target="_blank" rel="noopener">Gumroad · US$4.99</a>
      <a class="btn ghost" href="{p}" target="_blank" rel="noopener">Payhip · US$4.99</a>
      <a class="btn ghost" href="{s}" target="_blank" rel="noopener">무료 3쪽 먼저 인쇄</a>
    </div>
  </div>

  <h2>한 면에 무엇이 들어 있나</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>구성</th><th>실제로 쓸 때의 뜻</th></tr></thead>
    <tbody>
      <tr><td>겨울 낱말 20개, 한 면에 하나</td><td>첫눈 · 함박눈 · 눈꽃 · 고드름 · 발자국 · 썰매 · 눈싸움 · 스키 · 스케이트 · 빙어 · 장갑 · 목도리 · 털모자 · 난로 · 온천 · 어묵 · 군밤 · 호빵 · 코코아 · 겨울잠.</td></tr>
      <tr><td>큰 낱말 + 로마자 + 영어 뜻</td><td>읽지 못해도 소리 낼 수 있고, 부모가 한국어를 못 읽어도 뜻을 알 수 있습니다.</td></tr>
      <tr><td>한국어·영어 짧은 문장</td><td>낱말이 문장 안에서 어떻게 쓰이는지 한 줄로 보여 줍니다.</td></tr>
      <tr><td>따라 쓰기 두 줄</td><td>회색 글자를 덮어 쓰고, 옆 줄은 혼자 씁니다. 31쪽이라 손이 지치지 않습니다.</td></tr>
      <tr><td>색칠 그림 20장</td><td>굵고 깔끔한 흑백 선화입니다. 인쇄해도 선이 뭉개지지 않습니다.</td></tr>
      <tr><td>4주 계획과 진도 점</td><td>다섯 낱말씩 한 주. 오늘 몇 장째인지 아이가 스스로 압니다.</td></tr>
      <tr><td>첫눈 편지 · 수료증 · 낱말 사전</td><td>배운 낱말로 편지를 쓰고, 스무 장을 채우면 이름을 씁니다. 받침 설명도 붙였습니다.</td></tr>
    </tbody>
  </table></div>
  <img src="/assets/cou-winter-preview.jpg" width="1400" height="1313" loading="lazy" alt="책 안쪽 미리보기 — 큰 낱말, 따라 쓰기 줄, 쿠우 색칠 그림" style="max-width:100%;height:auto;border:1px solid #e2e8f0;border-radius:12px;margin:14px 0 0">

  <h2>4주 계획 — 이렇게 나눠 놓았습니다</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>주</th><th>주제</th><th>낱말</th></tr></thead>
    <tbody>
      <tr><td>1주</td><td>첫눈이 왔어요</td><td>첫눈 · 함박눈 · 눈꽃 · 고드름 · 발자국</td></tr>
      <tr><td>2주</td><td>신나는 겨울 놀이</td><td>썰매 · 눈싸움 · 스키 · 스케이트 · 빙어</td></tr>
      <tr><td>3주</td><td>따뜻해지는 겨울</td><td>장갑 · 목도리 · 털모자 · 난로 · 온천</td></tr>
      <tr><td>4주</td><td>겨울 맛과 쉼</td><td>어묵 · 군밤 · 호빵 · 코코아 · 겨울잠</td></tr>
    </tbody>
  </table></div>

  <h2>사기 전에 세 쪽을 먼저 인쇄해 보세요</h2>
  <p>표지와 첫 두 낱말(<strong>첫눈</strong>·<strong>함박눈</strong>)을 그대로 공개했습니다. 책에 인쇄된 것과 같은 쪽입니다.
  가입도, 이메일도 필요 없습니다 — <a href="{s}" target="_blank" rel="noopener">무료 3쪽 PDF 페이지 열기</a>.
  아이가 앉아서 한 장을 끝내는지 보면 살지 말지가 바로 정해집니다.</p>

  <h2>누가 만들었나</h2>
  <p>오명은은 충남 아산시 배방읍에서 <a href="/">픽스유 천안 아이폰수리점</a>을 운영하는 기술자이자,
  밤마다 시를 쓰는 시인입니다. 시집 <a href="/book-choseol.html">『초설』</a>, 기술서
  <a href="/book-iphone-repair.html">『아이폰 수리 엔지니어링』</a>, 컬러링북
  <a href="/hanok-mornings.html">Hanok Mornings</a>를 냈고, 상표권(제40-2407604호)을 가진 판다 캐릭터 쿠우(COU)로
  아이들의 첫 한글 책을 만들고 있습니다. 이 책의 모든 그림은 이 책을 위해 새로 그렸고, 다른 회사의 캐릭터나 상표는 들어 있지 않습니다.</p>

  <h2>같은 시리즈 — 쿠우(COU)와 함께하는 한글</h2>
  <div class="grid">
    <div class="card">
      <h3><a href="/book-cou-kwave-christmas.html">2탄 · K-한류 크리스마스 한글 + 색칠</a></h3>
      <p>겨울 낱말 20개, 하루 한 장 20일. 31쪽. 국문 PDF 4,900원(유페이퍼) · English printable US$4.99.</p>
    </div>
    <div class="card">
      <h3><a href="/book-cou-pets.html">3탄 · 고양이·강아지 한글 + 색칠</a></h3>
      <p>고양이 10 · 강아지 10, 스무 낱말. 32쪽. English printable US$4.99 · 국문 유페이퍼판 준비 중.</p>
    </div>
    <div class="card">
      <h3><a href="{h}" target="_blank" rel="noopener">1탄 · 한글 쓰기 + 색칠</a></h3>
      <p>자음·모음을 획순대로 쓰고 색칠하는 100쪽. English printable US$4.99 (Gumroad).</p>
    </div>
  </div>

  <h2>어디서 사고, 얼마인가</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th>판매처</th><th>판본</th><th>가격</th><th>링크</th></tr></thead>
    <tbody>
      <tr><td>Gumroad</td><td>영문·출력용 PDF · A4 31쪽 · 1.4MB</td><td>US$4.99</td><td><a href="{g}" target="_blank" rel="noopener">first-snow-winter-hangul-coloring</a></td></tr>
      <tr><td>Payhip</td><td>영문·출력용 PDF · A4 31쪽</td><td>US$4.99</td><td><a href="{p}" target="_blank" rel="noopener">payhip.com/b/5p3z8</a></td></tr>
      <tr><td>유페이퍼</td><td>국문 PDF · A4 31쪽</td><td>등록 준비 중</td><td><span style="color:var(--muted)">열리면 이 표에 링크를 넣습니다</span></td></tr>
    </tbody>
  </table></div>
  <p style="margin-top:10px;color:#475569">같은 책을 <a href="https://payhip.com/gomgomhimusic" target="_blank" rel="noopener">Payhip 상점</a>과
  <a href="https://gomgomhimusic.gumroad.com" target="_blank" rel="noopener">Gumroad 상점</a>에서 팝니다.
  도서 전체 목록은 <a href="/books.html">책 목록</a>에 있습니다.</p>

  <h2>자주 묻는 질문</h2>
{faq}

  <p style="margin-top:26px;color:#475569">이 페이지는 워크북 <span>『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』</span>의 국문 소개 페이지입니다.
  가격과 판매 상태는 확인일(2026-12-10) 이후 달라질 수 있고, 실제 값은 판매처의 표시를 따릅니다.
  문의는 <a href="tel:+821082228289">010-8222-8289</a> 또는
  <a href="https://blog.naver.com/loveinfixu" target="_blank" rel="noopener">네이버 블로그</a>로 주세요.</p>
</article>
</main>
""".format(g=G["winter"], p=PH["winter"], s=SAMPLE, h=G["hangul"], faq=details_html(W_FAQ))

write(W_PATH, head(W_TITLE, W_DESC, W_PATH, "ko",
                  {"ko": BASE + "/" + W_PATH, "en": BASE + "/en-cou-winter.html",
                   "x-default": BASE + "/" + W_PATH}, "ko_KR", "cou-winter-cover.jpg", 1200, 1200,
                  "쿠우와 함께하는 첫눈·겨울 한글 + 색칠 표지 — 판다 쿠우와 겨울 풍경", W_GRAPH)
      + "<body>\n" + HEADER + "\n<main id=\"main\">\n" + w_body + FOOTER)

# ================================================================ 2) en-cou-winter.html
EW_TITLE = "First Snow & Winter Hangul & Coloring with COU Panda | 31-Page Korean Workbook"
EW_DESC = ("A printable Korean winter workbook: 20 winter words, romanization and English on every page, "
           "two tracing rows and 20 coloring pictures. A4 31 pages, ages 4–9. US$4.99 on Gumroad and Payhip; "
           "cover and three pages free.")
EW_PATH = "en-cou-winter.html"
ew_id = BASE + "/" + EW_PATH + "#book-cou-winter-en"
ew_crumb = BASE + "/" + EW_PATH + "#breadcrumb"
EW_FAQ = [
    ("What is inside the book?",
     "Twenty Korean winter words, one page each: first snow, big soft snow, frost flower, icicle, footprints, sled, snowball fight, ski, ice skate, smelt fishing, gloves, scarf, winter hat, stove, hot spring, fish cake, roasted chestnuts, steamed bun, cocoa and winter sleep. Every page has the word in large hangul, its romanization, its English meaning, one short sentence in both languages, two rows to trace and one bold black-and-white picture of COU to color."),
    ("What age is it for?",
     "Ages 4 to 9, first-time Hangul learners, bilingual families and weekend Korean school classes. One word a page and two tracing rows mean a child can finish a page in about ten minutes."),
    ("Can we see it before buying?",
     "Yes. The cover and the first two words (첫눈 first snow, 함박눈 big soft snow) are published as a free three-page PDF, printed exactly as they appear in the book, with no sign-up and no email: https://telegra.ph/Free-Korean-Winter-Coloring-Pages---COU-Panda-A4-printable-PDF-12-10"),
    ("Where can I buy it and how much is it?",
     "It is US$4.99 on Gumroad (https://gomgomhimusic.gumroad.com/l/first-snow-winter-hangul-coloring) and US$4.99 on Payhip (https://payhip.com/b/5p3z8). The download is instant and you may reprint it for your own children or your class. Prices follow each store and can change (checked 10 December 2026)."),
    ("How is it different from the Christmas workbook?",
     "The K-Wave Christmas workbook uses holiday and K-culture words — Santa, a tree, rice-cake soup. This one uses the winter itself: first snow, icicles, a sled, roasted chestnuts, a hot spring. None of the twenty words repeat, so a child who uses both meets forty words over one winter."),
    ("What format is the file?",
     "A PDF laid out for A4 (210 × 297 mm), 31 pages, print at 100% or choose 'fit to page' for US Letter. Black-and-white line art on every page, colour cover. No DRM."),
    ("Who made the pictures?",
     "Every drawing was made for this book; no third-party character, logo or trademark appears in it. The COU panda is the author's registered Korean trademark (no. 40-2407604). Illustrations were made with AI image tools and reviewed page by page."),
]
EW_GRAPH = ORG_BIZ_SITE + [
    webpage(EW_PATH, EW_TITLE, "en", ew_id, ew_crumb),
    {"@type": "Book", "@id": ew_id,
     "name": "First Snow & Winter Hangul & Coloring with COU Panda",
     "alternateName": ["Korean Winter Workbook for Kids", "Learn Hangul with COU · Winter"],
     "author": {"@id": BASE + "/#person"}, "inLanguage": "en", "bookFormat": "EBook",
     "numberOfPages": 31, "image": BASE + "/assets/cou-winter-cover.jpg",
     "url": BASE + "/" + EW_PATH, "datePublished": DATE,
     "publisher": {"@type": "Organization", "name": "Slow Korea Learning"},
     "genre": ["Korean language learning", "Coloring books", "Winter"],
     "audience": {"@type": "PeopleAudience", "suggestedMinAge": 4, "suggestedMaxAge": 9},
     "about": "Twenty Korean winter words, one page a day: read, trace, color. A4 printable PDF, 31 pages.",
     "isPartOf": {"@type": "BookSeries", "name": "Learn Hangul with COU Panda"},
     "offers": [
         {"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
          "availability": "https://schema.org/InStock", "url": G["winter"],
          "seller": {"@type": "Organization", "name": "Gumroad"}},
         {"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
          "availability": "https://schema.org/InStock", "url": PH["winter"],
          "seller": {"@type": "Organization", "name": "Payhip"}},
     ]},
    faq(BASE + "/" + EW_PATH + "#faq", "en", EW_FAQ),
    crumbs(EW_PATH, [("Home", BASE + "/"), ("Books", BASE + "/en-books.html"),
                     ("First Snow & Winter", BASE + "/" + EW_PATH)], ew_crumb),
]

ew_body = """
<div class="wrap breadcrumb"><a href="/">Home</a> › <a href="/en-books.html">Books</a> › <span>First Snow &amp; Winter</span></div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="/assets/cou-winter-cover.jpg" width="1200" height="1200" alt="Cover of First Snow &amp; Winter Hangul &amp; Coloring with COU Panda" fetchpriority="high">
      <figcaption>Cover · <em>First Snow &amp; Winter Hangul &amp; Coloring with COU Panda</em> — Myeongeun Oh</figcaption>
    </figure>
    <div>
      <h1>First Snow &amp; Winter Hangul &amp; Coloring with COU Panda</h1>
      <p class="lead">From the first snow to the last: twenty Korean winter words your child can
      <strong>read, trace and color</strong>. Icicles on the eaves, sleds on the hill, roasted chestnuts warm in a paper bag,
      steam rising from a hot spring — one word on every page, with its romanization, its English meaning,
      a short sentence in both languages, two rows to trace and one bold picture to color. A4 <strong>31 pages</strong>.</p>
      <p>Five words a week for <strong>four weeks</strong>, with a progress dot on every page and a four-week plan at the front.
      Bonus pages: a first-snow letter to write and color, a certificate of completion, and a winter word list
      with a note on final consonants. Written and drawn by <strong>Myeongeun Oh</strong>, a poet and repair-shop owner in Asan, Korea.</p>
      <ul class="info-list">
        <li><b>Title</b><span>First Snow &amp; Winter Hangul &amp; Coloring with COU Panda</span></li>
        <li><b>Subtitle</b><span>20 winter Korean words, one page a day — read it, trace it, color it</span></li>
        <li><b>Author</b><span>Myeongeun Oh (오명은)</span></li>
        <li><b>Series</b><span>Learn Hangul with COU Panda · Winter (after the K-Wave Christmas workbook)</span></li>
        <li><b>Inside</b><span>20 winter words · 20 coloring pages · a four-week plan · first-snow letter · certificate · word list</span></li>
        <li><b>Format</b><span>A4 (210 × 297 mm) · 31 pages · PDF · black-and-white line art · colour cover</span></li>
        <li><b>For</b><span>Ages 4–9 · first-time Hangul learners · bilingual families · Korean school classes</span></li>
        <li><b>Delivery</b><span>Instant PDF download, no DRM, reprint for your own family or class</span></li>
        <li><b>Published</b><span>10 December 2026 · Gumroad · Payhip</span></li>
        <li><b>Buy</b><span><a href="{g}" target="_blank" rel="noopener">Gumroad US$4.99</a> · <a href="{p}" target="_blank" rel="noopener">Payhip US$4.99</a></span></li>
        <li><b>Free sample</b><span><a href="{s}" target="_blank" rel="noopener">Cover + two words, 3-page PDF</a> (no sign-up)</span></li>
        <!--KO-->
        <li><b>한국어</b><span><a href="/book-cou-winter.html">국문 소개 페이지</a> · 낱말 20개 · A4 31쪽 · Gumroad·Payhip US$4.99</span></li>
      </ul>
    </div>
  </div>

  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:0 0 26px;background:#fff">
    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">Winter is the season a child already loves. This book puts Hangul on it.</p>
    <p style="margin:0 0 4px;color:#334155">The first snow outside the window, an icicle at the edge of the roof, steam from roasted chestnuts.
    The child has seen these scenes already, so the word is not strange — and while coloring, the word is written once more.
    Print the free three pages first and see how the page goes.</p>
    <div class="btnrow" style="margin:14px 0 0">
      <a class="btn primary" href="{g}" target="_blank" rel="noopener">Gumroad · US$4.99</a>
      <a class="btn ghost" href="{p}" target="_blank" rel="noopener">Payhip · US$4.99</a>
      <a class="btn ghost" href="{s}" target="_blank" rel="noopener">Free 3 pages</a>
    </div>
  </div>

  <h2>What is on a page</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>Element</th><th>What it does</th></tr></thead>
    <tbody>
      <tr><td>20 winter words, one a page</td><td>first snow · big soft snow · frost flower · icicle · footprints · sled · snowball fight · ski · ice skate · smelt fishing · gloves · scarf · winter hat · stove · hot spring · fish cake · roasted chestnuts · steamed bun · cocoa · winter sleep</td></tr>
      <tr><td>Large hangul + romanization + English</td><td>The child can say it before reading it; a parent who does not read Korean still knows the meaning.</td></tr>
      <tr><td>One short sentence in both languages</td><td>Shows how the word is used, in a line a beginner can finish.</td></tr>
      <tr><td>Two tracing rows</td><td>Trace over the grey letters on the first row, write alone on the second.</td></tr>
      <tr><td>20 coloring pictures</td><td>Thick, even black-and-white lines that survive a home printer and crayons.</td></tr>
      <tr><td>Four-week plan and progress dots</td><td>Five words a week; the child can see which page today is.</td></tr>
      <tr><td>Letter, certificate, word list</td><td>Ends with a first-snow letter, a certificate for twenty pages and a word list with final-consonant notes.</td></tr>
    </tbody>
  </table></div>
  <img src="/assets/cou-winter-preview.jpg" width="1400" height="1313" loading="lazy" alt="Inside pages — the word in large hangul, tracing rows and a COU coloring picture" style="max-width:100%;height:auto;border:1px solid #e2e8f0;border-radius:12px;margin:14px 0 0">

  <h2>The four-week plan</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>Week</th><th>Theme</th><th>Words</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>The first snow came</td><td>first snow · big soft snow · frost flower · icicle · footprints</td></tr>
      <tr><td>2</td><td>Winter play</td><td>sled · snowball fight · ski · ice skate · smelt fishing</td></tr>
      <tr><td>3</td><td>Getting warm</td><td>gloves · scarf · winter hat · stove · hot spring</td></tr>
      <tr><td>4</td><td>Winter food and rest</td><td>fish cake · roasted chestnuts · steamed bun · cocoa · winter sleep</td></tr>
    </tbody>
  </table></div>

  <h2>See three pages before you buy</h2>
  <p>The cover and the first two words (<strong>첫눈</strong> first snow, <strong>함박눈</strong> big soft snow) are published
  as they are printed in the book, with no sign-up and no email address —
  <a href="{s}" target="_blank" rel="noopener">open the free 3-page PDF page</a>.
  If the child sits down and finishes one page, the decision is made.</p>

  <h2>Who made it</h2>
  <p>Myeongeun Oh runs <a href="/">FIX U</a>, an iPhone repair shop in Baebang, Asan, Korea, and writes poetry at night.
  He has published the poetry collection <a href="/en-choseol.html">CHOSEOL: The First Snow</a>, the repair book
  <a href="/en-iphone-repair.html">iPhone Repair Engineering</a> and the colouring book
  <a href="/en-hanok-mornings.html">Hanok Mornings</a>, and makes first-Hangul books with COU, his registered panda character
  (Korean trademark no. 40-2407604). Every drawing here was made for this book.</p>

  <h2>Also in this series</h2>
  <div class="grid">
    <div class="card">
      <h3><a href="/en-cou-kwave-christmas.html">K-Wave Christmas Hangul &amp; Coloring</a></h3>
      <p>Twenty Korean winter-holiday words, one page a day. 31 pages, US$4.99 printable PDF.</p>
    </div>
    <div class="card">
      <h3><a href="/en-cou-pets.html">Cats &amp; Dogs — Learn Hangul &amp; Color</a></h3>
      <p>Twenty cat and dog words, syllable cards, 20 coloring pages. 32 pages, US$4.99.</p>
    </div>
    <div class="card">
      <h3><a href="{h}" target="_blank" rel="noopener">Learn Hangul &amp; Color — 100 pages</a></h3>
      <p>Consonants and vowels in stroke order, with a coloring page for each. US$4.99 on Gumroad.</p>
    </div>
  </div>

  <h2>Where to buy</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>Store</th><th>Edition</th><th>Price</th><th>Link</th></tr></thead>
    <tbody>
      <tr><td>Gumroad</td><td>Printable PDF, A4 31 pages, 1.4 MB</td><td>US$4.99</td><td><a href="{g}" target="_blank" rel="noopener">first-snow-winter-hangul-coloring</a></td></tr>
      <tr><td>Payhip</td><td>Printable PDF, A4 31 pages</td><td>US$4.99</td><td><a href="{p}" target="_blank" rel="noopener">payhip.com/b/5p3z8</a></td></tr>
    </tbody>
  </table></div>
  <p style="margin-top:10px;color:#475569">All of the author's books on the
  <a href="https://payhip.com/gomgomhimusic" target="_blank" rel="noopener">Payhip store</a> and the
  <a href="https://gomgomhimusic.gumroad.com" target="_blank" rel="noopener">Gumroad store</a>, or in the
  <a href="/en-books.html">book list</a>.</p>

  <h2>Frequently asked</h2>
{faq}

  <p style="margin-top:26px;color:#475569">This is the English page for the workbook <span>First Snow &amp; Winter Hangul &amp; Coloring with COU Panda</span>.
  Prices and availability follow each store and were checked on 10 December 2026.
  Questions: <a href="tel:+821082228289">+82 10-8222-8289</a> or the
  <a href="https://blog.naver.com/loveinfixu" target="_blank" rel="noopener">Naver blog</a>.</p>
</article>
</main>
""".format(g=G["winter"], p=PH["winter"], s=SAMPLE, h=G["hangul"], faq=details_html(EW_FAQ))
ew_body = ew_body.replace("        <!--KO-->\n", "")

write(EW_PATH, head(EW_TITLE, EW_DESC, EW_PATH, "en",
                    {"en": BASE + "/" + EW_PATH, "ko": BASE + "/book-cou-winter.html",
                     "x-default": BASE + "/book-cou-winter.html"}, "en_US", "cou-winter-cover.jpg", 1200, 1200,
                    "Cover of First Snow & Winter Hangul & Coloring with COU Panda", EW_GRAPH)
      + "<body>\n" + HEADER + "\n<main id=\"main\">\n" + ew_body + FOOTER)

# ================================================================ 3) books.html (국문 도서 목록)
B_TITLE = "책 목록 — 시집·기술서·컬러링북·한글 워크북 | 오명은(곰곰히)"
B_DESC = ("오명은(곰곰히)이 낸 책 전체 목록 — 시집 『초설』, 기술서 『아이폰 수리 엔지니어링』, 컬러링북 Hanok Mornings, "
          "Read Korea in Color, Cozy Korea, 쿠우 한글+색칠 3종, 초설 필사 노트. 판매처(Payhip·Gumroad·유페이퍼·부크크·아마존)와 가격, "
          "국문·영문 페이지 링크를 한 장에 정리했습니다.")
B_PATH = "books.html"
b_crumb = BASE + "/" + B_PATH + "#breadcrumb"
B_FAQ = [
    ("책을 어디서 살 수 있나요?",
     "나라와 형식에 따라 다릅니다. 해외 독자를 위한 영문·출력용 PDF는 Payhip 상점(https://payhip.com/gomgomhimusic)과 Gumroad 상점(https://gomgomhimusic.gumroad.com)에서 US$4.99~US$9.99에 팝니다. 국문 전자책은 유페이퍼(4,900원·3,900원·9,900원), 국문 종이책은 부크크 서점(27,000원), 영문 종이책과 전자책은 아마존 KDP에서 팝니다. 이 페이지의 표에 책마다 실제 링크를 적어 두었습니다."),
    ("전자책과 종이책은 무엇이 다른가요?",
     "전자책은 결제하면 바로 내려받는 PDF·EPUB이라 기다림이 없고, 인쇄용 PDF는 집 프린터로 필요한 만큼 뽑을 수 있습니다. 종이책은 부크크·아마존의 주문 제작(POD) 방식이라 영업일 2~8일이 걸리지만, 손에 쥐고 넘길 수 있습니다."),
    ("국문판과 영문판은 같은 책인가요?",
     "같은 글과 그림을 언어만 바꾼 판본입니다. 시집 『초설』과 CHOSEOL: The First Snow, 기술서 『아이폰 수리 엔지니어링』과 iPhone Repair Engineering이 그렇습니다. 컬러링북과 쿠우 한글 워크북은 그림이 같고, 안내 문장이 국문·영문으로 함께 들어 있습니다."),
    ("해외 배송이 되나요?",
     "종이책은 아마존이 해당 국가로 배송합니다(미국·영국·독일·프랑스·이탈리아·스페인·네덜란드·일본·캐나다 등). 배송이 어려운 지역은 PDF판을 사서 현지에서 인쇄하는 편이 빠릅니다."),
    ("가격은 왜 판매처마다 다른가요?",
     "플랫폼마다 통화와 수수료, 세금 처리 방식이 다르기 때문입니다. 표시된 값은 확인일(2026-12-10)의 판매처 표시이고, 실제 결제 금액은 각 판매처의 결제 화면을 따릅니다."),
    ("작가의 다른 글은 어디서 볼 수 있나요?",
     "인물 페이지(/author-oh-myeongeun.html)에 약력과 공식 채널을 모아 두었습니다. 매장 이야기는 네이버 블로그(https://blog.naver.com/loveinfixu), 시와 일상은 쓰레드(@5loveinus)에 씁니다."),
]
B_GRAPH = ORG_BIZ_SITE + [
    webpage(B_PATH, B_TITLE, "ko", BASE + "/" + B_PATH + "#collection", b_crumb),
    {"@type": "CollectionPage", "@id": BASE + "/" + B_PATH + "#collection",
     "name": "책 목록 — 오명은(곰곰히)", "inLanguage": "ko",
     "url": BASE + "/" + B_PATH, "isPartOf": {"@id": BASE + "/#website"},
     "author": {"@id": BASE + "/#person"},
     "about": "오명은(곰곰히)의 시집·기술서·컬러링북·한글 워크북 목록과 판매처",
     "hasPart": [{"@type": "Book", "name": n, "url": u} for n, u in [
         ("초설", BASE + "/book-choseol.html"), ("CHOSEOL: The First Snow", BASE + "/en-choseol.html"),
         ("아이폰 수리 엔지니어링", BASE + "/book-iphone-repair.html"),
         ("iPhone Repair Engineering", BASE + "/en-iphone-repair.html"),
         ("Hanok Mornings", BASE + "/hanok-mornings.html"),
         ("쿠우와 함께하는 첫눈·겨울 한글 + 색칠", BASE + "/book-cou-winter.html"),
         ("쿠우와 함께하는 K-한류 크리스마스 한글 + 색칠", BASE + "/book-cou-kwave-christmas.html"),
         ("쿠우와 함께하는 고양이·강아지 한글 + 색칠", BASE + "/book-cou-pets.html")]]},
    faq(BASE + "/" + B_PATH + "#faq", "ko", B_FAQ),
    crumbs(B_PATH, [("홈", BASE + "/"), ("책 목록", BASE + "/" + B_PATH)], b_crumb),
]
# CollectionPage의 author는 최상위 노드로 두면 안 되므로 WebPage 노드에만 둔다
for _n in B_GRAPH:
    if isinstance(_n, dict) and _n.get("@type") == "CollectionPage":
        _n.pop("author", None)

B_ROWS = [
    ("시집 『초설』", "자작시 132편 · 6부 · 종이책 160쪽",
     "부크크 종이책 15,000원(심사 중) · 유페이퍼 전자책 6,500원(승인 대기)",
     '<a href="/book-choseol.html">국문 페이지</a> · <a href="/en-choseol.html">영문판</a>'),
    ("CHOSEOL: The First Snow", "위 시집의 영문판 · 172쪽 · 옮긴이 Gomgomhi",
     "Kindle $2.99 · Paperback $9.99 (아마존)",
     '<a href="%s" target="_blank" rel="noopener">Kindle</a> · <a href="%s" target="_blank" rel="noopener">Paperback</a> · <a href="/en-choseol.html">영문 페이지</a>' % (AMZ["choseol_k"], AMZ["choseol_p"])),
    ("『아이폰 수리 엔지니어링』", "6부 25장 · A5 308쪽 · 도해 50컷 · ISBN 979-11-12-39421-7",
     "전자책 9,900원(유페이퍼) · 종이책 27,000원(부크크)",
     '<a href="%s" target="_blank" rel="noopener">유페이퍼</a> · <a href="%s" target="_blank" rel="noopener">부크크 서점</a> · <a href="/book-iphone-repair.html">국문 페이지</a>' % (UP["repair"], BOOKK)),
    ("iPhone Repair Engineering", "위 기술서의 영문판 · 25장 250쪽 · ISBN 979-8-14935-557-0",
     "Kindle $9.99 · Paperback $24.99 (아마존)",
     '<a href="%s" target="_blank" rel="noopener">Kindle</a> · <a href="%s" target="_blank" rel="noopener">Paperback</a> · <a href="/en-iphone-repair.html">영문 페이지</a>' % (AMZ["tech_k"], AMZ["tech_p"])),
    ("Hanok Mornings", "컬러링북 · 한옥 골목 48장 · 108쪽 · 페이지마다 한국어 단어 하나",
     "아마존 Paperback US$9.99 · Gumroad 인쇄용 PDF US$6.99",
     '<a href="%s" target="_blank" rel="noopener">아마존</a> · <a href="%s" target="_blank" rel="noopener">Gumroad PDF</a> · <a href="/hanok-mornings.html">국문 페이지</a> · <a href="/en-hanok-mornings.html">영문</a>' % (AMZ["hanok"], G["hanok"])),
    ("Read Korea in Color", "그림사전 컬러링북 · 장면 50 · 낱말 400 · 110쪽 (영문판)",
     "Payhip US$9.99 · Gumroad US$9.99",
     '<a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="%s" target="_blank" rel="noopener">Gumroad</a>' % (PH["read"], G["read"])),
    ("Cozy Korea", "힐링 동물 컬러링북 · 한옥·카페·K-펫 52쪽 (영문판)",
     "Payhip US$6.99",
     '<a href="%s" target="_blank" rel="noopener">Payhip</a>' % PH["cozy"]),
    ("『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』", "겨울 낱말 20개 · A4 31쪽 · 4~9세",
     "Gumroad US$4.99 · Payhip US$4.99 · 국문 유페이퍼판 준비 중",
     '<a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/book-cou-winter.html">국문 페이지</a> · <a href="%s" target="_blank" rel="noopener">무료 3쪽</a> · <a href="%s" target="_blank" rel="noopener">무료 5쪽 샘플</a>' % (G["winter"], PH["winter"], SAMPLE, SAMPLE5)),
    ("『쿠우와 함께하는 K-한류 크리스마스 한글 + 색칠』", "겨울 낱말 20개 · A4 31쪽 · 4~9세",
     "국문 PDF 4,900원(유페이퍼) · Gumroad US$4.99 · Payhip US$4.99",
     '<a href="%s" target="_blank" rel="noopener">유페이퍼</a> · <a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/book-cou-kwave-christmas.html">국문 페이지</a>' % (UP["kwave"], G["kwave"], PH["kwave"])),
    ("『쿠우와 함께하는 고양이·강아지 한글 + 색칠』", "동물 낱말 20개 · A4 32쪽 · 4~7세",
     "국문 PDF 4,900원(유페이퍼, 판매 중) · Gumroad US$4.99 · Payhip US$4.99",
     '<a href="%s" target="_blank" rel="noopener">유페이퍼</a> · <a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/book-cou-pets.html">국문 페이지</a>' % (UP["pets"], G["pets"], PH["pets"])),
    ("The COU Panda & Slow Korea Shelf", "쿠우·Slow Korea 5권 묶음 · 합 256쪽 · 인쇄용 PDF 5개 (Read Korea in Color 110쪽 · 첫눈·겨울 31쪽 · K-한류 크리스마스 31쪽 · 고양이·강아지 32쪽 · Cozy Korea 52쪽)",
     "Payhip US$19.99 (따로 사면 US$31.95)",
     '<a href="%s" target="_blank" rel="noopener">Payhip 묶음</a>' % BUNDLE),
    ("『쿠우와 함께하는 한글 쓰기 + 색칠』", "자음·모음 획순 · 100쪽",
     "Gumroad US$4.99 · 국문판 준비 중",
     '<a href="%s" target="_blank" rel="noopener">Gumroad</a>' % G["hangul"]),
    ("『초설 필사 노트』", "시 30편을 옮겨 적는 노트 · PDF 81쪽",
     "국문 PDF 3,900원(유페이퍼) · 영문 US$3.99(Gumroad)",
     '<a href="%s" target="_blank" rel="noopener">유페이퍼</a> · <a href="%s" target="_blank" rel="noopener">Gumroad</a>' % (UP["notebook"], G["notebook"])),
]
b_rows = "\n".join("      <tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>"
                   % (t, d, p, l) for t, d, p, l in B_ROWS)

b_body = """
<div class="wrap breadcrumb"><a href="/">홈</a> › <span>책 목록</span></div>
<article class="wrap">
  <h1>책 목록 — 오명은(곰곰히)이 낸 책</h1>
  <p class="lead">시집과 기술서, 컬러링북, 아이를 위한 한글 워크북까지 열두 판본입니다.
  <strong>어디서 사고 얼마인지</strong>와 <strong>국문·영문 페이지</strong>를 한 장에 모았습니다.
  책 소개를 먼저 읽고 싶으면 제목을, 바로 사고 싶으면 판매처 링크를 누르세요.</p>

  <h2>전체 목록</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">
    <thead><tr><th>책</th><th>판형·수록</th><th>가격·판매처</th><th>링크</th></tr></thead>
    <tbody>
{rows}
    </tbody>
  </table></div>
  <p class="note" style="margin-top:12px">표시된 가격은 확인일(2026-12-10)의 판매처 표시입니다. 실제 결제 금액은 각 판매처 결제 화면을 따릅니다.
  수리비는 이 사이트 어디에도 적지 않습니다 — 수리 비용은 기종·증상 확인 뒤 매장에서 안내합니다.</p>

  <h2>판매처 한눈에</h2>
  <div class="grid">
    <div class="card">
      <h3><a href="https://payhip.com/gomgomhimusic" target="_blank" rel="noopener">Payhip 상점</a></h3>
      <p>해외 독자용 영문·출력용 PDF 5종. Read Korea in Color US$9.99 · Cozy Korea US$6.99 · 쿠우 3종 각 US$4.99.
      다섯 권을 한 번에 받는 묶음 <a href="https://payhip.com/b/pLjWc" target="_blank" rel="noopener">The COU Panda &amp; Slow Korea Shelf</a> US$19.99(따로 사면 US$31.95).
      미국·캐나다·EU·영국 세금 자동 처리, 수수료 5%.</p>
    </div>
    <div class="card">
      <h3><a href="https://gomgomhimusic.gumroad.com" target="_blank" rel="noopener">Gumroad 상점</a></h3>
      <p>영문·출력용 PDF. First Snow &amp; Winter US$4.99 · Read Korea in Color US$9.99 · Hanok Mornings US$6.99 ·
      쿠우 워크북 2종 각 US$4.99 · 초설 필사 노트 US$3.99.</p>
    </div>
    <div class="card">
      <h3><a href="https://loveinus.upaper.kr" target="_blank" rel="noopener">유페이퍼</a></h3>
      <p>국문 전자책(PDF·EPUB). 『아이폰 수리 엔지니어링』 9,900원 · 쿠우 크리스마스·고양이·강아지 각 4,900원 ·
      초설 필사 노트 3,900원 · 『초설』 6,500원(승인 대기).</p>
    </div>
    <div class="card">
      <h3><a href="{bookk}" target="_blank" rel="noopener">부크크 서점</a></h3>
      <p>국문 종이책. 『아이폰 수리 엔지니어링』 27,000원(A5 308쪽, ISBN 979-11-12-39421-7, 주문 제작 영업일 2~8일).
      『초설』·『Hanok Mornings』·쿠우 워크북 종이책은 심사 중입니다.</p>
    </div>
    <div class="card">
      <h3><a href="https://www.amazon.com/author/myeongeunoh" target="_blank" rel="noopener">아마존 KDP</a></h3>
      <p>영문 종이책·전자책. CHOSEOL Kindle $2.99·Paperback $9.99 · iPhone Repair Engineering Kindle $9.99·Paperback $24.99 ·
      Hanok Mornings Paperback $9.99.</p>
    </div>
    <div class="card">
      <h3><a href="https://www.kpopangel.com/independent-musicians/gomgomhi" target="_blank" rel="noopener">KPopAngel 아티스트 프로필</a></h3>
      <p>곰곰히(GOMGOMHI)를 해외 음악 사이트 KPopAngel에 독립 음악가로 소개한 페이지. 시집 『초설』과 9곡 OST(US$9.99, Gumroad),
      YouTube·Instagram 공식 링크가 함께 실려 있습니다.</p>
    </div>
  </div>

  <h2>어떤 책부터 읽으면 좋을까</h2>
  <ul class="check">
    <li><strong>시를 읽고 싶다면</strong> — 『초설』. 132편 6부, 겨울과 아버지, 40대에 다시 시작한 기록. 영문판은 CHOSEOL: The First Snow.</li>
    <li><strong>아이폰 수리를 이해하고 싶다면</strong> — 『아이폰 수리 엔지니어링』. 분해 절차가 아니라 왜 고장 나는지, 무엇을 확인하고 멈춰야 하는지를 다룹니다.</li>
    <li><strong>손으로 무언가 하고 싶다면</strong> — Hanok Mornings(어른용 컬러링), Read Korea in Color(그림으로 익히는 한국어 낱말 400개).</li>
    <li><strong>아이와 한글을 시작한다면</strong> — 쿠우 시리즈. 낱말 하나에 한 쪽, 따라 쓰기와 색칠이 함께 있습니다.</li>
  </ul>

  <h2>자주 묻는 질문</h2>
{faq}

  <p style="margin-top:26px;color:#475569">지은이 소개와 공식 채널은 <a href="/author-oh-myeongeun.html">인물 페이지</a>에,
  매장 이야기는 <a href="https://blog.naver.com/loveinfixu" target="_blank" rel="noopener">네이버 블로그</a>에 있습니다.
  문의: <a href="tel:+821082228289">010-8222-8289</a></p>
</article>
</main>
""".format(rows=b_rows, bookk=BOOKK, faq=details_html(B_FAQ))

write(B_PATH, head(B_TITLE, B_DESC, B_PATH, "ko",
                   {"ko": BASE + "/" + B_PATH, "en": BASE + "/en-books.html", "x-default": BASE + "/" + B_PATH},
                   "ko_KR", "book-choseol-cover.jpg", 1200, 1200,
                   "책 목록 — 오명은(곰곰히)의 시집·기술서·컬러링북·한글 워크북", B_GRAPH)
      + "<body>\n" + HEADER + "\n<main id=\"main\">\n" + b_body + FOOTER)

# ================================================================ 4) en-books.html
EB_TITLE = "Books by Myeongeun Oh — Poetry, Repair, Coloring, Hangul Workbooks"
EB_DESC = ("Every book by Myeongeun Oh (Gomgomhi): the poetry collection CHOSEOL: The First Snow, iPhone Repair Engineering, "
           "the Hanok Mornings, Read Korea in Color and Cozy Korea coloring books and three COU Hangul workbooks — "
           "with every store, price and page linked in one place.")
EB_PATH = "en-books.html"
eb_crumb = BASE + "/" + EB_PATH + "#breadcrumb"
EB_FAQ = [
    ("Where can I buy the books?",
     "English printable PDFs are on Payhip (https://payhip.com/gomgomhimusic) and Gumroad (https://gomgomhimusic.gumroad.com), from US$4.99 to US$9.99. English paperbacks and Kindle editions are on Amazon KDP. Korean-language ebooks are on Ridi-style Korean platforms such as Upaper, and Korean paperbacks are printed to order by Bookk. The table above links the actual store page for each book."),
    ("Are the English and Korean editions the same book?",
     "Yes — the same text and drawings in another language. CHOSEOL: The First Snow is the English edition of the Korean collection 초설, and iPhone Repair Engineering is the English edition of 아이폰 수리 엔지니어링. In the coloring books and Hangul workbooks every page carries both Korean and English."),
    ("Do you ship worldwide?",
     "Amazon ships the paperbacks to most markets (US, UK, Germany, France, Italy, Spain, Netherlands, Japan, Canada and more). Where shipping is slow or unavailable, the printable PDF is the faster route — buy it and print locally."),
    ("Why do prices differ between stores?",
     "Each platform has its own currency, fees and tax handling. Prices shown here are as displayed on 10 December 2026; the checkout page of each store is the final word."),
    ("What is Read Korea in Color?",
     "A 110-page Korean picture-dictionary coloring book: 50 everyday scenes, 400 words printed in hangul, romanization and English, and one real Korean sign on every page. US$9.99 on Payhip and Gumroad."),
    ("What are the COU workbooks?",
     "Printable Korean workbooks for children aged 4 to 9, built around COU, the author's registered panda character: a 100-page Hangul writing and coloring book, a K-Wave Christmas workbook, a cats-and-dogs workbook and a first-snow winter workbook. Each is US$4.99."),
]
EB_GRAPH = ORG_BIZ_SITE + [
    webpage(EB_PATH, EB_TITLE, "en", BASE + "/" + EB_PATH + "#collection", eb_crumb),
    {"@type": "CollectionPage", "@id": BASE + "/" + EB_PATH + "#collection",
     "name": "Books by Myeongeun Oh", "inLanguage": "en",
     "url": BASE + "/" + EB_PATH, "isPartOf": {"@id": BASE + "/#website"},
     "about": "Poetry, repair, coloring books and Korean learning workbooks by Myeongeun Oh",
     "hasPart": [{"@type": "Book", "name": n, "url": u} for n, u in [
         ("CHOSEOL: The First Snow", BASE + "/en-choseol.html"),
         ("iPhone Repair Engineering", BASE + "/en-iphone-repair.html"),
         ("Hanok Mornings", BASE + "/en-hanok-mornings.html"),
         ("First Snow & Winter Hangul & Coloring with COU Panda", BASE + "/en-cou-winter.html"),
         ("K-Wave Christmas Hangul & Coloring with COU Panda", BASE + "/en-cou-kwave-christmas.html"),
         ("Cats & Dogs — Learn Hangul & Color with COU Panda", BASE + "/en-cou-pets.html")]]},
    faq(BASE + "/" + EB_PATH + "#faq", "en", EB_FAQ),
    crumbs(EB_PATH, [("Home", BASE + "/"), ("Books", BASE + "/" + EB_PATH)], eb_crumb),
]

EB_ROWS = [
    ("CHOSEOL: The First Snow", "Poetry · 132 poems in six parts · 172 pages · translated by Gomgomhi",
     "Kindle $2.99 · Paperback $9.99 (Amazon)",
     '<a href="%s" target="_blank" rel="noopener">Kindle</a> · <a href="%s" target="_blank" rel="noopener">Paperback</a> · <a href="/en-choseol.html">page</a>' % (AMZ["choseol_k"], AMZ["choseol_p"])),
    ("iPhone Repair Engineering", "How iPhones Fail and How to Decide · 25 chapters · 250 pages · ISBN 979-8-14935-557-0",
     "Kindle $9.99 · Paperback $24.99 (Amazon)",
     '<a href="%s" target="_blank" rel="noopener">Kindle</a> · <a href="%s" target="_blank" rel="noopener">Paperback</a> · <a href="/en-iphone-repair.html">page</a>' % (AMZ["tech_k"], AMZ["tech_p"])),
    ("Hanok Mornings", "Coloring book · 48 hanok-alley scenes · 108 pages · one Korean word a page",
     "Paperback US$9.99 (Amazon) · PDF US$6.99 (Gumroad)",
     '<a href="%s" target="_blank" rel="noopener">Amazon</a> · <a href="%s" target="_blank" rel="noopener">Gumroad PDF</a> · <a href="/en-hanok-mornings.html">page</a>' % (AMZ["hanok"], G["hanok"])),
    ("Read Korea in Color", "Korean picture-dictionary coloring book · 50 scenes · 400 words · 110 pages",
     "US$9.99 on Payhip and Gumroad",
     '<a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="%s" target="_blank" rel="noopener">Gumroad</a>' % (PH["read"], G["read"])),
    ("Cozy Korea", "Healing animal coloring book · hanok, cafés and K-pets · 52 pages",
     "US$6.99 on Payhip",
     '<a href="%s" target="_blank" rel="noopener">Payhip</a>' % PH["cozy"]),
    ("First Snow &amp; Winter Hangul &amp; Coloring with COU Panda", "20 Korean winter words · A4 31 pages · ages 4–9",
     "US$4.99 on Gumroad and Payhip",
     '<a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/en-cou-winter.html">page</a> · <a href="%s" target="_blank" rel="noopener">free 3 pages</a>' % (G["winter"], PH["winter"], SAMPLE)),
    ("K-Wave Christmas Hangul &amp; Coloring with COU Panda", "20 Korean winter-holiday words · A4 31 pages · ages 4–9",
     "US$4.99 on Gumroad and Payhip",
     '<a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/en-cou-kwave-christmas.html">page</a>' % (G["kwave"], PH["kwave"])),
    ("Cats &amp; Dogs — Learn Hangul &amp; Color with COU Panda", "20 cat and dog words · A4 32 pages · ages 4–7",
     "US$4.99 on Gumroad and Payhip; Korean edition 4,900 KRW on Upaper",
     '<a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/en-cou-pets.html">page</a>' % (G["pets"], PH["pets"])),
    ("The COU Panda &amp; Slow Korea Shelf", "Five printable books by COU Panda · 256 pages in five PDFs (Read Korea in Color 110 pp. · First Snow &amp; Winter 31 · K-Wave Christmas 31 · Cats &amp; Dogs 32 · Cozy Korea 52)",
     "US$19.99 on Payhip (US$31.95 bought separately)",
     '<a href="%s" target="_blank" rel="noopener">Payhip bundle</a>' % BUNDLE),
    ("Learn Hangul &amp; Color with COU Panda", "Consonants and vowels in stroke order · 100 pages",
     "US$4.99 on Gumroad",
     '<a href="%s" target="_blank" rel="noopener">Gumroad</a>' % G["hangul"]),
    ("CHOSEOL — A Transcription Notebook", "30 poems to copy by hand · 81-page PDF",
     "US$3.99 on Gumroad",
     '<a href="%s" target="_blank" rel="noopener">Gumroad</a>' % G["notebook"]),
]
eb_rows = "\n".join("      <tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td></tr>"
                    % (t, d, p, l) for t, d, p, l in EB_ROWS)

eb_body = """
<div class="wrap breadcrumb"><a href="/">Home</a> › <span>Books</span></div>
<article class="wrap">
  <h1>Books by Myeongeun Oh (Gomgomhi)</h1>
  <p class="lead">Poetry, a repair book, three coloring books and four Korean-learning workbooks —
  every edition, store and price in one place. Tap a title to read about the book, or the store link to buy it.</p>

  <h2>All books</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">
    <thead><tr><th>Book</th><th>Format</th><th>Price · store</th><th>Links</th></tr></thead>
    <tbody>
{rows}
    </tbody>
  </table></div>
  <p class="note" style="margin-top:12px">Prices are as displayed on 10 December 2026; each store's checkout page is final.
  The Korean edition of every title is listed on the <a href="/books.html">Korean book list</a>.</p>

  <h2>Stores</h2>
  <div class="grid">
    <div class="card">
      <h3><a href="https://payhip.com/gomgomhimusic" target="_blank" rel="noopener">Payhip</a></h3>
      <p>Five printable English PDFs: Read Korea in Color US$9.99 · Cozy Korea US$6.99 · three COU workbooks at US$4.99 each.
      The five books also come as one bundle, <a href="https://payhip.com/b/pLjWc" target="_blank" rel="noopener">The COU Panda &amp; Slow Korea Shelf</a>, for US$19.99 (US$31.95 separately).
      US, Canada, EU and UK tax handled automatically.</p>
    </div>
    <div class="card">
      <h3><a href="https://gomgomhimusic.gumroad.com" target="_blank" rel="noopener">Gumroad</a></h3>
      <p>Printable English PDFs: First Snow &amp; Winter US$4.99 · Read Korea in Color US$9.99 ·
      Hanok Mornings US$6.99 · two COU workbooks at US$4.99 · the transcription notebook US$3.99.</p>
    </div>
    <div class="card">
      <h3><a href="https://www.amazon.com/author/myeongeunoh" target="_blank" rel="noopener">Amazon</a></h3>
      <p>Paperbacks and Kindle editions: CHOSEOL Kindle $2.99 · Paperback $9.99 ·
      iPhone Repair Engineering Kindle $9.99 · Paperback $24.99 · Hanok Mornings Paperback $9.99.</p>
    </div>
    <div class="card">
      <h3><a href="https://www.kpopangel.com/independent-musicians/gomgomhi" target="_blank" rel="noopener">KPopAngel artist profile</a></h3>
      <p>GOMGOMHI (곰곰히) is listed as an independent musician on KPopAngel — the poetry collection <em>CHOSEOL: The First Snow</em>,
      its nine-track OST (US$9.99 on Gumroad) and the official YouTube and Instagram links.</p>
    </div>
  </div>

  <h2>Where to start</h2>
  <ul class="check">
    <li><strong>Poetry</strong> — CHOSEOL: The First Snow, 132 poems in six parts: winter, a father, and a life restarted in one's forties.</li>
    <li><strong>Repair</strong> — iPhone Repair Engineering: not a teardown guide, but why iPhones fail and when to stop.</li>
    <li><strong>Hands on paper</strong> — Hanok Mornings for adults, Read Korea in Color for 400 words learned through pictures.</li>
    <li><strong>Hangul with a child</strong> — the COU workbooks: one word a page, tracing and coloring on the same sheet.</li>
  </ul>

  <h2>Frequently asked</h2>
{faq}

  <p style="margin-top:26px;color:#475569">About the author and every official channel:
  <a href="/en-founder.html">the author page</a>. Questions: <a href="tel:+821082228289">+82 10-8222-8289</a>
  or the <a href="https://blog.naver.com/loveinfixu" target="_blank" rel="noopener">Naver blog</a>.</p>
</article>
</main>
""".format(rows=eb_rows, faq=details_html(EB_FAQ))

write(EB_PATH, head(EB_TITLE, EB_DESC, EB_PATH, "en",
                    {"en": BASE + "/" + EB_PATH, "ko": BASE + "/books.html", "x-default": BASE + "/books.html"},
                    "en_US", "book-choseol-en-cover.jpg", 1200, 1200,
                    "Books by Myeongeun Oh — poetry, repair, coloring and Hangul workbooks", EB_GRAPH)
      + "<body>\n" + HEADER + "\n<main id=\"main\">\n" + eb_body + FOOTER)
