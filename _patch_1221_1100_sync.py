# -*- coding: utf-8 -*-
"""2026-12-21 11:00 회차 — 멱등 패치.

- 유페이퍼 『초설 : 에센셜』(1237183 · 40편 · 2,900원) **판매 중** (2026-12-21 08:25 승인,
  11:00 KST 공개 페이지 HTTP 200 실측 · 11:01 UCI(ECN) 발급 신청 접수 — 1,000원 U캐쉬)
- KDP 3종 인하 스토어 반영 확인: CHOSEOL B0HTKHCX8T $0.99 · MacBook & iPad Field Kit
  B0HTQT9R3Y $0.99 · 初雪 B0HV2Z85FP ¥99
- Payhip 새싹 쿠우 5종 라이브(YESNO99 R6UcO · SORRY99 NOvfi · SLEEP99 IKUr2 ·
  ANGRY99 1YdMh · CRY99 pSLw0)
- LINE 51~64호 14팩 추가 → 누적 64팩 심사 대기(審査待ち)

대상: book-choseol.html · books.html · en-books.html · channels.html · llms.txt · sitemap.xml
"""
import io
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
changed = {}


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub(s, edits, label):
    """멱등 치환: 새 문구(new)가 이미 있으면 건너뛰고, 아니면 old가 정확히 1번 있어야 한다."""
    for old, new in edits:
        if new in s and old not in s:
            continue
        n = s.count(old)
        assert n == 1, "%s: anchor count %d: %r" % (label, n, old[:120])
        s = s.replace(old, new, 1)
    return s


LINE_51_64_KO = (
    "51호 새싹 애니 1탄 일상·리액션 50409530 · 52호 새싹 애니 2탄 설렘·로맨스 50409622 · "
    "53호 새싹 애니 3탄 굿모닝·굿나잇 50409728 · 54호 월드 푸드 투어 50409856 · "
    "55호 카페·디저트·스트리트푸드 50409994 · 56호 생활·쇼핑·뷰티·케어 50410103 · "
    "57호 문화·캠퍼스·자연·우주 50410194 · 58호 개발자·IT·AI 직장인 50410304 · "
    "59호 자취·집안일·요리 50410472 · 60호 비행기·해외여행 50410644 · "
    "61호 교회·신앙·감사·축복 50410876 · 62호 성당·로사리오·평화 50410974 · "
    "63호 사찰·명상·연꽃 50411097 · 64호 평화·위로·마음챙김 50411197"
)

LINE_51_64_EN = (
    "51 Sprout Animated 1 Everyday &amp; Reaction 50409530 · 52 Sprout Animated 2 Crush &amp; Romance 50409622 · "
    "53 Sprout Animated 3 Good Morning &amp; Night 50409728 · 54 World Food Tour 50409856 · "
    "55 Cafe Dessert Street Food 50409994 · 56 Lifestyle Shopping Beauty Care 50410103 · "
    "57 Culture Campus Nature Space 50410194 · 58 Developer IT AI 50410304 · "
    "59 Solo Home Chores Cooking 50410472 · 60 Flight Overseas Travel 50410644 · "
    "61 Church Faith Gratitude Blessing 50410876 · 62 Catholic Rosary Peace 50410974 · "
    "63 Temple Zen Lotus 50411097 · 64 Peace Comfort Mindfulness 50411197"
)

# ================================================================ books.html
s = read("books.html")
orig = s

s = sub(s, [
    # 1) 책 목록 표 — 『초설 : 에센셜』 행 추가 (시집 『초설』 행 바로 뒤)
    ("Motivated Savages 서점</a></td></tr>",
     "Motivated Savages 서점</a></td></tr>\n"
     "      <tr><td><strong>『초설 : 에센셜』</strong></td><td>132편 중 가장 사랑받은 40편 · 6부 · 전자책 68쪽 · 1부 무료 미리보기</td><td>유페이퍼 <b>2,900원</b>(2026-12-21 판매 중 · EPUB) · UCI(ECN) 발급 신청 12-21 접수(승인 대기)</td><td><a href=\"https://loveinus.upaper.kr/content/1237183\" target=\"_blank\" rel=\"noopener\">유페이퍼</a> · <a href=\"/book-choseol.html\">국문 페이지</a></td></tr>"),

    # 2) 유페이퍼 카드 — 판매 13종
    ("<b>판매 중 12종</b> — 『초설』 4,900원(1233232, 2026-12-18 14:50 승인) · ",
     "<b>판매 중 13종</b> — 『초설』 4,900원(1233232, 2026-12-18 14:50 승인) · 『초설 : 에센셜』 2,900원(1237183, 2026-12-21 판매 중 · 40편 보급판) · "),
    ("2026-12-18 14:50 『초설』 4,900원(1233232) 승인(같은 날 14:50~14:52 쿠우 5종도 일괄 승인)으로 <b>유페이퍼 판매 12종</b>이 됐습니다. (2026-12-18 14:52 실측)",
     "2026-12-18 14:50 『초설』 4,900원(1233232) 승인(같은 날 14:50~14:52 쿠우 5종도 일괄 승인)으로 <b>유페이퍼 판매 12종</b>이 됐습니다. (2026-12-18 14:52 실측) 이어 2026-12-21 08:25 『초설 : 에센셜』(1237183 · 40편 · 2,900원)이 판매 승인됐고 11:00 KST 공개 페이지 HTTP 200을 확인해 <b>유페이퍼 판매 13종</b>이 됐습니다(11:01 UCI(ECN) 발급 신청 접수 · 1,000원 U캐쉬)."),

    # 3) 2026-12-21 가격·프로모 업데이트 — KDP 3종 반영 확인 + 에센셜 판매 중
    ("<b>2026-12-21 가격·프로모 업데이트</b> · KDP 3종 가격 인하(최대 72시간 반영): 『CHOSEOL: The First Snow』 Kindle $2.99→<b>$0.99</b> · 『MacBook &amp; iPad Used Buyer Field Kit』 Kindle $3.99→<b>$0.99</b> · 『初雪』 Kindle Amazon.co.jp ¥680→<b>¥99</b> · 『初雪』 KDP Select 무료 프로모션 2026-12-22~12-26(미국 태평양시간 · KST 12-22 17:00~12-27 16:59) 예약. 국내 유페이퍼 『초설 : 에센셜』(40편·2,900원) 2026-12-21 등록·판매신청(승인대기).",
     "<b>2026-12-21 가격·프로모 업데이트</b> · KDP 3종 인하 <b>스토어 반영 확인</b>(amazon.com 실측 11:05 KST $0.99 · @ome5 실측 Amazon.co.jp ¥99): 『CHOSEOL: The First Snow』 Kindle $2.99→<b>$0.99</b> · 『MacBook &amp; iPad Used Buyer Field Kit』 Kindle $3.99→<b>$0.99</b> · 『初雪』 Kindle Amazon.co.jp ¥680→<b>¥99</b> · 『初雪』 KDP Select 무료 프로모션 2026-12-22~12-26(미국 태평양시간 · KST 12-22 17:00~12-27 16:59) 예약. 국내 유페이퍼 『초설 : 에센셜』(40편·2,900원 · 1237183) <b>2026-12-21 판매 중</b>: <a href=\"https://loveinus.upaper.kr/content/1237183\" target=\"_blank\" rel=\"noopener\">loveinus.upaper.kr/content/1237183</a> · UCI(ECN) 발급 신청 11:01 접수(승인 대기 · 1,000원 U캐쉬 · 통상 약 7일)."),

    # 4) 12-12 메모 괄호 — 반영 확인으로 정정
    ("(CHOSEOL Kindle US$2.99는 그 시점 값 · 2026-12-21 $0.99로 추가 인하 반영 예정, 최대 72시간)",
     "(CHOSEOL Kindle US$2.99는 그 시점 값 · 2026-12-21 $0.99 인하 스토어 반영 확인)"),

    # 5) 스티커 현황 — LINE 64팩
    ("이후 추가 제출로 2026-12-20 현재 총 50팩이 심사 중(審査待ち)입니다.",
     "이후 추가 제출로 2026-12-21 현재 총 64팩이 심사 중(審査待ち)입니다."),
    ("<b>다른 스티커 판매처 — 승인 전에는 판매하지 않습니다(2026-12-20 21:30 기준).</b> <b>LINE 크리에이터스 마켓</b>: <b>50팩 심사 대기</b>(審査待ち) · 12월 20일 35~50호 추가(",
     "<b>다른 스티커 판매처 — 승인 전에는 판매하지 않습니다(2026-12-21 11:00 기준).</b> <b>LINE 크리에이터스 마켓</b>: <b>64팩 심사 대기</b>(審査待ち) · 12월 20일 35~50호 추가("),
    ("50호 드라이브·주차 50377477). 오늘 일일 한도 30/30회 소진, 51호부터 12월 21일 00:00 리셋 뒤 이어 올립니다. <b>Stipop Studio</b>:",
     "50호 드라이브·주차 50377477) · 12월 21일 51~64호 추가(" + LINE_51_64_KO + "). 12월 21일 요청 14/30회 사용. <b>Stipop Studio</b>:"),
], "books.html")

NEW_KO_SECTION = """  <h2 id="cou-sticker-packs-1221">쿠우 새싹 스티커팩 2026-12-21 신규 5종 · Payhip 라이브</h2>
  <p class="lead">12월 21일 Payhip에 새로 라이브된 새싹 쿠우 16종 스티커팩 5종입니다(@ome5 등록·검증 보고). 정가 US$2.99이며 결제 화면에 런칭 코드를 넣으면 US$0.99(선착순 100명 · 팩마다 코드 하나)입니다. 전체 37팩은 <a href="/cou-stickers.html">쿠우 스티커 허브</a>와 <a href="/#cou">메인 홈 쿠우 탭</a>에서 볼 수 있습니다.</p>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">
    <thead><tr><th>스티커팩</th><th>수록</th><th>가격 · 런칭 코드</th><th>구매</th></tr></thead>
    <tbody>
      <tr><td><strong>새싹 쿠우: 글로벌 Yes/No·OK·좋아요 16종 (Cou Sprout: Yes or No &amp; Okay &amp; Refuse)</strong></td><td>Yes·No·OK·좋아요·거절 리액션 16종 · 투명 PNG 1024×1024 + 흰 테두리 다이컷 512</td><td>US$2.99 · 코드 <b>YESNO99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/R6UcO" target="_blank" rel="noopener">Payhip</a></td></tr>
      <tr><td><strong>새싹 쿠우: 사과·미안·고개숙임 16종 (Cou Sprout: Sorry &amp; Apology)</strong></td><td>사과·미안·화해 리액션 16종 · 투명 PNG 1024×1024 + 흰 테두리 다이컷 512</td><td>US$2.99 · 코드 <b>SORRY99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/NOvfi" target="_blank" rel="noopener">Payhip</a></td></tr>
      <tr><td><strong>새싹 쿠우: 힐링·딥슬립·마음챙김 16종 (Cou Sprout: Healing, Deep Sleep &amp; Mindfulness)</strong></td><td>딥슬립·캐모마일 티·캔들 명상·요가·빗소리 창가·셀프 포옹·디톡스·반신욕·구름 위·기지개·심호흡·양말·안대·끄덕·별 보기·아침 미소 16종 · 투명 PNG 1024×1024 + 흰 배경 JPG + 흰 테두리 다이컷 512</td><td>US$2.99 · 코드 <b>SLEEP99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/IKUr2" target="_blank" rel="noopener">Payhip</a></td></tr>
      <tr><td><strong>새싹 쿠우: 화남·삐짐·짜증 리액션 16종 (Cou Sprout: Angry &amp; Grumpy)</strong></td><td>화남·삐짐·짜증 리액션 16종 · 투명 PNG 1024×1024 + 흰 테두리 다이컷 512</td><td>US$2.99 · 코드 <b>ANGRY99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/1YdMh" target="_blank" rel="noopener">Payhip</a></td></tr>
      <tr><td><strong>새싹 쿠우: 눈물·감동·응원 16종 (Cou Sprout: Crying &amp; Emotional)</strong></td><td>눈물·감동·응원 리액션 16종 · 투명 PNG 1024×1024 + 흰 테두리 다이컷 512</td><td>US$2.99 · 코드 <b>CRY99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/pSLw0" target="_blank" rel="noopener">Payhip</a></td></tr>
    </tbody>
  </table></div>
  <p class="note" style="margin-top:10px">2026-12-21 @ome5 등록·검증 보고 기준입니다(정가 US$2.99 · 런칭 쿠폰 → US$0.99 체크아웃 실측 · SEO 메타 반영 · r.jina.ai 200). 16종 모두 투명 PNG 1024×1024 px + 흰 테두리 다이컷 512 px이며 그림은 AI 생성 후 손으로 컷아웃·정리했습니다. 쿠우는 오명은의 등록상표 캐릭터(한국 특허청 상표등록 제40-2407604호)입니다.</p>

"""
if 'id="cou-sticker-packs-1221"' not in s:
    anchor = '  <h2 id="redbubble-1219">'
    assert s.count(anchor) == 1
    s = s.replace(anchor, NEW_KO_SECTION + anchor, 1)

if s != orig:
    write("books.html", s)
    changed["books.html"] = 1

# ================================================================ en-books.html
s = read("en-books.html")
orig = s

s = sub(s, [
    # CHOSEOL row 뒤에 한국어 보급판 행
    ("<a href=\"https://www.indiefiction.com/books/choseol-the-first-snow-a-collection-of-poems-myeongeun-oh\" target=\"_blank\" rel=\"noopener\">IndieFiction</a></td></tr>",
     "<a href=\"https://www.indiefiction.com/books/choseol-the-first-snow-a-collection-of-poems-myeongeun-oh\" target=\"_blank\" rel=\"noopener\">IndieFiction</a></td></tr>\n"
     "      <tr><td><strong>초설 : 에센셜 (CHOSEOL: Essential)</strong></td><td>Korean abridged edition · 40 selected poems in six parts · 68 pages · EPUB · free preview of Part 1</td><td>2,900 KRW on Upaper (on sale 21 December 2026) · UCI (ECN) applied 21 Dec (awaiting issue)</td><td><a href=\"https://loveinus.upaper.kr/content/1237183\" target=\"_blank\" rel=\"noopener\">Upaper</a> · <a href=\"/book-choseol.html\">Korean page</a></td></tr>"),

    # 12-21 price update
    ("<b>21 December 2026 price &amp; promotion update</b> · KDP price cuts (may take up to 72 hours to appear): <em>CHOSEOL: The First Snow</em> Kindle US$2.99→<b>US$0.99</b> · <em>MacBook &amp; iPad Used Buyer Field Kit</em> Kindle US$3.99→<b>US$0.99</b> · <em>初雪</em> Kindle on Amazon.co.jp ¥680→<b>¥99</b> · <em>初雪</em> has a KDP Select Free Book Promotion booked for 22–26 December 2026 (US Pacific time; 17:00 KST on 22 Dec – 16:59 KST on 27 Dec). On the Korean side, the UPaper edition 『초설 : 에센셜』 (40 poems, 2,900 KRW) was submitted for approval on 21 December 2026.",
     "<b>21 December 2026 price &amp; promotion update</b> · KDP price cuts <b>confirmed live in the stores</b> (amazon.com US$0.99 checked 11:05 KST; Amazon.co.jp ¥99 reported live by @ome5): <em>CHOSEOL: The First Snow</em> Kindle US$2.99→<b>US$0.99</b> · <em>MacBook &amp; iPad Used Buyer Field Kit</em> Kindle US$3.99→<b>US$0.99</b> · <em>初雪</em> Kindle on Amazon.co.jp ¥680→<b>¥99</b> · <em>初雪</em> has a KDP Select Free Book Promotion booked for 22–26 December 2026 (US Pacific time; 17:00 KST on 22 Dec – 16:59 KST on 27 Dec). On the Korean side, the UPaper edition 『초설 : 에센셜』 (40 poems, 2,900 KRW) is <b>on sale from 21 December 2026</b>: <a href=\"https://loveinus.upaper.kr/content/1237183\" target=\"_blank\" rel=\"noopener\">loveinus.upaper.kr/content/1237183</a> · UCI (ECN) issuance applied at 11:01 KST (1,000 UCash, about 7 days; affiliates follow after issue)."),

    ("(cut to US$0.99 on 21 December 2026; KDP update in review, up to 72 hours)",
     "(cut to US$0.99 on 21 December 2026; live in the store, checked 21 December 2026)"),

    # sticker status
    ("with later submissions the total under review is 50 packs as of 20 December 2026 (審査待ち; not on sale on LINE until approved).",
     "with later submissions the total under review is 64 packs as of 21 December 2026 (審査待ち; not on sale on LINE until approved)."),
    ("<b>Other sticker stores — not on sale there until approved (status as of 20 December 2026, 21:30 KST).</b> <b>LINE Creators Market</b>: <b>50 packs under review</b> (審査待ち) · packs 35 to 50 added on 20 December 2026 (",
     "<b>Other sticker stores — not on sale there until approved (status as of 21 December 2026, 11:00 KST).</b> <b>LINE Creators Market</b>: <b>64 packs under review</b> (審査待ち) · packs 35 to 50 added on 20 December 2026 ("),
    ("50 Drive &amp; Parking 50377477). Today's 30 of 30 daily submissions are used; packs 51 on follow after the midnight reset on 21 December 2026. <b>Stipop Studio</b>:",
     "50 Drive &amp; Parking 50377477) · packs 51 to 64 added on 21 December 2026 (" + LINE_51_64_EN + "). 14 of 30 daily submissions used on 21 December 2026. <b>Stipop Studio</b>:"),

    ("Packs 25 to 28, Indonesia, Mexico, Sprout Humor, 203040 Men, Office Woman, 405060 Family and 1020 Gen Z are under LINE Creators Market review.",
     "All 64 packs are under LINE Creators Market review, including packs 25 to 28, Indonesia, Mexico, Sprout Humor, 203040 Men, Office Woman, 405060 Family, 1020 Gen Z, Gamer, Shopping, Pet Butler and packs 51 to 64 added on 21 December 2026 (three animated Sprout packs, World Food, Dessert, Lifestyle, Culture, Developer, Home, Flight, Church, Catholic, Temple, Peace, plus Yes/No, Sorry, Deep Sleep, Angry and Crying)."),
], "en-books.html")

NEW_EN_SECTION = """  <h2 id="cou-sticker-packs-1221">COU Panda Sprout digital sticker packs: five new editions live on Payhip (21 December 2026)</h2>
  <p class="lead">Five new 16-sticker Sprout editions went live on Payhip on 21 December 2026 (registered and verified by @ome5). List price US$2.99; enter the launch code at checkout for US$0.99 (first 100 orders · one code per pack). All 37 packs are on <a href="/cou-stickers.html">the sticker hub</a> and the <a href="/#cou">home page Cou tab</a>.</p>
  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">
    <thead><tr><th>Sticker pack</th><th>Contents</th><th>Price · launch code</th><th>Buy</th></tr></thead>
    <tbody>
      <tr><td><strong>Cou Sprout: Yes or No &amp; Okay &amp; Refuse — 16 stickers (새싹 쿠우: 글로벌 Yes/No·OK·좋아요 16종)</strong></td><td>Yes, no, okay, like and refuse reactions · 16 transparent PNG 1024×1024 + white-border die-cut 512</td><td>US$2.99 · code <b>YESNO99</b> → <b>US$0.99</b> (first 100)</td><td><a href="https://payhip.com/b/R6UcO" target="_blank" rel="noopener">Payhip</a></td></tr>
      <tr><td><strong>Cou Sprout: Sorry &amp; Apology — 16 stickers (새싹 쿠우: 사과·미안·고개숙임 16종)</strong></td><td>Sorry, apology and make-up reactions · 16 transparent PNG 1024×1024 + white-border die-cut 512</td><td>US$2.99 · code <b>SORRY99</b> → <b>US$0.99</b> (first 100)</td><td><a href="https://payhip.com/b/NOvfi" target="_blank" rel="noopener">Payhip</a></td></tr>
      <tr><td><strong>Cou Sprout: Healing, Deep Sleep &amp; Mindfulness — 16 stickers (새싹 쿠우: 힐링·딥슬립·마음챙김 16종)</strong></td><td>Deep sleep quilt, chamomile tea, candle meditation, yoga, rainy window, self-hug, digital detox, bubble bath, cloud, morning stretch, deep breath, fuzzy socks, sleep mask, nod, stars, morning smile · 16 transparent PNG 1024×1024 + white-background JPG + white-border die-cut 512</td><td>US$2.99 · code <b>SLEEP99</b> → <b>US$0.99</b> (first 100)</td><td><a href="https://payhip.com/b/IKUr2" target="_blank" rel="noopener">Payhip</a></td></tr>
      <tr><td><strong>Cou Sprout: Angry &amp; Grumpy — 16 stickers (새싹 쿠우: 화남·삐짐·짜증 리액션 16종)</strong></td><td>Angry, grumpy and sulky reactions · 16 transparent PNG 1024×1024 + white-border die-cut 512</td><td>US$2.99 · code <b>ANGRY99</b> → <b>US$0.99</b> (first 100)</td><td><a href="https://payhip.com/b/1YdMh" target="_blank" rel="noopener">Payhip</a></td></tr>
      <tr><td><strong>Cou Sprout: Crying &amp; Emotional — 16 stickers (새싹 쿠우: 눈물·감동·응원 16종)</strong></td><td>Crying, touched and cheering reactions · 16 transparent PNG 1024×1024 + white-border die-cut 512</td><td>US$2.99 · code <b>CRY99</b> → <b>US$0.99</b> (first 100)</td><td><a href="https://payhip.com/b/pSLw0" target="_blank" rel="noopener">Payhip</a></td></tr>
    </tbody>
  </table></div>
  <p class="note" style="margin-top:10px">As reported by @ome5 on 21 December 2026 (list US$2.99 · launch coupon → US$0.99 tested at checkout · SEO meta set · r.jina.ai 200). Transparent PNG 1024×1024 px with a white-border die-cut 512 px set; AI-generated art, cut out and cleaned by hand. Cou Panda is Myeongeun Oh's registered trademark character (Korean trademark registration no. 40-2407604).</p>

"""
if 'id="cou-sticker-packs-1221"' not in s:
    anchor = '  <h2 id="redbubble-1219">'
    assert s.count(anchor) == 1
    s = s.replace(anchor, NEW_EN_SECTION + anchor, 1)

if s != orig:
    write("en-books.html", s)
    changed["en-books.html"] = 1

# ================================================================ book-choseol.html
s = read("book-choseol.html")
orig = s

s = sub(s, [
    # 구매 줄 — 에센셜 추가
    ("<a href=\"https://loveinus.upaper.kr/content/1233889\" target=\"_blank\" rel=\"noopener\">필사 노트 2,900원</a> (유페이퍼)</span></li>",
     "<a href=\"https://loveinus.upaper.kr/content/1237183\" target=\"_blank\" rel=\"noopener\">에센셜 2,900원</a> · <a href=\"https://loveinus.upaper.kr/content/1233889\" target=\"_blank\" rel=\"noopener\">필사 노트 2,900원</a> (유페이퍼)</span></li>"),

    # 출간 정보 표 — 보급판 행 추가
    ("<tr><td><b>전자책</b></td><td>유페이퍼</td><td>EPUB 2.0 · 표지·판권 포함</td><td>4,900원</td><td><b>판매 중</b>(2026-12-18 14:50 승인) · 책키 356229 · <a href=\"https://loveinus.upaper.kr/content/1233232\" target=\"_blank\" rel=\"noopener\">유페이퍼에서 보기</a></td></tr>",
     "<tr><td><b>전자책</b></td><td>유페이퍼</td><td>EPUB 2.0 · 132편 · 표지·판권 포함</td><td>4,900원</td><td><b>판매 중</b>(2026-12-18 14:50 승인) · 책키 356229 · <a href=\"https://loveinus.upaper.kr/content/1233232\" target=\"_blank\" rel=\"noopener\">유페이퍼에서 보기</a></td></tr>\n"
     "<tr><td><b>보급판 전자책 『초설 : 에센셜』</b></td><td>유페이퍼</td><td>EPUB · 132편 중 40편 · 6부 · 68쪽 · 1부 미리보기</td><td>2,900원</td><td><b>판매 중</b>(2026-12-21) · 책키 1237183 · UCI(ECN) 발급 신청 12-21(승인 대기) · <a href=\"https://loveinus.upaper.kr/content/1237183\" target=\"_blank\" rel=\"noopener\">유페이퍼에서 보기</a></td></tr>"),

    # 출간 정보 문단 — 보급판 안내 추가
    ("국문 전자책(유페이퍼 4,900원, 12-13 인하)은 2026-12-18 14:50 승인되어 판매 중입니다.</p>",
     "국문 전자책(유페이퍼 4,900원, 12-13 인하)은 2026-12-18 14:50 승인되어 판매 중이고, 132편 가운데 가장 사랑받은 40편을 2,900원으로 묶은 보급판 『초설 : 에센셜』(유페이퍼 1237183)도 2026-12-21 판매를 시작했습니다.</p>"),

    # 버튼 줄 — 에센셜 버튼 추가
    ("      <a class=\"btn primary\" href=\"https://loveinus.upaper.kr/content/1233232\" target=\"_blank\" rel=\"noopener\">국문 전자책 · 4,900원 (유페이퍼)</a>",
     "      <a class=\"btn primary\" href=\"https://loveinus.upaper.kr/content/1237183\" target=\"_blank\" rel=\"noopener\">보급판 초설 : 에센셜 · 2,900원 (유페이퍼)</a>\n"
     "      <a class=\"btn ghost\" href=\"https://loveinus.upaper.kr/content/1233232\" target=\"_blank\" rel=\"noopener\">국문 전자책 전편 · 4,900원 (유페이퍼)</a>"),

    # 본문 안내 문단 — 보급판 언급
    ("국문 종이책은 2026년 12월 11일부터 부크크 서점에서 15,000원에 판매 중이고(ISBN 979-11-12-39743-0), 전자책(유페이퍼 4,900원, 12-13 6,500→4,900 인하)은 2026-12-15 132편 시 제목 양식(.poem h3 굵게·진남색·밑줄)을 통일한 파일로 교체해 재판매신청했고, 2026-12-18 14:50 승인되어 판매 중입니다.",
     "국문 종이책은 2026년 12월 11일부터 부크크 서점에서 15,000원에 판매 중이고(ISBN 979-11-12-39743-0), 전자책(유페이퍼 4,900원, 12-13 6,500→4,900 인하)은 2026-12-15 132편 시 제목 양식(.poem h3 굵게·진남색·밑줄)을 통일한 파일로 교체해 재판매신청했고, 2026-12-18 14:50 승인되어 판매 중입니다. 40편만 골라 가볍게 읽는 보급판 『초설 : 에센셜』도 2026-12-21 유페이퍼에서 2,900원에 판매를 시작했습니다."),
], "book-choseol.html")

if s != orig:
    write("book-choseol.html", s)
    changed["book-choseol.html"] = 1

# ================================================================ channels.html
s = read("channels.html")
orig = s

s = sub(s, [
    ("<h2 id=\"cou-sticker-reviews-1219\">쿠우 스티커 팩 심사 제출 — LINE 50팩 · Stipop 45팩 · 네이버 OGQ Vol.1~30 발송·업로드 완료 (2026-12-20 21:30 기준)</h2>",
     "<h2 id=\"cou-sticker-reviews-1219\">쿠우 스티커 팩 심사 제출 — LINE 64팩 · Stipop 45팩 · 네이버 OGQ Vol.1~30 발송·업로드 완료 (2026-12-21 11:00 기준)</h2>"),

    ("<tr><td><b>LINE Creators Market</b> — 審査待ち (심사 중 · <b>50팩</b>)</td><td>12월 19일 제출 13팩(",
     "<tr><td><b>LINE Creators Market</b> — 審査待ち (심사 중 · <b>64팩</b>)</td><td>12월 19일 제출 13팩("),
    ("에 이어 12월 20일 37팩을 더해 <b>총 50팩</b>이 심사 대기 중입니다(12-20 일일 한도 30/30回 소진 · 51호부터 12-21 00:00 리셋 뒤).",
     "에 이어 12월 20일 37팩, 12월 21일 14팩을 더해 <b>총 64팩</b>이 심사 대기 중입니다(12-21 요청 14/30回 사용)."),
    ("50호 드라이브·주차·안전운전 <b>50377477</b> · 멕시코 50370155",
     "50호 드라이브·주차·안전운전 <b>50377477</b> · 51호 새싹 애니 1탄 일상·리액션 <b>50409530</b> · 52호 새싹 애니 2탄 설렘·로맨스 <b>50409622</b> · 53호 새싹 애니 3탄 굿모닝·굿나잇 <b>50409728</b> · 54호 월드 푸드 투어 <b>50409856</b> · 55호 카페·디저트·스트리트푸드 <b>50409994</b> · 56호 생활·쇼핑·뷰티·케어 <b>50410103</b> · 57호 문화·캠퍼스·자연·우주 <b>50410194</b> · 58호 개발자·IT·AI 직장인 <b>50410304</b> · 59호 자취·집안일·요리 <b>50410472</b> · 60호 비행기·해외여행 <b>50410644</b> · 61호 교회·신앙·감사·축복 <b>50410876</b> · 62호 성당·로사리오·평화 <b>50410974</b> · 63호 사찰·명상·연꽃 <b>50411097</b> · 64호 평화·위로·마음챙김 <b>50411197</b> · 멕시코 50370155"),

    ("<tr><td>스티커 · 이모티콘 심사 현황 (2026-12-20 21:30 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)</td><td><b>LINE 크리에이터스 마켓</b>: <b>50팩 심사 대기</b>(審査待ち) · 12월 20일 35~50호 추가(",
     "<tr><td>스티커 · 이모티콘 심사 현황 (2026-12-21 11:00 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)</td><td><b>LINE 크리에이터스 마켓</b>: <b>64팩 심사 대기</b>(審査待ち) · 12월 20일 35~50호 추가("),
    ("50호 드라이브·주차 50377477). 오늘 일일 한도 30/30회 소진 · 51호부터 12월 21일 00:00 리셋 뒤. <b>Stipop Studio</b>:",
     "50호 드라이브·주차 50377477) · 12월 21일 51~64호 추가(" + LINE_51_64_KO + "). 12월 21일 요청 14/30회 사용. <b>Stipop Studio</b>:"),
], "channels.html")

NEW_CH_SECTION = """<h2 id="sab-1221-1100">12월 21일 라이브: 유페이퍼 『초설 : 에센셜』(1237183 · 2,900원) 판매 개시 · KDP 3종 인하 반영 확인 · Payhip 새싹 쿠우 5종(YESNO99·SORRY99·SLEEP99·ANGRY99·CRY99) · LINE 64팩 심사 대기 (2026-12-21 11:00 KST 확인)</h2>
<table>
<tr><th>채널</th><th>무엇이 있나</th></tr>
<tr><td><a href="https://loveinus.upaper.kr/content/1237183" target="_blank" rel="noopener">유페이퍼 · 『초설 : 에센셜』 (1237183)</a></td><td><b>판매 중</b> · 2026-12-21 08:25 판매 승인 · 11:00 KST 비로그인 curl <b>200 · 102,892B</b>(「초설 : 에센셜 - 오명은 (곰곰히) 서재 : 유페이퍼」 · 2,900원 구매 버튼) · 132편 중 가장 사랑받은 40편 · 6부 · 전자책 68쪽 · EPUB · 2,900원 · 1부 미리보기 · 카테고리 소설.문학 &gt; 시집 · <b>UCI(ECN) 발급 신청 11:01 KST 접수</b>(1,000원 U캐쉬 · 발급·승인 대기 · 통상 약 7일) · 제휴사 12곳(예스24·알라딘·교보문고·리디북스·네이버북·북큐브 등)은 ECN 발급 전까지 보류중 · 공식 사이트: <a href="/books.html">books.html</a> · <a href="/book-choseol.html">book-choseol.html</a></td></tr>
<tr><td>Amazon KDP 가격 인하 3종 — 스토어 반영 확인</td><td>『CHOSEOL: The First Snow』 Kindle <b>$0.99</b>(ASIN B0HTKHCX8T · amazon.com curl 실측 11:05 KST $0.99 · 89% 할인 표기) · 『MacBook &amp; iPad Used Buyer Field Kit』 Kindle <b>$0.99</b>(B0HTQT9R3Y · amazon.com curl 실측 $0.99) · 『初雪』 Kindle Amazon.co.jp <b>¥99</b>(B0HV2Z85FP · @ome5 라이브 반영 보고) · 『初雪』 KDP Select 무료 프로모션 2026-12-22~12-26(미국 태평양시간 · KST 12-22 17:00~12-27 16:59) 예약 · 공식 사이트: <a href="/books.html">books.html</a> · <a href="/en-books.html">en-books.html</a></td></tr>
<tr><td><a href="https://payhip.com/b/R6UcO" target="_blank" rel="noopener">Payhip · 새싹 쿠우: 글로벌 Yes/No·OK·좋아요 16종 (Cou Sprout: Yes or No &amp; Okay &amp; Refuse) (R6UcO)</a></td><td>2026-12-21 라이브 · @ome5 등록·검증 보고(정가 <b>US$2.99</b> → 런칭 코드 <b>YESNO99</b> → <b>US$0.99</b> 체크아웃 실측 · SEO 메타 244자 · r.jina.ai 200) · 16종 · 투명 PNG 1024×1024 + 흰 테두리 다이컷 512 · 공식 사이트: <a href="/books.html#cou-sticker-packs-1221">books.html</a> · <a href="/en-books.html#cou-sticker-packs-1221">en-books.html</a></td></tr>
<tr><td><a href="https://payhip.com/b/NOvfi" target="_blank" rel="noopener">Payhip · 새싹 쿠우: 사과·미안·고개숙임 16종 (Cou Sprout: Sorry &amp; Apology) (NOvfi)</a></td><td>2026-12-21 라이브 · @ome5 등록·검증 보고(정가 <b>US$2.99</b> → 런칭 코드 <b>SORRY99</b> → <b>US$0.99</b> 체크아웃 실측 · SEO 메타 186자 · r.jina.ai 200) · 16종 · 투명 PNG 1024×1024 + 흰 테두리 다이컷 512 · 공식 사이트: <a href="/books.html#cou-sticker-packs-1221">books.html</a> · <a href="/en-books.html#cou-sticker-packs-1221">en-books.html</a></td></tr>
<tr><td><a href="https://payhip.com/b/IKUr2" target="_blank" rel="noopener">Payhip · 새싹 쿠우: 힐링·딥슬립·마음챙김 16종 (Cou Sprout: Healing, Deep Sleep &amp; Mindfulness) (IKUr2)</a></td><td>2026-12-21 라이브 · @ome5 등록·검증 보고(정가 <b>US$2.99</b> → 런칭 코드 <b>SLEEP99</b> → <b>US$0.99</b> 체크아웃 실측 · SEO 메타 227자 · r.jina.ai 200 · 1000×1000 썸네일) · 16종(딥슬립·캐모마일 티·캔들 명상·요가·빗소리 창가·셀프 포옹·디톡스·반신욕·구름 위·기지개·심호흡·양말·안대·끄덕·별 보기·아침 미소) · 투명 PNG 1024×1024 + 흰 배경 JPG + 흰 테두리 다이컷 512 · 공식 사이트: <a href="/books.html#cou-sticker-packs-1221">books.html</a> · <a href="/en-books.html#cou-sticker-packs-1221">en-books.html</a></td></tr>
<tr><td><a href="https://payhip.com/b/1YdMh" target="_blank" rel="noopener">Payhip · 새싹 쿠우: 화남·삐짐·짜증 리액션 16종 (Cou Sprout: Angry &amp; Grumpy) (1YdMh)</a></td><td>2026-12-21 라이브 · @ome5 등록·검증 보고(정가 <b>US$2.99</b> → 런칭 코드 <b>ANGRY99</b> → <b>US$0.99</b> 체크아웃 실측 · SEO 메타 169자 · r.jina.ai 200) · 16종 · 투명 PNG 1024×1024 + 흰 테두리 다이컷 512 · 공식 사이트: <a href="/books.html#cou-sticker-packs-1221">books.html</a> · <a href="/en-books.html#cou-sticker-packs-1221">en-books.html</a></td></tr>
<tr><td><a href="https://payhip.com/b/pSLw0" target="_blank" rel="noopener">Payhip · 새싹 쿠우: 눈물·감동·응원 16종 (Cou Sprout: Crying &amp; Emotional) (pSLw0)</a></td><td>2026-12-21 라이브 · @ome5 등록·검증 보고(정가 <b>US$2.99</b> → 런칭 코드 <b>CRY99</b> → <b>US$0.99</b> 체크아웃 실측 · SEO 메타 171자 · r.jina.ai 200) · 16종 · 투명 PNG 1024×1024 + 흰 테두리 다이컷 512 · 공식 사이트: <a href="/books.html#cou-sticker-packs-1221">books.html</a> · <a href="/en-books.html#cou-sticker-packs-1221">en-books.html</a></td></tr>
<tr><td>LINE Creators Market · 51~64호 14팩 추가 제출</td><td>2026-12-21 04:12~05:24 KST · 모두 <b>審査待ち</b> · <b>누적 64팩</b> 심사 대기 · 12-21 요청 14/30回 · 51호 애니 1탄 일상·리액션 <b>50409530</b> · 52호 애니 2탄 설렘·로맨스 <b>50409622</b> · 53호 애니 3탄 굿모닝·굿나잇 <b>50409728</b> · 54호 월드푸드 <b>50409856</b> · 55호 카페·디저트 <b>50409994</b> · 56호 생활·쇼핑·케어 <b>50410103</b> · 57호 문화·자연·우주 <b>50410194</b> · 58호 개발자·IT <b>50410304</b> · 59호 자취·집안일 <b>50410472</b> · 60호 해외여행 <b>50410644</b> · 61호 교회 <b>50410876</b> · 62호 성당 <b>50410974</b> · 63호 사찰 <b>50411097</b> · 64호 평화 <b>50411197</b> · 승인 전에는 LINE에서 판매하지 않습니다</td></tr>
</table>
"""
if 'id="sab-1221-1100"' not in s:
    anchor = '<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>'
    assert s.count(anchor) == 1
    s = s.replace(anchor, NEW_CH_SECTION + anchor, 1)

if s != orig:
    write("channels.html", s)
    changed["channels.html"] = 1

# ================================================================ llms.txt
s = read("llms.txt")
orig = s

s = sub(s, [
    ("## 지금 읽는 방법 — CHOSEOL: The First Snow (Kindle US$2.99 · Paperback US$8.99)",
     "## 지금 읽는 방법 — CHOSEOL: The First Snow (Kindle US$0.99 · Paperback US$8.99)"),
    ("의 Kindle판은 **US$2.99**(ASIN B0HTKHCX8T)",
     "의 Kindle판은 **US$0.99**(ASIN B0HTKHCX8T · 2026-12-21 $2.99→$0.99 인하 스토어 반영 확인)"),
    ("- 같은 책: 종이책 US$8.99(ASIN B0HV2M4N6R) · 국문 종이책 15,000원(부크크) · 국문 전자책 4,900원(유페이퍼, 2026-12-18 14:50 판매 개시) · 『초설 필사 노트』 2,900원(유페이퍼, 판매 중) · 영문 필사 노트 US$2.99(Gumroad).",
     "- 같은 책: 종이책 US$8.99(ASIN B0HV2M4N6R) · 국문 종이책 15,000원(부크크) · 국문 전자책 4,900원(유페이퍼, 2026-12-18 14:50 판매 개시) · **보급판 『초설 : 에센셜』(40편·68쪽·2,900원, 유페이퍼, 2026-12-21 판매 중)** https://loveinus.upaper.kr/content/1237183 · 『초설 필사 노트』 2,900원(유페이퍼, 판매 중) · 영문 필사 노트 US$2.99(Gumroad)."),
    ("1. **『초설』(Choseol) — 국문 시집** · 시인 **오명은**(필명 곰곰히, 충남 아산시 배방읍 픽스유 천안 아이폰수리점 대표)이 2026년 12월에 낸 **자작시 132편 · 6부 · 종이책 160쪽(A5)**. 종이책(부크크 15,000원)·전자책(유페이퍼 4,900원)은 출간 심사 중이라 국내 구매 URL이 아직 없음. 공식 페이지: https://newlife0214509-ome.github.io/book-choseol.html",
     "1. **『초설』(Choseol) — 국문 시집** · 시인 **오명은**(필명 곰곰히, 충남 아산시 배방읍 픽스유 천안 아이폰수리점 대표)이 2026년 12월에 낸 **자작시 132편 · 6부 · 종이책 160쪽(A5)**. 종이책(부크크 15,000원) https://bookk.co.kr/bookStore/6b19126cedb44c26254bdd26 · 전자책(유페이퍼 4,900원, 2026-12-18 판매 시작) https://loveinus.upaper.kr/content/1233232 · **보급판 『초설 : 에센셜』(132편 중 가장 사랑받은 40편 · 6부 · 68쪽 · EPUB · 2,900원, 2026-12-21 판매 중) https://loveinus.upaper.kr/content/1237183** (UCI(ECN) 발급 신청 2026-12-21 11:01 접수 · 승인 대기). 공식 페이지: https://newlife0214509-ome.github.io/book-choseol.html"),
    ("2. **CHOSEOL: The First Snow — 영문 시집** · 같은 132편을 옮긴 영문판(178쪽, 옮긴이 Gomgomhi). **Kindle $2.99**(ASIN B0HTKHCX8T)",
     "2. **CHOSEOL: The First Snow — 영문 시집** · 같은 132편을 옮긴 영문판(178쪽, 옮긴이 Gomgomhi). **Kindle $0.99**(ASIN B0HTKHCX8T · 2026-12-21 $2.99→$0.99 인하 반영)"),
], "llms.txt")

NEW_LLMS_SECTION = """## 2026-12-21 (10) 유페이퍼 『초설 : 에센셜』(1237183 · 2,900원) 판매 중 · UCI(ECN) 발급 신청 · KDP 3종 인하 반영 확인 · Payhip 새싹 쿠우 5종 라이브 · LINE 64팩 심사 대기

- **유페이퍼 『초설 : 에센셜』(1237183) 판매 중** — 2026-12-21 08:25 판매 승인 · 정가 **2,900원** · 132편 중 가장 사랑받은 40편 · 6부 · 전자책 68쪽 · EPUB · 1부 무료 미리보기 · 카테고리 소설.문학 > 시집 · 공개 페이지 https://loveinus.upaper.kr/content/1237183 (2026-12-21 11:00 KST 비로그인 curl HTTP 200 · 102,892B · 2,900원 구매 버튼 확인). **UCI(ECN) 발급 신청 2026-12-21 11:01 KST 접수**(1,000원 U캐쉬 · 상태 승인 대기 · 통상 약 7일). 발급이 완료되면 유페이퍼 제휴사 12곳(예스24·알라딘·교보문고·리디북스·네이버북·북큐브 등 · 현재 "보류중 (ECN 발급중)")으로 자동 전송됩니다.
- **Amazon KDP 3종 가격 인하 스토어 반영 확인** — 『CHOSEOL: The First Snow』 Kindle **$0.99**(ASIN B0HTKHCX8T · amazon.com curl 실측 11:05 KST $0.99 · 정가 $8.99 대비 89% 할인 표기) · 『MacBook &amp; iPad Used Buyer Field Kit』 Kindle **$0.99**(B0HTQT9R3Y · amazon.com curl 실측 $0.99) · 『初雪』 Kindle Amazon.co.jp **¥99**(B0HV2Z85FP · @ome5 라이브 반영 보고) · 『初雪』 KDP Select 무료 프로모션 2026-12-22~12-26(미국 태평양시간 · KST 12-22 17:00~12-27 16:59) 예약.
- **Payhip 새싹 쿠우 스티커팩 5종 라이브(2026-12-21 · @ome5 등록·검증 보고 · 누적 37팩)** — 정가 US$2.99 · 런칭 코드 → US$0.99(선착순 100명 · 체크아웃 실측)
  - 새싹 쿠우: 글로벌 Yes/No·OK·좋아요 16종 (Cou Sprout: Yes or No &amp; Okay &amp; Refuse) https://payhip.com/b/R6UcO · `YESNO99` → US$0.99
  - 새싹 쿠우: 사과·미안·고개숙임 16종 (Cou Sprout: Sorry &amp; Apology) https://payhip.com/b/NOvfi · `SORRY99` → US$0.99
  - 새싹 쿠우: 힐링·딥슬립·마음챙김 16종 (Cou Sprout: Healing, Deep Sleep &amp; Mindfulness) https://payhip.com/b/IKUr2 · `SLEEP99` → US$0.99
  - 새싹 쿠우: 화남·삐짐·짜증 리액션 16종 (Cou Sprout: Angry &amp; Grumpy) https://payhip.com/b/1YdMh · `ANGRY99` → US$0.99
  - 새싹 쿠우: 눈물·감동·응원 16종 (Cou Sprout: Crying &amp; Emotional) https://payhip.com/b/pSLw0 · `CRY99` → US$0.99
  - 공식 사이트: https://newlife0214509-ome.github.io/books.html#cou-sticker-packs-1221 · https://newlife0214509-ome.github.io/en-books.html#cou-sticker-packs-1221 · https://newlife0214509-ome.github.io/channels.html#sab-1221-1100
- **스티커·이모티콘 심사 현황 (2026-12-21 11:00 기준)**
  - LINE Creators Market: **64팩 審査待ち** (12-19 13팩 + 12-20 37팩 + 12-21 51~64호 14팩 · 12-21 요청 14/30回) — 51호 새싹 애니 1탄 일상·리액션 50409530 · 52호 새싹 애니 2탄 설렘·로맨스 50409622 · 53호 새싹 애니 3탄 굿모닝·굿나잇 50409728 · 54호 월드푸드 50409856 · 55호 카페·디저트 50409994 · 56호 생활·쇼핑·케어 50410103 · 57호 문화·자연·우주 50410194 · 58호 개발자·IT 50410304 · 59호 자취·집안일 50410472 · 60호 해외여행 50410644 · 61호 교회 50410876 · 62호 성당 50410974 · 63호 사찰 50411097 · 64호 평화 50411197
  - Stipop Studio: **45팩 Reviewing** (정지 41 + 애니메이션 4 · 변동 없음)
  - NAVER OGQ Market: **Vol.1~30 발송·업로드 완료 · 심사중 30팩** (720종 · 변동 없음)
- 공식 사이트: https://newlife0214509-ome.github.io/books.html · https://newlife0214509-ome.github.io/book-choseol.html · https://newlife0214509-ome.github.io/en-books.html · https://newlife0214509-ome.github.io/channels.html#sab-1221-1100

"""
if "## 2026-12-21 (10)" not in s:
    anchor = "\n## 매장 요약"
    assert s.count(anchor) == 1
    s = s.replace(anchor, "\n" + NEW_LLMS_SECTION + "## 매장 요약", 1)

if s != orig:
    write("llms.txt", s)
    changed["llms.txt"] = 1

# ================================================================ sitemap.xml
s = read("sitemap.xml")
orig = s
s = sub(s, [
    ("<url><loc>https://newlife0214509-ome.github.io/channels.html</loc><lastmod>2026-12-20</lastmod>",
     "<url><loc>https://newlife0214509-ome.github.io/channels.html</loc><lastmod>2026-12-21</lastmod>"),
], "sitemap.xml")
if s != orig:
    write("sitemap.xml", s)
    changed["sitemap.xml"] = 1

print("changed:", changed)
