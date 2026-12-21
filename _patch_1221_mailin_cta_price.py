# -*- coding: utf-8 -*-
"""2026-12-21 (3) — 고의도 페이지 전환 장치 + 가격 문구 정합성.

1) 색인·노출이 있는 수리 페이지에 '전국 택배수리'(mail-in-repair.html) 문맥 CTA 추가
   - faq.html       : FAQ 1문항(본문 details + FAQPage JSON-LD에 같은 문항)
   - water-damage.html : FAQ 아래 · CTA 위에 침수 기기 택배 접수 안내 블록
   - macbook.html / ipad.html : CTA 위에 기기별 택배 접수 안내 블록
   - visit.html     : 하단 CTA 버튼 행에 '전국 택배수리' 버튼 추가
   * 문구의 사실(영업일 3~4일 · 고난도 약 1주일 · 고객 선불 · 반송 픽스유 부담 ·
     접수는 전화/네이버 예약)은 mail-in-repair.html 실측 내용에서만 가져온다.
2) 가격 문구 정합성 (2026-12-21 KDP 인하 $2.99→$0.99 반영 뒤 남은 $2.99 표기)
   - en-choseol.html  : 버튼·제목에 남은 Kindle US$2.99 3곳 → US$0.99, 연혁 문장에 12-21 인하 추가
   - book-choseol.html: FAQ(JSON-LD·본문) 'Kindle $2.99' → '$0.99'
   - en-books.html    : 본문 'The Kindle edition is US$2.99.' → US$0.99,
                        12-12 메모 끝에 '21 December 2026 인하 반영 예정' 한 줄 추가
   - books.html       : 12-12 메모 끝에 '12-21 인하 반영 예정' 한 줄 추가
3) sitemap.xml lastmod(변경 페이지) → 2026-12-21
"""
import io
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
BASE = "https://newlife0214509-ome.github.io"
DATE = "2026-12-21"


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def replace_once(s, old, new, label):
    n = s.count(old)
    assert n == 1, "%s: expected 1 occurrence, got %d" % (label, n)
    return s.replace(old, new, 1)


# ── 1-a. faq.html ────────────────────────────────────────────────────────────
FAQ_Q = "지방이라 직접 못 가는데, 택배로 맡길 수 있나요?"
FAQ_A_HTML = (
    "네. <a href=\"/mail-in-repair.html\">전국 택배수리</a>로 아이폰·아이패드·맥북의 액정, 배터리, "
    "후판(뒷유리), 충전단자, 침수 세척, 메인보드, 데이터 복구를 맡기실 수 있습니다. 보내시기 전에 "
    "전화(010-8222-8289)나 네이버 예약으로 기종과 증상을 알려주시면 수리 가능 여부·예상 기간·비용을 "
    "먼저 안내드립니다. 보내실 때 택배비는 고객 부담(선불), 수리 후 반송 택배비는 픽스유가 전액 "
    "부담합니다. 택배수리는 영업일 기준 약 3~4일, 메인보드 등 고난도 수리는 약 1주일 걸립니다."
)
FAQ_A_TEXT = (
    "네. 전국 택배수리로 아이폰·아이패드·맥북의 액정, 배터리, 후판(뒷유리), 충전단자, 침수 세척, "
    "메인보드, 데이터 복구를 맡기실 수 있습니다. 보내시기 전에 전화(010-8222-8289)나 네이버 예약으로 "
    "기종과 증상을 알려주시면 수리 가능 여부·예상 기간·비용을 먼저 안내드립니다. 보내실 때 택배비는 "
    "고객 부담(선불), 수리 후 반송 택배비는 픽스유가 전액 부담합니다. 택배수리는 영업일 기준 약 "
    "3~4일, 메인보드 등 고난도 수리는 약 1주일 걸립니다. 안내 페이지: "
    + BASE + "/mail-in-repair.html"
)


def patch_faq():
    s = read("faq.html")
    anchor = "</details>\n<details><summary>수리 중 기다릴 수 있나요?</summary>"
    new = ("</details>\n<details><summary>" + FAQ_Q + "</summary><p>" + FAQ_A_HTML + "</p></details>\n"
           "<details><summary>수리 중 기다릴 수 있나요?</summary>")
    s = replace_once(s, anchor, new, "faq.html details anchor")
    ld_anchor = "\"text\":\"침수 범위와 경과 시간에 따라 다릅니다. 초음파 세척과 건조, 전류 측정으로 상태를 확인하고, 수리가 어려우면 작업 전에 먼저 말씀드립니다.\"}},"
    ld_new = (ld_anchor +
              "{\"@type\":\"Question\",\"name\":\"" + FAQ_Q + "\",\"acceptedAnswer\":{\"@type\":\"Answer\",\"text\":\"" + FAQ_A_TEXT + "\"}},")
    s = replace_once(s, ld_anchor, ld_new, "faq.html JSON-LD anchor")
    write("faq.html", s)


# ── 1-b. 본문 CTA 블록 (water-damage / macbook / ipad) ─────────────────────────
BLOCK_WATER = (
    "<h2>지방에서 침수·보드 수리를 보내시는 경우</h2>\n"
    "<p>아산·천안까지 오기 어렵다면 <a href=\"/mail-in-repair.html\">전국 택배수리</a>로 맡기실 수 있습니다. "
    "침수 세척·보드 수리·데이터 복구도 택배 접수 대상입니다. 보내시기 전에 전화(010-8222-8289)나 네이버 예약으로 "
    "기종·증상·침수 시점을 알려주시면 수리 가능 여부와 예상 기간·비용을 먼저 안내드립니다. 보내실 때 택배비는 "
    "고객 부담(선불), 수리 후 반송 택배비는 픽스유가 전액 부담합니다. 택배수리는 영업일 기준 약 3~4일, "
    "메인보드 등 고난도 수리는 약 1주일 걸립니다.</p>\n"
    "<p><a class=\"btn ghost\" href=\"/mail-in-repair.html\">전국 택배수리 안내 보기</a></p>\n"
)
BLOCK_MACBOOK = (
    "<h2>맥북도 택배로 맡기실 수 있습니다 — 전국 택배수리</h2>\n"
    "<p>아산·천안 밖에서 오시는 분은 <a href=\"/mail-in-repair.html\">전국 택배수리</a>로 맥북을 보내 주실 수 있습니다. "
    "맥북은 기종과 연식에 따라 부품 수급이 달라 접수 전에 가능 여부를 확인합니다. 전화(010-8222-8289)나 네이버 예약으로 "
    "기종·연식·증상을 알려주시면 수리 가능 여부·예상 기간·비용을 먼저 안내드립니다. 보내실 때 택배비는 고객 부담(선불), "
    "수리 후 반송 택배비는 픽스유가 전액 부담합니다. 택배수리는 영업일 기준 약 3~4일, 메인보드 등 고난도 수리는 약 1주일 걸립니다.</p>\n"
    "<p><a class=\"btn ghost\" href=\"/mail-in-repair.html\">전국 택배수리 안내 보기</a></p>\n"
)
BLOCK_IPAD = (
    "<h2>아이패드도 택배로 맡기실 수 있습니다 — 전국 택배수리</h2>\n"
    "<p>아산·천안 밖에서 오시는 분은 <a href=\"/mail-in-repair.html\">전국 택배수리</a>로 아이패드를 보내 주실 수 있습니다. "
    "아이패드는 아이폰과 구조가 달라 보통 다음 날 저녁에 출고되며, 모델과 부품 재고에 따라 달라질 수 있습니다. "
    "전화(010-8222-8289)나 네이버 예약으로 모델과 증상을 알려주시면 수리 가능 여부·예상 기간·비용을 먼저 안내드립니다. "
    "보내실 때 택배비는 고객 부담(선불), 수리 후 반송 택배비는 픽스유가 전액 부담합니다. 택배수리는 영업일 기준 약 3~4일, "
    "메인보드 등 고난도 수리는 약 1주일 걸립니다.</p>\n"
    "<p><a class=\"btn ghost\" href=\"/mail-in-repair.html\">전국 택배수리 안내 보기</a></p>\n"
)


def patch_block(page, block):
    s = read(page)
    anchor = "</div>\n<div class=\"cta\" style=\"margin-top:34px\">"
    assert s.count(anchor) == 1, "%s: CTA anchor count %d" % (page, s.count(anchor))
    s = s.replace(anchor, "</div>\n" + block + "<div class=\"cta\" style=\"margin-top:34px\">", 1)
    write(page, s)


# ── 1-c. visit.html — 하단 CTA에 택배수리 버튼 ────────────────────────────────
def patch_visit():
    s = read("visit.html")
    old = ("      <a class=\"btn ghost\" href=\"tel:+821082228289\">전화 010-8222-8289</a>\n"
           "    </div>\n  </div>\n</article>")
    new = ("      <a class=\"btn ghost\" href=\"tel:+821082228289\">전화 010-8222-8289</a>\n"
           "      <a class=\"btn ghost\" href=\"/mail-in-repair.html\">전국 택배수리</a>\n"
           "    </div>\n  </div>\n</article>")
    s = replace_once(s, old, new, "visit.html CTA button row")
    write("visit.html", s)


# ── 2. 가격 문구 정합성 ───────────────────────────────────────────────────────
def patch_prices():
    # en-choseol.html
    s = read("en-choseol.html")
    s = replace_once(s, ">Read the other 130 poems on Kindle · US$2.99 →</a>",
                     ">Read the other 130 poems on Kindle · US$0.99 →</a>", "en-choseol top btn")
    s = replace_once(s, "Read all 132 poems free with Kindle Unlimited — or keep them for US$2.99</p>",
                     "Read all 132 poems free with Kindle Unlimited — or keep them for US$0.99</p>", "en-choseol ku heading")
    s = replace_once(s, ">Read on Kindle · US$2.99</a>", ">Read on Kindle · US$0.99</a>", "en-choseol read btn")
    old = ("On 8 December 2026 the US list price was cut to $2.99 (Kindle) and $9.99 (paperback), "
           "and on 12 December 2026 the paperback was cut again to $8.99.")
    new = (old + " On 21 December 2026 the Kindle edition was cut again to $0.99 "
                 "(KDP update in review; Amazon can take up to 72 hours to show the new price).")
    s = replace_once(s, old, new, "en-choseol history sentence")
    write("en-choseol.html", s)

    # book-choseol.html (FAQ 본문 + JSON-LD 2곳)
    s = read("book-choseol.html")
    n = s.count("Kindle $2.99(ASIN B0HTKHCX8T")
    assert n == 2, "book-choseol Kindle $2.99 count %d" % n
    s = s.replace("Kindle $2.99(ASIN B0HTKHCX8T", "Kindle $0.99(ASIN B0HTKHCX8T")
    write("book-choseol.html", s)

    # en-books.html
    s = read("en-books.html")
    s = replace_once(s, "The Kindle edition is US$2.99. The US$8.99 paperback",
                     "The Kindle edition is US$0.99. The US$8.99 paperback", "en-books line 245")
    old = "The iPhone Repair Engineering Kindle edition is US$8.99 and CHOSEOL Kindle stays US$2.99. The prices above are what Amazon shows today.</p>"
    new = ("The iPhone Repair Engineering Kindle edition is US$8.99 and CHOSEOL Kindle was US$2.99 on that day "
           "(cut to US$0.99 on 21 December 2026; KDP update in review, up to 72 hours). The prices above are what Amazon showed then.</p>")
    s = replace_once(s, old, new, "en-books 12-12 note")
    write("en-books.html", s)

    # books.html
    s = read("books.html")
    old = "iPhone Repair Engineering Kindle US$8.99 (CHOSEOL Kindle US$2.99는 그대로). 위 표시가는 아마존 상품 페이지에 지금 보이는 값입니다.</p>"
    new = ("iPhone Repair Engineering Kindle US$8.99 (CHOSEOL Kindle US$2.99는 그 시점 값 · 2026-12-21 $0.99로 추가 인하 반영 예정, 최대 72시간). "
           "위 표시가는 그날 아마존 상품 페이지에 보이던 값입니다.</p>")
    s = replace_once(s, old, new, "books 12-12 note")
    write("books.html", s)


# ── 3. sitemap lastmod ─────────────────────────────────────────────────────────
def patch_sitemap(pages):
    sm = read("sitemap.xml")
    for page in pages:
        pat = re.compile(r'(<url><loc>' + re.escape(BASE + "/" + page) + r'</loc><lastmod>)(\d{4}-\d{2}-\d{2})(</lastmod>)')
        assert pat.search(sm), "sitemap entry missing: " + page
        sm = pat.sub(lambda m: m.group(1) + DATE + m.group(3), sm, count=1)
    write("sitemap.xml", sm)


def main():
    patch_faq()
    patch_block("water-damage.html", BLOCK_WATER)
    patch_block("macbook.html", BLOCK_MACBOOK)
    patch_block("ipad.html", BLOCK_IPAD)
    patch_visit()
    patch_prices()
    patch_sitemap(["visit.html", "faq.html", "water-damage.html", "macbook.html", "ipad.html",
                   "en-choseol.html", "book-choseol.html", "en-books.html", "books.html"])
    # verify
    for page, mark in [("faq.html", "mail-in-repair.html"), ("water-damage.html", "지방에서 침수"),
                       ("macbook.html", "맥북도 택배로"), ("ipad.html", "아이패드도 택배로"),
                       ("visit.html", "전국 택배수리</a>")]:
        s = read(page)
        assert mark in s, page
        print("%-18s mail-in-repair links: %d" % (page, s.count("mail-in-repair.html")))
    for page in ["en-choseol.html", "book-choseol.html", "en-books.html", "books.html"]:
        s = read(page)
        print("%-18s remaining Kindle $2.99 patterns: %s" % (page, bool(re.search(r"Kindle[^\n<]{0,30}2\.99", s))))
    print("patched OK")


if __name__ == "__main__":
    main()
