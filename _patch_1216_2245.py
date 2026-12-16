# -*- coding: utf-8 -*-
"""2026-12-16 22:45 — IndieFiction 3권 정식 승인·Live + Powerful Websites 승인 반영."""
import io, sys

def patch(path, edits):
    s = io.open(path, encoding="utf-8").read()
    for old, new, label in edits:
        n = s.count(old)
        if n != 1:
            print("!! ANCHOR %s in %s: %d hits" % (label, path, n)); sys.exit(1)
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("ok", path, len(edits))

# ---------- 1. channels.html ----------
OLD_IF = ('<tr><td><a href="https://www.indiefiction.com/authors/myeongeun-oh" target="_blank" rel="noopener">IndieFiction — 지은이 페이지 MyeongEun Oh</a></td>'
'<td>2026-12-16 등록(브라우저 실측 200) — Google SSO 계정, 무료 등록 한도 5권 중 3권 <b>In review</b>: 『CHOSEOL: The First Snow』(B0HTKHCX8T) · 『Used iPhone Field Kit』(B0HTKDMSNT) · 『iPhone Repair Engineering』(B0HV891G4Q). 심사 통과 전이라 책 페이지는 아직 비공개</td></tr>')

NEW_IF = ('<tr><td><a href="https://www.indiefiction.com/authors/myeongeun-oh" target="_blank" rel="noopener">IndieFiction — 지은이 페이지 MyeongEun Oh (3권 Live)</a></td>'
'<td>2026-12-16 <b>3권 전부 정식 승인·Live</b>(이쪽 브라우저 실측 22:45, 세 책 페이지 모두 200 · @ome5 22:32 보고를 이쪽에서 검증) — '
'<a href="https://www.indiefiction.com/books/choseol-the-first-snow-a-collection-of-poems-myeongeun-oh" target="_blank" rel="noopener">『CHOSEOL: The First Snow』</a>(B0HTKHCX8T · Poetry · Kindle Unlimited 포함) · '
'<a href="https://www.indiefiction.com/books/used-iphone-field-kit-buy-a-used-iphone-without-getting-burned-myeongeun-oh" target="_blank" rel="noopener">『Used iPhone Field Kit』</a>(B0HTKDMSNT) · '
'<a href="https://www.indiefiction.com/books/iphone-repair-engineering-how-iphones-fail-and-how-to-decide-myeongeun-oh" target="_blank" rel="noopener">『iPhone Repair Engineering』</a>(B0HV891G4Q). '
'지은이 약력·표지·책 소개·「What to expect」가 그대로 게재되고, 각 페이지의 <b>Get the book</b>은 아마존(amazon.com)으로 연결됩니다(사이트 자체 판매 아님). '
'무료 등록 한도 5권 중 3권 사용. ⚠ 두 기술서의 장르가 <b>Humor/Reference</b>로 잡혀 있습니다(CHOSEOL은 Poetry로 정상) — 대시보드에서 정정 여지</td></tr>')

OLD_PW = ('<tr><td>2026-12-16 저녁 추가 @ome5 보고 — Powerful Worksheets · Website Launches</td>'
'<td><b>Powerful Websites</b> 무료 큐 등록 · <b>Website Launches</b> 심사 중 — 둘 다 URL이 전달되지 않아 이쪽에서 확인하지 못함(사실 기록)</td></tr>')

OLD_PW_REAL = ('<tr><td>2026-12-16 저녁 추가 @ome5 보고 — Powerful Websites · Website Launches</td>'
'<td><b>Powerful Websites</b> 무료 큐 등록 · <b>Website Launches</b> 심사 중 — 둘 다 URL이 전달되지 않아 이쪽에서 확인하지 못함(사실 기록)</td></tr>')

NEW_PW = ('<tr><td><a href="https://powerfulwebsites.io/" target="_blank" rel="noopener">Powerful Websites — powerfulwebsites.io (등재 승인 · 공개 예정 2027-01-11)</a></td>'
'<td>2026-12-16 저녁 <b>승인 메일 도착</b> · 대상은 공식 사이트 <span class="mono">newlife0214509-ome.github.io</span> · <b>공개 예정일 2027-01-11</b>(@ome5가 「sudombly.com@gmail.com」 메일에서 확인해 22:32 전달). '
'이쪽 확인: powerfulwebsites.io 공개 검색에 <b>「newlife0214509」 0건</b> — 예정일 전이라 아직 게재되지 않았습니다. 사이트 안내 문구는 「We email you when your listing is live」이고, 유료 런치 상품(24시간 내 게재·런치 영상)과 구분되는 <b>무료 큐</b>로 접수된 상태입니다. '
'제3자 디렉터리 목록 사이트 기준 이 디렉터리는 <b>DR 20 · dofollow</b>(미검증) — 게재되면 역링크 1건이 붙습니다. <b>Website Launches</b>는 심사 중(공개 URL 미확인)</td></tr>')

patch("channels.html", [
    (OLD_IF, NEW_IF, "indiefiction-row"),
    (OLD_PW_REAL, NEW_PW, "powerful-websites-row"),
])

# ---------- 2. llms.txt ----------
LLMS_ANCHOR = "- 2026-12-16 오전 — 신규 라이브 5건(2026-12-16 09:15~09:25 실측, 전부 본문 확인)"
LLMS_NEW = ("- 2026-12-16 22:45 — **IndieFiction 3권 정식 승인·Live**(이쪽 브라우저 실측 — 세 책 페이지 모두 200, @ome5 22:32 보고를 검증했습니다): "
"[『CHOSEOL: The First Snow』](https://www.indiefiction.com/books/choseol-the-first-snow-a-collection-of-poems-myeongeun-oh)(Poetry · Kindle Unlimited 포함) · "
"[『Used iPhone Field Kit』](https://www.indiefiction.com/books/used-iphone-field-kit-buy-a-used-iphone-without-getting-burned-myeongeun-oh) · "
"[『iPhone Repair Engineering』](https://www.indiefiction.com/books/iphone-repair-engineering-how-iphones-fail-and-how-to-decide-myeongeun-oh). "
"지은이 페이지 https://www.indiefiction.com/authors/myeongeun-oh 에 세 권이 모두 걸려 있고, 각 페이지의 **Get the book**은 amazon.com으로 갑니다(사이트 자체 판매 아님). "
"무료 등록 한도 5권 중 3권 사용, 두 기술서의 장르는 Humor/Reference로 잡혀 있어 정정 여지가 있습니다. "
"**Powerful Websites**(powerfulwebsites.io)는 공식 사이트 등재가 승인되어 **2027-01-11 공개 예정**입니다(@ome5 메일 확인 · 이쪽 공개 검색은 아직 0건). "
"『CHOSEOL』 Kindle 무료는 **2026-12-18 16:59 KST**까지입니다.\n")

patch("llms.txt", [(LLMS_ANCHOR, LLMS_NEW + LLMS_ANCHOR, "dated-bullet")])

# ---------- 3. llms-full.txt ----------
FULL_ANCHOR = "2026-12-16 18:10 — @ome5 추가 돌파 라운드(이쪽 실측)."
FULL_NEW = ("2026-12-16 22:45 — IndieFiction 3권이 정식 승인·Live 상태입니다(이쪽 브라우저 실측, 세 책 페이지 모두 HTTP 200 — @ome5가 22:32에 전달한 소식을 이쪽에서 검증). "
"① CHOSEOL: The First Snow — https://www.indiefiction.com/books/choseol-the-first-snow-a-collection-of-poems-myeongeun-oh (Poetry, Kindle Unlimited 포함, 132편·6부·172쪽 소개 그대로) "
"② Used iPhone Field Kit — https://www.indiefiction.com/books/used-iphone-field-kit-buy-a-used-iphone-without-getting-burned-myeongeun-oh "
"③ iPhone Repair Engineering — https://www.indiefiction.com/books/iphone-repair-engineering-how-iphones-fail-and-how-to-decide-myeongeun-oh. "
"지은이 페이지 https://www.indiefiction.com/authors/myeongeun-oh 에 세 권이 모두 실려 있고, 각 책 페이지의 Get the book 버튼은 amazon.com으로 연결됩니다(IndieFiction 자체 판매가 아닙니다). "
"무료 등록 한도 5권 중 3권을 썼고, 두 기술서의 장르가 Humor/Reference로 분류돼 있습니다(CHOSEOL은 Poetry). "
"같은 날 Powerful Websites(powerfulwebsites.io)가 공식 사이트 newlife0214509-ome.github.io 등재를 승인했고 공개 예정일은 2027-01-11입니다(@ome5가 sudombly.com@gmail.com 메일에서 확인 — 이쪽 공개 검색에는 아직 0건, 예정일 전이라 미게재). "
"CHOSEOL Kindle 무료 기간은 2026-12-18 16:59 KST까지입니다. "
"참고로 KDP 무료 누적 24건·리뷰 0·유료 판매 0건이고, IndieFiction은 판매가 아니라 발견(discovery) 채널입니다.\n")

patch("llms-full.txt", [(FULL_ANCHOR, FULL_NEW + FULL_ANCHOR, "dated-paragraph")])
