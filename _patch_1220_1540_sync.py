# -*- coding: utf-8 -*-
"""2026-12-20 15:45 회차 — KDP Live ASIN 3종(初雪 B0HV2Z85FP · MacBook & iPad Field Kit B0HTQT9R3Y ·
Hangul Warm-Ups B0HWZNKHXS) · Payhip 쿠우 스티커팩 3종(GAMER99 steWT · SHOP99 WfrlG · PAW99 M3XWF · 누적 32팩) ·
스티커 현황(LINE 50팩 · Stipop 30팩 Reviewing · OGQ Vol.1~26 발송 완료 · Vol.27 진행 중) 동기화(멱등).

대상: index.html · books.html · en-books.html · channels.html · llms.txt · llms-full.txt · sitemap.xml
      (+ _cou_tabs_1220.py · _build_cou_stickers_page_1219.py 는 별도 수정 후 rebuild 완료)
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
changed = {}


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub(s, edits, label):
    """fill-or-skip: already applied -> skip; otherwise anchor must occur exactly once."""
    for old, new in edits:
        n = s.count(old)
        if n == 0:
            assert new in s, "%s: anchor missing: %r" % (label, old[:110])
            continue
        assert n == 1, "%s: anchor count %d: %r" % (label, n, old[:110])
        s = s.replace(old, new, 1)
    return s


UTM = "utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_sticker_packs_1220&amp;utm_content="

# ================================================================ index.html band
s = read("index.html")
orig = s
s = sub(s, [
    ("쿠우 디지털 스티커팩 — 12월 19일 12종 + 12월 20일 신작 17종 · US$2.99 → 런칭 코드 US$0.99",
     "쿠우 디지털 스티커팩 — 12월 19일 12종 + 12월 20일 신작 20종 · US$2.99 → 런칭 코드 US$0.99"),
    (" · 1020 Z세대(GENZ99) 17종이 Payhip에 라이브입니다.",
     " · 1020 Z세대(GENZ99) · 새싹 게이머·밤샘·야식(GAMER99) · 새싹 쇼핑·플렉스·짠테크(SHOP99) · 새싹 반려동물 집사(PAW99) 20종이 Payhip에 라이브입니다."),
    ("Stipop은 26팩 Reviewing, OGQ는 Vol.1~25 발송 완료(누적 600종)입니다.",
     "Stipop은 30팩 Reviewing, OGQ는 Vol.1~26 발송 완료(누적 624종)입니다."),
], "index-band")
if s != orig:
    write("index.html", s)
    changed["index.html"] = 1

# cou-tabs block regeneration (section_ko)
from _cou_tabs_1220 import section_ko
p = os.path.join(ROOT, "index.html")
s = io.open(p, encoding="utf-8").read()
START = "<!-- cou-tabs-1220:start -->"
END = "<!-- cou-tabs-1220:end -->"
assert START in s and END in s
a = s.index(START)
b = s.index(END) + len(END)
block = START + "\n" + section_ko() + "\n" + END
if s[a:b] != block:
    s = s[:a] + block + s[b:]
    write("index.html", s)
    changed["index.html-cou-tabs"] = 1

# ================================================================ books.html
s = read("books.html")
orig = s
s = sub(s, [
    ("<b>다른 스티커 판매처 — 승인 전에는 판매하지 않습니다(2026-12-20 14:55 기준).</b>",
     "<b>다른 스티커 판매처 — 승인 전에는 판매하지 않습니다(2026-12-20 15:45 기준).</b>"),
    (" · 31424(월드푸드) · 31433(카페·디저트). <b>NAVER OGQ Market</b>: <b>Vol.1~25 발송 완료</b>(각 24종 · Vol.23 월드푸드·카페디저트 13:45 KST · Vol.24 생활케어·문화·우주 13:53 KST 발송, fulab@naver.com 수신 확인 · Vol.25 개발자·IT 12 + 자취·집안일·분리수거 12 = 24종 · 14:51 KST uid 2114 · 누적 600종). 승인된 팩은 아직 없습니다. <a href=\"/cou-stickers.html\">29팩 한 장 정리(영문) &rarr;</a></p>",
     " · 31424(월드푸드) · 31433(카페·디저트) · 31442(생활·쇼핑·케어 · 27차) · 31450(문화·우주 · 28차) · 31459(개발자·IT · 29차) · 31468(자취·집안일 · 30차). 31·32차(해외여행·교회) 제출 진행 중. <b>NAVER OGQ Market</b>: <b>Vol.1~26 발송 완료</b>(각 24종 · Vol.23 월드푸드·카페디저트 13:45 KST · Vol.24 생활케어·문화·우주 13:53 KST 발송, fulab@naver.com 수신 확인 · Vol.25 개발자·IT 12 + 자취·집안일·분리수거 12 = 24종 · 14:51 KST uid 2114 · Vol.26 해외여행·공항 12 + 교회·기독교 안부 12 = 24종 · 15:35 KST uid 2115 · 누적 624종 · Vol.27 성당·사찰·평화 24종 진행 중). 승인된 팩은 아직 없습니다. <a href=\"/cou-stickers.html\">32팩 한 장 정리(영문) &rarr;</a></p>"),
    ("<b>Stipop Studio</b>: <b>26팩 Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266(멕시코) · 31279(새싹 유머·텐션) · 31289(203040 남성) · 31301(2030 여성 직장인) · 31332(405060 가족) · 31341(1020 Z세대) · 31397(병원·회복) · 31408(드라이브·주차)",
     "<b>Stipop Studio</b>: <b>30팩 Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266(멕시코) · 31279(새싹 유머·텐션) · 31289(203040 남성) · 31301(2030 여성 직장인) · 31332(405060 가족) · 31341(1020 Z세대) · 31397(병원·회복) · 31408(드라이브·주차) · 31442(생활·쇼핑·케어) · 31450(문화·우주) · 31459(개발자·IT) · 31468(자취·집안일)"),
    ("<h2 id=\"cou-sticker-packs-1220\">쿠우 디지털 스티커팩 2026-12-20 신규 17종 · Payhip 라이브</h2>",
     "<h2 id=\"cou-sticker-packs-1220\">쿠우 디지털 스티커팩 2026-12-20 신규 20종 · Payhip 라이브</h2>"),
    ("12월 20일 Payhip에 새로 라이브된 쿠우(COU Panda) 16종 스티커팩 17종입니다.",
     "12월 20일 Payhip에 새로 라이브된 쿠우(COU Panda) 16종 스티커팩 20종입니다."),
    (" · 1020 Z세대·시험·알바·밈 7종입니다. 정가 US$2.99이며 결제 화면에 런칭 코드를 넣으면 US$0.99(선착순 100명 · 팩마다 코드 하나)입니다. 전체 29팩은",
     " · 1020 Z세대·시험·알바·밈 · 새싹 게이머·밤샘·야식·게임 리액션 · 새싹 쇼핑·플렉스·택배 언박싱·짠테크 · 새싹 반려동물·댕냥이 집사 3종을 더한 20종입니다. 정가 US$2.99이며 결제 화면에 런칭 코드를 넣으면 US$0.99(선착순 100명 · 팩마다 코드 하나)입니다. 전체 32팩은"),
    ("2026-12-20 10:34~14:05 KST 이쪽 reader·브라우저 실측 기준입니다. 정가 US$2.99 · 런칭 코드 → US$0.99(US$2 할인 · 선착순 100명). 2030 여성 직장인(5c4HU · OFFICE2030) · 405060 가족(0dqo7 · FAMILY99) · 1020 Z세대(5asRL · GENZ99) 3종은 14:05 KST 이쪽 브라우저 실측 200입니다(ZIP 18MB·9MB·10MB).",
     "2026-12-20 10:34~15:41 KST 이쪽 reader·브라우저 실측 기준입니다. 정가 US$2.99 · 런칭 코드 → US$0.99(US$2 할인 · 선착순 100명). 2030 여성 직장인(5c4HU · OFFICE2030) · 405060 가족(0dqo7 · FAMILY99) · 1020 Z세대(5asRL · GENZ99) 3종은 14:05 KST 이쪽 브라우저 실측 200입니다(ZIP 18MB·9MB·10MB). 새싹 게이머(steWT · GAMER99 · ZIP 10MB) · 새싹 쇼핑(WfrlG · SHOP99 · ZIP 10MB) · 새싹 반려동물 집사(M3XWF · PAW99 · ZIP 15MB · 투명 PNG + 흰 배경 JPG + 흰 테두리 512) 3종은 15:41 KST 이쪽 브라우저 실측 200입니다."),
    # KDP ASIN
    ("(Title ID A3M06XH7ATK2IU · ¥680 · 70% 인세 · 11:12:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인",
     "(Title ID A3M06XH7ATK2IU · ASIN <a href=\"https://www.amazon.co.jp/dp/B0HV2Z85FP\" target=\"_blank\" rel=\"noopener\">B0HV2Z85FP</a> · ¥680 · 70% 인세 · 11:12:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인"),
    ("KDP Select 미가입 비독점 · Title ID A2RR7445OEFFK0 · 11:42:45 KST KDP 메일 확인 · uid 2102)",
     "KDP Select 미가입 비독점 · Title ID A2RR7445OEFFK0 · ASIN <a href=\"https://www.amazon.com/dp/B0HTQT9R3Y\" target=\"_blank\" rel=\"noopener\">B0HTQT9R3Y</a> · 11:42:45 KST KDP 메일 확인 · uid 2102)"),
    ("<b>라이브</b>(Title ID 0796NTK99EQ · ISBN 9798154427736 · $12.99 · 60% 인세 $4.95 · 12:17:15 KST KDP 「Your paperback book has been published!」 메일 확인",
     "<b>라이브</b>(Title ID 0796NTK99EQ · ASIN <a href=\"https://www.amazon.com/dp/B0HWZNKHXS\" target=\"_blank\" rel=\"noopener\">B0HWZNKHXS</a> · ISBN 9798154427736 · $12.99 · 60% 인세 $4.95 · 12:17:15 KST KDP 「Your paperback book has been published!」 메일 확인"),
    ("ISBN 9798154433881 · $12.99 · 60% 인세 $4.95)은 In review입니다.</p>",
     "ISBN 9798154433881 · $12.99 · 60% 인세 $4.95)은 In review입니다. 64회차(14:30) 통합 점검에서 Live 3종의 아마존 ASIN이 확정됐고 — 2026-12-20 15:44 KST 이쪽 아마존 상품 페이지에서도 확인했습니다(初雪 B0HV2Z85FP Kindle Amazon.co.jp ¥680 · MacBook &amp; iPad Field Kit B0HTQT9R3Y Kindle · Hangul Warm-Ups B0HWZNKHXS Paperback $12.99) — K-Culture Calm 1종만 In review를 유지합니다.</p>"),
], "books")
# insert 3 rows after GENZ row
if "payhip.com/b/steWT" not in s:
    m = re.search(r'<tr><td><strong>쿠우 1020 Z세대·시험·알바·밈 16종.*?</tr>\n', s, re.S)
    assert m, "books genz row"
    rows = (
        '      <tr><td><strong>새싹 쿠우: 게이머·밤샘·야식·게임 리액션 16종 (Cou Sprout: Gamer &amp; All-Nighter &amp; Midnight Snack)</strong></td><td>헤드폰 집중 · 승리 왕관 트로피 · 패배 비구름 · 렉 분노 · 새벽 2시 컵라면 · 치킨 콜라 쟁반 · 에너지 드링크 · 광클 연타 · 매칭 졸음 · 가챠 잭팟 · 빈 지갑 · 나이스 플레이 · 스트레칭 · 일출 깜짝 · 담요 속 게임 · 한 판만 · 투명 PNG 1024×1024 (아이보리 다이컷 테두리) + 흰 테두리 채팅 512 (PNG 32장) · ZIP 10MB</td><td>US$2.99 · 코드 <b>GAMER99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/steWT?' + UTM + 'books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>새싹 쿠우: 쇼핑·플렉스·택배 언박싱·짠테크 16종 (Cou Sprout: Shopping Haul &amp; Flex &amp; Smart Thrifty)</strong></td><td>카트 산더미 · 결제 버튼 앞 고민 · 플렉스 런웨이 포즈 · 텅 빈 저금통 · 택배 상자 산 · 언박싱 설렘 · 별 코인 저축 · 완판 절망 · 알뜰 발견 · 충동구매 후회 · 반값·무료배송 환호 · 빈 카트 명상 · 위시리스트 망원경 · 1+1 아이스크림 · 월급날 온라인 쇼핑 · 긴 영수증 · 투명 PNG 1024×1024 (아이보리 다이컷 테두리) + 흰 테두리 채팅 512 (PNG 32장) · ZIP 10MB</td><td>US$2.99 · 코드 <b>SHOP99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/WfrlG?' + UTM + 'books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>새싹 쿠우: 반려동물·댕냥이 집사 16종 (Cou Sprout: Pet Butler)</strong></td><td>산책 줄 당김 · 냥이 꾹꾹이 · 짜먹는 간식 · 털 돌돌이 · 고양이 박스 점령 · 흙발 닦기 · 산책 후 뻗음 · 반려동물 셀피 · 간식 눈빛 · 동물병원 긴장 · 현관 환영 · 무릎 위 냥잠 · 머리 박치기 · 새벽 우다다 · 목욕 후 물기 흔들기 · 입양 기념일 케이크 · 투명 PNG 1024×1024 + 흰 배경 JPG 1024×1024 + 흰 테두리 다이컷 512 (PNG·JPG 48장) · ZIP 15MB</td><td>US$2.99 · 코드 <b>PAW99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/M3XWF?' + UTM + 'books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
    )
    s = s[:m.end()] + rows + s[m.end():]
if s != orig:
    write("books.html", s)
    changed["books.html"] = 1

# ================================================================ en-books.html
s = read("en-books.html")
orig = s
s = sub(s, [
    ("<b>Other sticker stores — not on sale there until approved (status as of 20 December 2026, 14:55 KST).</b>",
     "<b>Other sticker stores — not on sale there until approved (status as of 20 December 2026, 15:45 KST).</b>"),
    ("<b>Stipop Studio</b>: <b>26 packs Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 (Mexico) · 31279 (Sprout Humor) · 31289 (203040 Men) · 31301 (Office Woman) · 31332 (405060 Family) · 31341 (1020 Gen Z) · 31397 (Clinic &amp; Recovery) · 31408 (Drive &amp; Parking) · 31424 (World Food Tour) · 31433 (Dessert &amp; Eats). <b>NAVER OGQ Market</b>: <b>Vol.1 to 25 sent</b> (24 stickers each; Vol.23 World Food &amp; Cafe Dessert sent 20 December 2026 13:45 KST and Vol.24 Lifestyle Care &amp; Culture Space 13:53 KST, received in fulab@naver.com; Vol.25 Developer &amp; Home 24 stickers, sent 14:51 KST · uid 2114 · 600 stickers in all). No pack has been approved yet. <a href=\"/cou-stickers.html\">All 29 packs on one page &rarr;</a></p>",
     "<b>Stipop Studio</b>: <b>30 packs Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 (Mexico) · 31279 (Sprout Humor) · 31289 (203040 Men) · 31301 (Office Woman) · 31332 (405060 Family) · 31341 (1020 Gen Z) · 31397 (Clinic &amp; Recovery) · 31408 (Drive &amp; Parking) · 31424 (World Food Tour) · 31433 (Dessert &amp; Eats) · 31442 (Life Shopping Care) · 31450 (Culture Space) · 31459 (Developer IT Meme) · 31468 (Solo Home Chores). Packs 31 and 32 (Overseas Travel &amp; Airport · Church Faith) are being submitted. <b>NAVER OGQ Market</b>: <b>Vol.1 to 26 sent</b> (24 stickers each; Vol.23 World Food &amp; Cafe Dessert sent 20 December 2026 13:45 KST, Vol.24 Lifestyle Care &amp; Culture Space 13:53 KST, Vol.25 Developer &amp; Home 14:51 KST and Vol.26 Overseas Travel &amp; Airport plus Church Faith at 15:35 KST, received in fulab@naver.com · uid 2114 · 2115 · 624 stickers in all). Vol.27 Catholic · Temple · Peace is being sent. No pack has been approved yet. <a href=\"/cou-stickers.html\">All 32 packs on one page &rarr;</a></p>"),
    ("<h2 id=\"cou-sticker-packs-1220\">COU Panda digital sticker packs: seventeen new editions live on Payhip (20 December 2026)</h2>",
     "<h2 id=\"cou-sticker-packs-1220\">COU Panda digital sticker packs: twenty new editions live on Payhip (20 December 2026)</h2>"),
    ("Seventeen new 16-sticker COU Panda packs went live on Payhip on 20 December 2026:",
     "Twenty new 16-sticker COU Panda packs went live on Payhip on 20 December 2026:"),
    ("405060 Family Group Chat &amp; Filial Love and 1020 Gen Z Exam, Part-Time &amp; Meme. List price US$2.99; enter the launch code at checkout to pay US$0.99 (first 100 orders, one code per pack). All 29 packs are on the",
     "405060 Family Group Chat &amp; Filial Love, 1020 Gen Z Exam, Part-Time &amp; Meme, and three more Sprout editions — Gamer &amp; All-Nighter &amp; Midnight Snack, Shopping Haul, Flex &amp; Smart Thrifty, and Pet Butler. List price US$2.99; enter the launch code at checkout to pay US$0.99 (first 100 orders, one code per pack). All 32 packs are on the"),
    ("Checked in our reader and browser on 20 December 2026 (10:34 to 14:05 KST); Office Woman (5c4HU), 405060 Family (0dqo7) and 1020 Gen Z (5asRL) were checked in the browser at 14:05 KST (HTTP 200, ZIP 18 MB · 9 MB · 10 MB).",
     "Checked in our reader and browser on 20 December 2026 (10:34 to 15:41 KST); Office Woman (5c4HU), 405060 Family (0dqo7) and 1020 Gen Z (5asRL) were checked in the browser at 14:05 KST (HTTP 200, ZIP 18 MB · 9 MB · 10 MB); Gamer (steWT · ZIP 10 MB), Shopping (WfrlG · ZIP 10 MB) and Pet Butler (M3XWF · ZIP 15 MB) were checked in the browser at 15:41 KST (HTTP 200)."),
    # KDP ASIN
    ("(Title ID A3M06XH7ATK2IU · ¥680 · 70% royalty · KDP “Your book is available in the Kindle Store!” email at 11:12:45 KST · Naver Mail uid 2099)",
     "(Title ID A3M06XH7ATK2IU · ASIN <a href=\"https://www.amazon.co.jp/dp/B0HV2Z85FP\" target=\"_blank\" rel=\"noopener\">B0HV2Z85FP</a> · ¥680 · 70% royalty · KDP “Your book is available in the Kindle Store!” email at 11:12:45 KST · Naver Mail uid 2099)"),
    ("not in KDP Select · Title ID A2RR7445OEFFK0 · KDP email at 11:42:45 KST · uid 2102)",
     "not in KDP Select · Title ID A2RR7445OEFFK0 · ASIN <a href=\"https://www.amazon.com/dp/B0HTQT9R3Y\" target=\"_blank\" rel=\"noopener\">B0HTQT9R3Y</a> · KDP email at 11:42:45 KST · uid 2102)"),
    ("(Title ID 0796NTK99EQ · Paperback 8.5×11 110 pages · ISBN 9798154427736 · US$12.99 · 60% royalty US$4.95 · KDP “Your paperback book has been published!” email at 12:17:15 KST",
     "(Title ID 0796NTK99EQ · ASIN <a href=\"https://www.amazon.com/dp/B0HWZNKHXS\" target=\"_blank\" rel=\"noopener\">B0HWZNKHXS</a> · Paperback 8.5×11 110 pages · ISBN 9798154427736 · US$12.99 · 60% royalty US$4.95 · KDP “Your paperback book has been published!” email at 12:17:15 KST"),
    ("<em>K-Culture Calm</em> (Title ID 85K9AQNCX11 · Paperback 8.5×8.5 108 pages · ISBN 9798154433881 · US$12.99 · 60% royalty US$4.95).</p>",
     "<em>K-Culture Calm</em> (Title ID 85K9AQNCX11 · Paperback 8.5×8.5 108 pages · ISBN 9798154433881 · US$12.99 · 60% royalty US$4.95). The 14:30 unified check confirmed the Amazon ASINs of the three live titles, verified on the Amazon product pages at 15:44 KST on 20 December 2026 (初雪 B0HV2Z85FP Kindle on Amazon.co.jp at ¥680 · MacBook &amp; iPad Field Kit B0HTQT9R3Y Kindle · Hangul Warm-Ups B0HWZNKHXS Paperback at US$12.99); only K-Culture Calm stays in review.</p>"),
], "en-books")
if "payhip.com/b/steWT" not in s:
    m = re.search(r'<tr><td><strong>Cou Panda: 1020 Gen Z Exam &amp; Part-Time &amp; Meme Digital Sticker Pack.*?</tr>\n', s, re.S)
    assert m, "en-books genz row"
    rows = (
        '      <tr><td><strong>Cou Sprout: Gamer &amp; All-Nighter &amp; Midnight Snack Digital Sticker Pack (16 Kawaii PNGs)</strong></td><td>Headset focus · victory crown trophy · defeat rain cloud · lag rage glare · 2 AM cup noodle · chicken cola tray · energy cans spark · click frenzy · queue doze · gacha jackpot · empty wallet · nice play wink · stretch break · sunrise shock · blanket burrow · one more game · transparent PNG 1024×1024 with ivory-white die-cut border + white-border chat 512 px (32 PNG files) · ZIP 10 MB</td><td>US$2.99 · code <b>GAMER99</b> → <b>US$0.99</b> (first 100 orders)</td><td><a href="https://payhip.com/b/steWT?' + UTM + 'en-books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>Cou Sprout: Shopping Haul &amp; Flex &amp; Smart Thrifty Digital Sticker Pack (16 Kawaii PNGs)</strong></td><td>Cart overload push · checkout button hesitation · flex haul runway pose · empty piggy bank shock · delivery box mountain · unboxing glow · thrift coin star piggy bank · sold out despair · bargain tag wink · impulse buy regret · half price free shipping dance · empty cart meditation · wishlist treasure hunt · one plus one double ice cream · payday online shopping · long receipt ribbon · transparent PNG 1024×1024 with ivory-white die-cut border + white-border chat 512 px (32 PNG files) · ZIP 10 MB</td><td>US$2.99 · code <b>SHOP99</b> → <b>US$0.99</b> (first 100 orders)</td><td><a href="https://payhip.com/b/WfrlG?' + UTM + 'en-books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        '      <tr><td><strong>Cou Sprout: Pet Butler Digital Sticker Pack (16 Kawaii Pet PNGs)</strong></td><td>Walk leash pull · cat knead on my belly · squeeze treat joy · lint roller fur · cat box claim · muddy paw wipe · post-walk sploot · pet selfie · begging puppy eyes · vet day nerves · welcome home puppy · lap cat sleep · cat head bunt · night zoomies · bath shake splash · gotcha day cake · transparent PNG 1024×1024 + white-background JPG 1024×1024 + white-border die-cut 512 px (48 PNG and JPG files) · ZIP 15 MB</td><td>US$2.99 · code <b>PAW99</b> → <b>US$0.99</b> (first 100 orders)</td><td><a href="https://payhip.com/b/M3XWF?' + UTM + 'en-books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
    )
    s = s[:m.end()] + rows + s[m.end():]
if s != orig:
    write("en-books.html", s)
    changed["en-books.html"] = 1

# ================================================================ channels.html
s = read("channels.html")
orig = s
s = sub(s, [
    ("<h2 id=\"cou-sticker-reviews-1219\">쿠우 스티커 팩 심사 제출 — LINE 50팩 · Stipop 26팩 · 네이버 OGQ Vol.1~25 발송 완료 (2026-12-20 14:55 기준)</h2>",
     "<h2 id=\"cou-sticker-reviews-1219\">쿠우 스티커 팩 심사 제출 — LINE 50팩 · Stipop 30팩 · 네이버 OGQ Vol.1~26 발송 완료 (2026-12-20 15:45 기준)</h2>"),
    ("<tr><td><b>Stipop Studio</b> — Reviewing (<b>26팩</b>)</td>",
     "<tr><td><b>Stipop Studio</b> — Reviewing (<b>30팩</b>)</td>"),
    (" · <b>31433</b> Dessert &amp; Eats(26차 14:43). studio.stipop.io",
     " · <b>31433</b> Dessert &amp; Eats(26차 14:43) · <b>31442</b> Life Shopping Care(27차 14:54) · <b>31450</b> Culture Space(28차 15:03) · <b>31459</b> Developer IT Meme(29차 15:15) · <b>31468</b> Solo Home Chores(30차 15:24) · 31~32차(해외여행·공항 · 교회·기독교 안부) 제출 진행 중. studio.stipop.io"),
    ("<tr><td><b>네이버 OGQ 마켓</b> — <b>Vol.1~25 발송 완료</b></td><td>각 24종(740×640 · 흰 테두리 · AI 생성(전부) · 네이버 블로그·카페 댓글, 밴드, 채팅+용)을 <b>fulab@naver.com</b>으로 순서대로 발송했습니다. 12월 20일 오후: Vol.23 월드푸드·카페디저트 24종 13:45 KST 발송 · INBOX uid 2112 · Vol.24 생활케어·문화·우주 24종 13:53 KST 발송 · INBOX uid 2113. 누적 576종. Vol.25는 개발자·IT·AI 직장인 12종 + 자취·집안일·분리수거 12종 = 24종으로 12월 20일 14:51 KST에 발송해 INBOX uid 2114 수신을 확인했습니다(누적 600종). 승인된 팩은 아직 없습니다.</td></tr>",
     "<tr><td><b>네이버 OGQ 마켓</b> — <b>Vol.1~26 발송 완료</b></td><td>각 24종(740×640 · 흰 테두리 · AI 생성(전부) · 네이버 블로그·카페 댓글, 밴드, 채팅+용)을 <b>fulab@naver.com</b>으로 순서대로 발송했습니다. 12월 20일 오후: Vol.23 월드푸드·카페디저트 24종 13:45 KST 발송 · INBOX uid 2112 · Vol.24 생활케어·문화·우주 24종 13:53 KST 발송 · INBOX uid 2113 · Vol.25 개발자·IT·AI 직장인 12종 + 자취·집안일·분리수거 12종 = 24종 14:51 KST 발송 · INBOX uid 2114. 누적 600종. Vol.26은 해외여행·공항 12종 + 교회·기독교 안부 12종 = 24종으로 12월 20일 15:35 KST에 발송해 INBOX uid 2115 수신을 확인했습니다(누적 624종). Vol.27 성당·사찰·평화 24종은 발송 진행 중입니다. 승인된 팩은 아직 없습니다.</td></tr>"),
    ("<h2 id=\"sab-1220-morning\">12월 20일 신규 라이브: Payhip 쿠우 스티커팩 17종 · Gumroad 8종(올인원 메가 번들 · 초설 OST 상업용 BGM 팩 · 겨울·온천 · 배경화면 30종 · 2027 플래너 · 30초 감별 체크리스트 · 베트남 한글 교실 패키지 · 군대·충성) · built.indie 픽스유 제품 페이지 · Pinterest 6핀(영상 3 · 신작 3) · KDP Live 3종 · In review 1종 · note.com 제9기사 · dev.to 5315825 (2026-12-20 @ome5 보고 · 이쪽 실측)</h2>",
     "<h2 id=\"sab-1220-morning\">12월 20일 신규 라이브: Payhip 쿠우 스티커팩 20종(GAMER99·SHOP99·PAW99 추가 · 누적 32팩) · Gumroad 8종(올인원 메가 번들 · 초설 OST 상업용 BGM 팩 · 겨울·온천 · 배경화면 30종 · 2027 플래너 · 30초 감별 체크리스트 · 베트남 한글 교실 패키지 · 군대·충성) · built.indie 픽스유 제품 페이지 · Pinterest 6핀(영상 3 · 신작 3) · KDP Live 3종 ASIN 확정(B0HV2Z85FP · B0HTQT9R3Y · B0HWZNKHXS) · In review 1종 · note.com 제9기사 · dev.to 5315825 (2026-12-20 @ome5 보고 · 이쪽 실측)</h2>"),
    ("<tr><td>Amazon KDP · 『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp · Title ID <span class=\"mono\">A3M06XH7ATK2IU</span></td><td><b>Live</b> · 2026-12-20 11:12:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인(Naver Mail uid 2099 · KDP Select 등록 확정) · 09:30 @ome5 제출 · <b>¥680</b> · 70% 인세 · KDP Select 가입 · Launch Previewer 전수 확인 · 쉼표·엠대시·금지 계정 핸들 0건 검수</td></tr>",
     "<tr><td>Amazon KDP · 『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp · Title ID <span class=\"mono\">A3M06XH7ATK2IU</span> · ASIN <span class=\"mono\">B0HV2Z85FP</span></td><td><b>Live</b> · 2026-12-20 11:12:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인(Naver Mail uid 2099 · KDP Select 등록 확정) · 09:30 @ome5 제출 · <b>¥680</b> · 70% 인세 · KDP Select 가입 · Launch Previewer 전수 확인 · 쉼표·엠대시·금지 계정 핸들 0건 검수 · 64회차(14:30) Live ASIN <b>B0HV2Z85FP</b> 확정 · 이쪽 브라우저 15:44 KST amazon.co.jp 「初雪: 静かな夜に届く 132の韓国詩」 Kindle Edition ¥680(JPY 680) 확인</td></tr>"),
    ("<tr><td>Amazon KDP · MacBook &amp; iPad Used Buyer Field Kit · Kindle eBook · Title ID <span class=\"mono\">A2RR7445OEFFK0</span></td><td><b>Live</b> · 2026-12-20 11:42:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인(Naver Mail uid 2102) · 10:16 @ome5 제출 · <b>$3.99</b> · 70% 인세 $2.77 · KDP Select 미가입(비독점)</td></tr>",
     "<tr><td>Amazon KDP · MacBook &amp; iPad Used Buyer Field Kit · Kindle eBook · Title ID <span class=\"mono\">A2RR7445OEFFK0</span> · ASIN <span class=\"mono\">B0HTQT9R3Y</span></td><td><b>Live</b> · 2026-12-20 11:42:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인(Naver Mail uid 2102) · 10:16 @ome5 제출 · <b>$3.99</b> · 70% 인세 $2.77 · KDP Select 미가입(비독점) · 64회차(14:30) Live ASIN <b>B0HTQT9R3Y</b> 확정 · 이쪽 15:44 KST amazon.com 200 · Kindle Edition 확인</td></tr>"),
    ("<tr><td>Amazon KDP · Hangul Warm-Ups · Paperback 8.5×11 110쪽 · ISBN 9798154427736 · Title ID <span class=\"mono\">0796NTK99EQ</span></td><td><b>Live</b> · 2026-12-20 12:17:15 KST KDP 「Your paperback book has been published!」 메일 확인(Naver Mail uid 2109) · 10:16 @ome5 제출 · <b>$12.99</b> · 60% 인세 $4.95 · Amazon.com 재고 표시까지 최대 3일</td></tr>",
     "<tr><td>Amazon KDP · Hangul Warm-Ups · Paperback 8.5×11 110쪽 · ISBN 9798154427736 · Title ID <span class=\"mono\">0796NTK99EQ</span> · ASIN <span class=\"mono\">B0HWZNKHXS</span></td><td><b>Live</b> · 2026-12-20 12:17:15 KST KDP 「Your paperback book has been published!」 메일 확인(Naver Mail uid 2109) · 10:16 @ome5 제출 · <b>$12.99</b> · 60% 인세 $4.95 · Amazon.com 재고 표시까지 최대 3일 · 64회차(14:30) Live ASIN <b>B0HWZNKHXS</b> 확정 · 이쪽 15:44 KST amazon.com 200 · Paperback $12.99 확인</td></tr>"),
    ("<tr><td>Amazon KDP · K-Culture Calm · Paperback 8.5×8.5 108쪽 · ISBN 9798154433881 · Title ID <span class=\"mono\">85K9AQNCX11</span></td><td><b>In review</b> · 2026-12-20 10:16 @ome5 보고 · <b>In review</b> · <b>$12.99</b> · 60% 인세 $4.95</td></tr>",
     "<tr><td>Amazon KDP · K-Culture Calm · Paperback 8.5×8.5 108쪽 · ISBN 9798154433881 · Title ID <span class=\"mono\">85K9AQNCX11</span></td><td><b>In review</b> · 2026-12-20 10:16 @ome5 보고 · 64회차(14:30)에서도 <b>In review</b> 유지 · <b>$12.99</b> · 60% 인세 $4.95</td></tr>"),
    ("<tr><td>스티커 · 이모티콘 심사 현황 (2026-12-20 14:55 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)</td>",
     "<tr><td>스티커 · 이모티콘 심사 현황 (2026-12-20 15:45 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)</td>"),
    ("<b>Stipop Studio</b>: <b>26팩 Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266(멕시코) · 31279(새싹 유머·텐션) · 31289(203040 남성) · 31301(2030 여성 직장인) · 31332(405060 가족) · 31341(1020 Z세대) · 31397(병원·회복) · 31408(드라이브·주차) · 31424(월드푸드) · 31433(카페·디저트). <b>NAVER OGQ Market</b>: <b>Vol.1~25 발송 완료</b>(각 24종 · Vol.23 월드푸드·카페디저트 13:45 KST · Vol.24 생활케어·문화·우주 13:53 KST 발송, fulab@naver.com 수신 확인 · Vol.25 개발자·IT 12 + 자취·집안일·분리수거 12 = 24종). 승인된 팩은 아직 없습니다.</td></tr>",
     "<b>Stipop Studio</b>: <b>30팩 Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266(멕시코) · 31279(새싹 유머·텐션) · 31289(203040 남성) · 31301(2030 여성 직장인) · 31332(405060 가족) · 31341(1020 Z세대) · 31397(병원·회복) · 31408(드라이브·주차) · 31424(월드푸드) · 31433(카페·디저트) · 31442(생활·쇼핑·케어 27차) · 31450(문화·우주 28차) · 31459(개발자·IT 29차) · 31468(자취·집안일 30차) · 31~32차(해외여행·교회) 진행 중. <b>NAVER OGQ Market</b>: <b>Vol.1~26 발송 완료</b>(각 24종 · Vol.23 월드푸드·카페디저트 13:45 KST · Vol.24 생활케어·문화·우주 13:53 KST 발송, fulab@naver.com 수신 확인 · Vol.25 개발자·IT 12 + 자취·집안일·분리수거 12 = 24종 14:51 KST uid 2114 · Vol.26 해외여행·공항 12 + 교회·기독교 안부 12 = 24종 15:35 KST uid 2115 · 누적 624종 · Vol.27 성당·사찰·평화 24종 진행 중). 승인된 팩은 아직 없습니다.</td></tr>"),
], "channels")
# insert 3 new Payhip rows after 5asRL row
if "payhip.com/b/steWT" not in s:
    m = re.search(r'<tr><td><a href="https://payhip\.com/b/5asRL".*?</tr>\n', s, re.S)
    assert m, "channels genz row"
    rows = (
        '<tr><td><a href="https://payhip.com/b/steWT" target="_blank" rel="noopener">Payhip · 새싹 쿠우: 게이머·밤샘·야식·게임 리액션 16종 (Cou Sprout: Gamer &amp; All-Nighter &amp; Midnight Snack) (steWT)</a></td><td>2026-12-20 라이브 · 이쪽 브라우저 15:41 KST <b>200</b> · ZIP 10MB · LINE 38호 50372779 심사 대기 · 정가 <b>US$2.99</b> · 런칭 코드 <b>GAMER99</b> → <b>US$0.99</b> (US$2 할인 · 선착순 100명) · 헤드폰 집중 · 승리 왕관 트로피 · 패배 비구름 · 렉 분노 · 새벽 2시 컵라면 · 치킨 콜라 쟁반 · 에너지 드링크 · 광클 연타 · 매칭 졸음 · 가챠 잭팟 · 빈 지갑 · 나이스 플레이 · 스트레칭 · 일출 깜짝 · 담요 속 게임 · 한 판만 · 투명 PNG 1024×1024 (아이보리 다이컷 테두리) + 흰 테두리 채팅 512 (PNG 32장) · 공식 사이트: <a href="/cou-stickers.html#cou">cou-stickers.html</a> · <a href="/#cou">index.html#cou</a> · <a href="/books.html#cou-sticker-packs-1220">books.html</a></td></tr>\n'
        '<tr><td><a href="https://payhip.com/b/WfrlG" target="_blank" rel="noopener">Payhip · 새싹 쿠우: 쇼핑·플렉스·택배 언박싱·짠테크 16종 (Cou Sprout: Shopping Haul &amp; Flex &amp; Smart Thrifty) (WfrlG)</a></td><td>2026-12-20 라이브 · 이쪽 브라우저 15:41 KST <b>200</b> · ZIP 10MB · LINE 39호 50373015 심사 대기 · 정가 <b>US$2.99</b> · 런칭 코드 <b>SHOP99</b> → <b>US$0.99</b> (US$2 할인 · 선착순 100명) · 카트 산더미 · 결제 버튼 앞 고민 · 플렉스 런웨이 포즈 · 텅 빈 저금통 · 택배 상자 산 · 언박싱 설렘 · 별 코인 저축 · 완판 절망 · 알뜰 발견 · 충동구매 후회 · 반값·무료배송 환호 · 빈 카트 명상 · 위시리스트 망원경 · 1+1 아이스크림 · 월급날 온라인 쇼핑 · 긴 영수증 · 투명 PNG 1024×1024 (아이보리 다이컷 테두리) + 흰 테두리 채팅 512 (PNG 32장) · 공식 사이트: <a href="/cou-stickers.html#cou">cou-stickers.html</a> · <a href="/#cou">index.html#cou</a> · <a href="/books.html#cou-sticker-packs-1220">books.html</a></td></tr>\n'
        '<tr><td><a href="https://payhip.com/b/M3XWF" target="_blank" rel="noopener">Payhip · 새싹 쿠우: 반려동물·댕냥이 집사 16종 (Cou Sprout: Pet Butler) (M3XWF)</a></td><td>2026-12-20 라이브 · 이쪽 브라우저 15:41 KST <b>200</b> · ZIP 15MB · LINE 40호 50373434 심사 대기 · 정가 <b>US$2.99</b> · 런칭 코드 <b>PAW99</b> → <b>US$0.99</b> (US$2 할인 · 선착순 100명) · 산책 줄 당김 · 냥이 꾹꾹이 · 짜먹는 간식 · 털 돌돌이 · 고양이 박스 점령 · 흙발 닦기 · 산책 후 뻗음 · 반려동물 셀피 · 간식 눈빛 · 동물병원 긴장 · 현관 환영 · 무릎 위 냥잠 · 머리 박치기 · 새벽 우다다 · 목욕 후 물기 흔들기 · 입양 기념일 케이크 · 투명 PNG 1024×1024 + 흰 배경 JPG 1024×1024 + 흰 테두리 다이컷 512 (PNG·JPG 48장) · 공식 사이트: <a href="/cou-stickers.html#cou">cou-stickers.html</a> · <a href="/#cou">index.html#cou</a> · <a href="/books.html#cou-sticker-packs-1220">books.html</a></td></tr>\n'
    )
    s = s[:m.end()] + rows + s[m.end():]
if s != orig:
    write("channels.html", s)
    changed["channels.html"] = 1

# ================================================================ llms.txt
s = read("llms.txt")
orig = s
# ASIN additions across all KDP mentions
for a, b in (("Title ID A3M06XH7ATK2IU", "Title ID A3M06XH7ATK2IU · ASIN B0HV2Z85FP"),
             ("Title ID A2RR7445OEFFK0", "Title ID A2RR7445OEFFK0 · ASIN B0HTQT9R3Y"),
             ("Title ID 0796NTK99EQ", "Title ID 0796NTK99EQ · ASIN B0HWZNKHXS")):
    if b not in s:
        s = s.replace(a, b)
SEC6 = """## 2026-12-20 (6) KDP Live ASIN 3종(初雪 B0HV2Z85FP · MacBook &amp; iPad Field Kit B0HTQT9R3Y · Hangul Warm-Ups B0HWZNKHXS) · Payhip 쿠우 스티커팩 3종(GAMER99 steWT · SHOP99 WfrlG · PAW99 M3XWF · 누적 32팩) · 스티커 현황 LINE 50 · Stipop 30 · OGQ Vol.26 발송 완료

- **Amazon KDP Live ASIN 3종 (2026-12-20 64회차 14:30 통합 점검 · 이쪽 15:44 KST 아마존 상품 페이지 확인)**
  - 🇯🇵 **『初雪: 静かな夜に届く 132の韓国詩』 (일본어판) Kindle · Amazon.co.jp ¥680 · KDP Select · ASIN B0HV2Z85FP** (Title ID A3M06XH7ATK2IU) https://www.amazon.co.jp/dp/B0HV2Z85FP · 2026-12-20 발매
  - 🛠️ **MacBook &amp; iPad Used Buyer Field Kit Kindle · $3.99 · ASIN B0HTQT9R3Y** (Title ID A2RR7445OEFFK0) https://www.amazon.com/dp/B0HTQT9R3Y · Kindle Edition
  - 📘 **Hangul Warm-Ups Paperback 8.5×11 110쪽 · ISBN 9798154427736 · $12.99 · ASIN B0HWZNKHXS** (Title ID 0796NTK99EQ) https://www.amazon.com/dp/B0HWZNKHXS · Paperback $12.99
  - K-Culture Calm (Title ID 85K9AQNCX11)만 In review 유지 · Live 3종 대상 Pinterest 직링크 핀 3건(…451052 · …451081 · …451110) 발행.
- **Payhip 쿠우 스티커팩 3종 라이브 (이쪽 브라우저 15:41 KST 200 · 정가 US$2.99 · 런칭 코드 → US$0.99 · 선착순 100명 · 누적 32팩)**
  - 🎮 **Cou Sprout: Gamer &amp; All-Nighter &amp; Midnight Snack Digital Sticker Pack (16 Kawaii PNGs)** https://payhip.com/b/steWT · `GAMER99` → US$0.99 · ZIP 10MB · LINE 38호 50372779 심사 대기
  - 🛍️ **Cou Sprout: Shopping Haul &amp; Flex &amp; Smart Thrifty Digital Sticker Pack (16 Kawaii PNGs)** https://payhip.com/b/WfrlG · `SHOP99` → US$0.99 · ZIP 10MB · LINE 39호 50373015 심사 대기
  - 🐶 **Cou Sprout: Pet Butler Digital Sticker Pack (16 Kawaii Pet PNGs)** https://payhip.com/b/M3XWF · `PAW99` → US$0.99 · ZIP 15MB · LINE 40호 50373434 심사 대기
  - 공식 사이트: https://newlife0214509-ome.github.io/cou-stickers.html · https://newlife0214509-ome.github.io/#cou · https://newlife0214509-ome.github.io/books.html#cou-sticker-packs-1220 · https://newlife0214509-ome.github.io/en-books.html#cou-sticker-packs-1220 · https://newlife0214509-ome.github.io/channels.html#sab-1220-morning
- **스티커·이모티콘 심사 현황 (2026-12-20 15:45 기준)**
  - LINE Creators Market: **50팩 審査待ち** (12-20 35~50호 추가 · 오늘 30/30회 한도 소진 · 51호부터 12-21 00:00 리셋 뒤)
  - Stipop Studio: **30팩 Reviewing** (30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 Mexico · 31279 Sprout Humor · 31289 203040 Men · 31301 Office Woman · 31332 405060 Family · 31341 1020 Gen Z · 31397 Clinic &amp; Recovery · 31408 Drive &amp; Parking · 31424 World Food Tour · 31433 Dessert &amp; Eats · 31442 Life Shopping Care(27차) · 31450 Culture Space(28차) · 31459 Developer IT Meme(29차) · 31468 Solo Home Chores(30차)) · 31·32차(해외여행·공항 · 교회·기독교 안부) 제출 진행 중
  - NAVER OGQ Market: **Vol.1~26 발송 완료** (각 24종 · Vol.26 해외여행·공항 12 + 교회·기독교 안부 12 = 24종 · 15:35 KST uid 2115 · 누적 624종 · Vol.27 성당·사찰·평화 24종 진행 중 · 승인된 팩 0)

"""
if "## 2026-12-20 (6) KDP Live ASIN 3종" not in s:
    anchor = "\n## 매장 요약\n"
    assert s.count(anchor) == 1
    s = s.replace(anchor, "\n" + SEC6 + anchor, 1)
NEWS6 = ("- 2026-12-20 (6) · **KDP Live ASIN 3종 확정 · Payhip 쿠우 스티커팩 3종 라이브(누적 32팩) · 스티커 현황 LINE 50팩 · Stipop 30팩 · OGQ Vol.1~26 발송 완료**: "
         "🇯🇵 『初雪: 静かな夜に届く 132の韓国詩』 https://www.amazon.co.jp/dp/B0HV2Z85FP (B0HV2Z85FP · ¥680 · KDP Select) · "
         "🛠️ MacBook & iPad Used Buyer Field Kit https://www.amazon.com/dp/B0HTQT9R3Y (B0HTQT9R3Y · $3.99 Kindle) · "
         "📘 Hangul Warm-Ups https://www.amazon.com/dp/B0HWZNKHXS (B0HWZNKHXS · $12.99 Paperback) · "
         "🎮 새싹 쿠우 게이머·밤샘·야식 https://payhip.com/b/steWT (GAMER99 → US$0.99) · "
         "🛍️ 쇼핑·플렉스·짠테크 https://payhip.com/b/WfrlG (SHOP99 → US$0.99) · "
         "🐶 반려동물·댕냥이 집사 https://payhip.com/b/M3XWF (PAW99 → US$0.99) — 전부 정가 US$2.99 · 선착순 100명(이쪽 브라우저 15:41 KST 200) · "
         "Stipop 30팩 Reviewing(31442 · 31450 · 31459 · 31468 추가) · OGQ Vol.26 15:35 KST uid 2115 · 누적 624종 · Vol.27 진행 중. "
         "공식 사이트 cou-stickers.html 32팩 · index.html#cou · books/en-books 20종 · channels.html#sab-1220-morning · llms/llms-full 갱신.\n")
if "2026-12-20 (6) · **KDP Live ASIN 3종 확정" not in s:
    m = re.search(r"- 2026-12-20 \(5\) · \*\*Gumroad 신규 라이브 5종[^\n]*\n", s)
    assert m, "llms news (5)"
    s = s[:m.end()] + "\n" + NEWS6 + s[m.end():]
if s != orig:
    write("llms.txt", s)
    changed["llms.txt"] = 1

# ================================================================ llms-full.txt
s = read("llms-full.txt")
orig = s
for a, b in (("Title ID A3M06XH7ATK2IU", "Title ID A3M06XH7ATK2IU · ASIN B0HV2Z85FP"),
             ("Title ID A2RR7445OEFFK0", "Title ID A2RR7445OEFFK0 · ASIN B0HTQT9R3Y"),
             ("Title ID 0796NTK99EQ", "Title ID 0796NTK99EQ · ASIN B0HWZNKHXS")):
    if b not in s:
        s = s.replace(a, b)
FULL6 = """
### 2026-12-20 (6) · KDP Live ASIN 3종(初雪 B0HV2Z85FP · MacBook & iPad Field Kit B0HTQT9R3Y · Hangul Warm-Ups B0HWZNKHXS) · Payhip 쿠우 스티커팩 3종(GAMER99 · SHOP99 · PAW99 · 누적 32팩) · 스티커 현황 LINE 50팩 · Stipop 30팩 · OGQ Vol.1~26 발송 완료

**1. Amazon KDP Live ASIN 3종 (2026-12-20 64회차 14:30 통합 점검 · 이쪽 15:44 KST 아마존 상품 페이지 확인)**

- 🇯🇵 『初雪: 静かな夜に届く 132の韓国詩』 (일본어판) · Kindle · Amazon.co.jp ¥680 · KDP Select · ASIN B0HV2Z85FP (Title ID A3M06XH7ATK2IU) https://www.amazon.co.jp/dp/B0HV2Z85FP
- 🛠️ MacBook & iPad Used Buyer Field Kit · Kindle · $3.99 · ASIN B0HTQT9R3Y (Title ID A2RR7445OEFFK0) https://www.amazon.com/dp/B0HTQT9R3Y
- 📘 Hangul Warm-Ups · Paperback 8.5×11 110쪽 · ISBN 9798154427736 · $12.99 · ASIN B0HWZNKHXS (Title ID 0796NTK99EQ) https://www.amazon.com/dp/B0HWZNKHXS
- K-Culture Calm (Title ID 85K9AQNCX11)만 In review 유지 · Live 3종 대상 Pinterest 직링크 핀 3건(…451052 · …451081 · …451110) 발행

**2. Payhip 쿠우 스티커팩 3종 라이브 (이쪽 브라우저 15:41 KST 200 · 정가 US$2.99 → 런칭 코드 US$0.99 · 선착순 100명 · 누적 32팩)**

- 🎮 Cou Sprout: Gamer & All-Nighter & Midnight Snack Digital Sticker Pack (16 Kawaii PNGs) https://payhip.com/b/steWT · GAMER99 → US$0.99 · ZIP 10MB · LINE 38호 50372779 심사 대기
- 🛍️ Cou Sprout: Shopping Haul & Flex & Smart Thrifty Digital Sticker Pack (16 Kawaii PNGs) https://payhip.com/b/WfrlG · SHOP99 → US$0.99 · ZIP 10MB · LINE 39호 50373015 심사 대기
- 🐶 Cou Sprout: Pet Butler Digital Sticker Pack (16 Kawaii Pet PNGs) https://payhip.com/b/M3XWF · PAW99 → US$0.99 · ZIP 15MB · LINE 40호 50373434 심사 대기

**3. 스티커·이모티콘 심사 현황 (2026-12-20 15:45 기준)**

- LINE Creators Market: **50팩 審査待ち** (12-20 35~50호 추가 · 오늘 30/30회 한도 소진 · 51호부터 12-21 00:00 리셋 뒤)
- Stipop Studio: **30팩 Reviewing** (30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 Mexico · 31279 Sprout Humor · 31289 203040 Men's Moments · 31301 Office Woman · 31332 405060 Family Love · 31341 1020 Gen Z Moments · 31397 Clinic & Recovery · 31408 Drive & Parking · 31424 World Food Tour · 31433 Dessert & Eats · 31442 Life Shopping Care(27차 14:54) · 31450 Culture Space(28차 15:03) · 31459 Developer IT Meme(29차 15:15) · 31468 Solo Home Chores(30차 15:24)) · 31·32차(해외여행·공항 · 교회·기독교 안부) 제출 진행 중
- NAVER OGQ Market: **Vol.1~26 발송 완료** (각 24종 · Vol.26 해외여행·공항 12 + 교회·기독교 안부 12 = 24종 · 15:35 KST uid 2115 · 누적 624종 · Vol.27 성당·사찰·평화 24종 진행 중 · 승인된 팩 0)

**4. 반영 페이지**

- cou-stickers.html(32팩 · 신규 3행 · 세대별·일상 탭 카드 3종 Gamer/Shopping/Pet Butler · #cou-review-status 15:45) · index.html#cou(밴드 신작 20종 · 탭 재생성) · books.html#cou-sticker-packs-1220(20종) · en-books.html#cou-sticker-packs-1220(20종) · books/en-books KDP 문단 ASIN 3종 · channels.html#sab-1220-morning(Payhip 3행 · KDP ASIN · 스티커 현황) · channels.html#cou-sticker-reviews-1219(Stipop 30 · OGQ Vol.26) · llms.txt · llms-full.txt · assets/cou-tab-gamer.jpg · cou-tab-shopping.jpg · cou-tab-pet.jpg
"""
if "### 2026-12-20 (6) · KDP Live ASIN 3종" not in s:
    if not s.endswith("\n"):
        s += "\n"
    s += FULL6
if s != orig:
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1

# ================================================================ sitemap.xml (lastmod check)
s = read("sitemap.xml")
s2 = s
for page in ("index.html", "books.html", "en-books.html", "channels.html", "cou-stickers.html"):
    if page == "index.html":
        loc = "https://newlife0214509-ome.github.io/"
    else:
        loc = "https://newlife0214509-ome.github.io/" + page
    pat = re.compile(r'(<loc>' + re.escape(loc) + r'</loc><lastmod>)([^<]+)(</lastmod>)')
    s2 = pat.sub(lambda m: m.group(1) + "2026-12-20" + m.group(3), s2, count=1)
if s2 != s:
    write("sitemap.xml", s2)
    changed["sitemap.xml"] = 1

print("changed:", changed)
