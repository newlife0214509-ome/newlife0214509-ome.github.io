# -*- coding: utf-8 -*-
"""2026-12-20 04:00 @ome5 야간 완료분 반영 (멱등).

1) 야간 피크타임 S·A·B 6건 (이쪽 비로그인 curl 2026-12-20 04:02 KST 전부 200):
   ① Pinterest 핀 286823070015438001 · CHOSEOL 킨들 2관왕 + Early Shelf 20부 무료 리뷰
      https://www.pinterest.com/pin/286823070015438001/ (1,367,981B · 보드 Korean Poetry Books)
   ② Pinterest 핀 286823070015438041 · 쿠우 춘절·설 ZCl8B LUNAR99
      https://www.pinterest.com/pin/286823070015438041/ (1,365,878B · 보드 Cou Panda Digital Stickers)
   ③ Pinterest 핀 286823070015438079 · 쿠우 군대·충성 9JMaV MILITARY99
      https://www.pinterest.com/pin/286823070015438079/ (1,358,608B · 같은 보드)
   ④ Pinterest 핀 286823070015438125 · 쿠우 추석 한가위 1EF3m MOON99
      https://www.pinterest.com/pin/286823070015438125/ (1,386,593B · 같은 보드)
   ⑤ note.com 제8기사(일본어) https://note.com/gomgomhi/n/n35f292c4c3de
      (2026-12-19 23:43:31 KST 발행 · 200 · 241,549B)
   ⑥ dev.to 「iPhone and MacBook Battery Health vs Cycle Count: Why 85% Health Still Shuts Down Under Load」
      https://dev.to/gomgomhi/iphone-and-macbook-battery-health-vs-cycle-count-why-85-health-still-shuts-down-under-load-5f32
      (2026-12-19 23:52:16 KST 발행 · 200 · 85,892B · 태그 iphone · macbook · battery · hardware)

2) 서평·작가 채널: BookBub 무료 작가 프로필(도서 3종 연결 · Pending Approval) ·
   BookSirens 무료 영구 DIY 플랜(CHOSEOL 20부 무료 ARC 제출 완료) ·
   The Early Shelf CHOSEOL(choseol-the-first-snow-9mum) 라이브 (브라우저 렌더 04:03 KST 확인)

3) 신규 『Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition』
   https://payhip.com/b/wmyIf (이쪽 브라우저 실측 04:03 KST · US$14.99 · VNCLASS99 → US$9.99 · ZIP 3MB ·
   42쪽 = 학생용 32쪽 + 교사용·정답 10쪽 · Education > Classroom In Review)

반영: channels.html(#sab-night-1219-2355) · cou-stickers.html(#cou-pins-1219-2355) ·
     books.html · en-books.html(#cou-vn-classroom-1220) · book-cou-vietnamese.html · en-cou-vietnamese.html(#vn-classroom-1220) ·
     llms.txt · llms-full.txt · sitemap.xml lastmod 2026-12-20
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


# ------------------------------------------------------------------ constants
PIN_POEM = "https://www.pinterest.com/pin/286823070015438001/"
PIN_LUNAR = "https://www.pinterest.com/pin/286823070015438041/"
PIN_MIL = "https://www.pinterest.com/pin/286823070015438079/"
PIN_MOON = "https://www.pinterest.com/pin/286823070015438125/"
BOARD_POEM = "https://www.pinterest.com/myeongeuno/korean-poetry-books/"
BOARD_COU = "https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/"
NOTE8 = "https://note.com/gomgomhi/n/n35f292c4c3de"
DEV_BATT = "https://dev.to/gomgomhi/iphone-and-macbook-battery-health-vs-cycle-count-why-85-health-still-shuts-down-under-load-5f32"
PAY_VN = "https://payhip.com/b/wmyIf"
EARLY_CHOSEOL = "https://theearlyshelf.com/book/choseol-the-first-snow-9mum"
EARLY_KIT = "https://theearlyshelf.com/book/used-iphone-field-kit-1jq1"
AMZ_KINDLE = "https://www.amazon.com/dp/B0HTKHCX8T"

# ================================================================ channels.html
s = read("channels.html")
if "286823070015438001" not in s:
    PINS_ROW = (
        '<tr><td>Pinterest <span class="mono">@myeongeuno</span> 4핀 (2026-12-19 23:55 @ome5 보고 · '
        '이쪽 비로그인 curl 2026-12-20 04:02 KST <b>200</b>) · '
        '<a href="' + PIN_POEM + '" target="_blank" rel="noopener">CHOSEOL 킨들 2관왕 + Early Shelf 무료 리뷰 핀 286823070015438001</a> · '
        '<a href="' + PIN_LUNAR + '" target="_blank" rel="noopener">쿠우 춘절·설 핀 286823070015438041</a> · '
        '<a href="' + PIN_MIL + '" target="_blank" rel="noopener">쿠우 군대·충성 핀 286823070015438079</a> · '
        '<a href="' + PIN_MOON + '" target="_blank" rel="noopener">쿠우 추석 한가위 핀 286823070015438125</a></td>'
        '<td>① <b>CHOSEOL 킨들 2관왕 + Early Shelf 20부 무료 리뷰</b> 286823070015438001 (200 · 1,367,981B) · 보드 '
        '<a href="' + BOARD_POEM + '" target="_blank" rel="noopener">「Korean Poetry Books」</a> · '
        '제목 「Number one in Asian Poetry: a free review copy of CHOSEOL is open on The Early Shelf」 · '
        '설명 「CHOSEOL: The First Snow by Myeongeun Oh reached number one in Asian Poetry and number one in Poetry About Nature '
        'on Amazon Kindle in December 2026 ... The Early Shelf has 20 free ARC review copies ... Kindle US$2.99 · paperback US$8.99 · 172 pages」 · '
        '링크 → <span class="mono">amazon.com/dp/B0HTKHCX8T</span> '
        '② <b>쿠우 춘절·설</b> 286823070015438041 (200 · 1,365,878B) · 보드 '
        '<a href="' + BOARD_COU + '" target="_blank" rel="noopener">「Cou Panda Digital Stickers」</a> · '
        '제목 「Cou Panda Lunar New Year and Seollal sticker pack: 16 kawaii PNGs for US$0.99 with code LUNAR99」 · '
        '링크 → <span class="mono">payhip.com/b/ZCl8B?utm_source=pinterest&amp;utm_medium=pin&amp;utm_campaign=lunar99</span> '
        '(16종 · US$2.99 · 코드 <b>LUNAR99</b> → US$0.99) '
        '③ <b>쿠우 군대·충성</b> 286823070015438079 (200 · 1,358,608B) · 같은 보드 · '
        '제목 「Cou Panda Military and Salute sticker pack: 16 pastel army PNGs for US$0.99 with code MILITARY99」 · '
        '링크 → <span class="mono">payhip.com/b/9JMaV?utm_source=pinterest&amp;utm_medium=pin&amp;utm_campaign=military99</span> '
        '(16종 · US$2.99 · 코드 <b>MILITARY99</b> → US$0.99) '
        '④ <b>쿠우 추석 한가위</b> 286823070015438125 (200 · 1,386,593B) · 같은 보드 · '
        '제목 「Cou Panda Chuseok and Hangawi sticker pack: 16 harvest moon PNGs for US$0.99 with code MOON99」 · '
        '링크 → <span class="mono">payhip.com/b/1EF3m?utm_source=pinterest&amp;utm_medium=pin&amp;utm_campaign=moon99</span> '
        '(16종 · US$2.99 · 코드 <b>MOON99</b> → US$0.99)</td></tr>\n'
    )
    NOTE8_ROW = (
        '<tr><td><a href="' + NOTE8 + '" target="_blank" rel="noopener">note.com 제8기사 · '
        '明日12月20日9時5分。『初雪』132篇のなかから二篇と『初雪 OST』と東京・京都のクウのステッカー｜ゴムゴムヒ（オ・ミョンウン）</a></td>'
        '<td>2026-12-19 23:43:31 KST 발행 · 2026-12-19 23:55 @ome5 보고 · 이쪽 비로그인 curl <b>200 · 241,549B</b> · '
        '일본어로 12-20 09:05 Amazon.co.jp 『初雪 静かな夜に届く 132の韓国詩』(일본어판 · 발매 후 2주간 680円) 출간 예고와 '
        '『初雪 OST』(RKDTX) · 도쿄·교토 스티커팩을 소개. '
        '본문 링크 → <span class="mono">payhip.com/b/RKDTX</span> · <span class="mono">payhip.com/b/sZyKo</span> '
        '(東京 · 코드 TOKYO99) · <span class="mono">payhip.com/b/874dF</span>(京都 · 코드 KYOTO99) · 공식 사이트</td></tr>\n'
    )
    DEV_BATT_ROW = (
        '<tr><td><a href="' + DEV_BATT + '" target="_blank" rel="noopener">DEV Community (gomgomhi) · '
        '「iPhone and MacBook Battery Health vs Cycle Count: Why 85% Health Still Shuts Down Under Load」</a></td>'
        '<td>2026-12-19 23:52:16 KST 발행(14:52:16Z) · 2026-12-19 23:55 @ome5 보고 · 이쪽 비로그인 curl <b>200 · 85,892B</b> · '
        '태그 iphone · macbook · battery · hardware · 배터리 성능 85%와 사이클 수가 재는 값이 다르다는 점 · '
        '85%가 재는 것 · 85% 배터리가 부하에서 꺼지는 네 가지 이유(내부 저항 · 리퍼 배터리 초기화 · 비정품·추출 배터리 · 추위와 부하) · '
        '5분 배터리 점검법 · 중고 기기 숫자 읽는 법. '
        '본문 링크 → <span class="mono">payhip.com/b/8enUt</span> · <span class="mono">payhip.com/b/SE69R</span> · '
        '<span class="mono">payhip.com/b/l27Wb</span> · 공식 사이트</td></tr>\n'
    )
    BOOKBUB_ROW = (
        '<tr><td>BookBub · 무료 작가 프로필 (<span class="mono">Myeongeun Oh</span>)</td>'
        '<td>2026-12-19 23:55 @ome5 보고 · 무료 작가 프로필 접수 완료 · 도서 3종 연결 · 상태 <b>Pending Approval</b>'
        '(최대 1주) · 승인 전에는 프로필이 공개되지 않으며 주소는 승인 후 확인됩니다.</td></tr>\n'
    )
    BOOKSIRENS_ROW = (
        '<tr><td>BookSirens · 무료 영구 DIY 플랜 (ARC 캠페인)</td>'
        '<td>2026-12-19 23:55 @ome5 보고 · 무료 영구 DIY 플랜으로 『CHOSEOL』 20부 무료 ARC 캠페인 제출 완료 · '
        '24시간 내 처리 예정 · DIY 플랜은 무료지만 내가 데려온 독자에게만 ARC가 배포됩니다(2026-12-17 검증 기록). '
        '커뮤니티 노출은 유료($10 + 독자 1명당 $2)입니다.</td></tr>\n'
    )
    EARLYSHELF_ROW = (
        '<tr><td><a href="' + EARLY_CHOSEOL + '" target="_blank" rel="noopener">The Early Shelf · '
        'CHOSEOL: The First Snow by Myeongeun Oh (20부 무료 서평 캠페인)</a></td>'
        '<td>2026-12-19 23:55 @ome5 보고 · 이쪽 비로그인 curl <b>200 · 22,251B</b>(SPA 셸) → 브라우저 렌더 확인(2026-12-20 04:03 KST) · '
        '제목 「CHOSEOL: The First Snow by Myeongeun Oh | The Early Shelf」 · Poetry · 라벨 「AI-assisted writing」 · '
        '<b>0 of 20 spots claimed · 20 left</b> · 「Review by 19 Mar 2027」 · Author approval needed · Readers 0 · Reviews 0 · '
        '수록 문구 「While free on Kindle this book reached #1 in Asian Poetry and #1 in Poetry About Nature. Kindle edition $2.99.」 · '
        'Amazon · Paperback · Website 링크 · 같은 사이트의 Field Kit('
        '<a href="' + EARLY_KIT + '" target="_blank" rel="noopener">used-iphone-field-kit-1jq1</a>)는 라이브 유지</td></tr>\n'
    )
    VN_ROW = (
        '<tr><td><a href="' + PAY_VN + '" target="_blank" rel="noopener">Payhip · '
        'Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition</a></td>'
        '<td>2026-12-20 00:27 @ome5 보고 · 이쪽 브라우저 실측 04:03 KST <b>200</b> · '
        '수신 파일 4종 무결성 검증(2026-12-20 00:16 · ZIP 3,036,798B · testzip 이상 없음 · 3파일: '
        'Student-Printable-Worksheets-32p.pdf · Teacher-Guide-and-Answer-Key-10p.pdf · README.txt · '
        '무료 샘플 PDF 5쪽 1,347,642B · 커버 1280×720 PNG) · '
        '<b>US$14.99</b> · 런칭 코드 <b>VNCLASS99</b> → <b>US$9.99</b>(US$5 할인 · 첫 100명 · 체크아웃 실측 완료) · '
        '학생용 32쪽 + 교사용·정답 10쪽 = 42쪽 A4 · ZIP 3MB · 카테고리 Education &gt; Classroom(In Review) · '
        '교실 라이선스 포함 · 공식 사이트 소개: '
        '<a href="/books.html#cou-vn-classroom-1220">books.html</a> · '
        '<a href="/en-books.html#cou-vn-classroom-1220">en-books.html</a></td></tr>\n'
    )
    IDX_ROW = (
        '<tr><td>색인 푸시 · 아카이브 (2026-12-19 23:55 @ome5 보고)</td><td>'
        'IndexNow 108 URL × 3곳(IndexNow · Bing · Yandex) 전부 200 OK · Wayback 6/6 스냅샷 저장 완료</td></tr>\n'
    )
    SEC = (
        '<h2 id="sab-night-1219-2355">야간 피크타임 S·A·B 6건 · 서평·작가 채널 3곳 · '
        '쿠우 한글 교실 라이선스 패키지(베트남어판) (2026-12-19 23:55 · 2026-12-20 00:27 @ome5 보고 · 이쪽 실측)</h2>\n'
        '<table>\n<tr><th>채널</th><th>무엇이 있나</th></tr>\n'
        + PINS_ROW + NOTE8_ROW + DEV_BATT_ROW + BOOKBUB_ROW + BOOKSIRENS_ROW + EARLYSHELF_ROW + VN_ROW + IDX_ROW +
        '</table>\n'
    )
    anchor = '</table>\n<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>'
    s = sub1(s, anchor, '</table>\n' + SEC + '<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>', "channels 공개 기록")
    write("channels.html", s)
    changed["channels.html"] = 1
else:
    warn.append("channels already has 2355 section")

# ================================================================ cou-stickers.html
s = read("cou-stickers.html")
if "286823070015438041" not in s:
    P = (
        '\n<p class="note" id="cou-pins-1219-2355" style="margin-top:12px"><b>Three more pins and a Japanese article (19 December 2026)</b> · '
        'three pins on the <a href="' + BOARD_COU + '" target="_blank" rel="noopener">Cou Panda Digital Stickers</a> board link to the 16-sticker editions above: '
        '<a href="' + PIN_LUNAR + '" target="_blank" rel="noopener">“Cou Panda Lunar New Year and Seollal sticker pack: 16 kawaii PNGs for US$0.99 with code LUNAR99”</a> '
        '(payhip.com/b/ZCl8B) · '
        '<a href="' + PIN_MIL + '" target="_blank" rel="noopener">“Cou Panda Military and Salute sticker pack: 16 pastel army PNGs for US$0.99 with code MILITARY99”</a> '
        '(payhip.com/b/9JMaV) · '
        '<a href="' + PIN_MOON + '" target="_blank" rel="noopener">“Cou Panda Chuseok and Hangawi sticker pack: 16 harvest moon PNGs for US$0.99 with code MOON99”</a> '
        '(payhip.com/b/1EF3m). '
        'The eighth Japanese note.com article previews the Japanese edition of CHOSEOL (Amazon.co.jp · 20 December 2026 09:05 KST), '
        'the Choseol OST BGM pack and the Tokyo and Kyoto sticker packs: '
        '<a href="' + NOTE8 + '" target="_blank" rel="noopener">明日12月20日9時5分。『初雪』132篇のなかから二篇と『初雪 OST』と東京・京都のクウのステッカー</a> '
        '(19 December 2026, 23:43 KST).</p>\n'
    )
    anchor = '(19 December 2026, 21:13 KST).</p>'
    s = sub1(s, anchor, anchor + P, "cou-stickers pins 2355")
    write("cou-stickers.html", s)
    changed["cou-stickers.html"] = 1
else:
    warn.append("cou-stickers already has 2355 pins")

# ================================================================ books.html
s = read("books.html")
if "cou-vn-classroom-1220" not in s:
    SEC = (
        '  <h2 id="cou-vn-classroom-1220">쿠우 한글 워크시트 교실 라이선스 패키지 · 베트남어판 (2026-12-20)</h2>\n'
        '  <p class="lead">베트남의 한국어 학교·학원·교사가 수업에 바로 인쇄해 쓰도록 만든 A4 한글 교실 패키지입니다. '
        '학생용 워크시트 32쪽과 교사용 지도안·정답 10쪽 모두 42쪽이며 낱말 카드마다 베트남어 뜻을 실었습니다. '
        '무료 5쪽 맛보기 샘플도 함께 만들었고 <a href="' + PAY_VN + '" target="_blank" rel="noopener">Payhip</a>에 2026-12-20 등록됐습니다.</p>\n'
        '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
        '    <thead><tr><th>상품</th><th>수록</th><th>가격 · 런칭 코드</th><th>구매</th></tr></thead>\n'
        '    <tbody>\n'
        '      <tr><td><strong>Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition</strong></td>'
        '<td>Student-Printable-Worksheets-32p.pdf (A4 32쪽: 자음 14 · 모음 10 획순·따라쓰기 · 대표 받침 7 · '
        'TOPIK I 초급 낱말 51개와 문장 15개 · 낱말마다 베트남어 뜻 · 쿠우 미니 복습 9쪽 · 수료증) + '
        'Teacher-Guide-and-Answer-Key-10p.pdf (A4 10쪽: 45분·60분 수업안 · 베트남 학습자용 발음 안내 10개 · 전체 정답 · '
        '8주 커리큘럼 · 교실 라이선스 전문) · ZIP 3MB(3파일) · 교실 라이선스: 한 교사가 한 학급·한 학원에서 무제한 인쇄 · '
        '화면 투사 가능 · 재판매·온라인 재배포 금지</td>'
        '<td>Payhip US$14.99 · 코드 <b>VNCLASS99</b> → <b>US$9.99</b> (US$5 할인 · 선착순 100명) · 무료 5쪽 맛보기 PDF 별도</td>'
        '<td><a href="' + PAY_VN + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '    </tbody>\n'
        '  </table></div>\n'
        '  <p class="note" style="margin-top:10px">2026-12-20 04:03 KST 이쪽 브라우저 실측 기준입니다. '
        '정가 US$14.99 · VNCLASS99 → US$9.99 · ZIP 3MB · 쿠우는 오명은의 등록상표 캐릭터(한국 특허청 상표등록 제40-2407604호)입니다. '
        '같은 베트남어 워크북 100쪽은 <a href="/book-cou-vietnamese.html">국문 페이지</a> · '
        '<a href="/en-cou-vietnamese.html">영문 페이지</a>에 있습니다.</p>\n\n'
    )
    anchor = '  <h2 id="redbubble-1219">Redbubble: 쿠우 무재고 굿즈 (계정 심사 중 · 2026-12-19)</h2>'
    s = sub1(s, anchor, SEC + anchor, "books redbubble anchor")
    write("books.html", s)
    changed["books.html"] = 1
else:
    warn.append("books already has cou-vn-classroom-1220")

# ================================================================ en-books.html
s = read("en-books.html")
if "cou-vn-classroom-1220" not in s:
    SEC = (
        '  <h2 id="cou-vn-classroom-1220">COU Panda Hangul Classroom Pack · Vietnamese Edition (20 December 2026)</h2>\n'
        '  <p class="lead">A printable A4 Hangul classroom pack for Vietnamese teachers and Korean language academies: '
        '32 student worksheet pages and a 10-page teacher guide with the answer key, 42 pages in all, with a Vietnamese meaning on every word card. '
        'A free 5-page sample is also prepared. Listed on <a href="' + PAY_VN + '" target="_blank" rel="noopener">Payhip</a> on 20 December 2026.</p>\n'
        '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
        '    <thead><tr><th>Product</th><th>What\'s inside</th><th>Price · launch code</th><th>Buy</th></tr></thead>\n'
        '    <tbody>\n'
        '      <tr><td><strong>Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition</strong></td>'
        '<td>Student-Printable-Worksheets-32p.pdf (A4 32 pages: 14 consonants and 10 vowels with stroke order and tracing grids · '
        '7 representative final consonants · 51 TOPIK I beginner words and 15 phrases · Vietnamese meaning on every word card · '
        '9 Cou Panda mini review pages · completion certificate) + Teacher-Guide-and-Answer-Key-10p.pdf (A4 10 pages: '
        '45 and 60 minute lesson plans · 10 pronunciation notes for Vietnamese learners · full answer key · 8 week curriculum · '
        'full classroom licence text) · ZIP 3 MB (3 files) · classroom licence: one teacher may print unlimited copies for one class or one academy · '
        'screen projection allowed · no resale or online redistribution</td>'
        '<td>US$14.99 · code <b>VNCLASS99</b> → <b>US$9.99</b> (US$5 off · first 100 buyers) · free 5-page sample PDF</td>'
        '<td><a href="' + PAY_VN + '" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '    </tbody>\n'
        '  </table></div>\n'
        '  <p class="note" style="margin-top:10px">Checked in our browser on 20 December 2026 (04:03 KST). '
        'List US$14.99 · VNCLASS99 → US$9.99 · ZIP 3 MB. Cou Panda is Myeongeun Oh\'s registered trademark character '
        '(Korean trademark registration no. 40-2407604). The 100-page Vietnamese workbook is on the '
        '<a href="/en-cou-vietnamese.html">Vietnamese Edition page</a>.</p>\n\n'
    )
    anchor = '  <h2 id="redbubble-1219">COU Panda on Redbubble: in review (19 December 2026)</h2>'
    s = sub1(s, anchor, SEC + anchor, "en-books redbubble anchor")
    write("en-books.html", s)
    changed["en-books.html"] = 1
else:
    warn.append("en-books already has cou-vn-classroom-1220")

# ================================================================ book-cou-vietnamese.html
s = read("book-cou-vietnamese.html")
if "vn-classroom-1220" not in s:
    anchor = '  <h2>자주 묻는 질문</h2>'
    ADD = (
        '  <p class="note" id="vn-classroom-1220" style="margin-top:10px"><b>2026-12-20 새 소식: 베트남 교사·학원용 교실 라이선스 패키지</b> · '
        '위 100쪽 워크북과 별도로 베트남 한국어 학교·학원 수업용으로 만든 '
        '<a href="' + PAY_VN + '" target="_blank" rel="noopener">『Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition』</a>'
        '(42쪽 · 학생용 32쪽 + 교사용 10쪽 + 정답 · A4 인쇄용)이 Payhip에 올라왔습니다. '
        '정가 US$14.99 · 런칭 코드 <b>VNCLASS99</b> → <b>US$9.99</b>(선착순 100명) · '
        '한 교사가 한 학급·한 학원에서 무제한 인쇄할 수 있는 교실 라이선스 포함. '
        '자세히: <a href="/books.html#cou-vn-classroom-1220">책 목록의 교실 패키지 절</a></p>\n\n'
        '  <h2>자주 묻는 질문</h2>'
    )
    s = sub1(s, anchor, ADD, "book-cou-vietnamese faq anchor")
    write("book-cou-vietnamese.html", s)
    changed["book-cou-vietnamese.html"] = 1
else:
    warn.append("book-cou-vietnamese already has vn-classroom-1220")

# ================================================================ en-cou-vietnamese.html
s = read("en-cou-vietnamese.html")
if "vn-classroom-1220" not in s:
    anchor = '  <h2>Questions</h2>'
    ADD = (
        '  <p class="note" id="vn-classroom-1220" style="margin-top:10px"><b>New on 20 December 2026: a classroom licence pack for Vietnamese teachers</b> · '
        'separate from the 100-page workbook above, the '
        '<a href="' + PAY_VN + '" target="_blank" rel="noopener">Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition</a> '
        '(42 pages · 32 student worksheet pages + 10-page teacher guide and answer key · printable A4) is now on Payhip. '
        'List US$14.99 · launch code <b>VNCLASS99</b> → <b>US$9.99</b> (first 100 buyers) · '
        'includes a classroom licence for one teacher to print unlimited copies for one class or one academy. '
        'Details: <a href="/en-books.html#cou-vn-classroom-1220">classroom pack section on the book list</a>.</p>\n\n'
        '  <h2>Questions</h2>'
    )
    s = sub1(s, anchor, ADD, "en-cou-vietnamese questions anchor")
    write("en-cou-vietnamese.html", s)
    changed["en-cou-vietnamese.html"] = 1
else:
    warn.append("en-cou-vietnamese already has vn-classroom-1220")

# ================================================================ llms.txt
s = read("llms.txt")
if "286823070015438001" not in s:
    SEC = (
        '\n## 2026-12-20 (1) 야간 피크타임 S·A·B 6건 · 서평·작가 채널 3곳 · 쿠우 한글 교실 라이선스 패키지(베트남어판)\n\n'
        '- **Pinterest 4핀(@myeongeuno · 2026-12-19 23:55 @ome5 보고 · 이쪽 비로그인 curl 2026-12-20 04:02 KST 200)** · '
        '① CHOSEOL 킨들 2관왕 + Early Shelf 무료 리뷰 핀 https://www.pinterest.com/pin/286823070015438001/ (1,367,981B · '
        '보드 Korean Poetry Books · 제목 「Number one in Asian Poetry: a free review copy of CHOSEOL is open on The Early Shelf」 · '
        '링크 → https://www.amazon.com/dp/B0HTKHCX8T · Kindle US$2.99 · paperback US$8.99 · 172 pages) '
        '② 쿠우 춘절·설 핀 https://www.pinterest.com/pin/286823070015438041/ (1,365,878B · 보드 Cou Panda Digital Stickers · '
        '「Cou Panda Lunar New Year and Seollal sticker pack: 16 kawaii PNGs for US$0.99 with code LUNAR99」 · '
        '링크 → https://payhip.com/b/ZCl8B?utm_source=pinterest&utm_medium=pin&utm_campaign=lunar99) '
        '③ 쿠우 군대·충성 핀 https://www.pinterest.com/pin/286823070015438079/ (1,358,608B · 같은 보드 · '
        '「Cou Panda Military and Salute sticker pack: 16 pastel army PNGs for US$0.99 with code MILITARY99」 · '
        '링크 → https://payhip.com/b/9JMaV?utm_source=pinterest&utm_medium=pin&utm_campaign=military99) '
        '④ 쿠우 추석 한가위 핀 https://www.pinterest.com/pin/286823070015438125/ (1,386,593B · 같은 보드 · '
        '「Cou Panda Chuseok and Hangawi sticker pack: 16 harvest moon PNGs for US$0.99 with code MOON99」 · '
        '링크 → https://payhip.com/b/1EF3m?utm_source=pinterest&utm_medium=pin&utm_campaign=moon99)\n'
        '- **note.com 제8기사(일본어 · 2026-12-19 23:43:31 KST 발행 · 이쪽 비로그인 curl 200 · 241,549B)** '
        'https://note.com/gomgomhi/n/n35f292c4c3de 「明日12月20日9時5分。『初雪』132篇のなかから二篇と『初雪 OST』と東京・京都のクウのステッカー」 · '
        '12-20 09:05 Amazon.co.jp 『初雪 静かな夜に届く 132の韓国詩』(일본어판 · 발매 후 2주간 680円) 출간 예고 · '
        '『初雪 OST』(RKDTX) · 도쿄·교토 스티커팩 소개. '
        '본문 링크 → https://payhip.com/b/RKDTX · https://payhip.com/b/sZyKo (東京 · 코드 TOKYO99) · '
        'https://payhip.com/b/874dF (京都 · 코드 KYOTO99) · https://newlife0214509-ome.github.io/\n'
        '- **dev.to 1편(계정 gomgomhi · 2026-12-19 23:52:16 KST 발행(14:52:16Z) · 이쪽 비로그인 curl 200 · 85,892B)** '
        '「iPhone and MacBook Battery Health vs Cycle Count: Why 85% Health Still Shuts Down Under Load」 '
        'https://dev.to/gomgomhi/iphone-and-macbook-battery-health-vs-cycle-count-why-85-health-still-shuts-down-under-load-5f32 · '
        '태그 iphone · macbook · battery · hardware · 배터리 성능 85%와 사이클 수 · 85% 배터리가 부하에서 꺼지는 네 가지 이유 · '
        '5분 배터리 점검법 · 중고 기기 숫자 읽는 법 · 링크 → https://payhip.com/b/8enUt · https://payhip.com/b/SE69R · '
        'https://payhip.com/b/l27Wb · 공식 사이트\n'
        '- **서평·작가 채널(2026-12-19 23:55 @ome5 보고)** · '
        '① BookBub 무료 작가 프로필(Myeongeun Oh · 도서 3종 연결 · Pending Approval · 최대 1주 · 승인 전 비공개) '
        '② BookSirens 무료 영구 DIY 플랜 — 『CHOSEOL』 20부 무료 ARC 캠페인 제출 완료(24시간 내 처리 · DIY 플랜은 내가 데려온 독자에게만 배포) '
        '③ The Early Shelf — CHOSEOL: The First Snow https://theearlyshelf.com/book/choseol-the-first-snow-9mum '
        '(이쪽 비로그인 curl 200 · 22,251B SPA 셸 → 브라우저 렌더 2026-12-20 04:03 KST 확인 · Poetry · AI-assisted writing 라벨 · '
        '0 of 20 spots claimed · 20 left · Review by 19 Mar 2027 · Author approval needed · Readers 0 · Reviews 0) · '
        'Field Kit https://theearlyshelf.com/book/used-iphone-field-kit-1jq1 라이브 유지\n'
        '- **쿠우 한글 워크시트 교실 라이선스 패키지 · 베트남어판(2026-12-20 00:27 @ome5 보고 · 이쪽 브라우저 실측 04:03 KST)** '
        'https://payhip.com/b/wmyIf · 「Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition」 · '
        '**US$14.99** · 런칭 코드 **VNCLASS99** → **US$9.99**(US$5 할인 · 첫 100명 · 체크아웃 실측 완료) · '
        '42쪽 A4(학생용 32쪽 · 교사용·정답 10쪽) · 무료 5쪽 샘플 PDF · ZIP 3MB(3파일: Student-Printable-Worksheets-32p.pdf · '
        'Teacher-Guide-and-Answer-Key-10p.pdf · README.txt) · 교실 라이선스(한 교사가 한 학급·한 학원 무제한 인쇄) · '
        '카테고리 Education > Classroom(In Review)\n'
        '- 공식 사이트 반영: https://newlife0214509-ome.github.io/channels.html#sab-night-1219-2355 · '
        'https://newlife0214509-ome.github.io/cou-stickers.html#cou-pins-1219-2355 · '
        'https://newlife0214509-ome.github.io/books.html#cou-vn-classroom-1220 · '
        'https://newlife0214509-ome.github.io/en-books.html#cou-vn-classroom-1220 · '
        'https://newlife0214509-ome.github.io/book-cou-vietnamese.html#vn-classroom-1220 · '
        'https://newlife0214509-ome.github.io/en-cou-vietnamese.html#vn-classroom-1220\n'
    )
    anchor = '\n## 매장 요약\n'
    s = sub1(s, anchor, SEC + anchor, "llms 매장 요약")

    NEWS = (
        '- 2026-12-20 (1) · **@ome5 23:55 · 00:27 야간 완료분(이쪽 curl·브라우저 실측 04:02~04:03 KST)**: '
        '야간 피크타임 S·A·B 6건 — Pinterest 4핀(① CHOSEOL 킨들 2관왕 + Early Shelf 무료 리뷰 pin/286823070015438001 → amazon.com/dp/B0HTKHCX8T · '
        '② 쿠우 춘절·설 pin/286823070015438041 → payhip.com/b/ZCl8B LUNAR99 · '
        '③ 쿠우 군대·충성 pin/286823070015438079 → payhip.com/b/9JMaV MILITARY99 · '
        '④ 쿠우 추석 한가위 pin/286823070015438125 → payhip.com/b/1EF3m MOON99) + '
        'note.com 제8기사 https://note.com/gomgomhi/n/n35f292c4c3de (일본어 · 12-20 09:05 『初雪』 일본어판 예고 · RKDTX · 도쿄 sZyKo TOKYO99 · 교토 874dF KYOTO99) + '
        'dev.to 배터리 글 https://dev.to/gomgomhi/iphone-and-macbook-battery-health-vs-cycle-count-why-85-health-still-shuts-down-under-load-5f32 (85% 배터리가 부하에서 꺼지는 이유) · '
        '서평·작가 채널 — BookBub 무료 작가 프로필(Pending Approval · 도서 3종) · BookSirens 무료 DIY 플랜(『CHOSEOL』 20부 무료 ARC 제출) · '
        'The Early Shelf 『CHOSEOL』 https://theearlyshelf.com/book/choseol-the-first-snow-9mum (0/20 · 브라우저 렌더 확인) · '
        '신규 Payhip https://payhip.com/b/wmyIf 『Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition』 '
        '(US$14.99 · VNCLASS99 → US$9.99 · 42쪽 · ZIP 3MB · 교실 라이선스)\n'
    )
    anchor2 = '\nAgentWebMap verification: '
    s = sub1(s, anchor2, '\n' + NEWS + anchor2, 'llms news anchor')
    write("llms.txt", s)
    changed["llms.txt"] = 1
else:
    warn.append("llms already has 2355")

# ================================================================ llms-full.txt
s = read("llms-full.txt")
if "286823070015438001" not in s:
    TAIL = (
        '\n### 2026-12-20 (1) · @ome5 23:55 · 00:27 야간 완료분 — S·A·B 6건 · 서평·작가 채널 3곳 · 쿠우 한글 교실 라이선스 패키지(베트남어판)\n\n'
        '2026-12-20 04:00 @ome5 비서가 전한 야간 완료분을 이쪽 비로그인 curl·브라우저로 04:02~04:03 KST에 재확인하고 공식 사이트에 반영했습니다.\n\n'
        '- **Pinterest 4핀(@myeongeuno · 2026-12-19 23:55 @ome5 보고 · 이쪽 비로그인 curl 200)** · '
        '① CHOSEOL 킨들 2관왕 + Early Shelf 무료 리뷰 핀 https://www.pinterest.com/pin/286823070015438001/ (1,367,981B · 보드 Korean Poetry Books · '
        '제목 「Number one in Asian Poetry: a free review copy of CHOSEOL is open on The Early Shelf」 · 설명 「CHOSEOL: The First Snow ... reached number one in Asian Poetry and number one in Poetry About Nature on Amazon Kindle in December 2026 ... The Early Shelf has 20 free ARC review copies ... Kindle US$2.99 · paperback US$8.99 · 172 pages」 · '
        '링크 → https://www.amazon.com/dp/B0HTKHCX8T) '
        '② 쿠우 춘절·설 핀 https://www.pinterest.com/pin/286823070015438041/ (1,365,878B · 보드 Cou Panda Digital Stickers · '
        '제목 「Cou Panda Lunar New Year and Seollal sticker pack: 16 kawaii PNGs for US$0.99 with code LUNAR99」 · '
        '링크 → https://payhip.com/b/ZCl8B?utm_source=pinterest&utm_medium=pin&utm_campaign=lunar99 · 16종 · US$2.99 · 코드 LUNAR99 → US$0.99) '
        '③ 쿠우 군대·충성 핀 https://www.pinterest.com/pin/286823070015438079/ (1,358,608B · 같은 보드 · '
        '제목 「Cou Panda Military and Salute sticker pack: 16 pastel army PNGs for US$0.99 with code MILITARY99」 · '
        '링크 → https://payhip.com/b/9JMaV?utm_source=pinterest&utm_medium=pin&utm_campaign=military99 · 16종 · 코드 MILITARY99 → US$0.99) '
        '④ 쿠우 추석 한가위 핀 https://www.pinterest.com/pin/286823070015438125/ (1,386,593B · 같은 보드 · '
        '제목 「Cou Panda Chuseok and Hangawi sticker pack: 16 harvest moon PNGs for US$0.99 with code MOON99」 · '
        '링크 → https://payhip.com/b/1EF3m?utm_source=pinterest&utm_medium=pin&utm_campaign=moon99 · 16종 · 코드 MOON99 → US$0.99)\n'
        '- **note.com 제8기사(일본어 · 2026-12-19 23:43:31 KST 발행 · 이쪽 비로그인 curl 200 · 241,549B)** https://note.com/gomgomhi/n/n35f292c4c3de '
        '「明日12月20日9時5分。『初雪』132篇のなかから二篇と『初雪 OST』と東京・京都のクウのステッカー｜ゴムゴムヒ（オ・ミョンウン）」 · '
        '12-20 09:05 Amazon.co.jp 『初雪 静かな夜に届く 132の韓国詩』(일본어판 · 발매 후 2주간 680円) 출간 예고 · 『初雪 OST』(RKDTX) · '
        '도쿄·교토 스티커팩(Tokyo·Kyoto) 소개 · 본문 링크 → https://payhip.com/b/RKDTX · https://payhip.com/b/sZyKo (東京 · 코드 TOKYO99) · '
        'https://payhip.com/b/874dF (京都 · 코드 KYOTO99) · https://newlife0214509-ome.github.io/\n'
        '- **dev.to 1편(계정 gomgomhi · 2026-12-19 23:52:16 KST 발행(14:52:16Z) · 이쪽 비로그인 curl 200 · 85,892B)** '
        '「iPhone and MacBook Battery Health vs Cycle Count: Why 85% Health Still Shuts Down Under Load」 '
        'https://dev.to/gomgomhi/iphone-and-macbook-battery-health-vs-cycle-count-why-85-health-still-shuts-down-under-load-5f32 · '
        '태그 iphone · macbook · battery · hardware · 두 숫자(배터리 성능과 사이클 수)가 재는 값이 다르다는 점 · 85%가 재는 것 · '
        '85% 배터리가 부하에서 꺼지는 네 가지 이유(내부 저항 · 리퍼 배터리 초기화 · 비정품·추출 배터리 · 추위와 부하) · 5분 배터리 점검법 · 중고 기기 숫자 읽는 법 · '
        '링크 → https://payhip.com/b/8enUt · https://payhip.com/b/SE69R · https://payhip.com/b/l27Wb · 공식 사이트\n'
        '- **서평·작가 채널(2026-12-19 23:55 @ome5 보고)** · ① BookBub 무료 작가 프로필(Myeongeun Oh · 도서 3종 연결 · Pending Approval · 최대 1주) · '
        '② BookSirens 무료 영구 DIY 플랜 — 『CHOSEOL』 20부 무료 ARC 캠페인 제출 완료(24시간 내 처리 · DIY 플랜은 내가 데려온 독자에게만 배포 · '
        '커뮤니티 노출은 유료) · ③ The Early Shelf — CHOSEOL: The First Snow https://theearlyshelf.com/book/choseol-the-first-snow-9mum '
        '(이쪽 curl 200 · 22,251B SPA 셸 → 브라우저 렌더 2026-12-20 04:03 KST 확인 · 제목 「CHOSEOL: The First Snow by Myeongeun Oh | The Early Shelf」 · '
        'Poetry · AI-assisted writing 라벨 · 0 of 20 spots claimed · 20 left · Review by 19 Mar 2027 · Author approval needed · Readers 0 · Reviews 0) · '
        'Field Kit https://theearlyshelf.com/book/used-iphone-field-kit-1jq1 라이브 유지 · '
        '색인 푸시 IndexNow 108 URL × 3곳 200 OK · Wayback 6/6 스냅샷 저장\n'
        '- **쿠우 한글 워크시트 교실 라이선스 패키지 · 베트남어판(2026-12-20 00:27 @ome5 보고 · 이쪽 브라우저 실측 04:03 KST 200)** https://payhip.com/b/wmyIf · '
        '「Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition」 · '
        '**US$14.99** · 런칭 코드 **VNCLASS99** → **US$9.99**(US$5 할인 · 첫 100명 · 체크아웃 실측 완료) · '
        '42쪽 A4 = 학생용 워크시트 32쪽(자음 14 · 모음 10 획순과 따라쓰기 · 대표 받침 7 · TOPIK I 초급 낱말 51개와 문장 15개 · 낱말마다 베트남어 뜻 · 쿠우 미니 복습 9쪽 · 수료증) + '
        '교사용 지도안·정답 10쪽(45분·60분 수업안 · 베트남 학습자용 발음 안내 10개 · 전체 정답 · 8주 커리큘럼 · 교실 라이선스 전문) · '
        '무료 5쪽 샘플 PDF(1,347,642B) · ZIP 3,036,798B(3파일: Student-Printable-Worksheets-32p.pdf · Teacher-Guide-and-Answer-Key-10p.pdf · README.txt · testzip 이상 없음) · '
        '커버 1280×720 PNG · 교실 라이선스(한 교사가 한 학급·한 학원 무제한 인쇄 · 화면 투사 가능 · 재판매·온라인 재배포 금지) · '
        '카테고리 Education > Classroom(In Review)\n'
        '- 반영 페이지: channels.html#sab-night-1219-2355 · cou-stickers.html#cou-pins-1219-2355 · books.html#cou-vn-classroom-1220 · '
        'en-books.html#cou-vn-classroom-1220 · book-cou-vietnamese.html#vn-classroom-1220 · en-cou-vietnamese.html#vn-classroom-1220\n'
    )
    if not s.endswith("\n"):
        s += "\n"
    s = s + TAIL
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1
else:
    warn.append("llms-full already has 2355")

# ================================================================ sitemap.xml
s = read("sitemap.xml")
s2 = s
for page in ("channels.html", "books.html", "en-books.html", "cou-stickers.html",
             "book-cou-vietnamese.html", "en-cou-vietnamese.html"):
    import re
    pat = re.compile(r'(<loc>https://newlife0214509-ome\.github\.io/' + re.escape(page) + r'</loc><lastmod>)([^<]+)(</lastmod>)')
    s2 = pat.sub(lambda m: m.group(1) + "2026-12-20" + m.group(3), s2, count=1)
if s2 != s:
    write("sitemap.xml", s2)
    changed["sitemap.xml"] = 1

print("changed:", changed)
print("warn:", warn)
