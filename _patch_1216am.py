# -*- coding: utf-8 -*-
"""2026-12-16 오전 동기화 — @ome5 8건 + Reddit 비노출 정정."""
import io, sys, re

def patch(path, edits):
    s = io.open(path, encoding="utf-8").read()
    for old, new, label in edits:
        n = s.count(old)
        if n != 1:
            print("!! ANCHOR %s in %s: %d hits" % (label, path, n))
            sys.exit(1)
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("ok", path, len(edits))

# ---------------- channels.html ----------------
NEW_ROWS = (
'<tr><td><a href="https://gomgomhi.substack.com/p/choseol-132-poemes-dhiver-gratuit" target="_blank" rel="noopener">Substack — CHOSEOL, 132 poèmes d\'hiver · gratis en Kindle · grátis no Kindle</a></td>'
'<td>2026-12-16 08:43 KST 게시(2026-12-16 09:15 실측 200) — 프랑스어·스페인어·브라질 포르투갈어를 한 편에 담은 사다리 글. '
'Kindle 무료 마감을 <b>파리 12/18 08:59 · 마드리드 08:59 · 브라질리아 04:59</b>로 적었고 모두 한국시간 <b>2026-12-18 16:59</b>와 같은 시점입니다. '
'동선은 Kindle(<span class="mono">B0HTKHCX8T</span>, amazon.fr/.es/.com.mx/.com.br/.com) → EPUB·PDF US$1+ Gumroad → 무료 1장(9eXv8) → 62쪽 키트 US$13·결제창 코드 <b>FIRST99</b> 첫 30명 US$0.99(<a href="https://payhip.com/b/8enUt" target="_blank" rel="noopener">payhip.com/b/8enUt</a>) → <a href="/en-choseol.html">영문 시집 페이지</a>. '
'매장 표기는 177-10 Gwangjang-ro·+82 10-8222-8289·평일 10:30–20:00/주말·공휴일 13:00–18:00으로 표준과 일치합니다(도보 거리 문구는 넣지 않음)</td></tr>\n'
'<tr><td>Pinterest 새 핀 3개(2026-12-16 브라우저 실측) — '
'<a href="https://kr.pinterest.com/pin/286823070015366527/" target="_blank" rel="noopener">CHOSEOL — 132 poèmes d\'hiver · gratuit sur Kindle (FR / ES / PT-BR)</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015366536/" target="_blank" rel="noopener">Used iPhone Field Kit — $0.99 with code FIRST99 (was $13)</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015366550/" target="_blank" rel="noopener">CHOSEOL — 132 winter poems, Korean and English</a></td>'
'<td>보드는 앞 핀 「Korean Poems in English」·키트 핀 「Used iPhone buying tips」·마지막 핀 「Korean Poetry Books」입니다. 1·3번 핀은 <a href="/en-choseol.html">영문 시집 페이지</a>, 키트 핀은 '
'<a href="https://payhip.com/b/8enUt" target="_blank" rel="noopener">payhip.com/b/8enUt</a>로 연결됩니다. 세 핀 모두 본문에 Kindle 무료 마감 <b>12/18 16:59 KST</b>를 적었고, 키트 핀은 62쪽 US$13 → 결제창 코드 <b>FIRST99</b> 첫 30명 US$0.99를 함께 안내합니다</td></tr>\n'
'<tr><td><a href="https://dev.to/gomgomhi/ten-checks-before-you-buy-a-used-iphone-and-the-40-line-static-page-that-prints-them-54ao" target="_blank" rel="noopener">Dev.to — Ten checks before you buy a used iPhone (＋40줄 정적 페이지 코드)</a></td>'
'<td>2026-12-15 게시·같은 날 편집(2026-12-16 실측 200, 계정 gomgomhi) — 카운터에서 쓰는 점검 10항목과 A4로 인쇄되는 40줄 HTML 전문을 그대로 공개했습니다. '
'62쪽 키트 US$13·결제창 코드 <b>FIRST99</b> 첫 30명 US$0.99(<a href="https://payhip.com/b/8enUt" target="_blank" rel="noopener">payhip.com/b/8enUt</a>), 무료 1장(<a href="https://newlife0214509-ome.github.io/used-iphone-check.html">used-iphone-check.html</a>)로 이어지고, '
'매장 표기는 177-10 Gwangjang-ro·+82 10-8222-8289·Mon–Fri 10:30–20:00 / weekends and holidays 13:00–18:00입니다</td></tr>\n'
'<tr><td><a href="https://fixu-field-notes.blogspot.com/2026/12/10-10-2026-12.html" target="_blank" rel="noopener">Blogger — 천안아산 중고 아이폰 점검 순서(국문, 10분·10항목·2026년 12월판)</a></td>'
'<td>2026-12-15 게시(2026-12-16 실측 200) — 1단계 1분(틈새·나사·액정 들뜸) → 2단계 3분(부품 이력·배터리 두 숫자·True Tone) → 3단계 5분(Face ID·IMEI·나의 iPhone 찾기·통화 2회·충전)에 현장 질문 3개를 더했습니다. '
'무료 1장(used-iphone-check.html)·62쪽 키트 US$13·쿠폰 <b>FIRST99</b> US$0.99, 매장은 광장로 177-10 펜타폴리스 2층 202호·010-8222-8289·평일 10:30~20:00 / 주말·공휴일 13:00~18:00</td></tr>\n'
'<tr><td>⛔ Reddit 신규 답변 2건 + 기존 후속 답글 1건 — <b>2026-12-16 09:15 실측 결과 전부 비노출</b> — '
'<a href="https://www.reddit.com/r/iPadPro/comments/1ylrxsx/about_getting_ipad_pro_m5_11inch/" target="_blank" rel="noopener">r/iPadPro — 중고 아이패드 Pro M5 구매 점검</a> · '
'<a href="https://www.reddit.com/r/AppleWhatShouldIBuy/comments/1yktacw/jumping_from_a_13_pro_max_to_15_pro_max_should_i/" target="_blank" rel="noopener">r/AppleWhatShouldIBuy — 13 Pro Max → 15 Pro Max</a> · '
'<a href="https://www.reddit.com/r/AppleWhatShouldIBuy/comments/1ylfbnv/comment/19u6k2lggee1w/" target="_blank" rel="noopener">r/AppleWhatShouldIBuy 후속 답글 19u6k2lggee1w</a></td>'
'<td>2026-12-15 밤~12-16 오전 @ome5 게시분을 2026-12-16 09:15 브라우저로 확인한 결과, 게시 계정 <b>u/MyeongeunOh가 「이 계정은 이용 정지되었습니다」</b>(old.reddit은 page not found) 상태이고 댓글은 모두 [removed]입니다 — '
'r/iPadPro 글은 &ldquo;2 comments&rdquo; 중 1개만, r/AppleWhatShouldIBuy 1yktacw 글은 &ldquo;3 comments&rdquo; 중 2개만 노출되고, 19u6k2lggee1w는 삭제·모더레이터 제거 표시이며 원글 작성자 u/hashimmmpeer의 답글(&ldquo;Thanks buddy can I contact you when Ill go to buy the phone ?&rdquo;)만 남아 있습니다. '
'<b>따라서 이 링크들은 인용·실적으로 쓰지 마세요.</b> 지금 살아 있는 Reddit 자산은 12-13 r/FreeEBOOKS 무료 나눔 글(<a href="https://redd.it/1yk8p8u" target="_blank" rel="noopener">redd.it/1yk8p8u</a>, 1점)뿐입니다</td></tr>\n'
)

patch("channels.html", [
    ("<tr><td>Reddit 실수요 답변 3건",
     "<tr><td>[2026-12-16 정정 — 게시 계정 u/MyeongeunOh 이용 정지로 아래 세 댓글 모두 [removed]·비노출] Reddit 실수요 답변 3건", "reddit-row-3"),
    ("<tr><td>Reddit — 리뷰 요청 댓글 2건",
     "<tr><td>[2026-12-16 정정 — 계정 정지로 비노출] Reddit — 리뷰 요청 댓글 2건", "reddit-row-2"),
    ("Reddit은 curl에 403이라 브라우저로 확인했습니다</td></tr>",
     "Reddit은 curl에 403이라 브라우저로 확인했습니다</td></tr>\n" + NEW_ROWS.rstrip("\n"), "insert-rows"),
])

# ---------------- en-choseol.html ----------------
patch("en-choseol.html", [
    ("<li><b>Author elsewhere</b><span>",
     '<li><b>En français · En español · Em português</b><span><a href="https://gomgomhi.substack.com/p/choseol-132-poemes-dhiver-gratuit" target="_blank" rel="noopener">132 poems, free on Kindle — the ladder in FR / ES / PT-BR</a> — offer ends 18 December, 08:59 Paris · 08:59 Madrid · 04:59 Brasília (= 16:59 KST)</span></li>\n'
     '        <li><b>Author elsewhere</b><span>', "en-choseol-lang"),
])

# ---------------- sitemap.xml ----------------
patch("sitemap.xml", [
    ("<loc>https://newlife0214509-ome.github.io/channels.html</loc><lastmod>2026-12-15</lastmod>",
     "<loc>https://newlife0214509-ome.github.io/channels.html</loc><lastmod>2026-12-16</lastmod>", "sitemap-channels"),
    ("<loc>https://newlife0214509-ome.github.io/en-choseol.html</loc><lastmod>2026-12-15</lastmod>",
     "<loc>https://newlife0214509-ome.github.io/en-choseol.html</loc><lastmod>2026-12-16</lastmod>", "sitemap-enchoseol"),
])
