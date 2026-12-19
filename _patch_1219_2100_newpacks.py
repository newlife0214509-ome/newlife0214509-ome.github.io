# -*- coding: utf-8 -*-
"""2026-12-19 21:00 회차 · @ome5 20:55 보고: 신규 Payhip 5종 + 크몽 심사요청 2건 + Redbubble 반영 (멱등).

신규 라이브(Payhip · 이쪽 브라우저 실측 2026-12-19 21:0x KST):
1) 쿠우 올인원 메가 번들           https://payhip.com/b/1quLU  US$9.99 · MEGA399 → US$3.99
2) 쿠우 배경화면 30종 팩            https://payhip.com/b/E76AB  US$2.99 · WALL99 → US$0.99
3) 중고 아이폰 30초 불량 감별 체크리스트  https://payhip.com/b/SE69R  US$3.99 · CHECK99 → US$0.99
4) 중고 맥북·아이패드 불량 감별 키트     https://payhip.com/b/l27Wb  US$1.99
5) 2027 쿠우 판다 디지털 플래너       https://payhip.com/b/w6rWK  US$6.99 · PLAN2027 → US$2.99
크몽 심사요청(0원 · 영업일 7일 이내 · 승인 전 비공개): #952958 15,000원 · #953315 19,000원
Redbubble https://gomgomhi.redbubble.com · 디자인 10종 · 계정 분류 심사 중(최대 영업일 5일)

- cou-stickers.html: "#cou-digital-packs-1219" 절(3종 표 + Redbubble 문단) + JSON-LD ItemList 추가
- en-books.html:     "#cou-digital-packs-1219" 절 + "#fixu-checklists-1219" 절
- books.html:        "#cou-digital-packs-1219" 절 + "#fixu-checklists-1219" 절 + Redbubble
- ko-field-kit.html: "#fieldkit-30sec-1219" 상자
- en-iphone-repair.html: crosssell-1219 문장 끝에 30초 체크리스트·맥북 키트 문장 추가
- index.html:        "#cou-digital-band-1219" 카드 밴드
- channels.html:     "#cou-digital-packs-1219" 표(5 + 크몽 2 + Redbubble 1행)
- llms.txt:          절 신설 + 뉴스 `- 2026-12-19 (9)`
- llms-full.txt:     `### 2026-12-19 (9)` 절
- sitemap.xml:       en-iphone-repair.html lastmod 2026-12-18 → 2026-12-19
"""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)


def sub1(s, old, new, label):
    n = s.count(old)
    assert n == 1, "%s: anchor count %d" % (label, n)
    return s.replace(old, new, 1)


P1 = "https://payhip.com/b/1quLU"
P2 = "https://payhip.com/b/E76AB"
P3 = "https://payhip.com/b/SE69R"
P4 = "https://payhip.com/b/l27Wb"
P5 = "https://payhip.com/b/w6rWK"
RB = "https://gomgomhi.redbubble.com"
UTM = "?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers"

# ---------------------------------------------------------------- cou-stickers.html
s = read("cou-stickers.html")
if "1quLU" not in s:
    BLOCK = (
        '\n<h2 id="cou-digital-packs-1219">More COU Panda digital packs: Mega Bundle, wallpapers and the 2027 planner (19 December 2026)</h2>\n'
        '<p class="lead">Three larger COU Panda downloads went live on Payhip on 19 December 2026: the <b>All-in-One Mega Bundle</b> (the 2027 planner, a 22-page coloring and Hangul sampler and three sticker packs in one 17.5 MB ZIP), the <b>Aesthetic Wallpapers 30-Pack</b> for iPhone, iPad and desktop 4K, and the <b>2027 Cou Panda Digital Planner &amp; Poem Diary</b> on its own. Each launch code is limited to 100 orders.</p>\n'
        '<div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
        '  <thead><tr><th>Product</th><th>What\'s inside</th><th>Price · launch code</th><th>Buy</th></tr></thead>\n'
        '  <tbody>\n'
        '    <tr><td><strong>Cou Panda All-in-One Mega Bundle: 2027 Digital Planner + Coloring &amp; Hangul Sampler + 3 Sticker Packs (96 PNGs)</strong></td><td>56-page hyperlinked 2027 digital planner (A4 · 643 links) + 24 planner decor sticker designs as die-cut and plain PNG (48 files) + 22-page Coloring &amp; Hangul Sampler + 3 themed sticker packs (Cafe &amp; Oshikatsu · Christmas · Oshogatsu · 48 designs · 96 PNG) · 72 sticker designs and 144 PNG files in all · ZIP 17.5 MB · 150 files</td><td>US$9.99 · code <b>MEGA399</b> → <b>US$3.99</b> ($6 off · first 100 orders)</td><td><a href="' + P1 + UTM + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '    <tr><td><strong>Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad &amp; Desktop 4K</strong></td><td>10 pastel themes × 3 sizes: iPhone 10 JPG 1290×2796 (top kept clear for the lock-screen clock) · iPad 10 JPG 2048×2732 · Desktop 4K 10 JPG 3840×2160 · one preview sheet of all 30 · ZIP 16 MB</td><td>US$2.99 · code <b>WALL99</b> → <b>US$0.99</b> (first 100 orders)</td><td><a href="' + P2 + UTM + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '    <tr><td><strong>2027 Cou Panda Digital Planner &amp; Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers</strong></td><td>56-page A4 hyperlinked planner: 12 monthly planners with 2027 Korean public holidays · weekly and daily pages · habit trackers · 12 CHOSEOL poem notes in Korean and English · 2 coloring pages · 4 note pages · 24 decor sticker designs (die-cut and plain PNG) · ZIP 9 MB</td><td>US$6.99 · code <b>PLAN2027</b> → <b>US$2.99</b> (first 100 orders)</td><td><a href="' + P5 + UTM + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '  </tbody>\n'
        '</table></div>\n'
        '<p class="note" style="margin-top:12px">Prices and codes are as shown on the live Payhip pages, checked 19 December 2026 (21:10 KST). All three are instant digital downloads; the art is AI-generated and arranged by hand. Cou Panda is Myeongeun Oh\'s registered trademark character (Korean trademark registration no. 40-2407604).</p>\n'
        '<p class="note" id="redbubble-1219" style="margin-top:8px"><b>COU Panda print-on-demand goods on Redbubble</b> · ten designs are uploaded to the <a href="' + RB + '" target="_blank" rel="noopener">gomgomhi Redbubble shop</a> for T-shirts, stickers, mugs, tote bags, phone cases and more. The shop page is live, but the account is in Redbubble\'s new-artist review (up to 5 business days), so nothing is listed for sale there yet. The ten designs will be linked here once the shop opens.</p>\n'
    )
    s = sub1(s, "\n<h2>More</h2>", BLOCK + "\n<h2>More</h2>", "cou-stickers More")

    # JSON-LD: 두 번째 ItemList (3종)
    IL = ('{"@type":"ItemList","@id":"https://newlife0214509-ome.github.io/cou-stickers.html#digital-packs-1219",'
          '"name":"COU Panda digital packs (19 December 2026)","numberOfItems":3,"itemListElement":['
          '{"@type":"ListItem","position":1,"name":"Cou Panda All-in-One Mega Bundle: 2027 Digital Planner + Coloring & Hangul Sampler + 3 Sticker Packs (96 PNGs)","url":"' + P1 + '"},'
          '{"@type":"ListItem","position":2,"name":"Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad & Desktop 4K","url":"' + P2 + '"},'
          '{"@type":"ListItem","position":3,"name":"2027 Cou Panda Digital Planner & Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers","url":"' + P5 + '"}]},')
    anchor = '{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://newlife0214509-ome.github.io/"}'
    s = sub1(s, anchor, IL + anchor, "cou-stickers breadcrumb")
    write("cou-stickers.html", s)
    changed["cou-stickers.html"] = True

# ---------------------------------------------------------------- en-books.html
s = read("en-books.html")
if "1quLU" not in s:
    SEC = (
        '\n  <h2 id="cou-digital-packs-1219">COU Panda digital packs: Mega Bundle, wallpapers and the 2027 planner (19 December 2026)</h2>\n'
        '  <p class="lead">Three more COU Panda downloads went live on Payhip on 19 December 2026: the <b>All-in-One Mega Bundle</b> (US$9.99 · code MEGA399 → US$3.99), the <b>Aesthetic Wallpapers 30-Pack</b> for iPhone, iPad and desktop 4K (US$2.99 · code WALL99 → US$0.99) and the <b>2027 Cou Panda Digital Planner &amp; Poem Diary</b> on its own (US$6.99 · code PLAN2027 → US$2.99). Each code is limited to the first 100 orders.</p>\n'
        '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
        '    <thead><tr><th>Product</th><th>What\'s inside</th><th>Price · launch code</th><th>Buy</th></tr></thead>\n'
        '    <tbody>\n'
        '      <tr><td><strong>Cou Panda All-in-One Mega Bundle: 2027 Digital Planner + Coloring &amp; Hangul Sampler + 3 Sticker Packs (96 PNGs)</strong></td><td>56-page hyperlinked 2027 digital planner (A4 · 643 links) + 24 planner decor sticker designs as die-cut and plain PNG (48 files) + 22-page Coloring &amp; Hangul Sampler + 3 themed sticker packs (Cafe &amp; Oshikatsu · Christmas · Oshogatsu · 48 designs · 96 PNG) · 72 sticker designs and 144 PNG files in all · ZIP 17.5 MB · 150 files</td><td>US$9.99 · code <b>MEGA399</b> → <b>US$3.99</b> ($6 off · first 100 orders)</td><td><a href="' + P1 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad &amp; Desktop 4K</strong></td><td>10 pastel themes × 3 sizes: iPhone 10 JPG 1290×2796 (top kept clear for the lock-screen clock) · iPad 10 JPG 2048×2732 · Desktop 4K 10 JPG 3840×2160 · one preview sheet of all 30 · ZIP 16 MB</td><td>US$2.99 · code <b>WALL99</b> → <b>US$0.99</b> (first 100 orders)</td><td><a href="' + P2 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>2027 Cou Panda Digital Planner &amp; Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers</strong></td><td>56-page A4 hyperlinked planner: 12 monthly planners with 2027 Korean public holidays · weekly and daily pages · habit trackers · 12 CHOSEOL poem notes in Korean and English · 2 coloring pages · 4 note pages · 24 decor sticker designs (die-cut and plain PNG) · ZIP 9 MB</td><td>US$6.99 · code <b>PLAN2027</b> → <b>US$2.99</b> (first 100 orders)</td><td><a href="' + P5 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '    </tbody>\n'
        '  </table></div>\n'
        '  <p class="note" style="margin-top:10px">Prices and codes are as shown on the live Payhip pages, checked 19 December 2026 (21:10 KST). <a href="/cou-stickers.html#cou-digital-packs-1219">Sticker landing page &rarr;</a></p>\n'
        '\n  <h2 id="fixu-checklists-1219">FIX U used-device checklists: pocket editions (19 December 2026)</h2>\n'
        '  <p class="lead">Two shorter checklists from the FIX U repair counter, written for the meetup: a 30-second pocket checklist for a used iPhone and an 11-check field kit for a used MacBook or iPad. Both come in English and Korean with a Notion template and a CSV tracker.</p>\n'
        '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
        '    <thead><tr><th>Checklist</th><th>What\'s inside</th><th>Price · launch code</th><th>Buy</th></tr></thead>\n'
        '    <tbody>\n'
        '      <tr><td><strong>Used iPhone 30-Second Defect Check: Pocket Checklist + Notion Tracker (IMEI · Activation Lock · Parts History)</strong></td><td>12-page English US Letter PDF + 12-page Korean A4 PDF · Notion template · 24-column CSV tracker with 4 example rows · six checks · five seller questions · repair benchmark table · ten red flags · 30-second score card · printable meetup card · ZIP 439 KB</td><td>US$3.99 · code <b>CHECK99</b> → <b>US$0.99</b> (first 100 buyers)</td><td><a href="' + P3 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>MacBook &amp; iPad Used Buyer Field Kit · 11 Checks · 10 Red Flags</strong></td><td>18-page English US Letter PDF + 18-page Korean A4 PDF · Notion comparison database (36 properties · 4 sample rows) · CSV tracker · 11 checks (MacBook M1 to M6 · iPad I1 to I5) · ten red flags · repair benchmark tables (KRW and USD) · five seller questions · 100-point deduction sheet · printable field card · ZIP 831 KB</td><td>US$1.99 · no code needed</td><td><a href="' + P4 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '    </tbody>\n'
        '  </table></div>\n'
        '  <p class="note" style="margin-top:10px">Checked on Payhip 19 December 2026 (21:10 KST). The same two checklists are in review on Kmong for Korean buyers (0-won review request submitted 19 December 2026 · up to 7 business days): #952958 at 15,000 KRW and #953315 at 19,000 KRW. They are not public until Kmong approves them.</p>\n'
        '\n  <h2 id="redbubble-1219">COU Panda on Redbubble: in review (19 December 2026)</h2>\n'
        '  <p class="lead">Ten COU Panda designs are uploaded to the <a href="' + RB + '" target="_blank" rel="noopener">gomgomhi Redbubble shop</a> (T-shirts, stickers, mugs, tote bags, phone cases and more). The shop page is live, but the account is in Redbubble\'s new-artist review (up to 5 business days) and nothing is listed for sale there yet: the ten designs are Matcha Latte Cou Panda · Happy Pancake Cou Panda · Strawberry Parfait Cou Panda · Heart Beam Cou Panda · Cozy Reading Cou Panda · Autumn Scarf Cou Panda · Cou Panda and Snowman Friend · Cozy Cocoa Stove Cou Panda · Spring Flower Crown Cou Panda · Sakura Bicycle Cou Panda.</p>\n'
    )
    s = sub1(s, '\n\n  <h2>Stores</h2>', SEC + '\n  <h2>Stores</h2>', "en-books Stores")
    write("en-books.html", s)
    changed["en-books.html"] = True

# ---------------------------------------------------------------- books.html (국문)
s = read("books.html")
if "1quLU" not in s:
    SEC = (
        '\n  <h2 id="cou-digital-packs-1219">쿠우 디지털 팩 신규: 올인원 메가 번들 · 배경화면 30종 · 2027 플래너 (2026-12-19)</h2>\n'
        '  <p class="lead">2026년 12월 19일 저녁 Payhip에 새로 올라온 쿠우(COU Panda) 디지털 상품 세 가지입니다. <b>올인원 메가 번들</b>(US$9.99 · 코드 MEGA399 → US$3.99) · <b>배경화면 30종 팩</b>(US$2.99 · 코드 WALL99 → US$0.99) · <b>2027 쿠우 판다 디지털 플래너 &amp; 시 다이어리</b>(US$6.99 · 코드 PLAN2027 → US$2.99). 런칭 코드는 모두 선착순 100명입니다.</p>\n'
        '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
        '    <thead><tr><th>상품</th><th>수록</th><th>가격 · 런칭 코드</th><th>구매</th></tr></thead>\n'
        '    <tbody>\n'
        '      <tr><td><strong>쿠우 올인원 메가 번들: 2027 디지털 플래너 + 색칠·한글 샘플북 + 스티커 3팩 (96 PNG)</strong></td><td>56쪽 하이퍼링크 2027 디지털 플래너(A4 · 링크 643개) + 플래너 데코 스티커 24종(다이컷·일반 PNG 48장) + 22쪽 색칠·한글 샘플북 + 테마 스티커 3팩(카페·오시카츠 · 크리스마스 · 오쇼가쓰 · 48종 디자인 96 PNG) · 스티커 72종 디자인 144 PNG · ZIP 17.5MB · 150파일</td><td>US$9.99 · 코드 <b>MEGA399</b> → <b>US$3.99</b> ($6 할인 · 선착순 100명)</td><td><a href="' + P1 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>쿠우 배경화면 30종 팩: iPhone · iPad · 데스크톱 4K</strong></td><td>파스텔 테마 10종 × 3기기: iPhone 10장 1290×2796(잠금 화면 시계 영역 비움) · iPad 10장 2048×2732 · 데스크톱 4K 10장 3840×2160 · 30종 미리보기 1장 · ZIP 16MB</td><td>US$2.99 · 코드 <b>WALL99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="' + P2 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>2027 쿠우 판다 디지털 플래너 &amp; 시 다이어리: 56쪽 하이퍼링크 PDF + 스티커 24종</strong></td><td>56쪽 A4 하이퍼링크 플래너(2027 월간 12개월 · 주간 · 데일리 · 해빗 트래커 · 『초설』 힐링 시 노트 12편 국·영문 · 색칠 2쪽 · 노트 4종) + 데코 스티커 24종 PNG · ZIP 9MB</td><td>US$6.99 · 코드 <b>PLAN2027</b> → <b>US$2.99</b> (선착순 100명)</td><td><a href="' + P5 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '    </tbody>\n'
        '  </table></div>\n'
        '  <p class="note" style="margin-top:10px">가격·코드는 2026-12-19 21:10 KST Payhip 상품 페이지 실측 기준입니다. 셋 다 즉시 내려받는 디지털 상품이며 그림은 AI 생성 뒤 손으로 배치했습니다. 쿠우는 오명은의 등록상표 캐릭터(한국 특허청 상표등록 제40-2407604호)입니다. <a href="/cou-stickers.html#cou-digital-packs-1219">영문 스티커 랜딩 &rarr;</a></p>\n'
        '\n  <h2 id="fixu-checklists-1219">픽스유 중고폰·중고 맥북 감별 체크리스트 (2026-12-19)</h2>\n'
        '  <p class="lead">픽스유 매장 접수대 기준을 짧게 묶은 포켓형 체크리스트 두 종입니다. Payhip에 영문·국문판이 올라갔고 크몽에는 심사요청을 냈습니다.</p>\n'
        '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
        '    <thead><tr><th>체크리스트</th><th>수록</th><th>가격 · 런칭 코드</th><th>구매</th></tr></thead>\n'
        '    <tbody>\n'
        '      <tr><td><strong>중고 아이폰 30초 불량 감별 체크리스트: 포켓 체크리스트 + 노션 트래커 (IMEI · 활성화 잠금 · 부품 이력)</strong></td><td>국문 12쪽 A4 PDF + 영문 12쪽 US Letter PDF · 노션 템플릿 · 24열 CSV 트래커(예시 4행) · 점검 6 · 판매자 5문항 · 수리비 기준표 · 빨간불 10 · 30초 점수표 · 인쇄용 현장 카드 · ZIP 439KB</td><td>Payhip US$3.99 · 코드 <b>CHECK99</b> → <b>US$0.99</b>(선착순 100명) · 크몽 심사요청 15,000원(#952958)</td><td><a href="' + P3 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>중고 맥북·아이패드 불량 감별 키트: 점검 11 · 빨간불 10</strong></td><td>국문 18쪽 A4 PDF + 영문 18쪽 US Letter PDF · 노션 비교 DB(속성 36개) · CSV 트래커 · 점검 11(MacBook M1~M6 · iPad I1~I5) · 수리 기준표(KRW·USD) · 판매자 5문항 · 100점 감점표 · 현장 카드 · ZIP 831KB</td><td>Payhip US$1.99 · 크몽 심사요청 19,000원(#953315)</td><td><a href="' + P4 + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '    </tbody>\n'
        '  </table></div>\n'
        '  <p class="note" style="margin-top:10px">2026-12-19 이쪽 브라우저 실측 기준입니다. 크몽 두 건(#952958 픽스유 중고 아이폰 30초 불량 감별 체크리스트 15,000원 · #953315 중고 맥북·아이패드 불량 감별 키트 19,000원)은 0원 심사요청 제출 완료 상태이며 영업일 7일 이내 심사입니다. 승인 전에는 kmong.com/gig/952958 · kmong.com/gig/953315 가 공개되지 않습니다(2026-12-19 21:00 KST 비로그인 curl 404).</p>\n'
        '\n  <h2 id="redbubble-1219">Redbubble: 쿠우 무재고 굿즈 (계정 심사 중 · 2026-12-19)</h2>\n'
        '  <p class="lead">쿠우 일러스트 10종을 <a href="' + RB + '" target="_blank" rel="noopener">gomgomhi Redbubble 샵</a>에 올렸습니다(티셔츠 · 스티커 · 머그컵 · 에코백 · 폰케이스 등). 샵 페이지는 열려 있지만 Redbubble 신규 작가 계정 분류 심사(최대 영업일 5일) 중이라 아직 판매 목록에는 아무것도 보이지 않습니다. 10종은 Matcha Latte Cou Panda · Happy Pancake Cou Panda · Strawberry Parfait Cou Panda · Heart Beam Cou Panda · Cozy Reading Cou Panda · Autumn Scarf Cou Panda · Cou Panda and Snowman Friend · Cozy Cocoa Stove Cou Panda · Spring Flower Crown Cou Panda · Sakura Bicycle Cou Panda 입니다.</p>\n'
    )
    s = sub1(s, '\n\n  <h2>판매처 한눈에</h2>', SEC + '\n  <h2>판매처 한눈에</h2>', "books 판매처 한눈에")
    write("books.html", s)
    changed["books.html"] = True

# ---------------------------------------------------------------- ko-field-kit.html
s = read("ko-field-kit.html")
if "SE69R" not in s:
    BOX = (
        '<div id="fieldkit-30sec-1219" style="border:1px solid #bbf7d0;background:#f0fdf4;border-radius:12px;padding:12px 14px;margin:10px 0 0;font-size:14.5px;line-height:1.65">'
        '<b>현장에서 30초면 끝내는 포켓 체크리스트</b> · 62쪽 키트를 꺼내기 전에 12쪽짜리 <a href="' + P3 + '" target="_blank" rel="noopener"><b>중고 아이폰 30초 불량 감별 체크리스트</b></a>(노션 템플릿·CSV 트래커 동봉)로 먼저 봅니다. Payhip US$3.99 · 코드 <b>CHECK99</b> → US$0.99(선착순 100명) · 크몽 『픽스유 중고 아이폰 30초 불량 감별 체크리스트』 ₩15,000(서비스 #952958 · 심사요청 중 · 영업일 7일 이내). '
        '맥북·아이패드까지 본다면 <a href="' + P4 + '" target="_blank" rel="noopener"><b>중고 맥북·아이패드 불량 감별 키트</b></a>(18쪽 · 점검 11 · 빨간불 10) Payhip US$1.99 · 크몽 ₩19,000(#953315 · 심사요청 중).</div>'
    )
    s = sub1(
        s,
        '</div>\n\n    </div>\n  </div>\n\n  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:26px 0;background:#fff">\n    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">3분이면, 폰이 먼저 말합니다.</p>',
        '</div>\n      ' + BOX + '\n\n    </div>\n  </div>\n\n  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:26px 0;background:#fff">\n    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">3분이면, 폰이 먼저 말합니다.</p>',
        "ko-field-kit crosssell tail",
    )
    write("ko-field-kit.html", s)
    changed["ko-field-kit.html"] = True

# ---------------------------------------------------------------- en-iphone-repair.html
s = read("en-iphone-repair.html")
if "SE69R" not in s:
    old = 'Phone-shy parents: <a href="https://kmong.com/gig/910599" target="_blank" rel="noopener">시니어 스마트폰 100문장 (Kmong, ₩19,000)</a>.</div>'
    new = ('Phone-shy parents: <a href="https://kmong.com/gig/910599" target="_blank" rel="noopener">시니어 스마트폰 100문장 (Kmong, ₩19,000)</a>. '
           'Shorter than the kit: the <a href="' + P3 + '" target="_blank" rel="noopener">Used iPhone 30-Second Defect Check</a> pocket checklist (12-page English and Korean PDF · Notion tracker · CSV) is US$3.99, or <b>US$0.99</b> with code <b>CHECK99</b>. '
           'For laptops and tablets: the <a href="' + P4 + '" target="_blank" rel="noopener">MacBook &amp; iPad Used Buyer Field Kit</a> (11 checks · 10 red flags · 18-page PDF in English and Korean), US$1.99.</div>')
    s = sub1(s, old, new, "en-iphone-repair crosssell")
    write("en-iphone-repair.html", s)
    changed["en-iphone-repair.html"] = True

# ---------------------------------------------------------------- index.html
s = read("index.html")
if "cou-digital-band-1219" not in s:
    BAND = (
        '<div class="wrap" id="cou-digital-band-1219" style="margin:18px auto 0">\n'
        '  <div style="border:1px solid var(--line,#e2e8f0);border-radius:14px;padding:18px 20px;background:#fbfcfe">\n'
        '    <p style="margin:0 0 8px;font-weight:800;font-size:17px">쿠우 디지털 팩 신규: 올인원 메가 번들 · 배경화면 30종 · 2027 플래너 · 픽스유 30초 감별 체크리스트</p>\n'
        '    <p style="margin:0 0 10px;color:#334155;font-size:15px;line-height:1.65">12월 19일 저녁 Payhip에 새로 올라온 상품입니다. 쿠우 올인원 메가 번들(정가 US$9.99 · 코드 MEGA399 → US$3.99) · 쿠우 배경화면 30종 팩(US$2.99 · 코드 WALL99 → US$0.99) · 2027 쿠우 판다 디지털 플래너(US$6.99 · 코드 PLAN2027 → US$2.99) · 중고 아이폰 30초 불량 감별 체크리스트(US$3.99 · 코드 CHECK99 → US$0.99) · 중고 맥북·아이패드 불량 감별 키트(US$1.99). 크몽 심사요청 2건(#952958 15,000&#50896; · #953315 19,000&#50896;)과 Redbubble 계정 심사도 함께 진행 중입니다.</p>\n'
        '    <p style="margin:0;line-height:1.9"><a href="/books.html#cou-digital-packs-1219">국문: 새 디지털 팩 가격·코드·구매 링크</a> · <a href="/en-books.html#cou-digital-packs-1219">English: new COU Panda digital packs</a> · <a href="/ko-field-kit.html">중고폰 실전 키트</a></p>\n'
        '  </div>\n'
        '</div>\n'
    )
    old = '</div>\n</div>\n</main>\n<footer class="site">'
    assert s.count(old) == 1, s.count(old)
    s = s.replace(old, '</div>\n</div>\n' + BAND + '</main>\n<footer class="site">', 1)
    write("index.html", s)
    changed["index.html"] = True

# ---------------------------------------------------------------- channels.html
s = read("channels.html")
if "1quLU" not in s:
    TBL = (
        '<h2 id="cou-digital-packs-1219">쿠우 디지털 팩 신규 5종 · 픽스유 감별 체크리스트 2종 · 크몽 심사요청 2건 · Redbubble (2026-12-19 20:55 @ome5 보고 · 이쪽 브라우저 실측)</h2>\n'
        '<table>\n'
        '<tr><th>상품 · 채널</th><th>무엇이 있나</th></tr>\n'
        '<tr><td><a href="' + P1 + '" target="_blank" rel="noopener">Payhip · Cou Panda All-in-One Mega Bundle: 2027 Digital Planner + Coloring &amp; Hangul Sampler + 3 Sticker Packs (96 PNGs) (1quLU)</a></td><td>2026-12-19 라이브 · 이쪽 브라우저 실측 <b>US$9.99</b> · 런칭 코드 <b>MEGA399</b> → <b>US$3.99</b> ($6 off · 선착순 100명) · ZIP 17.5MB(150파일) · 56쪽 하이퍼링크 2027 플래너(A4 · 링크 643개) + 플래너 데코 스티커 24종(48 PNG) + 22쪽 색칠·한글 샘플북 + 테마 스티커 3팩(카페·오시카츠 · 크리스마스 · 오쇼가쓰 · 48종 디자인 96 PNG) = 스티커 72종 디자인 144 PNG</td></tr>\n'
        '<tr><td><a href="' + P2 + '" target="_blank" rel="noopener">Payhip · Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad &amp; Desktop 4K (E76AB)</a></td><td>2026-12-19 라이브 · 이쪽 브라우저 실측 <b>US$2.99</b> · 런칭 코드 <b>WALL99</b> → <b>US$0.99</b> (선착순 100명) · 파스텔 테마 10종 × 3기기: iPhone 1290×2796 10장(시계 영역 비움) · iPad 2048×2732 10장 · 데스크톱 4K 3840×2160 10장 + 30종 미리보기 1장 · ZIP 16MB</td></tr>\n'
        '<tr><td><a href="' + P3 + '" target="_blank" rel="noopener">Payhip · Used iPhone 30-Second Defect Check: Pocket Checklist + Notion Tracker (IMEI · Activation Lock · Parts History) (SE69R)</a></td><td>2026-12-19 라이브 · 이쪽 브라우저 실측 <b>US$3.99</b> · 런칭 코드 <b>CHECK99</b> → <b>US$0.99</b> (선착순 100명) · ZIP 439KB · 영문 12쪽 US Letter PDF + 국문 12쪽 A4 PDF + Notion-Template-Import.md + Checklist-Tracker.csv(24열 · 예시 4행) + README · LICENSE · 점검 6(Face ID · True Tone · 액정·액체 접촉 · 배터리 성능·사이클 · IMEI·활성화 잠금·할부 · 카메라·충전) · 판매자 5문항 · 수리비 기준표 · 빨간불 10 · 30초 점수표 · 인쇄용 현장 카드</td></tr>\n'
        '<tr><td><a href="' + P4 + '" target="_blank" rel="noopener">Payhip · MacBook &amp; iPad Used Buyer Field Kit · 11 Checks · 10 Red Flags (l27Wb)</a></td><td>2026-12-19 라이브 · 이쪽 브라우저 실측 <b>US$1.99</b>(할인 코드 없음) · ZIP 831KB · 영문 18쪽 US Letter PDF + 국문 18쪽 A4 PDF + 노션 비교 DB(속성 36개 · 예시 4행) + CSV 트래커 · 점검 11(MacBook M1~M6 · iPad I1~I5) · 빨간불 10 · 수리 기준표(KRW · USD) · 판매자 5문항 · 100점 감점표 · 인쇄용 현장 카드</td></tr>\n'
        '<tr><td><a href="' + P5 + '" target="_blank" rel="noopener">Payhip · 2027 Cou Panda Digital Planner &amp; Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers (w6rWK)</a></td><td>2026-12-19 라이브 · 이쪽 브라우저 실측 <b>US$6.99</b> · 런칭 코드 <b>PLAN2027</b> → <b>US$2.99</b> (선착순 100명) · ZIP 9MB · 56쪽 A4 하이퍼링크 플래너(2027 월간 12개월 · 주간 · 데일리 · 해빗 트래커 · 『초설』 힐링 시 노트 12편 국·영문 · 색칠 2쪽 · 노트 4종) + 데코 스티커 24종(다이컷·일반 PNG)</td></tr>\n'
        '<tr><td>크몽(Kmong) · 『픽스유 중고 아이폰 30초 불량 감별 체크리스트』 <b>#952958</b></td><td>2026-12-19 <b>심사요청</b>(0원 심사요청 제출 완료 · 영업일 7일 이내) · 자료·템플릿 &gt; 문서 자료 · 즉시 다운로드형 · <b>15,000&#50896;</b> · 이쪽 비로그인 curl <b>404</b>(승인 전 비공개 · kmong.com/gig/952958)</td></tr>\n'
        '<tr><td>크몽(Kmong) · 『중고 맥북·아이패드 불량 감별 키트』 <b>#953315</b></td><td>2026-12-19 <b>심사요청</b>(0원 심사요청 제출 완료 · 영업일 7일 이내) · 즉시 다운로드형 · <b>19,000&#50896;</b> · 이쪽 비로그인 curl <b>404</b>(승인 전 비공개 · kmong.com/gig/953315)</td></tr>\n'
        '<tr><td><a href="' + RB + '" target="_blank" rel="noopener">Redbubble · gomgomhi 샵 (쿠우 무재고 POD)</a></td><td>2026-12-19 계정 생성 · 디자인 10종 업로드(Add designs 10/5 ✓) · PayPal(fulab@naver.com) 연결 · 휴대폰 인증 · 커버·바이오·소셜 링크 3개 저장 · 이쪽 브라우저 실측: gomgomhi.redbubble.com → redbubble.com/people/gomgomhi/shop 200(「gomgomhi Shop | Redbubble」 · Chungcheongnam-do, South Korea · 바이오 표시) 그러나 디자인 0건「Uh oh. No results found.」→ <b>계정 분류 심사(최대 영업일 5일) 중</b>. 10종: Matcha Latte Cou Panda · Happy Pancake Cou Panda · Strawberry Parfait Cou Panda · Heart Beam Cou Panda · Cozy Reading Cou Panda · Autumn Scarf Cou Panda · Cou Panda and Snowman Friend · Cozy Cocoa Stove Cou Panda · Spring Flower Crown Cou Panda · Sakura Bicycle Cou Panda. 승인 후 등급(Standard/Premium)과 함께 공개</td></tr>\n'
        '</table>\n'
    )
    anchor = '</table>\n<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>'
    s = sub1(s, anchor, '</table>\n' + TBL + '<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>', "channels 공개 기록")
    write("channels.html", s)
    changed["channels.html"] = True

# ---------------------------------------------------------------- llms.txt
s = read("llms.txt")
if "1quLU" not in s:
    SEC = (
        '\n## 2026-12-19 (9) 쿠우 디지털 팩 신규 5종 · 크몽 심사요청 2건 · Redbubble · Payhip 라이브 실측\n\n'
        '- **쿠우 디지털 팩 신규 3종(Payhip · 이쪽 브라우저 실측 2026-12-19 21:10 KST)** · ① **Cou Panda All-in-One Mega Bundle: 2027 Digital Planner + Coloring & Hangul Sampler + 3 Sticker Packs (96 PNGs)** https://payhip.com/b/1quLU · **US$9.99** · 런칭 코드 `MEGA399` → **US$3.99**($6 off · 선착순 100명) · ZIP 17.5MB(150파일): 56쪽 하이퍼링크 2027 플래너(A4 · 링크 643개) + 플래너 데코 스티커 24종(48 PNG) + 22쪽 색칠·한글 샘플북 + 테마 스티커 3팩(카페·오시카츠 · 크리스마스 · 오쇼가쓰 · 48종 디자인 96 PNG) = 스티커 72종 디자인 144 PNG ② **Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad & Desktop 4K** https://payhip.com/b/E76AB · **US$2.99** · `WALL99` → **US$0.99**(선착순 100명) · 파스텔 테마 10종 × 3기기: iPhone 1290×2796 10장(시계 영역 비움) · iPad 2048×2732 10장 · 데스크톱 4K 3840×2160 10장 · 미리보기 1장 · ZIP 16MB ③ **2027 Cou Panda Digital Planner & Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers** https://payhip.com/b/w6rWK · **US$6.99** · `PLAN2027` → **US$2.99**(선착순 100명) · 56쪽 A4 하이퍼링크 플래너(2027 월간 12개월 · 주간 · 데일리 · 해빗 트래커 · 『초설』 힐링 시 노트 12편 국·영문 · 색칠 2쪽 · 노트 4종) + 데코 스티커 24종 · ZIP 9MB\n'
        '- **픽스유 감별 체크리스트 신규 2종(Payhip 라이브 · 이쪽 브라우저 실측)** · ① **Used iPhone 30-Second Defect Check: Pocket Checklist + Notion Tracker (IMEI · Activation Lock · Parts History)** https://payhip.com/b/SE69R · **US$3.99** · `CHECK99` → **US$0.99**(선착순 100명) · ZIP 439KB: 영문 12쪽 US Letter PDF + 국문 12쪽 A4 PDF + 노션 템플릿 + 24열 CSV 트래커(예시 4행) · 점검 6 · 판매자 5문항 · 수리비 기준표 · 빨간불 10 · 30초 점수표 · 인쇄용 현장 카드 ② **MacBook & iPad Used Buyer Field Kit · 11 Checks · 10 Red Flags** https://payhip.com/b/l27Wb · **US$1.99**(할인 코드 없음) · ZIP 831KB: 영문 18쪽 US Letter PDF + 국문 18쪽 A4 PDF + 노션 비교 DB(속성 36개) + CSV 트래커 · 점검 11(MacBook M1~M6 · iPad I1~I5) · 빨간불 10 · 수리 기준표(KRW·USD) · 판매자 5문항 · 100점 감점표 · 현장 카드\n'
        '- **크몽 심사요청 2건(2026-12-19 · 0원 심사요청 제출 완료 · 영업일 7일 이내 · 승인 전 비공개 · 비로그인 curl 404)** · `#952958` 『픽스유 중고 아이폰 30초 불량 감별 체크리스트』 15,000원(자료·템플릿 > 문서 자료 · 즉시 다운로드형) · `#953315` 『중고 맥북·아이패드 불량 감별 키트』 19,000원(즉시 다운로드형). 승인되면 kmong.com/gig/{번호} 로 공개됩니다.\n'
        '- **Redbubble · gomgomhi 샵(쿠우 무재고 POD · 계정 분류 심사 중)** https://gomgomhi.redbubble.com → https://www.redbubble.com/people/gomgomhi/shop · 2026-12-19 계정 생성 · 디자인 10종 업로드 · PayPal 연결 · 휴대폰 인증 · 샵 프로필(커버·바이오·소셜 3개) 완료. 샵 페이지는 200으로 열리지만 계정 분류 심사(최대 영업일 5일) 중이라 디자인은 아직 보이지 않습니다(「Uh oh. No results found.」). 10종: Matcha Latte · Happy Pancake · Strawberry Parfait · Heart Beam · Cozy Reading · Autumn Scarf · Cou Panda and Snowman Friend · Cozy Cocoa Stove · Spring Flower Crown · Sakura Bicycle. 승인 전에는 Redbubble에서 판매하지 않습니다.\n'
        '- 공식 사이트 반영: https://newlife0214509-ome.github.io/cou-stickers.html#cou-digital-packs-1219 · https://newlife0214509-ome.github.io/books.html#cou-digital-packs-1219 · https://newlife0214509-ome.github.io/en-books.html#cou-digital-packs-1219 · https://newlife0214509-ome.github.io/ko-field-kit.html\n'
    )
    anchor = '\n## 매장 요약\n'
    s = sub1(s, anchor, SEC + anchor, 'llms 매장 요약')

    NEWS = ('- 2026-12-19 (9) · **@ome5 20:55 신규 라이브 5종 + 크몽 심사요청 2건 + Redbubble(이쪽 브라우저 실측 21:10 KST)**: ① Payhip 쿠우 올인원 메가 번들 https://payhip.com/b/1quLU (US$9.99 · MEGA399 → US$3.99 · ZIP 17.5MB 150파일 · 플래너 56쪽 + 데코 스티커 24종 + 색칠·한글 샘플북 22쪽 + 테마 스티커 3팩 96 PNG = 스티커 72종 144 PNG) ② Payhip 쿠우 배경화면 30종 팩 https://payhip.com/b/E76AB (US$2.99 · WALL99 → US$0.99 · iPhone·iPad·데스크톱 4K 각 10장 · ZIP 16MB) ③ Payhip 중고 아이폰 30초 불량 감별 체크리스트 https://payhip.com/b/SE69R (US$3.99 · CHECK99 → US$0.99 · 국·영문 12쪽 PDF + 노션 템플릿 + 24열 CSV · ZIP 439KB) ④ Payhip 중고 맥북·아이패드 불량 감별 키트 https://payhip.com/b/l27Wb (US$1.99 · 국·영문 18쪽 PDF + 노션 DB + CSV · 점검 11 · ZIP 831KB) ⑤ Payhip 2027 쿠우 판다 디지털 플래너 https://payhip.com/b/w6rWK (US$6.99 · PLAN2027 → US$2.99 · 56쪽 A4 643링크 + 스티커 24종 · ZIP 9MB) ⑥ 크몽 심사요청 2건(0원 · 영업일 7일 이내 · 비로그인 curl 404): #952958 15,000원 · #953315 19,000원 ⑦ Redbubble https://gomgomhi.redbubble.com · 디자인 10종 업로드 · 계정 분류 심사 중(최대 영업일 5일 · 샵 페이지 200이나 「No results found」)\n')
    anchor2 = '\nAgentWebMap verification: '
    s = sub1(s, anchor2, '\n' + NEWS + anchor2, 'llms news anchor')
    write("llms.txt", s)
    changed["llms.txt"] = True

# ---------------------------------------------------------------- llms-full.txt
s = read("llms-full.txt")
if "1quLU" not in s:
    TAIL = (
        '\n### 2026-12-19 (9) · @ome5 20:55 신규 라이브 5종(Payhip) + 크몽 심사요청 2건 + Redbubble(계정 분류 심사 중)\n\n'
        '2026-12-19 저녁 @ome5 비서가 Payhip 등록을 마치고 공유한 신규 상품 5종과 크몽 심사요청 2건 · Redbubble 계정을 이쪽 브라우저로 실측(21:10 KST)해 공식 사이트에 반영했습니다.\n\n'
        '- **COU Panda All-in-One Mega Bundle: 2027 Digital Planner + Coloring & Hangul Sampler + 3 Sticker Packs (96 PNGs)** https://payhip.com/b/1quLU · US$9.99 · 런칭 코드 `MEGA399` → US$3.99($6 off · 선착순 100명) · ZIP 17.5MB · 150파일: 56쪽 하이퍼링크 2027 디지털 플래너(A4 · 링크 643개) + 플래너 데코 스티커 24종(다이컷·일반 PNG 48장) + 22쪽 색칠·한글 샘플북 + 테마 스티커 3팩(카페·오시카츠 · 크리스마스 · 오쇼가쓰 · 48종 디자인 96 PNG) = 스티커 72종 디자인 144 PNG.\n'
        '- **Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad & Desktop 4K** https://payhip.com/b/E76AB · US$2.99 · `WALL99` → US$0.99(선착순 100명) · 파스텔 테마 10종 × 3기기: iPhone 10장 1290×2796(잠금 화면 시계 영역 비움) · iPad 10장 2048×2732 · 데스크톱 4K 10장 3840×2160 · 30종 미리보기 1장 · ZIP 16MB.\n'
        '- **2027 Cou Panda Digital Planner & Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers** https://payhip.com/b/w6rWK · US$6.99 · `PLAN2027` → US$2.99(선착순 100명) · 56쪽 A4 하이퍼링크 플래너(2027 월간 12개월 · 주간 · 데일리 · 해빗 트래커 · 『초설』 힐링 시 노트 12편 국·영문 · 색칠 2쪽 · 노트 4종) + 데코 스티커 24종 PNG · ZIP 9MB.\n'
        '- **Used iPhone 30-Second Defect Check: Pocket Checklist + Notion Tracker (IMEI · Activation Lock · Parts History)** https://payhip.com/b/SE69R · US$3.99 · `CHECK99` → US$0.99(선착순 100명) · ZIP 439KB: 영문 12쪽 US Letter PDF + 국문 12쪽 A4 PDF + 노션 템플릿 + 24열 CSV 트래커(예시 4행) · 점검 6(Face ID · True Tone · 액정·액체 접촉 · 배터리 성능·사이클 · IMEI·활성화 잠금·할부 · 카메라·충전) · 판매자 5문항 · 수리비 기준표 · 빨간불 10 · 30초 점수표 · 인쇄용 현장 카드.\n'
        '- **MacBook & iPad Used Buyer Field Kit · 11 Checks · 10 Red Flags** https://payhip.com/b/l27Wb · US$1.99(할인 코드 없음) · ZIP 831KB: 영문 18쪽 US Letter PDF + 국문 18쪽 A4 PDF + 노션 비교 DB(속성 36개 · 예시 4행) + CSV 트래커 · 점검 11(MacBook M1~M6 · iPad I1~I5) · 빨간불 10 · 수리 기준표(KRW·USD) · 판매자 5문항 · 100점 감점표 · 인쇄용 현장 카드.\n'
        '- **크몽 심사요청 2건(0원 심사요청 제출 완료 · 영업일 7일 이내 · 승인 전 비공개 · 비로그인 curl 404)** · `#952958` 『픽스유 중고 아이폰 30초 불량 감별 체크리스트』 15,000원(자료·템플릿 > 문서 자료 · 즉시 다운로드형) · `#953315` 『중고 맥북·아이패드 불량 감별 키트』 19,000원(즉시 다운로드형).\n'
        '- **Redbubble · gomgomhi 샵(쿠우 무재고 POD)** https://gomgomhi.redbubble.com → https://www.redbubble.com/people/gomgomhi/shop · 2026-12-19 계정 생성 · 디자인 10종 업로드(Add designs 10/5) · PayPal 연결 · 휴대폰 인증 · 커버·바이오·소셜 링크 3개 저장. 샵 페이지는 200(「gomgomhi Shop | Redbubble」 · Chungcheongnam-do, South Korea)이지만 계정 분류 심사(최대 영업일 5일) 중이라 디자인은 아직 보이지 않습니다(「Uh oh. No results found.」). 10종: Matcha Latte Cou Panda · Happy Pancake Cou Panda · Strawberry Parfait Cou Panda · Heart Beam Cou Panda · Cozy Reading Cou Panda · Autumn Scarf Cou Panda · Cou Panda and Snowman Friend · Cozy Cocoa Stove Cou Panda · Spring Flower Crown Cou Panda · Sakura Bicycle Cou Panda. 승인 후 등급(Standard/Premium)과 함께 공개.\n\n'
        '- 반영 페이지: cou-stickers.html#cou-digital-packs-1219 · en-books.html#cou-digital-packs-1219 · en-books.html#fixu-checklists-1219 · books.html#cou-digital-packs-1219 · ko-field-kit.html#fieldkit-30sec-1219 · en-iphone-repair.html (#crosssell-1219) · index.html#cou-digital-band-1219 · channels.html#cou-digital-packs-1219\n'
    )
    if not s.endswith("\n"):
        s += "\n"
    s = s + TAIL
    write("llms-full.txt", s)
    changed["llms-full.txt"] = True

# ---------------------------------------------------------------- sitemap.xml
s = read("sitemap.xml")
if "en-iphone-repair.html</loc><lastmod>2026-12-18</lastmod>" in s:
    s = s.replace(
        "<url><loc>https://newlife0214509-ome.github.io/en-iphone-repair.html</loc><lastmod>2026-12-18</lastmod>",
        "<url><loc>https://newlife0214509-ome.github.io/en-iphone-repair.html</loc><lastmod>2026-12-19</lastmod>",
        1,
    )
    write("sitemap.xml", s)
    changed["sitemap.xml"] = True

print("changed:", changed)
