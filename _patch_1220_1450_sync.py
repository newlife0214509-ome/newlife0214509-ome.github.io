# -*- coding: utf-8 -*-
"""2026-12-20 14:55 — Gumroad 라이브 5종(배경화면 30종 · 30초 감별 체크리스트 · 베트남 한글 교실 패키지 ·
2027 플래너 · 군대·충성) + 스티커 현황(Stipop 26팩 · OGQ Vol.25 진행 중) 동기화(멱등).

대상: index.html(밴드 2개) · books.html · en-books.html · channels.html · llms.txt · llms-full.txt ·
      ko-field-kit.html · en-iphone-repair.html · book-cou-vietnamese.html · en-cou-vietnamese.html · sitemap.xml
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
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
            assert new in s, "%s: anchor missing: %r" % (label, old[:90])
            continue
        assert n == 1, "%s: anchor count %d: %r" % (label, n, old[:90])
        s = s.replace(old, new, 1)
    return s


GUM = "https://gomgomhimusic.gumroad.com/l/"
WALL = GUM + "cou-panda-aesthetic-wallpapers-30-pack"
CHECK = GUM + "used-iphone-30-second-defect-check"
VN = GUM + "cou-panda-hangul-classroom-pack-vietnamese"
PLAN = GUM + "2027-cou-panda-digital-planner"
MIL = GUM + "cou-panda-pastel-military-salute-sticker-pack"

# ================================================================ index.html
s = read("index.html")
orig = s
s = sub(s, [
    ("겨울·온천(WINTER99)과 올인원 메가 번들(MEGA399)은 Gumroad에도 라이브(자동 할인 적용)입니다. LINE은 50팩이 심사 대기(審査待ち · 오늘 30/30회 한도 소진, 51호부터 내일 이어 올림)이고, Stipop은 20팩 Reviewing, OGQ는 Vol.1~24 발송 완료입니다.",
     "겨울·온천(WINTER99) · 군대·충성(MILITARY99) · 올인원 메가 번들(MEGA399)은 Gumroad에도 라이브입니다. LINE은 50팩이 심사 대기(審査待ち · 오늘 30/30회 한도 소진, 51호부터 내일 이어 올림)이고, Stipop은 26팩 Reviewing, OGQ는 Vol.1~24 발송 완료 · Vol.25 발송 진행 중입니다."),
    ("12월 19일 저녁 Payhip에 새로 올라온 상품입니다. 쿠우 올인원 메가 번들(정가 US$9.99 · 코드 MEGA399 → US$3.99 · 12월 20일 13:50 Gumroad에도 라이브) · 쿠우 배경화면 30종 팩(US$2.99 · 코드 WALL99 → US$0.99) · 2027 쿠우 판다 디지털 플래너(US$6.99 · 코드 PLAN2027 → US$2.99) · 중고 아이폰 30초 불량 감별 체크리스트(US$3.99 · 코드 CHECK99 → US$0.99) · 중고 맥북·아이패드 불량 감별 키트(US$1.99). 크몽 심사요청 2건(#952958 15,000&#50896; · #953315 19,000&#50896;)과 Redbubble 계정 심사, 초설 OST 상업용 BGM 팩 Gumroad 라이브(US$9.99 · 코드 BGM499 → US$4.99)도 함께 진행 중입니다.",
     "12월 19일 저녁 Payhip에 새로 올라온 상품으로, 12월 20일 Gumroad에도 모두 라이브입니다. 쿠우 올인원 메가 번들(정가 US$9.99 · 코드 MEGA399 → US$3.99 · Gumroad 라이브) · 쿠우 배경화면 30종 팩(US$2.99 · 코드 WALL99 → US$0.99 · Gumroad 라이브) · 2027 쿠우 판다 디지털 플래너(US$6.99 · 코드 PLAN2027 → US$2.99 · Gumroad 라이브) · 중고 아이폰 30초 불량 감별 체크리스트(US$3.99 · 코드 CHECK99 → US$0.99 · Gumroad 라이브) · 중고 맥북·아이패드 불량 감별 키트(US$1.99 · Payhip). 베트남 한글 교실 패키지 Gumroad 라이브(US$14.99 · 코드 VNCLASS99 → US$9.99) · 초설 OST 상업용 BGM 팩 Gumroad 라이브(US$9.99 · 코드 BGM499 → US$4.99) · 크몽 심사요청 2건(#952958 15,000&#50896; · #953315 19,000&#50896;)과 Redbubble 계정 심사도 함께 진행 중입니다."),
], "index")
if s != orig:
    write("index.html", s)
    changed["index.html"] = 1

# ================================================================ books.html
s = read("books.html")
orig = s
s = sub(s, [
    ('<td><a href="https://payhip.com/b/9JMaV" target="_blank" rel="noopener">Payhip</a> · <span style="color:#64748b">Gumroad: 출간 준비 중 (일일 생성 한도 대기)</span></td></tr>',
     '<td><a href="https://payhip.com/b/9JMaV" target="_blank" rel="noopener">Payhip</a> · <a href="' + MIL + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ("Payhip에는 12종 모두 라이브이고, Gumroad에는 11종이 라이브이며 겨울·온천은 2026-12-20 12:20 KST 게시(공개 페이지 US$2.99 → US$0.99 자동 적용), 군대·충성 1종은 일일 생성 한도로 출간 준비 중입니다.",
     "Payhip에는 12종 모두 라이브이고, Gumroad에는 12종 모두 라이브입니다(겨울·온천 2026-12-20 12:20 KST · 군대·충성 14:40 KST 게시 · 공개 페이지 curl 200 · 정가 US$2.99 → 코드 US$0.99)."),
    ('<tr><td><strong>쿠우 배경화면 30종 팩: iPhone · iPad · 데스크톱 4K</strong></td><td>파스텔 테마 10종 × 3기기: iPhone 10장 1290×2796(잠금 화면 시계 영역 비움) · iPad 10장 2048×2732 · 데스크톱 4K 10장 3840×2160 · 30종 미리보기 1장 · ZIP 16MB</td><td>US$2.99 · 코드 <b>WALL99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/E76AB" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<tr><td><strong>쿠우 배경화면 30종 팩: iPhone · iPad · 데스크톱 4K</strong></td><td>파스텔 테마 10종 × 3기기: iPhone 10장 1290×2796(잠금 화면 시계 영역 비움) · iPad 10장 2048×2732 · 데스크톱 4K 10장 3840×2160 · 30종 미리보기 1장 · ZIP 16MB</td><td>US$2.99 · 코드 <b>WALL99</b> → <b>US$0.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/E76AB" target="_blank" rel="noopener">Payhip</a> · <a href="' + WALL + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ('<tr><td><strong>2027 쿠우 판다 디지털 플래너 &amp; 시 다이어리: 56쪽 하이퍼링크 PDF + 스티커 24종</strong></td><td>56쪽 A4 하이퍼링크 플래너(2027 월간 12개월 · 주간 · 데일리 · 해빗 트래커 · 『초설』 힐링 시 노트 12편 국·영문 · 색칠 2쪽 · 노트 4종) + 데코 스티커 24종 PNG · ZIP 9MB</td><td>US$6.99 · 코드 <b>PLAN2027</b> → <b>US$2.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/w6rWK" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<tr><td><strong>2027 쿠우 판다 디지털 플래너 &amp; 시 다이어리: 56쪽 하이퍼링크 PDF + 스티커 24종</strong></td><td>56쪽 A4 하이퍼링크 플래너(2027 월간 12개월 · 주간 · 데일리 · 해빗 트래커 · 『초설』 힐링 시 노트 12편 국·영문 · 색칠 2쪽 · 노트 4종) + 데코 스티커 24종 PNG · ZIP 9MB</td><td>US$6.99 · 코드 <b>PLAN2027</b> → <b>US$2.99</b> (선착순 100명)</td><td><a href="https://payhip.com/b/w6rWK" target="_blank" rel="noopener">Payhip</a> · <a href="' + PLAN + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ("가격·코드는 2026-12-19 21:10 KST Payhip 상품 페이지 실측 기준입니다. 올인원 메가 번들은 2026-12-20 13:50 KST Gumroad에도 라이브(US$9.99 → MEGA399 자동 적용 US$3.99 · 첫 100명 · 14:05 KST 공개 페이지 curl 200)입니다.",
     "가격·코드는 2026-12-19 21:10 KST Payhip 상품 페이지 실측 기준입니다. 12월 20일 셋 다 Gumroad에도 라이브입니다 — 올인원 메가 번들(13:50 KST 게시 · US$9.99 → MEGA399 자동 적용 US$3.99 · 첫 100명) · 배경화면 30종(US$2.99 → WALL99 US$0.99) · 2027 플래너(14:29 KST 게시 · US$6.99 → PLAN2027 US$2.99 · 첫 100명) · 공개 페이지 curl 200."),
    ('<td>Payhip US$3.99 · 코드 <b>CHECK99</b> → <b>US$0.99</b>(선착순 100명) · 크몽 심사요청 15,000원(#952958)</td><td><a href="https://payhip.com/b/SE69R" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<td>Payhip · Gumroad US$3.99 · 코드 <b>CHECK99</b> → <b>US$0.99</b>(선착순 100명) · 크몽 심사요청 15,000원(#952958)</td><td><a href="https://payhip.com/b/SE69R" target="_blank" rel="noopener">Payhip</a> · <a href="' + CHECK + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ("크몽 두 건(#952958 픽스유 중고 아이폰 30초 불량 감별 체크리스트 15,000원 · #953315 중고 맥북·아이패드 불량 감별 키트 19,000원)은 0원 심사요청 제출 완료 상태이며 영업일 7일 이내 심사입니다.",
     "중고 아이폰 30초 체크리스트는 12월 20일 Gumroad에도 라이브입니다(US$3.99 → CHECK99 US$0.99 · curl 200). 크몽 두 건(#952958 픽스유 중고 아이폰 30초 불량 감별 체크리스트 15,000원 · #953315 중고 맥북·아이패드 불량 감별 키트 19,000원)은 0원 심사요청 제출 완료 상태이며 영업일 7일 이내 심사입니다."),
    ('무료 5쪽 맛보기 샘플도 함께 만들었고 <a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Payhip</a>에 2026-12-20 등록됐습니다.',
     '무료 5쪽 맛보기 샘플도 함께 만들었고 <a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Payhip</a>과 <a href="' + VN + '" target="_blank" rel="noopener">Gumroad</a>에 2026-12-20 등록됐습니다.'),
    ('<td>Payhip US$14.99 · 코드 <b>VNCLASS99</b> → <b>US$9.99</b> (US$5 할인 · 선착순 100명) · 무료 5쪽 맛보기 PDF 별도</td><td><a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<td>Payhip · Gumroad US$14.99 · 코드 <b>VNCLASS99</b> → <b>US$9.99</b> (US$5 할인 · 선착순 100명) · 무료 5쪽 맛보기 PDF 별도</td><td><a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Payhip</a> · <a href="' + VN + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ("2026-12-20 04:03 KST 이쪽 브라우저 실측 기준입니다. 정가 US$14.99 · VNCLASS99 → US$9.99 · ZIP 3MB · 쿠우는 오명은의 등록상표 캐릭터(한국 특허청 상표등록 제40-2407604호)입니다.",
     "2026-12-20 04:03 KST 이쪽 브라우저(Payhip) · 15:00 KST curl(Gumroad, 51,396B 200) 실측 기준입니다. 정가 US$14.99 · VNCLASS99 → US$9.99 · ZIP 3MB · 쿠우는 오명은의 등록상표 캐릭터(한국 특허청 상표등록 제40-2407604호)입니다."),
    ("· 쿠우 올인원 메가 번들 US$9.99(MEGA399 자동 적용 US$3.99) · 쿠우 겨울·온천 스티커팩 US$2.99(WINTER99 자동 적용 US$0.99).",
     "· 쿠우 올인원 메가 번들 US$9.99(MEGA399 자동 적용 US$3.99) · 쿠우 겨울·온천 스티커팩 US$2.99(WINTER99 자동 적용 US$0.99) · 쿠우 배경화면 30종 US$2.99(WALL99 → US$0.99) · 2027 플래너 US$6.99(PLAN2027 → US$2.99) · 중고 아이폰 30초 체크리스트 US$3.99(CHECK99 → US$0.99) · 베트남 한글 교실 패키지 US$14.99(VNCLASS99 → US$9.99) · 쿠우 군대·충성 스티커팩 US$2.99(MILITARY99 → US$0.99)."),
], "books")
# 멱등 보호: 크몽 문장 앞 Gumroad 안내는 old 앵커가 new 안에 남아 있어 두 번 돌리면 겹칠 수 있다.
_dup = ("중고 아이폰 30초 체크리스트는 12월 20일 Gumroad에도 라이브입니다(US$3.99 → CHECK99 US$0.99 · curl 200). " * 2)
_one = "중고 아이폰 30초 체크리스트는 12월 20일 Gumroad에도 라이브입니다(US$3.99 → CHECK99 US$0.99 · curl 200). "
if s.count(_dup):
    s = s.replace(_dup, _one, 1)
if s != orig:
    write("books.html", s)
    changed["books.html"] = 1

# ================================================================ en-books.html
s = read("en-books.html")
orig = s
s = sub(s, [
    ('<td><a href="https://payhip.com/b/9JMaV" target="_blank" rel="noopener">Payhip</a> · <span style="color:#64748b">Gumroad: coming soon (waiting for the daily slot)</span></td></tr>',
     '<td><a href="https://payhip.com/b/9JMaV" target="_blank" rel="noopener">Payhip</a> · <a href="' + MIL + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ("Payhip has all twelve packs live; Gumroad has eleven live, with Winter Snow &amp; Onsen published on 20 December 2026 at 12:20 KST (US$2.99 → US$0.99 applied at checkout) and Military &amp; Salute still waiting for the daily product slot.",
     "Payhip has all twelve packs live and Gumroad has all twelve live too (Winter Snow &amp; Onsen published on 20 December 2026 at 12:20 KST and Military &amp; Salute at 14:40 KST; US$2.99 → US$0.99 with the launch code)."),
    ('<tr><td><strong>Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad &amp; Desktop 4K</strong></td><td>10 pastel themes × 3 sizes: iPhone 10 JPG 1290×2796 (top kept clear for the lock-screen clock) · iPad 10 JPG 2048×2732 · Desktop 4K 10 JPG 3840×2160 · one preview sheet of all 30 · ZIP 16 MB</td><td>US$2.99 · code <b>WALL99</b> → <b>US$0.99</b> (first 100 orders)</td><td><a href="https://payhip.com/b/E76AB" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<tr><td><strong>Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad &amp; Desktop 4K</strong></td><td>10 pastel themes × 3 sizes: iPhone 10 JPG 1290×2796 (top kept clear for the lock-screen clock) · iPad 10 JPG 2048×2732 · Desktop 4K 10 JPG 3840×2160 · one preview sheet of all 30 · ZIP 16 MB</td><td>US$2.99 · code <b>WALL99</b> → <b>US$0.99</b> (first 100 orders)</td><td><a href="https://payhip.com/b/E76AB" target="_blank" rel="noopener">Payhip</a> · <a href="' + WALL + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ('<tr><td><strong>2027 Cou Panda Digital Planner &amp; Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers</strong></td><td>56-page A4 hyperlinked planner: 12 monthly planners with 2027 Korean public holidays · weekly and daily pages · habit trackers · 12 CHOSEOL poem notes in Korean and English · 2 coloring pages · 4 note pages · 24 decor sticker designs (die-cut and plain PNG) · ZIP 9 MB</td><td>US$6.99 · code <b>PLAN2027</b> → <b>US$2.99</b> (first 100 orders)</td><td><a href="https://payhip.com/b/w6rWK" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<tr><td><strong>2027 Cou Panda Digital Planner &amp; Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers</strong></td><td>56-page A4 hyperlinked planner: 12 monthly planners with 2027 Korean public holidays · weekly and daily pages · habit trackers · 12 CHOSEOL poem notes in Korean and English · 2 coloring pages · 4 note pages · 24 decor sticker designs (die-cut and plain PNG) · ZIP 9 MB</td><td>US$6.99 · code <b>PLAN2027</b> → <b>US$2.99</b> (first 100 orders)</td><td><a href="https://payhip.com/b/w6rWK" target="_blank" rel="noopener">Payhip</a> · <a href="' + PLAN + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ("The All-in-One Mega Bundle is also live on Gumroad (published 20 December 2026 at 13:50 KST; US$9.99 → US$3.99 with MEGA399 applied at checkout, first 100 orders).",
     "All three are also live on Gumroad: the All-in-One Mega Bundle (published 20 December 2026 at 13:50 KST; US$9.99 → US$3.99 with MEGA399 applied at checkout, first 100 orders), the Aesthetic Wallpapers 30-Pack (US$2.99 → US$0.99 with WALL99, first 100 orders) and the 2027 Planner (published 20 December 2026 at 14:29 KST; US$6.99 → US$2.99 with PLAN2027, first 100 orders)."),
    ('<td>US$3.99 · code <b>CHECK99</b> → <b>US$0.99</b> (first 100 buyers)</td><td><a href="https://payhip.com/b/SE69R" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<td>US$3.99 · code <b>CHECK99</b> → <b>US$0.99</b> (first 100 buyers)</td><td><a href="https://payhip.com/b/SE69R" target="_blank" rel="noopener">Payhip</a> · <a href="' + CHECK + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ("Checked on Payhip 19 December 2026 (21:10 KST). The same two checklists are in review on Kmong for Korean buyers",
     "Checked on Payhip 19 December 2026 (21:10 KST). The Used iPhone 30-Second Defect Check is also live on Gumroad (US$3.99 → US$0.99 with CHECK99, checked 20 December 2026 15:00 KST). The same two checklists are in review on Kmong for Korean buyers"),
    ('A free 5-page sample is also prepared. Listed on <a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Payhip</a> on 20 December 2026.',
     'A free 5-page sample is also prepared. Listed on <a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Payhip</a> and <a href="' + VN + '" target="_blank" rel="noopener">Gumroad</a> on 20 December 2026.'),
    ('<td>US$14.99 · code <b>VNCLASS99</b> → <b>US$9.99</b> (US$5 off · first 100 buyers) · free 5-page sample PDF</td><td><a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<td>US$14.99 · code <b>VNCLASS99</b> → <b>US$9.99</b> (US$5 off · first 100 buyers) · free 5-page sample PDF</td><td><a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Payhip</a> · <a href="' + VN + '" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ("Checked in our browser on 20 December 2026 (04:03 KST). List US$14.99 · VNCLASS99 → US$9.99 · ZIP 3 MB.",
     "Checked in our browser (Payhip) on 20 December 2026 (04:03 KST) and by curl (Gumroad, 51,396B 200) at 15:00 KST. List US$14.99 · VNCLASS99 → US$9.99 · ZIP 3 MB."),
    ("· COU Panda All-in-One Mega Bundle US$9.99 (MEGA399 → US$3.99) · COU Panda Winter Snow &amp; Onsen sticker pack US$2.99 (WINTER99 → US$0.99). Year-end code <b>WINTER30</b> takes 30% off every paid product through December 31, 2026.",
     "· COU Panda All-in-One Mega Bundle US$9.99 (MEGA399 → US$3.99) · COU Panda Winter Snow &amp; Onsen sticker pack US$2.99 (WINTER99 → US$0.99) · COU Panda Aesthetic Wallpapers 30-Pack US$2.99 (WALL99 → US$0.99) · 2027 Cou Panda Digital Planner US$6.99 (PLAN2027 → US$2.99) · Used iPhone 30-Second Defect Check US$3.99 (CHECK99 → US$0.99) · COU Panda Hangul Classroom Pack (Vietnamese) US$14.99 (VNCLASS99 → US$9.99) · COU Panda Military &amp; Salute sticker pack US$2.99 (MILITARY99 → US$0.99). Year-end code <b>WINTER30</b> takes 30% off every paid product through December 31, 2026."),
], "en-books")
if s != orig:
    write("en-books.html", s)
    changed["en-books.html"] = 1

# ================================================================ channels.html
s = read("channels.html")
orig = s

# heading
s = sub(s, [
    ('<h2 id="sab-1220-morning">12월 20일 신규 라이브: Payhip 쿠우 스티커팩 17종 · Gumroad 3종(올인원 메가 번들 · 초설 OST 상업용 BGM 팩 · 겨울·온천) · built.indie 픽스유 제품 페이지 · Pinterest 6핀(영상 3 · 신작 3) · KDP Live 3종 · In review 1종 · note.com 제9기사 · dev.to 5315825 (2026-12-20 @ome5 보고 · 이쪽 실측)</h2>',
     '<h2 id="sab-1220-morning">12월 20일 신규 라이브: Payhip 쿠우 스티커팩 17종 · Gumroad 8종(올인원 메가 번들 · 초설 OST 상업용 BGM 팩 · 겨울·온천 · 배경화면 30종 · 2027 플래너 · 30초 감별 체크리스트 · 베트남 한글 교실 패키지 · 군대·충성) · built.indie 픽스유 제품 페이지 · Pinterest 6핀(영상 3 · 신작 3) · KDP Live 3종 · In review 1종 · note.com 제9기사 · dev.to 5315825 (2026-12-20 @ome5 보고 · 이쪽 실측)</h2>'),
    # military row (12-19 table)
    ('<tr><td><a href="https://payhip.com/b/9JMaV" target="_blank" rel="noopener">Payhip — Cou Panda Kawaii Military &amp; Salute Sticker Pack — 16 PNGs (9JMaV)</a> · Gumroad 준비 중</td><td>2026-12-19 라이브 · 브라우저 실측 <b>US$2.99</b> · 런칭 코드 <b>MILITARY99</b> → <b>US$0.99</b>(선착순 100명) · Gumroad는 일일 생성 한도로 <b>출간 준비 중</b>(12-20 12:52 재시도 후 미게시 · 공개 URL 404)</td></tr>',
     '<tr><td><a href="https://payhip.com/b/9JMaV" target="_blank" rel="noopener">Payhip — Cou Panda Kawaii Military &amp; Salute Sticker Pack — 16 PNGs (9JMaV)</a> · <a href="' + MIL + '" target="_blank" rel="noopener">Gumroad</a></td><td>2026-12-19 라이브 · 브라우저 실측 <b>US$2.99</b> · 런칭 코드 <b>MILITARY99</b> → <b>US$0.99</b>(선착순 100명) · <b>Gumroad 2026-12-20 14:40 KST 게시 라이브</b>(bgomwd · $2.99 → MILITARY99 $0.99 · ZIP 12.0MB · curl 200)</td></tr>'),
    # review section heading + rows
    ('<h2 id="cou-sticker-reviews-1219">쿠우 스티커 팩 심사 제출 — LINE 50팩 · Stipop 20팩 · 네이버 OGQ Vol.1~24 발송 완료 (2026-12-20 14:05 기준)</h2>',
     '<h2 id="cou-sticker-reviews-1219">쿠우 스티커 팩 심사 제출 — LINE 50팩 · Stipop 26팩 · 네이버 OGQ Vol.1~24 발송 완료 · Vol.25 진행 중 (2026-12-20 14:55 기준)</h2>'),
    ('<tr><td><b>Stipop Studio</b> — Reviewing (<b>20팩</b>)</td><td><b>30321</b> Office Reaction · <b>30346</b> Convenience Daily · <b>30373</b> Animated Everyday · <b>31101</b> Dubai Middle East · <b>31109</b> Thailand &amp; Taiwan · <b>31133</b> K-POP · <b>31158</b> K-Food · <b>31168</b> Sprout Heart Comfort · <b>31182</b> Sprout Romance · <b>31191</b> Sprout 365 Everyday · <b>31205</b> Indonesia Ramadan · <b>31213</b> Brazil Carnival · <b>31223</b> Philippines Fiesta · <b>31248</b> Paris K-Beauty · <b>31266</b> Mexico(15차 12:15) · <b>31279</b> Sprout Humor(16차 12:15) · <b>31289</b> 203040 Men\'s Moments(17차 12:26) · <b>31301</b> Cou Sprout Office Woman(18차 12:35) · <b>31332</b> 405060 Family Love(19차 13:19) · <b>31341</b> 1020 Gen Z Moments(20차 13:28). 21~22차(반려동물·힐링) 제출 진행 중. studio.stipop.io · 작가 GomGomHiStudio · 심사 보통 영업일 2~3일. 승인 전에는 Stipop에서 판매하지 않습니다.</td></tr>',
     '<tr><td><b>Stipop Studio</b> — Reviewing (<b>26팩</b>)</td><td><b>30321</b> Office Reaction · <b>30346</b> Convenience Daily · <b>30373</b> Animated Everyday · <b>31101</b> Dubai Middle East · <b>31109</b> Thailand &amp; Taiwan · <b>31133</b> K-POP · <b>31158</b> K-Food · <b>31168</b> Sprout Heart Comfort · <b>31182</b> Sprout Romance · <b>31191</b> Sprout 365 Everyday · <b>31205</b> Indonesia Ramadan · <b>31213</b> Brazil Carnival · <b>31223</b> Philippines Fiesta · <b>31248</b> Paris K-Beauty · <b>31266</b> Mexico(15차 12:15) · <b>31279</b> Sprout Humor(16차 12:15) · <b>31289</b> 203040 Men\'s Moments(17차 12:26) · <b>31301</b> Cou Sprout Office Woman(18차 12:35) · <b>31332</b> 405060 Family Love(19차 13:19) · <b>31341</b> 1020 Gen Z Moments(20차 13:28) · <b>31397</b> Clinic &amp; Recovery(23차 14:16) · <b>31408</b> Drive &amp; Parking(24차 14:25) · <b>31424</b> World Food Tour(25차 14:35) · <b>31433</b> Dessert &amp; Eats(26차 14:43). studio.stipop.io · 작가 GomGomHiStudio · 심사 보통 영업일 2~3일. 승인 전에는 Stipop에서 판매하지 않습니다.</td></tr>'),
    ('<tr><td><b>네이버 OGQ 마켓</b> — <b>Vol.1~24 발송 완료</b></td><td>각 24종(740×640 · 흰 테두리 · AI 생성(전부) · 네이버 블로그·카페 댓글, 밴드, 채팅+용)을 <b>fulab@naver.com</b>으로 순서대로 발송했습니다. 12월 20일 오후: Vol.23 월드푸드·카페디저트 24종 13:45 KST 발송 · INBOX uid 2112 · Vol.24 생활케어·문화·우주 24종 13:53 KST 발송 · INBOX uid 2113. 누적 576종. 승인된 팩은 아직 없습니다.</td></tr>',
     '<tr><td><b>네이버 OGQ 마켓</b> — <b>Vol.1~24 발송 완료 · Vol.25 발송 진행 중</b></td><td>각 24종(740×640 · 흰 테두리 · AI 생성(전부) · 네이버 블로그·카페 댓글, 밴드, 채팅+용)을 <b>fulab@naver.com</b>으로 순서대로 발송했습니다. 12월 20일 오후: Vol.23 월드푸드·카페디저트 24종 13:45 KST 발송 · INBOX uid 2112 · Vol.24 생활케어·문화·우주 24종 13:53 KST 발송 · INBOX uid 2113. 누적 576종. Vol.25는 개발자·IT·AI 직장인 12종 + 자취·집안일·분리수거 12종 = 24종으로 발송 준비 중입니다. 승인된 팩은 아직 없습니다.</td></tr>'),
    # sticker status row in sab-1220-morning
    ('<tr><td>스티커 · 이모티콘 심사 현황 (2026-12-20 14:05 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)</td>',
     '<tr><td>스티커 · 이모티콘 심사 현황 (2026-12-20 14:55 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)</td>'),
], "channels-head")

old_st = '<b>LINE 크리에이터스 마켓</b>: <b>50팩 심사 대기</b>(審査待ち) · 12월 20일 35~50호 추가(35호 2030 여성 직장인 50371503 · 36호 405060 가족 50371901 · 37호 1020 Z세대 50372563 · 38호 게이머 50372779 · 39호 쇼핑 50373015 · 40호 반려동물 집사 50373434 · 41호 힐링·딥슬립 50373656 · 42호 예스·노 50373871 · 43호 미안해·사과 50374106 · 44호 삐짐·화남 50374383 · 45호 오열·눈물 50374895 · 46호 굿모닝·굿나잇 50375144 · 47호 수줍·고마워 50375363 · 48호 주식·코인 50376824 · 49호 병원·검진 50377253 · 50호 드라이브·주차 50377477). 오늘 일일 한도 30/30회 소진 · 51호부터 12월 21일 00:00 리셋 뒤. <b>Stipop Studio</b>: <b>20팩 Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266(멕시코) · 31279(새싹 유머·텐션) · 31289(203040 남성) · 31301(2030 여성 직장인) · 31332(405060 가족) · 31341(1020 Z세대) · 21~22차(반려동물·힐링) 제출 진행 중. <b>NAVER OGQ Market</b>: <b>Vol.1~24 발송 완료</b>(각 24종 · Vol.23 월드푸드·카페디저트 13:45 KST · Vol.24 생활케어·문화·우주 13:53 KST 발송, fulab@naver.com 수신 확인). 승인된 팩은 아직 없습니다.'
new_st = '<b>LINE 크리에이터스 마켓</b>: <b>50팩 심사 대기</b>(審査待ち) · 12월 20일 35~50호 추가(35호 2030 여성 직장인 50371503 · 36호 405060 가족 50371901 · 37호 1020 Z세대 50372563 · 38호 게이머 50372779 · 39호 쇼핑 50373015 · 40호 반려동물 집사 50373434 · 41호 힐링·딥슬립 50373656 · 42호 예스·노 50373871 · 43호 미안해·사과 50374106 · 44호 삐짐·화남 50374383 · 45호 오열·눈물 50374895 · 46호 굿모닝·굿나잇 50375144 · 47호 수줍·고마워 50375363 · 48호 주식·코인 50376824 · 49호 병원·검진 50377253 · 50호 드라이브·주차 50377477). 오늘 일일 한도 30/30회 소진 · 51호부터 12월 21일 00:00 리셋 뒤. <b>Stipop Studio</b>: <b>26팩 Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266(멕시코) · 31279(새싹 유머·텐션) · 31289(203040 남성) · 31301(2030 여성 직장인) · 31332(405060 가족) · 31341(1020 Z세대) · 31397(병원·회복) · 31408(드라이브·주차) · 31424(월드푸드) · 31433(카페·디저트). <b>NAVER OGQ Market</b>: <b>Vol.1~24 발송 완료 · Vol.25 발송 진행 중</b>(각 24종 · Vol.23 월드푸드·카페디저트 13:45 KST · Vol.24 생활케어·문화·우주 13:53 KST 발송, fulab@naver.com 수신 확인 · Vol.25 개발자·IT 12 + 자취·집안일·분리수거 12 = 24종). 승인된 팩은 아직 없습니다.'
s = sub(s, [(old_st, new_st)], "channels-sticker-status")

# insert 5 Gumroad rows after winter Gumroad row (before built.indie row)
if "gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack" not in s:
    m = re.search(r'<tr><td><a href="https://gomgomhimusic\.gumroad\.com/l/cou-panda-winter-snow-onsen-sticker-pack".*?</tr>\n', s, re.S)
    assert m, "channels winter Gumroad row"
    rows = [
        ('<tr><td><a href="' + WALL + '" target="_blank" rel="noopener">Gumroad · Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone, iPad &amp; Desktop 4K (hgarwm)</a></td>'
         '<td>2026-12-20 Published · 이쪽 curl <b>200 · 51,461B</b> · 정가 <b>$2.99</b> → <b>WALL99</b> <b>$0.99</b> ($2 off · 첫 100명) · ZIP 16.7MB · Design &gt; Graphics · 공개 HTML is_published:true · Payhip에도 라이브(E76AB) · 공식 사이트: <a href="/books.html#cou-digital-packs-1219">books.html</a> · <a href="/cou-stickers.html#cou-digital-packs-1219">cou-stickers.html</a> · <a href="/#cou">index.html#cou</a></td></tr>\n'),
        ('<tr><td><a href="' + CHECK + '" target="_blank" rel="noopener">Gumroad · Used iPhone 30-Second Defect Check: Pocket Checklist + Notion Tracker (IMEI, Activation Lock, Parts History) (iqude)</a></td>'
         '<td>2026-12-20 Published · 이쪽 curl <b>200 · 53,701B</b> · 정가 <b>$3.99</b> → <b>CHECK99</b> <b>$0.99</b> ($3 off · 첫 100명) · ZIP 439KB · 공개 HTML is_published:true · Payhip에도 라이브(SE69R) · 공식 사이트: <a href="/books.html#fixu-checklists-1219">books.html</a> · <a href="/ko-field-kit.html">ko-field-kit.html</a> · <a href="/en-iphone-repair.html">en-iphone-repair.html</a></td></tr>\n'),
        ('<tr><td><a href="' + VN + '" target="_blank" rel="noopener">Gumroad · Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition (klpunc)</a></td>'
         '<td>2026-12-20 Published · 이쪽 curl <b>200 · 51,396B</b> · 정가 <b>$14.99</b> → <b>VNCLASS99</b> <b>$9.99</b> ($5 off · 첫 100명) · ZIP 2.9MB · 공개 HTML is_published:true · Payhip에도 라이브(wmyIf) · 공식 사이트: <a href="/books.html#cou-vn-classroom-1220">books.html</a> · <a href="/en-books.html#cou-vn-classroom-1220">en-books.html</a></td></tr>\n'),
        ('<tr><td><a href="' + PLAN + '" target="_blank" rel="noopener">Gumroad · 2027 Cou Panda Digital Planner &amp; Poem Diary: 56-Page Hyperlinked PDF for GoodNotes, iPad + 24 Stickers (pjuzqp)</a></td>'
         '<td>2026-12-20 14:29 KST Published · 이쪽 curl <b>200 · 53,965B</b> · 정가 <b>$6.99</b> → <b>PLAN2027</b> <b>$2.99</b> ($4 off · 첫 100명) · ZIP 9.1MB · 공개 HTML is_published:true · Payhip에도 라이브(w6rWK) · 공식 사이트: <a href="/books.html#cou-digital-packs-1219">books.html</a> · <a href="/cou-stickers.html#cou-digital-packs-1219">cou-stickers.html</a> · <a href="/#cou">index.html#cou</a></td></tr>\n'),
        ('<tr><td><a href="' + MIL + '" target="_blank" rel="noopener">Gumroad · Cou Panda Pastel Military &amp; Salute Digital Sticker Pack — 16 Kawaii PNGs (bgomwd)</a></td>'
         '<td>2026-12-20 14:40 KST Published · 이쪽 curl <b>200 · 51,705B</b> · 정가 <b>$2.99</b> → <b>MILITARY99</b> <b>$0.99</b> ($2 off · 첫 100명) · ZIP 12.0MB · 공개 HTML is_published:true · Payhip에도 라이브(9JMaV) · 공식 사이트: <a href="/cou-stickers.html#cou">cou-stickers.html</a> · <a href="/#cou">index.html#cou</a></td></tr>\n'),
    ]
    s = s[:m.end()] + "".join(rows) + s[m.end():]

if s != orig:
    write("channels.html", s)
    changed["channels.html"] = 1

# ================================================================ llms.txt
s = read("llms.txt")
orig = s
s = sub(s, [
    ("## 2026-12-19 쿠우 디지털 스티커팩 12종 라이브 — Payhip 12 · Gumroad 11 (겨울·온천은 12-20 라이브 · 군대는 준비 중)",
     "## 2026-12-19 쿠우 디지털 스티커팩 12종 라이브 — Payhip 12 · Gumroad 12 (겨울·온천 12-20 12:20 · 군대·충성 12-20 14:40 라이브)"),
    ("- **Gumroad 겨울·온천은 2026-12-20 12:20 KST 게시(라이브)** — https://gomgomhimusic.gumroad.com/l/cou-panda-winter-snow-onsen-sticker-pack · 정가 $2.99 · `WINTER99` 자동 적용 $0.99 · ZIP 12.2MB · 공개 페이지 curl 200(51,616B). 군대·충성 16종(`MILITARY99`)은 하루 상품 생성 한도로 출간 준비 중(2026-12-20 12:52 재시도 후 미게시 · 공개 URL 404). Payhip에는 두 종 모두 라이브.",
     "- **Gumroad 겨울·온천은 2026-12-20 12:20 KST 게시(라이브)** — https://gomgomhimusic.gumroad.com/l/cou-panda-winter-snow-onsen-sticker-pack · 정가 $2.99 · `WINTER99` 자동 적용 $0.99 · ZIP 12.2MB · 공개 페이지 curl 200(51,616B). **군대·충성 16종(`MILITARY99`)도 2026-12-20 14:40 KST 게시(라이브)** — https://gomgomhimusic.gumroad.com/l/cou-panda-pastel-military-salute-sticker-pack · 정가 $2.99 → `MILITARY99` $0.99 · ZIP 12.0MB · 공개 페이지 curl 200(51,705B). 12종 모두 Payhip·Gumroad 라이브."),
], "llms")
if s != orig:
    write("llms.txt", s)
    changed["llms.txt"] = 1

SEC5 = """## 2026-12-20 (5) Gumroad 신규 라이브 5종(배경화면 30종 · 30초 감별 체크리스트 · 베트남 한글 교실 패키지 · 2027 플래너 · 군대·충성) · 스티커 현황 LINE 50 · Stipop 26 · OGQ Vol.25 진행 중

- **Gumroad 신규 라이브 5종 (2026-12-20 · 이쪽 curl 200 · 공개 HTML is_published:true · 정가 → 런칭 코드 할인)**
  - 📱 **Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone, iPad &amp; Desktop 4K** https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack · permalink hgarwm · 정가 $2.99 → `WALL99` **$0.99** ($2 off · 첫 100명) · ZIP 16.7MB · Payhip에도 라이브(E76AB)
  - 🛠️ **Used iPhone 30-Second Defect Check: Pocket Checklist + Notion Tracker (IMEI, Activation Lock, Parts History)** https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check · permalink iqude · 정가 $3.99 → `CHECK99` **$0.99** ($3 off · 첫 100명) · ZIP 439KB · Payhip에도 라이브(SE69R)
  - 🇻🇳 **Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition** https://gomgomhimusic.gumroad.com/l/cou-panda-hangul-classroom-pack-vietnamese · permalink klpunc · 정가 $14.99 → `VNCLASS99` **$9.99** ($5 off · 첫 100명) · ZIP 2.9MB · Payhip에도 라이브(wmyIf)
  - 📓 **2027 Cou Panda Digital Planner &amp; Poem Diary: 56-Page Hyperlinked PDF for GoodNotes, iPad + 24 Stickers** https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner · permalink pjuzqp · 14:29 KST 게시 · 정가 $6.99 → `PLAN2027` **$2.99** ($4 off · 첫 100명) · ZIP 9.1MB · Payhip에도 라이브(w6rWK)
  - 🪖 **Cou Panda Pastel Military &amp; Salute Digital Sticker Pack — 16 Kawaii PNGs** https://gomgomhimusic.gumroad.com/l/cou-panda-pastel-military-salute-sticker-pack · permalink bgomwd · 14:40 KST 게시 · 정가 $2.99 → `MILITARY99` **$0.99** ($2 off · 첫 100명) · ZIP 12.0MB · Payhip에도 라이브(9JMaV)
- **스티커·이모티콘 심사 현황 (2026-12-20 14:55 기준)**
  - LINE Creators Market: **50팩 審査待ち** (12-20 35~50호 16팩 추가: 35호 2030 여성 직장인 50371503 · 36호 405060 가족 50371901 · 37호 1020 Z세대 50372563 · 38호 게이머 50372779 · 39호 쇼핑 50373015 · 40호 반려동물 집사 50373434 · 41호 힐링·딥슬립 50373656 · 42호 예스·노 50373871 · 43호 미안해·사과 50374106 · 44호 삐짐·화남 50374383 · 45호 오열·눈물 50374895 · 46호 굿모닝·굿나잇 50375144 · 47호 수줍·고마워 50375363 · 48호 주식·코인 50376824 · 49호 병원·검진 50377253 · 50호 드라이브·주차 50377477 · 오늘 30/30회 한도 소진 · 51호부터 12-21 00:00 리셋 뒤)
  - Stipop Studio: **26팩 Reviewing** (30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 Mexico · 31279 Sprout Humor · 31289 203040 Men · 31301 Office Woman · 31332 405060 Family · 31341 1020 Gen Z · 31397 Clinic &amp; Recovery(23차 14:16) · 31408 Drive &amp; Parking(24차 14:25) · 31424 World Food Tour(25차 14:35) · 31433 Dessert &amp; Eats(26차 14:43))
  - NAVER OGQ Market: **Vol.1~24 발송 완료 · Vol.25 발송 진행 중** (각 24종 · Vol.25 개발자·IT·AI 직장인 12 + 자취·집안일·분리수거 12 = 24종 · 승인된 팩 0)
- 공식 사이트 반영: https://newlife0214509-ome.github.io/cou-stickers.html · https://newlife0214509-ome.github.io/#cou · https://newlife0214509-ome.github.io/books.html#cou-digital-packs-1219 · https://newlife0214509-ome.github.io/en-books.html#cou-digital-packs-1219 · https://newlife0214509-ome.github.io/books.html#cou-vn-classroom-1220 · https://newlife0214509-ome.github.io/en-books.html#cou-vn-classroom-1220 · https://newlife0214509-ome.github.io/books.html#fixu-checklists-1219 · https://newlife0214509-ome.github.io/channels.html#sab-1220-morning

"""
s = read("llms.txt")
if "## 2026-12-20 (5) Gumroad 신규 라이브 5종" not in s:
    anchor = "\n## 매장 요약\n"
    assert s.count(anchor) == 1
    s = s.replace(anchor, "\n" + SEC5 + anchor, 1)
    write("llms.txt", s)
    changed["llms.txt-sec5"] = 1

NEWS5 = ("- 2026-12-20 (5) · **Gumroad 신규 라이브 5종(이쪽 curl 200 · 공개 HTML is_published:true)**: "
         "📱 쿠우 배경화면 30종 https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack (hgarwm · $2.99 → WALL99 $0.99) · "
         "🛠️ 픽스유 중고 아이폰 30초 불량 감별 체크리스트 https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check (iqude · $3.99 → CHECK99 $0.99) · "
         "🇻🇳 베트남 한글 교실 패키지 https://gomgomhimusic.gumroad.com/l/cou-panda-hangul-classroom-pack-vietnamese (klpunc · $14.99 → VNCLASS99 $9.99) · "
         "📓 2027 쿠우 디지털 플래너 https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner (pjuzqp · 14:29 KST · $6.99 → PLAN2027 $2.99) · "
         "🪖 쿠우 군대·충성 16종 https://gomgomhimusic.gumroad.com/l/cou-panda-pastel-military-salute-sticker-pack (bgomwd · 14:40 KST · $2.99 → MILITARY99 $0.99) — 전부 첫 100명 · "
         "스티커 현황: LINE 50팩 심사 대기 · Stipop 26팩 Reviewing(31397 · 31408 · 31424 · 31433 추가) · OGQ Vol.1~24 발송 완료 · Vol.25 발송 진행 중. "
         "공식 사이트 cou-stickers.html(플래너·배경화면·군대 Gumroad 버튼 · Stipop 26 · OGQ Vol.25) · index.html#cou · books/en-books(5종 Gumroad 링크) · channels.html#sab-1220-morning · llms/llms-full 갱신.\n")
s = read("llms.txt")
if "2026-12-20 (5) · **Gumroad 신규 라이브 5종" not in s:
    m = re.search(r"- 2026-12-20 \(4\) · \*\*@ome5 12:00~13:55 라이브 동기화[^\n]*\n", s)
    assert m, "llms news (4)"
    s = s[:m.end()] + "\n" + NEWS5 + s[m.end():]
    write("llms.txt", s)
    changed["llms.txt-news5"] = 1

# ================================================================ llms-full.txt
FULL5 = """
### 2026-12-20 (5) · Gumroad 신규 라이브 5종(배경화면 30종 · 30초 감별 체크리스트 · 베트남 한글 교실 패키지 · 2027 플래너 · 군대·충성) · 스티커 현황 LINE 50팩 · Stipop 26팩 · OGQ Vol.1~24 발송 완료 · Vol.25 진행 중

**1. Gumroad 신규 라이브 5종 (2026-12-20 · 이쪽 curl 200 · 공개 HTML is_published:true · 정가 → 런칭 코드 할인 · 첫 100명)**

- 📱 Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone, iPad & Desktop 4K https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack · permalink hgarwm · 정가 $2.99 → WALL99 $0.99 ($2 off) · ZIP 16.7MB · Design > Graphics · Payhip에도 라이브(E76AB)
- 🛠️ Used iPhone 30-Second Defect Check: Pocket Checklist + Notion Tracker (IMEI, Activation Lock, Parts History) https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check · permalink iqude · 정가 $3.99 → CHECK99 $0.99 ($3 off) · ZIP 439KB · Payhip에도 라이브(SE69R)
- 🇻🇳 Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition https://gomgomhimusic.gumroad.com/l/cou-panda-hangul-classroom-pack-vietnamese · permalink klpunc · 정가 $14.99 → VNCLASS99 $9.99 ($5 off) · ZIP 2.9MB · Education > Classroom · Payhip에도 라이브(wmyIf)
- 📓 2027 Cou Panda Digital Planner & Poem Diary: 56-Page Hyperlinked PDF for GoodNotes, iPad + 24 Stickers https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner · permalink pjuzqp · 14:29 KST 게시 · 정가 $6.99 → PLAN2027 $2.99 ($4 off) · ZIP 9.1MB · Design > Graphics · Payhip에도 라이브(w6rWK)
- 🪖 Cou Panda Pastel Military & Salute Digital Sticker Pack — 16 Kawaii PNGs https://gomgomhimusic.gumroad.com/l/cou-panda-pastel-military-salute-sticker-pack · permalink bgomwd · 14:40 KST 게시 · 정가 $2.99 → MILITARY99 $0.99 ($2 off) · ZIP 12.0MB · Design > Graphics · Payhip에도 라이브(9JMaV)

**2. 스티커·이모티콘 심사 현황 (2026-12-20 14:55 기준)**

- LINE Creators Market: **50팩 審査待ち** (12-20 35~50호 16팩 추가: 35호 2030 여성 직장인 50371503 · 36호 405060 가족 50371901 · 37호 1020 Z세대 50372563 · 38호 게이머 50372779 · 39호 쇼핑 50373015 · 40호 반려동물 집사 50373434 · 41호 힐링·딥슬립 50373656 · 42호 예스·노 50373871 · 43호 미안해·사과 50374106 · 44호 삐짐·화남 50374383 · 45호 오열·눈물 50374895 · 46호 굿모닝·굿나잇 50375144 · 47호 수줍·고마워 50375363 · 48호 주식·코인 50376824 · 49호 병원·검진 50377253 · 50호 드라이브·주차 50377477 · 오늘 30/30회 한도 소진 · 51호부터 12-21 00:00 리셋 뒤)
- Stipop Studio: **26팩 Reviewing** (30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 Mexico · 31279 Sprout Humor · 31289 203040 Men's Moments · 31301 Office Woman · 31332 405060 Family Love · 31341 1020 Gen Z Moments · 31397 Clinic & Recovery(23차 14:16) · 31408 Drive & Parking(24차 14:25) · 31424 World Food Tour(25차 14:35) · 31433 Dessert & Eats(26차 14:43))
- NAVER OGQ Market: **Vol.1~24 발송 완료 · Vol.25 발송 진행 중** (각 24종 · Vol.25 개발자·IT·AI 직장인 12 + 자취·집안일·분리수거 12 = 24종 · 승인된 팩 0)

**3. 반영 페이지**

- cou-stickers.html(29팩 표 군대·충성 Gumroad 링크 · 탭 2027 플래너·배경화면 Gumroad 버튼 · 디지털 팩 표 3종 Gumroad 링크 · #cou-review-status Stipop 26 · OGQ Vol.25) · index.html#cou(플래너·배경화면 Gumroad 버튼 · 밴드 2개 갱신) · books.html#cou-digital-packs-1219 · books.html#fixu-checklists-1219 · books.html#cou-vn-classroom-1220 · en-books.html · channels.html#sab-1220-morning(Gumroad 5행 추가) · channels.html#cou-sticker-reviews-1219 · ko-field-kit.html · en-iphone-repair.html · book-cou-vietnamese.html · en-cou-vietnamese.html · llms.txt · llms-full.txt · sitemap.xml
"""
s = read("llms-full.txt")
if "### 2026-12-20 (5) · Gumroad 신규 라이브 5종" not in s:
    if not s.endswith("\n"):
        s += "\n"
    s += FULL5
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1

# ================================================================ field kit / vietnamese pages
s = read("ko-field-kit.html")
orig = s
s = sub(s, [
    ('<a href="https://payhip.com/b/SE69R" target="_blank" rel="noopener"><b>중고 아이폰 30초 불량 감별 체크리스트</b></a>(노션 템플릿·CSV 트래커 동봉)로 먼저 봅니다. Payhip US$3.99 · 코드 <b>CHECK99</b> → US$0.99(선착순 100명)',
     '<a href="https://payhip.com/b/SE69R" target="_blank" rel="noopener"><b>중고 아이폰 30초 불량 감별 체크리스트</b></a>(노션 템플릿·CSV 트래커 동봉)로 먼저 봅니다. Payhip · <a href="' + CHECK + '" target="_blank" rel="noopener">Gumroad</a> US$3.99 · 코드 <b>CHECK99</b> → US$0.99(선착순 100명)'),
], "ko-field-kit")
if s != orig:
    write("ko-field-kit.html", s)
    changed["ko-field-kit.html"] = 1

s = read("en-iphone-repair.html")
orig = s
s = sub(s, [
    ('<a href="https://payhip.com/b/SE69R" target="_blank" rel="noopener">Used iPhone 30-Second Defect Check</a> pocket checklist (12-page English and Korean PDF · Notion tracker · CSV) is US$3.99, or <b>US$0.99</b> with code <b>CHECK99</b>.',
     '<a href="https://payhip.com/b/SE69R" target="_blank" rel="noopener">Used iPhone 30-Second Defect Check</a> pocket checklist (12-page English and Korean PDF · Notion tracker · CSV) is US$3.99, or <b>US$0.99</b> with code <b>CHECK99</b> (also on <a href="' + CHECK + '" target="_blank" rel="noopener">Gumroad</a>).'),
], "en-iphone-repair")
if s != orig:
    write("en-iphone-repair.html", s)
    changed["en-iphone-repair.html"] = 1

s = read("book-cou-vietnamese.html")
orig = s
s = sub(s, [
    ('<a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">『Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition』</a>(42쪽 · 학생용 32쪽 + 교사용 10쪽 + 정답 · A4 인쇄용)이 Payhip에 올라왔습니다. 정가 US$14.99 · 런칭 코드 <b>VNCLASS99</b> → <b>US$9.99</b>(선착순 100명)',
     '<a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">『Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition』</a>(42쪽 · 학생용 32쪽 + 교사용 10쪽 + 정답 · A4 인쇄용)이 Payhip과 <a href="' + VN + '" target="_blank" rel="noopener">Gumroad</a>에 올라왔습니다. 정가 US$14.99 · 런칭 코드 <b>VNCLASS99</b> → <b>US$9.99</b>(선착순 100명)'),
], "book-cou-vietnamese")
if s != orig:
    write("book-cou-vietnamese.html", s)
    changed["book-cou-vietnamese.html"] = 1

s = read("en-cou-vietnamese.html")
orig = s
s = sub(s, [
    ('the <a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition</a> (42 pages · 32 student worksheet pages + 10-page teacher guide and answer key · printable A4) is now on Payhip. List US$14.99 · launch code <b>VNCLASS99</b> → <b>US$9.99</b> (first 100 buyers)',
     'the <a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Cou Panda Hangul Classroom Pack | 42p Student Worksheets + Teacher Guide | Vietnamese Edition</a> (42 pages · 32 student worksheet pages + 10-page teacher guide and answer key · printable A4) is now on Payhip and <a href="' + VN + '" target="_blank" rel="noopener">Gumroad</a>. List US$14.99 · launch code <b>VNCLASS99</b> → <b>US$9.99</b> (first 100 buyers)'),
], "en-cou-vietnamese")
if s != orig:
    write("en-cou-vietnamese.html", s)
    changed["en-cou-vietnamese.html"] = 1

# ================================================================ sitemap.xml
s = read("sitemap.xml")
s2 = s
# en-field-kit.html · en-iphone-repair.html · ko-field-kit.html lastmod → 2026-12-20 (already 12-20 for ko-field-kit)
for page in ("en-iphone-repair.html", "en-field-kit.html"):
    pat = re.compile(r'(<loc>https://newlife0214509-ome\.github\.io/' + re.escape(page) + r'</loc><lastmod>)([^<]+)(</lastmod>)')
    s2 = pat.sub(lambda m: m.group(1) + "2026-12-20" + m.group(3), s2, count=1)
if s2 != s:
    write("sitemap.xml", s2)
    changed["sitemap.xml"] = 1

# ================================================================ books/en-books review paragraphs
s = read("books.html")
orig = s
s = sub(s, [
    ("<b>다른 스티커 판매처 — 승인 전에는 판매하지 않습니다(2026-12-20 14:05 기준).</b>",
     "<b>다른 스티커 판매처 — 승인 전에는 판매하지 않습니다(2026-12-20 14:55 기준).</b>"),
    ("<b>Stipop Studio</b>: <b>20팩 Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266(멕시코) · 31279(새싹 유머·텐션) · 31289(203040 남성) · 31301(2030 여성 직장인) · 31332(405060 가족) · 31341(1020 Z세대) · 21~22차(반려동물·힐링) 제출 진행 중.",
     "<b>Stipop Studio</b>: <b>26팩 Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266(멕시코) · 31279(새싹 유머·텐션) · 31289(203040 남성) · 31301(2030 여성 직장인) · 31332(405060 가족) · 31341(1020 Z세대) · 31397(병원·회복) · 31408(드라이브·주차) · 31424(월드푸드) · 31433(카페·디저트)."),
    ("<b>NAVER OGQ Market</b>: <b>Vol.1~24 발송 완료</b>(각 24종 · Vol.23 월드푸드·카페디저트 13:45 KST · Vol.24 생활케어·문화·우주 13:53 KST 발송, fulab@naver.com 수신 확인).",
     "<b>NAVER OGQ Market</b>: <b>Vol.1~24 발송 완료 · Vol.25 발송 진행 중</b>(각 24종 · Vol.23 월드푸드·카페디저트 13:45 KST · Vol.24 생활케어·문화·우주 13:53 KST 발송, fulab@naver.com 수신 확인 · Vol.25 개발자·IT 12 + 자취·집안일·분리수거 12 = 24종)."),
], "books-review-note")
if s != orig:
    write("books.html", s)
    changed["books.html-review"] = 1

s = read("en-books.html")
orig = s
s = sub(s, [
    ("<b>Other sticker stores — not on sale there until approved (status as of 20 December 2026, 14:05 KST).</b>",
     "<b>Other sticker stores — not on sale there until approved (status as of 20 December 2026, 14:55 KST).</b>"),
    ("<b>Stipop Studio</b>: <b>20 packs Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 (Mexico) · 31279 (Sprout Humor) · 31289 (203040 Men) · 31301 (Office Woman) · 31332 (405060 Family) · 31341 (1020 Gen Z) · packs 21 and 22 (Pet Butler · Healing) are being submitted next.",
     "<b>Stipop Studio</b>: <b>26 packs Reviewing</b> · 30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 (Mexico) · 31279 (Sprout Humor) · 31289 (203040 Men) · 31301 (Office Woman) · 31332 (405060 Family) · 31341 (1020 Gen Z) · 31397 (Clinic &amp; Recovery) · 31408 (Drive &amp; Parking) · 31424 (World Food Tour) · 31433 (Dessert &amp; Eats)."),
    ("<b>NAVER OGQ Market</b>: <b>Vol.1 to 24 sent</b> (24 stickers each; Vol.23 World Food &amp; Cafe Dessert sent 20 December 2026 13:45 KST and Vol.24 Lifestyle Care &amp; Culture Space 13:53 KST, received in fulab@naver.com).",
     "<b>NAVER OGQ Market</b>: <b>Vol.1 to 24 sent · Vol.25 being sent</b> (24 stickers each; Vol.23 World Food &amp; Cafe Dessert sent 20 December 2026 13:45 KST and Vol.24 Lifestyle Care &amp; Culture Space 13:53 KST, received in fulab@naver.com; Vol.25 Developer &amp; Home 24 stickers)."),
], "en-books-review-note")
if s != orig:
    write("en-books.html", s)
    changed["en-books.html-review"] = 1

print("changed:", changed)
