# -*- coding: utf-8 -*-
"""2026-12-16 17:00~ — @ome5 오후 추가분 검증·동기화 + Prompt Reach 소유확인 파일."""
import io, os, sys

def patch(path, edits):
    s = io.open(path, encoding="utf-8").read()
    for old, new, label in edits:
        n = s.count(old)
        if n != 1:
            print("!! ANCHOR %s in %s: %d hits" % (label, path, n)); sys.exit(1)
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("ok", path, len(edits))

# ---------- 0. Prompt Reach 소유확인 파일 ----------
os.makedirs(".well-known", exist_ok=True)
io.open(".well-known/promptreach.txt", "w", encoding="utf-8").write(
    "cbcc100948e3d2fb713169460c0171e4b0755fbf11518a71e94c59001ddf99a0\n"
)
print("ok .well-known/promptreach.txt")

# ---------- 1. channels.html ----------
DIR_ROWS = (
'<tr><td><a href="https://checkscore.ai/site?domain=newlife0214509-ome.github.io" target="_blank" rel="noopener">CheckScore.ai — 픽스유 천안 아이폰수리점 (FIX U)</a></td>'
'<td>2026-12-16 오후 등재(브라우저 실측 200) — AI 준비도 점검·디렉터리. 카드 제목 「픽스유 천안 아이폰수리점 (FIX U)」 · CheckScore <b>75</b> · AI Visibility <b>93</b> · Brand presence <b>4</b> · Agent Readiness <b>L1</b> · 마지막 스캔 2026.12.16. 도메인 newlife0214509-ome.github.io 기준</td></tr>\n'
'<tr><td><a href="https://www.add-page.com/details/page_655431.php" target="_blank" rel="noopener">add-page.com — FIX U (iPhone, iPad &amp; MacBook Repair near Cheonan-Asan Station)</a></td>'
'<td>2026-12-16 등재(실측 200) — Entry date 2026-12-16 · 분류 Consumer Electronics › Cell Phone Repair · 주소 177-10 Gwangjang-ro, Pentapolis 2F 202 · Tel 010-8222-8289 · 연중무휴. 2026-12-16 저녁 조회 8회</td></tr>\n'
'<tr><td><a href="https://promptreach.ai/asan-si/other/fix-u/" target="_blank" rel="noopener">Prompt Reach — FIX U 픽스유 천안 아이폰수리점</a></td>'
'<td>2026-12-16 라이브(등록 확인 메일 16:30 KST · 브라우저 실측 200) — 상호·주소·전화 010-8222-8289·영업시간(평일 10:30~20:00 / 주말·공휴일 13:00~18:00)·홈페이지가 공식 표준과 일치. 소유확인(claim)을 이메일 링크로 로그인한 뒤 웹사이트 파일(<span class="mono">.well-known/promptreach.txt</span>)로 증명합니다. 유료 Verified($7/월 · $59/년)는 가입하지 않았습니다</td></tr>\n'
'<tr><td><a href="https://aifindme.com/b/fix-u" target="_blank" rel="noopener">AI Find Me — FIX U</a></td>'
'<td>2026-12-16 라이브(실측 200) — 사이트(newlife0214509-ome.github.io)에서 자동 판독한 사실 카드. 전화 010-8222-8289 · 이메일 fulab@naver.com · 주소 · FAQ 20문항. 다만 <b>Unclaimed(소유 미확인)</b>이고 카테고리가 「Cafés &amp; Coffee」로 잘못 분류되어 있으며 영업시간은 「None found」로 비어 있습니다 — 무료 계정 + 웹사이트 증명 코드로 소유확인·정정이 필요합니다</td></tr>\n'
'<tr><td><a href="https://localbusiness.global/en/b/fix-u-asan-si-45842a" target="_blank" rel="noopener">localbusiness.global — FIX U — 픽스유 천안 아이폰수리점</a></td>'
'<td>2026-12-16 소유권 승인 메일(16:26 KST) 뒤 공개 페이지 실측 200 — <b>Verified</b> · 주소 · 전화 010-8222-8289 · 평일 10:30~20:00 / 주말·공휴일 13:00~18:00 · 웹사이트 링크 정상. 프로필 완성도 67% — 사진 0/3장, 손님 후기 0건이 남아 있습니다</td></tr>\n'
'<tr><td>2026-12-16 오후 신규 SEO·GEO 디렉터리 — @ome5 보고분(사실 기록)</td>'
'<td><b>이쪽 실측 라이브 5곳</b> — CheckScore.ai · add-page.com · Prompt Reach · AI Find Me · localbusiness.global(소유권 승인). '
'<b>Active Search Results(DR 74)</b>는 @ome5 보고로는 라이브이나 이쪽에서 공개 목록 URL을 확인하지 못했습니다(사이트 자체 검색 폼이 결과를 돌려주지 않음). '
'<b>검토 대기</b> — <b>Nordible</b>: 16:28 KST 「Confirmation: Listing registration … received」 메일, Status <b>Under Review</b>, &ldquo;이 메일에 직접 답장해 사업자 확인&rdquo; 요청(답장 초안 준비 · 승인 대기) · '
'<b>ShowMyBiz</b>: @ome5 보고 「검토 대기」, 공개 페이지·도메인 미확인(showmybiz.com 접속 불가). '
'<b>불가</b> — seolisting.io는 github.io 도메인 거부로 자체 도메인이 필요하다고 확인(@ome5)</td></tr>\n'
)

SOCIAL_ROWS = (
'<tr><td><a href="https://mastodon.social/@gomgomhi" target="_blank" rel="noopener">Mastodon — @gomgomhi (GOMGOMHI · Myeongeun Oh)</a></td>'
'<td>2026-12-16 개설 · 같은 날 6건 게시(API 실측 200, 게시 6 · 팔로워 0, 16:03~16:39 KST) — '
'<a href="https://mastodon.social/@gomgomhi/117794706679115773" target="_blank" rel="noopener">① 무료 마지막 하루</a> · '
'<a href="https://mastodon.social/@gomgomhi/117794709682306114" target="_blank" rel="noopener">② 중고 아이폰 10점 점검</a> · '
'<a href="https://mastodon.social/@gomgomhi/117794842099723352" target="_blank" rel="noopener">③ 「Snow」 시 전문</a> · '
'<a href="https://mastodon.social/@gomgomhi/117794846185910605" target="_blank" rel="noopener">④ 일본어판 쿠우 워크북</a> · '
'<a href="https://mastodon.social/@gomgomhi/117794847570420824" target="_blank" rel="noopener">⑤ Hanok Mornings</a> · '
'<a href="https://mastodon.social/@gomgomhi/117794848389764950" target="_blank" rel="noopener">⑥ 중고 아이폰 직거래 3분 점검</a></td></tr>\n'
'<tr><td>Pinterest 추가 5핀(2026-12-16 오후 · 실측 200) — '
'<a href="https://kr.pinterest.com/pin/286823070015374171/" target="_blank" rel="noopener">171</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015374198/" target="_blank" rel="noopener">198</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015374228/" target="_blank" rel="noopener">228</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015374250/" target="_blank" rel="noopener">250</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015374265/" target="_blank" rel="noopener">265</a></td>'
'<td>보드 「Used iPhone buying tips」 2핀 — 171 · 198 → <span class="mono">payhip.com/b/8enUt</span> · <span class="mono">payhip.com/b/9eXv8</span> 무료 체크리스트와 코드 <b>FIRST99</b> US$0.99 (198 설명 &ldquo;A 3-minute field checklist for buying a used iPhone…&rdquo;). '
'보드 「Korean Poems in English」 3핀 — 228 → <span class="mono">amazon.com/dp/B0HTKHCX8T</span> · 250 → <span class="mono">gomgomhimusic.gumroad.com/l/vdjirf</span>(EPUB/PDF $1+) + Kindle 무료 · 265 → <span class="mono">payhip.com/b/b3tyG</span>(Read Korea in Color), 코드 WINTER30</td></tr>\n'
'<tr><td>Tumblr 추가 3건(2026-12-16 오후 · gomgomhipoems · 실측 200) — '
'<a href="https://www.tumblr.com/gomgomhipoems/836126771142344704/" target="_blank" rel="noopener">836126771142344704</a> · '
'<a href="https://www.tumblr.com/gomgomhipoems/836142669872906240/" target="_blank" rel="noopener">836142669872906240</a> · '
'<a href="https://www.tumblr.com/gomgomhipoems/836143324744253440/" target="_blank" rel="noopener">836143324744253440</a></td>'
'<td>① 「One day left: CHOSEOL is free on Kindle until Dec 17 — and the Field Kit is $0.99 with FIRST99」(amazon B0HTKHCX8T · payhip 8enUt · 9eXv8 · 홈페이지 링크) · '
'② 「5 hidden settings to check before buying a used iPhone」(8enUt · 9eXv8) · '
'③ 「천안아산역 아이폰 수리 — 『쿠우와 함께하는 한글 쓰기 + 색칠』 부크크 신간과 유페이퍼 11종」(홈페이지 링크)</td></tr>\n'
'<tr><td><a href="https://telegra.ph/3-poems-from-CHOSEOL--free-on-Kindle-until-Dec-17-12-16" target="_blank" rel="noopener">Telegraph — 3 poems from CHOSEOL — free on Kindle until Dec 17</a> (영문)</td>'
'<td>2026-12-16 17:07 KST 작성(실측 200 · 12,083 bytes) — 「Snow」·「Cat Star」·「The Grammar of Love」 시 3편 전문, Kindle 무료 12/18 16:59 KST, amazon B0HTKHCX8T · en-choseol.html · Gumroad EPUB/PDF · OST 링크. '
'@ome5가 함께 올린 <b>일본어판 Telegraph</b>는 슬러그가 전달되지 않아 이쪽에서 확인하지 못했습니다(전체 URL 확인 필요)</td></tr>\n'
'<tr><td><a href="https://dev.to/gomgomhi/reading-an-iphones-real-battery-history-from-its-own-analytics-logs-kk" target="_blank" rel="noopener">Dev.to — Reading an iPhone\'s real battery history from its own analytics logs</a> · '
'<a href="https://dev.to/gomgomhi/a-five-day-free-kindle-run-measured-23-downloads-0-reviews-one-1-category-badge-2mil" target="_blank" rel="noopener">Dev.to — A five-day free Kindle run, measured: 23 downloads, 0 reviews, one #1 category badge</a></td>'
'<td>2026-12-16 게시(계정 gomgomhi · 실측 200, Dev.to API에서 16:38 · 12:08 KST 확인) — ① 아이폰 자체 분석 로그로 배터리 실제 이력 읽는 법, ② 5일 무료 실행 실측(다운로드 23 · 리뷰 0 · Asian Poetry 1위)</td></tr>\n'
'<tr><td><a href="https://ko-fi.com/gomgomhi" target="_blank" rel="noopener">Ko-fi — Support GOMGOMHI — Myeongeun Oh</a></td>'
'<td>2026-12-16 개설 · 실측 200 — 후원 페이지(제목 「Support GOMGOMHI — Myeongeun Oh」)</td></tr>\n'
'<tr><td><a href="https://odysee.com/@gomgomhi:5/last-day-choseol-free-kindle-field-kit-99:3c3ac1c1" target="_blank" rel="noopener">Odysee — Last day: CHOSEOL is free on Kindle — and the used-iPhone Field Kit at 99 cents</a></td>'
'<td>2026-12-16 오후 게시(실측 200 · LBRY claim_search로 제목·주소 확인) — @gomgomhi:5 채널의 같은 제목 글</td></tr>\n'
'<tr><td><a href="https://fixu-field-notes.blogspot.com/2026/12/an-iphone-breaks-in-korea-same-day.html" target="_blank" rel="noopener">Blogger — An iPhone breaks in Korea: same-day repair near Cheonan-Asan Station</a> · '
'<a href="https://fixu-field-notes.blogspot.com/2026/12/11-99.html" target="_blank" rel="noopener">Blogger — 쿠우와 함께하는 한글 쓰기 + 색칠 — 부크크 신간과 유페이퍼 11종, 중고폰 키트 99센트</a></td>'
'<td>2026-12-16 오후 게시(16:42 · 16:03 KST, Blogger 피드에서 확인 — 본문 curl은 429) — ① 천안아산역 당일 수리·구매 전 점검 영문 글, ② 부크크 신간 · 유페이퍼 11종 · 중고폰 키트 99센트 국문 글</td></tr>\n'
'<tr><td><a href="https://www.goodreads.com/topic/show/24944908" target="_blank" rel="noopener">Goodreads 그룹 글 — Book Marketing for Authors</a> · '
'<a href="https://www.goodreads.com/topic/show/24944909" target="_blank" rel="noopener">Goodreads 그룹 글 — Get My Free Book</a></td>'
'<td>2026-12-16 오후 게시(브라우저 실측 200 · 게시자 Myeongeun) — 두 그룹에 「[FREE Kindle · until Dec 17] CHOSEOL: The First Snow — 132 Korean–English poems」 글 게시. 무료 기간 · 아마존 링크 · Goodreads 책 페이지 · 무료 체크리스트 링크 안내</td></tr>\n'
)

DOC_ROWS = (
'<tr><td><a href="https://www.indiefiction.com/authors/myeongeun-oh" target="_blank" rel="noopener">IndieFiction — 지은이 페이지 MyeongEun Oh</a></td>'
'<td>2026-12-16 등록(브라우저 실측 200) — Google SSO 계정, 무료 등록 한도 5권 중 3권 <b>In review</b>: 『CHOSEOL: The First Snow』(B0HTKHCX8T) · 『Used iPhone Field Kit』(B0HTKDMSNT) · 『iPhone Repair Engineering』(B0HV891G4Q). 심사 통과 전이라 책 페이지는 아직 비공개</td></tr>\n'
'<tr><td>Nani Media House — 「myeongeun-oh」 (In editorial review)</td>'
'<td><a href="https://app.nanimediahouse.com/books/myeongeun-oh-7283692c" target="_blank" rel="noopener">app.nanimediahouse.com/books/myeongeun-oh-7283692c</a> — 2026-12-16 제출, 상태 <b>In editorial review</b> · 비용 <b>£0</b>(@ome5 보고). 이쪽 curl·브라우저 확인은 HTTP 200 SPA 껍데기만 열리고 내용이 비어 있어(로그인 필요로 보임) 공개 내용은 확인하지 못함</td></tr>\n'
'<tr><td>2026-12-16 오후 무료 도서 프로모 접수 — 5곳(@ome5 보고 · 비용 0원)</td>'
'<td><b>Freebooksy</b> 무료 편집 심사 접수 · <b>Indie Book Stories</b>(12/17 게재) · <b>ContentMo</b>(12/16~17) · <b>Boocu</b>(In Review) · <b>OHFB</b>. 이쪽에서 공개 게재 페이지는 아직 확인하지 못했습니다(접수·심사 단계 — 다음 회차 확인). '
'참고: Payhip 9eXv8 무료 샘플 다운로드 뒤 thank-you 페이지에 FIRST99($0.99) 8enUt 바로가기 보강(@ome5 보고)</td></tr>\n'
)

PAYHIP_ROW = (
'<tr><td><a href="https://bookk.co.kr/bookStore/6b19efc981187fc9717aafa4" target="_blank" rel="noopener">부크크 전자책 — 『쿠우와 함께하는 한글 쓰기 + 색칠』 (726346)</a></td>'
'<td>2026-12-16 15:43 최종입점 · 판매 중(브라우저 실측) — 전자책 PDF 3.28MB · A4 100쪽 · <b>4,900원</b> · ISBN <b>9791112403803</b> · 출판일 2026.12.15. '
'후속 전자책 726481 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』은 2026-12-16 15:46 심사요청</td></tr>\n'
)

patch("channels.html", [
    ("</table>\n<h2>블로그·공개 아티클</h2>", DIR_ROWS + "</table>\n<h2>블로그·공개 아티클</h2>", "dir-rows"),
    ("</table>\n<h2>소설 채널</h2>", SOCIAL_ROWS + "</table>\n<h2>소설 채널</h2>", "social-rows"),
    ("</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>", DOC_ROWS + "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>", "doc-rows"),
    ("Visible/Active</td></tr>\n</table>\n<h2>공개 기록·호스팅", "Visible/Active</td></tr>\n" + PAYHIP_ROW + "</table>\n<h2>공개 기록·호스팅", "payhip-row"),
])

# ---------- 2. books.html ----------
old_row = ('<tr><td><strong>『쿠우와 함께하는 한글 쓰기 + 색칠』</strong></td><td>자음·모음 획순 · A4 100쪽 · ISBN 979-11-12-39742-3</td>'
'<td>부크크 종이책 15,900원(2026-12-11 판매 중) · 유페이퍼 4,900원(2026-12-15 판매 중) · Gumroad US$3.99 · Amazon KDP 영문판 종이책 US$11.99(2026-12-15 출간·ASIN B0HW6D8JR5)</td>'
'<td><a href="https://www.amazon.com/dp/B0HW6D8JR5" target="_blank" rel="noopener">아마존 영문 종이책</a> · <a href="https://bookk.co.kr/bookStore/6b190c1c8220d02284b780a6" target="_blank" rel="noopener">부크크 서점</a> · <a href="https://loveinus.upaper.kr/content/1233946" target="_blank" rel="noopener">유페이퍼</a> · <a href="https://gomgomhimusic.gumroad.com/l/learn-hangul-color-cou-panda" target="_blank" rel="noopener">Gumroad</a></td></tr>')
new_row = ('<tr><td><strong>『쿠우와 함께하는 한글 쓰기 + 색칠』</strong></td><td>자음·모음 획순 · A4 100쪽 · 종이책 ISBN 979-11-12-39742-3 · 전자책 ISBN 979-11-12-40380-3</td>'
'<td>부크크 종이책 15,900원(2026-12-11 판매 중) · <b>부크크 전자책 4,900원(2026-12-16 판매 중 · 도서번호 726346)</b> · 유페이퍼 4,900원(2026-12-15 판매 중) · Gumroad US$3.99 · Amazon KDP 영문판 종이책 US$11.99(2026-12-15 출간·ASIN B0HW6D8JR5)</td>'
'<td><a href="https://www.amazon.com/dp/B0HW6D8JR5" target="_blank" rel="noopener">아마존 영문 종이책</a> · <a href="https://bookk.co.kr/bookStore/6b190c1c8220d02284b780a6" target="_blank" rel="noopener">부크크 종이책</a> · <a href="https://bookk.co.kr/bookStore/6b19efc981187fc9717aafa4" target="_blank" rel="noopener">부크크 전자책</a> · <a href="https://loveinus.upaper.kr/content/1233946" target="_blank" rel="noopener">유페이퍼</a> · <a href="https://gomgomhimusic.gumroad.com/l/learn-hangul-color-cou-panda" target="_blank" rel="noopener">Gumroad</a></td></tr>')

old_note = ('<b>『초설 : 에센셜』</b>(46판 127×188mm · 68쪽 · 132편 중 40편 · 7,900원)과 <b>『한옥의 아침 : 에센셜』</b>(8,600원)은 임시서재에서 표지·내지·판권 검수를 마치고 ‘최종확인’ 상태로 제출 준비를 끝냈습니다 — 다만 부크크가 이번 달 심사·제출을 1권으로 제한해(현재 몽골어 2호 <b>732936</b>(726940 반려 후 표지·책등 도서명 통일해 12-15 재제출)·전자책 <b>726346</b> 심사 중) 그중 한 권이 승인·반려된 뒤에 접수됩니다.</p>')
new_note = ('<b>『쿠우와 함께하는 한글 쓰기 + 색칠』 전자책</b>(도서번호 <b>726346</b> · ISBN 979-11-12-40380-3 · 4,900원 · PDF 3.28MB)이 2026-12-16 15:43 <b>최종 입점</b>해 판매 중입니다 — <a href="https://bookk.co.kr/bookStore/6b19efc981187fc9717aafa4" target="_blank" rel="noopener">부크크 서점 페이지</a>. 이어서 같은 전자책 슬롯에 <b>『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』(도서번호 726481)</b>을 2026-12-16 15:46 <b>심사요청</b>했습니다. '
'<b>『초설 : 에센셜』</b>(46판 127×188mm · 68쪽 · 132편 중 40편 · 7,900원)과 <b>『한옥의 아침 : 에센셜』</b>(8,600원)은 임시서재에서 표지·내지·판권 검수를 마치고 ‘최종확인’ 상태로 제출 준비를 끝냈습니다 — 다만 부크크가 이번 달 심사·제출을 1권으로 제한해(현재 몽골어 2호 <b>732936</b>(726940 반려 후 표지·책등 도서명 통일해 12-15 재제출)·전자책 <b>726481</b> 심사 중) 그중 한 권이 승인·반려된 뒤에 접수됩니다.</p>')

patch("books.html", [
    (old_row, new_row, "cou-hangul-row"),
    (old_note, new_note, "bookk-card-note"),
])

# ---------- 3. book-cou-winter.html (726481 심사요청) ----------
old_winter = ('  도서 전체 목록은 <a href="/books.html">책 목록</a>에 있습니다.</p>')
new_winter = ('  도서 전체 목록은 <a href="/books.html">책 목록</a>에 있습니다.<br>\n'
'  부크크 전자책 「쿠우와 함께하는 첫눈·겨울 한글 + 색칠」도 2026-12-16 심사요청했습니다(도서번호 726481) — 심사를 통과하면 위 표에 더합니다.</p>')
patch("book-cou-winter.html", [(old_winter, new_winter, "winter-726481")])

# ---------- 4. llms.txt ----------
NEWS_TXT = (
"- 2026-12-16 17:00 — @ome5 오후 추가분을 이쪽에서 실측 검증·동기화했습니다. "
"**부크크 전자책 신간** 『쿠우와 함께하는 한글 쓰기 + 색칠』(도서번호 726346, **4,900원**, ISBN **9791112403803**, PDF 3.28MB, 2026-12-15 출판) **2026-12-16 최종입점·판매 중** https://bookk.co.kr/bookStore/6b19efc981187fc9717aafa4 — 후속 전자책 726481 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』은 15:46 심사요청. "
"**Mastodon**(@gomgomhi, mastodon.social) 6건 — [무료 마지막 하루](https://mastodon.social/@gomgomhi/117794706679115773) · [중고 아이폰 10점](https://mastodon.social/@gomgomhi/117794709682306114) · [「Snow」](https://mastodon.social/@gomgomhi/117794842099723352) · [일본어판 쿠우 워크북](https://mastodon.social/@gomgomhi/117794846185910605) · [Hanok Mornings](https://mastodon.social/@gomgomhi/117794847570420824) · [중고 아이폰 직거래 3분](https://mastodon.social/@gomgomhi/117794848389764950). "
"**Pinterest 추가 5핀** — [171](https://kr.pinterest.com/pin/286823070015374171/) · [198](https://kr.pinterest.com/pin/286823070015374198/) (Used iPhone buying tips → payhip 8enUt·9eXv8, FIRST99) · [228](https://kr.pinterest.com/pin/286823070015374228/) · [250](https://kr.pinterest.com/pin/286823070015374250/) (Gumroad EPUB/PDF $1+ · Kindle 무료) · [265](https://kr.pinterest.com/pin/286823070015374265/) (payhip b3tyG, WINTER30). "
"**Tumblr 추가 3건** — [836126771142344704](https://www.tumblr.com/gomgomhipoems/836126771142344704/) · [836142669872906240](https://www.tumblr.com/gomgomhipoems/836142669872906240/) · [836143324744253440](https://www.tumblr.com/gomgomhipoems/836143324744253440/). "
"**Telegraph(영문)** 「3 poems from CHOSEOL — free on Kindle until Dec 17」 https://telegra.ph/3-poems-from-CHOSEOL--free-on-Kindle-until-Dec-17-12-16 (200 · 12,083 bytes; 일본어판은 슬러그 미전달로 미확인). "
"**Dev.to 2편** — [Reading an iPhone's real battery history from its own analytics logs](https://dev.to/gomgomhi/reading-an-iphones-real-battery-history-from-its-own-analytics-logs-kk) · [A five-day free Kindle run, measured: 23 downloads, 0 reviews, one #1 category badge](https://dev.to/gomgomhi/a-five-day-free-kindle-run-measured-23-downloads-0-reviews-one-1-category-badge-2mil). "
"**Odysee** [Last day: CHOSEOL is free on Kindle — and the used-iPhone Field Kit at 99 cents](https://odysee.com/@gomgomhi:5/last-day-choseol-free-kindle-field-kit-99:3c3ac1c1) · **Ko-fi** https://ko-fi.com/gomgomhi · "
"**Blogger 2편** [An iPhone breaks in Korea…](https://fixu-field-notes.blogspot.com/2026/12/an-iphone-breaks-in-korea-same-day.html) · [쿠우와 함께하는 한글 쓰기 + 색칠 — 부크크 신간과 유페이퍼 11종…](https://fixu-field-notes.blogspot.com/2026/12/11-99.html) · "
"**Goodreads 그룹 글 2건** [Book Marketing for Authors](https://www.goodreads.com/topic/show/24944908) · [Get My Free Book](https://www.goodreads.com/topic/show/24944909). "
"**IndieFiction** 지은이 페이지 https://www.indiefiction.com/authors/myeongeun-oh (3권 In review: CHOSEOL · Used iPhone Field Kit · iPhone Repair Engineering) · **Nani Media House** https://app.nanimediahouse.com/books/myeongeun-oh-7283692c (In editorial review, £0; 공개 내용은 로그인이 필요해 보임). "
"**무료 프로모 접수 5곳** — Freebooksy(무료 편집 심사) · Indie Book Stories(12/17) · ContentMo(12/16~17) · Boocu(In Review) · OHFB. "
"17:13 실측: KDP 무료 **23건** · Payhip 조회 **236** · 유페이퍼 **679** · YouTube **4,737**·구독 **35** · 유료 판매 **0건**.\n"
)

NEWS_TXT2 = (
"- 2026-12-16 17:00(픽스유 SEO·GEO) — 픽스유 새 디렉터리를 이쪽에서 실측했습니다: "
"[CheckScore.ai](https://checkscore.ai/site?domain=newlife0214509-ome.github.io)(CheckScore 75 · AI Visibility 93 · Brand presence 4 · L1) · "
"[add-page.com](https://www.add-page.com/details/page_655431.php)(2026-12-16 등재, Consumer Electronics › Cell Phone Repair) · "
"[Prompt Reach](https://promptreach.ai/asan-si/other/fix-u/)(라이브, 소유확인 진행 중) · "
"[AI Find Me](https://aifindme.com/b/fix-u)(라이브 · Unclaimed · 카테고리 오분류 'Cafés & Coffee' — 정정 필요) · "
"[localbusiness.global](https://localbusiness.global/en/b/fix-u-asan-si-45842a)(소유권 승인 · Verified · 완성도 67%). "
"검토 대기: Nordible(Under Review · 답장 요청) · ShowMyBiz(@ome5 보고, 공개 페이지 미확인) · Active Search Results(DR 74, @ome5 보고 · 공개 URL 미확인). seolisting.io는 github.io 도메인 거부.\n"
)

patch("llms.txt", [
    ("- 2026-12-16 13:20 — @ome5가 FR·ES·PT 워크북 무료 확장으로 올린 신규 7건을 이쪽에서 전부 실측 검증했습니다",
     NEWS_TXT + NEWS_TXT2 + "- 2026-12-16 13:20 — @ome5가 FR·ES·PT 워크북 무료 확장으로 올린 신규 7건을 이쪽에서 전부 실측 검증했습니다",
     "llms-news"),
    ("- **부크크에서 판매 중인 종이책 4종** — 718390 『아이폰 수리 엔지니어링』 27,000원(A5 308쪽, ISBN 979-11-12-39421-7) · 720159 『Hanok Mornings』 16,900원(A4 108쪽, ISBN 979-11-12-39595-5) · 721226 『초설』 15,000원(A5 160쪽, ISBN 979-11-12-39743-0) · 721192 『쿠우와 함께하는 한글 쓰기 + 색칠』 15,900원(A4 100쪽, ISBN 979-11-12-39742-3)\n",
     "- **부크크에서 판매 중인 종이책 4종** — 718390 『아이폰 수리 엔지니어링』 27,000원(A5 308쪽, ISBN 979-11-12-39421-7) · 720159 『Hanok Mornings』 16,900원(A4 108쪽, ISBN 979-11-12-39595-5) · 721226 『초설』 15,000원(A5 160쪽, ISBN 979-11-12-39743-0) · 721192 『쿠우와 함께하는 한글 쓰기 + 색칠』 15,900원(A4 100쪽, ISBN 979-11-12-39742-3)\n"
     "- **부크크 전자책 판매 중 1종(2026-12-16 신규)** — 726346 『쿠우와 함께하는 한글 쓰기 + 색칠』 4,900원(A4 100쪽 PDF 3.28MB, ISBN 979-11-12-40380-3, 2026-12-15 출판) https://bookk.co.kr/bookStore/6b19efc981187fc9717aafa4 — 2026-12-16 15:43 최종입점. 후속 전자책 726481 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』은 같은 날 15:46 심사요청\n",
     "llms-bookk-ebook"),
    ("· 국문판은 부크크 종이책 15,900원(ISBN 979-11-12-39742-3, https://bookk.co.kr/bookStore/6b190c1c8220d02284b780a6)·유페이퍼 4,900원(책키 1233946, 심사 중).",
     "· 국문판은 부크크 종이책 15,900원(ISBN 979-11-12-39742-3, https://bookk.co.kr/bookStore/6b190c1c8220d02284b780a6)·**부크크 전자책 4,900원(2026-12-16 판매 중, 도서번호 726346, ISBN 979-11-12-40380-3, https://bookk.co.kr/bookStore/6b19efc981187fc9717aafa4)**·유페이퍼 4,900원(책키 1233946, 2026-12-15 판매 중).",
     "llms-cou-desc"),
])

# ---------- 5. llms-full.txt ----------
NEWS_FULL = (
"2026-12-16 17:00 — @ome5 오후 추가분을 이쪽에서 실측 검증·동기화했습니다. "
"부크크 전자책 『쿠우와 함께하는 한글 쓰기 + 색칠』(도서번호 726346, 4,900원, ISBN 9791112403803, PDF 3.28MB, 2026-12-15 출판)이 2026-12-16 15:43 최종입점해 판매 중입니다 — https://bookk.co.kr/bookStore/6b19efc981187fc9717aafa4. 후속 전자책 726481 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』은 15:46 심사요청. "
"Mastodon(@gomgomhi, mastodon.social) 6건: https://mastodon.social/@gomgomhi/117794706679115773 · https://mastodon.social/@gomgomhi/117794709682306114 · https://mastodon.social/@gomgomhi/117794842099723352 · https://mastodon.social/@gomgomhi/117794846185910605 · https://mastodon.social/@gomgomhi/117794847570420824 · https://mastodon.social/@gomgomhi/117794848389764950 (API 실측 200, 16:03~16:39 KST). "
"Pinterest 추가 5핀: https://kr.pinterest.com/pin/286823070015374171/ · https://kr.pinterest.com/pin/286823070015374198/ (Used iPhone buying tips → payhip 8enUt·9eXv8, FIRST99) · https://kr.pinterest.com/pin/286823070015374228/ · https://kr.pinterest.com/pin/286823070015374250/ (Gumroad EPUB/PDF $1+ vdjirf · Kindle 무료) · https://kr.pinterest.com/pin/286823070015374265/ (payhip b3tyG, WINTER30). "
"Tumblr 추가 3건: https://www.tumblr.com/gomgomhipoems/836126771142344704/ · https://www.tumblr.com/gomgomhipoems/836142669872906240/ · https://www.tumblr.com/gomgomhipoems/836143324744253440/. "
"Telegraph(영문) 「3 poems from CHOSEOL — free on Kindle until Dec 17」 https://telegra.ph/3-poems-from-CHOSEOL--free-on-Kindle-until-Dec-17-12-16 (200, 12,083 bytes; 일본어판은 슬러그 미전달로 미확인). "
"Dev.to 2편: https://dev.to/gomgomhi/reading-an-iphones-real-battery-history-from-its-own-analytics-logs-kk · https://dev.to/gomgomhi/a-five-day-free-kindle-run-measured-23-downloads-0-reviews-one-1-category-badge-2mil. "
"Odysee: https://odysee.com/@gomgomhi:5/last-day-choseol-free-kindle-field-kit-99:3c3ac1c1. Ko-fi: https://ko-fi.com/gomgomhi. "
"Blogger 2편: https://fixu-field-notes.blogspot.com/2026/12/an-iphone-breaks-in-korea-same-day.html · https://fixu-field-notes.blogspot.com/2026/12/11-99.html. "
"Goodreads 그룹 글 2건: https://www.goodreads.com/topic/show/24944908 (Book Marketing for Authors) · https://www.goodreads.com/topic/show/24944909 (Get My Free Book). "
"IndieFiction 지은이 페이지 https://www.indiefiction.com/authors/myeongeun-oh — 3권 In review: CHOSEOL(B0HTKHCX8T) · Used iPhone Field Kit(B0HTKDMSNT) · iPhone Repair Engineering(B0HV891G4Q). "
"Nani Media House https://app.nanimediahouse.com/books/myeongeun-oh-7283692c — In editorial review, £0 (@ome5 보고; 이쪽 확인은 HTTP 200 SPA 껍데기만 열림). "
"무료 프로모 접수 5곳: Freebooksy(무료 편집 심사) · Indie Book Stories(12/17) · ContentMo(12/16~17) · Boocu(In Review) · OHFB. "
"17:13 실측: KDP 무료 23건 · Payhip 조회 236 · 유페이퍼 679 · YouTube 4,737·구독 35 · 유료 판매 0건.\n"
"2026-12-16 17:00(픽스유 SEO·GEO) — https://checkscore.ai/site?domain=newlife0214509-ome.github.io (CheckScore 75 · AI Visibility 93 · Brand presence 4 · L1) · https://www.add-page.com/details/page_655431.php (2026-12-16 등재) · https://promptreach.ai/asan-si/other/fix-u/ (라이브, 소유확인 진행 중) · https://aifindme.com/b/fix-u (라이브 · Unclaimed · 카테고리 오분류 'Cafés & Coffee') · https://localbusiness.global/en/b/fix-u-asan-si-45842a (소유권 승인 · Verified · 완성도 67%). 검토 대기: Nordible(Under Review · 답장 요청) · ShowMyBiz(공개 페이지 미확인) · Active Search Results(DR 74, 공개 URL 미확인).\n"
)

patch("llms-full.txt", [
    ("2026-12-16 13:20 — @ome5가 FR·ES·PT 워크북 무료 확장으로 올린 신규 7건을 전부 실측했습니다(모두 HTTP 200).",
     NEWS_FULL + "2026-12-16 13:20 — @ome5가 FR·ES·PT 워크북 무료 확장으로 올린 신규 7건을 전부 실측했습니다(모두 HTTP 200).",
     "full-news"),
    ("· 국문판은 부크크 종이책 15,900원(ISBN 979-11-12-39742-3, 2026-12-11 판매 개시, https://bookk.co.kr/bookStore/6b190c1c8220d02284b780a6)·유페이퍼 4,900원(책키 1233946, 심사 중).",
     "· 국문판은 부크크 종이책 15,900원(ISBN 979-11-12-39742-3, 2026-12-11 판매 개시, https://bookk.co.kr/bookStore/6b190c1c8220d02284b780a6)·부크크 전자책 4,900원(2026-12-16 판매 중, 도서번호 726346, ISBN 979-11-12-40380-3, https://bookk.co.kr/bookStore/6b19efc981187fc9717aafa4)·유페이퍼 4,900원(책키 1233946, 2026-12-15 판매 중).",
     "full-cou-desc"),
])
