# -*- coding: utf-8 -*-
"""2026-12-19 — 『CHOSEOL』 Kindle 무료 프로모션(12-13~12-18 16:59 KST) 종료 후속 정리 (멱등).

무엇을 하나
 1) 5개 페이지(index·books·en-books·book-choseol·en-choseol)의 #promo-free-1213 배너 제거
 2) 정상가 복구 — Kindle US$2.99 · Paperback US$8.99, en-choseol JSON-LD price "0.00" → "2.99"
 3) 나머지 공개 페이지(hanok-mornings·cou-hangul-fr-es-pt·author-oh-myeongeun)·feed.xml의
    무료/기간 문구를 유료($2.99) 문구로 교체하거나 삭제
 4) llms.txt·llms-full.txt 의 '지금 무료' 머리 블록을 유료 안내로 교체

_build.py 는 이 배너·무료 문구를 만들지 않는다(_build.py 안에 promo-free/16:59/0.00 문자열 0건).
HAND_PATCHED_PAGES(book-choseol·en-choseol 등)는 _build.py 가 다시 쓰지 않으므로,
이 스크립트는 빌드 뒤에 한 번 돌리는 용도다. 여러 번 돌려도 결과는 같다.
"""
import io
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

changed = {}
warn = []


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)


def cut_block(s, start_marker, end_marker="</div></div>"):
    """start_marker 가 있는 줄의 시작부터 end_marker 끝까지(뒤 빈 줄 포함) 잘라낸다."""
    i = s.find(start_marker)
    if i < 0:
        return s, 0
    a = s.rfind("\n", 0, i) + 1          # 줄 시작
    j = s.find(end_marker, i)
    if j < 0:
        warn.append("cut_block: end_marker 없음 " + start_marker[:40])
        return s, 0
    b = j + len(end_marker)
    while b < len(s) and s[b] == "\n":
        b += 1
    if a > 0 and s[a - 1] == "\n" and s[a:a + 1] == "\n":
        a -= 1
    return s[:a] + s[b:], 1


def cut_span(s, start_marker, end_marker):
    """start_marker ~ end_marker(포함) 사이를 한 번 잘라낸다. 없으면 0."""
    i = s.find(start_marker)
    if i < 0:
        return s, 0
    j = s.find(end_marker, i)
    if j < 0:
        warn.append("cut_span: end 없음 " + start_marker[:50])
        return s, 0
    b = j + len(end_marker)
    return s[:i] + s[b:], 1


def edit(name, pairs):
    s = read(name)
    n = 0
    for old, new in pairs:
        c = s.count(old)
        if c == 0:
            continue
        if c > 1 and old not in getattr(edit, "allow_multi", ()):
            warn.append("%s: '%s…' %d회 — 건너뜀" % (name, old[:40], c))
            continue
        s = s.replace(old, new)
        n += 1
    if n:
        write(name, s)
        changed[name] = changed.get(name, 0) + n


def subn(name, pattern, repl, expect=1, flags=0):
    s = read(name)
    s2, k = re.subn(pattern, repl, s, flags=flags)
    if k == 0:
        return
    if expect is not None and k != expect:
        warn.append("%s: regex %s → %d회(예상 %d) 건너뜀" % (name, pattern[:60], k, expect))
        return
    write(name, s2)
    changed[name] = changed.get(name, 0) + k


# ---------------------------------------------------------------- 1) 배너 제거
for f in ("index.html", "books.html", "en-books.html", "book-choseol.html", "en-choseol.html"):
    s = read(f)
    if 'id="promo-free-1213"' in s:
        s, k = cut_block(s, '<div class="wrap" id="promo-free-1213"')
        write(f, s)
        changed[f] = changed.get(f, 0) + k

# ---------------------------------------------------------------- 2) books.html
edit("books.html", [
    ("<b>아마존 Kindle Free 아시아 시·자연 시 2개 부문 1위 (2026년 12월)</b>",
     "<b>아마존 Kindle 아시아 시·자연 시 2개 부문 1위 (2026년 12월)</b>"),
    ("Kindle 무료(12/13 17:00~12/18 16:59) → 이후 $2.99 · Paperback $8.99 (아마존)",
     "Kindle $2.99 · Paperback $8.99 (아마존)"),
    ("CHOSEOL Kindle 무료(12/13~17)·이후 $2.99·Paperback $8.99 ·",
     "CHOSEOL Kindle $2.99·Paperback $8.99 ·"),
    ("Reddit u/MyeongeunOh</a> — r/FreeEBOOKS 무료 나눔 글.",
     "Reddit u/MyeongeunOh</a> — r/FreeEBOOKS 소개 글."),
])

# ---------------------------------------------------------------- 3) en-books.html
edit("en-books.html", [
    ("Kindle US$0.00 on 13–17 Dec 2026 (then $2.99) · Paperback $8.99 (Amazon)",
     "Kindle $2.99 · Paperback $8.99 (Amazon)"),
    ("CHOSEOL Kindle free 13–17 Dec 2026 (then $2.99) · Paperback $8.99 ·",
     "CHOSEOL Kindle $2.99 · Paperback $8.99 ·"),
    ("The Kindle edition of <em>CHOSEOL: The First Snow</em> is US$0.00 from December 13 to 17.",
     "The Kindle edition of <em>CHOSEOL: The First Snow</em> is US$2.99."),
    ("<b>#1 in Asian Poetry &amp; #1 in Poetry About Nature</b> (Kindle Free, Dec 2026) on the Amazon Kindle Store category lists",
     "<b>#1 in Asian Poetry &amp; #1 in Poetry About Nature</b> (Amazon Kindle Store category lists, Dec 2026)"),
    ("The Kindle edition is free through December 17, 11:59 PM Pacific (December 18, 16:59 KST) and US$2.99 after that.",
     "The Kindle edition is US$2.99."),
])

# ---------------------------------------------------------------- 4) book-choseol.html
edit("book-choseol.html", [
    ("<b>아마존 Kindle Free 아시아 시·자연 시 2개 부문 1위 (2026년 12월)</b>",
     "<b>아마존 Kindle 아시아 시·자연 시 2개 부문 1위 (2026년 12월)</b>"),
    ("영문판 Kindle은 지금 아마존에서 무료(12월 18일 16:59 KST까지)이며 이후 $2.99입니다.",
     "영문판 Kindle은 아마존에서 $2.99입니다."),
    ("영문판 Kindle은 12월 18일 16:59 KST까지 0원이고 이후 $2.99입니다.",
     "영문판 Kindle은 $2.99입니다."),
])
# '무료 기간을 알린 곳' 문단(시집 소개 글·영상 링크가 섞인 홍보 안내 문단)을 통째로 뺀다.
s = read("book-choseol.html")
if "<b>무료 기간(12/13~17 미국 태평양시간, 한국시간 12/18 16:59까지)을 알린 곳</b>" in s:
    s, k = cut_span(s, '<p class="note" style="margin-top:10px"><b>무료 기간(12/13~17',
                    "도 남겼습니다.</p>")
    if k:
        s = s.replace("\n\n\n", "\n\n")
        write("book-choseol.html", s)
        changed["book-choseol.html"] = changed.get("book-choseol.html", 0) + k

# ---------------------------------------------------------------- 5) en-choseol.html
# JSON-LD offer: price 0.00 → 2.99, validFrom/validThrough 제거
s = read("en-choseol.html")
if '"price":"0.00"' in s:
    old = re.search(r'"offers":\{[^{}]*"price":"0\.00"[^{}]*\}', s)
    if old:
        blk = old.group(0)
        print("JSON-LD offer before:", blk[:400])
        new = re.sub(r'"price":"0\.00"', '"price":"2.99"', blk)
        new = re.sub(r',"validFrom":"[^"]*"', '', new)
        new = re.sub(r',"validThrough":"[^"]*"', '', new)
        s = s.replace(blk, new)
        write("en-choseol.html", s)
        changed["en-choseol.html"] = changed.get("en-choseol.html", 0) + 1
        print("JSON-LD offer after :", new[:400])

edit("en-choseol.html", [
    ("Open the book anywhere and read one more to see whether the night feels a little less loud. When the free window closes on Dec 17 at 11:59 PM PT (Dec 18, 16:59 in Seoul), the Kindle edition returns to US$2.99. Until then, the whole book can be yours for nothing.</p>",
     "Open the book anywhere and read one more to see whether the night feels a little less loud. The Kindle edition is US$2.99 and the paperback US$8.99.</p>"),
    ("<b>Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST) — Free on Kindle ($2.99 after)</b> · paperback US$8.99",
     "<b>Kindle US$2.99</b> · paperback US$8.99"),
    ('"priceValidUntil":"2026-12-17",', ''),
    ('"description":"Free Kindle promotion, 13-17 December 2026 (US Pacific Time), no Kindle Unlimited subscription needed; US$2.99 afterwards."',
     '"description":"Kindle eBook US$2.99 (ASIN B0HTKHCX8T); paperback US$8.99 (ISBN 979-8-14872-663-0, ASIN B0HV2M4N6R)."'),
    ("Read the other 130 poems free on Kindle →",
     "Read the other 130 poems on Kindle · US$2.99 →"),
    ("  borrowed in Kindle Unlimited and can be offered free for up to five days during a promotion. The\n",
     "  borrowed in Kindle Unlimited at no extra cost. The\n"),
    ("979-8-14872-663-0. The free-Kindle promotion of 13&ndash;17 December 2026 was also submitted to the free tiers of\n  <a href=\"https://www.freebooksy.com/editorial-submissions/\" target=\"_blank\" rel=\"noopener\">Freebooksy</a>, Bookzio, NewFreeKindleBooks, OHFB, ContentMo and Discount Book Man\n  (free listings, placement not guaranteed). <a href=\"https://contentmo.com/\" target=\"_blank\" rel=\"noopener\">ContentMo</a> carried the book in its free-eBooks roundup on 14 December 2026.\n  Sale and price remain with the retailers.</p>",
     "979-8-14872-663-0. Sale and price remain with the retailers.</p>"),
    ("<a href=\"https://www.tumblr.com/gomgomhipoems\" target=\"_blank\" rel=\"noopener\">Tumblr (gomgomhipoems)</a> — the poem and the free window, the coloring book, the K-Wave Hangul workbook, the used-iPhone field kit and the OST.",
     "<a href=\"https://www.tumblr.com/gomgomhipoems\" target=\"_blank\" rel=\"noopener\">Tumblr (gomgomhipoems)</a> — the poem, the coloring book, the K-Wave Hangul workbook, the used-iPhone field kit and the OST."),
    ("The Kindle edition is free until Dec 17, 11:59 PM PT (Dec 18, 16:59 KST) and US$2.99 after that.",
     "The Kindle edition is US$2.99."),
])

# FR/ES/PT 안내 li(제목에 gratuit 가 든 글) 삭제
s = read("en-choseol.html")
i = s.find('<li><b>En français · En español · Em português</b>')
if i >= 0:
    j = s.find("</li>", i)
    s = s[:i] + s[j + 5:]
    s = s.replace("\n      \n", "\n")
    write("en-choseol.html", s)
    changed["en-choseol.html"] = changed.get("en-choseol.html", 0) + 1

# 'Where the free edition was announced' + 'Also written up' 두 문단 삭제
s = read("en-choseol.html")
if "<b>Where the free edition was announced (14 December 2026)</b>" in s:
    s, k1 = cut_span(s, '  <p class="note" style="margin-top:10px"><b>Where the free edition was announced',
                    "while the Kindle promotion runs to 17 December (Pacific).</p>\n")
    s, k2 = cut_span(s, '  <p class="note" style="margin-top:10px"><b>Also written up on 14 December 2026</b>',
                    "with suggested listening orders (14 December 2026).</p>\n")
    s = s.replace("\n\n\n", "\n\n")
    write("en-choseol.html", s)
    changed["en-choseol.html"] = changed.get("en-choseol.html", 0) + 1

# ---------------------------------------------------------------- 6) hanok-mornings.html
edit("hanok-mornings.html", [
    ("Kindle US$2.99, 종이책 US$8.99. 2026년 12월 13~17일 Kindle 무료 프로모션 예정.",
     "Kindle US$2.99, 종이책 US$8.99."),
])

# ---------------------------------------------------------------- 7) cou-hangul-fr-es-pt.html
edit("cou-hangul-fr-es-pt.html", [
    ('<a href="#choseol">Poetry (free on Kindle)</a>', '<a href="#choseol">Poetry</a>'),
    ("Meanwhile — poetry free on Kindle (until 18 December 2026, 16:59 KST)", "Meanwhile — poetry in English"),
    ("<b>CHOSEOL: The First Snow</b> — 132 short Korean poems in English translation, six parts, 178 pages, the Korean title kept beside every poem. Free on Kindle in every Amazon store until 18 December 2026, 16:59 Korean time; it returns to US$2.99 afterwards.",
     "<b>CHOSEOL: The First Snow</b> — 132 short Korean poems in English translation, six parts, 178 pages, the Korean title kept beside every poem. Kindle edition US$2.99 in every Amazon store; paperback US$8.99."),
    ("Amazon.com (Kindle, free)", "Amazon.com (Kindle, US$2.99)"),
    ("The poems are published in Korean; the Kindle edition is the English translation. Free promotion runs 13–18 December 2026 in all Amazon stores.",
     "The poems are published in Korean; the Kindle edition is the English translation."),
])

# ---------------------------------------------------------------- 8) author-oh-myeongeun.html
edit("author-oh-myeongeun.html", [
    ("「눈」의 한 줄과 시집 무료 기간(12/13~17 태평양시간) 안내, 『Hanok Mornings』 48장",
     "「눈」의 한 줄, 『Hanok Mornings』 48장"),
    ("「Don't scroll…」·시집 무료 기간·한옥 48장",
     "「Don't scroll…」·한옥 48장"),
    ('<tr><td><a href="https://rentry.co/choseol-free-kindle-fixu" target="_blank" rel="noopener">Rentry — 무료 기간 영문 안내</a></td><td>CHOSEOL: The First Snow 무료 기간(12/13~17 태평양시간)·Kindle·Paperback·OST·중고폰 키트 무료 체크리스트를 한 장에 정리한 영문 문서</td></tr>\n',
     ""),
    ("「Cheotnun: What Korea’s First Snow Taught Me About Writing」(시집 소개·무료 기간 안내)",
     "「Cheotnun: What Korea’s First Snow Taught Me About Writing」(시집 소개)"),
])

# ---------------------------------------------------------------- 9) feed.xml
edit("feed.xml", [
    (" 영문판 CHOSEOL — A Transcription Notebook은 US$2.99입니다. 같은 날부터 5일간 영문 시집 CHOSEOL: The First Snow의 Kindle판이 무료(12/13 17:00 ~ 12/18 16:59 KST)입니다.</description>",
     " 영문판 CHOSEOL — A Transcription Notebook은 US$2.99입니다. 영문 시집 CHOSEOL: The First Snow의 Kindle판은 US$2.99입니다.</description>"),
])


LLMS_TOP_NEW = """## 지금 읽는 방법 — CHOSEOL: The First Snow (Kindle US$2.99 · Paperback US$8.99)
- 영문 시집 **CHOSEOL: The First Snow**(132편, 178쪽 · 2026년 12월 7일 아마존 출간)의 Kindle판은 **US$2.99**(ASIN B0HTKHCX8T) https://www.amazon.com/dp/B0HTKHCX8T · 종이책(Paperback)은 **US$8.99**(ISBN 979-8-14872-663-0 · ASIN B0HV2M4N6R) https://www.amazon.com/dp/B0HV2M4N6R.
- 영문 전자책은 **KDP Select(90일 독점)**이라 Kindle에서만 읽을 수 있습니다(Kindle Unlimited 회원은 추가 비용 없이 읽습니다). (Gumroad의 영문 132편 EPUB+PDF US$1+ 상품은 2026-12-17 KDP Select 독점 안전 조치로 비공개 전환했고, 사이트 안내도 제거했습니다.)
- **아마존 Kindle 아시아 시·자연 시 2개 부문 1위 (2026년 12월, 아마존 상품 페이지 실측 — Amazon 순위는 수시로 변동)** — 영문 표기 **#1 in Asian Poetry & #1 in Poetry About Nature (Amazon Kindle Store, Dec 2026)**.
- **무료 맛보기 PDF(2026-12-16 신설 · 2026-12-17 3판, $0)** — 시 3편을 국문 원문과 영문 번역으로 나란한 9쪽 A5 PDF. 「눈」/Snow · 「고양이별」/Cat Star · 「사랑의 문법」/The Grammar of Love, 그리고 나머지 129편을 찾는 안내. 결제 없이 $0으로 받고 그대로 나눠 줄 수 있습니다: https://gomgomhimusic.gumroad.com/l/choseol-six-poems-free — 이메일·계정 없이 바로 받는 직링크도 있습니다: https://newlife0214509-ome.github.io/choseol-six-poems-free-sample.pdf (92,458B)
- 같은 책: 종이책 US$8.99(ASIN B0HV2M4N6R) · 국문 종이책 15,000원(부크크) · 국문 전자책 4,900원(유페이퍼, 2026-12-18 14:50 판매 개시) · 『초설 필사 노트』 2,900원(유페이퍼, 판매 중) · 영문 필사 노트 US$2.99(Gumroad).
- 소개와 시 5편 전문(맨 위에 「First Snow」·「Letting Go」 바로 읽기): https://newlife0214509-ome.github.io/en-choseol.html

"""

LBF_TOP_NEW = """## 00. 지금 읽는 방법 — CHOSEOL: The First Snow (Kindle US$2.99 · Paperback US$8.99)
- 영문 시집 **CHOSEOL: The First Snow**(132편, 178쪽)의 Kindle판은 **US$2.99**(ASIN B0HTKHCX8T) https://www.amazon.com/dp/B0HTKHCX8T · 종이책(Paperback) **US$8.99**(ISBN 979-8-14872-663-0, ASIN B0HV2M4N6R) https://www.amazon.com/dp/B0HV2M4N6R. Kindle Unlimited 회원은 추가 비용 없이 읽습니다.
- 같은 책: 종이책 US$8.99(ASIN B0HV2M4N6R) · 국문 종이책 15,000원(부크크) · 국문 전자책 4,900원(유페이퍼, 2026-12-18 14:50 판매 개시) · 『초설 필사 노트』 2,900원(유페이퍼, 판매 중) · 영문 필사 노트 US$2.99(Gumroad).
- 소개와 시 5편 전문(맨 위에 「First Snow」·「Letting Go」 바로 읽기): https://newlife0214509-ome.github.io/en-choseol.html

"""


def replace_section(s, head, new_block):
    i = s.find(head)
    if i < 0:
        return s, 0
    j = s.find("\n## ", i + 1)
    if j < 0:
        j = len(s)
    return s[:i] + new_block + s[j + 1:], 1


s = read("llms.txt")
if "## 지금 무료 — CHOSEOL" in s:
    s, k = replace_section(s, "## 지금 무료 — CHOSEOL", LLMS_TOP_NEW)
    write("llms.txt", s)
    changed["llms.txt"] = changed.get("llms.txt", 0) + k

s = read("llms-full.txt")
if "## 00. 지금 무료 — CHOSEOL" in s:
    s, k = replace_section(s, "## 00. 지금 무료 — CHOSEOL", LBF_TOP_NEW)
    write("llms-full.txt", s)
    changed["llms-full.txt"] = changed.get("llms-full.txt", 0) + k

edit("llms.txt", [
    (" — **무료 기간: 2026-12-13 17:00 ~ 2026-12-18 16:59 KST(12/13~17 미 태평양시간), US$0.00, Kindle Unlimited 가입 불필요, 이후 $2.99**", ""),
    ("· **Reddit 무료 나눔 글** https://redd.it/1yk8p8u", "· **Reddit 소개 글** https://redd.it/1yk8p8u"),
    ("**EnAffaire Reads 무료 Kindle 목록**(2026-12-17 라이브 확인, 딜 기간 Dec 15–17 2026, 장르는 2026-12-17 08:41 **Poetry**로 정정 완료 — 접수 때 Literary &amp; Women’s Fiction 오분류)",
     "**EnAffaire Reads 목록**(2026-12-17 라이브 확인, 장르는 2026-12-17 08:41 **Poetry**로 정정 완료)"),
    ("목록 설명에 132편·Kindle 무료 기간(12/13~17 태평양시간) 기재", "목록 설명에 132편 기재"),
])

# 남은 로그 줄 중 『CHOSEOL』 Kindle 무료 프로모션 안내가 박힌 줄은 통째로 뺀다.
PROMO_TOK = re.compile(
    r"16:59|Free on Kindle|free on Kindle|Kindle free|Kindle Free|free-Kindle|free Kindle|free until|free window|free-copy|"
    r"Kindle에서 무료|Kindle 무료|무료 기간|무료 프로모|무료 마감|무료 스토어|무료 창|무료 배포|US\$0\.00|무료로 받기|"
    r"gratuit|gratis|kostenlos|無料|0円|free 13|free today|무료 3일|무료 마지막|free on", re.I)

# 프로모션 기간·무료 빠진 로그에서 남은 부분 수정
RESIDUAL = [
    ("각 게시물의 구매 링크는 Kindle `B0HTKHCX8T`(무료 12/13~17 태평양시간)와 공식 영문 페이지입니다.",
     "각 게시물의 구매 링크는 Kindle `B0HTKHCX8T`(US$2.99)와 공식 영문 페이지입니다."),
    ("132편·6부·178쪽, 무료 12/13~17(미 태평양시간)·이후 $2.99, Paperback $8.99,",
     "132편·6부·178쪽, Kindle $2.99, Paperback $8.99,"),
    ("r/FreeEBOOKS 무료 나눔 글 1편", "r/FreeEBOOKS 소개 글 1편"),
    ("무료 프로모션(12/13~17 무료) 제출: Freebooksy 무료 편집 제출(2026-12-08 접수)·Bookzio(12/13~17 확정)·NewFreeKindleBooks(심사 중)·Awesomegang(지정일 게시 예정). ", ""),
    ("무료 샘플·WINTER30·『초설』 Kindle 무료·픽스유 연락처 순서", "무료 샘플·WINTER30·픽스유 연락처 순서"),
    ("무료 기간 영문 안내는 Rentry, ", ""),
    ("— 시집 무료 기간·필사 노트·OST·", "— 시집·필사 노트·OST·"),
    ("Kindle 무료 마감 2026-12-18 16:59 KST(현지 시각 병기), 이후 US$2.99, 페이퍼백 178쪽 US$8.99, 무료 3편 PDF.",
     "페이퍼백 178쪽 US$8.99, 무료 3편 PDF."),
]
for fn in ("llms.txt", "llms-full.txt"):
    s = read(fn)
    n = 0
    for old, new in RESIDUAL:
        if old in s:
            s = s.replace(old, new)
            n += 1
    if n:
        write(fn, s)
        changed[fn] = changed.get(fn, 0) + n
    print(fn, "residual fixes:", n)

# 프로모션 문구가 한 덩어리로 들어간 줄은 남아도 되지만, 통째로 뺄 줄은 여기 적는다.
EXTRA_DROP = (
    "five-days-27-free-downloads-zero-reviews",
    "Telegraph 1면 2종",
    "r/KindleFreebies",
    "last-day-26-readers-took-choseol",
    "last-free-day-26-readers-took-choseol",
)


def drop_promo_lines(name):
    s = read(name)
    lines = s.split("\n")
    keep, dropped = [], []
    for i, l in enumerate(lines, 1):
        if PROMO_TOK.search(l) or any(x in l for x in EXTRA_DROP):
            dropped.append(i)
            continue
        keep.append(l)
    if dropped:
        s2 = "\n".join(keep)
        s2 = re.sub(r"\n{3,}", "\n\n", s2)
        write(name, s2)
        changed[name] = changed.get(name, 0) + len(dropped)
        print(name, "dropped lines:", dropped)


drop_promo_lines("llms.txt")
drop_promo_lines("llms-full.txt")

edit("author-oh-myeongeun.html", [
    ("r/FreeEBOOKS 무료 나눔 글 — 「[Kindle] CHOSEOL: The First Snow — short Korean poems in English, free until Dec 17 (PST)」(플레어 I’m an Author!) · r/ebooksforfree 글(1ykg953).",
     "r/FreeEBOOKS 소개 글 — 「CHOSEOL: The First Snow — short Korean poems in English」(플레어 I’m an Author!) · r/ebooksforfree 글(1ykg953)."),
])
edit("en-founder.html", [
    ("Thirteen posts on the poems, the free Kindle window, the coloring book, the Hangul workbook, the used-iPhone field kit and the OST",
     "Thirteen posts on the poems, the coloring book, the Hangul workbook, the used-iPhone field kit and the OST"),
    ("The r/FreeEBOOKS free-copy post for CHOSEOL (flair: I’m an Author!)",
     "The r/FreeEBOOKS post about CHOSEOL (flair: I’m an Author!)"),
])
edit("en-books.html", [
    ("(the r/FreeEBOOKS free-copy post)", "(the r/FreeEBOOKS post)"),
])

drop_promo_lines("channels.html")

print("changed:", changed)
print("warn:", warn)


# ---------- 11) Field Kit 무료 체크리스트 줄 복원(프로모션 아님) ----------
FK_LLMS_LINE = '- **중고폰 실전 키트 — Payhip 신작 2종(2026-12-11)** — 『Used iPhone Field Kit: Buy a Used iPhone Without Getting Burned』(영문, 62쪽 PDF US Letter 컬러, 직거래 3분 점검 10항목·문구 해독·수리비 손익분기·특약 8종·인쇄용 1장 체크리스트) US$13 https://payhip.com/b/8enUt · 미리보기 https://payhip.com/preview/8enUt · 영문 소개 페이지 https://newlife0214509-ome.github.io/en-field-kit.html · 국문 소개 페이지 https://newlife0214509-ome.github.io/ko-field-kit.html · 『중고폰 실전 키트: 사기당하지 않고 수리비 20~50만 원 아끼는 법』(국문, 62쪽 A4 컬러) US$9.99 https://payhip.com/b/H8aAS (Gumroad https://gomgomhimusic.gumroad.com/l/used-iphone-kit-korean) — 지은이 오명은(픽스유 천안 아이폰수리점 대표 엔지니어), 매장에서 쓰는 판독 기준 그대로. 국문 점검 안내 https://newlife0214509-ome.github.io/used-iphone-check.html · 무료 샘플(FREE: The 10-Point Used iPhone Pre-Buy Checklist, 7쪽 PDF: 인쇄용 1장 체크리스트 + 체크 01·03 전문) US$0.00 https://payhip.com/b/9eXv8 · 영문 본편은 연말 코드 WINTER30으로 30% 할인(US$13→US$9.10) · 영문 Kindle판 US$4.99(2026-12-13 인하) https://www.amazon.com/dp/B0HTKDMSNT · 부품 이력 등급별 감액 기준 무료 공개: 국문 https://fixu-field-notes.blogspot.com/2026/12/unknown-partnon-genuine.html · 영문 https://gomgomhi.bearblog.dev/unknown-part-used-iphone-price/'
FK_LBF_LINE = '- 『Used iPhone Field Kit: Buy a Used iPhone Without Getting Burned』(영문), 『중고폰 실전 키트』(국문) — 직거래 3분 점검 10항목·100점 감점 등급·부품 및 서비스 이력 해독·수리 vs 교체 손익분기·특약 문구 8종·1페이지 인쇄 체크리스트, 62쪽 컬러 PDF, 지은이 오명은(픽스유 대표 엔지니어). 영문 US$13 https://payhip.com/b/8enUt (Gumroad https://gomgomhimusic.gumroad.com/l/used-iphone-field-kit · 미리보기 https://payhip.com/preview/8enUt) · 국문 US$9.99 https://payhip.com/b/H8aAS (Gumroad https://gomgomhimusic.gumroad.com/l/used-iphone-kit-korean) · 영문 소개 페이지 https://newlife0214509-ome.github.io/en-field-kit.html · 국문 소개 페이지 https://newlife0214509-ome.github.io/ko-field-kit.html · 국문 점검 안내 https://newlife0214509-ome.github.io/used-iphone-check.html · 무료 샘플 『FREE: The 10-Point Used iPhone Pre-Buy Checklist』(7쪽 PDF, 인쇄용 1장 체크리스트·체크 01 신체·03 화면 전문·사기꾼이 싫어하는 질문 3) US$0.00 https://payhip.com/b/9eXv8 · 영문 본편 30% 할인 코드 WINTER30(US$13→US$9.10, 2026-12-13 체크아웃 실측) · 영문 Kindle판 US$4.99(2026-12-13 인하) https://www.amazon.com/dp/B0HTKDMSNT'


def restore_fieldkit(name, anchor, line):
    s = read(name)
    if "en-field-kit.html" in s:
        return
    i = s.find(anchor)
    if i < 0:
        warn.append("restore_fieldkit: anchor 없음 " + name)
        return
    j = s.find("\n", i)
    s = s[:j + 1] + line + "\n" + s[j + 1:]
    write(name, s)
    changed[name] = changed.get(name, 0) + 1


if __name__ == "__main__":
    restore_fieldkit("llms.txt", "- **유페이퍼에서 판매 중인 국문 PDF 11종", FK_LLMS_LINE)
    restore_fieldkit("llms-full.txt", "- 아마존 지은이 페이지(공개 중): https://www.amazon.com/author/myeongeunoh", FK_LBF_LINE)
    print("post-run restore done:", changed)
