# -*- coding: utf-8 -*-
"""2026-12-19 23:16 @ome5 보고 · 야간 S·A·B 실유입 집중 배포 7건 반영 (멱등).

7건(이쪽 비로그인 curl 2026-12-19 23:17~23:25 KST 전부 200 재확인):
1) Pinterest 핀 286823070015436159 · 맥북·아이패드 키트(l27Wb)   https://www.pinterest.com/pin/286823070015436159/
2) Pinterest 핀 286823070015436179 · 쿠우 올인원 메가 번들(1quLU) https://www.pinterest.com/pin/286823070015436179/
3) Pinterest 핀 286823070015436209 · 쿠우 배경화면 30종(E76AB)     https://www.pinterest.com/pin/286823070015436209/
4) Pinterest 핀 286823070015436241 · 초설 OST 상업용 BGM(RKDTX)   https://www.pinterest.com/pin/286823070015436241/
5) note.com 제7기사(일본어) https://note.com/gomgomhi/n/n00d44e4e90a9
6) dev.to 「Activation Lock · MDM · stain gate ...」 1em6
7) dev.to 「Fifteen years in phone distribution ...」 2bf6

- channels.html: #sab-night-1219-2316 절(표 4행: Pinterest 4핀 묶음 1행 + note.com 1행 + dev.to 2행)
- cou-stickers.html: #cou-pins-1219-2316 문단(핀 2개 + note.com 제7기사)
- ko-field-kit.html: 「같은 지식의 다른 쪽」 문단에 맥북 핀·dev.to 2편 문장 추가
- en-field-kit.html: 「More from the same shop」 문단에 dev.to 2편 · 핀 문장 추가
- en-iphone-repair.html: #crosssell-1219 끝에 dev.to 2편 문장 추가
- book-choseol.html / en-choseol.html: #ost-bgm-1219 문단(초설 OST Commercial Creator BGM Pack RKDTX + 핀)
- llms.txt: 절 신설 + 뉴스 `- 2026-12-19 (10)`
- llms-full.txt: `### 2026-12-19 (10)` 절
- sitemap.xml: book-choseol.html · en-choseol.html lastmod 2026-12-18 → 2026-12-19
"""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}
warn = []


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)


def sub1(s, old, new, label):
    n = s.count(old)
    assert n == 1, "%s: anchor count %d" % (label, n)
    return s.replace(old, new, 1)


PIN_KIT = "https://www.pinterest.com/pin/286823070015436159/"
PIN_MEGA = "https://www.pinterest.com/pin/286823070015436179/"
PIN_WALL = "https://www.pinterest.com/pin/286823070015436209/"
PIN_BGM = "https://www.pinterest.com/pin/286823070015436241/"
BOARD_USED = "https://www.pinterest.com/myeongeuno/used-iphone-buying-tips/"
BOARD_COU = "https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/"
BOARD_POEM = "https://www.pinterest.com/myeongeuno/korean-poetry-books/"
NOTE7 = "https://note.com/gomgomhi/n/n00d44e4e90a9"
DEV_MAC = "https://dev.to/gomgomhi/activation-lock-mdm-stain-gate-the-30-second-check-before-you-buy-a-used-macbook-or-ipad-1em6"
DEV_B2B = "https://dev.to/gomgomhi/fifteen-years-in-phone-distribution-the-bulk-used-phone-intake-standard-at-a-cheonan-and-asan-2bf6"
PAY_KIT = "https://payhip.com/b/l27Wb"
PAY_MEGA = "https://payhip.com/b/1quLU"
PAY_WALL = "https://payhip.com/b/E76AB"
PAY_BGM = "https://payhip.com/b/RKDTX"

# ================================================================ channels.html
s = read("channels.html")
if "286823070015436159" not in s:
    PINS_ROW = (
        '<tr><td>Pinterest <span class="mono">@myeongeuno</span> 4핀 (2026-12-19 23:16 @ome5 보고 · 이쪽 비로그인 curl <b>200</b>) · '
        '<a href="' + PIN_KIT + '" target="_blank" rel="noopener">맥북·아이패드 키트 핀 286823070015436159</a> · '
        '<a href="' + PIN_MEGA + '" target="_blank" rel="noopener">쿠우 올인원 메가 번들 핀 286823070015436179</a> · '
        '<a href="' + PIN_WALL + '" target="_blank" rel="noopener">쿠우 배경화면 30종 핀 286823070015436209</a> · '
        '<a href="' + PIN_BGM + '" target="_blank" rel="noopener">초설 OST 상업용 BGM 핀 286823070015436241</a></td>'
        '<td>① <b>맥북·아이패드 키트</b> 286823070015436159 (200 · 1,391,857B) · 보드 '
        '<a href="' + BOARD_USED + '" target="_blank" rel="noopener">「Used iPhone buying tips」</a> · '
        '제목 「The 30-second check before you buy a used MacBook or iPad: Activation Lock · MDM · stain gate」 · '
        '링크 → <span class="mono">payhip.com/b/l27Wb?utm_source=pinterest&amp;utm_medium=pin&amp;utm_campaign=macbookkit199</span> '
        '(11 checks · 10 red flags · 18-page PDF EN·KR · Notion tracker and CSV · US$1.99 · 코드 없음) '
        '② <b>쿠우 올인원 메가 번들</b> 286823070015436179 (200 · 1,395,042B) · 보드 '
        '<a href="' + BOARD_COU + '" target="_blank" rel="noopener">「Cou Panda Digital Stickers」</a> · '
        '제목 「Cou Panda All-in-One Mega Bundle: 2027 Digital Planner Coloring &amp; Hangul Sampler 3 Sticker Packs (96 PNGs)」 · '
        '링크 → <span class="mono">payhip.com/b/1quLU?utm_source=pinterest&amp;utm_medium=pin&amp;utm_campaign=mega399</span> '
        '(US$9.99 · 코드 <b>MEGA399</b> → US$3.99) '
        '③ <b>쿠우 배경화면 30종</b> 286823070015436209 (200 · 1,359,883B) · 같은 보드 · '
        '제목 「Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad &amp; Desktop 4K」 · '
        '링크 → <span class="mono">payhip.com/b/E76AB?utm_source=pinterest&amp;utm_medium=pin&amp;utm_campaign=wall99</span> '
        '(US$2.99 · 코드 <b>WALL99</b> → US$0.99 · 선착순 100명) '
        '④ <b>초설 OST 상업용 BGM</b> 286823070015436241 (200 · 1,392,465B) · 보드 '
        '<a href="' + BOARD_POEM + '" target="_blank" rel="noopener">「Korean Poetry Books」</a> · '
        '제목 「Commercial BGM for YouTube and Reels: 9 cinematic Korean ballads · US$4.99 with code BGM499」 · '
        '링크 → <span class="mono">payhip.com/b/RKDTX?utm_source=pinterest&amp;utm_medium=pin&amp;utm_campaign=bgm499</span> '
        '(9곡 · 31:59 · MP3 320 kbps · 정가 US$9.99 · 코드 <b>BGM499</b> → US$4.99 · 상업용 라이선스 · 이쪽 브라우저 실측 200 '
        '「Choseol OST: Commercial Creator BGM Pack (9 Tracks · Royalty-Free License)」)</td></tr>\n'
    )
    NOTE_ROW = (
        '<tr><td><a href="' + NOTE7 + '" target="_blank" rel="noopener">note.com 제7기사 · '
        'クウの2027年手帳ができました。56ページのデジタルプランナーと壁紙30枚・オールインワンセットの使い方｜ゴムゴムヒ（オ・ミョンウン）</a></td>'
        '<td>2026-12-19 21:13:37 발행 · 23:16 @ome5 보고 · 이쪽 비로그인 curl <b>200 · 249,125B</b> · '
        '일본어로 쿠우 2027 디지털 플래너(56쪽) · 올인원 메가 번들 · 배경화면 30종을 소개. '
        '키워드 手帳 · iPad · 壁紙 · パンダ · goodnotes · デジタルプランナー. 본문 링크 → '
        '<span class="mono">payhip.com/b/w6rWK</span> · <span class="mono">payhip.com/b/1quLU</span> · '
        '<span class="mono">payhip.com/b/E76AB</span> · '
        '<span class="mono">cou-stickers.html?utm_source=note&amp;utm_medium=article&amp;utm_campaign=plan2027</span></td></tr>\n'
    )
    DEV_MAC_ROW = (
        '<tr><td><a href="' + DEV_MAC + '" target="_blank" rel="noopener">DEV Community (gomgomhi) · '
        '「Activation Lock · MDM · stain gate: the 30-second check before you buy a used MacBook or iPad」</a></td>'
        '<td>2026-12-19 21:16:50 KST 발행(12:16:50Z) · 23:16 @ome5 보고 · 이쪽 비로그인 curl <b>200 · 85,930B</b> · '
        '태그 ipad · security · hardware · tutorial · 중고 맥북·아이패드 30초 점검(Hello 화면 활성화 잠금 · '
        '설정 &gt; 일반 &gt; 기기 관리 MDM 프로필 · 스테인 게이트 · 플렉스게이트)과 11점검 · 빨간불 10 · 100점 감점표. '
        '본문 링크 → <span class="mono">payhip.com/b/l27Wb</span>(US$1.99) · '
        '<span class="mono">payhip.com/b/SE69R</span>(CHECK99 US$0.99) · '
        '<span class="mono">payhip.com/b/8enUt</span>(US$0.99) · 공식 사이트</td></tr>\n'
    )
    DEV_B2B_ROW = (
        '<tr><td><a href="' + DEV_B2B + '" target="_blank" rel="noopener">DEV Community (gomgomhi) · '
        '「Fifteen years in phone distribution: the bulk used-phone intake standard at a Cheonan and Asan repair counter」</a></td>'
        '<td>2026-12-19 21:19:21 KST 발행(12:19:21Z) · 23:16 @ome5 보고 · 이쪽 비로그인 curl <b>200 · 84,906B</b> · '
        '태그 iphone · hardware · startup · buildinpublic · 15년 휴대폰 유통 경험을 바탕으로 한 B2B 대량 매입 검수 6단계'
        '(신원 · 잠금 상태 · 배터리·부품 이력 · 화면 · 물·충격 · 생체인식·무선)와 전국 택배수리 안내'
        '(010-8222-8289 · 모델·증상 먼저 연락 · 수리 전 초기화하지 않음 · 일반 부품 2주 · 메인보드 1개월 보증). '
        '본문 링크 → <span class="mono">payhip.com/b/SE69R</span> · <span class="mono">payhip.com/b/8enUt</span> · '
        '<span class="mono">payhip.com/b/l27Wb</span> · 공식 사이트</td></tr>\n'
    )
    SEC = (
        '<h2 id="sab-night-1219-2316">야간 S·A·B 실유입 집중 배포 7건 · Pinterest 4핀 · note.com 제7기사 · dev.to 2편 '
        '(2026-12-19 23:16 @ome5 보고 · 이쪽 curl 실측)</h2>\n<table>\n'
        '<tr><th>채널</th><th>무엇이 있나</th></tr>\n'
        + PINS_ROW + NOTE_ROW + DEV_MAC_ROW + DEV_B2B_ROW +
        '</table>\n'
    )
    anchor = '</table>\n<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>'
    s = sub1(s, anchor, '</table>\n' + SEC + '<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>', "channels 공개 기록")
    write("channels.html", s)
    changed["channels.html"] = 1
else:
    warn.append("channels already has night 7")

# ================================================================ cou-stickers.html
s = read("cou-stickers.html")
if "286823070015436179" not in s:
    P = (
        '\n<p class="note" id="cou-pins-1219-2316" style="margin-top:12px"><b>Two new pins and a Japanese write-up (19 December 2026)</b> · '
        'two pins on the <a href="' + BOARD_COU + '" target="_blank" rel="noopener">Cou Panda Digital Stickers</a> board link straight to the digital packs above: '
        '<a href="' + PIN_MEGA + '" target="_blank" rel="noopener">“Cou Panda All-in-One Mega Bundle: 2027 Digital Planner Coloring &amp; Hangul Sampler 3 Sticker Packs (96 PNGs)”</a> '
        '(US$9.99 · code <b>MEGA399</b> → US$3.99) and '
        '<a href="' + PIN_WALL + '" target="_blank" rel="noopener">“Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad &amp; Desktop 4K”</a> '
        '(US$2.99 · code <b>WALL99</b> → US$0.99). '
        'A Japanese walkthrough of the 2027 planner, the Mega Bundle and the wallpaper pack is on note.com: '
        '<a href="' + NOTE7 + '" target="_blank" rel="noopener">クウの2027年手帳ができました。56ページのデジタルプランナーと壁紙30枚・オールインワンセットの使い方</a> '
        '(19 December 2026, 21:13 KST).</p>\n'
    )
    anchor = 'The ten designs will be linked here once the shop opens.</p>'
    s = sub1(s, anchor, anchor + P, "cou-stickers redbubble para")
    write("cou-stickers.html", s)
    changed["cou-stickers.html"] = 1
else:
    warn.append("cou-stickers already has night pins")

# ================================================================ ko-field-kit.html
s = read("ko-field-kit.html")
if "286823070015436159" not in s:
    anchor = '모든 책과 판매처는 <a href="/books.html">책 목록</a>에 모았습니다.</p>'
    ADD = (
        '모든 책과 판매처는 <a href="/books.html">책 목록</a>에 모았습니다. '
        '중고 맥북·아이패드로 눈을 돌리면 <a href="' + PIN_KIT + '" target="_blank" rel="noopener">Pinterest 핀 '
        '「The 30-second check before you buy a used MacBook or iPad: Activation Lock · MDM · stain gate」</a>와 영문 '
        '<a href="' + DEV_MAC + '" target="_blank" rel="noopener">dev.to 「Activation Lock · MDM · stain gate」</a> 글에 '
        '11점검과 빨간불 10을 정리했습니다. 15년 휴대폰 유통 경험으로 쓴 B2B 대량 검수 6단계와 전국 택배수리 안내는 '
        '<a href="' + DEV_B2B + '" target="_blank" rel="noopener">dev.to 「Fifteen years in phone distribution」</a> 글에 있습니다.</p>'
    )
    s = sub1(s, anchor, ADD, "ko-field-kit 같은 지식")
    write("ko-field-kit.html", s)
    changed["ko-field-kit.html"] = 1
else:
    warn.append("ko-field-kit already has night pins")

# ================================================================ en-field-kit.html
s = read("en-field-kit.html")
if "286823070015436159" not in s:
    anchor = 'Everything by this author, with store links and prices, is on <a href="/en-books.html">the book list</a>.</p>'
    ADD = (
        'Everything by this author, with store links and prices, is on <a href="/en-books.html">the book list</a>. '
        'Two more English write-ups went up on DEV Community on 19 December 2026: '
        '<a href="' + DEV_MAC + '" target="_blank" rel="noopener">Activation Lock · MDM · stain gate: the 30-second check before you buy a used MacBook or iPad</a> '
        '(with its <a href="' + PIN_KIT + '" target="_blank" rel="noopener">Pinterest pin</a>) and '
        '<a href="' + DEV_B2B + '" target="_blank" rel="noopener">Fifteen years in phone distribution: the bulk used-phone intake standard at a Cheonan and Asan repair counter</a>, '
        'which sets out the six-step batch intake standard we use at the bench and how mail-in repair from anywhere in Korea works.</p>'
    )
    s = sub1(s, anchor, ADD, "en-field-kit More from the same shop")
    write("en-field-kit.html", s)
    changed["en-field-kit.html"] = 1
else:
    warn.append("en-field-kit already has night pins")

# ================================================================ en-iphone-repair.html
s = read("en-iphone-repair.html")
if "fifteen-years-in-phone-distribution" not in s:
    anchor = '(11 checks · 10 red flags · 18-page PDF in English and Korean), US$1.99.</div>'
    ADD = (
        '(11 checks · 10 red flags · 18-page PDF in English and Korean), US$1.99. '
        'New on DEV Community (19 December 2026): '
        '<a href="' + DEV_MAC + '" target="_blank" rel="noopener">Activation Lock · MDM · stain gate: the 30-second check before you buy a used MacBook or iPad</a> '
        'and <a href="' + DEV_B2B + '" target="_blank" rel="noopener">Fifteen years in phone distribution: the bulk used-phone intake standard at a Cheonan and Asan repair counter</a> '
        '(batch intake for dealers and mail-in repair from anywhere in Korea: call or text 010-8222-8289 with the model and symptom first).</div>'
    )
    s = sub1(s, anchor, ADD, "en-iphone-repair crosssell")
    write("en-iphone-repair.html", s)
    changed["en-iphone-repair.html"] = 1
else:
    warn.append("en-iphone-repair already has night pins")

# ================================================================ book-choseol.html
s = read("book-choseol.html")
if "ost-bgm-1219" not in s:
    anchor = '곰곰히 1집 재생목록</a>\n  </div>'
    ADD = (
        '곰곰히 1집 재생목록</a>\n  </div>\n'
        '  <p class="note" id="ost-bgm-1219" style="margin-top:12px"><b>『초설 OST: Commercial Creator BGM Pack』</b> · '
        '같은 9곡(31:59 · MP3 320 kbps)을 유튜브 영상·쇼츠·틱톡·인스타그램 릴스·팟캐스트·상업 영상 배경음악으로 쓸 수 있는 상업용 라이선스 팩입니다. '
        'Payhip <a href="' + PAY_BGM + '" target="_blank" rel="noopener">payhip.com/b/RKDTX</a> · 정가 US$9.99 · 런칭 코드 <b>BGM499</b> → '
        '<b>US$4.99</b>(선착순 100명) · ZIP 3개 파트(20MB · 23MB · 24MB) · LICENSE.pdf(영문 본문 + 국문 요약) · LICENSE.txt · README.txt · '
        '수익화 허용 · 무제한 영상 · 영구 · 출처 표기 불필요. 1인 크리에이터 또는 소상공인 1개 사업자 기준이며 재판매·재배포·스트리밍 재등록·Content ID 등록은 금지입니다. '
        'Pinterest 핀 <a href="' + PIN_BGM + '" target="_blank" rel="noopener">「Commercial BGM for YouTube and Reels: 9 cinematic Korean ballads · US$4.99 with code BGM499」</a>'
        '(보드 Korean Poetry Books). 2026-12-19 이쪽 브라우저 실측 기준입니다.</p>'
    )
    s = sub1(s, anchor, ADD, "book-choseol ost btnrow")
    write("book-choseol.html", s)
    changed["book-choseol.html"] = 1
else:
    warn.append("book-choseol already has ost-bgm")

# ================================================================ en-choseol.html
s = read("en-choseol.html")
if "ost-bgm-1219" not in s:
    anchor = 'Gomgomhi Album 1 playlist</a>\n  </div>'
    ADD = (
        'Gomgomhi Album 1 playlist</a>\n  </div>\n'
        '  <p class="note" id="ost-bgm-1219" style="margin-top:12px"><b>Choseol OST: Commercial Creator BGM Pack</b> · '
        'the same nine tracks (31:59 · MP3 320 kbps) with a Commercial Creator License for YouTube videos and Shorts · TikTok · Instagram Reels · podcasts and client work '
        '(monetization allowed · unlimited videos · perpetual · no attribution required). '
        'Payhip <a href="' + PAY_BGM + '" target="_blank" rel="noopener">payhip.com/b/RKDTX</a> · list US$9.99 · launch code <b>BGM499</b> → '
        '<b>US$4.99</b> (first 100 orders) · download is three ZIP parts · LICENSE.pdf (English text and Korean summary) · LICENSE.txt · README.txt. '
        'One purchase covers one creator or one small business; resale · redistribution · streaming re-upload and Content ID registration are not allowed. '
        '<a href="' + PIN_BGM + '" target="_blank" rel="noopener">Pinterest pin</a> (board Korean Poetry Books). Checked 19 December 2026.</p>'
    )
    s = sub1(s, anchor, ADD, "en-choseol ost btnrow")
    write("en-choseol.html", s)
    changed["en-choseol.html"] = 1
else:
    warn.append("en-choseol already has ost-bgm")

# ================================================================ llms.txt
s = read("llms.txt")
if "286823070015436159" not in s:
    SEC = (
        '\n## 2026-12-19 (10) 야간 S·A·B 실유입 집중 배포 7건 · Pinterest 4핀 · note.com 제7기사 · dev.to 2편\n\n'
        '- **Pinterest 4핀(@myeongeuno · 2026-12-19 23:16 @ome5 보고 · 이쪽 비로그인 curl 200)** · '
        '① 맥북·아이패드 키트 핀 https://www.pinterest.com/pin/286823070015436159/ · 보드 「Used iPhone buying tips」 · '
        '제목 「The 30-second check before you buy a used MacBook or iPad: Activation Lock · MDM · stain gate」 · '
        '링크 → https://payhip.com/b/l27Wb (11 checks · 10 red flags · 18-page PDF EN·KR · US$1.99 · 코드 없음 · 1,391,857B) '
        '② 쿠우 올인원 메가 번들 핀 https://www.pinterest.com/pin/286823070015436179/ · 보드 「Cou Panda Digital Stickers」 · '
        '링크 → https://payhip.com/b/1quLU (US$9.99 · MEGA399 → US$3.99 · 1,395,042B) '
        '③ 쿠우 배경화면 30종 핀 https://www.pinterest.com/pin/286823070015436209/ · 같은 보드 · '
        '링크 → https://payhip.com/b/E76AB (US$2.99 · WALL99 → US$0.99 · 1,359,883B) '
        '④ 초설 OST 상업용 BGM 핀 https://www.pinterest.com/pin/286823070015436241/ · 보드 「Korean Poetry Books」 · '
        '제목 「Commercial BGM for YouTube and Reels: 9 cinematic Korean ballads · US$4.99 with code BGM499」 · '
        '링크 → https://payhip.com/b/RKDTX (9곡 · 31:59 · MP3 320 kbps · 정가 US$9.99 · BGM499 → US$4.99 · 상업용 라이선스 · 1,392,465B)\n'
        '- **note.com 제7기사(일본어 · 2026-12-19 21:13:37 발행 · 이쪽 비로그인 curl 200 · 249,125B)** '
        'https://note.com/gomgomhi/n/n00d44e4e90a9 「クウの2027年手帳ができました。56ページのデジタルプランナーと壁紙30枚・オールインワンセットの使い方」 · '
        '2027 플래너(w6rWK) · 올인원 메가 번들(1quLU) · 배경화면 30종(E76AB) 소개. '
        '본문 링크 → https://payhip.com/b/w6rWK · https://payhip.com/b/1quLU · https://payhip.com/b/E76AB · https://newlife0214509-ome.github.io/cou-stickers.html\n'
        '- **dev.to 2편(계정 gomgomhi · 이쪽 비로그인 curl 200)** · '
        '① 맥북·아이패드 Activation Lock·MDM·스테인게이트 「Activation Lock · MDM · stain gate: the 30-second check before you buy a used MacBook or iPad」 '
        'https://dev.to/gomgomhi/activation-lock-mdm-stain-gate-the-30-second-check-before-you-buy-a-used-macbook-or-ipad-1em6 '
        '(2026-12-19 21:16:50 KST · 85,930B · 태그 ipad · security · hardware · tutorial · 링크 → l27Wb · SE69R · 8enUt · 공식 사이트) '
        '② 15년 유통 경험 B2B 대량 검수 6단계 + 전국 택배수리 「Fifteen years in phone distribution: the bulk used-phone intake standard at a Cheonan and Asan repair counter」 '
        'https://dev.to/gomgomhi/fifteen-years-in-phone-distribution-the-bulk-used-phone-intake-standard-at-a-cheonan-and-asan-2bf6 '
        '(2026-12-19 21:19:21 KST · 84,906B · 태그 iphone · hardware · startup · buildinpublic · 링크 → SE69R · 8enUt · l27Wb · 공식 사이트)\n'
        '- 공식 사이트 반영: https://newlife0214509-ome.github.io/channels.html#sab-night-1219-2316 · '
        'https://newlife0214509-ome.github.io/cou-stickers.html#cou-pins-1219-2316 · https://newlife0214509-ome.github.io/ko-field-kit.html · '
        'https://newlife0214509-ome.github.io/en-field-kit.html · https://newlife0214509-ome.github.io/en-iphone-repair.html · '
        'https://newlife0214509-ome.github.io/book-choseol.html#ost-bgm-1219 · https://newlife0214509-ome.github.io/en-choseol.html#ost-bgm-1219\n'
    )
    anchor = '\n## 매장 요약\n'
    s = sub1(s, anchor, SEC + anchor, 'llms 매장 요약')

    NEWS = (
        '- 2026-12-19 (10) · **@ome5 23:16 야간 S·A·B 7건(이쪽 curl 실측 23:17~23:25 KST)**: '
        'Pinterest 4핀(① l27Wb 맥북·아이패드 키트 pin/286823070015436159 → payhip.com/b/l27Wb US$1.99 · '
        '② 1quLU 쿠우 올인원 메가 번들 pin/286823070015436179 → payhip.com/b/1quLU US$9.99 · MEGA399 US$3.99 · '
        '③ E76AB 배경화면 30종 pin/286823070015436209 → payhip.com/b/E76AB US$2.99 · WALL99 US$0.99 · '
        '④ RKDTX 초설 OST 상업용 BGM pin/286823070015436241 → payhip.com/b/RKDTX US$9.99 · BGM499 US$4.99) + '
        'note.com 제7기사 https://note.com/gomgomhi/n/n00d44e4e90a9 (일본어 · 2027 플래너 · 메가 번들 · 배경화면 30종 · 21:13 발행) + '
        'dev.to 2편 https://dev.to/gomgomhi/activation-lock-mdm-stain-gate-the-30-second-check-before-you-buy-a-used-macbook-or-ipad-1em6 · '
        'https://dev.to/gomgomhi/fifteen-years-in-phone-distribution-the-bulk-used-phone-intake-standard-at-a-cheonan-and-asan-2bf6 '
        '(15년 유통 B2B 대량 검수 6단계 · 전국 택배수리)\n'
    )
    anchor2 = '\nAgentWebMap verification: '
    s = sub1(s, anchor2, '\n' + NEWS + anchor2, 'llms news anchor')
    write("llms.txt", s)
    changed["llms.txt"] = 1
else:
    warn.append("llms already has night 7")

# ================================================================ llms-full.txt
s = read("llms-full.txt")
if "286823070015436159" not in s:
    TAIL = (
        '\n### 2026-12-19 (10) · @ome5 23:16 야간 S·A·B 실유입 집중 배포 7건 · Pinterest 4핀 · note.com 제7기사 · dev.to 2편\n\n'
        '2026-12-19 23:16 @ome5 비서가 전한 야간 S·A·B 실유입 집중 배포 7건을 이쪽 비로그인 curl로 전부 200 재확인하고 공식 사이트에 반영했습니다.\n\n'
        '- **Pinterest 4핀(@myeongeuno)** · ① 맥북·아이패드 키트 핀 https://www.pinterest.com/pin/286823070015436159/ · 보드 「Used iPhone buying tips」 · '
        '제목 「The 30-second check before you buy a used MacBook or iPad: Activation Lock · MDM · stain gate」 · '
        '링크 → https://payhip.com/b/l27Wb?utm_source=pinterest&utm_medium=pin&utm_campaign=macbookkit199 (11 checks · 10 red flags · 18-page PDF EN·KR · Notion tracker and CSV · US$1.99 · 코드 없음 · 1,391,857B) '
        '② 쿠우 올인원 메가 번들 핀 https://www.pinterest.com/pin/286823070015436179/ · 보드 「Cou Panda Digital Stickers」 · '
        '제목 「Cou Panda All-in-One Mega Bundle: 2027 Digital Planner Coloring & Hangul Sampler 3 Sticker Packs (96 PNGs)」 · '
        '링크 → https://payhip.com/b/1quLU?utm_source=pinterest&utm_medium=pin&utm_campaign=mega399 (US$9.99 · 코드 MEGA399 → US$3.99 · 1,395,042B) '
        '③ 쿠우 배경화면 30종 핀 https://www.pinterest.com/pin/286823070015436209/ · 같은 보드 · '
        '제목 「Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad & Desktop 4K」 · '
        '링크 → https://payhip.com/b/E76AB?utm_source=pinterest&utm_medium=pin&utm_campaign=wall99 (US$2.99 · 코드 WALL99 → US$0.99 · 선착순 100명 · 1,359,883B) '
        '④ 초설 OST 상업용 BGM 핀 https://www.pinterest.com/pin/286823070015436241/ · 보드 「Korean Poetry Books」 · '
        '제목 「Commercial BGM for YouTube and Reels: 9 cinematic Korean ballads · US$4.99 with code BGM499」 · '
        '링크 → https://payhip.com/b/RKDTX?utm_source=pinterest&utm_medium=pin&utm_campaign=bgm499 (9곡 · 31:59 · MP3 320 kbps · 정가 US$9.99 · 코드 BGM499 → US$4.99 · 상업용 라이선스 · 1,392,465B · 이쪽 브라우저 실측 「Choseol OST: Commercial Creator BGM Pack (9 Tracks · Royalty-Free License)」)\n'
        '- **note.com 제7기사(일본어 · 2026-12-19 21:13:37 발행 · 이쪽 비로그인 curl 200 · 249,125B)** https://note.com/gomgomhi/n/n00d44e4e90a9 '
        '「クウの2027年手帳ができました。56ページのデジタルプランナーと壁紙30枚・オールインワンセットの使い方」 · '
        '2027 쿠우 디지털 플래너(56쪽 · w6rWK) · 올인원 메가 번들(1quLU) · 배경화면 30종(E76AB)을 소개. '
        '키워드 手帳 · iPad · 壁紙 · パンダ · goodnotes · デジタルプランナー. 본문 링크 → https://payhip.com/b/w6rWK · https://payhip.com/b/1quLU · https://payhip.com/b/E76AB · cou-stickers.html (UTM note/plan2027)\n'
        '- **dev.to 2편(계정 gomgomhi · 이쪽 비로그인 curl 200)** · '
        '① 「Activation Lock · MDM · stain gate: the 30-second check before you buy a used MacBook or iPad」 '
        'https://dev.to/gomgomhi/activation-lock-mdm-stain-gate-the-30-second-check-before-you-buy-a-used-macbook-or-ipad-1em6 '
        '(2026-12-19 21:16:50 KST 발행(12:16:50Z) · 85,930B · 태그 ipad · security · hardware · tutorial) · Hello 화면 활성화 잠금 · 설정 > 일반 > 기기 관리 MDM 프로필 · 스테인 게이트 · 플렉스게이트 30초 점검과 11점검 · 빨간불 10 · 100점 감점표. 링크 → payhip.com/b/l27Wb · payhip.com/b/SE69R(CHECK99 US$0.99) · payhip.com/b/8enUt(US$0.99) · 공식 사이트 '
        '② 「Fifteen years in phone distribution: the bulk used-phone intake standard at a Cheonan and Asan repair counter」 '
        'https://dev.to/gomgomhi/fifteen-years-in-phone-distribution-the-bulk-used-phone-intake-standard-at-a-cheonan-and-asan-2bf6 '
        '(2026-12-19 21:19:21 KST 발행(12:19:21Z) · 84,906B · 태그 iphone · hardware · startup · buildinpublic) · 15년 휴대폰 유통 경험을 바탕으로 한 B2B 대량 매입 검수 6단계(신원 · 잠금 상태 · 배터리·부품 이력 · 화면 · 물·충격 · 생체인식·무선)와 전국 택배수리 안내(010-8222-8289 · 모델·증상 먼저 연락 · 수리 전 초기화하지 않음 · 일반 부품 2주 · 메인보드 1개월 보증). 링크 → payhip.com/b/SE69R · payhip.com/b/8enUt · payhip.com/b/l27Wb · 공식 사이트\n\n'
        '- 반영 페이지: channels.html#sab-night-1219-2316 · cou-stickers.html#cou-pins-1219-2316 · ko-field-kit.html (같은 지식의 다른 쪽) · en-field-kit.html (More from the same shop) · en-iphone-repair.html (#crosssell-1219) · book-choseol.html#ost-bgm-1219 · en-choseol.html#ost-bgm-1219\n'
    )
    if not s.endswith("\n"):
        s += "\n"
    s = s + TAIL
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1
else:
    warn.append("llms-full already has night 7")

# ================================================================ sitemap.xml
s = read("sitemap.xml")
if "<loc>https://newlife0214509-ome.github.io/book-choseol.html</loc><lastmod>2026-12-18</lastmod>" in s:
    s = s.replace(
        "<loc>https://newlife0214509-ome.github.io/book-choseol.html</loc><lastmod>2026-12-18</lastmod>",
        "<loc>https://newlife0214509-ome.github.io/book-choseol.html</loc><lastmod>2026-12-19</lastmod>",
        1,
    )
    s = s.replace(
        "<loc>https://newlife0214509-ome.github.io/en-choseol.html</loc><lastmod>2026-12-18</lastmod>",
        "<loc>https://newlife0214509-ome.github.io/en-choseol.html</loc><lastmod>2026-12-19</lastmod>",
        1,
    )
    write("sitemap.xml", s)
    changed["sitemap.xml"] = 1

print("changed:", changed)
print("warn:", warn)
