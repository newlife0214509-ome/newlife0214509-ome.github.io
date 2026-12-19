# -*- coding: utf-8 -*-
"""2026-12-19 11:30 회차 — 예스24 eBook 상용화(uid 2047) · 알라딘 보강 · @ome5 6건 동기화 · 상단 교차 CTA (멱등)."""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}
warn = []

YES24 = "https://www.yes24.com/product/goods/206626498"
ALADIN = "https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410075850"
KYOBO = "https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345"

# @ome5 2026-12-19 11:3x 해외 실유입 집중 배포 6건 (전부 HTTP 200 · 이쪽 curl 재확인)
NOTE4 = "https://note.com/gomgomhi/n/nefd901c91c9c"
DEVTO_WET = "https://dev.to/gomgomhi/a-wet-iphone-rarely-dies-on-day-one-where-water-damage-hides-and-when-a-repair-is-worth-paying-for-cc6"
PINS = [
    "https://www.pinterest.com/pin/286823070015428702/",
    "https://www.pinterest.com/pin/286823070015428716/",
    "https://www.pinterest.com/pin/286823070015428727/",
    "https://www.pinterest.com/pin/286823070015428734/",
]


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)


def rep(name, pairs):
    s = read(name)
    n = 0
    for old, new in pairs:
        c = s.count(old)
        if c == 0:
            continue
        s = s.replace(old, new)
        n += c
    if n:
        write(name, s)
        changed[name] = changed.get(name, 0) + n
    else:
        warn.append("no-op " + name)


# ---------- 1. book-iphone-repair.html — 예스24/알라딘 링크 ----------
if "yes24.com/product/goods/206626498" not in read("book-iphone-repair.html"):
    rep("book-iphone-repair.html", [
        ("교보eBook에서 보기(10% 쿠폰 8,910원)</a> · 공식 출간일 2026-12-21</td></tr>",
         "교보eBook에서 보기(10% 쿠폰 8,910원)</a> · "
         "<a href=\"" + ALADIN + "\" target=\"_blank\" rel=\"noopener\">알라딘 eBook에서 보기</a> · "
         "<a href=\"" + YES24 + "\" target=\"_blank\" rel=\"noopener\">예스24 eBook에서 보기</a> · 공식 출간일 2026-12-21</td></tr>"),
        ("예스24·영풍문고 오프라인 서점 유통은 확인 중이며 최장 4주가 걸립니다.",
         "<b>예스24 eBook에도 2026-12-19 10:46 상용화</b>되어 "
         "<a href=\"" + YES24 + "\" target=\"_blank\" rel=\"noopener\">예스24 eBook 도서 페이지</a>"
         "(상품 206626498, 9,900원, 10% 쿠폰 8,910원, 2026-12-21 출간 표기, 2026-12-19 확인)에서 판매 중입니다. "
         "영풍문고 오프라인 서점 유통은 확인 중이며 최장 4주가 걸립니다."),
        ("https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345 · 예스24·알라딘·영풍문고 유통은 확인 중 최장 4주)",
         KYOBO + " · 알라딘 eBook 상용화 2026-12-18: " + ALADIN +
         " · 예스24 eBook 상용화 2026-12-19 10:46: " + YES24 +
         " (9,900원, 10% 쿠폰 8,910원) · 영풍문고 유통은 확인 중 최장 4주)"),
    ])

# ---------- 2. en-iphone-repair.html — 예스24/알라딘 ----------
if "yes24.com/product/goods/206626498" not in read("en-iphone-repair.html"):
    rep("en-iphone-repair.html", [
        ("<a href=\"https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345\" target=\"_blank\" rel=\"noopener\">Kyobo eBook</a> (₩9,900, 10% coupon ₩8,910, verified 18 Dec 2026) · official release 2026-12-21</td></tr>",
         "<a href=\"https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345\" target=\"_blank\" rel=\"noopener\">Kyobo eBook</a> (₩9,900, 10% coupon ₩8,910, verified 18 Dec 2026) · "
         "<a href=\"" + ALADIN + "\" target=\"_blank\" rel=\"noopener\">Aladin eBook</a> (₩9,900, verified 18 Dec 2026) · "
         "<a href=\"" + YES24 + "\" target=\"_blank\" rel=\"noopener\">Yes24 eBook</a> (₩9,900, 10% coupon ₩8,910, verified 19 Dec 2026) · official release 2026-12-21</td></tr>"),
        ("the Korean ebook at Upaper (₩9,900), and the English Kindle and paperback editions at Amazon.</p>",
         "the Korean ebook at Upaper (₩9,900; also on Kyobo eBook, Aladin eBook and Yes24 eBook), and the English Kindle and paperback editions at Amazon.</p>"),
        ("; Korean offline distribution through Kyobo, Yes24, Aladin and Youngpoong is being arranged and can take up to four weeks.",
         "; the Korean ebook is also sold on Kyobo eBook (" + KYOBO + "), Aladin eBook (" + ALADIN + ") and Yes24 eBook (" + YES24 +
         ", ₩9,900, 10% coupon ₩8,910, verified 19 Dec 2026); Korean offline distribution of the paperback through Youngpoong is being arranged and can take up to four weeks."),
    ])

# ---------- 3. books.html — 예스24 ----------
if "yes24.com/product/goods/206626498" not in read("books.html"):
    rep("books.html", [
        ("<b>알라딘 eBook 9,900원(2026-12-18 상용화)</b> · 종이책 27,000원(부크크)</td><td>",
         "<b>알라딘 eBook 9,900원(2026-12-18 상용화)</b> · <b>예스24 eBook 9,900원(10% 쿠폰 8,910원 · 2026-12-19 상용화)</b> · 종이책 27,000원(부크크)</td><td>"),
        ("<a href=\"https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410075850\" target=\"_blank\" rel=\"noopener\">알라딘 eBook</a> · <a href=\"https://bookk.co.kr/bookStore/6b16740d4d859fcafaa265a8\"",
         "<a href=\"https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410075850\" target=\"_blank\" rel=\"noopener\">알라딘 eBook</a> · <a href=\"" + YES24 + "\" target=\"_blank\" rel=\"noopener\">예스24 eBook</a> · <a href=\"https://bookk.co.kr/bookStore/6b16740d4d859fcafaa265a8\""),
    ])

# ---------- 4. 채널 표(channels.html) — 교보·예스24 판매처 + 6건 ----------
CH = read("channels.html")
if YES24 not in CH:
    anchor = "<tr><td><a href=\"https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410075850\" target=\"_blank\" rel=\"noopener\">알라딘 eBook — 『아이폰 수리 엔지니어링』</a></td>"
    assert CH.count(anchor) == 1, CH.count(anchor)
    row_end = CH.index("</tr>", CH.index(anchor)) + len("</tr>\n")
    new_rows = (
        "<tr><td><a href=\"" + KYOBO + "\" target=\"_blank\" rel=\"noopener\">교보eBook — 『아이폰 수리 엔지니어링』 (E000013978345)</a></td>"
        "<td>2026-12-18 상용화 · 9,900원(10% 쿠폰 8,910원) · UCI 1112611098002480 · 2026-12-21 출간 표기 — 2026-12-19 이쪽 curl 200 확인</td></tr>\n"
        "<tr><td><a href=\"" + YES24 + "\" target=\"_blank\" rel=\"noopener\">예스24 eBook — 『아이폰 수리 엔지니어링』 (206626498)</a></td>"
        "<td>2026-12-19 10:46 유페이퍼 상용화 메일(uid 2047) 확인 · 이쪽 비로그인 curl <b>200 · 298,131B</b> — 「[전자책] 아이폰 수리 엔지니어링 | 오명은 | 유페이퍼」 9,900원(10% 쿠폰 8,910원) · 2026-12-21 출간 표기</td></tr>\n"
    )
    CH = CH[:row_end] + new_rows + CH[row_end:]
    write("channels.html", CH)
    changed["channels.html"] = changed.get("channels.html", 0) + 2
else:
    warn.append("channels.html YES24 already")

CH = read("channels.html")
if NOTE4 not in CH:
    ANCH = "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>"
    assert CH.count(ANCH) == 1, CH.count(ANCH)
    rows = (
        "<tr><td><a href=\"" + NOTE4 + "\" target=\"_blank\" rel=\"noopener\">note.com 제4기사 — 12/20 일본어판 D-1 · 킨들 2관왕</a></td>"
        "<td>2026-12-19 @ome5 해외 실유입 집중 배포 · 이쪽 비로그인 curl <b>200 · 238,045B</b></td></tr>\n"
        "<tr><td><a href=\"" + DEVTO_WET + "\" target=\"_blank\" rel=\"noopener\">DEV Community (gomgomhi) — 「A wet iPhone rarely dies on day one: where water damage hides and when a repair is worth paying for」</a></td>"
        "<td>2026-12-19 @ome5 해외 실유입 집중 배포 · 이쪽 비로그인 curl <b>200 · 83,162B</b> — 침수·중고폰 영문 글</td></tr>\n"
        "<tr><td>Pinterest 신규 4핀 (2026-12-19 @ome5)</td><td>"
        "<a href=\"" + PINS[0] + "\" target=\"_blank\" rel=\"noopener\">pin/286823070015428702</a> · "
        "<a href=\"" + PINS[1] + "\" target=\"_blank\" rel=\"noopener\">pin/286823070015428716</a> · "
        "<a href=\"" + PINS[2] + "\" target=\"_blank\" rel=\"noopener\">pin/286823070015428727</a> · "
        "<a href=\"" + PINS[3] + "\" target=\"_blank\" rel=\"noopener\">pin/286823070015428734</a> — 이쪽 비로그인 curl 모두 200 (1.36~1.40MB)</td></tr>\n"
    )
    CH = CH.replace(ANCH, rows + ANCH)
    write("channels.html", CH)
    changed["channels.html"] = changed.get("channels.html", 0) + 3
else:
    warn.append("channels.html 6 live already")

# ---------- 5. 상단 교차 CTA (판매 돌파 신규 실행) ----------
BOX_KO = (
    "<div id=\"crosssell-1219\" style=\"border:1px solid #bfdbfe;background:#eff6ff;border-radius:12px;padding:12px 14px;margin:14px 0 0;font-size:14.5px;line-height:1.65\">"
    "<b>지금 중고폰을 사거나 팔려고 하나요?</b> 이 책 부록 B(중고폰 30분 감별 시트)를 현장용 3분 체크 10항목으로 줄인 "
    "<a href=\"/ko-field-kit.html\"><b>『중고폰 실전 키트』</b></a>는 Payhip 결제창 코드 <b>KIT99KR</b>로 <b>US$0.99</b>(정가 US$9.99, 선착순 30명, 2026-12-15 결제창 실측)이고, "
    "영문판은 코드 <b>FIRST99</b>로 <b>US$0.99</b>입니다 → <a href=\"https://payhip.com/b/H8aAS\" target=\"_blank\" rel=\"noopener\">Payhip 국문 키트</a> · "
    "<a href=\"https://payhip.com/b/8enUt\" target=\"_blank\" rel=\"noopener\">Payhip 영문 Field Kit</a>. "
    "휴대폰이 처음인 부모님께는 <a href=\"https://kmong.com/gig/910599\" target=\"_blank\" rel=\"noopener\">『시니어 스마트폰 100문장 큰글씨 사용법』(크몽 · 19,000원)</a>을 권합니다.</div>\n"
)
s = read("book-iphone-repair.html")
if "crosssell-1219" not in s:
    anchor = "      <p class=\"note\" style=\"margin-top:16px\"><b>English</b>"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, "      " + BOX_KO + anchor)
    write("book-iphone-repair.html", s)
    changed["book-iphone-repair.html"] = changed.get("book-iphone-repair.html", 0) + 1

BOX_EN = (
    "<div id=\"crosssell-1219\" style=\"border:1px solid #bfdbfe;background:#eff6ff;border-radius:12px;padding:12px 14px;margin:14px 0 0;font-size:14.5px;line-height:1.65\">"
    "<b>Buying a used iPhone this week?</b> The companion <a href=\"/en-field-kit.html\"><b>Used iPhone Field Kit</b></a> turns Appendix B into a 3-minute, 10-point meetup checklist — "
    "<b>US$0.99</b> with code <b>FIRST99</b> at Payhip checkout (list US$13, first 30 buyers, verified 15 Dec 2026): "
    "<a href=\"https://payhip.com/b/8enUt\" target=\"_blank\" rel=\"noopener\">payhip.com/b/8enUt</a>. "
    "Korean edition: code <b>KIT99KR</b>, US$0.99. Phone-shy parents: <a href=\"https://kmong.com/gig/910599\" target=\"_blank\" rel=\"noopener\">시니어 스마트폰 100문장 (Kmong, ₩19,000)</a>.</div>\n"
)
s = read("en-iphone-repair.html")
if "crosssell-1219" not in s:
    anchor = "      <p class=\"note\" style=\"margin-top:16px\"><b>한국어</b>"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, "      " + BOX_EN + anchor)
    write("en-iphone-repair.html", s)
    changed["en-iphone-repair.html"] = changed.get("en-iphone-repair.html", 0) + 1

BOX_KOFK = (
    "<div id=\"crosssell-1219\" style=\"border:1px solid #bfdbfe;background:#eff6ff;border-radius:12px;padding:12px 14px;margin:14px 0 0;font-size:14.5px;line-height:1.65\">"
    "<b>점검이 끝난 뒤 “왜 그런지”가 궁금하거나 기기를 직접 진단한다면</b> — 같은 저자의 기술서 "
    "<a href=\"/book-iphone-repair.html\"><b>『아이폰 수리 엔지니어링』</b></a>(전자책 9,900원 · 교보eBook · 알라딘 eBook · <a href=\""
    + YES24 + "\" target=\"_blank\" rel=\"noopener\">예스24 eBook</a> · 종이책 27,000원)이 배터리·OLED·충전·침수 부식의 원리를 다룹니다. "
    "부모님께 휴대폰 쓰는 법을 알려 드린다면 <a href=\"https://kmong.com/gig/910599\" target=\"_blank\" rel=\"noopener\">『시니어 스마트폰 100문장 큰글씨 사용법』(크몽 · 19,000원)</a>.</div>\n"
)
s = read("ko-field-kit.html")
if "crosssell-1219" not in s:
    anchor = "<a class=\"btn ghost\" href=\"/books.html\">책 목록</a>\n      </div>"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, anchor + "\n      " + BOX_KOFK)
    write("ko-field-kit.html", s)
    changed["ko-field-kit.html"] = changed.get("ko-field-kit.html", 0) + 1

# ---------- 6. llms.txt ----------
LT = read("llms.txt")
if "yes24.com/product/goods/206626498" not in LT:
    old = "**교보eBook 상용화(2026-12-18 확인): https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345** (9,900원, 10% 쿠폰 8,910원, UCI 1112611098002480, 2026-12-21 출간 표기)."
    new = ("**교보eBook 상용화(2026-12-18 확인): " + KYOBO + "** (9,900원, 10% 쿠폰 8,910원, UCI 1112611098002480, 2026-12-21 출간 표기) · "
           "**알라딘 eBook 상용화(2026-12-18): " + ALADIN + "** · "
           "**예스24 eBook 상용화(2026-12-19 10:46 확인): " + YES24 + "** (9,900원, 10% 쿠폰 8,910원, 상품 206626498, 2026-12-21 출간 표기).")
    assert LT.count(old) == 1, LT.count(old)
    LT = LT.replace(old, new)
    write("llms.txt", LT)
    changed["llms.txt"] = changed.get("llms.txt", 0) + 1

LT = read("llms.txt")
if "2026-12-19 (3)" not in LT:
    line = (
        "- 2026-12-19 (3) — **예스24 eBook 상용화 + @ome5 해외 실유입 배포 6건**. "
        "① 유페이퍼 메일(10:46, uid 2047) 「아이폰 수리 엔지니어링 전자책이 예스24에 상용화 되었습니다」 → 예스24 eBook 상품 "
        + YES24 + " (비로그인 curl 200 · 298,131B · 「[전자책] 아이폰 수리 엔지니어링 | 오명은 | 유페이퍼」 · 9,900원, 10% 쿠폰 8,910원, 2026-12-21 출간 표기 · 상품 206626498). "
        "② @ome5 6건(이쪽 curl 200): note.com 제4기사 " + NOTE4 + " · dev.to 「A wet iPhone rarely dies on day one」 " + DEVTO_WET + " · Pinterest 4핀 "
        + " · ".join(PINS) + ". "
        "③ 『아이폰 수리 엔지니어링』 상단에 『중고폰 실전 키트』(KIT99KR US$0.99)·영문 Field Kit(FIRST99 US$0.99)·크몽 910599 교차 CTA 추가."
    )
    anchor = "\nAgentWebMap verification:"
    assert anchor in LT
    LT = LT.replace(anchor, "\n" + line + "\n" + anchor, 1)
    write("llms.txt", LT)
    changed["llms.txt"] = changed.get("llms.txt", 0) + 1

# ---------- 7. llms-full.txt ----------
LF = read("llms-full.txt")
if "yes24.com/product/goods/206626498" not in LF:
    old = "유페이퍼 전자책 9,900원(책키 356487) — 2026-12-07 판매 개시, 구매 링크 [아이폰 수리 엔지니어링 전자책 9,900원](https://loveinus.upaper.kr/content/1233489), 유페이퍼 공식 출간일 2026-12-21"
    new = old + (" · **전자책 상용화 3곳(2026-12-18~19, 각 9,900원·10% 쿠폰 8,910원, 2026-12-21 출간 표기)**: 교보eBook " + KYOBO
                 + " (E000013978345) · 알라딘 eBook " + ALADIN + " (410075850, 2026-12-18) · 예스24 eBook " + YES24
                 + " (206626498, 2026-12-19 10:46 상용화 메일)")
    assert LF.count(old) == 1, LF.count(old)
    LF = LF.replace(old, new)
    write("llms-full.txt", LF)
    changed["llms-full.txt"] = changed.get("llms-full.txt", 0) + 1

LF = read("llms-full.txt")
if "2026-12-19 (3)" not in LF:
    sec = (
        "\n\n### 2026-12-19 (3) — 예스24 eBook 상용화 · @ome5 6건 · 상단 교차 CTA\n\n"
        "① 유페이퍼 메일(2026-12-19 10:46, uid 2047) 「아이폰 수리 엔지니어링 전자책이 예스24에 상용화 되었습니다」를 받고 예스24 eBook 상품을 찾아 실측했습니다 — "
        + YES24 + " · HTTP 200 · 298,131B · 제목 「[전자책] 아이폰 수리 엔지니어링 | 오명은 | 유페이퍼」 · 9,900원(10% 쿠폰 8,910원) · 2026-12-21 출간 표기 · 상품 206626498. "
        "book-iphone-repair.html·en-iphone-repair.html·books.html·channels.html·llms에 반영했습니다(알라딘 eBook 링크도 함께 보강). "
        "② @ome5 해외 실유입 집중 배포 6건(이쪽 비로그인 curl 200): note.com 제4기사(12/20 일본어판 D-1 · 킨들 2관왕) " + NOTE4
        + " · dev.to 「A wet iPhone rarely dies on day one: where water damage hides and when a repair is worth paying for」 " + DEVTO_WET
        + " · Pinterest 4핀 " + " · ".join(PINS) + ". "
        "③ book-iphone-repair.html·en-iphone-repair.html·ko-field-kit.html 상단에 교차 CTA(#crosssell-1219)를 넣었습니다 — 『중고폰 실전 키트』 Payhip 코드 KIT99KR → US$0.99 · 영문 Field Kit 코드 FIRST99 → US$0.99 · 크몽 910599 『시니어 스마트폰 100문장』 19,000원."
    )
    LF = LF.rstrip("\n") + sec + "\n"
    write("llms-full.txt", LF)
    changed["llms-full.txt"] = changed.get("llms-full.txt", 0) + 1

print("changed:", changed)
print("warn:", warn)
