# -*- coding: utf-8 -*-
"""35차(2026-12-08): 도서 랜딩 5종 교차 판매(Cross-Sell) 블록.

명은회장님 지시 「판매 가능성 올리는건 뭐든 다해」에 따라, 책 소개 페이지 하단에
「More by Myeongeun Oh / 오명은 작가의 다른 작품」 카드 블록을 넣는다.
카드 = 표지 + 한 줄 후킹 + 가격 + 직접 구매 버튼. 현재 살 수 없는 판본은
구매 버튼 대신 '판본·상태 보기' 링크를 단다(없는 구매 링크를 만들지 않는다).

사실 근거(모두 사이트에 이미 실려 있던 확인값):
- CHOSEOL 영문 Kindle US$4.99 ASIN B0HTKHCX8T · Paperback US$12.99 ASIN B0HV2M4N6R
  ISBN 979-8-14872-663-0, 132편 6부 172쪽, 2026-12-07 출간.
- 초설 OST 1집: 9곡 31분 59초 MP3 320kbps + 라이너노트, Gumroad US$6.99, 2026-12-07 판매 개시.
- Hanok Mornings: Paperback US$9.99, 108쪽, ISBN 979-8-14981-591-3, ASIN B0HV5G8HG6, 48장 1단어.
- 아이폰 수리 엔지니어링: 전자책 유페이퍼 15,900원 책키 356487 판매 중(2026-12-21 공식 출간일),
  종이책 부크크 27,000원 718390 2026-12-09 판매 개시(ISBN 979-11-12-39421-7). 영문판 iPhone Repair Engineering은 KDP In review.

이 스크립트는 생성기가 아니라 수정기다. 5개 페이지는 이미 손으로 다듬은 파일이라
_build.py로 다시 만들지 않고, 마커 사이만 교체한다(재실행해도 결과가 같다).
  실행: python3 _crosssell.py
"""
import io
import os
import re

OUT = os.path.dirname(os.path.abspath(__file__))
START = "<!-- crosssell:start -->"
END = "<!-- crosssell:end -->"

# ---------------------------------------------------------------- 카드 데이터
CHOSEOL_EN = dict(
    title="CHOSEOL: The First Snow",
    hook="132 poems in six parts, translated line for line, with the Korean title beside every English one.",
    price="Kindle US$4.99 · Paperback US$12.99",
    img=("/assets/book-choseol-en-cover.jpg", 900, 1440,
         "Cover of CHOSEOL: The First Snow by Myeongeun Oh — a figure on a snowy lake shore at dusk"),
    buys=[("Kindle on Amazon", "https://www.amazon.com/dp/B0HTKHCX8T"),
          ("Paperback on Amazon", "https://www.amazon.com/dp/B0HV2M4N6R")],
    more=("/en-choseol.html", "Read three poems in full"),
)

CHOSEOL_KO = dict(
    title="초설 (Choseol) — 국문판",
    hook="같은 132편을 한국어로. 6부 160쪽, 수록 시 3편 전문을 페이지에서 읽을 수 있습니다.",
    price="종이책 15,000원 · 전자책 6,500원 — 출간 심사 중 (영문판은 아마존에서 판매 중)",
    img=("/assets/book-choseol-cover.jpg", 827, 1211,
         "『초설』 국문판 표지 — 눈 내린 호숫가를 걷는 사람"),
    buys=[],
    more=("/book-choseol.html", "국문판 자세히 보기"),
)

OST = dict(
    title="초설 OST 1집 · CHOSEOL OST Vol. 1",
    hook="Nine of the poems set to music — 31 minutes 59 seconds, MP3 320 kbps with liner notes. Read a page, then hear it sung.",
    price="Digital album · US$9.99",
    img=("/assets/choseol-ost-cover.jpg", 1000, 1000,
         "Album art of CHOSEOL OST Vol. 1 — the poem collection set to music"),
    buys=[("Buy the album · US$9.99", "https://gomgomhimusic.gumroad.com/l/choseol-ost")],
    more=("https://www.youtube.com/@gomgomhi_music", "Hear the songs on YouTube"),
)

OST_KO = dict(
    title="『초설 OST』 1집",
    hook="시집의 시 9편에 곡을 붙였습니다. 9곡 31분 59초, MP3 320kbps + 라이너노트.",
    price="디지털 앨범 US$9.99 · Gumroad",
    img=("/assets/choseol-ost-cover.jpg", 1000, 1000,
         "『초설 OST』 1집 앨범아트"),
    buys=[("OST 1집 구매 · $9.99", "https://gomgomhimusic.gumroad.com/l/choseol-ost")],
    more=("/book-choseol.html#ost", "수록곡·시 대조표 보기"),
)

HANOK = dict(
    title="Hanok Mornings",
    hook="48 bold-and-easy drawings of hanok alleys, a bicycle at sunrise, a cat by the kettle — one Korean word on every page.",
    price="Paperback · US$9.99 · 108 pages",
    img=("/assets/hanok-mornings-cover.jpg", 1000, 1000,
         "Cover of Hanok Mornings — a snowy hanok alley at sunrise with a bicycle and a cat"),
    buys=[("Buy on Amazon", "https://www.amazon.com/dp/B0HV5G8HG6")],
    more=("/en-hanok-mornings.html", "Look inside the book"),
)

HANOK_KO = dict(
    title="Hanok Mornings (컬러링북)",
    hook="한옥 골목·길거리 음식·조용한 찻집 48장을 굵고 단순한 선으로. 페이지마다 한국어 단어 하나.",
    price="종이책 US$9.99 · 108쪽 · 8.5×8.5in",
    img=("/assets/hanok-mornings-cover.jpg", 1000, 1000,
         "『Hanok Mornings』 표지 — 눈 내린 한옥 골목, 자전거와 고양이"),
    buys=[("아마존에서 구매", "https://www.amazon.com/dp/B0HV5G8HG6")],
    more=("/en-hanok-mornings.html", "책 소개 보기"),
)

TECH_EN = dict(
    title="iPhone Repair Engineering",
    hook="How iPhones fail and how to decide: 25 chapters, 50 diagrams, 66 tables — not a teardown manual.",
    price="Kindle US$9.99 · Paperback US$24.99 — in review at Amazon KDP (7 Dec 2026)",
    img=("/assets/book-iphone-repair-en-cover.jpg", 900, 1440,
         "Cover of iPhone Repair Engineering by Myeongeun Oh"),
    buys=[],
    more=("/en-iphone-repair.html", "Editions, sample & errata"),
)

TECH_KO = dict(
    title="『아이폰 수리 엔지니어링』",
    hook="아이폰이 왜 고장 나는지, 무엇을 확인하고 무엇을 멈춰야 하는지. 6부 25장·도해 50컷·실전 표 66개·부록 5종.",
    price="종이책 27,000원 (부크크 판매 중) · 전자책 9,900원 (판매 중)",
    img=("/assets/book-iphone-repair-cover.jpg", 900, 1440,
         "『아이폰 수리 엔지니어링』 표지"),
    buys=[("유페이퍼에서 구매 · 15,900원", "https://loveinus.upaper.kr/content/1233489")],
    more=("/book-iphone-repair.html", "구성·정오표 보기"),
)


def card(c, lang="en"):
    img, w, h, alt = c["img"]
    out = [f'''    <div class="card" style="display:flex;flex-direction:column;padding:18px">''']
    out.append(f'''      <a href="{c['more'][0]}" style="display:block;margin:0 auto 12px"><img src="{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy" style="width:150px;height:auto;border-radius:8px;border:1px solid var(--line)"></a>''')
    out.append(f'''      <h3 style="font-size:17px;margin:0 0 6px;line-height:1.35">{c['title']}</h3>''')
    out.append(f'''      <p style="margin:0 0 8px;font-size:13.8px;color:var(--muted);line-height:1.55">{c['hook']}</p>''')
    out.append(f'''      <p style="margin:0 0 12px;font-weight:800;font-size:14.5px;line-height:1.45">{c['price']}</p>''')
    for i, (label, url) in enumerate(c["buys"]):
        cls = "btn primary" if i == 0 else "btn ghost"
        style = "text-align:center;font-size:14.5px;padding:11px 12px;margin-top:" + ("auto" if i == 0 else "8px")
        ext = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
        out.append(f'''      <a class="{cls}" style="{style}" href="{url}"{ext}>{label}</a>''')
    murl, mlabel = c["more"]
    mext = ' target="_blank" rel="noopener me"' if murl.startswith("http") else ""
    mtop = "8px" if c["buys"] else "auto"
    out.append(f'''      <a href="{murl}"{mext} style="display:block;text-align:center;margin-top:{mtop};font-size:13.5px;font-weight:700">{mlabel} →</a>''')
    out.append("    </div>")
    return "\n".join(out)


def block(cards, lang="en", sub=None):
    if lang == "en":
        head = "More by Myeongeun Oh"
        sub = sub or ("Three other things from the same shop in Asan. The price and the store are printed on each "
                      "card; this page sells nothing itself.")
        note = ('Prices and editions as of 8 December 2026, in the currency each store shows; the store page is the '
                '<span>source of truth</span> for price and stock. '
                '<a href="/en-founder.html">About Myeongeun Oh (Gomgomhi)</a> · '
                '<a href="/">FIX U Cheonan iPhone Repair</a>, the shop where all of it was written.')
    else:
        head = "오명은 작가의 다른 작품"
        sub = sub or ("같은 가게에서 나온 세 가지입니다. 카드에 가격과 판매처를 그대로 적었고, 지금 살 수 있는 것만 "
                      "구매 버튼을 달았습니다.")
        note = ('가격·판본은 2026년 12월 8일 기준이며, 결제는 각 상점에서 이루어집니다. 가격·재고의 기준은 상점 페이지입니다. '
                '<a href="/author-oh-myeongeun.html">오명은(곰곰히) 소개</a> · '
                '<a href="/">픽스유 천안 아이폰수리점</a>')
    body = "\n".join(card(c, lang) for c in cards)
    return f'''{START}
  <section id="more-books" aria-labelledby="more-books-h" style="margin:34px 0 0;border-top:1px solid var(--line);padding-top:26px">
  <h2 id="more-books-h" style="margin:0 0 6px">{head}</h2>
  <p class="sub" style="margin:0 0 18px">{sub}</p>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(232px,1fr));gap:16px">
{body}
  </div>
  <p class="note" style="margin-top:14px">{note}</p>
  </section>
  {END}
'''


# ---------------------------------------------------------------- 페이지별 카드
PAGES = {
    # 영문 시집 → 노래(OST)·컬러링북·기술서 영문판(심사 중)
    "en-choseol.html": (block([OST, HANOK, TECH_EN], "en",
                              sub="Three other things from the same shop in Asan — the same poems as songs, a Korean "
                                  "town to colour in, and a book on why iPhones fail. The price and the store are on "
                                  "each card; this page sells nothing itself."),
                        '  <p class="note" style="margin-top:26px">This page introduces the English edition of the collection:'),
    # 국문 시집 → 컬러링북·OST·기술서 국문 전자책(판매 중)
    "book-choseol.html": (block([HANOK_KO, OST_KO, TECH_KO], "ko",
                                sub="같은 가게에서 나온 세 가지입니다 — 색칠하는 한국 풍경, 시집의 시로 만든 노래, "
                                    "아이폰이 고장 나는 이유를 다룬 책. 카드에 가격과 판매처를 그대로 적었고, 지금 살 수 "
                                    "있는 것만 구매 버튼을 달았습니다."),
                          '  <p class="note" style="margin-top:26px">이 페이지는 시집의 표지와 구성'),
    # 컬러링북 → 영문 시집·OST·기술서 영문판(심사 중)
    "en-hanok-mornings.html": (block([CHOSEOL_EN, OST, TECH_EN], "en",
                                     sub="Three other things from the same shop in Asan — the poems these drawings come "
                                         "from, the same poems as songs, and a book on why iPhones fail. The price and "
                                         "the store are on each card; this page sells nothing itself."),
                               '  <section>\n    <h2>More from the same shop</h2>'),
    # 기술서 국문 → 영문 시집·컬러링북·OST
    "book-iphone-repair.html": (block([CHOSEOL_KO, HANOK_KO, OST_KO], "ko",
                                     sub="같은 가게에서 나온 세 가지입니다 — 132편의 시를 담은 시집, 시집의 시로 만든 노래, "
                                         "색칠하는 한국 풍경. 카드에 가격과 판매처를 그대로 적었고, 지금 살 수 있는 것만 "
                                         "구매 버튼을 달았습니다."),
                                '  <p class="note" style="margin-top:26px">이 페이지는 책의 구성과 수록 스펙'),
    # 기술서 영문 → 영문 시집·컬러링북·OST
    "en-iphone-repair.html": (block([CHOSEOL_EN, HANOK, OST], "en",
                                   sub="Three other things from the same shop in Asan — 132 poems of Korean life, the "
                                       "songs made from them, and a Korean town to colour in. The price and the store "
                                       "are on each card; this page sells nothing itself."),
                              '  <p class="note" style="margin-top:26px">This page describes the book\'s structure'),
}

# en-hanok-mornings.html은 낡은 「More from the same shop」 섹션 전체를 카드 블록으로 바꾼다.
HANOK_OLD_SECTION_RE = re.compile(
    r'  <section>\n    <h2>More from the same shop</h2>.*?\n  </section>\n', re.S)


def apply(fname, new_block, anchor):
    path = os.path.join(OUT, fname)
    s = io.open(path, encoding="utf-8").read()
    if START in s:
        # 재실행: 블록 자리를 새 블록으로 그대로 갈아 끼운다(블록이 낡은 섹션을 대신한 페이지도 안전).
        s = re.sub(re.escape(START) + r".*?" + re.escape(END), new_block.rstrip("\n"), s, flags=re.S)
        io.open(path, "w", encoding="utf-8").write(s)
        print(f"{fname}: cross-sell block replaced ({len(s)} bytes total)")
        return
    if fname == "en-hanok-mornings.html":
        s2, n = HANOK_OLD_SECTION_RE.subn(new_block, s, count=1)
        if n != 1:
            raise SystemExit("hanok old section not found")
        s = s2
    else:
        if anchor not in s:
            raise SystemExit(f"{fname}: anchor not found")
        s = s.replace(anchor, new_block + anchor, 1)
    io.open(path, "w", encoding="utf-8").write(s)
    print(f"{fname}: cross-sell block written ({len(new_block)} bytes)")


def main():
    for fname, (blk, anchor) in PAGES.items():
        apply(fname, blk, anchor)


if __name__ == "__main__":
    main()
