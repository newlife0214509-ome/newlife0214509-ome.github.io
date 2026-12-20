# -*- coding: utf-8 -*-
"""2026-12-20 21:30 회차 — 판매·유입 전환 보강(멱등 패치).

1) 전국 택배수리 페이지(mail-in-repair.html · 12-20 오전 신설) 내부 링크 보강
   - 사이트 공통 푸터 「바로가기」에 「전국 택배수리」 링크 추가(108개 중 자기 자신 1개 제외 107개 페이지 · _build.py 템플릿에도 반영)
   - 고관련 페이지 4개(iphone-repair-cost · iphone-repair-time · iphone-backup-before-repair ·
     repair-warranty-as)의 FAQ 앞에 문맥 링크 문단 추가
2) mail-in-repair.html 본문에 작가 책 교차 판매 블록(book-iphone-repair · en-iphone-repair ·
   ko-field-kit · books) 추가 — 금액·새 정책 없이 기존 페이지로만 연결
3) feed.xml에 mail-in-repair.html RSS item 1건 추가 + lastBuildDate 갱신
"""
import glob
import io
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
changed = {}


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


FOOT_ANCHOR = '        <li><a href="/visit.html">오시는 길·주차</a></li>\n'
FOOT_NEW = FOOT_ANCHOR + '        <li><a href="/mail-in-repair.html">전국 택배수리</a></li>\n'

# ---------------------------------------------------------------- _build.py 템플릿
s = read("_build.py")
orig = s
if '        <li><a href="/mail-in-repair.html">전국 택배수리</a></li>\n' not in s:
    assert s.count(FOOT_ANCHOR) == 1, s.count(FOOT_ANCHOR)
    s = s.replace(FOOT_ANCHOR, FOOT_NEW, 1)
if s != orig:
    write("_build.py", s)
    changed["_build.py"] = 1

# ---------------------------------------------------------------- 전 HTML 푸터
n_foot = 0
for path in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
    name = os.path.basename(path)
    if name == "mail-in-repair.html":
        continue
    s = read(name)
    if 'href="/mail-in-repair.html">전국 택배수리</a></li>' in s and FOOT_NEW in s:
        continue
    c = s.count(FOOT_ANCHOR)
    if c != 1:
        print("skip (anchor %d):" % c, name)
        continue
    s = s.replace(FOOT_ANCHOR, FOOT_NEW, 1)
    write(name, s)
    n_foot += 1
changed["footer_pages"] = n_foot

# ---------------------------------------------------------------- 문맥 링크 4페이지
CTX = {
    "iphone-repair-cost.html":
        '<p class="note">멀리 계셔서 매장 방문이 어렵다면 <a href="/mail-in-repair.html">전국 택배수리</a>로 맡기실 수 있습니다. 보내실 때 택배비는 고객 부담(선불), 수리 후 반송 택배비는 픽스유 전액 부담이며 영업일 기준 약 3~4일 걸립니다.</p>\n<div class="faq">',
    "iphone-repair-time.html":
        '<p class="note">택배로 맡기시면 매장 작업 시간에 왕복 택배 기간이 더해집니다. 접수 방법과 기간은 <a href="/mail-in-repair.html">전국 택배수리</a>에 정리했습니다(영업일 기준 약 3~4일 · 보내실 때 고객 선불, 반송은 픽스유 부담).</p>\n<div class="faq">',
    "iphone-backup-before-repair.html":
        '<p class="note">택배로 보내실 때도 백업이 먼저입니다. 포장·유심 분리·활성화 잠금까지 <a href="/mail-in-repair.html">전국 택배수리</a> 「보내시기 전에 확인해 주세요」에 정리했습니다.</p>\n<div class="faq">',
    "repair-warranty-as.html":
        '<p class="note">택배로 맡기신 경우에도 보증 기준은 같습니다. 접수와 반송 절차는 <a href="/mail-in-repair.html">전국 택배수리</a>에 정리했습니다.</p>\n<div class="faq">',
}
for name, new in CTX.items():
    s = read(name)
    if '<a href="/mail-in-repair.html">전국 택배수리</a>로 맡기실' in s or new in s or '문맥' in s and new in s:
        pass
    if new in s:
        continue
    old = '<div class="faq">'
    assert s.count(old) == 1, (name, s.count(old))
    s = s.replace(old, new, 1)
    write(name, s)
    changed[name] = 1

# ---------------------------------------------------------------- mail-in-repair.html 교차 판매 블록
s = read("mail-in-repair.html")
orig = s
BLOCK_ID = "book-crosssell-1220"
if BLOCK_ID not in s:
    box = ('<div id="book-crosssell-1220" style="border:1px solid #bfdbfe;background:#eff6ff;border-radius:12px;padding:12px 14px;margin:18px 0 0;font-size:14.5px;line-height:1.65">'
           '<b>수리점 대표가 직접 쓴 책</b> — 아이폰이 왜 고장 나는지, 부품 등급과 수리 판단을 어떻게 하는지 정리한 '
           '<a href="/book-iphone-repair.html">『아이폰 수리 엔지니어링』</a>(국문 전자책·종이책 · '
           '<a href="/en-iphone-repair.html">English edition</a>과, 중고폰을 사거나 팔기 전 3분 감별 체크를 담은 '
           '<a href="/ko-field-kit.html">『중고폰 실전 키트』</a>가 있습니다. 책 전체 목록은 '
           '<a href="/books.html">책·워크북 판매처</a>에 있습니다.</div>\n')
    old = '<p>수리비가 어떻게 정해지는지, 같은 증상의 견적을 비교하는 기준은 <a href="/iphone-repair-cost.html">수리비 견적 기준</a>에 정리했습니다.</p>\n'
    assert s.count(old) == 1
    s = s.replace(old, old + "\n" + box, 1)
    write("mail-in-repair.html", s)
    changed["mail-in-repair.html"] = 1

# ---------------------------------------------------------------- feed.xml
s = read("feed.xml")
orig = s
if "https://newlife0214509-ome.github.io/mail-in-repair.html</guid>" not in s:
    item = """  <item>
    <title>전국 택배수리 안내 — 보내실 때 고객 선불, 수리 후 반송 픽스유 전액 부담 | 픽스유 천안 아이폰수리점</title>
    <link>https://newlife0214509-ome.github.io/mail-in-repair.html</link>
    <guid isPermaLink="true">https://newlife0214509-ome.github.io/mail-in-repair.html</guid>
    <pubDate>Sun, 20 Dec 2026 09:30:00 +0900</pubDate>
    <dc:creator>픽스유 천안 아이폰수리점</dc:creator>
    <description>전국에서 택배로 아이폰·아이패드·맥북 수리를 맡기는 방법. 접수·상담 → 기기 발송(고객 선불) → 정밀 점검·견적 안내 → 수리 후 작동 테스트 영상 → 수리비 계좌이체 → 픽스유 부담 반송. 영업일 기준 약 3~4일, 메인보드 등 고난도 수리는 약 1주일. 현금영수증·세금계산서 발급.</description>
    <category>iPhone repair</category>
  </item>
"""
    anchor = "  <category>K-culture</category>\n  <item>"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, "  <category>K-culture</category>\n" + item + "  <item>", 1)
if "<lastBuildDate>Sun, 20 Dec 2026 16:40:00 +0900</lastBuildDate>" in s:
    s = s.replace("<lastBuildDate>Sun, 20 Dec 2026 16:40:00 +0900</lastBuildDate>",
                  "<lastBuildDate>Sun, 20 Dec 2026 21:30:00 +0900</lastBuildDate>", 1)
if s != orig:
    write("feed.xml", s)
    changed["feed.xml"] = 1

print("changed:", changed)
