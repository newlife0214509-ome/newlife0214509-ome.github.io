# -*- coding: utf-8 -*-
"""2026-12-17 10:xx — @ome5 54회차(09:30) 신규 채널(Hardcover·dev.to) 검증·동기화 + Bear Blog 재확인."""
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

# ---------------------------------------------------------------- channels.html
ROWS = (
'<tr><td><a href="https://hardcover.app/books/choseol" target="_blank" rel="noopener">Hardcover — CHOSEOL: The First Snow 도서 페이지</a> · '
'<a href="https://hardcover.app/@gomgomhi" target="_blank" rel="noopener">지은이 프로필 @gomgomhi</a></td>'
'<td>2026-12-17 개통·등재(<b>이쪽 비로그인 curl 200 · 브라우저 실측</b>) — 도서 페이지 「2026 • 178 pages」·Editions 탭 '
'<b>Paperback · 178 pages · 2026-12-04 · Independently Published · English · ISBN 13 9798148726630</b>, 본문에 Kindle '
'<span class="mono">B0HTKHCX8T</span>·Paperback <span class="mono">B0HV2M4N6R</span> 표기, 리뷰 <b>0</b>. 프로필 「Myeongeun Oh (Gomgomhi)」 · '
'2026-12-17 가입 · 팔로워 0 · Reads 0 · 소개에 공식 사이트 링크. '
'⚠ 도서 소개문에는 아직 「Paperback, <b>172</b> pages」가 남아 있습니다(메타데이터는 178쪽) — 지은이 계정에서 고칠 항목(이쪽 로그인 없음)</td></tr>\n'
'<tr><td><a href="https://dev.to/gomgomhi/five-days-27-free-downloads-zero-reviews-what-a-kindle-free-run-actually-measures-5f5k" target="_blank" rel="noopener">'
'Dev.to — Five days, 27 free downloads, zero reviews: what a Kindle free run actually measures</a></td>'
'<td>2026-12-17 게시(<b>이쪽 브라우저 실측 200</b> · 태그 books·writing·marketing·buildinpublic) — 54회차 숫자를 그대로 공개: 무료 <b>27건</b>·리뷰 0·'
'<b>#1 in Asian Poetry</b>·무료 스토어 #5,869·Payhip <b>266조회 · 주문 0</b>·페이퍼백 $8.99(ISBN 979-8-14872-663-0)에 하드커버 등재 소식까지. '
'본문 링크 <b>10개</b>(고유 9 — 9eXv8 두 번): B0HTKHCX8T·hardcover.app/books/choseol·payhip 9eXv8·8enUt·B0HV891G4Q·OST($6.99)·en-choseol·visit. '
'<b>댓글 1건</b>(Abdullah Naseer · 좋아요 1): 「266조회에 결제개시 0이 핵심 — 리뷰 요청을 책 마지막 장에 넣어라, 0 KENP는 읽히지 않았다는 신호」</td></tr>\n'
)

patch("channels.html", [
    ("<h2>소설 채널</h2>", ROWS + "<h2>소설 채널</h2>", "social-rows"),
    # Bear Blog — 404 보고를 재확인한 결과 라이브. 행은 유지하고 사실만 덧붙인다.
    ('>Gomgomhi 블로그 (Bearblog, 영문)</a></td><td>시와 수리점 노트 — 「What Unknown Part really means on a used iPhone」 '
     'https://gomgomhi.bearblog.dev/unknown-part-used-iphone-price/ (2026-12-14)</td>',
     '>Gomgomhi 블로그 (Bearblog, 영문)</a></td><td>시와 수리점 노트 — 「What Unknown Part really means on a used iPhone」 '
     'https://gomgomhi.bearblog.dev/unknown-part-used-iphone-price/ (2026-12-14) · '
     '<b>2026-12-17 10:xx 재확인: 살아 있음</b>(root 200 · 해당 글 200 · sitemap 3편 · feed 200, 비로그인 curl + 브라우저) — '
     '@ome5가 전한 「404 소실」은 이쪽에서 재현되지 않아 <b>링크를 그대로 둡니다</b></td>',
     "bearblog-row"),
])

# ---------------------------------------------------------------- llms.txt (지금 무료 — 54회차 수치)
FREE_ADD = (
'- **2026-12-17 09:35~09:50 실측(54회차 · @ome5 통합 점검)** — KDP 무료 누적 **27건(+1)** · 유료 0 · 리뷰 0 · **#1 in Asian Poetry** 유지 · '
'Payhip 12월 조회 **266(+40) · 주문 0** · 유페이퍼 조회 **730(+74)**, 수리서 `1233489`는 **교보문고 제휴사 전송중** · '
'YouTube 구독 **35(+1) · 조회 4,750(+13)** · Book Angel은 09:45 기준 **미게재**(17:00 KST 이후 재확인). '
'무료 창은 **2026-12-18 16:59 KST**까지, 그 뒤 Kindle US$2.99. (수치는 @ome5 실측, 이쪽은 신규 URL 3건만 직접 검증)\n'
)

patch("llms.txt", [(
    "- 소개와 시 3편 전문: https://newlife0214509-ome.github.io/en-choseol.html",
    FREE_ADD + "- 소개와 시 3편 전문: https://newlife0214509-ome.github.io/en-choseol.html",
    "free-section"
)])

# ---------------------------------------------------------------- llms.txt (news bullet)
NEWS_BULLET = (
"- 2026-12-17 10:xx — **@ome5 54회차 신규 채널 2곳 검증·동기화**. "
"① **Hardcover 도서 페이지** https://hardcover.app/books/choseol (비로그인 curl 200 · 브라우저 실측) — 「2026 • 178 pages」, Editions 탭 Paperback 178 pages · 2026-12-04 · Independently Published · English · **ISBN 13 9798148726630**, "
"본문에 Kindle **B0HTKHCX8T** / Paperback **B0HV2M4N6R**, 리뷰 0. 지은이 프로필 https://hardcover.app/@gomgomhi (2026-12-17 가입 · 팔로워 0 · Reads 0). ⚠ 소개문의 「Paperback, 172 pages」는 낡은 표기 — 지은이 계정에서 수정 필요. "
"② **Dev.to 측정 글** https://dev.to/gomgomhi/five-days-27-free-downloads-zero-reviews-what-a-kindle-free-run-actually-measures-5f5k (2026-12-17, 브라우저 200) — 무료 27건·리뷰 0·#1 Asian Poetry·Payhip 266조회 0주문·페이퍼백 $8.99와 하드커버 등재를 숫자 그대로 공개, 본문 외부 링크 10개(고유 9). **댓글 1건**(Abdullah Naseer): 「266조회 0결제개시 = 페이지가 시작 이유를 못 준다, 리뷰 요청은 책 마지막 장에」. "
"③ **Bear Blog는 404가 아닙니다** — https://gomgomhi.bearblog.dev/ (200) · /unknown-part-used-iphone-price/ (200, 브라우저 렌더 정상) · sitemap 3편 · feed 200. @ome5의 「404 소실」은 이쪽에서 재현되지 않아 공식 사이트·점검표에서 <b>제외하지 않았습니다</b>. "
"④ IndieFiction 두 기술서의 **Humor/Reference 유지 근거** — IndieFiction 장르 선택지 16개에 비소설·기술 분류가 없어 Humor/Reference가 유일한 Reference 계열(@ome5 확인). "
"⑤ 부크크 **732936 심사중**이라 **726934**(베트남어 종이) 재제출은 대기 유지. "
"⑥ 54회차 수치: KDP 무료 27(+1)·Payhip 266조회/0주문·유페이퍼 730조회(수리서 1233489 교보문고 제휴사 전송중)·YouTube 35구독/4,750조회·Book Angel 09:45 미게재.\n"
)

patch("llms.txt", [(
    "- 2026-12-17 08:30 — **유료 전환 실행 세트",
    NEWS_BULLET + "- 2026-12-17 08:30 — **유료 전환 실행 세트",
    "news-bullet"
)])

# ---------------------------------------------------------------- llms-full.txt
FULL_PARA = (
"2026-12-17 10:xx — @ome5의 54회차(09:30) 보고 가운데 신규 라이브 2곳을 이쪽에서 직접 검증하고, Bear Blog 상태를 다시 쟀습니다. "
"① **Hardcover** — 도서 페이지 https://hardcover.app/books/choseol 은 비로그인 curl 200(82,092B)·브라우저 200이며 제목 「CHOSEOL: The First Snow: A Collection of Poems」, 상단 표기 「2026 • 178 pages」, "
"Editions 탭에 **Paperback · 178 pages · 2026-12-04 · Independently Published · English · ISBN 13 9798148726630**, 본문 설명에 Kindle ASIN B0HTKHCX8T·Paperback ASIN B0HV2M4N6R, 리뷰는 「There are no reviews for this book」입니다. "
"지은이 프로필 https://hardcover.app/@gomgomhi 는 「Myeongeun Oh (Gomgomhi)」·2026-12-17 가입·팔로워 0·Reads 0·소개에 newlife0214509-ome.github.io. "
"⚠ 상품 소개문은 아직 「Paperback, 172 pages」로 남아 있습니다(메타데이터 178쪽) — Hardcover 지은이 계정에서 고쳐야 하는 문장이며 이쪽에는 로그인이 없습니다. "
"② **Dev.to** https://dev.to/gomgomhi/five-days-27-free-downloads-zero-reviews-what-a-kindle-free-run-actually-measures-5f5k — 2026-12-17 게시(브라우저 200, 태그 books·writing·marketing·buildinpublic). "
"본문은 무료 27건·리뷰 0·#1 in Asian Poetry·무료 스토어 #5,869·Payhip 266조회/0주문·페이퍼백 $8.99(ISBN 979-8-14872-663-0)를 숫자 그대로 적고 Hardcover 등재까지 안내합니다. 외부 링크 10개(고유 9: B0HTKHCX8T 두 번, 9eXv8 두 번). "
"**댓글 1건** — Abdullah Naseer(좋아요 1): 「266 조회에 결제개시 0은 트래픽이 아니라 페이지가 시작 이유를 못 준 것, 0 KENP는 읽히지 않았다는 신호, 리뷰 요청은 팔로워가 아니라 책 마지막 장에서 해야 한다」. "
"③ **Bear Blog** — @ome5가 「404 소실」이라 전했지만 이쪽 실측은 다릅니다: https://gomgomhi.bearblog.dev/ 200(9,694B), 게시물 /unknown-part-used-iphone-price/ 200(17,530B)에 브라우저에서 5등급 감액표·9eXv8·8enUt·Kindle 링크까지 정상 렌더, sitemap.xml 200(글 3편), feed/ 200. "
"따라서 공식 사이트·check-listings.sh에서 **제외하지 않았습니다**(살아 있는 백링크·채널). Bear Blog 서브도메인은 기본으로 robots noindex를 내려주는 것이 확인되어(다른 공개 베어블로그도 동일) 404와 구분해 기록합니다. "
"④ 54회차 수치(@ome5 실측, 이쪽 미재측): KDP 무료 27건(+1)·Payhip 266조회(+40)/주문 0·유페이퍼 730조회(+74)와 수리서 1233489 **교보문고 제휴사 전송중**·YouTube 구독 35(+1)/조회 4,750(+13)·Book Angel 09:45 미게재(17:00 KST 이후 재확인). "
"⑤ IndieFiction 두 기술서의 Humor/Reference는 IndieFiction 장르 16개에 비소설·기술 분류가 없어 유지. ⑥ 부크크 732936이 심사중이라 726934 재제출은 대기.\n\n"
)

patch("llms-full.txt", [(
    "2026-12-16 22:45 — IndieFiction 3권이 정식 승인·Live 상태입니다",
    FULL_PARA + "2026-12-16 22:45 — IndieFiction 3권이 정식 승인·Live 상태입니다",
    "dated-para"
)])

# ---------------------------------------------------------------- book-choseol.html
patch("book-choseol.html", [(
    '<a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads 작가 페이지</a>·',
    '<a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads 작가 페이지</a>·\n'
    '      <a href="https://hardcover.app/books/choseol" target="_blank" rel="noopener">Hardcover(2026-12-17 등재 · ISBN 9798148726630 · 178쪽 · 리뷰 0)</a>·',
    "hardcover-ko-list"
)])

# ---------------------------------------------------------------- en-choseol.html
patch("en-choseol.html", [
    ('<a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads author page</a> · '
     '<a href="https://www.amazon.com/author/myeongeunoh" target="_blank" rel="noopener">Amazon author page</a></span>',
     '<a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads author page</a> · '
     '<a href="https://hardcover.app/books/choseol" target="_blank" rel="noopener">Hardcover edition (ISBN 9798148726630, 178 pages, added 17 December 2026)</a> · '
     '<a href="https://www.amazon.com/author/myeongeunoh" target="_blank" rel="noopener">Amazon author page</a></span>',
     "hardcover-en-catalogued"),
    ('<li>Reader profiles — <a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads author page</a> · ',
     '<li>Reader profiles — <a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads author page</a> · '
     '<a href="https://hardcover.app/books/choseol" target="_blank" rel="noopener">Hardcover @gomgomhi (added 17 December 2026)</a> · ',
     "hardcover-en-profiles"),
])

# ---------------------------------------------------------------- books.html / en-books.html
patch("books.html", [(
    '<a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads 작가 페이지</a> — 작품 7건',
    '<a href="https://hardcover.app/books/choseol" target="_blank" rel="noopener">Hardcover 도서 페이지</a> — 2026-12-17 등재(Paperback 178쪽 · ISBN 9798148726630 · Independently Published · 리뷰 0), 지은이 프로필은 '
    '<a href="https://hardcover.app/@gomgomhi" target="_blank" rel="noopener">@gomgomhi</a>.\n      '
    '<a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads 작가 페이지</a> — 작품 7건',
    "hardcover-books-ko"
)])

patch("en-books.html", [(
    '<a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads author page</a> (7 works:',
    '<a href="https://hardcover.app/books/choseol" target="_blank" rel="noopener">Hardcover book page</a> (added 17 December 2026 — paperback, 178 pages, ISBN 9798148726630, Independently Published, no reviews yet; the profile is <a href="https://hardcover.app/@gomgomhi" target="_blank" rel="noopener">@gomgomhi</a>) ·\n      '
    '<a href="https://www.goodreads.com/author/show/74564527.Myeongeun_Oh" target="_blank" rel="noopener">Goodreads author page</a> (7 works:',
    "hardcover-books-en"
)])

# ---------------------------------------------------------------- sitemap lastmod
sm = io.open("sitemap.xml", encoding="utf-8").read()
for page in ("channels.html", "book-choseol.html", "en-choseol.html", "books.html", "en-books.html"):
    old = "<loc>https://newlife0214509-ome.github.io/%s</loc><lastmod>" % page
    i = sm.index(old)
    j = sm.index("</lastmod>", i)
    sm = sm[:i + len(old)] + "2026-12-17" + sm[j:]
io.open("sitemap.xml", "w", encoding="utf-8").write(sm)
print("ok sitemap.xml 5 lastmod")
