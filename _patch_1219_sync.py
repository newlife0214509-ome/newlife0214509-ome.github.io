# -*- coding: utf-8 -*-
"""2026-12-19 — 신간·신규 라이브·판매 상태 동기화 (멱등).

반영 내용
 A. 유페이퍼 『초설』 1233232 승인(2026-12-18 14:50) → 유페이퍼 판매 12종
    (같은 날 14:50~14:52 쿠우 5종도 일괄 승인)
 B. 알라딘 eBook 『아이폰 수리 엔지니어링』 상용화(2026-12-18 17:12~17:28)
    https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410075850 (2026-12-19 실측 확인)
 C. 부크크 732936 『쿠우와 함께하는 몽골어 첫 한글 + 한국생활 색칠』 종이책 입점(2026-12-18 12:07)
    https://bookk.co.kr/bookStore/6b20eabf80be3cb84f8462c1 (2026-12-19 curl 200 확인)
 D. 신규 라이브 채널: LaunchFree.io(2026-12-19 09:03) · VibeCodersZone(2026-12-17 19:40 승인)
    · Color4U(2026-12-19 08:25 @ome5) — channels.html·llms.txt·llms-full.txt
 E. @ome5 12-18 15:05~18:01 신규 라이브(비로그인 curl 200 확인): Pinterest 4핀 · dev.to · built.indie
    product-4kfb · note.com · Pinterest 5핀
 F. PeerPush 제품 페이지 링크(en-choseol.html — 소유확인용)
"""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}
warn = []

ALADIN = "https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410075850"
BOOKK_MN = "https://bookk.co.kr/bookStore/6b20eabf80be3cb84f8462c1"
UPAPER_CHOSEOL = "https://loveinus.upaper.kr/content/1233232"
LAUNCHFREE = "https://launchfree.io/listings/choseol-the-first-snow.html"
VIBECODERS = "https://vibecoderszone.com/tools/fix-u-cheonan-iphone-repair"
COLOR4U = "https://color4u.co/@myeongeunohgomgomhi"
NOTE2 = "https://note.com/gomgomhi/n/n88feedd3671e"
PEERPUSH = "https://peerpush.com/p/choseol-the-first-snow"
PIN4 = ["https://www.pinterest.com/pin/286823070015412915/", "https://www.pinterest.com/pin/286823070015412922/",
        "https://www.pinterest.com/pin/286823070015412932/", "https://www.pinterest.com/pin/286823070015412950/"]
PIN5 = ["https://www.pinterest.com/pin/286823070015414551/", "https://www.pinterest.com/pin/286823070015414564/",
        "https://www.pinterest.com/pin/286823070015414589/", "https://www.pinterest.com/pin/286823070015414621/",
        "https://www.pinterest.com/pin/286823070015414629/"]
DEVTO = "https://dev.to/gomgomhi/what-i-left-unsettled-in-english-translating-132-korean-poems-line-by-line-11eb"
BUILT = "https://built.indie.pit.world/p/product-4kfb"
BROWNBOOK = "https://www.brownbook.net/business/56476435/fixu-cheonan-iphone-repair"


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)


def edit(name, pairs):
    s = read(name)
    n = 0
    for old, new in pairs:
        c = s.count(old)
        if c == 0:
            continue
        if c > 1:
            warn.append("%s: '%s…' %d회 — 건너뜀" % (name, old[:50], c))
            continue
        s = s.replace(old, new)
        n += 1
    if n:
        write(name, s)
        changed[name] = changed.get(name, 0) + n


# --------------------------------------------------------------- A/B/C: 상태 갱신
edit("books.html", [
    ("유페이퍼 전자책 4,900원(2026-12-15 18:50 재판매신청·승인 대기 — 132편 시 제목 양식 통일 후 교체)",
     "유페이퍼 전자책 4,900원(2026-12-18 14:50 승인·판매 중)"),
    ('<a href="https://bookk.co.kr/bookStore/6b19126cedb44c26254bdd26" target="_blank" rel="noopener">부크크 서점</a> · <a href="/book-choseol.html">국문 페이지</a>',
     '<a href="https://bookk.co.kr/bookStore/6b19126cedb44c26254bdd26" target="_blank" rel="noopener">부크크 서점</a> · <a href="%s" target="_blank" rel="noopener">유페이퍼</a> · <a href="/book-choseol.html">국문 페이지</a>' % UPAPER_CHOSEOL),
    ("<b>교보eBook 9,900원(10% 쿠폰 8,910원 · 2026-12-18 상용화)</b> · 종이책 27,000원(부크크)",
     "<b>교보eBook 9,900원(10% 쿠폰 8,910원 · 2026-12-18 상용화)</b> · <b>알라딘 eBook 9,900원(2026-12-18 상용화)</b> · 종이책 27,000원(부크크)"),
    ('<a href="https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345" target="_blank" rel="noopener">교보eBook</a> · <a href="https://bookk.co.kr/bookStore/6b16740d4d859fcafaa265a8"',
     '<a href="https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345" target="_blank" rel="noopener">교보eBook</a> · <a href="%s" target="_blank" rel="noopener">알라딘 eBook</a> · <a href="https://bookk.co.kr/bookStore/6b16740d4d859fcafaa265a8"' % ALADIN),
    ("부크크 종이책 15,900원(심사 요청, 도서번호 732936 — 726940 반려 후 12-15 재제출)",
     "부크크 종이책 15,900원(2026-12-18 입점·판매 중, 도서번호 732936)"),
    ('<a href="https://loveinus.upaper.kr/content/1234314" target="_blank" rel="noopener">유페이퍼</a> · <a href="/book-cou-mongolian.html">국문 페이지</a>',
     '<a href="https://loveinus.upaper.kr/content/1234314" target="_blank" rel="noopener">유페이퍼</a> · <a href="%s" target="_blank" rel="noopener">부크크 서점</a> · <a href="/book-cou-mongolian.html">국문 페이지</a>' % BOOKK_MN),
    ("<b>판매 중 11종</b> — 『아이폰 수리 엔지니어링』 9,900원(1233489)",
     "<b>판매 중 12종</b> — 『초설』 4,900원(1233232, 2026-12-18 14:50 승인) · 『아이폰 수리 엔지니어링』 9,900원(1233489)"),
    ("      승인 대기 1종 — 『초설』 4,900원(1233232, 12-13 6,500→4,900 인하, 12-15 18:50 132편 시 제목 양식 통일 후 재판매신청). (2026-12-15 18:51 실측)</p>",
     "      2026-12-18 14:50 『초설』 4,900원(1233232) 승인(같은 날 14:50~14:52 쿠우 5종도 일괄 승인)으로 <b>유페이퍼 판매 12종</b>이 됐습니다. (2026-12-18 14:52 실측)</p>"),
])

edit("book-choseol.html", [
    ("국문 전자책(유페이퍼 4,900원) 2026-12-15 재판매신청·승인 대기",
     "국문 전자책(유페이퍼 4,900원) 2026-12-18 14:50 승인·판매 중"),
    ("전자책(유페이퍼 4,900원, 12-13 6,500→4,900 인하)은 2026-12-15 132편 시 제목 양식(.poem h3 굵게·진남색·밑줄)을 통일한 파일로 교체해 재판매신청했고, 승인을 기다리고 있습니다.",
     "전자책(유페이퍼 4,900원, 12-13 6,500→4,900 인하)은 2026-12-15 132편 시 제목 양식(.poem h3 굵게·진남색·밑줄)을 통일한 파일로 교체해 재판매신청했고, 2026-12-18 14:50 승인되어 판매 중입니다."),
    ("국문 전자책(유페이퍼 4,900원, 12-13 인하)은 출간 심사를 받고 있습니다.</p>",
     "국문 전자책(유페이퍼 4,900원, 12-13 인하)은 2026-12-18 14:50 승인되어 판매 중입니다.</p>"),
    ("<td>출간 심사 중(2026-12-15 재판매신청) · 책키 356229</td>",
     '<td><b>판매 중</b>(2026-12-18 14:50 승인) · 책키 356229 · <a href="%s" target="_blank" rel="noopener">유페이퍼에서 보기</a></td>' % UPAPER_CHOSEOL),
    ("종이책 15,000원, 전자책 4,900원(유페이퍼 승인 대기)입니다.",
     "종이책 15,000원, 전자책 4,900원(유페이퍼)입니다."),
    ('      <a class="btn primary" href="https://loveinus.upaper.kr/content/1233889" target="_blank" rel="noopener">필사 노트 · 2,900원 (유페이퍼)</a>\n',
     '      <a class="btn primary" href="%s" target="_blank" rel="noopener">국문 전자책 · 4,900원 (유페이퍼)</a>\n      <a class="btn ghost" href="https://loveinus.upaper.kr/content/1233889" target="_blank" rel="noopener">필사 노트 · 2,900원 (유페이퍼)</a>\n' % UPAPER_CHOSEOL),
])

edit("book-iphone-repair.html", [
    ("교보eBook에는 유페이퍼가 보낸 전자책이 상용화되어 9,900원(10% 쿠폰가 8,910원)에 판매 중입니다(상품 E000013978345, 2026-12-18 확인). 예스24·알라딘·영풍문고 오프라인 서점 유통은 확인 중이며 최장 4주가 걸립니다.",
     '교보eBook에는 유페이퍼가 보낸 전자책이 상용화되어 9,900원(10%% 쿠폰가 8,910원)에 판매 중입니다(상품 E000013978345, 2026-12-18 확인). <b>알라딘 eBook에도 2026-12-18 상용화</b>되어 <a href="%s" target="_blank" rel="noopener">알라딘 도서 페이지</a>(상품 410075850)에서 판매 중입니다(2026-12-19 확인). 예스24·영풍문고 오프라인 서점 유통은 확인 중이며 최장 4주가 걸립니다.' % ALADIN),
])

edit("book-cou-mongolian.html", [
    ("<td>심사 요청 (도서번호 732936, 2026-12-15 표지·책등 도서명 통일 후 재제출) — 승인·최종 입점 뒤 서점 판매</td>",
     '<td><b>판매 중</b>(2026-12-18 최종 입점, 도서번호 732936) — <a href="%s" target="_blank" rel="noopener">부크크 서점에서 보기</a></td>' % BOOKK_MN),
])
edit("en-cou-mongolian.html", [
    ("<td>In review (no. 732936, resubmitted 15 December 2026)</td>",
     '<td><b>On sale</b> (listed 18 December 2026, no. 732936) — <a href="%s" target="_blank" rel="noopener">View at Bookk</a></td>' % BOOKK_MN),
])

# --------------------------------------------------------------- D/E/F: 채널 행 추가 (channels.html)
CH_ANCHOR = "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>"

NEW_ROWS = (
    '<tr><td><a href="%s" target="_blank" rel="noopener">LaunchFree.io (The Runway) — CHOSEOL: The First Snow</a></td>'
    '<td>2026-12-19 09:03 라이브 메일 확인 · 이쪽 비로그인 curl <b>200 · 29,448B</b> — 영구 <b>dofollow</b>(rel=noopener) · 사람 심사 통과 · sitemap 등재(2026-12-18 접수분)</td></tr>\n'
    '<tr><td><a href="%s" target="_blank" rel="noopener">VibeCodersZone — FIX U Cheonan iPhone Repair</a></td>'
    '<td>2026-12-17 19:40 승인 메일 확인 · 이쪽 비로그인 curl <b>200 · 121,624B</b> · 공식 사이트 링크 포함(픽스유 도구 디렉터리 등재)</td></tr>\n'
    '<tr><td><a href="%s" target="_blank" rel="noopener">Color4U — @myeongeunohgomgomhi (쿠우 색칠 페이지 6장)</a></td>'
    '<td>2026-12-19 08:25 @ome5 보고 — 쿠우 색칠 페이지 6장 전부 승인·게시. Spotlight 버튼 「My books &amp; music」 → Payhip 연결. 이쪽 비로그인 curl <b>200 · 20,076B</b></td></tr>\n'
    '<tr><td>@ome5 2026-12-18 15:05~18:01 신규 라이브 — <a href="%s" target="_blank" rel="noopener">dev.to 글</a> · <a href="%s" target="_blank" rel="noopener">built.indie iPhone Repair Engineering (product-4kfb)</a> · <a href="%s" target="_blank" rel="noopener">note.com 제2기사</a></td>'
    '<td>Pinterest 4핀(15:05): <a href="%s" target="_blank" rel="noopener">…412915</a> · <a href="%s" target="_blank" rel="noopener">…412922</a> · <a href="%s" target="_blank" rel="noopener">…412932</a> · <a href="%s" target="_blank" rel="noopener">…412950</a> · Pinterest 5핀(17:43~18:01): <a href="%s" target="_blank" rel="noopener">…414551</a> · <a href="%s" target="_blank" rel="noopener">…414564</a> · <a href="%s" target="_blank" rel="noopener">…414589</a> · <a href="%s" target="_blank" rel="noopener">…414621</a> · <a href="%s" target="_blank" rel="noopener">…414629</a> — 이쪽 비로그인 curl 200 실측(dev.to 78,756B · built.indie 44,510B · note.com 218,010B)</td></tr>\n'
    '<tr><td>Brownbook — <a href="%s" target="_blank" rel="noopener">FIX U Cheonan iPhone Repair (56476435)</a></td>'
    '<td>2026-12-18 새 디렉터리 라이브(@ome5) · 이쪽 curl은 403(봇 차단)이라 게시 회차 기록으로만 남김</td></tr>\n'
) % (LAUNCHFREE, VIBECODERS, COLOR4U, DEVTO, BUILT, NOTE2,
     PIN4[0], PIN4[1], PIN4[2], PIN4[3], PIN5[0], PIN5[1], PIN5[2], PIN5[3], PIN5[4], BROWNBOOK)

s = read("channels.html")
if LAUNCHFREE in s:
    print("channels.html: already synced, skip")
else:
    assert s.count(CH_ANCHOR) == 1, s.count(CH_ANCHOR)
    s = s.replace(CH_ANCHOR, NEW_ROWS + CH_ANCHOR)
    write("channels.html", s)
    changed["channels.html"] = changed.get("channels.html", 0) + 1

# 채널 표의 판매처에 알라딘·유페이퍼 초설·부크크 몽골어·PeerPush 행을 더한다.
STORE_ANCHOR = '<tr><td><a href="https://kmong.com/gig/910599" target="_blank" rel="noopener">크몽(Kmong)'
if "알라딘 eBook — 『아이폰 수리 엔지니어링』" not in s:
    i = s.find(STORE_ANCHOR)
    if i < 0:
        warn.append("channels store anchor 없음")
    else:
        rows = (
            '<tr><td><a href="%s" target="_blank" rel="noopener">알라딘 eBook — 『아이폰 수리 엔지니어링』</a></td><td>2026-12-18 17:12~17:28 유페이퍼 상용화 메일 확인 · 이쪽 curl 200(289,382B, 9,900원) — 유페이퍼가 보낸 전자책이 알라딘에 게시됨</td></tr>\n'
            '<tr><td><a href="%s" target="_blank" rel="noopener">유페이퍼 — 『초설』 전자책 (1233232)</a></td><td>2026-12-18 14:50 승인·판매 중 · 4,900원 · 이쪽 curl 200(134,236B) — 같은 날 14:50~14:52 쿠우 5종 일괄 승인으로 유페이퍼 판매 12종</td></tr>\n'
            '<tr><td><a href="%s" target="_blank" rel="noopener">부크크 서점 — 『쿠우와 함께하는 몽골어 첫 한글 + 한국생활 색칠』 종이책 (732936)</a></td><td>2026-12-18 12:07 최종 입점(@ome5) · 이쪽 curl 200(100,281B) · 15,900원 — 726940 반려 후 표지·책등 도서명 통일해 재제출분</td></tr>\n'
            '<tr><td><a href="%s" target="_blank" rel="noopener">PeerPush — CHOSEOL: The First Snow</a></td><td>무료 런치 큐 <b>#21535</b>(2026-12-19 입장, 12-18 #21722에서 전진) · 예상 ~3개월 18일 · 심사·노출은 큐 대기 중(크롤러 비노출). 프로필·설명 갱신, en-choseol.html에 소유확인 링크 → Verification 요청</td></tr>\n'
        ) % (ALADIN, UPAPER_CHOSEOL, BOOKK_MN, PEERPUSH)
        s = s[:i] + rows + s[i:]
        write("channels.html", s)
        changed["channels.html"] = changed.get("channels.html", 0) + 1

# --------------------------------------------------------------- llms.txt / llms-full.txt
LLMS_NEW = (
    "- 2026-12-19 — **무료 프로모션 종료 후속 정리 + 신간·신규 라이브 동기화**. ① 『CHOSEOL: The First Snow』 Kindle은 **US$2.99**·Paperback **US$8.99**로 정상 판매 중이며 무료 프로모션 안내는 사이트에서 제거했습니다. "
    "② **유페이퍼 『초설』 1233232 승인**(2026-12-18 14:50, 4,900원) — 같은 날 14:50~14:52 쿠우 5종 일괄 승인으로 유페이퍼 판매 **12종**. " + UPAPER_CHOSEOL + " "
    "③ **알라딘 eBook 『아이폰 수리 엔지니어링』 상용화**(2026-12-18 17:12~17:28, 9,900원) — " + ALADIN + " "
    "④ **부크크 732936 『쿠우와 함께하는 몽골어 첫 한글 + 한국생활 색칠』 종이책 입점**(2026-12-18 12:07, 15,900원) — " + BOOKK_MN + " "
    "⑤ **LaunchFree.io** 라이브(2026-12-19 09:03, dofollow) — " + LAUNCHFREE + " · **VibeCodersZone** 픽스유 라이브 — " + VIBECODERS + " · **Color4U** 쿠우 색칠 페이지 6장(2026-12-19 08:25) — " + COLOR4U + " "
    "⑥ @ome5 12-18 15:05~18:01 신규 라이브: dev.to " + DEVTO + " · built.indie " + BUILT + " · note.com " + NOTE2 + " · Pinterest 4핀 + 5핀 "
    "⑦ **PeerPush** 제품 페이지(무료 런치 큐 #21535) — " + PEERPUSH
)

s = read("llms.txt")
if "LaunchFree.io** 라이브(2026-12-19 09:03" not in s:
    anchor = "\nAgentWebMap verification:"
    if anchor in s:
        s = s.replace(anchor, "\n" + LLMS_NEW + "\n" + anchor, 1)
        write("llms.txt", s)
        changed["llms.txt"] = changed.get("llms.txt", 0) + 1
    else:
        warn.append("llms.txt anchor 없음")

LLMS_FULL_NEW = (
    "\n\n### 2026-12-19 — 무료 프로모션 종료 후속 정리 + 신간·신규 라이브 동기화\n\n"
    "『CHOSEOL: The First Snow』 Kindle은 **US$2.99**·Paperback **US$8.99**로 정상 판매 중이며 무료 프로모션 기간 안내는 공식 사이트·AI 문서에서 제거했습니다. "
    "**유페이퍼 『초설』 1233232**가 2026-12-18 14:50 승인되어(4,900원, 같은 날 14:50~14:52 쿠우 5종 일괄 승인) 유페이퍼 판매는 **12종**이 됐습니다: " + UPAPER_CHOSEOL + ". "
    "**알라딘 eBook 『아이폰 수리 엔지니어링』**이 2026-12-18 상용화됐습니다(9,900원, " + ALADIN + "). "
    "**부크크 732936** 『쿠우와 함께하는 몽골어 첫 한글 + 한국생활 색칠』 종이책이 2026-12-18 12:07 최종 입점했습니다(15,900원, " + BOOKK_MN + "). "
    "새 라이브 채널: **LaunchFree.io** " + LAUNCHFREE + "(2026-12-19 09:03, dofollow) · **VibeCodersZone** " + VIBECODERS + " · **Color4U** " + COLOR4U + "(쿠우 색칠 페이지 6장, 2026-12-19 08:25). "
    "@ome5 12-18 15:05~18:01 신규 라이브: dev.to " + DEVTO + " · built.indie " + BUILT + " · note.com " + NOTE2 + " · Pinterest 4핀·5핀. "
    "**PeerPush** 제품 페이지(무료 런치 큐 #21535) " + PEERPUSH + "."
)
s = read("llms-full.txt")
if "LaunchFree.io** " not in s:
    s = s.rstrip("\n") + LLMS_FULL_NEW + "\n"
    write("llms-full.txt", s)
    changed["llms-full.txt"] = changed.get("llms-full.txt", 0) + 1

# --------------------------------------------------------------- F. en-choseol.html — PeerPush 소유확인 링크
edit("en-choseol.html", [
    ('<a href="https://www.tumblr.com/gomgomhipoems" target="_blank" rel="noopener">Tumblr (gomgomhipoems)</a> — the poem, the coloring book, the K-Wave Hangul workbook, the used-iPhone field kit and the OST.',
     '<a href="https://www.tumblr.com/gomgomhipoems" target="_blank" rel="noopener">Tumblr (gomgomhipoems)</a> — the poem, the coloring book, the K-Wave Hangul workbook, the used-iPhone field kit and the OST. The book is also listed on <a href="%s" target="_blank" rel="noopener">PeerPush</a>.' % PEERPUSH),
])

print("changed:", changed)
print("warn:", warn)
