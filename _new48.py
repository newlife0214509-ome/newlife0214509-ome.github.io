# -*- coding: utf-8 -*-
"""48차(2026-12-11): 『쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠』 국·영문 랜딩 + 도서 목록·llms·sitemap·feed·홈 반영.

사실 근거(2026-12-11 직접 확인):
- Gumroad US$4.99 라이브: https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-thai
  (permalink xkfyj, price_cents 499 usd, PDF 1개 1,619,497 B, 비로그인 HTTP 200)
- 부크크 종이책 15,900원 A4 100쪽: 아직 접수하지 않았다(도서번호 없음) → "등록 준비".
- 유페이퍼 4,900원: 이번에 등록하지 않았다(무료 등록 한도) → "등록 준비".
- 검수·대조 기록: work/cou-thai-hangul/thai-crosscheck-report.md (낱말 77·문장 16·발음 24·획순 24·문화 팁 16,
  기계번역 2종 + 역번역 + pythainlp 사전 62,106낱말, 글리프 누락 0, A4 여백 밖 잉크 0)
가격은 책 정가만 쓴다(수리비 아님).
"""
import io, json, os, re

BASE = "https://newlife0214509-ome.github.io"
ROOT = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-11"

GR_TH = "https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-thai"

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
        <li><a href="/book-cou-thai.html">쿠우 태국어 첫 한글 + 한국생활 색칠</a></li>
        <li><a href="/en-cou-thai.html">English: Thai edition</a></li>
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
<link rel="stylesheet" href="/assets/style.css?v=20261211a">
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


# ================================================================ 1) book-cou-thai.html (국문)
K_PATH = "book-cou-thai.html"
K_TITLE = "쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠 — 자음 14 · 모음 10 · 16장면 | 오명은"
K_DESC = ("태국에서 온 유학생·근로자·결혼이주 가정을 위한 A4 100쪽 한글 워크북. 자음 14자와 모음 10자를 획순으로, "
          "한국생활 16장면에서 실제로 쓰는 낱말 32개와 문장 16개를 태국어 뜻·발음과 함께. "
          "태국어권 학습자용 태국어 음 대조 발음 메모 24자·받침 7대표음·색칠 16장·성취 트래커·수료증. "
          "Gumroad US$4.99 판매 중.")
k_id = BASE + "/" + K_PATH + "#book"
k_crumb = BASE + "/" + K_PATH + "#breadcrumb"
K_HREF = {"ko": BASE + "/" + K_PATH, "en": BASE + "/en-cou-thai.html", "x-default": BASE + "/" + K_PATH}

K_FAQ = [
    ("이 책은 누구를 위한 책인가요?",
     "태국에서 한국에 온 유학생·근로자·결혼이주 가정, 그리고 태국어를 쓰는 한국어 학습자를 위해 만들었습니다. 한국에 온 첫 주에 필요한 것은 문법이 아니라 '오늘 쓸 한 문장'이라는 생각으로 편의점·지하철·식당·회사·공항처럼 매일 마주치는 16개 장면을 골랐습니다."),
    ("어떤 내용이 들어 있나요?",
     "자음 14자와 모음 10자를 획순부터 익히고(1·2부), 편의점·지하철·식당·회사·공항 같은 16개 장면에서 실제로 쓰는 낱말 32개와 문장 16개를 배웁니다(3부). 모든 낱말에 태국어 뜻과 로마자 표기가 붙어 있고, 장면마다 굵은 흑백 선화 한 장을 색칠합니다. 성취 트래커·수료증·부록 자모표가 뒤에 붙습니다."),
    ("태국어 학습자를 위해 따로 넣은 것이 있나요?",
     "모든 자모 24자의 발음 설명을 태국어 소리에 견주어 적었습니다 — ㄱ은 ก, ㄷ은 ต, ㅂ은 ป, ㅈ은 จ처럼 평음을 무기음에, ㅋ·ㅌ·ㅍ·ㅊ은 ค·ท·พ·ช에, ㅎ은 ห·ฮ에 대응시켰고, 한국어에 정확히 같은 소리가 없는 ㅓ는 เ-อ, ㅡ는 อือ에 '가깝다'고 적었습니다. 받침은 7개 대표음(k·n·t·l·m·p·ng)으로만 정리해 외울 양을 줄였고, 장면마다 온돌·반찬·환승·월급날 같은 문화 팁을 한 줄씩 붙였습니다."),
    ("태국어 표기는 어떻게 확인했나요?",
     "낱말 77개·회화 16문장·발음 설명 24개·획순 안내 24개·문화 팁 16개를 Google 번역(ko↔th)과 MyMemory 기계번역 두 소스로 대조하고, 태국어를 다시 한국어로 역번역해 원문이 되살아나는지까지 확인했습니다. 철자는 태국어 사전 62,106낱말로 654토큰을 전수 검사해 오탈자 4건을 찾아 고쳤고, 환승·표·상영·인사처럼 기계번역이 동음이의에서 틀린 13곳은 사전 뜻과 장면 문맥으로 바로잡았습니다. 글리프 누락 0건, A4 여백 밖 잉크 0건입니다."),
    ("태국어 성조와 위모음이 겹쳐 보이지 않나요?",
     "겹치지 않습니다. 태국어는 ั·ิ·ี 같은 위모음과 ่·้·๊·๋ 성조가 한 글자 위에 겹쳐 붙는데, 일반적인 PDF 조판기는 이 자리를 뭉개기 쉽습니다. 이 책은 HarfBuzz로 글리프 위치를 계산해 외곽선으로 찍었고, 글꼴은 태국 정부 표준 계열인 Sarabun(OFL) 전 웨이트를 서브셋 임베드했습니다. PDF에서 태국어를 복사·검색할 수도 있습니다."),
    ("몇 쪽이고 어떤 판형인가요?",
     "A4(210×297mm) 100쪽, 내지 흑백입니다. 한 면에 한 장면, 뒷면은 빈 면이라 색칠이 다음 장으로 배지 않습니다. 16장면을 하루 한 장씩 채우면 24일, 한 달 남짓이면 책을 스스로 다 채웁니다."),
    ("어디서 살 수 있고 얼마인가요?",
     "2026년 12월 11일 기준 — Gumroad US$4.99 판매 중(https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-thai, 결제 즉시 PDF 내려받기)입니다. 부크크 종이책(A4 100쪽, 15,900원)과 유페이퍼 전자책(4,900원)은 아직 접수 전이라 '등록 준비' 상태입니다. 가격과 판매 상태는 각 판매처 표시를 따릅니다."),
    ("인쇄해서 학급이나 가정에서 나눠 써도 되나요?",
     "됩니다. PDF라 집 프린터로 A4에 그대로 뽑으면 되고, 태블릿에 띄워 놓고 종이에 써도 됩니다. 학급·가정에서 나눠 쓰는 것은 괜찮지만 파일을 다시 팔거나 자기 책으로 올리는 것은 안 됩니다."),
]
K_GRAPH = ORG_BIZ_SITE + [
    webpage(K_PATH, K_TITLE, "ko", k_id, k_crumb),
    {"@type": "Book", "@id": k_id,
     "name": "쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠",
     "alternateName": ["เรียนฮันกึลและชีวิตในเกาหลีกับหมีแพนด้าคู",
                       "Learn Hangul & Korean Daily Life with COU Panda — Thai Edition",
                       "태국어 한글 워크북"],
     "author": {"@id": BASE + "/#person"}, "inLanguage": "ko", "bookFormat": "EBook",
     "numberOfPages": 100, "image": BASE + "/assets/cou-thai-cover.jpg",
     "url": BASE + "/" + K_PATH, "datePublished": DATE,
     "publisher": {"@type": "Organization", "name": "오명은 (Independently published)"},
     "genre": ["한글 학습", "태국어", "색칠공부", "한국생활"],
     "audience": {"@type": "PeopleAudience", "suggestedMinAge": 6, "suggestedMaxAge": 99},
     "about": "태국어 사용자를 위한 자음 14·모음 10·한국생활 16장면 한글 쓰기·색칠 워크북 A4 100쪽",
     "isPartOf": {"@type": "BookSeries", "name": "쿠우(COU)와 함께하는 한글"},
     "offers": [{"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
                 "availability": "https://schema.org/InStock", "url": GR_TH,
                 "seller": {"@type": "Organization", "name": "Gumroad"}}]},
    faq(BASE + "/" + K_PATH + "#faq", "ko", K_FAQ),
    crumbs(K_PATH, [("홈", BASE + "/"), ("책", BASE + "/books.html"),
                    ("쿠우 태국어 첫 한글 + 한국생활 색칠", BASE + "/" + K_PATH)], k_crumb),
]

k_body = """
<div class="wrap breadcrumb"><a href="/">홈</a> › <a href="/books.html">책</a> › <span>쿠우 태국어 첫 한글 + 한국생활 색칠</span></div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="/assets/cou-thai-cover.jpg" width="1200" height="1200" alt="쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠 표지 — 벚꽃과 한옥 앞에서 손 흔드는 판다 쿠우와 강아지 몽·고양이 냥" fetchpriority="high">
      <figcaption>표지 · <em>쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠</em> — 오명은</figcaption>
    </figure>
    <div>
      <h1>쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠</h1>
      <p class="lead" lang="th">สัปดาห์แรกในเกาหลี สิ่งที่ต้องการก่อนไวยากรณ์คือ <strong>“หนึ่งประโยคที่ใช้ได้วันนี้”</strong></p>
      <p>자음 14자와 모음 10자를 획순부터 익히고, 편의점·지하철·식당·회사·공항처럼 매일 마주치는
      <strong>16개 장면</strong>에서 실제로 쓰는 낱말 32개와 문장 16개를 배웁니다.
      모든 낱말에 <strong>태국어 뜻과 로마자</strong>를 붙였습니다. A4 <strong>100쪽</strong>.</p>
      <p>한 면에 한 장면, 뒷면은 빈 면입니다. 색연필로 쿠우와 친구들을 칠하고, 회색 글자를 따라 쓰고, 그 문장을 소리 내어 읽어 보세요.
      하루 한 장이면 24일, 한 달 남짓이면 이 책을 스스로 다 채울 수 있습니다.
      지은이는 시인 <strong>오명은</strong>입니다.</p>
      <ul class="info-list">
        <li><b>제목</b><span>쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠</span></li>
        <li><b>태국어 제목</b><span lang="th">เรียนฮันกึลและชีวิตในเกาหลีกับหมีแพนด้าคู</span></li>
        <li><b>부제</b><span>하루 한 장 · 16장면 한국생활 한글·색칠</span></li>
        <li><b>지은이</b><span>오명은 (Myeongeun Oh)</span></li>
        <li><b>시리즈</b><span>쿠우(COU)와 함께하는 한글 · 태국어판 5호</span></li>
        <li><b>수록</b><span>자음 14자 · 모음 10자 · 한국생활 16장면 · 낱말 32개 · 문장 16개 · 색칠 16장 · 성취 트래커 · 수료증 · 자모표</span></li>
        <li><b>태국어 학습 장치</b><span>자모 24자의 태국어 음 대조 발음 메모 · 받침 7대표음 · 문화 팁 16개 · 태국어 뜻·로마자 병기</span></li>
        <li><b>판형</b><span>A4(210 × 297mm) · 100쪽 · PDF · 흑백 선화 · 표지 컬러</span></li>
        <li><b>대상</b><span>태국에서 온 유학생·근로자·결혼이주 가정 · 한국어 교사</span></li>
        <li><b>언어</b><span>한국어 + 태국어 병기 (모든 낱말에 뜻·로마자)</span></li>
        <li><b>출간</b><span>2026년 12월 11일</span></li>
        <li><b>구매</b><span><a href="{g}" target="_blank" rel="noopener">Gumroad US$4.99 (판매 중)</a> · 부크크 종이책 15,900원 (등록 준비) · 유페이퍼 전자책 4,900원 (등록 준비)</span></li>
        <li><b>분류</b><span>유아·아동 › 학습/교양 · 외국어 › 한국어 / 해외: Korean alphabet for Thai speakers</span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>English</b> — 영문 소개는
      <a href="/en-cou-thai.html"><span lang="en">en-cou-thai.html</span></a>에 있습니다.
      같은 시리즈: <a href="/book-cou-japanese.html">일본어 첫 한글 + 한국생활 색칠</a> ·
      <a href="/book-cou-chinese.html">중국어 첫 한글 + 한국생활 색칠</a> ·
      <a href="/book-cou-mongolian.html">몽골어 첫 한글 + 한국생활 색칠</a> ·
      <a href="/book-cou-vietnamese.html">베트남어 첫 한글 + 한국생활 색칠</a>.</p>
    </div>
  </div>

  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:0 0 26px;background:#fff">
    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">첫 주에 필요한 한 문장부터. 낱말마다 태국어 뜻과 로마자를 붙였습니다.</p>
    <p style="margin:0 0 4px;color:#334155">태국어를 읽을 수 있으면 한글을 처음 배우는 사람도 혼자서 페이지를 넘길 수 있습니다.
    장면은 실제로 자주 가는 곳으로만 골랐습니다 — 편의점에서 영수증을 받고, 지하철에서 갈아타고, 회사에서 월급날을 이야기합니다.</p>
    <div class="btnrow" style="margin:14px 0 0">
      <a class="btn primary" href="{g}" target="_blank" rel="noopener">Gumroad · US$4.99 바로 받기</a>
      <a class="btn ghost" href="/books.html">책 목록에서 다른 판본 보기</a>
    </div>
  </div>

  <h2>태국어 학습자를 위해 맞춘 세 가지</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th>장치</th><th>무엇을 하는가</th></tr></thead>
    <tbody>
      <tr><td>자모 24자의 태국어 음 대조</td><td>모든 자음·모음에 “태국어의 어떤 소리와 가깝고 어디서 다른지”를 한 줄씩 적었습니다. ㄱ=ก, ㄷ=ต, ㅂ=ป, ㅈ=จ처럼 평음을 무기음에, ㅋ·ㅌ·ㅍ·ㅊ은 ค·ท·พ·ช에, ㅎ은 ห·ฮ에 대응시켰고, ㅓ는 เ-อ, ㅡ는 อือ에 가깝다고 적었습니다.</td></tr>
      <tr><td>받침 7대표음</td><td>받침은 k·n·t·l·m·p·ng 일곱 소리로만 정리했습니다. 밥은 “ปับ”, 강은 “คัง”처럼 읽는 법을 예로 붙여 외울 양을 줄였습니다.</td></tr>
      <tr><td>문화 팁 16개</td><td>온돌(Ondol) · 반찬 · 지하철 환승 · 월급날(25일) · KTX 2시간 30분 · 인천공항 T1/T2처럼 책만으로는 알기 어려운 생활 정보를 장면마다 한 줄씩.</td></tr>
    </tbody>
  </table></div>

  <h2>한 면에 무엇이 들어 있나</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>구성</th><th>실제로 쓸 때의 뜻</th></tr></thead>
    <tbody>
      <tr><td>자음 14자 · 모음 10자</td><td>획순 → 따라 쓰기 두 줄 → 음절 한 줄 → 낱말 카드 두 개 → 낱말 쓰기. 순서대로 따라가면 손이 글자를 익힙니다.</td></tr>
      <tr><td>한국생활 16장면</td><td>한옥 · 아파트 · 편의점 · 카페 · 식당 · 지하철 · 버스정류장 · 기차역 · 공항 · 극장 · 서점 · 학교 · 회사 · 친구 · 가족 · 직장동료.</td></tr>
      <tr><td>낱말 32개 + 문장 16개</td><td>장면마다 실제로 쓰는 낱말 두 개와 문장 하나 — 주문 · 포장 · 영수증 · 카드결제 · 환승 · 노선 · 교통카드 · 출근 · 야근 · 월급 · 시험 · 과제 · 표 · 수하물처럼 바로 쓰는 말.</td></tr>
      <tr><td>태국어 뜻 · 로마자</td><td>모든 낱말에 태국어 뜻과 한국어 로마자 표기를 함께 달았습니다.</td></tr>
      <tr><td>색칠 그림 16장</td><td>굵고 깔끔한 흑백 선화. 정답이 없어 아이도 어른도 마음껏 칠합니다. 뒷면은 빈 면이라 색이 배지 않습니다.</td></tr>
      <tr><td>성취 트래커 · 수료증</td><td>16장면을 다 채우면 이름을 쓰는 수료증. 부록에는 자음·모음 음가표가 붙습니다.</td></tr>
    </tbody>
  </table></div>

  <h2>16장면 — 매일 마주치는 곳에서 배웁니다</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:700px">
    <thead><tr><th>장면</th><th>태국어</th><th>낱말 (한국어 · 로마자 · 태국어)</th></tr></thead>
    <tbody>
      <tr><td>한옥</td><td lang="th">บ้านฮันอก (บ้านโบราณเกาหลี)</td><td>대문 dae-mun ประตูใหญ่ · 마당 ma-dang ลานบ้าน</td></tr>
      <tr><td>아파트</td><td lang="th">อพาร์ตเมนต์</td><td>이사 i-sa ย้ายบ้าน · 배달 bae-dal ส่งอาหาร</td></tr>
      <tr><td>편의점</td><td lang="th">ร้านสะดวกซื้อ</td><td>영수증 yeong-su-jeung ใบเสร็จ · 카드결제 ka-deu-gyeol-je จ่ายด้วยบัตร</td></tr>
      <tr><td>카페</td><td lang="th">ร้านกาแฟ</td><td>주문 ju-mun สั่ง · 포장 po-jang ใส่ถุงกลับบ้าน</td></tr>
      <tr><td>식당</td><td lang="th">ร้านอาหาร</td><td>메뉴 me-nyu เมนู · 계산 gye-san คิดเงิน</td></tr>
      <tr><td>지하철</td><td lang="th">รถไฟใต้ดิน</td><td>환승 hwan-seung เปลี่ยนสาย · 노선 no-seon เส้นทาง</td></tr>
      <tr><td>버스정류장</td><td lang="th">ป้ายรถเมล์</td><td>교통카드 gyo-tong-ka-deu บัตรโดยสาร · 정류장 jeong-ryu-jang ป้ายรถเมล์</td></tr>
      <tr><td>기차역</td><td lang="th">สถานีรถไฟ</td><td>표 pyo ตั๋ว · 출발 chul-bal ออกเดินทาง</td></tr>
      <tr><td>공항</td><td lang="th">สนามบิน</td><td>탑승구 tap-seung-gu ประตูขึ้นเครื่อง · 수하물 su-ha-mul สัมภาระ</td></tr>
      <tr><td>극장</td><td lang="th">โรงภาพยนตร์</td><td>예매 ye-mae จองตั๋วล่วงหน้า · 상영 sang-yeong ฉายภาพยนตร์</td></tr>
      <tr><td>서점</td><td lang="th">ร้านหนังสือ</td><td>교재 gyo-jae หนังสือเรียน · 추천 chu-cheon แนะนำ</td></tr>
      <tr><td>학교</td><td lang="th">โรงเรียน</td><td>시험 si-heom การสอบ · 과제 gwa-je การบ้าน</td></tr>
      <tr><td>회사</td><td lang="th">บริษัท</td><td>출근 chul-geun ไปทำงาน · 야근 ya-geun ทำงานล่วงเวลา</td></tr>
      <tr><td>친구</td><td lang="th">เพื่อน</td><td>약속 yak-sok นัด · 인사 in-sa ทักทาย</td></tr>
      <tr><td>가족</td><td lang="th">ครอบครัว</td><td>가족 ga-jok ครอบครัว · 부모님 bu-mo-nim พ่อแม่</td></tr>
      <tr><td>직장동료</td><td lang="th">เพื่อนร่วมงาน</td><td>월급 wol-geup เงินเดือน · 동료 dong-ryo เพื่อนร่วมงาน</td></tr>
    </tbody>
  </table></div>

  <h2>이렇게 씁니다 — 하루 10분</h2>
  <ol>
    <li><b>읽기</b> — 낱말을 태국어 뜻과 함께 소리 내어 세 번 읽습니다.</li>
    <li><b>쓰기</b> — 회색 글자를 덮어 쓰고, 옆 줄은 혼자 씁니다.</li>
    <li><b>말하기</b> — 장면 속 문장을 소리 내어 말합니다. 문화 팁이 그 문장을 언제 쓰는지 알려 줍니다.</li>
    <li><b>색칠</b> — 쿠우와 친구들을 칠하면서 오늘 배운 낱말을 한 번 더 떠올립니다.</li>
  </ol>

  <h2>책 속 문장 미리 보기</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:620px">
    <thead><tr><th>한국어 문장</th><th>로마자</th><th>태국어</th></tr></thead>
    <tbody>
      <tr><td>대문 앞에서 만나요.</td><td>Dae-mun ap-eseo man-na-yo.</td><td lang="th">เจอกันหน้าประตูใหญ่นะ</td></tr>
      <tr><td>카드로 결제할게요.</td><td>Ka-deu-ro gyeol-je-hal-ge-yo.</td><td lang="th">ขอจ่ายด้วยบัตรครับ/ค่ะ</td></tr>
      <tr><td>여기 계산해 주세요.</td><td>Yeo-gi gye-san-hae ju-se-yo.</td><td lang="th">คิดเงินตรงนี้ด้วยครับ/ค่ะ</td></tr>
      <tr><td>이 버스 강남에 가요?</td><td>I beo-seu Gang-nam-e ga-yo?</td><td lang="th">รถเมล์คันนี้ไปคังนัมไหม</td></tr>
      <tr><td>탑승구가 어디예요?</td><td>Tap-seung-gu-ga eo-di-ye-yo?</td><td lang="th">ประตูขึ้นเครื่องอยู่ที่ไหน</td></tr>
      <tr><td>오늘 월급날인데 같이 점심 먹어요.</td><td>O-neul wol-geup-nal-in-de gat-i jeom-sim meok-eo-yo.</td><td lang="th">วันนี้เป็นวันเงินเดือน มากินข้าวเที่ยงด้วยกันนะ</td></tr>
    </tbody>
  </table></div>

  <h2>태국어는 이렇게 확인했습니다</h2>
  <p>낱말 <strong>77개</strong> · 회화 <strong>16문장</strong> · 발음 설명 24개 · 획순 안내 24개 · 문화 팁 16개를
  <strong>Google 번역(ko↔th) · MyMemory 기계번역</strong> 두 소스로 대조하고, 태국어를 다시 한국어로 역번역해 원문이 되살아나는지까지 확인했습니다.
  철자는 태국어 사전 <strong>62,106낱말</strong>로 654토큰을 전수 검사해 오탈자 4건을 찾아 고쳤고,
  기계번역이 동음이의에서 틀린 13곳(환승→송금, 표→그래프, 상영→검사, 인사→인사과)은 사전 뜻과 장면 문맥으로 바로잡았습니다.
  태국어 위모음과 성조가 겹치는 자리는 HarfBuzz 셰이핑으로 찍어 뭉개짐 <strong>0건</strong>,
  PDF 글리프 누락 <strong>0건</strong>, A4 여백 밖 잉크 <strong>0건</strong>입니다.
  전체 대조 기록은 <span lang="en">thai-crosscheck-report.md</span>에 남겼습니다.</p>

  <h2>누구를 위한 책인가</h2>
  <ul>
    <li>한국에 막 도착해 한글을 처음 배우는 태국 출신 유학생 · 근로자 · 결혼이주 가정</li>
    <li>다문화 가정에서 아이와 함께 한글을 시작하려는 부모님</li>
    <li>태국어를 쓰는 학습자를 가르치는 한국어 교사 · 자원봉사자</li>
    <li>한국 생활 문장을 손으로 한 번 써 두고 싶은 분</li>
  </ul>

  <h2>구매와 가격</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:600px">
    <thead><tr><th>판본</th><th>가격</th><th>상태(2026-12-11)</th></tr></thead>
    <tbody>
      <tr><td><a href="{g}" target="_blank" rel="noopener">Gumroad PDF (해외·출력용)</a></td><td>US$4.99</td><td>판매 중 · 결제 즉시 내려받기</td></tr>
      <tr><td>부크크 종이책 (A4 100쪽)</td><td>15,900원</td><td>등록 준비 — 접수 전(도서번호 없음)</td></tr>
      <tr><td>유페이퍼 전자책 (PDF)</td><td>4,900원</td><td>등록 준비 — 접수 전</td></tr>
    </tbody>
  </table></div>
  <p class="note">가격과 판매 상태는 각 판매처 표시를 따릅니다. 전자책은 한 번 사면 가정·학급에서 필요한 만큼 인쇄해 쓸 수 있고, 파일을 다시 팔거나 자기 책으로 올리는 것은 안 됩니다.</p>

  <h2>자주 묻는 질문</h2>
{faq}

  <p style="margin-top:26px">도서 전체 목록은 <a href="/books.html">책 목록</a>에 있습니다.
  지은이 소개는 <a href="/author-oh-myeongeun.html">인물 페이지</a>에, 같은 시리즈는
  <a href="/book-cou-japanese.html">일본어</a> ·
  <a href="/book-cou-chinese.html">중국어</a> ·
  <a href="/book-cou-mongolian.html">몽골어</a> ·
  <a href="/book-cou-vietnamese.html">베트남어</a> 편에 있습니다.</p>
</article>
""".format(g=GR_TH, faq=details_html(K_FAQ))

write(K_PATH, head(K_TITLE, K_DESC, K_PATH, "ko", K_HREF, "ko_KR", "cou-thai-cover.jpg",
                   1200, 1200, "쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠 표지", K_GRAPH)
      + HEADER + "\n<main id=\"main\">" + k_body + "</main>\n" + FOOTER)

# ================================================================ 2) en-cou-thai.html
E_PATH = "en-cou-thai.html"
E_TITLE = "Learn Hangul & Korean Daily Life with COU Panda — Thai Edition | Myeongeun Oh"
E_DESC = ("A 100-page A4 workbook for Thai speakers starting life in Korea: 14 consonants and 10 vowels with stroke order, "
          "16 everyday scenes, 32 words and 16 sentences glossed in Thai with romaji, 16 coloring pages, tracker and certificate. "
          "US$4.99 on Gumroad.")
e_id = BASE + "/" + E_PATH + "#book"
e_crumb = BASE + "/" + E_PATH + "#breadcrumb"
E_HREF = {"en": BASE + "/" + E_PATH, "ko": BASE + "/" + K_PATH, "x-default": BASE + "/" + K_PATH}

E_FAQ = [
    ("Who is this workbook for?",
     "Thai speakers who have just arrived in Korea — students, workers and marriage-migrant families — and Korean teachers working with Thai learners. The sixteen scenes were chosen from what a newcomer actually meets in the first weeks: a convenience store, the subway, a restaurant, an office, the airport."),
    ("What is inside?",
     "Part 1 teaches the 14 basic consonants and Part 2 the 10 basic vowels, each with stroke order, two tracing lines, a syllable line and two word cards. Part 3 walks through 16 everyday scenes with 32 practical words and 16 sentences, each with a Thai gloss and a romanized pronunciation, plus a line-art page to color. A tracker, a certificate and a Hangul reference chart close the book."),
    ("What is built specifically for Thai learners?",
     "Every one of the 24 letters is explained by the Thai sound it is closest to: ㄱ/ㄷ/ㅂ/ㅈ map to the unaspirated ก/ต/ป/จ, ㅋ/ㅌ/ㅍ/ㅊ to ค/ท/พ/ช, ㅎ to ห/ฮ; eo sits near เ-อ and eu near อือ, since Korean has no exact equivalent. Batchim is reduced to the seven representative sounds k, n, t, l, m, p and ng, and each scene carries one line of culture notes — ondol heating, banchan, subway transfers, payday on the 25th."),
    ("How was the Thai checked?",
     "77 words, 16 sentences, 24 pronunciation notes, 24 stroke-order lines and 16 culture tips were compared against two machine translations — Google Translate (ko↔th) and MyMemory — and back-translated into Korean to check the meaning returns intact. Every Thai token (654) was spell-checked against a 62,106-word Thai dictionary, which caught four misspellings; 13 places where machine translation failed on homonyms (transfer rendered as 'remittance', ticket as 'graph') were corrected from the dictionary and the scene. Missing PDF glyphs: zero; ink outside the A4 margins: zero."),
    ("Do Thai tone marks and upper vowels collide?",
     "No. Thai stacks upper vowels such as ั and ิ with tone marks ่ ้ ๊ ๋ above one letter, which ordinary PDF engines flatten. This book places every glyph with HarfBuzz shaping and outlines it, embeds the full Sarabun (OFL) family as subsets, and keeps a searchable Thai text layer — so marks never overlap and the Thai can be copied out of the PDF."),
    ("How many pages and what size?",
     "A4 (210 × 297 mm), 100 pages, black-and-white interior. One scene per page with a blank page behind it, so markers never bleed through. One page a day fills the book in twenty-four days."),
    ("Where can I buy it and how much?",
     "As of 11 December 2026: US$4.99 on Gumroad (https://gomgomhimusic.gumroad.com/l/learn-hangul-korean-daily-life-thai), an instant PDF download. A Korean paperback (A4, 100 pages, 15,900 KRW) and a Korean PDF ebook (4,900 KRW) are being prepared and are not on sale yet. Prices follow each store's page."),
    ("Can I print it for a class or my family?",
     "Yes. Print the PDF on A4 at home, or use it on a tablet. Sharing within a family or a classroom is fine; reselling the file or publishing it as your own is not."),
]
E_GRAPH = ORG_BIZ_SITE + [
    webpage(E_PATH, E_TITLE, "en", e_id, e_crumb),
    {"@type": "Book", "@id": e_id,
     "name": "Learn Hangul & Korean Daily Life with COU Panda — Thai Edition",
     "alternateName": ["เรียนฮันกึลและชีวิตในเกาหลีกับหมีแพนด้าคู",
                       "쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠"],
     "author": {"@id": BASE + "/#person"}, "inLanguage": "en", "bookFormat": "EBook",
     "numberOfPages": 100, "image": BASE + "/assets/cou-thai-cover.jpg",
     "url": BASE + "/" + E_PATH, "datePublished": DATE,
     "publisher": {"@type": "Organization", "name": "Myeongeun Oh (Independently published)"},
     "genre": ["Korean language learning", "Thai edition", "Coloring book"],
     "audience": {"@type": "PeopleAudience", "suggestedMinAge": 6, "suggestedMaxAge": 99},
     "about": "Hangul writing and coloring workbook for Thai speakers: 14 consonants, 10 vowels, 16 Korean daily-life scenes, A4 100 pages",
     "isPartOf": {"@type": "BookSeries", "name": "COU Hangeul Workbook"},
     "offers": [{"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
                 "availability": "https://schema.org/InStock", "url": GR_TH,
                 "seller": {"@type": "Organization", "name": "Gumroad"}}]},
    faq(BASE + "/" + E_PATH + "#faq", "en", E_FAQ),
    crumbs(E_PATH, [("Home", BASE + "/"), ("Books", BASE + "/en-books.html"),
                    ("Learn Hangul — Thai Edition", BASE + "/" + E_PATH)], e_crumb),
]

e_body = """
<div class="wrap breadcrumb"><a href="/">Home</a> › <a href="/en-books.html">Books</a> › <span>Learn Hangul — Thai Edition</span></div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="/assets/cou-thai-cover.jpg" width="1200" height="1200" alt="Learn Hangul and Korean Daily Life with COU Panda, Thai edition — a panda waving in front of a hanok and cherry blossoms" fetchpriority="high">
      <figcaption>Cover · <em>Learn Hangul &amp; Korean Daily Life with COU Panda — Thai Edition</em> — Myeongeun Oh</figcaption>
    </figure>
    <div>
      <h1>Learn Hangul &amp; Korean Daily Life with COU Panda — Thai Edition</h1>
      <p class="lead" lang="th">สัปดาห์แรกในเกาหลี สิ่งที่ต้องการก่อนไวยากรณ์คือ <strong>“หนึ่งประโยคที่ใช้ได้วันนี้”</strong></p>
      <p>The first week in Korea does not need grammar — it needs one sentence you can use today. This 100-page A4 workbook teaches the
      14 basic consonants and 10 basic vowels with stroke order, then walks through <strong>16 everyday scenes</strong> — convenience store,
      subway, restaurant, office, airport — with <strong>32 practical words and 16 sentences</strong>, each glossed in Thai with
      a romanized pronunciation. Every scene comes with a bold line-art page to color. A4, <strong>100 pages</strong>.</p>
      <p>One page a day, twenty-four days in all. Written and illustrated by <strong>Myeongeun Oh</strong>, with COU, the panda with a
      green sprout on its head, and two friends — a puppy named Mong and a kitten named Nyang.</p>
      <ul class="info-list">
        <li><b>Title</b><span>Learn Hangul &amp; Korean Daily Life with COU Panda — Thai Edition</span></li>
        <li><b>Thai title</b><span lang="th">เรียนฮันกึลและชีวิตในเกาหลีกับหมีแพนด้าคู</span></li>
        <li><b>Author</b><span>Myeongeun Oh (오명은)</span></li>
        <li><b>Series</b><span>COU Hangeul Workbook · Book 5 (Thai)</span></li>
        <li><b>Inside</b><span>14 consonants · 10 vowels · 16 scenes · 32 words · 16 sentences · 16 coloring pages · tracker · certificate · Hangul chart</span></li>
        <li><b>Made for Thai learners</b><span>Thai-comparison notes for all 24 jamo · batchim reduced to 7 sounds · 16 culture notes · Thai gloss and romaji on every word</span></li>
        <li><b>Format</b><span>A4 (210 × 297 mm) · 100 pages · PDF · black-and-white line art, color cover</span></li>
        <li><b>Languages</b><span>Korean + Thai (every word with a Thai meaning and a romanized pronunciation)</span></li>
        <li><b>Published</b><span>11 December 2026</span></li>
        <li><b>Buy</b><span><a href="{g}" target="_blank" rel="noopener">Gumroad · US$4.99 (on sale)</a> · Korean paperback 15,900 KRW and Korean PDF 4,900 KRW (being prepared)</span></li>
        <li><b>Category</b><span>Education › Language learning · Korean for Thai speakers · Coloring workbook</span></li>
      </ul>
      <p class="note" style="margin-top:16px">한국어 소개는 <a href="/book-cou-thai.html">book-cou-thai.html</a>에 있습니다.
      More COU workbooks: <a href="/en-cou-japanese.html">Japanese Edition</a> ·
      <a href="/en-cou-chinese.html">Simplified Chinese Edition</a> ·
      <a href="/en-cou-mongolian.html">Mongolian Edition</a> ·
      <a href="/en-cou-vietnamese.html">Vietnamese Edition</a>.</p>
    </div>
  </div>

  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:0 0 26px;background:#fff">
    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">One page a day, twenty-four days — Hangul you can actually use in Korea.</p>
    <p style="margin:0 0 4px;color:#334155">Read the word with its Thai meaning, trace the grey letters, say the sentence aloud, then color COU and friends.
    Ten minutes a day; the sixteen-scene tracker shows how far you have come.</p>
    <div class="btnrow" style="margin:14px 0 0">
      <a class="btn primary" href="{g}" target="_blank" rel="noopener">Get it on Gumroad · US$4.99</a>
      <a class="btn ghost" href="/en-books.html">All books</a>
    </div>
  </div>

  <h2>Three things built for Thai speakers</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:560px">
    <thead><tr><th>Device</th><th>What it does</th></tr></thead>
    <tbody>
      <tr><td>Thai sound for every letter</td><td>All 24 jamo say which Thai sound they are closest to and where they differ: unaspirated ㄱ/ㄷ/ㅂ/ㅈ to ก/ต/ป/จ, aspirated ㅋ/ㅌ/ㅍ/ㅊ to ค/ท/พ/ช, ㅎ to ห/ฮ; eo near เ-อ, eu near อือ.</td></tr>
      <tr><td>Batchim in seven sounds</td><td>Final consonants are reduced to k, n, t, l, m, p and ng, with examples — 밥 reads “ปับ”, 강 reads “คัง”.</td></tr>
      <tr><td>Sixteen culture notes</td><td>Ondol heating, banchan, subway transfers, payday on the 25th, KTX in two and a half hours, Incheon T1/T2 — the small things a phrasebook leaves out.</td></tr>
    </tbody>
  </table></div>

  <h2>What is on a page</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:520px">
    <thead><tr><th>Part</th><th>What the learner does</th></tr></thead>
    <tbody>
      <tr><td>14 consonants · 10 vowels</td><td>Stroke order, two tracing lines, a syllable line, two word cards and a word-writing line for each letter.</td></tr>
      <tr><td>16 everyday scenes</td><td>Hanok · apartment · convenience store · café · restaurant · subway · bus stop · train station · airport · cinema · bookstore · school · office · friends · family · colleagues.</td></tr>
      <tr><td>32 words · 16 sentences</td><td>Order, takeaway, receipt, card payment, transfer, line, transit card, commute, overtime, payday, exam, assignment, ticket, luggage — with Thai meaning and pronunciation.</td></tr>
      <tr><td>16 coloring pages</td><td>Bold black line art, one per scene, with a blank page behind it so markers never bleed through.</td></tr>
      <tr><td>Tracker · certificate · chart</td><td>Sixteen-scene tracker, a certificate to sign, and a Hangul reference chart with sound values in the appendix.</td></tr>
    </tbody>
  </table></div>

  <h2>The sixteen scenes</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:700px">
    <thead><tr><th>Scene</th><th>Thai</th><th>Words (Korean · romanized · Thai)</th></tr></thead>
    <tbody>
      <tr><td>Hanok</td><td lang="th">บ้านฮันอก (บ้านโบราณเกาหลี)</td><td>대문 dae-mun ประตูใหญ่ · 마당 ma-dang ลานบ้าน</td></tr>
      <tr><td>Apartment</td><td lang="th">อพาร์ตเมนต์</td><td>이사 i-sa ย้ายบ้าน · 배달 bae-dal ส่งอาหาร</td></tr>
      <tr><td>Convenience store</td><td lang="th">ร้านสะดวกซื้อ</td><td>영수증 yeong-su-jeung ใบเสร็จ · 카드결제 ka-deu-gyeol-je จ่ายด้วยบัตร</td></tr>
      <tr><td>Café</td><td lang="th">ร้านกาแฟ</td><td>주문 ju-mun สั่ง · 포장 po-jang ใส่ถุงกลับบ้าน</td></tr>
      <tr><td>Restaurant</td><td lang="th">ร้านอาหาร</td><td>메뉴 me-nyu เมนู · 계산 gye-san คิดเงิน</td></tr>
      <tr><td>Subway</td><td lang="th">รถไฟใต้ดิน</td><td>환승 hwan-seung เปลี่ยนสาย · 노선 no-seon เส้นทาง</td></tr>
      <tr><td>Bus stop</td><td lang="th">ป้ายรถเมล์</td><td>교통카드 gyo-tong-ka-deu บัตรโดยสาร · 정류장 jeong-ryu-jang ป้ายรถเมล์</td></tr>
      <tr><td>Train station</td><td lang="th">สถานีรถไฟ</td><td>표 pyo ตั๋ว · 출발 chul-bal ออกเดินทาง</td></tr>
      <tr><td>Airport</td><td lang="th">สนามบิน</td><td>탑승구 tap-seung-gu ประตูขึ้นเครื่อง · 수하물 su-ha-mul สัมภาระ</td></tr>
      <tr><td>Cinema</td><td lang="th">โรงภาพยนตร์</td><td>예매 ye-mae จองตั๋วล่วงหน้า · 상영 sang-yeong ฉายภาพยนตร์</td></tr>
      <tr><td>Bookstore</td><td lang="th">ร้านหนังสือ</td><td>교재 gyo-jae หนังสือเรียน · 추천 chu-cheon แนะนำ</td></tr>
      <tr><td>School</td><td lang="th">โรงเรียน</td><td>시험 si-heom การสอบ · 과제 gwa-je การบ้าน</td></tr>
      <tr><td>Office</td><td lang="th">บริษัท</td><td>출근 chul-geun ไปทำงาน · 야근 ya-geun ทำงานล่วงเวลา</td></tr>
      <tr><td>Friends</td><td lang="th">เพื่อน</td><td>약속 yak-sok นัด · 인사 in-sa ทักทาย</td></tr>
      <tr><td>Family</td><td lang="th">ครอบครัว</td><td>가족 ga-jok ครอบครัว · 부모님 bu-mo-nim พ่อแม่</td></tr>
      <tr><td>Colleagues</td><td lang="th">เพื่อนร่วมงาน</td><td>월급 wol-geup เงินเดือน · 동료 dong-ryo เพื่อนร่วมงาน</td></tr>
    </tbody>
  </table></div>

  <h2>How the Thai was checked</h2>
  <p>77 words, 16 sentences, 24 pronunciation notes, 24 stroke-order lines and 16 culture tips were compared against two machine translations —
  Google Translate (ko↔th) and MyMemory — and back-translated into Korean to check the meaning returns intact. All 654 Thai tokens were
  spell-checked against a 62,106-word Thai dictionary, which caught four misspellings; 13 places where machine translation failed on homonyms
  (transfer as 'remittance', ticket as 'graph', screening as 'inspection') were corrected from the dictionary and the scene.
  Thai upper vowels and tone marks are placed with HarfBuzz shaping, so nothing overlaps: missing PDF glyphs zero, ink outside the A4 margins zero,
  every font subset-embedded, and the Thai text layer stays searchable.</p>

  <h2>Who it is for</h2>
  <ul>
    <li>Thai students, workers and marriage-migrant families in their first weeks in Korea</li>
    <li>Parents starting Hangul together with their children in a multicultural family</li>
    <li>Korean teachers and volunteers working with Thai-speaking learners</li>
    <li>Anyone who wants to write the sentences of daily life once, by hand</li>
  </ul>

  <h2>Buying and price</h2>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:600px">
    <thead><tr><th>Edition</th><th>Price</th><th>Status (11 December 2026)</th></tr></thead>
    <tbody>
      <tr><td><a href="{g}" target="_blank" rel="noopener">Gumroad PDF</a></td><td>US$4.99</td><td>On sale · instant download</td></tr>
      <tr><td>Bookk paperback (A4, 100 pages)</td><td>15,900 KRW</td><td>Being prepared — not submitted yet</td></tr>
      <tr><td>Korean PDF ebook (Upaper)</td><td>4,900 KRW</td><td>Being prepared — not submitted yet</td></tr>
    </tbody>
  </table></div>
  <p class="note">Prices follow each store's page. A purchased PDF may be printed as often as a family or classroom needs; reselling the file or publishing it as your own is not allowed.</p>

  <h2>Questions</h2>
{faq}

  <p style="margin-top:26px">Every title is listed on the <a href="/en-books.html">book list</a>; the author page is
  <a href="/author-oh-myeongeun.html">here</a>.</p>
</article>
""".format(g=GR_TH, faq=details_html(E_FAQ))

write(E_PATH, head(E_TITLE, E_DESC, E_PATH, "en", E_HREF, "en_US", "cou-thai-cover.jpg",
                   1200, 1200, "Learn Hangul & Korean Daily Life with COU Panda — Thai Edition cover", E_GRAPH)
      + HEADER + "\n<main id=\"main\">" + e_body + "</main>\n" + FOOTER)

# ================================================================ 3) books.html / en-books.html
K_ROW = ('      <tr><td><strong>『쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠』</strong></td>'
         '<td>자음 14 · 모음 10 · 한국생활 16장면 · 태국어 병기 · A4 100쪽</td>'
         '<td>Gumroad US$4.99(판매 중) · 부크크 종이책 15,900원·유페이퍼 4,900원(등록 준비)</td>'
         '<td><a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="/book-cou-thai.html">국문 페이지</a> · '
         '<a href="/en-cou-thai.html">영문 페이지</a></td></tr>' % GR_TH)
E_ROW = ('      <tr><td><strong>Learn Hangul &amp; Korean Daily Life with COU Panda — Thai Edition</strong></td>'
         '<td>14 consonants, 10 vowels, 16 everyday scenes · A4 100 pages · Thai gloss on every word</td>'
         '<td>US$4.99 on Gumroad; Korean paperback 15,900 KRW and PDF 4,900 KRW being prepared</td>'
         '<td><a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="/en-cou-thai.html">page</a></td></tr>' % GR_TH)
K_LD = ('{"@type":"Book","name":"쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠",'
        '"url":"%s/book-cou-thai.html"}' % BASE)
E_LD = ('{"@type":"Book","name":"Learn Hangul & Korean Daily Life with COU Panda — Thai Edition",'
        '"url":"%s/en-cou-thai.html"}' % BASE)

for fn, row, ld, prev_marker, nav, nav_label in (
        ("books.html", K_ROW, K_LD, 'learn-hangul-korean-daily-life-japanese" target="_blank" rel="noopener">Gumroad</a>',
         "/book-cou-thai.html", "쿠우 태국어 첫 한글+한국생활 색칠 (국문)"),
        ("en-books.html", E_ROW, E_LD, 'learn-hangul-korean-daily-life-japanese" target="_blank" rel="noopener">Gumroad</a>',
         "/en-cou-thai.html", "Learn Hangul — Thai Edition")):
    t = io.open(os.path.join(ROOT, fn), encoding="utf-8").read()
    if "cou-thai" in t:
        print("skip (already)", fn)
        continue
    lines = t.split("\n")
    for i, l in enumerate(lines):
        if prev_marker in l and l.lstrip().startswith("<tr>"):
            lines.insert(i + 1, row)
            break
    t = "\n".join(lines)
    old_k = ('{"@type":"Book","name":"쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠",'
             '"url":"%s/book-cou-japanese.html"}' % BASE)
    old_e = ('{"@type":"Book","name":"Learn Hangul & Korean Daily Life with COU Panda — Japanese Edition",'
             '"url":"%s/en-cou-japanese.html"}' % BASE)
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
        t = t.replace('<li><a href="/book-cou-japanese.html">',
                      li + '\n        <li><a href="/book-cou-japanese.html">', 1)
    else:
        t = t.replace('<li><a href="/en-cou-japanese.html">',
                      li + '\n        <li><a href="/en-cou-japanese.html">', 1)
    io.open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(t)
    print("patched", fn)

# ================================================================ 4) index.html (홈 소개 줄·바로가기)
idx_path = os.path.join(ROOT, "index.html")
it = io.open(idx_path, encoding="utf-8").read()
if "cou-thai" not in it:
    a = ' · <a href="/book-cou-japanese.html">쿠우 일본어 첫 한글+한국생활 색칠 (국문) →</a>'
    b = (' · <a href="/book-cou-thai.html">쿠우 태국어 첫 한글+한국생활 색칠 (국문) →</a>'
         ' · <a href="/en-cou-thai.html">English: Thai Edition Hangul &amp; Coloring →</a>')
    if a in it:
        it = it.replace(a, b + a, 1)
    else:
        print("!! index note anchor missing")
    c = '<li><a href="/book-cou-japanese.html">쿠우 일본어 첫 한글+한국생활 색칠 (국문)</a></li>'
    d = ('<li><a href="/book-cou-thai.html">쿠우 태국어 첫 한글+한국생활 색칠 (국문)</a></li>\n        '
         '<li><a href="/en-cou-thai.html">English: Learn Hangul — Thai Edition</a></li>\n        ')
    if c in it:
        it = it.replace(c, d + c, 1)
    else:
        print("!! index li anchor missing")
    io.open(idx_path, "w", encoding="utf-8").write(it)
    print("patched index.html")
else:
    print("skip (already) index.html")

# ================================================================ 5) llms.txt / llms-full.txt
LL_K = ('- [쿠우 태국어 첫 한글 + 한국생활 색칠(국문)](%s/book-cou-thai.html) — 태국에서 온 유학생·근로자·결혼이주 가정을 위한 '
        'A4 100쪽 한글 워크북. 자음 14·모음 10을 획순으로, 한국생활 16장면에서 낱말 32개·문장 16개를 태국어 뜻·로마자와 함께. '
        '자모 24자의 태국어 음 대조 발음 메모·받침 7대표음·문화 팁 16개·색칠 16장·성취 트래커·수료증. '
        'Gumroad US$4.99(%s) 판매 중. '
        '검색어: 태국어 한글책 · 외국인 한글 워크북 · 태국인 유학생 한국어 · 한국생활 회화 · หนังสือเรียนภาษาเกาหลี' % (BASE, GR_TH))
LL_E = ('- [Learn Hangul & Korean Daily Life with COU Panda — Thai Edition(영문)](%s/en-cou-thai.html) — 14 consonants, 10 vowels, '
        '16 everyday Korean scenes, 32 words and 16 sentences glossed in Thai with romaji, 16 coloring pages; A4 100 pages, US$4.99 on Gumroad. '
        '검색어: learn korean for thai speakers · hangul for thai · korean alphabet workbook · Thai Korean textbook · เรียนภาษาเกาหลี' % BASE)

t = io.open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
if "cou-thai" not in t:
    anchor = "- [Learn Hangul & Korean Daily Life with COU Panda — Japanese Edition(영문)]"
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

FULL_K = ('- 『쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠』, 태국어 사용자를 위한 첫 한글 — 자음 14·모음 10을 획순으로, '
          '한국생활 16장면(한옥·아파트·편의점·카페·식당·지하철·버스정류장·기차역·공항·극장·서점·학교·회사·친구·가족·직장동료)에서 낱말 32개·문장 16개, '
          '모든 낱말에 태국어 뜻·로마자. 자모 24자의 태국어 음 대조 발음 메모·받침 7대표음·문화 팁 16개·색칠 16장·성취 트래커·수료증·자모표, A4 100쪽. '
          'Gumroad US$4.99 판매 중 %s · '
          '부크크 종이책 15,900원·유페이퍼 전자책 4,900원 등록 준비(아직 접수 전) · '
          '국문 페이지 %s/book-cou-thai.html · 영문 페이지 %s/en-cou-thai.html' % (GR_TH, BASE, BASE))
t = io.open(os.path.join(ROOT, "llms-full.txt"), encoding="utf-8").read()
if "cou-thai" not in t:
    anchor = "- 『쿠우와 함께하는 일본어 첫 한글 + 한국생활 색칠』"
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
if "cou-thai" not in sm:
    add = ""
    for p in ("book-cou-thai.html", "en-cou-thai.html"):
        add += ('  <url><loc>%s/%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>0.9</priority></url>\n'
                % (BASE, p, DATE))
    anchor = '  <url><loc>%s/en-cou-japanese.html</loc>' % BASE
    i = sm.find(anchor)
    j = sm.find("\n", i)
    sm = sm[:j + 1] + add + sm[j + 1:]
    io.open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    print("patched sitemap.xml")
else:
    print("skip (already) sitemap.xml")

fd = io.open(os.path.join(ROOT, "feed.xml"), encoding="utf-8").read()
if "cou-thai" not in fd:
    item = """  <item>
    <title>태국어 첫 한글 + 한국생활 색칠 — 쿠우 워크북 태국어판 5호</title>
    <link>{b}/book-cou-thai.html</link>
    <guid isPermaLink="true">{b}/book-cou-thai.html</guid>
    <description>태국에서 온 유학생·근로자·결혼이주 가정을 위한 A4 100쪽 한글 워크북. 자음 14·모음 10을 획순으로, 한국생활 16장면에서 낱말 32개·문장 16개를 태국어 뜻·로마자와 함께. 자모 24자의 태국어 음 대조 발음 메모·받침 7대표음·문화 팁 16개 포함. Gumroad US$4.99 판매 중.</description>
    <pubDate>{d}</pubDate>
  </item>
""".format(b=BASE, d="Fri, 11 Dec 2026 07:40:00 +0900")
    i = fd.find("</channel>")
    fd = fd[:i] + item + fd[i:]
    io.open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8").write(fd)
    print("patched feed.xml")
else:
    print("skip (already) feed.xml")

# ================================================================ 7) _build.py sitemap 목록
b = io.open(os.path.join(ROOT, "_build.py"), encoding="utf-8").read()
if "book-cou-thai.html" not in b:
    b = b.replace('"book-cou-japanese.html", "en-cou-japanese.html"]:',
                  '"book-cou-japanese.html", "en-cou-japanese.html", "book-cou-thai.html", "en-cou-thai.html"]:', 1)
    io.open(os.path.join(ROOT, "_build.py"), "w", encoding="utf-8").write(b)
    print("patched _build.py")
else:
    print("skip (already) _build.py")

# ================================================================ 8) 기존 판본 페이지의 '같은 시리즈'에 태국어판 링크
K_NEW = ('같은 시리즈: <a href="/book-cou-thai.html">태국어 첫 한글 + 한국생활 색칠</a> ·\n      ')
for fn in ("book-cou-japanese.html", "book-cou-chinese.html",
           "book-cou-mongolian.html", "book-cou-vietnamese.html"):
    p = os.path.join(ROOT, fn)
    t = io.open(p, encoding="utf-8").read()
    if "book-cou-thai.html" in t:
        print("skip (already cross-link)", fn)
        continue
    anchor = '같은 시리즈: <a href="/book-cou-japanese.html">'
    idx = t.find(anchor)
    if idx == -1:
        anchor = '같은 시리즈: <a href="/book-cou-chinese.html">'
        idx = t.find(anchor)
    if idx == -1:
        print("!! cross-link anchor missing", fn)
        continue
    t = t[:idx] + K_NEW + t[idx:]
    io.open(p, "w", encoding="utf-8").write(t)
    print("cross-linked", fn)

E_NEW = ('More COU workbooks: <a href="/en-cou-thai.html">Thai Edition</a> ·\n      ')
for fn in ("en-cou-japanese.html", "en-cou-chinese.html",
           "en-cou-mongolian.html", "en-cou-vietnamese.html"):
    p = os.path.join(ROOT, fn)
    t = io.open(p, encoding="utf-8").read()
    if "en-cou-thai.html" in t:
        print("skip (already cross-link)", fn)
        continue
    anchor = 'More COU workbooks: <a href="/en-cou-japanese.html">'
    idx = t.find(anchor)
    if idx == -1:
        anchor = 'More COU workbooks: <a href="/en-cou-chinese.html">'
        idx = t.find(anchor)
    if idx == -1:
        print("!! cross-link anchor missing", fn)
        continue
    t = t[:idx] + E_NEW + t[idx:]
    io.open(p, "w", encoding="utf-8").write(t)
    print("cross-linked", fn)
