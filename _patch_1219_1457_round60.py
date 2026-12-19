# -*- coding: utf-8 -*-
"""2026-12-19 14:57 @ome5 60회차 보고 — 신규 라이브 7건 반영 (멱등).

1) ShowMyBiz (픽스유 Verified)         https://showmybiz.app/en/directory/fix-u-uxzx
2) localbusiness.global (픽스유 Verified) https://localbusiness.global/en/b/fix-u-asan-si-45842a  (기존 행 보강)
3) The Early Shelf (Used iPhone Field Kit 20부 무료 서평)
4) Pinterest 서평본 핀                 https://www.pinterest.com/pin/286823070015431893/
5) Pinterest 부품·서비스 이력 핀         https://www.pinterest.com/pin/286823070015431880/  (payhip.com/b/8enUt $0.99)
6) Pinterest 교보 『아이폰 수리 엔지니어링』 첫 핀 https://www.pinterest.com/pin/286823070015431897/
7) dev.to 부품·서비스 이력 가이드         https://dev.to/gomgomhi/what-the-parts-and-service-history-screen-tells-you-about-a-used-iphone-55oe

- channels.html: 사업자 디렉터리 표에 ShowMyBiz 행 추가 + localbusiness.global 행 보강 + ShowMyBiz 메모 갱신
                 문서·데이터·가이드 표 끝에 Early Shelf · Pinterest 3핀 · dev.to 3행 추가
- books.html / en-books.html: 책 목록 표 아래 「Used iPhone Field Kit 새 소식 (2026-12-19)」 문단
- en-field-kit.html / ko-field-kit.html: 「More from the same shop / 같은 지식의 다른 쪽」 문단에 새 글·핀·서평본 추가
- llms.txt: - 2026-12-19 (7) 1줄 / llms-full.txt: ### 2026-12-19 (7) 절
- sitemap.xml: en-field-kit.html · ko-field-kit.html lastmod 2026-12-19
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


SHOWMYBIZ = "https://showmybiz.app/en/directory/fix-u-uxzx"
LOCALBIZ = "https://localbusiness.global/en/b/fix-u-asan-si-45842a"
EARLYSHELF = "https://theearlyshelf.com/book/used-iphone-field-kit-1jq1"
PIN_REVIEW = "https://www.pinterest.com/pin/286823070015431893/"
PIN_PARTS = "https://www.pinterest.com/pin/286823070015431880/"
PIN_KYOBO = "https://www.pinterest.com/pin/286823070015431897/"
BOARD_USED = "https://www.pinterest.com/myeongeuno/used-iphone-buying-tips/"
BOARD_KR = "https://www.pinterest.com/myeongeuno/korean-how-to-guides/"
DEVTO = "https://dev.to/gomgomhi/what-the-parts-and-service-history-screen-tells-you-about-a-used-iphone-55oe"

# ---------------- channels.html ----------------
s = read("channels.html")

# (a) localbusiness.global 기존 행 보강 + ShowMyBiz 행을 그 바로 뒤에 추가
old_localbiz_tail = "사진 0/3장, 손님 후기 0건이 남아 있습니다</td></tr>\n<tr><td>2026-12-16 오후 신규 SEO·GEO 디렉터리"
LOCALBIZ_ADD = (
    " · 2026-12-19 14:57 @ome5 60회차 보고: <b>✓ Verified</b> 표시·표준 NAP"
    "(2F 202, Pentapolis, 177-10 Gwangjang-ro · +82-10-8222-8289 · 평일 10:30~20:00 / 주말·공휴일 13:00~18:00) "
    "일치를 이쪽 비로그인 curl <b>200 · 49,843B</b>로 재확인(페이지 문구 「✓ Verified」 · 「Open 365 days」 · "
    "「These details were added by the business itself.」)"
)
SHOWMYBIZ_ROW = (
    '<tr><td><a href="%s" target="_blank" rel="noopener">ShowMyBiz — FIX U — 픽스유 천안 아이폰수리점 (Verified)</a></td>'
    "<td>2026-12-19 14:57 @ome5 60회차 보고 · 이쪽 비로그인 curl <b>200 · 83,939B</b> — Nordible Technologies의 영문 글로벌 디렉터리 · 목록 <b>Verified</b> 배지 · "
    "제목 「FIX U — 픽스유 천안 아이폰수리점 – Asan-si | ShowMyBiz」 · 주소 2F 202, Pentapolis, 177-10 Gwangjang-ro, Baebang-eup, Asan-si, Chungcheongnam-do 31470 · "
    "전화 +82-10-8222-8289 · 평일 10:30~20:00 / 주말·공휴일 13:00~18:00 · 웹사이트 newlife0214509-ome.github.io — 표준 NAP과 일치 · "
    "Added to directory Dec 16, 2026 · Approved on Dec 16, 2026</td></tr>\n"
) % SHOWMYBIZ

if "286823070015431893" not in s:
    assert s.count(old_localbiz_tail) == 1, s.count(old_localbiz_tail)
    s = s.replace(
        old_localbiz_tail,
        "사진 0/3장, 손님 후기 0건이 남아 있습니다" + LOCALBIZ_ADD + "</td></tr>\n" + SHOWMYBIZ_ROW
        + "<tr><td>2026-12-16 오후 신규 SEO·GEO 디렉터리",
        1,
    )
    # (b) 12-16 메모의 ShowMyBiz 문구에 공개 URL 확인을 덧붙임
    old_smb_note = "이쪽에서 공개 페이지 URL은 아직 확인 못 함(showmybiz.com 접속 불가)."
    if old_smb_note in s:
        s = s.replace(
            old_smb_note,
            old_smb_note + " → 2026-12-19 14:57 60회차에서 공개 URL 확인: " + SHOWMYBIZ + " (Verified · 위 ShowMyBiz 행).",
            1,
        )

    # (c) 문서·데이터·가이드 표 끝에 Early Shelf · Pinterest 3핀 · dev.to 행 추가
    EARLYSHELF_ROW = (
        '<tr><td><a href="%s" target="_blank" rel="noopener">The Early Shelf — Used iPhone Field Kit by Myeongeun Oh (20부 무료 서평 캠페인)</a></td>'
        "<td>2026-12-19 14:57 @ome5 60회차 보고 · 이쪽 비로그인 curl <b>200 · 22,247B</b>(SPA 셸) → 브라우저 렌더로 확인 — "
        "제목 「Used iPhone Field Kit by Myeongeun Oh | The Early Shelf」 · Non-Fiction / Technology · "
        "<b>0 of 20 spots claimed · 20 left</b>(「Request early copy」 버튼) · 「Review by 19 Mar 2027」 · Author approval needed · "
        "현재 Readers 0 · Reviews 0 · 표지 라벨 「AI cover」 · "
        'Amazon <a href="https://www.amazon.com/dp/B0HTKDMSNT" target="_blank" rel="noopener">B0HTKDMSNT</a> · '
        'Shop site <a href="https://newlife0214509-ome.github.io/en-field-kit.html" target="_blank" rel="noopener">en-field-kit.html</a> 링크</td></tr>\n'
    ) % EARLYSHELF

    PINS_ROW = (
        '<tr><td>Pinterest <span class="mono">@myeongeuno</span> 3핀 (2026-12-19 14:57 @ome5 60회차 보고 · 이쪽 비로그인 curl <b>200</b>) — '
        '<a href="%s" target="_blank" rel="noopener">서평본 핀 286823070015431893</a> · '
        '<a href="%s" target="_blank" rel="noopener">부품·서비스 이력 핀 286823070015431880</a> · '
        '<a href="%s" target="_blank" rel="noopener">교보 『아이폰 수리 엔지니어링』 첫 핀 286823070015431897</a></td>'
        "<td>① <b>서평본 핀</b> 286823070015431893 (200 · 1,386,928B) — 보드 "
        '<a href="%s" target="_blank" rel="noopener">「Used iPhone buying tips」</a>(29핀) · 제목 「Free review copy: Used iPhone Field Kit · 20 copies on The Early Shelf」 · '
        '링크 → <span class="mono">theearlyshelf.com/book/used-iphone-field-kit-1jq1</span> (10 checks · 62 pages · 20 free review copies) '
        "② <b>부품·서비스 이력 핀</b> 286823070015431880 (200 · 1,387,431B) — 같은 보드 · 제목 「The Parts and Service History screen: what a used iPhone hides」 · "
        '링크 → <span class="mono">payhip.com/b/8enUt</span> (「Used iPhone Field Kit. 0.99 dollars. Instant PDF」) '
        "③ <b>교보 첫 핀</b> 286823070015431897 (200 · 1,398,541B) — 보드 "
        '<a href="%s" target="_blank" rel="noopener">「Korean how-to guides」</a>(3핀) · 제목 「견적서를 받기 전에 펼치는 책 아이폰 수리 엔지니어링 (교보eBook 9900&#50896;)」 · '
        '링크 → <span class="mono">ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345</span> '
        "(설명 「교보eBook 9900&#50896;. 10%% 쿠폰 적용 8910&#50896;. 2026년 12월 21일 출간」 — 아래 교보eBook 행의 「₩9,900(10%% 쿠폰 ₩8,910) · 2026-12-21 출간 표기」와 일치)</td></tr>\n"
    ) % (PIN_REVIEW, PIN_PARTS, PIN_KYOBO, BOARD_USED, BOARD_KR)

    DEVTO_ROW = (
        '<tr><td><a href="%s" target="_blank" rel="noopener">DEV Community (gomgomhi) — 「What the Parts and Service History screen tells you about a used iPhone」</a></td>'
        "<td>2026-12-19 14:48 발행(05:48:26Z) · 14:57 @ome5 60회차 보고 · 이쪽 비로그인 curl <b>200 · 82,264B</b> — article id 5309384 · "
        "태그 iphone · ios · mobile · hardware — 「설정 &gt; 일반 &gt; 정보 &gt; 부품 및 서비스 이력」(Genuine Apple Part / Unknown Part)에 "
        "트루톤·배터리 성능·사이클 수·IMEI·활성화 잠금을 교차 확인하는 영문 가이드. 본문 링크: Field Kit "
        '<span class="mono">payhip.com/b/8enUt</span>(US$0.99 · 즉시 PDF · 코드 불필요) · 무료 체크리스트 '
        '<span class="mono">used-iphone-check.html</span> · iPhone Repair Engineering Kindle B0HV891G4Q · 교보eBook E000013978345</td></tr>\n'
    ) % DEVTO

    anchor = "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, EARLYSHELF_ROW + PINS_ROW + DEVTO_ROW + anchor, 1)
    write("channels.html", s)
    changed["channels.html"] = 1
else:
    warn.append("channels already has 60th round")

# ---------------- books.html ----------------
s = read("books.html")
KO_NEWS = (
    '  <p id="fieldkit-links-1219" style="margin:10px 0 0;font-size:14.5px;line-height:1.7;color:#374151">'
    "<b>Used iPhone Field Kit 새 소식 (2026-12-19)</b> — 영문판 키트의 <b>무료 서평본 20부</b>가 "
    '<a href="%s" target="_blank" rel="noopener">The Early Shelf</a>에서 열렸습니다(0 of 20 spots claimed · 20 left · Review by 19 Mar 2027 표기). '
    '부품·서비스 이력 화면을 읽는 법은 <a href="%s" target="_blank" rel="noopener">dev.to (gomgomhi) 새 글</a>(2026-12-19 14:48)과 '
    '<a href="%s" target="_blank" rel="noopener">Pinterest 핀</a>(payhip.com/b/8enUt US$0.99)에 정리했습니다. '
    '서평본 핀은 <a href="%s" target="_blank" rel="noopener">여기</a>, 교보eBook 『아이폰 수리 엔지니어링』 첫 핀은 '
    '<a href="%s" target="_blank" rel="noopener">여기</a>.</p>\n'
) % (EARLYSHELF, DEVTO, PIN_PARTS, PIN_REVIEW, PIN_KYOBO)

if "fieldkit-links-1219" not in s:
    anchor = "수리비는 이 사이트 어디에도 적지 않습니다 — 수리 비용은 기종·증상 확인 뒤 매장에서 안내합니다.</p>\n"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, anchor + KO_NEWS, 1)
    write("books.html", s)
    changed["books.html"] = 1
else:
    warn.append("books already has fieldkit-links-1219")

# ---------------- en-books.html ----------------
e = read("en-books.html")
EN_NEWS = (
    '  <p id="fieldkit-links-1219" style="margin:10px 0 0;font-size:14.5px;line-height:1.7;color:#374151">'
    "<b>Used iPhone Field Kit — new on 19 December 2026</b> — twenty free review copies of the English edition are open on "
    '<a href="%s" target="_blank" rel="noopener">The Early Shelf</a> (0 of 20 spots claimed · 20 left · “Review by 19 Mar 2027”). '
    'The Parts and Service History check is written up on <a href="%s" target="_blank" rel="noopener">DEV Community (gomgomhi)</a> (published 14:48 KST, 19 December 2026) '
    'and pinned on <a href="%s" target="_blank" rel="noopener">Pinterest</a> (payhip.com/b/8enUt, US$0.99). '
    'The review-copy pin is <a href="%s" target="_blank" rel="noopener">here</a>, and the first pin for the Korean edition of iPhone Repair Engineering on Kyobo eBook is '
    '<a href="%s" target="_blank" rel="noopener">here</a>.</p>\n'
) % (EARLYSHELF, DEVTO, PIN_PARTS, PIN_REVIEW, PIN_KYOBO)

if "fieldkit-links-1219" not in e:
    anchor = 'The Korean edition of every title is listed on the <a href="/books.html">Korean book list</a>.</p>\n'
    assert e.count(anchor) == 1, e.count(anchor)
    e = e.replace(anchor, anchor + EN_NEWS, 1)
    write("en-books.html", e)
    changed["en-books.html"] = 1
else:
    warn.append("en-books already has fieldkit-links-1219")

# ---------------- en-field-kit.html ----------------
k = read("en-field-kit.html")
if "what-the-parts-and-service-history-screen-tells-you-about-a-used-iphone-55oe" not in k:
    anchor = "<a href=\"https://dev.to/gomgomhi/the-10-checks-i-run-before-anyone-pays-for-a-used-iphone-4lf4\" target=\"_blank\" rel=\"noopener\">The 10 checks I run before anyone pays for a used iPhone</a> (15 December 2026).\n"
    assert k.count(anchor) == 1, k.count(anchor)
    EN_ADD = (
        '  Another write-up from the same counter went up on DEV Community on 19 December 2026 — '
        '<a href="%s" target="_blank" rel="noopener">What the Parts and Service History screen tells you about a used iPhone</a> — '
        'and the history-screen check has its own <a href="%s" target="_blank" rel="noopener">Pinterest pin</a> '
        "(US$0.99 instant PDF on Payhip). Twenty free review copies of the Field Kit are open to readers on "
        '<a href="%s" target="_blank" rel="noopener">The Early Shelf</a> (0 of 20 claimed as of 19 December 2026; request an early copy and leave an honest review) — '
        'pinned as <a href="%s" target="_blank" rel="noopener">“Free review copy: Used iPhone Field Kit · 20 copies on The Early Shelf”</a>.\n'
    ) % (DEVTO, PIN_PARTS, EARLYSHELF, PIN_REVIEW)
    k = k.replace(anchor, anchor + EN_ADD, 1)
    write("en-field-kit.html", k)
    changed["en-field-kit.html"] = 1
else:
    warn.append("en-field-kit already has devto 55oe")

# ---------------- ko-field-kit.html ----------------
k = read("ko-field-kit.html")
if "what-the-parts-and-service-history-screen-tells-you-about-a-used-iphone-55oe" not in k:
    anchor = "핀에는 결제창 코드 <b>KIT99KR</b>(US$0.99) 안내가 함께 들어 있습니다.\n"
    assert k.count(anchor) == 1, k.count(anchor)
    KO_ADD = (
        '  영어권 독자를 위한 새 글도 2026-12-19에 올라왔습니다 — dev.to '
        '<a href="%s" target="_blank" rel="noopener">「What the Parts and Service History screen tells you about a used iPhone」</a>와 '
        'Pinterest 핀 <a href="%s" target="_blank" rel="noopener">「The Parts and Service History screen: what a used iPhone hides」</a>(US$0.99 영문판 PDF). '
        '영문판 Field Kit의 무료 서평본 20부는 <a href="%s" target="_blank" rel="noopener">The Early Shelf</a>에서 모집 중이고(2026-12-19 0/20 신청), '
        '서평본 핀은 <a href="%s" target="_blank" rel="noopener">여기</a>, 교보eBook 『아이폰 수리 엔지니어링』 첫 핀은 '
        '<a href="%s" target="_blank" rel="noopener">여기</a>입니다.\n'
    ) % (DEVTO, PIN_PARTS, EARLYSHELF, PIN_REVIEW, PIN_KYOBO)
    k = k.replace(anchor, anchor + KO_ADD, 1)
    write("ko-field-kit.html", k)
    changed["ko-field-kit.html"] = 1
else:
    warn.append("ko-field-kit already has devto 55oe")

# ---------------- llms.txt ----------------
LLMS_LINE = (
    "- 2026-12-19 (7) — **@ome5 60회차(14:57) 신규 라이브 7건(이쪽 비로그인 curl 200 재확인)**: "
    "① ShowMyBiz(픽스유 Verified) https://showmybiz.app/en/directory/fix-u-uxzx (83,939B · Verified 배지 · 표준 NAP 일치 · Nordible Technologies · Added/Approved Dec 16, 2026) "
    "② localbusiness.global(픽스유 ✓ Verified · 표준 NAP 일치) https://localbusiness.global/en/b/fix-u-asan-si-45842a (49,843B) "
    "③ The Early Shelf — Used iPhone Field Kit by Myeongeun Oh (20부 무료 서평 캠페인 · 0 of 20 spots claimed · 20 left · Review by 19 Mar 2027) https://theearlyshelf.com/book/used-iphone-field-kit-1jq1 (curl 200 · 22,247B SPA 셸 → 브라우저 렌더 확인 · Amazon B0HTKDMSNT · en-field-kit.html 링크) "
    "④ Pinterest 3핀(@myeongeuno): 서평본 「Free review copy: Used iPhone Field Kit · 20 copies on The Early Shelf」 https://www.pinterest.com/pin/286823070015431893/ (1,386,928B · 보드 「Used iPhone buying tips」 → theearlyshelf) · "
    "부품·서비스 이력 「The Parts and Service History screen: what a used iPhone hides」 https://www.pinterest.com/pin/286823070015431880/ (1,387,431B · 보드 「Used iPhone buying tips」 → payhip.com/b/8enUt US$0.99) · "
    "교보 첫 핀 「견적서를 받기 전에 펼치는 책 아이폰 수리 엔지니어링 (교보eBook 9900원)」 https://www.pinterest.com/pin/286823070015431897/ (1,398,541B · 보드 「Korean how-to guides」 → ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345) "
    "⑤ dev.to (gomgomhi) 「What the Parts and Service History screen tells you about a used iPhone」 https://dev.to/gomgomhi/what-the-parts-and-service-history-screen-tells-you-about-a-used-iphone-55oe (82,264B · 14:48 KST 발행(05:48:26Z) · article id 5309384 · 태그 iphone·ios·mobile·hardware)"
)

LT = read("llms.txt")
if "2026-12-19 (7)" not in LT:
    anchor = "\nAgentWebMap verification:"
    assert LT.count(anchor) == 1, LT.count(anchor)
    LT = LT.replace(anchor, "\n" + LLMS_LINE + "\n" + anchor, 1)
    write("llms.txt", LT)
    changed["llms.txt"] = 1
else:
    warn.append("llms already has 7")

# ---------------- llms-full.txt ----------------
LLMSFULL = (
    "\n\n### 2026-12-19 (7) — @ome5 60회차 7건: 픽스유 디렉터리 2곳 Verified(ShowMyBiz·localbusiness.global) · The Early Shelf 서평 캠페인 · Pinterest 3핀 · dev.to 부품·서비스 이력 글\n\n"
    "@ome5가 2026-12-19 14:57에 보고한 60회차 신규 라이브 7건을 이쪽 비로그인 curl과 브라우저로 재확인해 channels.html·books.html·en-books.html·en-field-kit.html·ko-field-kit.html·llms.txt에 반영했습니다. "
    "① **ShowMyBiz — FIX U (Verified)** https://showmybiz.app/en/directory/fix-u-uxzx (200 · 83,939B) — Nordible Technologies의 영문 디렉터리. 목록 Verified 배지, 제목 「FIX U — 픽스유 천안 아이폰수리점 – Asan-si | ShowMyBiz」, 주소 2F 202, Pentapolis, 177-10 Gwangjang-ro, Baebang-eup, Asan-si, Chungcheongnam-do 31470, 전화 +82-10-8222-8289, 평일 10:30~20:00 / 주말·공휴일 13:00~18:00, 웹사이트 newlife0214509-ome.github.io — 표준 NAP과 일치. Added to directory Dec 16, 2026 · Approved on Dec 16, 2026. "
    "② **localbusiness.global — FIX U (✓ Verified)** https://localbusiness.global/en/b/fix-u-asan-si-45842a (200 · 49,843B) — Local services · Asan-si, 표준 NAP 일치, Open 365 days 재확인. "
    "③ **The Early Shelf — Used iPhone Field Kit by Myeongeun Oh** https://theearlyshelf.com/book/used-iphone-field-kit-1jq1 (curl 200 · 22,247B SPA 셸 → 브라우저 렌더 확인) — Non-Fiction / Technology, 20부 무료 서평 캠페인(0 of 20 spots claimed · 20 left · Request early copy), 「Review by 19 Mar 2027」, Author approval needed, Readers 0 · Reviews 0, Amazon B0HTKDMSNT와 공식 사이트 en-field-kit.html 링크. "
    "④ **Pinterest @myeongeuno 3핀** — ㉠ 서평본 핀 「Free review copy: Used iPhone Field Kit · 20 copies on The Early Shelf」 https://www.pinterest.com/pin/286823070015431893/ (200 · 1,386,928B · 보드 「Used iPhone buying tips」 → theearlyshelf.com/book/used-iphone-field-kit-1jq1) · "
    "㉡ 부품·서비스 이력 핀 「The Parts and Service History screen: what a used iPhone hides」 https://www.pinterest.com/pin/286823070015431880/ (200 · 1,387,431B · 같은 보드 → payhip.com/b/8enUt, US$0.99 instant PDF) · "
    "㉢ 교보 첫 핀 「견적서를 받기 전에 펼치는 책 아이폰 수리 엔지니어링 (교보eBook 9900원)」 https://www.pinterest.com/pin/286823070015431897/ (200 · 1,398,541B · 보드 「Korean how-to guides」(3핀) → ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345 · 설명 「교보eBook 9900원. 10% 쿠폰 적용 8910원. 2026년 12월 21일 출간」). "
    "⑤ **dev.to (gomgomhi)** 「What the Parts and Service History screen tells you about a used iPhone」 https://dev.to/gomgomhi/what-the-parts-and-service-history-screen-tells-you-about-a-used-iphone-55oe (200 · 82,264B · 2026-12-19 14:48 KST 발행(05:48:26Z) · article id 5309384 · 태그 iphone·ios·mobile·hardware) — 설정 > 일반 > 정보 > 부품 및 서비스 이력(Genuine Apple Part / Unknown Part)에 트루톤·배터리 성능·사이클 수·IMEI·활성화 잠금을 교차 확인하는 영문 가이드. 본문 링크: payhip.com/b/8enUt (US$0.99 · 즉시 PDF · 코드 불필요) · used-iphone-check.html 무료 체크리스트 · Amazon B0HV891G4Q · 교보eBook E000013978345."
)

LF = read("llms-full.txt")
if "2026-12-19 (7)" not in LF:
    LF = LF.rstrip("\n") + LLMSFULL + "\n"
    write("llms-full.txt", LF)
    changed["llms-full.txt"] = 1
else:
    warn.append("llms-full already has 7")

# ---------------- sitemap.xml (lastmod for edited kit pages) ----------------
sm = read("sitemap.xml")
for page in ("en-field-kit.html", "ko-field-kit.html"):
    old = "<loc>https://newlife0214509-ome.github.io/%s</loc><lastmod>2026-12-15</lastmod>" % page
    new = "<loc>https://newlife0214509-ome.github.io/%s</loc><lastmod>2026-12-19</lastmod>" % page
    if old in sm:
        sm = sm.replace(old, new, 1)
        changed["sitemap.xml:" + page] = 1
if any(k.startswith("sitemap.xml:") for k in changed):
    write("sitemap.xml", sm)

print("changed:", changed)
print("warn:", warn)
