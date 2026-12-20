# -*- coding: utf-8 -*-
"""2026-12-21 — GSC 미색인 10개 해소: 색인·트래픽이 있는 10개 페이지의 푸터 '바로가기'에
미색인 도서 페이지(및 택배수리) 내부 링크를 빠진 곳만 보강한다.

- 대상(색인 생성됨 = 28일 실적이 잡힌 10개): visit / index / faq / water-damage /
  macbook / insurance / ipad / baebang / asan / en-choseol
- 미색인 10개: books · book-choseol · hanok-mornings · en-field-kit ·
  author-oh-myeongeun · ko-field-kit · en-cou-kwave-christmas ·
  book-cou-kwave-christmas · en-hanok-mornings · en-books
- 택배수리(mail-in-repair.html)는 12-20 푸터 보강으로 10개 페이지 모두 이미 링크됨 → 추가 없음.
- index.html은 미색인 10개 모두 링크됨 → 추가 없음.
"""
import io
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
BASE = "https://newlife0214509-ome.github.io"
DATE = "2026-12-21"

# 푸터 '바로가기' 안에서 지켜 온 도서 링크 순서(국문 → 영문, 시집 → 기술서 → 컬러링북 → 워크북 → 키트).
BOOK_ORDER = [
    ("en-books.html", "English: all books by Myeongeun Oh"),
    ("book-choseol.html", "시집 『초설』(Choseol)"),
    ("en-choseol.html", "English: CHOSEOL: The First Snow"),
    ("book-iphone-repair.html", "책 『아이폰 수리 엔지니어링』"),
    ("en-iphone-repair.html", "English: iPhone Repair Engineering"),
    ("hanok-mornings.html", "컬러링북 Hanok Mornings (한국어)"),
    ("en-hanok-mornings.html", "English: Hanok Mornings (coloring book)"),
    ("book-cou-kwave-christmas.html", "쿠우 K-한류 크리스마스 한글 + 색칠 (국문)"),
    ("en-cou-kwave-christmas.html", "English: K-Wave Christmas Hangul &amp; Coloring"),
    ("ko-field-kit.html", "중고폰 실전 키트 (국문)"),
    ("en-field-kit.html", "English: Used iPhone Field Kit"),
]

UNINDEXED = ["books.html", "book-choseol.html", "hanok-mornings.html", "en-field-kit.html",
             "author-oh-myeongeun.html", "ko-field-kit.html", "en-cou-kwave-christmas.html",
             "book-cou-kwave-christmas.html", "en-hanok-mornings.html", "en-books.html"]
TARGETS = UNINDEXED + ["mail-in-repair.html"]

PAGES = ["visit.html", "faq.html", "water-damage.html", "macbook.html", "insurance.html",
         "ipad.html", "baebang.html", "asan.html", "en-choseol.html", "index.html"]


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def linked(s, target):
    return re.search(r'href="(?:/|' + re.escape(BASE) + r'/|' + re.escape(BASE) + r')' + re.escape(target), s) is not None


def main():
    changed = {}
    for page in PAGES:
        s = read(page)
        missing = [t for t in UNINDEXED if not linked(s, t)]
        mail_ok = linked(s, "mail-in-repair.html")
        if page == "index.html":
            print("index.html: missing", missing, "| mail-in", mail_ok)
        if not missing:
            print(page, "-> no change (all unindexed book pages linked; mail-in %s)" % mail_ok)
            continue
        anchor = '        <li><a href="/en-founder.html">English: about the founder</a></li>\n'
        assert s.count(anchor) == 1, "%s: en-founder footer anchor count %d" % (page, s.count(anchor))
        lines = []
        for target, label in BOOK_ORDER:
            if target in missing:
                lines.append('        <li><a href="/%s">%s</a></li>\n' % (target, label))
        # BOOK_ORDER에 없는 미색인 대상(author-oh-myeongeun 등)은 이미 모든 10개 페이지에 있음.
        leftover = [t for t in missing if t not in [b[0] for b in BOOK_ORDER]]
        assert not leftover, "%s: unmapped targets %s" % (page, leftover)
        s = s.replace(anchor, "".join(lines) + anchor, 1)
        write(page, s)
        changed[page] = missing
        print(page, "-> added", len(missing), "links:", ", ".join(missing))

    # ── 검증: 10개 트래픽 페이지가 이제 미색인 10개 + 택배수리를 모두 직접 링크하는가
    print("\n=== verify ===")
    for page in PAGES:
        s = read(page)
        miss = [t for t in TARGETS if not linked(s, t)]
        print("%-18s missing: %s" % (page, miss if miss else "NONE"))
        assert not miss, "%s still missing %s" % (page, miss)

    # ── sitemap.xml: 바뀐 페이지 lastmod를 2026-12-21로 갱신
    sm = read("sitemap.xml")
    for page in changed:
        pat = re.compile(r'(<url><loc>' + re.escape(BASE + "/" + page) + r'</loc><lastmod>)(\d{4}-\d{2}-\d{2})(</lastmod>)')
        assert pat.search(sm), "sitemap entry missing: " + page
        sm = pat.sub(lambda m: m.group(1) + DATE + m.group(3), sm, count=1)
    write("sitemap.xml", sm)
    print("\npatched %d pages + sitemap lastmod: %s" % (len(changed), ", ".join(changed)))


if __name__ == "__main__":
    main()
