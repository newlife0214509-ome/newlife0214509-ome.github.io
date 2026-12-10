# -*- coding: utf-8 -*-
"""46차(2026-12-10): 『쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠』 국·영문 랜딩 + 도서 목록·llms·sitemap·feed·홈 반영.

사실 근거(2026-12-10 직접 확인):
- Gumroad US$4.99 라이브: https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese
  (상품 ID infijb, PDF 1.5MB 100쪽, SHA256 a2c4b714…b6cc, 비로그인 HTTP 200)
- 부크크 종이책 15,900원 A4 100쪽: 2026-12-10 부크크 종이책 일일 1권 정책으로 이번 접수는 하지 않았다(도서번호 없음).
- 유페이퍼: 무료 등록 한도 소진으로 이번에 등록하지 않았다.
- 검수·대조 기록: work/cou-japanese-hangul/japanese-crosscheck-report.md (JMdict 등재 77/77, 글리프 누락 0, 여백 밖 잉크 0)
가격은 책 정가만 쓴다(수리비 아님).
"""
import io, json, os, re

BASE = "https://newlife0214509-ome.github.io"
ROOT = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-10"

GR_JA = "https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese"
GR_ZH = "https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-simplified-chinese"
GR_MN = "https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-mongolian"
GR_VI = "https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-vietnamese"
PAYHIP = "https://payhip.com/b/G9TtW"  # 2026-12-10 OME(@ome5) Payhip 상점 등록분(US$4.99)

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
        <li><a href="/book-cou-japanese.html">쿠우 일본어 첫 한글 + 한국생활 색칠</a></li>
        <li><a href="/en-cou-japanese.html">English: Japanese edition</a></li>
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


# ================================================================ 1) book-cou-japanese.html (국문)
K_PATH = "book-cou-japanese.html"
K_TITLE = "쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠 — 자음 14 · 모음 10 · 16장면 | 오명은"
K_DESC = ("일본에서 온 유학생·근로자·주재원 가족을 위한 A4 100쪽 한글 워크북. 자음 14자와 모음 10자를 획순으로, "
          "한국생활 16장면에서 실제로 쓰는 낱말 32개와 문장 16개를 일본어 뜻·로마자와 함께. "
          "일본인 학습자용 발음 대조 24개·ティッシュ 기류 연습·한자어 대조 표·색칠 16장·성취 트래커·수료증. "
          "Gumroad US$4.99 판매 중.")
k_id = BASE + "/" + K_PATH + "#book"
k_crumb = BASE + "/" + K_PATH + "#breadcrumb"
K_HREF = {"ko": BASE + "/" + K_PATH, "en": BASE + "/en-cou-japanese.html", "x-default": BASE + "/" + K_PATH}

K_FAQ = [
    ("이 책은 누구를 위한 책인가요?",
     "일본에서 한국에 온 유학생·근로자·주재원 가족과, K-POP과 드라마로 한국어를 시작하려는 분을 위해 만들었습니다. 한국에 온 첫 주에 필요한 것은 문법이 아니라 '오늘 쓸 한 문장'이라는 생각으로, 편의점·지하철·식당·회사·공항처럼 매일 마주치는 16개 장면을 골랐습니다."),
    ("어떤 내용이 들어 있나요?",
     "자음 14자와 모음 10자를 획순부터 익히고(1·2부), 편의점·지하철·식당·회사·공항 같은 16개 장면에서 실제로 쓰는 낱말 32개와 문장 16개를 배웁니다(3부). 모든 낱말에 일본어 뜻과 로마자 표기가 붙어 있고, 장면마다 굵은 흑백 선화 한 장을 색칠합니다. 성취 트래커·수료증·부록 자모표가 뒤에 붙습니다."),
    ("일본어 학습자를 위해 따로 넣은 것이 있나요?",
     "세 가지입니다. ① 24개 자모마다 \"일본어의 어떤 소리와 가깝고 어디서 다른지\"를 문장으로 적은 발음 메모(ㅓ는 オ가 아니고, ㅡ는 ウ가 아니며, ㄹ은 ラ행과 다릅니다), ② 平音·激音·濃音 3구분과 티슈를 입 앞에 늘어뜨려 기류를 확인하는 연습, ③ 어휘의 약 7할이 한자어라는 점을 살린 「漢字語：日本語話者はすでに一歩リード」 표입니다. 받침(パッチム)은 7개 대표음으로만 정리해 외울 양을 줄였습니다."),
    ("일본어 표기는 어떻게 확인했나요?",
     "낱말 80개(중복 제외 77개)·회화 16문장·문화 팁 16개·발음 설명 24자모를 Google 번역(ko↔ja) · MyMemory 기계번역 · JMdict(Jisho) 사전으로 삼중 대조하고, 일본어를 다시 한국어로 역번역해 원문이 되살아나는지까지 확인했습니다. 이 책이 쓴 일본어 낱말은 JMdict 등재 77/77(100%)이고, 기계번역이 동음이의에서 틀린 지점은 사전 뜻과 장면 문맥으로 바로잡았습니다. 글리프 누락 0건, A4 여백 밖 잉크 0건입니다."),
    ("몇 쪽이고 어떤 판형인가요?",
     "A4(210×297mm) 100쪽, 내지 흑백입니다. 한 면에 한 장면, 뒷면은 빈 면이라 색칠이 다음 장으로 배지 않습니다. 16장면을 하루 한 장씩 채우면 24일, 한 달 남짓이면 책을 스스로 다 채웁니다."),
    ("어디서 살 수 있고 얼마인가요?",
     "2026년 12월 10일 기준 — Gumroad US$4.99 판매 중(https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese, 결제 즉시 PDF 내려받기)과 Payhip({p}, 같은 가격·같은 PDF)에서 판매 중입니다. 부크크 종이책(A4 100쪽, 15,900원)은 부크크가 2026-12-10부터 종이책 등록을 하루 1권으로 제한해 접수 차례를 기다리고 있고, 유페이퍼 전자책은 이번에는 등록하지 않았습니다. 가격과 판매 상태는 각 판매처 표시를 따릅니다."),
    ("아이와 어른이 함께 쓸 수 있나요?",
     "됩니다. 한 면에 낱말 두 개·문장 하나·색칠 그림 하나로 구성되어 있어, 어른은 문장을 소리 내어 읽고 아이는 색칠과 따라 쓰기를 맡는 식으로 함께 쓸 수 있습니다. 한글을 처음 접하는 성인 학습자도 혼자 하루 10분씩 쓸 수 있습니다."),
    ("인쇄해서 학급이나 가정에서 나눠 써도 되나요?",
     "됩니다. PDF라 집 프린터로 A4에 그대로 뽑으면 되고, 태블릿에 띄워 놓고 종이에 써도 됩니다. 학급·가정에서 나눠 쓰는 것은 괜찮지만 파일을 다시 팔거나 자기 책으로 올리는 것은 안 됩니다."),
]
K_GRAPH = ORG_BIZ_SITE + [
    webpage(K_PATH, K_TITLE, "ko", k_id, k_crumb),
    {"@type": "Book", "@id": k_id,
     "name": "쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠",
     "alternateName": ["クウといっしょに はじめてのハングル＋韓国生活ぬりえ",
                       "Learn Hangul & Korean Daily Life with COU Panda — Japanese Edition",
                       "일본어 한글 워크북"],
     "author": {"@id": BASE + "/#person"}, "inLanguage": "ko", "bookFormat": "EBook",
     "numberOfPages": 100, "image": BASE + "/assets/cou-japanese-cover.jpg",
     "url": BASE + "/" + K_PATH, "datePublished": DATE,
     "publisher": {"@type": "Organization", "name": "오명은 (Independently published)"},
     "genre": ["한글 학습", "일본어", "색칠공부", "한국생활"],
     "audience": {"@type": "PeopleAudience", "suggestedMinAge": 6, "suggestedMaxAge": 99},
     "about": "일본어 사용자를 위한 자음 14·모음 10·한국생활 16장면 한글 쓰기·색칠 워크북 A4 100쪽",
     "isPartOf": {"@type": "BookSeries", "name": "쿠우(COU)와 함께하는 한글"},
     "offers": [{"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
                 "availability": "https://schema.org/InStock", "url": GR_JA,
                 "seller": {"@type": "Organization", "name": "Gumroad"}}]},
    faq(BASE + "/" + K_PATH + "#faq", "ko", K_FAQ),
    crumbs(K_PATH, [("홈", BASE + "/"), ("책", BASE + "/books.html"),
                    ("쿠우 일본어 첫 한글 + 한국생활 색칠", BASE + "/" + K_PATH)], k_crumb),
]

k_body = """
<div class="wrap breadcrumb"><a href="/">홈</a> › <a href="/books.html">책</a> › <span>쿠우 일본어 첫 한글 + 한국생활 색칠</span></div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="/assets/cou-japanese-cover.jpg" width="1200" height="1200" alt="쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠 표지 — 벚꽃과 한옥 앞에서 손 흔드는 판다 쿠우와 강아지 몽·고양이 냥" fetchpriority="high">
      <figcaption>표지 · <em>쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠</em> — 오명은</figcaption>
    </figure>
    <div>
      <h1>쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠</h1>
      <p class="lead" lang="ja">韓国に来た最初の一週間に必要なのは、文法ではなく<strong>「今日言える一文」</strong>です。</p>
      <p>자음 14자와 모음 10자를 획순부터 익히고, 편의점·지하철·식당·회사·공항처럼 매일 마주치는
      <strong>16개 장면</strong>에서 실제로 쓰는 낱말 32개와 문장 16개를 배웁니다.
      모든 낱말에 <strong>일본어 뜻과 로마자</strong>를 붙였습니다. A4 <strong>100쪽</strong>.</p>
      <p>한 면에 한 장면, 뒷면은 빈 면입니다. 색연필로 쿠우와 친구들을 칠하고, 회색 글자를 따라 쓰고, 그 문장을 소리 내어 읽어 보세요.
      하루 한 장이면 24일, 한 달 남짓이면 이 책을 스스로 다 채울 수 있습니다.
      지은이는 시인 <strong>오명은</strong>입니다.</p>
      <ul class="info-list">
        <li><b>제목</b><span>쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠</span></li>
        <li><b>일본어 제목</b><span lang="ja">クウといっしょに はじめてのハングル＋韓国生活ぬりえ</span></li>
        <li><b>부제</b><span>하루 한 장 · 16장면 한국생활 한글·색칠 (24자)</span></li>
        <li><b>지은이</b><span>오명은 (Myeongeun Oh)</span></li>
        <li><b>시리즈</b><span>쿠우(COU)와 함께하는 한글 · 일본어판 4호</span></li>
        <li><b>수록</b><span>자음 14자 · 모음 10자 · 한국생활 16장면 · 낱말 32개 · 문장 16개 · 색칠 16장 · 성취 트래커 · 수료증 · 자모표</span></li>
        <li><b>일본어 학습 장치</b><span>자모별 일본어 음 대조 발음 메모 24개 · 平音/激音/濃音 3구분과 티슈 기류 연습 · 한자어 대조 표 · 받침 7대표음</span></li>
        <li><b>판형</b><span>A4(210 × 297mm) · 100쪽 · PDF(종이책 병행 준비) · 흑백 선화 · 표지 컬러</span></li>
        <li><b>대상</b><span>일본에서 온 유학생·근로자·주재원 가족 · 한국어 교사</span></li>
        <li><b>언어</b><span>한국어 + 일본어 병기 (모든 낱말에 뜻·로마자)</span></li>
        <li><b>출간</b><span>2026년 12월 10일</span></li>
        <li><b>구매</b><span><a href="{g}" target="_blank" rel="noopener">Gumroad US$4.99 (판매 중)</a> · <a href="{p}" target="_blank" rel="noopener">Payhip US$4.99 (판매 중)</a> · 부크크 종이책 15,900원 (등록 준비)</span></li>
        <li><b>분류</b><span>유아·아동 › 학습/교양 · 외국어 › 한국어 / 해외: Korean alphabet for Japanese speakers</span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>English</b> — 영문 소개는
      <a href="/en-cou-japanese.html"><span lang="en">en-cou-japanese.html</span></a>에 있습니다.
      같은 시리즈: <a href="/book-cou-chinese.html">중국어 첫 한글 + 한국생활 색칠</a> ·
      <a href="/book-cou-mongolian.html">몽골어 첫 한글 + 한국생활 색칠</a> ·
      <a href="/book-cou-vietnamese.html">베트남어 첫 한글 + 한국생활 색칠</a> ·
      <a href="/book-cou-pets.html">고양이·강아지 한글 + 색칠</a>.</p>
    </div>
  </div>

  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:0 0 26px;background:#fff">
    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">첫 주에 필요한 한 문장부터. 낱말마다 일본어 뜻과 로마자를 붙였습니다.</p>
    <p style="margin:0 0 4px;color:#334155">일본어를 읽을 수 있으면 한글을 처음 배우는 사람도 혼자서 페이지를 넘길 수 있습니다.
    장면은 실제로 자주 가는 곳으로만 골랐습니다 — 편의점에서 영수증을 받고, 지하철에서 갈아타고, 회사에서 월급날을 이야기합니다.</p>
    <div class="btnrow" style="margin:14px 0 0">
      <a class="btn primary" href="{g}" target="_blank" rel="noopener">Gumroad · US$4.99 바로 받기</a>
      <a class="btn ghost" href="{p}" target="_blank" rel="noopener">Payhip · US$4.99</a>
      <a class="btn ghost" href="/books.html">책 목록에서 다른 판본 보기</a>
    </div>
  </div>

  <h2>일본인 학습자를 위해 따로 만든 세 페이지</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th>페이지</th><th>무엇을 하는가</th></tr></thead>
    <tbody>
      <tr><td lang="ja">日本人がつまずく5つのポイント</td><td>ㅓ·ㅡ·ㄹ와 平音/激音/濃音, 받침까지 다섯 함정을 한 장에 모았습니다. ㅓ는 オ가 아니고, ㅡ는 ウ도 아니며, ㄹ은 ラ행과 다르다는 점을 가타카나와 나란히 적었습니다.</td></tr>
      <tr><td lang="ja">ティッシュの気流テスト</td><td>平音·激音·濃音을 입 앞에 늘어뜨린 티슈가 흔들리는 세기로 구분합니다. ㄱ/ㄲ/ㅋ, ㄷ/ㄸ/ㅌ, ㅂ/ㅃ/ㅍ, ㅈ/ㅉ/ㅊ, ㅅ/ㅆ을 같은 방식으로 익힙니다.</td></tr>
      <tr><td lang="ja">漢字語：日本語話者はすでに一歩リード</td><td>한국어 어휘의 7할이 한자어라는 점을 살려, 이미 아는 한자로 낱말을 넓히는 표입니다(学校·図書館·約束·会社…).</td></tr>
    </tbody>
  </table></div>

  <h2>한 면에 무엇이 들어 있나</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>구성</th><th>실제로 쓸 때의 뜻</th></tr></thead>
    <tbody>
      <tr><td>자음 14자 · 모음 10자</td><td>획순 → 따라 쓰기 두 줄 → 음절 한 줄 → 낱말 카드 두 개 → 낱말 쓰기. 순서대로 따라가면 손이 글자를 익힙니다.</td></tr>
      <tr><td>한국생활 16장면</td><td>한옥 · 아파트 · 편의점 · 카페 · 식당 · 지하철 · 버스정류장 · 기차역 · 공항 · 극장 · 서점 · 학교 · 회사 · 친구 · 가족 · 직장동료.</td></tr>
      <tr><td>낱말 32개 + 문장 16개</td><td>장면마다 실제로 쓰는 낱말 두 개와 문장 하나 — 주문 · 포장 · 영수증 · 카드결제 · 환승 · 노선 · 교통카드 · 출근 · 야근 · 월급 · 시험 · 과제 · 표 · 수하물처럼 바로 쓰는 말.</td></tr>
      <tr><td>일본어 뜻 · 로마자</td><td>모든 낱말에 일본어 뜻과 한국어 로마자 표기를 함께 달았습니다.</td></tr>
      <tr><td>색칠 그림 16장</td><td>굵고 깔끔한 흑백 선화. 정답이 없어 아이도 어른도 마음껏 칠합니다.</td></tr>
      <tr><td>문화 팁</td><td>온돌 · 반찬 · 환승 · 월급날처럼 책만으로는 알기 어려운 생활 정보를 한 줄씩.</td></tr>
      <tr><td>성취 트래커 · 수료증</td><td>16장면을 다 채우면 이름을 쓰는 수료증. 부록에는 자음·모음 음가표가 붙습니다.</td></tr>
    </tbody>
  </table></div>

  <h2>16장면 — 매일 마주치는 곳에서 배웁니다</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:700px">
    <thead><tr><th>장면</th><th>일본어</th><th>낱말 (한국어 · 로마자 · 일본어)</th></tr></thead>
    <tbody>
      <tr><td>한옥</td><td lang="ja">韓屋（伝統家屋）</td><td>대문 dae-mun 門 · 마당 ma-dang 庭</td></tr>
      <tr><td>아파트</td><td lang="ja">アパート（集合住宅）</td><td>이사 i-sa 引っ越し · 배달 bae-dal 出前</td></tr>
      <tr><td>편의점</td><td lang="ja">コンビニ</td><td>영수증 yeong-su-jeung レシート · 카드결제 ka-deu-gyeol-je カード払い</td></tr>
      <tr><td>카페</td><td lang="ja">カフェ</td><td>주문 ju-mun 注文 · 포장 po-jang 持ち帰り</td></tr>
      <tr><td>식당</td><td lang="ja">食堂・レストラン</td><td>메뉴 me-nyu メニュー · 계산 gye-san 会計</td></tr>
      <tr><td>지하철</td><td lang="ja">地下鉄</td><td>환승 hwan-seung 乗り換え · 노선 no-seon 路線</td></tr>
      <tr><td>버스정류장</td><td lang="ja">バス停</td><td>교통카드 gyo-tong-ka-deu 交通カード · 정류장 jeong-ryu-jang 停留所</td></tr>
      <tr><td>기차역</td><td lang="ja">駅（鉄道）</td><td>표 pyo 切符 · 출발 chul-bal 出発</td></tr>
      <tr><td>공항</td><td lang="ja">空港</td><td>탑승구 tap-seung-gu 搭乗口 · 수하물 su-ha-mul 手荷物</td></tr>
      <tr><td>극장</td><td lang="ja">映画館</td><td>예매 ye-mae 前売り · 상영 sang-yeong 上映</td></tr>
      <tr><td>서점</td><td lang="ja">書店</td><td>교재 gyo-jae 教材 · 추천 chu-cheon おすすめ</td></tr>
      <tr><td>학교</td><td lang="ja">学校</td><td>시험 si-heom 試験 · 과제 gwa-je 課題</td></tr>
      <tr><td>회사</td><td lang="ja">会社</td><td>출근 chul-geun 出勤 · 야근 ya-geun 残業</td></tr>
      <tr><td>친구</td><td lang="ja">友達</td><td>약속 yak-sok 約束 · 인사 in-sa あいさつ</td></tr>
      <tr><td>가족</td><td lang="ja">家族</td><td>가족 ga-jok 家族 · 부모님 bu-mo-nim ご両親</td></tr>
      <tr><td>직장동료</td><td lang="ja">職場の同僚</td><td>월급 wol-geup 給料 · 동료 dong-ryo 同僚</td></tr>
    </tbody>
  </table></div>

  <h2>이렇게 씁니다 — 하루 10분</h2>
  <ol>
    <li><b>읽기</b> — 낱말을 일본어 뜻과 함께 소리 내어 세 번 읽습니다.</li>
    <li><b>쓰기</b> — 회색 글자를 덮어 쓰고, 옆 줄은 혼자 씁니다.</li>
    <li><b>말하기</b> — 장면 속 문장을 소리 내어 말합니다. 문화 팁이 그 문장을 언제 쓰는지 알려 줍니다.</li>
    <li><b>색칠</b> — 쿠우와 친구들을 칠하면서 오늘 배운 낱말을 한 번 더 떠올립니다.</li>
  </ol>

  <h2>일본어는 이렇게 확인했습니다</h2>
  <p>낱말 80개(중복 제외 77개) · 회화 16문장 · 문화 팁 16개 · 발음 설명 24자모를 <strong>Google 번역(ko↔ja) · MyMemory 기계번역 · JMdict(Jisho) 사전</strong>으로
  삼중 대조하고, 일본어를 다시 한국어로 역번역해 원문이 되살아나는지까지 확인했습니다. 이 책이 쓴 일본어 낱말은
  <strong>JMdict 등재 77/77(100%)</strong>입니다. 기계번역이 동음이의에서 틀린 지점(예: 이사→取締役, 표→テーブル)은
  사전 뜻과 장면 문맥으로 바로잡았습니다. PDF 글리프 누락 <strong>0건</strong>, A4 여백 밖 잉크 <strong>0건</strong>,
  폰트 서브셋 임베드 100%입니다. 전체 대조 기록은 <span lang="en">japanese-crosscheck-report.md</span>에 남겼습니다.</p>

  <h2>누구를 위한 책인가</h2>
  <ul>
    <li>한국에 막 도착해 한글을 처음 배우는 일본 출신 유학생 · 근로자 · 주재원 가족</li>
    <li>K-POP과 드라마로 한국어를 시작하려는 일본어 사용자</li>
    <li>일본어를 쓰는 학습자를 가르치는 한국어 교사 · 자원봉사자</li>
    <li>한국 생활 문장을 손으로 한 번 써 두고 싶은 분</li>
  </ul>

  <h2>구매와 가격</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:600px">
    <thead><tr><th>판본</th><th>가격</th><th>상태(2026-12-10)</th></tr></thead>
    <tbody>
      <tr><td><a href="{g}" target="_blank" rel="noopener">Gumroad PDF (해외·출력용)</a></td><td>US$4.99</td><td>판매 중 · 결제 즉시 내려받기</td></tr>
      <tr><td><a href="{p}" target="_blank" rel="noopener">Payhip PDF (해외·출력용)</a></td><td>US$4.99</td><td>판매 중 · 결제 즉시 내려받기</td></tr>
      <tr><td>부크크 종이책 (A4 100쪽)</td><td>15,900원</td><td>등록 준비 — 부크크 종이책 일일 등록 한도(2026-12-10 정책 변경)로 접수 차례 대기</td></tr>
    </tbody>
  </table></div>
  <p class="note">가격과 판매 상태는 각 판매처 표시를 따릅니다. 전자책은 한 번 사면 가정·학급에서 필요한 만큼 인쇄해 쓸 수 있고, 파일을 다시 팔거나 자기 책으로 올리는 것은 안 됩니다.</p>

  <h2>자주 묻는 질문</h2>
{faq}

  <p style="margin-top:26px">도서 전체 목록은 <a href="/books.html">책 목록</a>에 있습니다.
  지은이 소개는 <a href="/author-oh-myeongeun.html">인물 페이지</a>에, 같은 시리즈는
  <a href="/book-cou-chinese.html">중국어 첫 한글 + 한국생활 색칠</a> ·
  <a href="/book-cou-mongolian.html">몽골어</a> ·
  <a href="/book-cou-vietnamese.html">베트남어</a> ·
  <a href="/book-cou-pets.html">고양이·강아지</a> 편에 있습니다.</p>
</article>
""".format(g=GR_JA, p=PAYHIP, faq=details_html(K_FAQ))

write(K_PATH, head(K_TITLE, K_DESC, K_PATH, "ko", K_HREF, "ko_KR", "cou-japanese-cover.jpg",
                   1200, 1200, "쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠 표지", K_GRAPH)
      + HEADER + "\n<main id=\"main\">" + k_body + "</main>\n" + FOOTER)

# ================================================================ 2) en-cou-japanese.html
E_PATH = "en-cou-japanese.html"
E_TITLE = "Learn Hangul & Korean Daily Life with COU Panda — Japanese Edition | Myeongeun Oh"
E_DESC = ("A 100-page A4 workbook for Japanese speakers starting life in Korea: 14 consonants and 10 vowels with stroke order, "
          "16 everyday scenes, 32 words and 16 sentences glossed in Japanese with romaji, 16 coloring pages, tracker and certificate. "
          "US$4.99 on Gumroad.")
e_id = BASE + "/" + E_PATH + "#book"
e_crumb = BASE + "/" + E_PATH + "#breadcrumb"
E_HREF = {"en": BASE + "/" + E_PATH, "ko": BASE + "/" + K_PATH, "x-default": BASE + "/" + K_PATH}

E_FAQ = [
    ("Who is this workbook for?",
     "Japanese speakers who have just arrived in Korea — students, workers and expatriate families — and K-pop and drama fans starting Korean. The sixteen scenes were chosen from what a newcomer actually meets in the first weeks: a convenience store, the subway, a restaurant, an office, the airport."),
    ("What is inside?",
     "Part 1 teaches the 14 basic consonants and Part 2 the 10 basic vowels, each with stroke order, two tracing lines, a syllable line and two word cards. Part 3 walks through 16 everyday scenes with 32 practical words and 16 sentences, each with a Japanese gloss and a romanized pronunciation, plus a line-art page to color. A tracker, a certificate and a Hangul reference chart close the book."),
    ("What is built specifically for Japanese learners?",
     "Three pages. A pronunciation page that says, letter by letter, which Japanese sound each of the 24 jamo is close to and where it differs (eo is not \"o\", eu is not \"u\", and the r/l tap is not a Japanese r); a plain/tense/aspirated worked page using the tissue-in-front-of-the-mouth airflow test; and a Sino-Korean cognate page that uses the fact that roughly 70% of Korean vocabulary is Sino-Korean. Batchim is reduced to seven representative sounds."),
    ("How was the Japanese checked?",
     "80 words (77 unique), 16 sentences, 16 culture tips and 24 letters of pronunciation notes were compared three ways — Google Translate (ko↔ja), MyMemory machine translation and the JMdict (Jisho) dictionary — and the Japanese was back-translated to check it returns to the original Korean. All 77 Japanese words used in the book are JMdict headwords (77/77). Where machine translation failed on homonyms ('moving house' as 取締役, 'ticket' as テーブル) the dictionary meaning and the scene decided. Missing PDF glyphs: zero; ink outside the A4 margins: zero."),
    ("How many pages and what size?",
     "A4 (210 × 297 mm), 100 pages, black-and-white interior. One scene per page with a blank page behind it, so markers never bleed through. One page a day fills the book in twenty-four days."),
    ("Where can I buy it and how much?",
     "As of 10 December 2026: US$4.99 on Gumroad (https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese), an instant PDF download, and US$4.99 on Payhip ({p}) for the same PDF. A Korean paperback (A4, 100 pages, 15,900 KRW) is being prepared for Bookk; Bookk limited paperback submissions to one a day from 10 December 2026, so it waits its turn. Prices follow each store's page."),
    ("Can I print it for a class or my family?",
     "Yes. Print the PDF on A4 at home, or use it on a tablet. Sharing within a family or a classroom is fine; reselling the file or publishing it as your own is not."),
]
E_GRAPH = ORG_BIZ_SITE + [
    webpage(E_PATH, E_TITLE, "en", e_id, e_crumb),
    {"@type": "Book", "@id": e_id,
     "name": "Learn Hangul & Korean Daily Life with COU Panda — Japanese Edition",
     "alternateName": ["クウといっしょに はじめてのハングル＋韓国生活ぬりえ",
                       "쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠"],
     "author": {"@id": BASE + "/#person"}, "inLanguage": "en", "bookFormat": "EBook",
     "numberOfPages": 100, "image": BASE + "/assets/cou-japanese-cover.jpg",
     "url": BASE + "/" + E_PATH, "datePublished": DATE,
     "publisher": {"@type": "Organization", "name": "Myeongeun Oh (Independently published)"},
     "genre": ["Korean language learning", "Japanese edition", "Coloring book"],
     "audience": {"@type": "PeopleAudience", "suggestedMinAge": 6, "suggestedMaxAge": 99},
     "about": "Hangul writing and coloring workbook for Japanese speakers: 14 consonants, 10 vowels, 16 Korean daily-life scenes, A4 100 pages",
     "isPartOf": {"@type": "BookSeries", "name": "COU Hangeul Workbook"},
     "offers": [{"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
                 "availability": "https://schema.org/InStock", "url": GR_JA,
                 "seller": {"@type": "Organization", "name": "Gumroad"}}]},
    faq(BASE + "/" + E_PATH + "#faq", "en", E_FAQ),
    crumbs(E_PATH, [("Home", BASE + "/"), ("Books", BASE + "/en-books.html"),
                    ("Learn Hangul — Japanese Edition", BASE + "/" + E_PATH)], e_crumb),
]

e_body = """
<div class="wrap breadcrumb"><a href="/">Home</a> › <a href="/en-books.html">Books</a> › <span>Learn Hangul — Japanese Edition</span></div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="/assets/cou-japanese-cover.jpg" width="1200" height="1200" alt="Learn Hangul and Korean Daily Life with COU Panda, Japanese edition — a panda waving in front of a hanok and cherry blossoms" fetchpriority="high">
      <figcaption>Cover · <em>Learn Hangul &amp; Korean Daily Life with COU Panda — Japanese Edition</em> — Myeongeun Oh</figcaption>
    </figure>
    <div>
      <h1>Learn Hangul &amp; Korean Daily Life with COU Panda — Japanese Edition</h1>
      <p class="lead" lang="ja">韓国に来た最初の一週間に必要なのは、文法ではなく<strong>「今日言える一文」</strong>です。</p>
      <p>The first week in Korea does not need grammar — it needs one sentence you can use today. This 100-page A4 workbook teaches the
      14 basic consonants and 10 basic vowels with stroke order, then walks through <strong>16 everyday scenes</strong> — convenience store,
      subway, restaurant, office, airport — with <strong>32 practical words and 16 sentences</strong>, each glossed in Japanese with
      a romanized pronunciation. Every scene comes with a bold line-art page to color. A4, <strong>100 pages</strong>.</p>
      <p>One page a day, twenty-four days in all. Written and illustrated by <strong>Myeongeun Oh</strong>, with COU, the panda with a
      green sprout on its head, and two friends — a puppy named Mong and a kitten named Nyang.</p>
      <ul class="info-list">
        <li><b>Title</b><span>Learn Hangul &amp; Korean Daily Life with COU Panda — Japanese Edition</span></li>
        <li><b>Japanese title</b><span lang="ja">クウといっしょに はじめてのハングル＋韓国生活ぬりえ</span></li>
        <li><b>Author</b><span>Myeongeun Oh (오명은)</span></li>
        <li><b>Series</b><span>COU Hangeul Workbook · Book 4 (Japanese)</span></li>
        <li><b>Inside</b><span>14 consonants · 10 vowels · 16 scenes · 32 words · 16 sentences · 16 coloring pages · tracker · certificate · Hangul chart</span></li>
        <li><b>Made for Japanese learners</b><span>Japanese-comparison notes for all 24 jamo · plain/tense/aspirated tissue test · 漢字語 cognate page · batchim reduced to 7 sounds</span></li>
        <li><b>Format</b><span>A4 (210 × 297 mm) · 100 pages · PDF · black-and-white line art, color cover</span></li>
        <li><b>Languages</b><span>Korean + Japanese (every word with a Japanese meaning and a romanized pronunciation)</span></li>
        <li><b>Published</b><span>10 December 2026</span></li>
        <li><b>Buy</b><span><a href="{g}" target="_blank" rel="noopener">Gumroad · US$4.99 (on sale)</a> · <a href="{p}" target="_blank" rel="noopener">Payhip · US$4.99 (on sale)</a> · Korean paperback 15,900 KRW (Bookk, being prepared)</span></li>
        <li><b>Category</b><span>Education › Language learning · Korean for Japanese speakers · Coloring workbook</span></li>
      </ul>
      <p class="note" style="margin-top:16px">한국어 소개는 <a href="/book-cou-japanese.html">book-cou-japanese.html</a>에 있습니다.
      More COU workbooks: <a href="/en-cou-chinese.html">Simplified Chinese Edition</a> ·
      <a href="/en-cou-mongolian.html">Mongolian Edition</a> ·
      <a href="/en-cou-vietnamese.html">Vietnamese Edition</a> ·
      <a href="/en-cou-pets.html">Cats &amp; Dogs</a>.</p>
    </div>
  </div>

  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:0 0 26px;background:#fff">
    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">One page a day, twenty-four days — Hangul you can actually use in Korea.</p>
    <p style="margin:0 0 4px;color:#334155">Read the word with its Japanese meaning, trace the grey letters, say the sentence aloud, then color COU and friends.
    Ten minutes a day; the sixteen-scene tracker shows how far you have come.</p>
    <div class="btnrow" style="margin:14px 0 0">
      <a class="btn primary" href="{g}" target="_blank" rel="noopener">Get it on Gumroad · US$4.99</a>
      <a class="btn ghost" href="{p}" target="_blank" rel="noopener">Payhip · US$4.99</a>
      <a class="btn ghost" href="/en-books.html">All books</a>
    </div>
  </div>

  <h2>Three pages built only for Japanese speakers</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th>Page</th><th>What it does</th></tr></thead>
    <tbody>
      <tr><td lang="ja">日本人がつまずく5つのポイント</td><td>Five traps on one page: ㅓ, ㅡ, ㄹ, the plain/tense/aspirated contrast and batchim — each written next to the kana it is mistaken for.</td></tr>
      <tr><td lang="ja">ティッシュの気流テスト</td><td>Plain, tense and aspirated consonants are told apart by how far a tissue hung in front of the mouth moves: ㄱ/ㄲ/ㅋ, ㄷ/ㄸ/ㅌ, ㅂ/ㅃ/ㅍ, ㅈ/ㅉ/ㅊ, ㅅ/ㅆ.</td></tr>
      <tr><td lang="ja">漢字語：日本語話者はすでに一歩リード</td><td>Roughly 70% of Korean vocabulary is Sino-Korean, so characters you already know open words quickly — 学校, 図書館, 約束, 会社.</td></tr>
    </tbody>
  </table></div>

  <h2>What is on a page</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>Part</th><th>What the learner does</th></tr></thead>
    <tbody>
      <tr><td>14 consonants · 10 vowels</td><td>Stroke order, two tracing lines, a syllable line, two word cards and a word-writing line for each letter.</td></tr>
      <tr><td>16 everyday scenes</td><td>Hanok · apartment · convenience store · café · restaurant · subway · bus stop · train station · airport · cinema · bookstore · school · office · friends · family · colleagues.</td></tr>
      <tr><td>32 words · 16 sentences</td><td>Order, takeaway, receipt, card payment, transfer, line, transit card, commute, overtime, payday, exam, assignment, ticket, luggage — with Japanese meaning and pronunciation.</td></tr>
      <tr><td>16 coloring pages</td><td>Bold black line art, one per scene, with a blank page behind it so markers never bleed through.</td></tr>
      <tr><td>Culture tips</td><td>Ondol heating, banchan, subway transfers, payday — the small things a phrasebook leaves out.</td></tr>
      <tr><td>Tracker · certificate · chart</td><td>Sixteen-scene tracker, a certificate to sign, and a Hangul reference chart with sound values in the appendix.</td></tr>
    </tbody>
  </table></div>

  <h2>The sixteen scenes</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:700px">
    <thead><tr><th>Scene</th><th>Japanese</th><th>Words (Korean · romanized · Japanese)</th></tr></thead>
    <tbody>
      <tr><td>Hanok</td><td lang="ja">韓屋（伝統家屋）</td><td>대문 dae-mun 門 · 마당 ma-dang 庭</td></tr>
      <tr><td>Apartment</td><td lang="ja">アパート（集合住宅）</td><td>이사 i-sa 引っ越し · 배달 bae-dal 出前</td></tr>
      <tr><td>Convenience store</td><td lang="ja">コンビニ</td><td>영수증 yeong-su-jeung レシート · 카드결제 ka-deu-gyeol-je カード払い</td></tr>
      <tr><td>Café</td><td lang="ja">カフェ</td><td>주문 ju-mun 注文 · 포장 po-jang 持ち帰り</td></tr>
      <tr><td>Restaurant</td><td lang="ja">食堂・レストラン</td><td>메뉴 me-nyu メニュー · 계산 gye-san 会計</td></tr>
      <tr><td>Subway</td><td lang="ja">地下鉄</td><td>환승 hwan-seung 乗り換え · 노선 no-seon 路線</td></tr>
      <tr><td>Bus stop</td><td lang="ja">バス停</td><td>교통카드 gyo-tong-ka-deu 交通カード · 정류장 jeong-ryu-jang 停留所</td></tr>
      <tr><td>Train station</td><td lang="ja">駅（鉄道）</td><td>표 pyo 切符 · 출발 chul-bal 出発</td></tr>
      <tr><td>Airport</td><td lang="ja">空港</td><td>탑승구 tap-seung-gu 搭乗口 · 수하물 su-ha-mul 手荷物</td></tr>
      <tr><td>Cinema</td><td lang="ja">映画館</td><td>예매 ye-mae 前売り · 상영 sang-yeong 上映</td></tr>
      <tr><td>Bookstore</td><td lang="ja">書店</td><td>교재 gyo-jae 教材 · 추천 chu-cheon おすすめ</td></tr>
      <tr><td>School</td><td lang="ja">学校</td><td>시험 si-heom 試験 · 과제 gwa-je 課題</td></tr>
      <tr><td>Office</td><td lang="ja">会社</td><td>출근 chul-geun 出勤 · 야근 ya-geun 残業</td></tr>
      <tr><td>Friends</td><td lang="ja">友達</td><td>약속 yak-sok 約束 · 인사 in-sa あいさつ</td></tr>
      <tr><td>Family</td><td lang="ja">家族</td><td>가족 ga-jok 家族 · 부모님 bu-mo-nim ご両親</td></tr>
      <tr><td>Colleagues</td><td lang="ja">職場の同僚</td><td>월급 wol-geup 給料 · 동료 dong-ryo 同僚</td></tr>
    </tbody>
  </table></div>

  <h2>How the Japanese was checked</h2>
  <p>80 words (77 unique), 16 sentences, 16 culture tips and 24 letters of pronunciation notes were compared three ways — Google Translate (ko↔ja),
  MyMemory machine translation, and the JMdict (Jisho) dictionary — and the Japanese was back-translated to check it returns to the
  original Korean. Every Japanese word the book uses is a JMdict headword (77/77). Where machine translation failed on homonyms, the dictionary
  and the scene decided: 'moving house' had been rendered as 取締役 and was corrected to 引っ越し, 'ticket' as テーブル and corrected to 切符.
  Missing PDF glyphs are zero, ink outside the A4 margins is zero, and every font is subset-embedded.</p>

  <h2>Who it is for</h2>
  <ul>
    <li>Japanese students, workers and expatriate families in their first weeks in Korea</li>
    <li>K-pop and drama fans starting Korean with a pen in hand</li>
    <li>Korean teachers and volunteers working with Japanese-speaking learners</li>
    <li>Anyone who wants to write the sentences of daily life once, by hand</li>
  </ul>

  <h2>Buying and price</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:600px">
    <thead><tr><th>Edition</th><th>Price</th><th>Status (10 December 2026)</th></tr></thead>
    <tbody>
      <tr><td><a href="{g}" target="_blank" rel="noopener">Gumroad PDF</a></td><td>US$4.99</td><td>On sale · instant download</td></tr>
      <tr><td><a href="{p}" target="_blank" rel="noopener">Payhip PDF</a></td><td>US$4.99</td><td>On sale · instant download</td></tr>
      <tr><td>Bookk paperback (A4, 100 pages)</td><td>15,900 KRW</td><td>Being prepared — Bookk limited paperback submissions to one a day from 10 December 2026</td></tr>
    </tbody>
  </table></div>
  <p class="note">Prices follow each store's page. A purchased PDF may be printed as often as a family or classroom needs; reselling the file or publishing it as your own is not allowed.</p>

  <h2>Questions</h2>
{faq}

  <p style="margin-top:26px">Every title is listed on the <a href="/en-books.html">book list</a>; the author page is
  <a href="/author-oh-myeongeun.html">here</a>.</p>
</article>
""".format(g=GR_JA, p=PAYHIP, faq=details_html(E_FAQ))

write(E_PATH, head(E_TITLE, E_DESC, E_PATH, "en", E_HREF, "en_US", "cou-japanese-cover.jpg",
                   1200, 1200, "Learn Hangul & Korean Daily Life with COU Panda — Japanese Edition cover", E_GRAPH)
      + HEADER + "\n<main id=\"main\">" + e_body + "</main>\n" + FOOTER)

# ================================================================ 3) books.html / en-books.html
K_ROW = ('      <tr><td><strong>『쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠』</strong></td>'
         '<td>자음 14 · 모음 10 · 한국생활 16장면 · 일본어 병기 · A4 100쪽</td>'
         '<td>Gumroad US$4.99(판매 중) · 부크크 종이책 15,900원(등록 준비)</td>'
         '<td><a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="/book-cou-japanese.html">국문 페이지</a> · '
         '<a href="/en-cou-japanese.html">영문 페이지</a></td></tr>' % GR_JA)
E_ROW = ('      <tr><td><strong>Learn Hangul &amp; Korean Daily Life with COU Panda — Japanese Edition</strong></td>'
         '<td>14 consonants, 10 vowels, 16 everyday scenes · A4 100 pages · Japanese gloss on every word</td>'
         '<td>US$4.99 on Gumroad; Korean paperback 15,900 KRW being prepared</td>'
         '<td><a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="/en-cou-japanese.html">page</a></td></tr>' % GR_JA)
K_LD = ('{"@type":"Book","name":"쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠",'
        '"url":"%s/book-cou-japanese.html"}' % BASE)
E_LD = ('{"@type":"Book","name":"Learn Hangul & Korean Daily Life with COU Panda — Japanese Edition",'
        '"url":"%s/en-cou-japanese.html"}' % BASE)

for fn, row, ld, prev_marker, nav, nav_label in (
        ("books.html", K_ROW, K_LD, 'book-cou-chinese.html">국문 페이지</a>', "/book-cou-japanese.html",
         "쿠우 일본어 첫 한글+한국생활 색칠 (국문)"),
        ("en-books.html", E_ROW, E_LD, 'en-cou-chinese.html">page</a>', "/en-cou-japanese.html",
         "Learn Hangul — Japanese Edition")):
    t = io.open(os.path.join(ROOT, fn), encoding="utf-8").read()
    if "cou-japanese" in t:
        print("skip (already)", fn)
        continue
    lines = t.split("\n")
    for i, l in enumerate(lines):
        if prev_marker in l and l.lstrip().startswith("<tr>"):
            lines.insert(i + 1, row)
            break
    t = "\n".join(lines)
    old_k = ('{"@type":"Book","name":"쿠우와 함께하는 중국어 첫 한글 + 한국생활 색칠",'
             '"url":"%s/book-cou-chinese.html"}' % BASE)
    old_e = ('{"@type":"Book","name":"Learn Hangul & Korean Daily Life with COU Panda — Simplified Chinese Edition",'
             '"url":"%s/en-cou-chinese.html"}' % BASE)
    if ld in t:
        pass
    elif old_k in t:
        t = t.replace(old_k, old_k + "," + ld)
    elif old_e in t:
        t = t.replace(old_e, old_e + "," + ld)
    else:
        print("!! hasPart anchor missing", fn)
    li = '<li><a href="%s">%s</a></li>' % (nav, nav_label)
    if fn == "books.html":
        t = t.replace('<li><a href="/book-cou-chinese.html">',
                      li + '\n        <li><a href="/book-cou-chinese.html">', 1)
    else:
        t = t.replace('<li><a href="/en-cou-chinese.html">',
                      li + '\n        <li><a href="/en-cou-chinese.html">', 1)
    io.open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(t)
    print("patched", fn)

# ================================================================ 4) index.html (홈 소개 줄·바로가기)
idx_path = os.path.join(ROOT, "index.html")
it = io.open(idx_path, encoding="utf-8").read()
if "cou-japanese" not in it:
    a = ' · <a href="/book-cou-chinese.html">쿠우 중국어 첫 한글+한국생활 색칠 (국문) →</a>'
    b = (' · <a href="/book-cou-japanese.html">쿠우 일본어 첫 한글+한국생활 색칠 (국문) →</a>'
         ' · <a href="/en-cou-japanese.html">English: Japanese Edition Hangul &amp; Coloring →</a>')
    if a in it:
        it = it.replace(a, b + a, 1)
    else:
        print("!! index note anchor missing")
    c = '<li><a href="/book-cou-chinese.html">쿠우 중국어 첫 한글+한국생활 색칠 (국문)</a></li>'
    d = ('<li><a href="/book-cou-japanese.html">쿠우 일본어 첫 한글+한국생활 색칠 (국문)</a></li>\n        '
         '<li><a href="/en-cou-japanese.html">English: Learn Hangul — Japanese Edition</a></li>\n        ')
    if c in it:
        it = it.replace(c, d + c, 1)
    else:
        print("!! index li anchor missing")
    io.open(idx_path, "w", encoding="utf-8").write(it)
    print("patched index.html")
else:
    print("skip (already) index.html")

# ================================================================ 5) llms.txt / llms-full.txt
LL_K = ('- [쿠우 일본어 첫 한글 + 한국생활 색칠(국문)](%s/book-cou-japanese.html) — 일본에서 온 유학생·근로자·주재원 가족을 위한 '
        'A4 100쪽 한글 워크북. 자음 14·모음 10을 획순으로, 한국생활 16장면에서 낱말 32개·문장 16개를 일본어 뜻·로마자와 함께. '
        '일본인 학습자용 일본어 음 대조 발음 메모 24개·平音/激音/濃音 티슈 기류 연습·한자어 대조 표·색칠 16장·성취 트래커·수료증. '
        'Gumroad US$4.99(%s) 판매 중. '
        '검색어: 일본어 한글책 · 외국인 한글 워크북 · 일본인 유학생 한국어 · 한국생활 회화 · ハングル 練習帳' % (BASE, GR_JA))
LL_E = ('- [Learn Hangul & Korean Daily Life with COU Panda — Japanese Edition(영문)](%s/en-cou-japanese.html) — 14 consonants, 10 vowels, '
        '16 everyday Korean scenes, 32 words and 16 sentences glossed in Japanese with romaji, 16 coloring pages; A4 100 pages, US$4.99 on Gumroad. '
        '검색어: learn korean for japanese speakers · hangul for japanese · korean alphabet workbook · Japanese Korean textbook · 韓国語 入門' % BASE)

t = io.open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
if "cou-japanese" not in t:
    anchor = "- [Learn Hangul & Korean Daily Life with COU Panda — Simplified Chinese Edition(영문)]"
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

FULL_K = ('- 『쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠』, 일본어 사용자를 위한 첫 한글 — 자음 14·모음 10을 획순으로, '
          '한국생활 16장면(한옥·아파트·편의점·카페·식당·지하철·버스정류장·기차역·공항·극장·서점·학교·회사·친구·가족·직장동료)에서 낱말 32개·문장 16개, '
          '모든 낱말에 일본어 뜻·로마자. 일본인 학습자용 발음 대조 메모 24개·平音/激音/濃音 티슈 기류 연습·한자어 대조 표·색칠 16장·문화 팁·성취 트래커·수료증·자모표, A4 100쪽. '
          'Gumroad US$4.99 판매 중 https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-japanese · '
          '부크크 종이책 15,900원 등록 준비(2026-12-10 부크크 종이책 일일 1권 정책으로 접수 차례 대기) · '
          '국문 페이지 https://newlife0214509-ome.github.io/book-cou-japanese.html · 영문 페이지 https://newlife0214509-ome.github.io/en-cou-japanese.html')
t = io.open(os.path.join(ROOT, "llms-full.txt"), encoding="utf-8").read()
if "cou-japanese" not in t:
    anchor = "- 『쿠우와 함께하는 중국어 첫 한글 + 한국생활 색칠』"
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
if "cou-japanese" not in sm:
    add = ""
    for p in ("book-cou-japanese.html", "en-cou-japanese.html"):
        add += ('  <url><loc>%s/%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>0.9</priority></url>\n'
                % (BASE, p, DATE))
    anchor = '  <url><loc>%s/en-cou-chinese.html</loc>' % BASE
    i = sm.find(anchor)
    j = sm.find("\n", i)
    sm = sm[:j + 1] + add + sm[j + 1:]
    io.open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    print("patched sitemap.xml")
else:
    print("skip (already) sitemap.xml")

fd = io.open(os.path.join(ROOT, "feed.xml"), encoding="utf-8").read()
if "cou-japanese" not in fd:
    item = """  <item>
    <title>일본어 첫 한글 + 한국생활 색칠 — 쿠우 워크북 일본어판 4호</title>
    <link>{b}/book-cou-japanese.html</link>
    <guid isPermaLink="true">{b}/book-cou-japanese.html</guid>
    <description>일본에서 온 유학생·근로자·주재원 가족을 위한 A4 100쪽 한글 워크북. 자음 14·모음 10을 획순으로, 한국생활 16장면에서 낱말 32개·문장 16개를 일본어 뜻·로마자와 함께. 일본인 학습자용 발음 대조 메모·티슈 기류 연습·한자어 대조 표 포함. Gumroad US$4.99 판매 중.</description>
    <pubDate>{d}</pubDate>
  </item>
""".format(b=BASE, d="Thu, 10 Dec 2026 20:35:00 +0900")
    i = fd.find("</channel>")
    fd = fd[:i] + item + fd[i:]
    io.open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8").write(fd)
    print("patched feed.xml")
else:
    print("skip (already) feed.xml")

# ================================================================ 7) _build.py sitemap 목록
b = io.open(os.path.join(ROOT, "_build.py"), encoding="utf-8").read()
if "book-cou-japanese.html" not in b:
    b = b.replace('"book-cou-chinese.html", "en-cou-chinese.html"]:',
                  '"book-cou-chinese.html", "en-cou-chinese.html", "book-cou-japanese.html", "en-cou-japanese.html"]:', 1)
    io.open(os.path.join(ROOT, "_build.py"), "w", encoding="utf-8").write(b)
    print("patched _build.py")
else:
    print("skip (already) _build.py")

# ================================================================ 8) 기존 판본 페이지의 '같은 시리즈'에 일본어판 링크
PAIRS = [
    ("book-cou-chinese.html",
     '같은 시리즈: <a href="/book-cou-mongolian.html">몽골어 첫 한글 + 한국생활 색칠</a> ·',
     '같은 시리즈: <a href="/book-cou-japanese.html">일본어 첫 한글 + 한국생활 색칠</a> ·\n      <a href="/book-cou-mongolian.html">몽골어 첫 한글 + 한국생활 색칠</a> ·'),
    ("book-cou-mongolian.html",
     '같은 시리즈: <a href="/book-cou-chinese.html">중국어(간체) 첫 한글 + 한국생활 색칠</a> ·',
     '같은 시리즈: <a href="/book-cou-japanese.html">일본어 첫 한글 + 한국생활 색칠</a> ·\n      <a href="/book-cou-chinese.html">중국어(간체) 첫 한글 + 한국생활 색칠</a> ·'),
    ("book-cou-vietnamese.html",
     '같은 시리즈: <a href="/book-cou-mongolian.html">몽골어 첫 한글 + 한국생활 색칠</a> ·',
     '같은 시리즈: <a href="/book-cou-japanese.html">일본어 첫 한글 + 한국생활 색칠</a> ·\n      <a href="/book-cou-mongolian.html">몽골어 첫 한글 + 한국생활 색칠</a> ·'),
]
for fn, old, new in PAIRS:
    p = os.path.join(ROOT, fn)
    t = io.open(p, encoding="utf-8").read()
    if "book-cou-japanese.html" in t:
        print("skip (already cross-link)", fn)
    elif old in t:
        io.open(p, "w", encoding="utf-8").write(t.replace(old, new, 1))
        print("cross-linked", fn)
    else:
        print("!! cross-link anchor missing", fn)

for fn in ("en-cou-chinese.html", "en-cou-mongolian.html", "en-cou-vietnamese.html"):
    p = os.path.join(ROOT, fn)
    t = io.open(p, encoding="utf-8").read()
    if "en-cou-japanese.html" in t:
        print("skip (already cross-link)", fn)
        continue
    m = re.search(r'(More COU workbooks:|More COU books:)\s*<a href="/en-cou-([a-z]+)\.html">', t)
    if m:
        t = t.replace(m.group(0), '%s <a href="/en-cou-japanese.html">Japanese Edition</a> ·\n      <a href="/en-cou-%s.html">'
                                 % (m.group(1), m.group(2)), 1)
        io.open(p, "w", encoding="utf-8").write(t)
        print("cross-linked", fn)
    else:
        print("!! cross-link anchor missing", fn)
