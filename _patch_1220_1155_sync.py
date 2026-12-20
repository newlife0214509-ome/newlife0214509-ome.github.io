# -*- coding: utf-8 -*-
"""2026-12-20 11:55 — KDP Live 2종 · Payhip 신규 3종(XC6VB · lhRuK · uqTjQ) · 스티커 현황(LINE 39 · Stipop 14 · OGQ Vol.1~17)
동기화(멱등). 대상: channels.html · books.html · en-books.html · llms.txt · llms-full.txt · sitemap.xml
"""
import io, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub1(s, old, new, label):
    n = s.count(old)
    assert n == 1, "%s: anchor count %d" % (label, n)
    return s.replace(old, new, 1)


BASE = "https://newlife0214509-ome.github.io"

# ---------------------------------------------------------------- pack data
PACKS = [
    dict(
        ph="XC6VB", code="MEXICO99",
        ko="쿠우 멕시코 타코·마리아치·피에스타 16종 (Cou Panda Mexico Taco Mariachi and Fiesta Edition)",
        en="Cou Panda Mexico Taco Mariachi and Fiesta Edition Digital Sticker Pack: 16 Kawaii PNGs",
        koit="파스텔 솜브레로·사라페 · 마리아치 기타 · 타코 · 과카몰리와 나초 · 피냐타 · 파펠 피카도 · 선인장 화분 · 메리골드 화환 · 아홀로틀 인형 · 츄러스와 핫초코 · 마야 피라미드 · 칸쿤 해먹 낮잠 · 타말레와 부리토 · 아미고 인사 · 피에스타 불꽃놀이 · 별빛 굿나잇 · 투명 PNG 1024×1024 (아이보리 다이컷 테두리) + 흰 테두리 채팅 512 (PNG 32장)",
        enit="Pastel sombrero and rainbow serape wave · mariachi guitar in a turquoise traje · tacos in both paws · guacamole and nachos · star pinata · papel picado jump · terracotta cactus pot hug · marigold garland · pink axolotl plush · churros and hot chocolate · Maya step pyramid · Cancun hammock nap · tamale and burrito · amigo finger heart · fiesta fireworks · starlight goodnight · transparent PNG 1024×1024 with ivory-white die-cut border + white-border chat 512 (32 PNG files)",
        line="LINE 32호 50370155 심사 대기",
        en_short="Cou Panda Mexico Taco Mariachi and Fiesta Edition",
        ko_short="멕시코 타코·마리아치·피에스타",
    ),
    dict(
        ph="lhRuK", code="HUMOR99",
        ko="새싹 쿠우: 글로벌 유머·텐션 폭발 16종 (Cou Sprout: Global Humor &amp; High-Tension Reaction)",
        en="Cou Sprout: Global Humor &amp; High-Tension Reaction Digital Sticker Pack (16 Kawaii PNGs)",
        koit="배꼽 잡고 뒹굴 웃음 · 입 벌린 충격 · 둥근 안경 쓰고 짜릿한 미소 · 팝콘 몰입 · 식은땀 · 볼 빵빵 뾰로통 · 미러볼 디스코 · 선글라스 엄지척 · 무지개 아래 황홀 기절 · 큰 컵 원샷 · 베개에 얼굴 묻고 발 버둥 · 까치발 기립 박수 · 금빛 별 세례 환호 · 탐정 돋보기 · 영혼 빠져나가기 · 로켓 발사 · 투명 PNG 1024×1024 (아이보리 다이컷 테두리) + 흰 테두리 채팅 512 (PNG 32장)",
        enit="Rolling belly laugh on a cushion · jaw-drop shock with spiky sprout · scheming round glasses smirk · popcorn watch · cold sweat shiver · puffed cheeks pout · disco ball dance · cool shades thumbs up · rainbow happy faint · big drink chug · pillow kick · tiptoe standing ovation · golden star shower · detective magnifying glass · soul float · rocket launch · transparent PNG 1024×1024 with ivory-white die-cut border + white-border chat 512 (32 PNG files)",
        line="LINE 33호 50370434 심사 대기",
        en_short="Cou Sprout: Global Humor &amp; High-Tension Reaction",
        ko_short="새싹 글로벌 유머·텐션",
    ),
    dict(
        ph="uqTjQ", code="MEN99",
        ko="쿠우 203040 남성·회식·헬스·아재개그 16종 (Cou Panda 203040 Men's Hoesik Gym &amp; Dad Joke)",
        en="Cou Panda 203040 Men's Hoesik Gym &amp; Dad Joke Digital Sticker Pack: 16 Kawaii PNGs",
        koit="헬스 덤벨 근육 자랑 · 프로틴 원샷 · 회식 비어 건배 · 귀가 길 졸음 · 월요일 출근길 · 아재개그 윙크 · 썰렁 개그에 질색 · 사우나 휴식 · 캠핑 낚시 멍때리기 · 축구 전력 질주 · 야구 배트 스윙 · 소파에 뒹굴 · 식은땀 간절한 부탁 · 보너스 하트 눈 · 짬뽕 · 금요일 퇴근 하이파이브 · 투명 PNG 1024×1024 (아이보리 다이컷 테두리) + 흰 테두리 채팅 512 (PNG 32장)",
        enit="Gym dumbbell curl · protein shake chug · hoesik beer toast · sleepy ride home · Monday commute · dad joke wink · dad joke cringe · sauna refresh · campfire fishing stare · soccer sprint · baseball swing · sofa lazy · cold sweat please · bonus heart eyes · spicy jjamppong · Friday high five jump · transparent PNG 1024×1024 with ivory-white die-cut border + white-border chat 512 (32 PNG files)",
        line="LINE 34호 50371000 심사 대기",
        en_short="Cou Panda 203040 Men's Hoesik Gym &amp; Dad Joke",
        ko_short="203040 남성·회식·헬스·아재개그",
    ),
]

STICKER_KO = (
    "<b>LINE 크리에이터스 마켓</b>: <b>39팩 심사 대기</b>(審査待ち) — 12월 20일 37~39호 추가"
    "(1020 Z세대 50372563 · 게이머·밤샘·야식 50372779 · 쇼핑·플렉스·텅장 50373015). "
    "40~44호(반려동물·집사 · 힐링·딥슬립 · Yes or No · Sorry &amp; Apology · Angry &amp; Grumpy) 제출 진행 중. "
    "<b>Stipop Studio</b>: <b>14팩 Reviewing</b> — 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · "
    "15~16차 멕시코 · 새싹 유머·텐션 제출 진행 중. "
    "<b>NAVER OGQ Market</b>: <b>Vol.1~17 발송 완료</b>(각 24종 · Vol.17 쇼핑·예스노 11:50 KST 발송 · Vol.18 사과·반려동물 24종은 Gmail 발송 승인 대기). 승인된 팩은 아직 없습니다."
)
STICKER_EN = (
    "<b>LINE Creators Market</b>: <b>39 packs under review</b> (審査待ち) — packs 37 to 39 added on 20 December 2026 "
    "(1020 Gen Z 50372563 · Gamer &amp; All-Nighter 50372779 · Shopping Haul &amp; Thrifty 50373015). "
    "Packs 40 to 44 (Pet Butler · Healing Sleep · Yes or No · Sorry &amp; Apology · Angry &amp; Grumpy) are being submitted in order. "
    "<b>Stipop Studio</b>: <b>14 packs Reviewing</b> — 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · "
    "packs 15 and 16 (Mexico · Sprout Humor) are being submitted next. "
    "<b>NAVER OGQ Market</b>: <b>Vol.1 to 17 sent</b> (24 stickers each; Vol.17 Shopping &amp; Yes/No sent 20 December 2026 11:50 KST; Vol.18 Sorry &amp; Pet Butler is waiting for Gmail send approval). No pack has been approved yet."
)

# ================================================================ channels.html
s = read("channels.html")
orig = s

old_h = '<h2 id="sab-1220-morning">12월 20일 오전 신규 라이브: Payhip 쿠우 스티커팩 11종 · built.indie 픽스유 제품 페이지 · Pinterest 6핀(영상 3 · 신작 3) · KDP In review 4종 · note.com 제9기사 · dev.to 5315825 (2026-12-20 @ome5 보고 · 이쪽 실측)</h2>'
new_h = '<h2 id="sab-1220-morning">12월 20일 신규 라이브: Payhip 쿠우 스티커팩 14종 · built.indie 픽스유 제품 페이지 · Pinterest 6핀(영상 3 · 신작 3) · KDP Live 2종 · In review 2종 · note.com 제9기사 · dev.to 5315825 (2026-12-20 @ome5 보고 · 이쪽 실측)</h2>'
if old_h in s:
    s = s.replace(old_h, new_h, 1)

# KDP rows -> Live / In review
kdp1_old = '<tr><td>Amazon KDP · 『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp · Title ID <span class="mono">A3M06XH7ATK2IU</span></td><td><b>In review</b> · 2026-12-20 09:30 @ome5 보고 · <b>In review</b> · <b>¥680</b> · 70% 인세 · KDP Select 가입 · 72시간 내 심사 후 Live 전환 시 ASIN 발급 예정 · Launch Previewer 전수 확인 · 쉼표·엠대시·금지 계정 핸들 0건 검수</td></tr>'
kdp1_new = '<tr><td>Amazon KDP · 『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp · Title ID <span class="mono">A3M06XH7ATK2IU</span></td><td><b>Live</b> · 2026-12-20 11:12:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인(Naver Mail uid 2099 · KDP Select 등록 확정) · 09:30 @ome5 제출 · <b>¥680</b> · 70% 인세 · KDP Select 가입 · Launch Previewer 전수 확인 · 쉼표·엠대시·금지 계정 핸들 0건 검수</td></tr>'
if kdp1_old in s:
    s = s.replace(kdp1_old, kdp1_new, 1)

kdp2_old = '<tr><td>Amazon KDP · MacBook &amp; iPad Used Buyer Field Kit · Kindle eBook · Title ID <span class="mono">A2RR7445OEFFK0</span></td><td><b>In review</b> · 2026-12-20 10:16 @ome5 보고 · <b>In review</b> · <b>$3.99</b> · 70% 인세 $2.77 · KDP Select 미가입(비독점)</td></tr>'
kdp2_new = '<tr><td>Amazon KDP · MacBook &amp; iPad Used Buyer Field Kit · Kindle eBook · Title ID <span class="mono">A2RR7445OEFFK0</span></td><td><b>Live</b> · 2026-12-20 11:42:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인(Naver Mail uid 2102) · 10:16 @ome5 제출 · <b>$3.99</b> · 70% 인세 $2.77 · KDP Select 미가입(비독점)</td></tr>'
if kdp2_old in s:
    s = s.replace(kdp2_old, kdp2_new, 1)

lim_old = '<tr><td>Amazon KDP 주간 출간 한도</td><td>2026-12-20 10:16 @ome5 보고 · 이번 주 KDP 출간 한도 <b>100% 소진</b> · 오늘 제출한 4종(In review)의 Live 전환·ASIN 발급 소식이 오면 반영합니다.</td></tr>'
lim_new = '<tr><td>Amazon KDP 주간 출간 한도</td><td>2026-12-20 10:16 @ome5 보고 · 이번 주 KDP 출간 한도 <b>100% 소진</b> · 오늘 제출한 4종 중 2종(초설 일본어판 · MacBook &amp; iPad Used Buyer Field Kit)은 <b>Live</b> 확정 · Hangul Warm-Ups · K-Culture Calm 2종은 In review 유지.</td></tr>'
if lim_old in s:
    s = s.replace(lim_old, lim_new, 1)

# insert 3 Payhip rows after NY9OP row (only once)
if "payhip.com/b/XC6VB" not in s:
    m = re.search(r'<tr><td><a href="https://payhip\.com/b/NY9OP".*?</tr>\n', s, re.S)
    assert m, "channels NY9OP row"
    rows = []
    for p in PACKS:
        rows.append(
            '<tr><td><a href="https://payhip.com/b/' + p["ph"] + '" target="_blank" rel="noopener">Payhip · ' + p["ko"] + ' (' + p["ph"] + ')</a></td>'
            '<td>2026-12-20 라이브 · 이쪽 reader 11:55 KST <b>200</b> · ' + p["line"] + ' · 정가 <b>US$2.99</b> · 런칭 코드 <b>' + p["code"] + '</b> → <b>US$0.99</b>'
            ' (US$2 할인 · 선착순 100명) · ' + p["koit"] + ' · 공식 사이트: '
            '<a href="/cou-stickers.html#cou">cou-stickers.html</a> · <a href="/#cou">index.html#cou</a></td></tr>\n'
        )
    s = s[:m.end()] + "".join(rows) + s[m.end():]

# insert sticker status row after 참고 63회차 row (only once)
if "스티커 · 이모티콘 심사 현황 (2026-12-20 11:55 기준" not in s:
    m = re.search(r'<tr><td>참고 · 63회차\(09:30\) 실적 변동.*?</tr>\n', s, re.S)
    assert m, "channels 63회차 row"
    strow = ('<tr><td>스티커 · 이모티콘 심사 현황 (2026-12-20 11:55 기준 · @ome5 보고 · 이쪽 미접속)</td><td>' + STICKER_KO + '</td></tr>\n')
    s = s[:m.end()] + strow + s[m.end():]

# update old review section (2026-12-19) heading + rows to current status
old_rev_h = '<h2 id="cou-sticker-reviews-1219">쿠우 스티커 팩 심사 제출 — LINE 13팩 · Stipop 3팩 · 네이버 OGQ 7팩(168종) 심사 중 (2026-12-19)</h2>'
new_rev_h = '<h2 id="cou-sticker-reviews-1219">쿠우 스티커 팩 심사 제출 — LINE 39팩 · Stipop 14팩 · 네이버 OGQ Vol.1~17 발송 완료 (2026-12-20 11:55 기준)</h2>'
if old_rev_h in s:
    s = s.replace(old_rev_h, new_rev_h, 1)
old_line_row_prefix = "<tr><td><b>LINE Creators Market</b> — 審査待ち (심사 중)</td><td>정지 스티커 12팩: vol1 <b>Cou Panda's Cozy Day</b> (50327960)"
if old_line_row_prefix in s:
    m = re.search(r'<tr><td><b>LINE Creators Market</b> — 審査待ち \(심사 중\)</td><td>.*?</tr>\n', s, re.S)
    assert m
    newrow = ('<tr><td><b>LINE Creators Market</b> — 審査待ち (심사 중 · <b>39팩</b>)</td><td>'
              '12월 19일 제출 13팩(정지 12팩: vol1 50327960 · 크리스마스 50330290 · 오쇼가쓰 50330410 · 회사생활 50330538 · 편의점 50330666 · 추석 50330885 · 춘절 50331018 · 봄 50331132 · 여름 50331447 · 가을 50331561 · 겨울 50331680 · 군대 50331865 + 애니메이션 50335645)에 이어 12월 20일 추가 제출을 이어 가며 <b>총 39팩</b>이 됐습니다(12:20 11:46 확인 · 본일 요청 19/30回). '
              '37호 1020 Z세대 <b>50372563</b> · 38호 게이머·밤샘·야식 <b>50372779</b> · 39호 쇼핑·플렉스·텅장 <b>50373015</b> · 멕시코 50370155 · 새싹 유머·텐션 50370434 · 203040 남성 50371000 · 도쿄 50338452 · 교토 50338655 · 두바이·중동 50365309 · 태국·대만 50365616 · K-POP 50365815 · K-푸드 50366124 · 새싹 25~28호(50367209 · 50367508 · 50368009 · 50368499). '
              '40~44호(반려동물·집사 · 힐링·딥슬립 · Yes or No · Sorry &amp; Apology · Angry &amp; Grumpy) 제출 진행 중. 승인 전에는 LINE에서 판매하지 않습니다.</td></tr>\n')
    s = s[:m.start()] + newrow + s[m.end():]
old_stipop_prefix = '<tr><td><b>Stipop Studio</b> — Reviewing</td><td>① <b>30321</b>'
if old_stipop_prefix in s:
    m = re.search(r'<tr><td><b>Stipop Studio</b> — Reviewing</td><td>.*?</tr>\n', s, re.S)
    assert m
    newrow = ('<tr><td><b>Stipop Studio</b> — Reviewing (<b>14팩</b>)</td><td>'
              '<b>30321</b> Office Reaction · <b>30346</b> Convenience Daily · <b>30373</b> Animated Everyday · <b>31101</b> Dubai Middle East · <b>31109</b> Thailand &amp; Taiwan · <b>31133</b> K-POP · <b>31158</b> K-Food · <b>31168</b> Sprout Heart Comfort · <b>31182</b> Sprout Romance · <b>31191</b> Sprout 365 Everyday · <b>31205</b> Indonesia Ramadan · <b>31213</b> Brazil Carnival · <b>31223</b> Philippines Fiesta · <b>31248</b> Paris K-Beauty (13차 11:36 · 14차 11:52 Reviewing 확인). '
              '15~16차 멕시코 · 새싹 유머·텐션 제출 진행 중. studio.stipop.io · 작가 GomGomHiStudio · 심사 보통 영업일 2~3일. 승인 전에는 Stipop에서 판매하지 않습니다.</td></tr>\n')
    s = s[:m.start()] + newrow + s[m.end():]
old_ogq_prefix = '<tr><td><b>네이버 OGQ 마켓</b> — 심사 중</td><td>'
if old_ogq_prefix in s:
    m = re.search(r'<tr><td><b>네이버 OGQ 마켓</b> — 심사 중</td><td>.*?</tr>\n', s, re.S)
    assert m
    newrow = ('<tr><td><b>네이버 OGQ 마켓</b> — <b>Vol.1~17 발송 완료</b></td><td>'
              '각 24종(740×640 · 흰 테두리 · AI 생성(전부) · 네이버 블로그·카페 댓글, 밴드, 채팅+용)을 <b>fulab@naver.com</b>으로 순서대로 발송했습니다. '
              '최신 Vol.17 쇼핑·예스노 24종은 2026-12-20 11:50 KST 발송·INBOX 수신(uid 2103) 확인. '
              'Vol.18 사과·반려동물 24종은 Gmail 발송 승인 대기 중입니다(승인 후 발송). 승인된 팩은 아직 없습니다.</td></tr>\n')
    s = s[:m.start()] + newrow + s[m.end():]

if s != orig:
    write("channels.html", s)
    changed["channels.html"] = 1

# ================================================================ books.html
s = read("books.html")
orig = s

if "cou-sticker-packs-1220" in s:
    s = s.replace('<h2 id="cou-sticker-packs-1220">쿠우 디지털 스티커팩 2026-12-20 신규 11종 · Payhip 라이브</h2>',
                  '<h2 id="cou-sticker-packs-1220">쿠우 디지털 스티커팩 2026-12-20 신규 14종 · Payhip 라이브</h2>', 1)
    old_lead = '12월 20일 Payhip에 새로 라이브된 쿠우(COU Panda) 16종 스티커팩 11종입니다. 여행·K-한류 6종(도쿄 · 교토 · 태국·대만 · 두바이·중동 · K-POP · K-푸드) · 머리 위 새싹이 감정을 말하는 새싹 쿠우 3종(마음 토닥 감동·위로 · 심쿵 커플·썸 로맨스 · 365일 만능 일상·기념일) · 인도네시아 라마단·발리·한류와 브라질 카니발·삼바·축구 2종입니다.'
    new_lead = '12월 20일 Payhip에 새로 라이브된 쿠우(COU Panda) 16종 스티커팩 14종입니다. 여행·K-한류 6종(도쿄 · 교토 · 태국·대만 · 두바이·중동 · K-POP · K-푸드) · 머리 위 새싹이 감정을 말하는 새싹 쿠우 4종(마음 토닥 감동·위로 · 심쿵 커플·썸 로맨스 · 365일 만능 일상·기념일 · 글로벌 유머·텐션 폭발) · 인도네시아 라마단·발리·한류 · 브라질 카니발·삼바·축구 · 멕시코 타코·마리아치·피에스타 · 203040 남성·회식·헬스·아재개그 4종입니다.'
    if old_lead in s:
        s = s.replace(old_lead, new_lead, 1)
    s = s.replace('전체 23팩은 <a href="/cou-stickers.html">쿠우 스티커 허브</a>', '전체 26팩은 <a href="/cou-stickers.html">쿠우 스티커 허브</a>', 1)
    old_note = '2026-12-20 10:34~10:40 KST 이쪽 reader·브라우저 실측 기준입니다.'
    new_note = '2026-12-20 10:34~11:55 KST 이쪽 reader·브라우저 실측 기준입니다.'
    if old_note in s:
        s = s.replace(old_note, new_note, 1)
    if "payhip.com/b/XC6VB" not in s:
        m = re.search(r'      <tr><td><strong>[^<]*Brazil.*?</tr>\n', s, re.S)
        assert m, "books Brazil row"
        rows = []
        for p in PACKS:
            rows.append(
                '      <tr><td><strong>' + p["ko"] + '</strong></td><td>' + p["koit"] + '</td>'
                '<td>US$2.99 · 코드 <b>' + p["code"] + '</b> → <b>US$0.99</b> (선착순 100명)</td>'
                '<td><a href="https://payhip.com/b/' + p["ph"] + '?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_sticker_packs_1220&amp;utm_content=books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
            )
        s = s[:m.end()] + "".join(rows) + s[m.end():]

# review note -> current status
if 'id="cou-sticker-reviews-1219"' in s:
    m = re.search(r'<p id="cou-sticker-reviews-1219".*?</p>', s, re.S)
    assert m
    newp = ('<p id="cou-sticker-reviews-1219" class="note" style="margin-top:12px"><b>다른 스티커 판매처 — 승인 전에는 판매하지 않습니다(2026-12-20 11:55 기준).</b> '
            + STICKER_KO + ' <a href="/cou-stickers.html">26팩 한 장 정리(영문) &rarr;</a></p>')
    s = s[:m.start()] + newp + s[m.end():]

# KDP live paragraph in Amazon KDP card
if '2026-12-20 KDP Live 2종' not in s:
    anchor = '<p style="margin:8px 0 0;font-size:13.5px;color:#94a3b8">※ 2026-12-12 아마존 KDP 인하'
    assert s.count(anchor) == 1, "books KDP anchor"
    para = ('<p style="margin:8px 0 0;font-size:13.5px;color:#475569"><b>2026-12-20 KDP Live 2종 · In review 2종</b> — '
            '『초설(初雪)』 한일대역 일본어판 Kindle이 <b>Amazon.co.jp에 정식 라이브 + KDP Select 등록 확정</b>(Title ID A3M06XH7ATK2IU · ¥680 · 70% 인세 · 11:12:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인 · Naver Mail uid 2099) · '
            '『MacBook &amp; iPad Used Buyer Field Kit』 Kindle eBook <b>라이브</b>($3.99 · 70% 인세 $2.77 · KDP Select 미가입 비독점 · Title ID A2RR7445OEFFK0 · 11:42:45 KST KDP 메일 확인 · uid 2102). '
            '같은 날 제출한 Hangul Warm-Ups(Title ID 0796NTK99EQ · Paperback 8.5×11 110쪽 · ISBN 9798154427736 · $12.99 · 60% 인세 $4.95)와 K-Culture Calm(85K9AQNCX11 · Paperback 8.5×8.5 108쪽 · ISBN 9798154433881 · $12.99 · 60% 인세 $4.95)은 In review입니다.</p>\n      ')
    s = s.replace(anchor, para + anchor, 1)

if s != orig:
    write("books.html", s)
    changed["books.html"] = 1

# ================================================================ en-books.html
s = read("en-books.html")
orig = s

if "cou-sticker-packs-1220" in s:
    s = s.replace('<h2 id="cou-sticker-packs-1220">COU Panda digital sticker packs: eleven new editions live on Payhip (20 December 2026)</h2>',
                  '<h2 id="cou-sticker-packs-1220">COU Panda digital sticker packs: fourteen new editions live on Payhip (20 December 2026)</h2>', 1)
    old_lead = ("Eleven new 16-sticker COU Panda packs went live on Payhip on 20 December 2026: six travel and K-Wave editions (Tokyo, Kyoto, Thailand &amp; Taiwan, Dubai &amp; Middle East, K-POP, K-Food), three Sprout editions where the two green leaves on Cou's head show every feeling (Heart-Comfort &amp; Healing, Sprout Romance, Sprout 365) Indonesia Ramadan &amp; Bali Hallyu and Brazil Carnival &amp; Football. List price US$2.99; enter the launch code at checkout to pay US$0.99 (first 100 orders, one code per pack). All 23 packs are on the <a href=\"/cou-stickers.html\">COU Panda sticker hub</a> and in the <a href=\"/#cou\">Cou tab on the home page</a>.")
    new_lead = ("Fourteen new 16-sticker COU Panda packs went live on Payhip on 20 December 2026: six travel and K-Wave editions (Tokyo, Kyoto, Thailand &amp; Taiwan, Dubai &amp; Middle East, K-POP, K-Food), four Sprout editions where the two green leaves on Cou's head show every feeling (Heart-Comfort &amp; Healing, Sprout Romance, Sprout 365, Global Humor &amp; High-Tension Reaction), Indonesia Ramadan &amp; Bali Hallyu, Brazil Carnival &amp; Football, Mexico Taco, Mariachi &amp; Fiesta and 203040 Men's Hoesik, Gym &amp; Dad Joke. List price US$2.99; enter the launch code at checkout to pay US$0.99 (first 100 orders, one code per pack). All 26 packs are on the <a href=\"/cou-stickers.html\">COU Panda sticker hub</a> and in the <a href=\"/#cou\">Cou tab on the home page</a>.")
    if old_lead in s:
        s = s.replace(old_lead, new_lead, 1)
    old_note = "Checked in our reader and browser on 20 December 2026 (10:34 to 10:40 KST)."
    new_note = "Checked in our reader and browser on 20 December 2026 (10:34 to 11:55 KST)."
    if old_note in s:
        s = s.replace(old_note, new_note, 1)
    old_tail = "Sprout packs 25 to 28 and Indonesia are under LINE Creators Market review."
    new_tail = "Packs 25 to 28, Indonesia, Mexico, Sprout Humor and 203040 Men are under LINE Creators Market review."
    if old_tail in s:
        s = s.replace(old_tail, new_tail, 1)
    if "payhip.com/b/XC6VB" not in s:
        m = re.search(r'      <tr><td><strong>[^<]*Brazil.*?</tr>\n', s, re.S)
        assert m, "en-books Brazil row"
        rows = []
        for p in PACKS:
            rows.append(
                '      <tr><td><strong>' + p["en"] + '</strong></td><td>' + p["enit"] + '</td>'
                '<td>US$2.99 · code <b>' + p["code"] + '</b> → <b>US$0.99</b> (first 100 orders)</td>'
                '<td><a href="https://payhip.com/b/' + p["ph"] + '?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_sticker_packs_1220&amp;utm_content=en-books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
            )
        s = s[:m.end()] + "".join(rows) + s[m.end():]

if 'id="cou-sticker-reviews-1219"' in s:
    m = re.search(r'<p id="cou-sticker-reviews-1219".*?</p>', s, re.S)
    assert m
    newp = ('<p id="cou-sticker-reviews-1219" class="note" style="margin-top:12px"><b>Other sticker stores — not on sale there until approved (status as of 20 December 2026, 11:55 KST).</b> '
            + STICKER_EN + ' <a href="/cou-stickers.html">All 26 packs on one page &rarr;</a></p>')
    s = s[:m.start()] + newp + s[m.end():]

if 'New KDP live titles on 20 December 2026' not in s:
    anchor = '<p style="margin:8px 0 0;font-size:13.5px;color:#94a3b8">Note: the 12 December 2026 Amazon KDP price cuts'
    assert s.count(anchor) == 1, "en-books KDP anchor"
    para = ('<p style="margin:8px 0 0;font-size:13.5px;color:#475569"><b>New KDP live titles on 20 December 2026 (2 live, 2 in review)</b> — '
            '<em>初雪</em> (the Japanese-Korean bilingual edition of CHOSEOL) is <b>live on Amazon.co.jp Kindle Store and enrolled in KDP Select</b> (Title ID A3M06XH7ATK2IU · ¥680 · 70% royalty · KDP “Your book is available in the Kindle Store!” email at 11:12:45 KST · Naver Mail uid 2099). '
            '<em>MacBook &amp; iPad Used Buyer Field Kit</em> is <b>live on the Kindle Store</b> (US$3.99 · 70% royalty US$2.77 · not in KDP Select · Title ID A2RR7445OEFFK0 · KDP email at 11:42:45 KST · uid 2102). '
            'Two paperbacks submitted the same day stay in review: <em>Hangul Warm-Ups</em> (Title ID 0796NTK99EQ · Paperback 8.5×11 110 pages · ISBN 9798154427736 · US$12.99 · 60% royalty US$4.95) and <em>K-Culture Calm</em> (Title ID 85K9AQNCX11 · Paperback 8.5×8.5 108 pages · ISBN 9798154433881 · US$12.99 · 60% royalty US$4.95).</p>\n      ')
    s = s.replace(anchor, para + anchor, 1)

if s != orig:
    write("en-books.html", s)
    changed["en-books.html"] = 1

# ================================================================ llms.txt
s = read("llms.txt")
orig = s

if "2026-12-20 (2) 오전 신규 라이브" in s:
    s = s.replace("## 2026-12-20 (2) 오전 신규 라이브: Payhip 쿠우 스티커팩 11종 · built.indie 픽스유 제품 페이지 · Pinterest 6핀 · KDP In review 4종 · note.com 제9기사 · dev.to 5315825",
                  "## 2026-12-20 (2) 신규 라이브: Payhip 쿠우 스티커팩 14종 · built.indie 픽스유 제품 페이지 · Pinterest 6핀 · KDP Live 2종 · In review 2종 · note.com 제9기사 · dev.to 5315825", 1)
    s = s.replace("- **Payhip 쿠우 스티커팩 11종 라이브 (2026-12-20 · 이쪽 reader 10:36 KST · 브라우저 10:34~10:35 KST 200 확인 · 전부 정가 US$2.99 · 런칭 코드 → US$0.99)**",
                  "- **Payhip 쿠우 스티커팩 14종 라이브 (2026-12-20 · 이쪽 reader·브라우저 10:34~11:55 KST 200 확인 · 전부 정가 US$2.99 · 런칭 코드 → US$0.99)**", 1)
    if "payhip.com/b/XC6VB" not in s:
        lines = []
        for p in PACKS:
            lines.append("- Payhip https://payhip.com/b/" + p["ph"] + " · " + p["en"] + " · US$2.99 · 런칭 코드 " + p["code"] + " → US$0.99 (선착순 100명) · 이쪽 reader 11:55 KST 200 · " + p["line"] + " · " + p["enit"])
        m = re.search(r'- Payhip https://payhip\.com/b/NY9OP[^\n]*\n', s)
        assert m, "llms NY9OP line"
        s = s[:m.end()] + "\n".join(lines) + "\n" + s[m.end():]
    old_kdp = re.search(r'- \*\*KDP In review 4종.*?\n', s)
    if old_kdp:
        new_kdp = ("- **KDP Live 2종 · In review 2종 (2026-12-20 · KDP 자동메일 실측 · 주간 출간 한도 100% 소진)** · "
                   "① **Live** 『초설(初雪)』 한일대역 일본어판 Title ID A3M06XH7ATK2IU (Kindle · Amazon.co.jp ¥680 · 70% 인세 · KDP Select 등록 확정 · 11:12:45 KST KDP 「Your book is available in the Kindle Store!」 메일 · Naver Mail uid 2099) · "
                   "② **Live** MacBook & iPad Used Buyer Field Kit Title ID A2RR7445OEFFK0 (Kindle eBook · $3.99 · 70% 인세 $2.77 · KDP Select 미가입 비독점 · 11:42:45 KST KDP 메일 · uid 2102) · "
                   "③ In review Hangul Warm-Ups Title ID 0796NTK99EQ (Paperback 8.5×11 110쪽 · ISBN 9798154427736 · $12.99 · 60% 인세 $4.95) · "
                   "④ In review K-Culture Calm Title ID 85K9AQNCX11 (Paperback 8.5×8.5 108쪽 · ISBN 9798154433881 · $12.99 · 60% 인세 $4.95)\n")
        s = s[:old_kdp.start()] + new_kdp + s[old_kdp.end():]
    if "스티커·이모티콘 심사 현황 (2026-12-20 11:55 기준)" not in s:
        line = ("- **스티커·이모티콘 심사 현황 (2026-12-20 11:55 기준)** · LINE **39팩 심사 대기**(審査待ち · 37~39호 50372563 1020 Z세대 · 50372779 게이머 · 50373015 쇼핑 · 40~44호 반려동물·힐링·Yes/No·Sorry·Angry 제출 진행 중) · "
                "Stipop **14팩 Reviewing**(30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 15~16차 멕시코·유머·텐션 제출 진행 중) · "
                "NAVER OGQ **Vol.1~17 발송 완료**(각 24종 · Vol.18 사과·반려동물은 Gmail 발송 승인 대기) · 승인된 팩 0\n")
        anchor = '\n## 매장 요약\n'
        s = sub1(s, anchor, "\n" + line + anchor, "llms 매장 요약 2")
        # keep page-reflection line right after the section list: move not needed

    # news bullet update
    m = re.search(r'- 2026-12-20 \(3\) · \*\*12-20 오전 신규 라이브.*?\n', s)
    if m:
        new_news = ("- 2026-12-20 (3) · **12-20 신규 라이브(이쪽 reader·브라우저 실측 10:34~11:55 KST)**: Payhip 쿠우 스티커팩 14종 — 도쿄 https://payhip.com/b/sZyKo (TOKYO99) · 교토 https://payhip.com/b/874dF (KYOTO99) · "
                    "태국·대만 https://payhip.com/b/3sj8t (LUCKY99) · 두바이·중동 https://payhip.com/b/KrUJ6 (DUBAI99) · K-POP https://payhip.com/b/y7SXR (KPOP99) · K-푸드 https://payhip.com/b/ta876 (KFOOD99) · "
                    "새싹 감동·위로 https://payhip.com/b/EzL5v (SPROUT99) · 새싹 심쿵 로맨스 https://payhip.com/b/LrhbF (ROMANCE99) · 새싹 365 https://payhip.com/b/BxSzZ (SPROUT365) · 인도네시아 https://payhip.com/b/pt5v9 (INDO99) · "
                    "브라질 https://payhip.com/b/NY9OP (BRAZIL99) · 멕시코 https://payhip.com/b/XC6VB (MEXICO99) · 새싹 글로벌 유머·텐션 https://payhip.com/b/lhRuK (HUMOR99) · 203040 남성 https://payhip.com/b/uqTjQ (MEN99) — 전부 정가 US$2.99 · 런칭 코드 → US$0.99 · "
                    "built.indie 픽스유 제품 페이지 https://built.indie.pit.world/p/product-z9tk (44,843B 200) · Pinterest 영상 핀 3편(pin/286823070015446869 두바이 · 286823070015446918 태국·대만 → 3sj8t · 286823070015446986 K-POP)과 신작 핀 3건(베트남 교실팩 wmyIf · K-Food ta876 · K-POP y7SXR) · "
                    "note.com 제9기사 https://note.com/gomgomhi/n/n974b7ab88cb3 (일본어 · 10:36 KST) · dev.to id 5315825 https://dev.to/gomgomhi/how-i-ship-a-42-page-hangul-classroom-pack-and-seven-16-sticker-packs-on-payhip-and-goodnotes-572d (10:40 KST) · "
                    "**KDP Live 2종** — A3M06XH7ATK2IU 『초설(初雪)』 일본어판(Amazon.co.jp ¥680 · KDP Select) · A2RR7445OEFFK0 MacBook & iPad Used Buyer Field Kit($3.99) · **In review 2종** — 0796NTK99EQ Hangul Warm-Ups($12.99 · ISBN 9798154427736) · 85K9AQNCX11 K-Culture Calm($12.99 · ISBN 9798154433881) · "
                    "스티커 현황: LINE 39팩(40~44호 진행 중) · Stipop 14팩(15~16차 진행 중) · OGQ Vol.1~17 발송 완료\n")
        s = s[:m.start()] + new_news + s[m.end():]

if s != orig:
    write("llms.txt", s)
    changed["llms.txt"] = 1

# ================================================================ llms-full.txt
s = read("llms-full.txt")
orig = s

if "### 2026-12-20 (2) · 12-20 오전 신규 라이브: Payhip 쿠우 스티커팩 11종" in s:
    s = s.replace("### 2026-12-20 (2) · 12-20 오전 신규 라이브: Payhip 쿠우 스티커팩 11종 · built.indie · Pinterest 6핀 · KDP In review 4종 · note.com 제9기사 · dev.to 5315825",
                  "### 2026-12-20 (2) · 12-20 신규 라이브: Payhip 쿠우 스티커팩 14종 · built.indie · Pinterest 6핀 · KDP Live 2종 · In review 2종 · note.com 제9기사 · dev.to 5315825", 1)
    s = s.replace("2026-12-20 오전 @ome5 비서가 전한 신규 라이브를 이쪽 reader(r.jina.ai)·브라우저·비로그인 curl로 10:34~10:40 KST에 확인하고 공식 사이트에 반영했습니다.",
                  "2026-12-20 @ome5 비서가 전한 신규 라이브를 이쪽 reader(r.jina.ai)·브라우저·비로그인 curl로 10:34~11:55 KST에 확인하고 공식 사이트에 반영했습니다.", 1)
    s = s.replace("**1. Payhip 쿠우 스티커팩 11종 (정가 US$2.99 · 런칭 코드 → US$0.99 · 선착순 100명)**",
                  "**1. Payhip 쿠우 스티커팩 14종 (정가 US$2.99 · 런칭 코드 → US$0.99 · 선착순 100명)**", 1)
    if "payhip.com/b/XC6VB" not in s:
        lines = []
        for p in PACKS:
            lines.append("- https://payhip.com/b/" + p["ph"] + " · " + p["en"] + " · US$2.99 · 런칭 코드 " + p["code"] + " → US$0.99 (US$2 할인 · 선착순 100명) · 이쪽 reader 11:55 KST 200 · " + p["line"] + " · " + p["enit"])
        m = re.search(r'- https://payhip\.com/b/NY9OP[^\n]*\n', s)
        assert m, "llms-full NY9OP line"
        s = s[:m.end()] + "\n".join(lines) + "\n" + s[m.end():]
    s = s.replace("새싹 365(SPROUT365) · 인도네시아 라마단·발리·한류(INDO99) · 브라질 카니발·삼바·축구(BRAZIL99)\n",
                  "새싹 365(SPROUT365) · 인도네시아 라마단·발리·한류(INDO99) · 브라질 카니발·삼바·축구(BRAZIL99) · 멕시코 타코·마리아치·피에스타(MEXICO99) · 새싹 글로벌 유머·텐션(HUMOR99) · 203040 남성·회식·헬스·아재개그(MEN99)\n", 1)
    s = s.replace("- LINE Creators Market 심사 대기: 새싹 감동·위로 50367209(25호) · 새싹 심쿵 로맨스 50367508(26호) · 새싹 365 50368009(27호) · 인도네시아 50368499(28호)\n",
                  "- LINE Creators Market 심사 대기: 새싹 감동·위로 50367209(25호) · 새싹 심쿵 로맨스 50367508(26호) · 새싹 365 50368009(27호) · 인도네시아 50368499(28호) · 멕시코 50370155(32호) · 새싹 유머·텐션 50370434(33호) · 203040 남성 50371000(34호) · 1020 Z세대 50372563(37호) · 게이머 50372779(38호) · 쇼핑 50373015(39호) · 총 39팩 · 40~44호 제출 진행 중\n", 1)
    old4 = "**4. KDP In review 4종 (2026-12-20 @ome5 보고 · 주간 출간 한도 100% 소진)**\n\n"
    new4 = "**4. KDP Live 2종 · In review 2종 (2026-12-20 · KDP 자동메일 실측 · 주간 출간 한도 100% 소진)**\n\n"
    if old4 in s:
        s = s.replace(old4, new4, 1)
    s = s.replace("- 『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp · Title ID A3M06XH7ATK2IU · In review · ¥680 · 70% 인세 · KDP Select 가입 · 09:30 제출 · 72시간 내 심사 후 Live 전환 시 ASIN 발급 예정\n",
                  "- 『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp · Title ID A3M06XH7ATK2IU · **Live** · KDP Select 등록 확정 · ¥680 · 70% 인세 · 11:12:45 KST KDP 「Your book is available in the Kindle Store!」 메일 확인(Naver Mail uid 2099) · 09:30 제출\n", 1)
    s = s.replace("- MacBook & iPad Used Buyer Field Kit · Kindle eBook · Title ID A2RR7445OEFFK0 · In review · $3.99 · 70% 인세 $2.77 · KDP Select 미가입(비독점)\n",
                  "- MacBook & iPad Used Buyer Field Kit · Kindle eBook · Title ID A2RR7445OEFFK0 · **Live** · $3.99 · 70% 인세 $2.77 · KDP Select 미가입(비독점) · 11:42:45 KST KDP 메일 확인(uid 2102)\n", 1)
    s = s.replace("- channels.html#sab-1220-morning · cou-stickers.html#cou (23팩 · 탭 섹션 · #cou-pins-1220-1000)",
                  "- channels.html#sab-1220-morning · cou-stickers.html#cou (26팩 · 탭 섹션 · #cou-pins-1220-1000)", 1)
    if "**6. 스티커·이모티콘 심사 현황" not in s:
        add = ("\n**6. 스티커·이모티콘 심사 현황 (2026-12-20 11:55 기준)**\n\n"
               "- LINE Creators Market: **39팩 審査待ち** (37~39호 50372563 1020 Z세대 · 50372779 게이머 · 50373015 쇼핑 · 40~44호 반려동물·힐링·Yes/No·Sorry·Angry 제출 진행 중)\n"
               "- Stipop Studio: **14팩 Reviewing** (30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 15~16차 멕시코·새싹 유머·텐션 제출 진행 중)\n"
               "- NAVER OGQ Market: **Vol.1~17 발송 완료** (각 24종 · Vol.17 쇼핑·예스노 11:50 KST 발송 · Vol.18 사과·반려동물은 Gmail 발송 승인 대기 · 승인된 팩 0)\n")
        # append right after the "**5. 반영 페이지**" paragraph line
        m = re.search(r'(\*\*5\. 반영 페이지\*\*\n\n[^\n]*\n)', s)
        assert m, "llms-full 반영 페이지 block"
        s = s[:m.end()] + add + s[m.end():]

if s != orig:
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1

# ================================================================ sitemap.xml
s = read("sitemap.xml")
s2 = s
for page in ("channels.html", "books.html", "en-books.html", "cou-stickers.html"):
    pat = re.compile(r'(<loc>https://newlife0214509-ome\.github\.io/' + re.escape(page) + r'</loc><lastmod>)([^<]+)(</lastmod>)')
    s2 = pat.sub(lambda m: m.group(1) + "2026-12-20" + m.group(3), s2, count=1)
if s2 != s:
    write("sitemap.xml", s2)
    changed["sitemap.xml"] = 1

print("changed:", changed)
