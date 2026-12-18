# -*- coding: utf-8 -*-
"""2026-12-18 S·A·B 선택과 집중 — 색인된 페이지 → 전환 페이지 내부링크 보강 (멱등).

왜: 감사(work/kpi/2026-12-18-channel-effectiveness-audit.md §4)에서 Google 색인 10페이지는
전부 매장 수리 페이지였고, 책을 파는 book-choseol/books/services/channels 는 색인 밖이었다.
색인된 페이지에서 전환 페이지로 가는 링크를 늘리는 것이 클릭 병목을 푸는 가장 직접적인 수단이다.

바꾸는 것 (전부 멱등 — 이미 있으면 건너뜀):
 1) 모든 페이지 footer '바로가기'에 /books.html (영문 페이지는 /en-books.html) 링크 1개 추가
 2) 색인된 대표 페이지(index, faq, visit + 지역·수리 8p) 본문 끝에 '책' 안내 1블록/1줄 추가
 3) en-choseol.html 'More by Myeongeun Oh' 문단에 /en-books.html 링크 추가

주의: _build.py 로 다시 만들면 이 패치는 사라진다. 재빌드 뒤에 다시 실행할 것.
"""
import io
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
SKIP = {"google740a947a068de5be.html", "naverb7386648b3ba4f37588ca07e45861539.html"}

FOOT_AUTHOR_KO = '<li><a href="/author-oh-myeongeun.html">대표 소개(오명은)</a></li>'
FOOT_BOOKS_KO = '<li><a href="/books.html">책 전체 목록 — 판본·판매처 한눈에</a></li>'
FOOT_BOOKS_EN = '<li><a href="/en-books.html">All books — every edition and store</a></li>'

BAND_ID = 'id="books-band-1218"'
BAND = """<div class="wrap" id="books-band-1218" style="margin:26px auto 0">
  <div style="border:1px solid var(--line,#e2e8f0);border-radius:14px;padding:18px 20px;background:#fbfcfe">
    <p style="margin:0 0 8px;font-weight:800;font-size:17px">이 매장 대표가 쓴 책 — 수리서·시집·워크북 21판본</p>
    <p style="margin:0 0 10px;color:#334155;font-size:15px;line-height:1.65">접수대에서 매일 기기를 진단하며 쌓은 기록을 책으로 정리했습니다. 아이폰이 왜 고장 나는지 원리로 설명한 기술서 『아이폰 수리 엔지니어링』(부크크 종이책·유페이퍼 전자책·교보eBook·아마존 영문판), 자작시 132편 시집 『초설』, 아이를 위한 쿠우 한글 워크북까지 — 판본과 판매처를 한 장에 모았습니다.</p>
    <p style="margin:0;line-height:1.9"><a href="/books.html">책 전체 목록 — 판본·판매처 한눈에</a> · <a href="/book-iphone-repair.html">『아이폰 수리 엔지니어링』</a> · <a href="/book-choseol.html">시집 『초설』</a> · <a href="/en-books.html">English editions</a></p>
  </div>
</div>
"""

LINE_ID = 'id="books-line-1218"'
LINE = """<p class="note" id="books-line-1218" style="margin:26px 0 0">이 매장 대표 오명은이 쓴 책 — <a href="/books.html">책 전체 목록(판본·판매처)</a> · <a href="/book-iphone-repair.html">『아이폰 수리 엔지니어링』</a>(교보eBook에도 있습니다) · <a href="/book-choseol.html">시집 『초설』</a></p>
"""

BAND_PAGES = ["index.html"]
LINE_PAGES = ["faq.html", "visit.html", "baebang-tangjeong.html", "macbook-repair.html",
              "insurance.html", "ipad.html", "water-damage.html", "asan.html",
              "asan-sinjeong-mojong.html"]

EN_CROSSSELL_OLD = ('The price and the store are on each card; this page sells nothing itself.</p>')
EN_CROSSSELL_NEW = ('The price and the store are on each card; this page sells nothing itself. '
                    'Every edition of every book, with the store and the price, is in one table: '
                    '<a href="/en-books.html">All books by Myeongeun Oh</a> '
                    '(한국어 판본은 <a href="/books.html">국문 책 목록</a>).</p>')

changed = {}
skipped = []


def patch(name, old, new, once=True, expect=1):
    """한 파일 안에서 old→new 치환. 반환: 치환 횟수."""
    path = os.path.join(ROOT, name)
    s = io.open(path, encoding="utf-8").read()
    n = s.count(old)
    if n == 0:
        return 0
    if expect and n != expect:
        skipped.append("%s: '%s…' %d회(예상 %d) — 손대지 않음" % (name, old[:40], n, expect))
        return 0
    s = s.replace(old, new, 1 if once else -1)
    io.open(path, "w", encoding="utf-8").write(s)
    changed[name] = changed.get(name, 0) + 1
    return 1


files = sorted(f for f in os.listdir(ROOT) if f.endswith(".html") and f not in SKIP)

# 1) footer 책 목록 링크
for f in files:
    path = os.path.join(ROOT, f)
    s = io.open(path, encoding="utf-8").read()
    is_en = '<html lang="en"' in s
    target = '/books.html' if not is_en else '/en-books.html'
    li = FOOT_BOOKS_KO if not is_en else FOOT_BOOKS_EN
    if ('href="/books.html"' in s) or ('href="/en-books.html"' in s):
        continue
    if FOOT_AUTHOR_KO in s:
        s = s.replace(FOOT_AUTHOR_KO, FOOT_AUTHOR_KO + "\n        " + li, 1)
    else:
        m = re.search(r'<strong>바로가기</strong>\s*<ul[^>]*>', s)
        if m:
            s = s[:m.end()] + "\n        " + li + s[m.end():]
        else:
            skipped.append("%s: footer 앵커 없음" % f)
            continue
    io.open(path, "w", encoding="utf-8").write(s)
    changed[f] = changed.get(f, 0) + 1

# 2) 색인된 페이지 → 전환 페이지 본문 링크
for f in BAND_PAGES:
    path = os.path.join(ROOT, f)
    s = io.open(path, encoding="utf-8").read()
    if BAND_ID in s:
        continue
    if "</main>" not in s:
        skipped.append("%s: </main> 없음" % f)
        continue
    s = s.replace("</main>", BAND + "</main>", 1)
    io.open(path, "w", encoding="utf-8").write(s)
    changed[f] = changed.get(f, 0) + 1

for f in LINE_PAGES:
    path = os.path.join(ROOT, f)
    if not os.path.exists(path):
        skipped.append("%s: 파일 없음" % f)
        continue
    s = io.open(path, encoding="utf-8").read()
    if LINE_ID in s:
        continue
    if "</main>" not in s:
        skipped.append("%s: </main> 없음" % f)
        continue
    s = s.replace("</main>", LINE + "</main>", 1)
    io.open(path, "w", encoding="utf-8").write(s)
    changed[f] = changed.get(f, 0) + 1

# 3) en-choseol → /en-books.html
patch("en-choseol.html", EN_CROSSSELL_OLD, EN_CROSSSELL_NEW)

total = sum(changed.values())
print("patched files: %d (edits %d)" % (len(changed), total))
if skipped:
    print("skipped:")
    for s in skipped:
        print("  -", s)
