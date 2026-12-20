# -*- coding: utf-8 -*-
"""2026-12-20 16:30 회차 — 멱등 패치.

1) 스티커 심사 현황 동기화: Stipop 31~35차(31480·31487·31499·31508·31517) → 35팩 Reviewing,
   OGQ Vol.27 성당·사찰·평화 24종(15:40 KST · uid 2116) → Vol.1~27 발송 완료 · 누적 648종.
   대상: _cou_tabs_1220.py · _build_cou_stickers_page_1219.py → cou-stickers.html 재생성 ·
        index.html(cou-tabs 블록 재생성 + 밴드) · books.html · en-books.html · channels.html ·
        llms.txt · llms-full.txt
2) 판매 돌파: feed.xml에 오늘 라이브 KDP 3종 ASIN + Gumroad 신작 8종 RSS item 11건 추가,
   교차 추천 CTA(book-choseol·en-choseol·book-iphone-repair·en-iphone-repair·hanok-mornings·
   en-hanok-mornings)에 새 라이브 보강(새 외부 링크에는 utm 3종), sitemap lastmod 갱신.
"""
import io
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
changed = {}


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub(s, edits, label):
    """멱등 치환: 이미 바뀐 문구(new)가 있으면 건너뛰고, 아니면 old가 정확히 1번 있어야 한다."""
    for old, new in edits:
        if old in s:
            n = s.count(old)
            assert n == 1, "%s: anchor count %d: %r" % (label, n, old[:100])
            s = s.replace(old, new, 1)
        else:
            assert new in s, "%s: anchor missing: %r" % (label, old[:100])
    return s


STIPOP_KO_OLD = "· Solo Home Chores(31468 · 30차) · 31·32차(해외여행·공항 · 교회·기독교 안부) 제출 진행 중"
STIPOP_KO_NEW = ("· Solo Home Chores(31468 · 30차) · Flight &amp; Duty Free(31480 · 31차) · "
                 "Church &amp; Blessing(31487 · 32차) · Catholic &amp; Rosary(31499 · 33차) · "
                 "Temple &amp; Lotus(31508 · 34차) · Peace &amp; Comfort(31517 · 35차)")
STIPOP_EN_OLD = ("· Solo Home Chores (31468 · pack 30) · packs 31 and 32 "
                 "(Overseas Travel &amp; Airport · Church Faith) are being submitted")
STIPOP_EN_NEW = ("· Solo Home Chores (31468 · pack 30) · Flight &amp; Duty Free (31480 · pack 31) · "
                 "Church &amp; Blessing (31487 · pack 32) · Catholic &amp; Rosary (31499 · pack 33) · "
                 "Temple &amp; Lotus (31508 · pack 34) · Peace &amp; Comfort (31517 · pack 35)")

# ---------------------------------------------------------------- generators
s = read("_cou_tabs_1220.py")
orig = s
s = sub(s, [
    ("(2026-12-20 15:45 기준)</small></h3>", "(2026-12-20 16:30 기준)</small></h3>"),
    ("(as of 20 December 2026, 15:45 KST)</small></h3>", "(as of 20 December 2026, 16:30 KST)</small></h3>"),
    ("<b>Stipop Studio</b>: <b>30팩 Reviewing</b>", "<b>Stipop Studio</b>: <b>35팩 Reviewing</b>"),
    ("<b>Stipop Studio</b>: <b>30 packs Reviewing</b>", "<b>Stipop Studio</b>: <b>35 packs Reviewing</b>"),
    (STIPOP_KO_OLD, STIPOP_KO_NEW),
    (STIPOP_EN_OLD, STIPOP_EN_NEW),
    ("<b>NAVER OGQ Market</b>: <b>Vol.1~26 발송 완료</b>(각 24종 · 누적 624종).",
     "<b>NAVER OGQ Market</b>: <b>Vol.1~27 발송 완료</b>(각 24종 · 누적 648종)."),
    ("Vol.27 성당·사찰·평화 24종은 발송 진행 중입니다. 아직 승인된 팩은 없습니다",
     "Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8)은 15:40 KST에 발송해 네이버 메일함(fulab@naver.com) 수신(uid 2116)을 확인했습니다. 아직 승인된 팩은 없습니다"),
    ("<b>NAVER OGQ Market</b>: <b>Vol.1 to 26 sent</b> (24 stickers each · 624 stickers in all).",
     "<b>NAVER OGQ Market</b>: <b>Vol.1 to 27 sent</b> (24 stickers each · 648 stickers in all)."),
    ("Vol.27 Catholic · Temple · Peace (24 stickers) is being sent. No pack has been approved yet",
     "Vol.27 Catholic · Temple · Peace (24 stickers) was emailed on 20 December 2026 at 15:40 KST, received in the store's NAVER mailbox (fulab@naver.com · uid 2116). No pack has been approved yet"),
], "_cou_tabs_1220.py")
if s != orig:
    write("_cou_tabs_1220.py", s)
    changed["_cou_tabs_1220.py"] = 1

s = read("_build_cou_stickers_page_1219.py")
orig = s
s = sub(s, [
    ("(20 December 2026, 15:45 KST)</h2>", "(20 December 2026, 16:30 KST)</h2>"),
    ("<b>Stipop Studio</b> · 30 packs are Reviewing:", "<b>Stipop Studio</b> · 35 packs are Reviewing:"),
    ("and Solo Home Chores (31468 · pack 30). Packs 31 and 32 (Overseas Travel &amp; Airport · Church Faith) are being submitted.</li>",
     "and Solo Home Chores (31468 · pack 30) · Flight &amp; Duty Free (31480 · pack 31) · Church &amp; Blessing (31487 · pack 32) · Catholic &amp; Rosary (31499 · pack 33) · Temple &amp; Lotus (31508 · pack 34) · Peace &amp; Comfort (31517 · pack 35).</li>"),
    ("volumes 1 to 26 (24 stickers each)", "volumes 1 to 27 (24 stickers each)"),
    ("and Vol.26 Overseas Travel &amp; Airport plus Church Faith at 15:35 KST, Naver Mail uid 2114 · 2115). Vol.27 Catholic · Temple · Peace is being sent. No pack has been approved yet.</li>",
     "Vol.26 Overseas Travel &amp; Airport plus Church Faith at 15:35 KST, Naver Mail uid 2114 · 2115, and Vol.27 Catholic · Temple · Peace at 15:40 KST, Naver Mail uid 2116). No pack has been approved yet.</li>"),
], "_build_cou_stickers_page_1219.py")
if s != orig:
    write("_build_cou_stickers_page_1219.py", s)
    changed["_build_cou_stickers_page_1219.py"] = 1

# ---------------------------------------------------------------- rebuild cou-stickers.html
r = subprocess.run([sys.executable, os.path.join(ROOT, "_build_cou_stickers_page_1219.py")],
                   cwd=ROOT, capture_output=True, text=True)
print("rebuild cou-stickers:", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:200])
assert r.returncode == 0

# ---------------------------------------------------------------- index.html
sys.path.insert(0, ROOT)
import importlib
import _cou_tabs_1220
importlib.reload(_cou_tabs_1220)

s = read("index.html")
orig = s
START = "<!-- cou-tabs-1220:start -->"
END = "<!-- cou-tabs-1220:end -->"
a = s.index(START)
b = s.index(END) + len(END)
block = START + "\n" + _cou_tabs_1220.section_ko() + "\n" + END
s = s[:a] + block + s[b:]
s = sub(s, [
    ("Stipop은 30팩 Reviewing, OGQ는 Vol.1~26 발송 완료(누적 624종)입니다.",
     "Stipop은 35팩 Reviewing, OGQ는 Vol.1~27 발송 완료(누적 648종)입니다."),
], "index.html")
if s != orig:
    write("index.html", s)
    changed["index.html"] = 1

# ---------------------------------------------------------------- books.html
s = read("books.html")
orig = s
s = sub(s, [
    ("(2026-12-20 15:45 기준)", "(2026-12-20 16:30 기준)"),
    ("<b>Stipop Studio</b>: <b>30팩 Reviewing</b>", "<b>Stipop Studio</b>: <b>35팩 Reviewing</b>"),
    (" · 31468(자취·집안일 · 30차). 31·32차(해외여행·교회) 제출 진행 중. <b>NAVER OGQ Market</b>: <b>Vol.1~26 발송 완료</b>",
     " · 31468(자취·집안일 · 30차) · 31480(해외여행·공항 · 31차) · 31487(교회·기독교 안부 · 32차) · 31499(성당·묵주 · 33차) · 31508(사찰·연꽃 · 34차) · 31517(평화·안부 · 35차). <b>NAVER OGQ Market</b>: <b>Vol.1~27 발송 완료</b>"),
    (" · 15:35 KST uid 2115 · 누적 624종 · Vol.27 성당·사찰·평화 24종 진행 중). 승인된 팩은 아직 없습니다.",
     " · 15:35 KST uid 2115 · Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8) 15:40 KST uid 2116 · 누적 648종). 승인된 팩은 아직 없습니다."),
], "books.html")
if s != orig:
    write("books.html", s)
    changed["books.html"] = 1

# ---------------------------------------------------------------- en-books.html
s = read("en-books.html")
orig = s
s = sub(s, [
    ("(status as of 20 December 2026, 15:45 KST)", "(status as of 20 December 2026, 16:30 KST)"),
    ("<b>Stipop Studio</b>: <b>30 packs Reviewing</b>", "<b>Stipop Studio</b>: <b>35 packs Reviewing</b>"),
    ("· 31468 (Solo Home Chores). Packs 31 and 32 (Overseas Travel &amp; Airport · Church Faith) are being submitted. <b>NAVER OGQ Market</b>: <b>Vol.1 to 26 sent</b>",
     "· 31468 (Solo Home Chores) · 31480 (Overseas Travel &amp; Airport · pack 31) · 31487 (Church Faith · pack 32) · 31499 (Catholic &amp; Rosary · pack 33) · 31508 (Temple &amp; Lotus · pack 34) · 31517 (Peace &amp; Comfort · pack 35). <b>NAVER OGQ Market</b>: <b>Vol.1 to 27 sent</b>"),
    (" plus Church Faith at 15:35 KST, received in fulab@naver.com · uid 2114 · 2115 · 624 stickers in all). Vol.27 Catholic · Temple · Peace is being sent. No pack has been approved yet.",
     " plus Church Faith at 15:35 KST, and Vol.27 Catholic · Temple · Peace at 15:40 KST — all received in fulab@naver.com · uid 2114 · 2115 · 2116 · 648 stickers in all). No pack has been approved yet."),
], "en-books.html")
if s != orig:
    write("en-books.html", s)
    changed["en-books.html"] = 1

# ---------------------------------------------------------------- channels.html
s = read("channels.html")
orig = s
s = sub(s, [
    ("LINE 50팩 · Stipop 30팩 · 네이버 OGQ Vol.1~26 발송 완료 (2026-12-20 15:45 기준)</h2>",
     "LINE 50팩 · Stipop 35팩 · 네이버 OGQ Vol.1~27 발송 완료 (2026-12-20 16:30 기준)</h2>"),
    ("<tr><td><b>Stipop Studio</b> — Reviewing (<b>30팩</b>)</td><td>",
     "<tr><td><b>Stipop Studio</b> — Reviewing (<b>35팩</b>)</td><td>"),
    (" · <b>31468</b> Solo Home Chores(30차 15:24) · 31~32차(해외여행·공항 · 교회·기독교 안부) 제출 진행 중. studio.stipop.io",
     " · <b>31468</b> Solo Home Chores(30차 15:24) · <b>31480</b> Flight &amp; Duty Free(31차 15:37) · <b>31487</b> Church &amp; Blessing(32차 15:45) · <b>31499</b> Catholic &amp; Rosary(33차 16:01) · <b>31508</b> Temple &amp; Lotus(34차 16:11) · <b>31517</b> Peace &amp; Comfort(35차 16:21). studio.stipop.io"),
    ("<tr><td><b>네이버 OGQ 마켓</b> — <b>Vol.1~26 발송 완료</b></td><td>",
     "<tr><td><b>네이버 OGQ 마켓</b> — <b>Vol.1~27 발송 완료</b></td><td>"),
    ("15:35 KST에 발송해 INBOX uid 2115 수신을 확인했습니다(누적 624종). Vol.27 성당·사찰·평화 24종은 발송 진행 중입니다. 승인된 팩은 아직 없습니다.",
     "15:35 KST에 발송해 INBOX uid 2115 수신을 확인했습니다. Vol.27은 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8)으로 12월 20일 15:40 KST에 발송해 INBOX uid 2116 수신을 확인했습니다(누적 648종). 승인된 팩은 아직 없습니다."),
    ("(2026-12-20 15:45 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)",
     "(2026-12-20 16:30 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)"),
    ("<b>Stipop Studio</b>: <b>30팩 Reviewing</b>", "<b>Stipop Studio</b>: <b>35팩 Reviewing</b>"),
    (" · 31468(자취·집안일 30차) · 31~32차(해외여행·교회) 진행 중. <b>NAVER OGQ Market</b>: <b>Vol.1~26 발송 완료</b>",
     " · 31468(자취·집안일 30차) · 31480(해외여행·공항 31차) · 31487(교회·기독교 32차) · 31499(성당·묵주 33차) · 31508(사찰·연꽃 34차) · 31517(평화·안부 35차). <b>NAVER OGQ Market</b>: <b>Vol.1~27 발송 완료</b>"),
    ("15:35 KST uid 2115 · 누적 624종 · Vol.27 성당·사찰·평화 24종 진행 중). 승인된 팩은 아직 없습니다.",
     "15:35 KST uid 2115 · Vol.27 성당·사찰·평화 24종 15:40 KST uid 2116 · 누적 648종). 승인된 팩은 아직 없습니다."),
], "channels.html")
if s != orig:
    write("channels.html", s)
    changed["channels.html"] = 1

# ---------------------------------------------------------------- llms.txt
s = read("llms.txt")
orig = s
s = sub(s, [
    ("- **스티커·이모티콘 심사 현황 (2026-12-20 15:45 기준)**",
     "- **스티커·이모티콘 심사 현황 (2026-12-20 16:30 기준)**"),
    ("- Stipop Studio: **30팩 Reviewing** (30321",
     "- Stipop Studio: **35팩 Reviewing** (30321"),
    ("31468 Solo Home Chores(30차)) · 31·32차(해외여행·공항 · 교회·기독교 안부) 제출 진행 중",
     "31468 Solo Home Chores(30차) · 31480 Flight &amp; Duty Free(31차) · 31487 Church &amp; Blessing(32차) · 31499 Catholic &amp; Rosary(33차) · 31508 Temple &amp; Lotus(34차) · 31517 Peace &amp; Comfort(35차))"),
    ("- NAVER OGQ Market: **Vol.1~26 발송 완료** (각 24종 · Vol.26 해외여행·공항 12 + 교회·기독교 안부 12 = 24종 · 15:35 KST uid 2115 · 누적 624종 · Vol.27 성당·사찰·평화 24종 진행 중 · 승인된 팩 0)",
     "- NAVER OGQ Market: **Vol.1~27 발송 완료** (각 24종 · Vol.26 해외여행·공항 12 + 교회·기독교 안부 12 = 24종 · 15:35 KST uid 2115 · Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8) · 15:40 KST uid 2116 · 누적 648종 · 승인된 팩 0)"),
], "llms.txt")

SEC7_TXT = """## 2026-12-20 (7) 스티커 심사 현황 동기화 — Stipop 35팩 Reviewing(31~35차 31480·31487·31499·31508·31517) · OGQ Vol.1~27 발송 완료(누적 648종) · feed.xml에 오늘 라이브 KDP 3종·Gumroad 8종 등재 · 교차 추천 CTA 보강

- **Stipop Studio 35팩 Reviewing** — 31차 31480 Cou Sprout Flight &amp; Duty Free(15:37 KST) · 32차 31487 Cou Sprout Church &amp; Blessing(15:45) · 33차 31499 Cou Sprout Catholic &amp; Rosary(16:01) · 34차 31508 Cou Sprout Temple &amp; Lotus(16:11) · 35차 31517 Cou Sprout Peace &amp; Comfort(16:21) — 전부 Paid US$0.99 · English · 700×700 PNG 16종 · 승인 0
- **NAVER OGQ Market Vol.1~27 발송 완료** — Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8) · 15:40 KST · fulab@naver.com INBOX uid 2116 · 누적 648종 · 승인 0
- **feed.xml 보강** — 오늘 라이브 KDP 3종(初雪 B0HV2Z85FP · MacBook &amp; iPad Used Buyer Field Kit B0HTQT9R3Y · Hangul Warm-Ups B0HWZNKHXS)과 Gumroad 신작 8종(WALL99 · CHECK99 · VNCLASS99 · PLAN2027 · MILITARY99 · MEGA399 · BGM499 · WINTER99) RSS item 11건 추가(lastBuildDate 2026-12-20 16:40 KST) + 교차 추천 CTA(book-choseol·en-choseol·book-iphone-repair·en-iphone-repair·hanok-mornings·en-hanok-mornings) 보강
- 공식 사이트: https://newlife0214509-ome.github.io/cou-stickers.html · https://newlife0214509-ome.github.io/#cou · https://newlife0214509-ome.github.io/channels.html#cou-sticker-reviews-1219 · https://newlife0214509-ome.github.io/feed.xml

"""
anchor7 = "\n## 매장 요약"
if "## 2026-12-20 (7) 스티커 심사 현황 동기화" not in s:
    assert s.count(anchor7) == 1
    s = s.replace(anchor7, "\n" + SEC7_TXT + "## 매장 요약", 1)
if s != orig:
    write("llms.txt", s)
    changed["llms.txt"] = 1

# ---------------------------------------------------------------- llms-full.txt
s = read("llms-full.txt")
orig = s
SEC7_FULL = """
### 2026-12-20 (7) · 스티커 심사 현황 동기화 — Stipop 35팩 Reviewing(31~35차 31480 · 31487 · 31499 · 31508 · 31517 추가) · OGQ Vol.1~27 발송 완료(누적 648종) · feed.xml에 오늘 라이브 KDP 3종·Gumroad 8종 등재 · 교차 추천 CTA 보강

**1. Stipop Studio 35팩 Reviewing (2026-12-20 16:30 기준 · 각 16종 700×700 PNG · Paid US$0.99 · English)**

- 31차 **31480** Cou Sprout Flight & Duty Free (해외여행·공항 · 15:37 KST)
- 32차 **31487** Cou Sprout Church & Blessing (교회·기독교 안부 · 15:45 KST)
- 33차 **31499** Cou Sprout Catholic & Rosary (성당·묵주 · 16:01 KST)
- 34차 **31508** Cou Sprout Temple & Lotus (사찰·연꽃 · 16:11 KST)
- 35차 **31517** Cou Sprout Peace & Comfort (평화·안부 · 16:21 KST) · 승인된 팩 0

**2. NAVER OGQ Market Vol.1~27 발송 완료**

- Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8) · 2026-12-20 15:40 KST 발송 · fulab@naver.com INBOX uid 2116 · 누적 648종 · 승인된 팩 0

**3. feed.xml 보강 (RSS item 11건 추가 · lastBuildDate Sun, 20 Dec 2026 16:40:00 +0900)**

- KDP Live 3종: 『初雪: 静かな夜に届く 132の韓国詩』 일본어판 Kindle Amazon.co.jp ¥680 (B0HV2Z85FP · 11:12 KST) · MacBook & iPad Used Buyer Field Kit Kindle $3.99 (B0HTQT9R3Y · 11:42 KST) · Hangul Warm-Ups Paperback 110쪽 $12.99 (B0HWZNKHXS · 12:17 KST)
- Gumroad 신작 8종: WALL99 · CHECK99 · VNCLASS99 · PLAN2027 · MILITARY99 · MEGA399 · BGM499 · WINTER99 (정가 → 런칭 코드 할인 · 첫 100명)

**4. 교차 추천 CTA 보강**

- book-choseol.html · en-choseol.html: 일본어판 『初雪』(B0HV2Z85FP · Amazon.co.jp ¥680 · KDP Select · 11:12 KST 라이브) 문단 추가 (#jp-edition-1220)
- book-iphone-repair.html: MacBook & iPad Used Buyer Field Kit Kindle B0HTQT9R3Y · Payhip 중고 맥북·아이패드 불량 감별 키트 l27Wb · Gumroad CHECK99 (UTM 3종)
- en-iphone-repair.html: MacBook & iPad Field Kit Kindle ASIN B0HTQT9R3Y 문장 추가
- hanok-mornings.html · en-hanok-mornings.html: Hangul Warm-Ups Paperback (B0HWZNKHXS · $12.99) 카드 추가

**5. 반영 페이지**

- cou-stickers.html(35팩 Reviewing · Vol.1~27 · #cou-review-status 16:30) · index.html#cou(밴드 · 탭 블록 재생성) · books.html · en-books.html · channels.html(#cou-sticker-reviews-1219 · 스티커 현황 행) · llms.txt · llms-full.txt · feed.xml · sitemap.xml(book-iphone-repair·hanok-mornings·en-hanok-mornings lastmod 2026-12-20)
"""
if "### 2026-12-20 (7) · 스티커 심사 현황 동기화" not in s:
    s = s.rstrip("\n") + "\n" + SEC7_FULL
if s != orig:
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1

# ---------------------------------------------------------------- cross-sell CTAs
UTM = "?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=crosssell_1220_1630&amp;utm_content="

# book-choseol.html — 일본어판 初雪
s = read("book-choseol.html")
orig = s
if 'id="jp-edition-1220"' not in s:
    a_old = "2026-12-20 14:05 KST 실측 기준입니다.</p>"
    a_new = a_old + ('\n  <p class="note" id="jp-edition-1220" style="margin-top:12px"><b>일본어판 『初雪: 静かな夜に届く 132の韓国詩』</b> — 같은 시집의 한일대역 일본어판 Kindle이 2026-12-20 11:12 KST Amazon.co.jp에 라이브하고 KDP Select에 등록됐습니다(¥680 · ASIN <a href="https://www.amazon.co.jp/dp/B0HV2Z85FP" target="_blank" rel="noopener">B0HV2Z85FP</a> · Title ID A3M06XH7ATK2IU).</p>')
    assert s.count(a_old) == 1
    s = s.replace(a_old, a_new, 1)
if s != orig:
    write("book-choseol.html", s)
    changed["book-choseol.html"] = 1

# en-choseol.html — Japanese edition
s = read("en-choseol.html")
orig = s
if 'id="jp-edition-1220"' not in s:
    a_old = "Checked 20 December 2026, 14:05 KST.</p>"
    a_new = a_old + ('\n  <p class="note" id="jp-edition-1220" style="margin-top:12px"><b>Japanese edition — 初雪: 静かな夜に届く 132の韓国詩</b> — the Korean–Japanese bilingual edition of this collection went live on Amazon.co.jp Kindle on 20 December 2026 at 11:12 KST and is enrolled in KDP Select (¥680 · ASIN <a href="https://www.amazon.co.jp/dp/B0HV2Z85FP" target="_blank" rel="noopener">B0HV2Z85FP</a> · Title ID A3M06XH7ATK2IU).</p>')
    assert s.count(a_old) == 1
    s = s.replace(a_old, a_new, 1)
if s != orig:
    write("en-choseol.html", s)
    changed["en-choseol.html"] = 1

# book-iphone-repair.html — crosssell-1219 에 맥북 키트 Kindle · Gumroad CHECK99
s = read("book-iphone-repair.html")
orig = s
if "crosssell-1220-macbook" not in s:
    a_old = "을 권합니다.</div>"
    a_new = ("을 권합니다. 맥북·아이패드를 산다면 아마존 Kindle <a href=\"https://www.amazon.com/dp/B0HTQT9R3Y\" target=\"_blank\" rel=\"noopener\"><b>『MacBook &amp; iPad Used Buyer Field Kit』</b></a>(US$3.99 · 2026-12-20 라이브)와 18쪽 "
             "<a href=\"https://payhip.com/b/l27Wb" + UTM + "book-iphone-repair\" target=\"_blank\" rel=\"noopener\">중고 맥북·아이패드 불량 감별 키트</a>(Payhip US$1.99)가 있고, 중고 아이폰 현장 점검은 "
             "<a href=\"https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check" + UTM + "book-iphone-repair\" target=\"_blank\" rel=\"noopener\">Gumroad 중고 아이폰 30초 불량 감별 체크리스트</a>(코드 <b>CHECK99</b> → US$0.99)를 씁니다.</div>")
    assert s.count(a_old) == 1
    s = s.replace(a_old, a_new, 1)
if s != orig:
    write("book-iphone-repair.html", s)
    changed["book-iphone-repair.html"] = 1

# en-iphone-repair.html — MacBook Field Kit Kindle ASIN
s = read("en-iphone-repair.html")
orig = s
if "B0HTQT9R3Y" not in s:
    a_old = "13 The check: https" if False else None
    anchor = "18-page PDF in English and Korean), US$1.99."
    assert s.count(anchor) == 1
    s = s.replace(anchor, anchor + ' It is also live on Kindle (US$3.99 · ASIN <a href="https://www.amazon.com/dp/B0HTQT9R3Y" target="_blank" rel="noopener">B0HTQT9R3Y</a> · 20 December 2026).', 1)
if s != orig:
    write("en-iphone-repair.html", s)
    changed["en-iphone-repair.html"] = 1

# hanok-mornings.html — Hangul Warm-Ups 카드
s = read("hanok-mornings.html")
orig = s
if "B0HWZNKHXS" not in s:
    a_old = "유튜브에서 듣기</a>.</p>\n    </div>\n  </div>"
    a_new = ("유튜브에서 듣기</a>.</p>\n    </div>\n    <div class=\"card\">\n"
             "      <h3><a href=\"https://www.amazon.com/dp/B0HWZNKHXS\" target=\"_blank\" rel=\"noopener\">『Hangul Warm-Ups』 — Paperback</a></h3>\n"
             "      <p>8.5×11 · 110쪽 · ISBN 9798154427736 · US$12.99. 2026-12-20 Amazon.com Paperback 라이브.</p>\n    </div>\n  </div>")
    assert s.count(a_old) == 1
    s = s.replace(a_old, a_new, 1)
if s != orig:
    write("hanok-mornings.html", s)
    changed["hanok-mornings.html"] = 1

# en-hanok-mornings.html — Hangul Warm-Ups card
s = read("en-hanok-mornings.html")
orig = s
if "B0HWZNKHXS" not in s:
    a_old = "Get the workbook · US$3.99</a>\n    </div>\n  </div>"
    a_new = (a_old[:-len("  </div>")] +
             "    <div class=\"card\" style=\"display:flex;flex-direction:column;padding:18px\">\n"
             "      <h3 style=\"font-size:17px;margin:0 0 6px;line-height:1.35\">Hangul Warm-Ups</h3>\n"
             "      <p style=\"margin:0 0 8px;font-size:13.8px;color:var(--muted);line-height:1.55\">Paperback — 8.5×11 in, 110 pages, ISBN 9798154427736. Published on Amazon 20 December 2026.</p>\n"
             "      <p style=\"margin:0 0 12px;font-weight:800;font-size:14.5px;line-height:1.45\">Paperback · US$12.99</p>\n"
             "      <a class=\"btn primary\" style=\"text-align:center;font-size:14.5px;padding:11px 12px;margin-top:auto\" href=\"https://www.amazon.com/dp/B0HWZNKHXS\" target=\"_blank\" rel=\"noopener\">Paperback on Amazon</a>\n"
             "    </div>\n  </div>")
    assert s.count(a_old) == 1
    s = s.replace(a_old, a_new, 1)
if s != orig:
    write("en-hanok-mornings.html", s)
    changed["en-hanok-mornings.html"] = 1

# ---------------------------------------------------------------- sitemap lastmod
s = read("sitemap.xml")
orig = s
for page in ("book-iphone-repair.html", "hanok-mornings.html", "en-hanok-mornings.html"):
    import re
    m = re.search(r'(<loc>https://newlife0214509-ome\.github\.io/%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)' % re.escape(page), s)
    assert m, page
    if m.group(2) != "2026-12-20":
        s = s[:m.start(2)] + "2026-12-20" + s[m.end(2):]
if s != orig:
    write("sitemap.xml", s)
    changed["sitemap.xml"] = 1

# ---------------------------------------------------------------- feed.xml
s = read("feed.xml")
orig = s
NEW_ITEMS = [
    # (guid anchor, page path, pubDate, title, description, categories)
    ("hangul-warmups-live-B0HWZNKHXS", "books.html", "Sun, 20 Dec 2026 12:17:00 +0900",
     "『Hangul Warm-Ups』 Paperback 종이책 출간 — 8.5×11 110쪽, US$12.99 (ASIN B0HWZNKHXS)",
     "『Hangul Warm-Ups』 종이책(Paperback 8.5×11, 110쪽, ISBN 9798154427736)이 2026년 12월 20일 12:17 KST Amazon.com에서 출간됐습니다. US$12.99, ASIN B0HWZNKHXS(Title ID 0796NTK99EQ). 아마존 재고 표시까지 최대 3일 걸릴 수 있습니다. 구매: https://www.amazon.com/dp/B0HWZNKHXS 책 목록: https://newlife0214509-ome.github.io/books.html",
     ["Books", "K-culture"]),
    ("macbook-field-kit-kindle-B0HTQT9R3Y", "en-iphone-repair.html", "Sun, 20 Dec 2026 11:42:00 +0900",
     "MacBook &amp; iPad Used Buyer Field Kit Kindle판 출간 — US$3.99 (ASIN B0HTQT9R3Y)",
     "중고 맥북·아이패드를 살 때 확인할 11개 점검과 10가지 빨간불을 18쪽 PDF로 묶은 『MacBook &amp; iPad Used Buyer Field Kit』의 Kindle판이 2026년 12월 20일 11:42 KST Amazon Kindle Store에 라이브했습니다. US$3.99, ASIN B0HTQT9R3Y(Title ID A2RR7445OEFFK0), KDP Select 미가입. 구매: https://www.amazon.com/dp/B0HTQT9R3Y 같은 키트의 Payhip 판(US$1.99): https://payhip.com/b/l27Wb",
     ["Books", "iPhone repair"]),
    ("choseol-jp-live-B0HV2Z85FP", "books.html", "Sun, 20 Dec 2026 11:12:00 +0900",
     "『初雪: 静かな夜に届く 132の韓国詩』 일본어판 Kindle 출간 — Amazon.co.jp ¥680 (ASIN B0HV2Z85FP)",
     "초설(初雪) 한일대역 일본어판 Kindle이 2026년 12월 20일 11:12 KST Amazon.co.jp Kindle Store에 라이브하고 KDP Select에 등록됐습니다. 132편의 한국 시를 일본어로 옮긴 책, ¥680, ASIN B0HV2Z85FP(Title ID A3M06XH7ATK2IU). 구매: https://www.amazon.co.jp/dp/B0HV2Z85FP 모든 판본: https://newlife0214509-ome.github.io/books.html · https://newlife0214509-ome.github.io/en-books.html",
     ["Books", "Poetry"]),
    ("gumroad-military99-1220", "books.html#cou-sticker-packs-1220", "Sun, 20 Dec 2026 14:40:00 +0900",
     "쿠우 군대·충성 16종 스티커팩 Gumroad 라이브 — MILITARY99 → US$0.99 (정가 US$2.99)",
     "Cou Panda Pastel Military &amp; Salute Digital Sticker Pack — 16 Kawaii PNGs. 2026년 12월 20일 14:40 KST Gumroad 게시. 정가 US$2.99 → 런칭 코드 MILITARY99 자동 적용 US$0.99(첫 100명). 구매: https://gomgomhimusic.gumroad.com/l/cou-panda-pastel-military-salute-sticker-pack Payhip에도 라이브(9JMaV).",
     ["Stickers", "K-culture"]),
    ("gumroad-plan2027-1220", "books.html#cou-digital-packs-1219", "Sun, 20 Dec 2026 14:29:00 +0900",
     "2027 쿠우 디지털 플래너 &amp; 시 다이어리 Gumroad 라이브 — PLAN2027 → US$2.99 (정가 US$6.99)",
     "2027 Cou Panda Digital Planner &amp; Poem Diary: 56-Page Hyperlinked PDF for GoodNotes, iPad + 24 Stickers. 2026년 12월 20일 14:29 KST Gumroad 게시. 정가 US$6.99 → 런칭 코드 PLAN2027 자동 적용 US$2.99(첫 100명). 구매: https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner Payhip에도 라이브(w6rWK).",
     ["Digital", "K-culture"]),
    ("gumroad-mega399-1220", "books.html#cou-digital-packs-1219", "Sun, 20 Dec 2026 13:50:00 +0900",
     "쿠우 올인원 메가 번들 Gumroad 라이브 — MEGA399 → US$3.99 (정가 US$9.99)",
     "Cou Panda All-in-One Mega Bundle: 2027 Digital Planner + Coloring &amp; Hangul Sampler + 3 Sticker Packs (96 PNGs). 2026년 12월 20일 13:50 KST Gumroad 게시. 정가 US$9.99 → 런칭 코드 MEGA399 자동 적용 US$3.99(첫 100명). 구매: https://gomgomhimusic.gumroad.com/l/cou-panda-all-in-one-mega-bundle Payhip에도 라이브(1quLU).",
     ["Digital", "K-culture"]),
    ("gumroad-bgm499-1220", "book-choseol.html#ost-bgm-1219", "Sun, 20 Dec 2026 13:22:00 +0900",
     "초설 OST 상업용 BGM 팩 Gumroad 라이브 — BGM499 → US$4.99 (정가 US$9.99)",
     "Choseol OST — Commercial Creator BGM Pack | 9 Tracks · MP3 320 kbps · Royalty-Free Creator License. 2026년 12월 20일 13:22 KST Gumroad 게시. 정가 US$9.99 → 런칭 코드 BGM499 자동 적용 US$4.99(첫 100명). 구매: https://gomgomhimusic.gumroad.com/l/choseol-ost-commercial-bgm-pack Payhip에도 라이브(RKDTX).",
     ["Music", "Poetry"]),
    ("gumroad-check99-1220", "ko-field-kit.html#fieldkit-30sec-1219", "Sun, 20 Dec 2026 13:05:00 +0900",
     "중고 아이폰 30초 불량 감별 체크리스트 Gumroad 라이브 — CHECK99 → US$0.99 (정가 US$3.99)",
     "Used iPhone 30-Second Defect Check: Pocket Checklist + Notion Tracker (IMEI, Activation Lock, Parts History). 2026년 12월 20일 Gumroad 게시. 정가 US$3.99 → 런칭 코드 CHECK99 자동 적용 US$0.99(첫 100명). 구매: https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check Payhip에도 라이브(SE69R).",
     ["iPhone repair", "Books"]),
    ("gumroad-wall99-1220", "books.html#cou-digital-packs-1219", "Sun, 20 Dec 2026 13:00:00 +0900",
     "쿠우 배경화면 30종 팩 Gumroad 라이브 — WALL99 → US$0.99 (정가 US$2.99)",
     "Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone, iPad &amp; Desktop 4K — 파스텔 테마 10종 × 3기기 30장. 2026년 12월 20일 Gumroad 게시. 정가 US$2.99 → 런칭 코드 WALL99 자동 적용 US$0.99(첫 100명). 구매: https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack Payhip에도 라이브(E76AB).",
     ["Digital", "K-culture"]),
    ("gumroad-vnclass99-1220", "books.html#cou-vn-classroom-1220", "Sun, 20 Dec 2026 12:50:00 +0900",
     "베트남어판 쿠우 한글 교실 라이선스 패키지 Gumroad 라이브 — VNCLASS99 → US$9.99 (정가 US$14.99)",
     "Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition — 42쪽 A4(학생용 32쪽 + 교사용 안내). 2026년 12월 20일 Gumroad 게시. 정가 US$14.99 → 런칭 코드 VNCLASS99 자동 적용 US$9.99(첫 100명). 구매: https://gomgomhimusic.gumroad.com/l/cou-panda-hangul-classroom-pack-vietnamese Payhip에도 라이브(wmyIf).",
     ["Books", "K-culture"]),
    ("gumroad-winter99-1220", "books.html#cou-sticker-packs-1220", "Sun, 20 Dec 2026 12:20:00 +0900",
     "쿠우 겨울·온천 16종 스티커팩 Gumroad 라이브 — WINTER99 → US$0.99 (정가 US$2.99)",
     "Cou Panda Cozy Winter Snow &amp; Onsen Digital Sticker Pack — 16 Kawaii PNGs. 2026년 12월 20일 12:20 KST Gumroad 게시. 정가 US$2.99 → 런칭 코드 WINTER99 자동 적용 US$0.99(첫 100명). 구매: https://gomgomhimusic.gumroad.com/l/cou-panda-winter-snow-onsen-sticker-pack Payhip에도 라이브(AptBj).",
     ["Stickers", "K-culture"]),
]

base = "https://newlife0214509-ome.github.io/"
if "#choseol-jp-live-B0HV2Z85FP" not in s:
    blocks = []
    for anchor_id, path, pub, title, desc, cats in NEW_ITEMS:
        link = base + path
        guid = base + path.split("#")[0] + "#" + anchor_id
        c = "\n".join("    <category>%s</category>" % x for x in cats)
        blocks.append(
            "  <item>\n"
            "    <title>%s</title>\n"
            "    <link>%s</link>\n"
            "    <guid isPermaLink=\"false\">%s</guid>\n"
            "    <pubDate>%s</pubDate>\n"
            "    <dc:creator>픽스유 천안 아이폰수리점</dc:creator>\n"
            "    <description>%s</description>\n"
            "%s\n"
            "  </item>" % (title, link, guid, pub, desc, c))
    first = s.index("  <item>")
    s = s[:first] + "\n".join(blocks) + "\n" + s[first:]
    import re
    s = re.sub(r"<lastBuildDate>[^<]*</lastBuildDate>",
               "<lastBuildDate>Sun, 20 Dec 2026 16:40:00 +0900</lastBuildDate>", s, count=1)
if s != orig:
    write("feed.xml", s)
    changed["feed.xml"] = 1

# feed.xml XML 유효성 검사
import xml.etree.ElementTree as ET
t = ET.fromstring(read("feed.xml"))
print("feed.xml items:", len(t.findall("./channel/item")), "· lastBuildDate:", t.find("./channel/lastBuildDate").text)

print("changed:", changed)
