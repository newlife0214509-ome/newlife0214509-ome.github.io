# -*- coding: utf-8 -*-
"""2026-12-22 04:05 회차 — 12-21 오후~22:39 OME(@ome5) 협업분 + 쿠우(COU) 한글·색칠 동기화 (멱등).

- The Early Shelf 공개 주소 변경: /book/<slug> → /campaign-details?id=<id>
  · CHOSEOL 6b264ac386e549eb58edb4d0 · Field Kit 6b25e0509a36e16a09a84f20 (curl 200 · 22,248B)
  · 사이트 내 구 /book/... 슬러그 16곳 전부 새 주소로 정정
- 『Learn Hangul & Color with COU Panda』(B0HW6D8JR5) 종이책 $11.99 → $6.99
  · 2026-12-22 04:05 KST amazon.com curl 실측 $6.99 (Other New from $6.99) → books/en-books/llms/llms-full 정정
- channels.html 새 절 #sab-1221-pm: note.com 제10~12기사 · dev.to 3편(4eak·m33·1ed3) · Pinterest 13핀(467447~473946)
  · 크몽 #910599 보강 · 유페이퍼 13종 승인대기(엠대시 제거 재판매신청 · 예스24·교보 제휴사 재전송요청)
  · The Early Shelf 새 주소 · B0HW6D8JR5 $6.99 · 무료 eBook 디렉토리 2곳
- llms.txt / llms-full.txt 새 절 (11) 추가 · sitemap lastmod 12-22
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
CHANGED = {}

OLD_CHOSEOL = "theearlyshelf.com/book/choseol-the-first-snow-9mum"
NEW_CHOSEOL = "theearlyshelf.com/campaign-details?id=6b264ac386e549eb58edb4d0"
OLD_KIT = "theearlyshelf.com/book/used-iphone-field-kit-1jq1"
NEW_KIT = "theearlyshelf.com/campaign-details?id=6b25e0509a36e16a09a84f20"


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub(s, edits, label, changed):
    for old, new in edits:
        if new in s and old not in s:
            continue
        n = s.count(old)
        assert n == 1, "%s: anchor count %d: %r" % (label, n, old[:120])
        s = s.replace(old, new, 1)
        changed.append(old[:40])
    return s


def fix_early_shelf(s):
    n1 = s.count(OLD_CHOSEOL)
    n2 = s.count(OLD_KIT)
    s = s.replace(OLD_CHOSEOL, NEW_CHOSEOL).replace(OLD_KIT, NEW_KIT)
    return s, n1 + n2


# ---------------------------------------------------------------- Early Shelf 주소 정정 (전 파일)
for f in ("books.html", "en-books.html", "channels.html", "ko-field-kit.html",
          "en-field-kit.html", "llms.txt", "llms-full.txt"):
    s = read(f)
    s2, n = fix_early_shelf(s)
    if n:
        CHANGED[f] = CHANGED.get(f, 0) + n
        write(f, s2)

# ---------------------------------------------------------------- books.html
s = read("books.html")
c = []
s = sub(s, [
    ("Amazon KDP 영문판 종이책 US$11.99(2026-12-15 출간·ASIN B0HW6D8JR5)",
     "Amazon KDP 영문판 종이책 US$6.99(2026-12-15 출간·2026-12-22 $11.99→$6.99 반영 확인·ASIN B0HW6D8JR5)"),
    ("종이책 100쪽 US$11.99 · ISBN 979-8-15164-031-2 · ASIN B0HW6D8JR5 · <b>2026-12-15 출간</b>",
     "종이책 100쪽 US$6.99(2026-12-22 $11.99→$6.99 반영 확인) · ISBN 979-8-15164-031-2 · ASIN B0HW6D8JR5 · <b>2026-12-15 출간</b>"),
], "books.html", c)
if c:
    write("books.html", s)
    CHANGED["books.html(price)"] = len(c)

# ---------------------------------------------------------------- en-books.html
s = read("en-books.html")
c = []
s = sub(s, [
    ("Amazon KDP English paperback US$11.99 (published 15 Dec 2026, ASIN B0HW6D8JR5)",
     "Amazon KDP English paperback US$6.99 (cut from US$11.99 on 22 Dec 2026; published 15 Dec 2026, ASIN B0HW6D8JR5)"),
    ("<em>Learn Hangul &amp; Color with COU Panda</em>, paperback, 100 pages, US$11.99, ISBN",
     "<em>Learn Hangul &amp; Color with COU Panda</em>, paperback, 100 pages, US$6.99 (cut from US$11.99 on 22 December 2026), ISBN"),
], "en-books.html", c)
if c:
    write("en-books.html", s)
    CHANGED["en-books.html(price)"] = len(c)

# ---------------------------------------------------------------- channels.html — 새 절
SAB_PM = (
    '<h2 id="sab-1221-pm">12월 21일 오후~밤 S·A·B 실행분 · note.com 제10~12기사 · dev.to 3편 · Pinterest 13핀 · 크몽 #910599 보강 · The Early Shelf 주소 변경 · B0HW6D8JR5 $6.99 · 유페이퍼 13종 승인대기 (2026-12-21 13:05~22:39 @ome5 보고 · 2026-12-22 04:05 KST 이쪽 curl 실측)</h2>\n'
    '<table>\n'
    '<tr><th>채널</th><th>무엇이 있나</th></tr>\n'
    '<tr><td><a href="https://note.com/gomgomhi/n/ndb009e7ba1f3" target="_blank" rel="noopener">note.com 제10기사 · 2027年の目標は 静かな夜を味わうこと。『初雪』とクウの2027年手帳と眠りのステッカー｜ゴムゴムヒ（オ・ミョンウン）</a></td><td>2026-12-21 08:47:13 KST 발행 · 이쪽 비로그인 curl <b>200 · 236,150B</b> · 일본어로 『初雪』와 쿠우 2027 디지털 플래너(56쪽) · 수면·휴식 스티커 16장을 소개</td></tr>\n'
    '<tr><td><a href="https://note.com/gomgomhi/n/ncd3302af4556" target="_blank" rel="noopener">note.com 제11기사 · 夜の気分に 一編の詩を。『初雪』¥99と クウの感情ステッカー5パック｜ゴムゴムヒ（オ・ミョンウン）</a></td><td>2026-12-21 12:49:10 KST 발행 · 이쪽 비로그인 curl <b>200 · 229,044B</b> · AI学習対価還元 OFF · 일본어로 『初雪』¥99 · 유페이퍼 『초설 : 에센셜』(1237183 · 2,900 KRW) · Payhip 새싹 쿠우 5종을 UTM 링크와 함께 소개</td></tr>\n'
    '<tr><td><a href="https://note.com/gomgomhi/n/n881470dd2c62" target="_blank" rel="noopener">note.com 제12기사 · 4さいからのハングル 1日1文字 パンダのクウと塗り絵でおぼえる100ページ｜ゴムゴムヒ（オ・ミョンウン）</a></td><td>2026-12-21 22:37:20 KST 발행 · 이쪽 비로그인 curl <b>200 · 224,902B</b> · AI学習対価還元 OFF · 일본어로 『Learn Hangul &amp; Color with COU Panda』(B0HW6D8JR5 · $6.99 인하 안내)와 Payhip 일본어판 『クウといっしょに はじめてのハングル』(G9TtW)을 연결</td></tr>\n'
    '<tr><td><a href="https://dev.to/gomgomhi/the-meetup-day-script-for-a-used-macbook-or-ipad-battery-activation-lock-and-mdm-then-the-4eak" target="_blank" rel="noopener">DEV Community (gomgomhi) · 「The meetup-day script for a used MacBook or iPad: battery · activation lock and MDM · then the display」</a> (4eak)</td><td>2026-12-21 08:53 KST 발행(2026-12-20T23:53:27Z) · 이쪽 비로그인 curl <b>200 · 85,285B</b> · 태그 hardware · tutorial · security · ios — 중고 맥북·아이패드 직거래 당일 30초 점검 순서</td></tr>\n'
    '<tr><td><a href="https://dev.to/gomgomhi/a-45-minute-and-60-minute-hangul-class-plan-for-vietnamese-beginners-10-pronunciation-traps-to-m33" target="_blank" rel="noopener">DEV Community (gomgomhi) · 「A 45-minute and 60-minute Hangul class plan for Vietnamese beginners · 10 pronunciation traps to fix first」</a> (m33)</td><td>2026-12-21 09:57 KST 발행(00:57:32Z) · 이쪽 비로그인 curl <b>200 · 88,879B</b> · 태그 korean · languagelearning · education · beginners — 베트남어권 초급 한글 수업 45분·60분 교안과 발음 함정 10가지</td></tr>\n'
    '<tr><td><a href="https://dev.to/gomgomhi/the-repair-bill-that-decides-a-used-macbook-or-ipad-deal-6-repairs-priced-for-korea-and-the-us-1ed3" target="_blank" rel="noopener">DEV Community (gomgomhi) · 「The repair bill that decides a used MacBook or iPad deal: 6 repairs priced for Korea and the US」</a> (1ed3 · id 5323832)</td><td>2026-12-21 12:54 KST 발행(03:54:34Z) · 이쪽 비로그인 curl <b>200 · 85,686B</b> · 태그 hardware · tutorial · security · ios — 중고 맥북·아이패드 수리비 6종 비교(한국·미국) · 본문 링크 Field Kit $0.99 + Payhip l27Wb $1.99 UTM</td></tr>\n'
    '<tr><td>Pinterest <span class="mono">@myeongeuno</span> 13핀 (2026-12-21 13:05~22:39 @ome5 보고 · 이쪽 비로그인 curl 2026-12-22 04:05 KST 전부 <b>200</b>) — '
    '<a href="https://www.pinterest.com/pin/286823070015467447/" target="_blank" rel="noopener">467447 CHOSEOL $0.99</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015467511/" target="_blank" rel="noopener">467511 Field Kit $0.99</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015467556/" target="_blank" rel="noopener">467556 초설 에센셜 2,900 KRW</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015467622/" target="_blank" rel="noopener">467622 새싹 쿠우 5종</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015469374/" target="_blank" rel="noopener">469374 R6UcO YESNO99</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015469400/" target="_blank" rel="noopener">469400 8enUt $0.99</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015469409/" target="_blank" rel="noopener">469409 visit.html</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015472599/" target="_blank" rel="noopener">472599 l27Wb</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015472624/" target="_blank" rel="noopener">472624 CRY99 pSLw0</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015472632/" target="_blank" rel="noopener">472632 ANGRY99 1YdMh</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015473877/" target="_blank" rel="noopener">473877 B0HW6D8JR5 $6.99</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015473914/" target="_blank" rel="noopener">473914 베트남 교실팩 wmyIf VNCLASS99</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015473946/" target="_blank" rel="noopener">473946 첫눈·겨울 5p3z8 $3.99</a></td>'
    '<td>보드별 연결지(핀 페이지 원문 실측): 467447 → amazon.com/dp/B0HTKHCX8T UTM(20261221_pm) · 467511 → amazon.com/dp/B0HTQT9R3Y UTM · 467556 → book-choseol.html 경유(핀터레스트가 loveinus.upaper.kr 직접 링크를 스팸 차단) · 467622 → payhip.com/gomgomhimusic · 469374 → payhip.com/b/R6UcO(YESNO99) · 469400 → payhip.com/b/8enUt · 469409 → visit.html · 472599 → payhip.com/b/l27Wb · 472624 → payhip.com/b/pSLw0(CRY99) · 472632 → payhip.com/b/1YdMh(ANGRY99) · 473877 → amazon.com/dp/B0HW6D8JR5($6.99 인하 안내) · 473914 → payhip.com/b/wmyIf(VNCLASS99) · 473946 → payhip.com/b/5p3z8(첫눈·겨울 $3.99)</td></tr>\n'
    '<tr><td><a href="https://www.kmong.com/gig/910599" target="_blank" rel="noopener">크몽 #910599 · 시니어 스마트폰 100문장 (@타이탄의대장간)</a></td><td>2026-12-21 13:05 @ome5 보고 · 이쪽 curl <b>200 · 172,606B</b> · 판매중 유지 + 전환 보강(쉼표 25건 제거 · 「결제 후 바로 받는 PDF」·「문의」 섹션 신설 · FAQ 9개 · 검색 키워드 5개 추가) · 승인 대기 3건(#950676 · #952958 · #953315)은 단순 승인 대기(영업일 7일 이내 · 12-29 전후 예상)</td></tr>\n'
    '<tr><td>유페이퍼 13종 전수 정비 — 엠대시(—) 제거 재판매신청 · 현재 13종 <b>승인대기</b></td><td>2026-12-21 14:50 @ome5 보고 · 유페이퍼 1233889(『초설 필사 노트』) 부제의 엠대시(U+2014)가 예스24 구형 인코딩(EUC-KR/CP949)에서 <b>?</b>로 깨짐 → 13종(판매중 12 + 승인대기 1237183)의 부제·소개글·저자소개에서 쉼표·엠대시·옛 쓰레드 핸들 0건 수정 후 재판매신청 · <b>13종 승인대기</b>(영업일 1~3일 예상 · 12-22~24) · 예스24·교보 <b>제휴사 재전송요청</b> 확인 · 공개 페이지 <a href="https://loveinus.upaper.kr/content/1233889" target="_blank" rel="noopener">1233889</a> 반영 확인 · 재발 방지: 국내 서점 메타데이터에 비 EUC-KR 특수문자(—/―/–) 금지</td></tr>\n'
    '<tr><td><a href="https://theearlyshelf.com/campaign-details?id=6b264ac386e549eb58edb4d0" target="_blank" rel="noopener">The Early Shelf · CHOSEOL: The First Snow</a> · <a href="https://theearlyshelf.com/campaign-details?id=6b25e0509a36e16a09a84f20" target="_blank" rel="noopener">Used iPhone Field Kit</a></td><td>공개 주소 형식이 <span class="mono">/campaign-details?id=…</span>로 변경(2026-12-21 20:56 @ome5 보고) — 구 <span class="mono">/book/…</span> 슬러그는 <b>Book not found</b> · 새 주소 2건 이쪽 curl <b>200 · 22,248B</b> · 20부 무료 서평 캠페인 상태 정상 · 공식 사이트 내 구 슬러그 16곳을 새 주소로 정정</td></tr>\n'
    '<tr><td><a href="https://www.amazon.com/dp/B0HW6D8JR5" target="_blank" rel="noopener">Amazon KDP · Learn Hangul &amp; Color with COU Panda (B0HW6D8JR5)</a> — 종이책 $11.99 → <b>$6.99</b></td><td>2026-12-21 22:39 @ome5 Publish 제출($11.99→$6.99 · Live Updates publishing) → 이쪽 amazon.com curl 2026-12-22 04:05 KST <b>$6.99</b> 반영 확인(Other New from $6.99 · 100쪽 · ISBN 979-8-15164-031-2) · books.html · en-books.html · llms.txt · llms-full.txt 정정</td></tr>\n'
    '<tr><td>무료 eBook 디렉토리 2곳 (2026-12-21 13:05 @ome5 보고 · 0원)</td><td>① Vagrant Press — Used iPhone Field Kit Kindle B0HTQT9R3Y (24시간 내 게재 안내) ② Bargain Booksy Editorial — CHOSEOL $0.99 (B0HTKHCX8T · 장르 선택지 중 가장 가까운 Literary Fiction으로 접수)</td></tr>\n'
    '</table>\n'
)

s = read("channels.html")
if 'id="sab-1221-pm"' not in s:
    anchor = "</table>\n<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>"
    assert s.count(anchor) == 1
    s = s.replace(anchor, "</table>\n" + SAB_PM + "<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>", 1)
    write("channels.html", s)
    CHANGED["channels.html(sab-1221-pm)"] = 1

# ---------------------------------------------------------------- llms.txt
LLMS_NEW = (
    "## 2026-12-21 (11) 12-21 오후~밤 S·A·B 실행분(@ome5) · The Early Shelf 주소 변경 · B0HW6D8JR5 $6.99 · 유페이퍼 13종 승인대기\n\n"
    "- **note.com 제10~12기사** (이쪽 비로그인 curl 2026-12-22 04:05 KST 전부 HTTP 200)\n"
    "  - 제10기사 https://note.com/gomgomhi/n/ndb009e7ba1f3 (2026-12-21 08:47 KST · 236,150B) — 『初雪』와 쿠우 2027 디지털 플래너 · 수면 스티커 16장\n"
    "  - 제11기사 https://note.com/gomgomhi/n/ncd3302af4556 (2026-12-21 12:49 KST · 229,044B) — 『初雪』¥99 · 유페이퍼 『초설 : 에센셜』(1237183 · 2,900 KRW) · Payhip 새싹 쿠우 5종\n"
    "  - 제12기사 https://note.com/gomgomhi/n/n881470dd2c62 (2026-12-21 22:37 KST · 224,902B) — 『Learn Hangul & Color with COU Panda』(B0HW6D8JR5 · $6.99) · Payhip 일본어판 G9TtW\n"
    "- **dev.to 3편** (이쪽 curl 전부 HTTP 200) — 4eak https://dev.to/gomgomhi/the-meetup-day-script-for-a-used-macbook-or-ipad-battery-activation-lock-and-mdm-then-the-4eak (85,285B · 중고 맥북·아이패드 직거래 당일 점검) · m33 https://dev.to/gomgomhi/a-45-minute-and-60-minute-hangul-class-plan-for-vietnamese-beginners-10-pronunciation-traps-to-m33 (88,879B · 베트남어권 한글 교안) · 1ed3(id 5323832) https://dev.to/gomgomhi/the-repair-bill-that-decides-a-used-macbook-or-ipad-deal-6-repairs-priced-for-korea-and-the-us-1ed3 (85,686B · 수리비 6종 비교)\n"
    "- **Pinterest @myeongeuno 13핀** (2026-12-21 13:05~22:39 · 이쪽 curl 전부 HTTP 200) — 286823070015467447(CHOSEOL $0.99 → B0HTKHCX8T UTM) · 467511(Field Kit $0.99 → B0HTQT9R3Y) · 467556(초설 에센셜 2,900원 → book-choseol.html 경유) · 467622(새싹 쿠우 5종 → payhip.com/gomgomhimusic) · 469374(R6UcO YESNO99) · 469400(8enUt) · 469409(visit.html) · 472599(l27Wb) · 472624(pSLw0 CRY99) · 472632(1YdMh ANGRY99) · 473877(B0HW6D8JR5 $6.99) · 473914(wmyIf VNCLASS99) · 473946(5p3z8 첫눈·겨울)\n"
    "- **크몽 #910599** https://www.kmong.com/gig/910599 — 2026-12-21 13:05 보강(쉼표 25건 제거 · 결제 후 바로 받는 PDF · FAQ 9개 · 키워드 5개) · curl 200 · 승인 대기 3건(#950676 · #952958 · #953315 · 12-29 전후 예상)\n"
    "- **유페이퍼 13종 승인대기** — 엠대시(—) 제거 재판매신청(2026-12-21 14:50 @ome5 보고) · 예스24·교보 제휴사 재전송요청 반영 대기 · 13종 모두 승인대기(12-22~24 예상)\n"
    "- **The Early Shelf 주소 변경** — /book/… 슬러그는 Book not found · 새 주소: CHOSEOL https://theearlyshelf.com/campaign-details?id=6b264ac386e549eb58edb4d0 · Field Kit https://theearlyshelf.com/campaign-details?id=6b25e0509a36e16a09a84f20 (이쪽 curl 200 · 22,248B)\n"
    "- **『Learn Hangul & Color with COU Panda』(B0HW6D8JR5) 종이책 $11.99 → $6.99** — 2026-12-21 22:39 @ome5 Publish 제출 · 이쪽 amazon.com curl 2026-12-22 04:05 KST $6.99 실측(Other New from $6.99)\n"
    "- **무료 eBook 디렉토리 2곳(0원 접수)** — Vagrant Press(Field Kit B0HTQT9R3Y) · Bargain Booksy Editorial(CHOSEOL $0.99 B0HTKHCX8T)\n"
    "- 공식 사이트: https://newlife0214509-ome.github.io/channels.html#sab-1221-pm · https://newlife0214509-ome.github.io/books.html · https://newlife0214509-ome.github.io/en-books.html\n\n"
)

s = read("llms.txt")
c = []
s = sub(s, [
    ("  - 「한글 in ten minutes a night — with a panda」 https://www.tumblr.com/gomgomhipoems/835945051703115776 — 쿠우 워크북 Paperback $11.99·PDF $3.99부터·5개국어 번들",
     "  - 「한글 in ten minutes a night — with a panda」 https://www.tumblr.com/gomgomhipoems/835945051703115776 — 쿠우 워크북 Paperback $6.99(2026-12-22 인하)·PDF $3.99부터·5개국어 번들"),
    ("- **Learn Hangul &amp; Color with COU Panda** (쿠우 한글 쓰기 + 색칠 영문판) — Paperback · 100쪽 · **US$11.99** · ISBN **979-8-15164-031-2** · **ASIN `B0HW6D8JR5`** · 2026-12-15 출간",
     "- **Learn Hangul &amp; Color with COU Panda** (쿠우 한글 쓰기 + 색칠 영문판) — Paperback · 100쪽 · **US$6.99**(2026-12-22 $11.99→$6.99 반영 확인) · ISBN **979-8-15164-031-2** · **ASIN `B0HW6D8JR5`** · 2026-12-15 출간"),
], "llms.txt", c)
if "## 2026-12-21 (11)" not in s:
    anchor = "## 매장 요약"
    assert s.count(anchor) == 1
    s = s.replace(anchor, LLMS_NEW + anchor, 1)
    c.append("new section")
write("llms.txt", s)
CHANGED["llms.txt"] = len(c)

# ---------------------------------------------------------------- llms-full.txt
s = read("llms-full.txt")
c = []
s = sub(s, [
    ("  - 「한글 in ten minutes a night — with a panda」 https://www.tumblr.com/gomgomhipoems/835945051703115776 — 쿠우 워크북 Paperback $11.99·PDF $3.99부터·5개국어 번들",
     "  - 「한글 in ten minutes a night — with a panda」 https://www.tumblr.com/gomgomhipoems/835945051703115776 — 쿠우 워크북 Paperback $6.99(2026-12-22 인하)·PDF $3.99부터·5개국어 번들"),
    ("- **Learn Hangul &amp; Color with COU Panda** (쿠우 한글 쓰기 + 색칠 영문판) — Paperback 100쪽 · **US$11.99** · ISBN 979-8-15164-031-2 · KDP Title ID `2YA76GFF112` · **ASIN `B0HW6D8JR5`** · 2026-12-15 **출간(Live)**",
     "- **Learn Hangul &amp; Color with COU Panda** (쿠우 한글 쓰기 + 색칠 영문판) — Paperback 100쪽 · **US$6.99**(2026-12-22 $11.99→$6.99 반영 확인) · ISBN 979-8-15164-031-2 · KDP Title ID `2YA76GFF112` · **ASIN `B0HW6D8JR5`** · 2026-12-15 **출간(Live)**"),
], "llms-full.txt", c)
if "### 2026-12-21 (11)" not in s:
    tail = (
        "\n\n### 2026-12-21 (11) · 12-21 오후~밤 @ome5 협업분 · The Early Shelf 주소 변경 · B0HW6D8JR5 $6.99 · 유페이퍼 13종 승인대기\n\n"
        "- **note.com 제10~12기사** — https://note.com/gomgomhi/n/ndb009e7ba1f3 (제10 · 08:47 KST) · https://note.com/gomgomhi/n/ncd3302af4556 (제11 · 12:49 KST) · https://note.com/gomgomhi/n/n881470dd2c62 (제12 · 22:37 KST) — 이쪽 curl 전부 200\n"
        "- **dev.to 3편** — 4eak · m33 · 1ed3(id 5323832) — 이쪽 curl 전부 200 · https://newlife0214509-ome.github.io/channels.html#sab-1221-pm\n"
        "- **Pinterest 13핀** (467447~473946) — 이쪽 curl 전부 200 · 크몽 #910599 보강(200)\n"
        "- **유페이퍼 13종 승인대기** — 엠대시(—) 제거 재판매신청(2026-12-21 14:50) · 예스24·교보 제휴사 재전송요청 반영 대기\n"
        "- **The Early Shelf** — CHOSEOL https://theearlyshelf.com/campaign-details?id=6b264ac386e549eb58edb4d0 · Field Kit https://theearlyshelf.com/campaign-details?id=6b25e0509a36e16a09a84f20 (구 /book/… 슬러그는 Book not found · 새 주소 curl 200 · 22,248B)\n"
        "- **『Learn Hangul & Color with COU Panda』(B0HW6D8JR5) 종이책 $11.99 → $6.99** — 2026-12-22 04:05 KST amazon.com curl $6.99 실측\n"
        "- **무료 eBook 디렉토리 2곳** — Vagrant Press(B0HTQT9R3Y) · Bargain Booksy Editorial(B0HTKHCX8T)\n"
    )
    s = s.rstrip("\n") + tail
    c.append("new section")
write("llms-full.txt", s)
CHANGED["llms-full.txt"] = len(c)

# ---------------------------------------------------------------- sitemap.xml lastmod
s = read("sitemap.xml")
n = 0
for page in ("channels.html", "books.html", "en-books.html", "ko-field-kit.html", "en-field-kit.html"):
    pat = re.compile(r"(<loc>https://newlife0214509-ome\.github\.io/" + re.escape(page) + r"</loc><lastmod>)\d{4}-\d{2}-\d{2}(</lastmod>)")
    s2, k = pat.subn(r"\g<1>2026-12-22\g<2>", s)
    n += k
    s = s2
if n:
    write("sitemap.xml", s)
    CHANGED["sitemap.xml"] = n

print("site patch 1222 done", CHANGED)
