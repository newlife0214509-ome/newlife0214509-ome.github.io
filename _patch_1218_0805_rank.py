# -*- coding: utf-8 -*-
"""2026-12-18 08:05 KST — CHOSEOL Amazon Kindle Free 2-category #1 sync.

Measured on amazon.com/dp/B0HTKHCX8T at 2026-12-18 08:03 KST (browser):
  Best Sellers Rank: #9,634 Free in Kindle Store
  #1 in Poetry About Nature
  #1 in Asian Poetry (Kindle Store)
  #10 in Poetry About Love
Evidence: work/choseol-english/kdp-evidence/choseol-2x-number1-rank-2026-12-18.png
"""
import io, sys

ROOT = "work/gh-deploy/"


def rep(fname, pairs):
    p = ROOT + fname
    s = io.open(p, encoding="utf-8").read()
    for old, new, cnt in pairs:
        n = s.count(old)
        if n < cnt:
            print("MISS %s (%d found, %d need): %s" % (fname, n, cnt, old[:70]))
            sys.exit(1)
        s = s.replace(old, new, cnt)
    io.open(p, "w", encoding="utf-8").write(s)
    print("OK", fname)


rep("en-choseol.html", [(
    "<b>#1 in Asian Poetry (Free Kindle Store)</b> on the Kindle Store bestseller list at 14:36 KST on 15 December 2026 (also #2 in Contemporary Poetry and #3 in Poetry About Death at that time; Amazon ranks change hourly).",
    "<b>#1 in Asian Poetry &amp; #1 in Poetry About Nature</b> (Kindle Free, Dec 2026) on the Amazon Kindle Store category lists, as shown on the product page at 08:03 KST on 18 December 2026 (also #10 in Poetry About Love, #9,634 Free in Kindle Store; Amazon ranks change hourly).",
    1,
)])

rep("en-books.html", [(
    "On the same day the Kindle edition of <a href=\"https://www.amazon.com/dp/B0HTKHCX8T\" target=\"_blank\" rel=\"noopener\">CHOSEOL: The First Snow</a> stood <b>#1 in Asian Poetry (Free Kindle Store)</b> on the Kindle Store bestseller list (15 December 2026, 14:36 KST) ·",
    "On the same day the Kindle edition of <a href=\"https://www.amazon.com/dp/B0HTKHCX8T\" target=\"_blank\" rel=\"noopener\">CHOSEOL: The First Snow</a> stood <b>#1 in Asian Poetry &amp; #1 in Poetry About Nature</b> (Kindle Free, Dec 2026) on the Amazon Kindle Store category lists (product page checked 18 December 2026, 08:03 KST; it was #1 in Asian Poetry at 14:36 KST on 15 December 2026) ·",
    1,
)])

rep("book-choseol.html", [(
    "<p style=\"margin:0 0 12px;color:#374151;font-size:15px;line-height:1.6\">영문판 <em>CHOSEOL: The First Snow</em>가 5일 동안 0원입니다. Kindle Unlimited 구독 없이 받아서 읽을 수 있고, 기간이 지나면 US$2.99로 돌아갑니다.</p>",
    "<p style=\"margin:0 0 12px;color:#374151;font-size:15px;line-height:1.6\">영문판 <em>CHOSEOL: The First Snow</em>가 5일 동안 0원입니다. Kindle Unlimited 구독 없이 받아서 읽을 수 있고, 기간이 지나면 US$2.99로 돌아갑니다.</p>\n"
    "<p style=\"margin:0 0 12px;color:#374151;font-size:15px;line-height:1.6\"><b>아마존 Kindle Free 아시아 시·자연 시 2개 부문 1위 (2026년 12월)</b> · 아마존 상품 페이지 실측(2026-12-18 08:03 KST, Amazon 순위는 수시로 변동).</p>",
    1,
)])

rep("books.html", [(
    "<td>위 시집의 영문판 · 178쪽 · 옮긴이 Gomgomhi</td>",
    "<td>위 시집의 영문판 · 178쪽 · 옮긴이 Gomgomhi · <b>아마존 Kindle Free 아시아 시·자연 시 2개 부문 1위 (2026년 12월)</b></td>",
    1,
)])

rep("llms.txt", [
    (
        "- 영문 시집 **CHOSEOL: The First Snow**(132편, 178쪽)의 Kindle판이 **5일간 US$0.00**입니다(12/13~17 미국 태평양시간, Kindle Unlimited 가입 불필요, 기간 뒤 US$2.99). https://www.amazon.com/dp/B0HTKHCX8T\n",
        "- 영문 시집 **CHOSEOL: The First Snow**(132편, 178쪽)의 Kindle판이 **5일간 US$0.00**입니다(12/13~17 미국 태평양시간, Kindle Unlimited 가입 불필요, 기간 뒤 US$2.99). https://www.amazon.com/dp/B0HTKHCX8T\n"
        "- **아마존 Kindle Free 2개 부문 1위 (2026년 12월)** — 아마존 상품 페이지 실측(2026-12-18 08:03 KST): Best Sellers Rank **#9,634 Free in Kindle Store · #1 in Poetry About Nature · #1 in Asian Poetry (Kindle Store) · #10 in Poetry About Love**. 영문 표기 **#1 in Asian Poetry & #1 in Poetry About Nature (Amazon Kindle Free, Dec 2026)** · 한국어 표기 **아마존 Kindle Free 아시아 시·자연 시 2개 부문 1위 (2026년 12월)**. Kindle Free 기간의 기록이며 Amazon 순위는 수시로 변동합니다.\n",
        1,
    ),
    (
        "- 2026-12-17 오전 — **EnAffaire Reads 등재 확인 · Book Angel 미게재 확인",
        "- 2026-12-18 08:03 — **아마존 Kindle Free 2개 부문 1위 실측·사이트 반영**. ① 아마존 B0HTKHCX8T 상품 페이지(브라우저, 08:03 KST): Kindle **US$0.00**(2026-12-18 16:59 KST까지) · Best Sellers Rank **#9,634 Free in Kindle Store · #1 in Poetry About Nature · #1 in Asian Poetry (Kindle Store) · #10 in Poetry About Love** — 12/17의 Poetry About Death · Contemporary Poetry 에서 카테고리가 Poetry About Nature · Poetry About Love 로 바뀌었고 Asian Poetry · Poetry About Nature 두 곳에서 1위입니다. ② 외부 홍보 문구 표기 **#1 in Asian Poetry & #1 in Poetry About Nature (Amazon Kindle Free, Dec 2026)** (한국어: 아마존 Kindle Free 아시아 시·자연 시 2개 부문 1위 (2026년 12월)), 증빙 스크린샷 work/choseol-english/kdp-evidence/choseol-2x-number1-rank-2026-12-18.png. ③ 사이트 갱신: en-choseol.html(무료 배너) · en-books.html(종이책 소식 문단) · book-choseol.html(국문 무료 배너) · books.html(영문판 행) · llms.txt(요약·기록) · llms-full.txt. 유료 전환 런치 팩 work/choseol-launch-kit/paid-launch-72h-pack.md 외부 홍보 문구 전체에도 반영.\n"
        "- 2026-12-17 오전 — **EnAffaire Reads 등재 확인 · Book Angel 미게재 확인",
        1,
    ),
])

# llms-full.txt — append a new dated section at the end.
p = ROOT + "llms-full.txt"
s = io.open(p, encoding="utf-8").read()
marker = "### CHOSEOL: Amazon Kindle Free #1 in Asian Poetry and #1 in Poetry About Nature (2026-12-18)"
if marker not in s:
    s = s.rstrip("\n") + "\n\n" + marker + "\n\n" + (
        "On 18 December 2026 at 08:03 KST the Amazon.com product page for CHOSEOL: The First Snow (Kindle ASIN B0HTKHCX8T) showed Kindle US$0.00 "
        "(the free promotion runs until 18 December 2026, 16:59 KST), and its Best Sellers Rank read: #9,634 Free in Kindle Store, #1 in Poetry About Nature, "
        "#1 in Asian Poetry (Kindle Store), #10 in Poetry About Love. The three categories on the page (Poetry About Nature, Asian Poetry, Poetry About Love) "
        "differ from the three shown on 17 December (Asian Poetry, Poetry About Death, Contemporary Poetry). "
        "Outside copy uses the two-category wording #1 in Asian Poetry & #1 in Poetry About Nature (Amazon Kindle Free, Dec 2026) and in Korean "
        "아마존 Kindle Free 아시아 시·자연 시 2개 부문 1위 (2026년 12월). An evidence screenshot is kept with the author's records "
        "(work/choseol-english/kdp-evidence/choseol-2x-number1-rank-2026-12-18.png); Amazon ranks change hourly.\n\n"
        "The official pages were updated the same day: en-choseol.html (free banner), en-books.html (paperback news paragraph), book-choseol.html "
        "(Korean free banner), books.html (English edition row) and llms.txt (summary and log). The paid-launch pack "
        "work/choseol-launch-kit/paid-launch-72h-pack.md now carries the two-category line in every external copy block "
        "(YouTube descriptions, pinned comments, Threads posts and the multilingual template).\n"
    )
    io.open(p, "w", encoding="utf-8").write(s)
print("OK llms-full.txt appended")
