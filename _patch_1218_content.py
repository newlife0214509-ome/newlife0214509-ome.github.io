# -*- coding: utf-8 -*-
"""2026-12-18 S·A·B 선택과 집중 — 고순도 도서 DB·판매처 동기화 (멱등).

무엇을 반영하나
 1) 교보eBook 상용화 (2026-12-18 비로그인 HTTP 200 실측)
    - 『아이폰 수리 엔지니어링』(유페이퍼 전자책) E000013978345 · 9,900원(10% 쿠폰 8,910원) · UCI 1112611098002480
    - 『초설 필사 노트』 E000013981956 · 2,900원(10% 쿠폰 2,610원) · UCI 1112602098001722
 2) @ome5 09:30 회차 신규 라이브 2건 (이쪽 비로그인 curl 200 재확인)
    - https://built.indie.pit.world/p/product-ncqp
    - https://kr.pinterest.com/pin/286823070015408782/
 3) 수정한 페이지만 sitemap lastmod 2026-12-18 로 갱신

주의: Amazon ASIN 표기는 손대지 않는다. B0HV891G4Q = iPhone Repair Engineering,
      B0HTKDMSNT = Used iPhone Field Kit (2026-12-18 Amazon 상품 페이지 제목으로 확인).
"""
import io
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
KYOBO_IPHONE = "https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345"
KYOBO_NOTE = "https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013981956"
BUILT_INDIE = "https://built.indie.pit.world/p/product-ncqp"
PIN_UTM = "https://kr.pinterest.com/pin/286823070015408782/"

changed = {}
warn = []


def edit(name, pairs):
    """pairs: [(old, new, expect)] — expect None이면 개수 무관, 0이면 건너뜀."""
    path = os.path.join(ROOT, name)
    if not os.path.exists(path):
        warn.append("%s 없음" % name)
        return
    s = io.open(path, encoding="utf-8").read()
    n_edit = 0
    for old, new, expect in pairs:
        c = s.count(old)
        if c == 0:
            continue
        if expect is not None and c != expect:
            warn.append("%s: '%s…' %d회(예상 %s) — 건너뜀" % (name, old[:36], c, expect))
            continue
        s = s.replace(old, new)
        n_edit += 1
    if n_edit:
        io.open(path, "w", encoding="utf-8").write(s)
        changed[name] = n_edit


# ---------- 1) books.html ----------
edit("books.html", [
    ('<td>전자책 9,900원(유페이퍼) · 종이책 27,000원(부크크)</td>',
     '<td>전자책 9,900원(유페이퍼) · <b>교보eBook 9,900원(10% 쿠폰 8,910원 · 2026-12-18 상용화)</b> · 종이책 27,000원(부크크)</td>',
     1),
    ('<a href="https://loveinus.upaper.kr/content/1233489" target="_blank" rel="noopener">유페이퍼</a> · <a href="https://bookk.co.kr/bookStore/6b16740d4d859fcafaa265a8"',
     '<a href="https://loveinus.upaper.kr/content/1233489" target="_blank" rel="noopener">유페이퍼</a> · <a href="%s" target="_blank" rel="noopener">교보eBook</a> · <a href="https://bookk.co.kr/bookStore/6b16740d4d859fcafaa265a8"' % KYOBO_IPHONE,
     1),
    ('국문 PDF 2,900원(유페이퍼, 2026-12-13 판매 중) · 영문 US$2.99(Gumroad)',
     '국문 PDF 2,900원(유페이퍼, 2026-12-13 판매 중) · <b>교보eBook 2,900원(10% 쿠폰 2,610원 · 2026-12-18 상용화)</b> · 영문 US$2.99(Gumroad)',
     1),
    ('<a href="https://loveinus.upaper.kr/content/1233889" target="_blank" rel="noopener">유페이퍼</a> · <a href="https://gomgomhimusic.gumroad.com/l/choseol-transcription-notebook',
     '<a href="https://loveinus.upaper.kr/content/1233889" target="_blank" rel="noopener">유페이퍼</a> · <a href="%s" target="_blank" rel="noopener">교보eBook</a> · <a href="https://gomgomhimusic.gumroad.com/l/choseol-transcription-notebook' % KYOBO_NOTE,
     1),
    ('표시된 가격은 확인일(2026-12-15)의 판매처 표시입니다.',
     '표시된 가격은 확인일(2026-12-18)의 판매처 표시입니다.',
     1),
])

# ---------- 2) book-iphone-repair.html ----------
edit("book-iphone-repair.html", [
    ('아이폰 수리 엔지니어링 전자책 9,900원</a> · 공식 출간일 2026-12-21',
     '아이폰 수리 엔지니어링 전자책 9,900원</a> · <a href="%s" target="_blank" rel="noopener">교보eBook에서 보기(10%% 쿠폰 8,910원)</a> · 공식 출간일 2026-12-21' % KYOBO_IPHONE,
     1),
    ('교보문고·예스24·알라딘·영풍문고 등 오프라인 서점 유통은 확인 중이며 최장 4주가 걸립니다.',
     '교보eBook에는 유페이퍼가 보낸 전자책이 상용화되어 9,900원(10% 쿠폰가 8,910원)에 판매 중입니다(상품 E000013978345, 2026-12-18 확인). 예스24·알라딘·영풍문고 오프라인 서점 유통은 확인 중이며 최장 4주가 걸립니다.',
     None),
    ('교보·예스24·알라딘·영풍문고 유통은 확인 중 최장 4주',
     '교보eBook 상용화 2026-12-18: 9,900원, 10% 쿠폰 8,910원, https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000013978345 · 예스24·알라딘·영풍문고 유통은 확인 중 최장 4주',
     1),
])

# ---------- 3) book-choseol.html ----------
_cs = os.path.join(ROOT, "book-choseol.html")
if os.path.exists(_cs):
    _s = io.open(_cs, encoding="utf-8").read()
    if "필사 노트 · 교보eBook에서 보기" not in _s:
        _n = 0
        _old1 = '<a class="btn primary" href="https://loveinus.upaper.kr/content/1233889" target="_blank" rel="noopener">필사 노트 · 2,900원 (유페이퍼)</a>'
        if _s.count(_old1) == 1:
            _s = _s.replace(_old1, _old1 + '\n      <a class="btn ghost" href="%s" target="_blank" rel="noopener">필사 노트 · 교보eBook에서 보기</a>' % KYOBO_NOTE)
            _n += 1
        _old2 = '결제 즉시 PDF 내려받기), 영문판 <em>CHOSEOL Transcription Notebook</em>'
        if _s.count(_old2) == 1:
            _s = _s.replace(_old2, '결제 즉시 PDF 내려받기), 교보eBook에도 2,900원(10% 쿠폰 2,610원)으로 올라 있습니다(2026-12-18 확인). 영문판 <em>CHOSEOL Transcription Notebook</em>')
            _n += 1
        if _n:
            io.open(_cs, "w", encoding="utf-8").write(_s)
            changed["book-choseol.html"] = _n

# ---------- 4) en-iphone-repair.html ----------
edit("en-iphone-repair.html", [
    ('On sale · key 356487 · <a href="https://loveinus.upaper.kr/content/1233489" target="_blank" rel="noopener">Buy at Upaper</a> · official release 2026-12-21',
     'On sale · key 356487 · <a href="https://loveinus.upaper.kr/content/1233489" target="_blank" rel="noopener">Buy at Upaper</a> · also live on <a href="%s" target="_blank" rel="noopener">Kyobo eBook</a> (₩9,900, 10%% coupon ₩8,910, verified 18 Dec 2026) · official release 2026-12-21' % KYOBO_IPHONE,
     1),
])

# ---------- 5) llms.txt ----------
_lm = os.path.join(ROOT, "llms.txt")
if os.path.exists(_lm):
    _s = io.open(_lm, encoding="utf-8").read()
    _n = 0
    if "교보eBook 상용화(2026-12-18 확인)" not in _s:
        _o = '(책키 356487, 결제 즉시 내려받기, DRM 미적용)'
        if _s.count(_o) == 1:
            _s = _s.replace(_o, _o + ' · **교보eBook 상용화(2026-12-18 확인): %s** (9,900원, 10%% 쿠폰 8,910원, UCI 1112611098002480, 2026-12-21 출간 표기)' % KYOBO_IPHONE)
            _n += 1
    if "교보eBook 2,900원(10% 쿠폰 2,610원, 2026-12-18 상용화 확인)" not in _s:
        _o = '**국문 PDF 2,900원(2026-12-13 인하 승인·판매 중)**: https://loveinus.upaper.kr/content/1233889 (결제 즉시 PDF 내려받기)'
        if _s.count(_o) == 1:
            _s = _s.replace(_o, _o + ' · **교보eBook 2,900원(10%% 쿠폰 2,610원, 2026-12-18 상용화 확인)**: %s (UCI 1112602098001722, 81쪽)' % KYOBO_NOTE)
            _n += 1
    if "product-ncqp" not in _s:
        _o = '2026-12-18 09:xx — **오늘 아침 새로 라이브된 외부 채널 6건 동기화**'
        if _s.count(_o) == 1:
            _s = _s.replace(_o, ('2026-12-18 10:xx — **@ome5 09:30 회차 신규 라이브 2건**(이쪽 비로그인 curl 실측 200 재확인): ① built.indie 『Used iPhone Field Kit — Ten Checks in Three Minutes』 %s ② Pinterest 첫 UTM 적용 핀(pinterest_free_sample → CHOSEOL 무료 3편 샘플) %s\n- ' % (BUILT_INDIE, PIN_UTM)) + _o)
            _n += 1
    if _n:
        io.open(_lm, "w", encoding="utf-8").write(_s)
        changed["llms.txt"] = _n

# ---------- 6) llms-full.txt (끝에 날짜 문단 추가) ----------
path = os.path.join(ROOT, "llms-full.txt")
if os.path.exists(path):
    s = io.open(path, encoding="utf-8").read()
    if "2026-12-18 10:xx — 교보eBook 상용화" not in s:
        para = ("\n2026-12-18 10:xx — 교보eBook 상용화와 @ome5 09:30 회차 신규 라이브 2건을 이쪽에서 비로그인 curl로 재확인해 반영했습니다. "
                "① 『아이폰 수리 엔지니어링』 전자책(유페이퍼 1233489)이 교보eBook에 상용화됐습니다 — %s (9,900원, 10%% 쿠폰 8,910원, UCI 1112611098002480, 2026-12-21 출간 표기, HTTP 200 실측). "
                "② 『초설 필사 노트』도 교보eBook에 2,900원(10%% 쿠폰 2,610원, UCI 1112602098001722, 81쪽, 2026-12-22 출간 표기)으로 올라 있습니다 — %s. "
                "③ built.indie 『Used iPhone Field Kit — Ten Checks in Three Minutes』 %s (HTTP 200, 42,401B, 제목 「픽스유 천안 아이폰수리점: Ten Checks in Three Minutes · built.indie」). "
                "④ Pinterest 첫 UTM 적용 핀(pinterest_free_sample → CHOSEOL 무료 3편 샘플) %s (HTTP 200). "
                "아마존 ASIN 표기는 종전대로입니다 — B0HV891G4Q는 iPhone Repair Engineering(Kindle), B0HTKDMSNT는 Used iPhone Field Kit(Kindle)이며, 2026-12-18 두 상품 페이지 제목으로 다시 확인했습니다.\n"
                % (KYOBO_IPHONE, KYOBO_NOTE, BUILT_INDIE, PIN_UTM))
        io.open(path, "w", encoding="utf-8").write(s.rstrip("\n") + "\n" + para)
        changed["llms-full.txt"] = changed.get("llms-full.txt", 0) + 1

# ---------- 7) channels.html — 새 라이브 1행 ----------
path = os.path.join(ROOT, "channels.html")
s = io.open(path, encoding="utf-8").read()
anchor = "listedstartups.com/products/choseol-the-first-snow"
if "built.indie.pit.world/p/product-ncqp" not in s and anchor in s:
    end = s.find("</tr>", s.find(anchor))
    row = ("\n<tr><td><a href=\"%s\" target=\"_blank\" rel=\"noopener\">built.indie — Used iPhone Field Kit: Ten Checks in Three Minutes</a> · "
           "<a href=\"%s\" target=\"_blank\" rel=\"noopener\">Pinterest 핀 286823070015408782</a></td>"
           "<td>2026-12-18 09:30 @ome5 회차 신규 라이브 2건(이쪽 비로그인 curl 실측 200 · built.indie 42,401B · 제목 「픽스유 천안 아이폰수리점: Ten Checks in Three Minutes」). "
           "built.indie는 indie 론칭 디렉터리(pit.world)의 제품 페이지로 『Used iPhone Field Kit』 10점검 요약을 싣고 공식 키트 랜딩으로 연결합니다. "
           "Pinterest 핀은 <b>UTM을 처음 붙인 핀</b>입니다(pinterest_free_sample → CHOSEOL 무료 3편 샘플 PDF, 보드 「Korean Poems in English」).</td></tr>"
           % (BUILT_INDIE, PIN_UTM))
    s = s[:end + 5] + row + s[end + 5:]
    io.open(path, "w", encoding="utf-8").write(s)
    changed["channels.html"] = 1

# ---------- 8) sitemap lastmod ----------
path = os.path.join(ROOT, "sitemap.xml")
s = io.open(path, encoding="utf-8").read()
bumped = 0
for p in ("", "books.html", "book-iphone-repair.html", "book-choseol.html", "en-choseol.html",
          "en-iphone-repair.html", "faq.html", "visit.html", "channels.html", "services.html",
          "baebang-tangjeong.html", "macbook-repair.html", "insurance.html", "ipad.html",
          "water-damage.html", "asan.html", "asan-sinjeong-mojong.html"):
    url = "https://newlife0214509-ome.github.io/" + p
    pat = re.compile(r'(<url><loc>%s</loc><lastmod>)[^<]*(</lastmod>)' % re.escape(url))
    s2, n = pat.subn(lambda m: m.group(1) + "2026-12-18" + m.group(2), s)
    if n:
        s = s2
        bumped += n
io.open(path, "w", encoding="utf-8").write(s)
changed["sitemap.xml"] = bumped

# ---------- 9) urls-longtail.tsv ----------
tsv = os.path.join(ROOT, "..", "kpi", "urls-longtail.tsv")
if os.path.exists(tsv):
    s = io.open(tsv, encoding="utf-8").read()
    add = []
    if BUILT_INDIE not in s:
        add.append("B\tbuiltindie\tproduct\t%s\tFieldKit\t@ome5 12-18 09:30·이쪽 curl 200 · 교보 아님" % BUILT_INDIE)
    if PIN_UTM not in s:
        add.append("B\tpinterest\tpin\t%s\t286823070015408782\t@ome5 12-18 09:30·UTM 첫 적용(pinterest_free_sample)" % PIN_UTM)
    if add:
        io.open(tsv, "w", encoding="utf-8").write(s.rstrip("\n") + "\n" + "\n".join(add) + "\n")
        changed["urls-longtail.tsv"] = len(add)

print("patched:", changed)
if warn:
    print("warn:")
    for w in warn:
        print("  -", w)
