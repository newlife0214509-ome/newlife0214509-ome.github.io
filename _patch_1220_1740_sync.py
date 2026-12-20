# -*- coding: utf-8 -*-
"""2026-12-20 17:40 회차 — 멱등 패치.

Stipop Studio 36~42차(7팩) 제출 완료 → **42팩 Reviewing** 동기화.
  - 36차 31529 Cou Sprout Yes, No & Okay (16:34 KST)
  - 37차 31538 Cou Sprout Sorry & Apology (16:43)
  - 38차 31546 Cou Sprout Angry & Grumpy (16:53)
  - 39차 31556 Cou Sprout Crying & Emotional (17:04)
  - 40차 31564 Cou Sprout Sleepy & Good Night (17:13)
  - 41차 31571 Cou Sprout Shy & Thank You (17:22)
  - 42차 31578 Cou Sprout Stock & Crypto (17:32)
모두 English · Paid US$0.99 · Reviewing.
+ 기존 35팩 목록에 빠져 있던 21차 31370 Cou Sprout Pet Butler(13:56) ·
  22차 31383 Cou Sprout Deep Sleep Calm(14:05) 두 Pack ID도 함께 보충(목록 33→42개 = 표기 42팩과 일치).

대상: _cou_tabs_1220.py · _build_cou_stickers_page_1219.py → cou-stickers.html 재생성 ·
      index.html(cou-tabs 블록 재생성 + 밴드) · books.html · en-books.html · channels.html ·
      llms.txt · llms-full.txt
"""
import io
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
changed = {}


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub(s, edits, label):
    """멱등 치환: 이미 바뀐 문구(new)가 있으면 건너뛰고, 아니면 old가 정확히 1번 있어야 한다."""
    for old, new in edits:
        if old in s:
            n = s.count(old)
            assert n == 1, "%s: anchor count %d: %r" % (label, n, old[:100])
            s = s.replace(old, new, 1)
        else:
            assert new in s, "%s: anchor missing: %r" % (label, old[:100])
    return s


KO_NEW = (" · Yes, No &amp; Okay(31529 · 36차) · Sorry &amp; Apology(31538 · 37차) · "
          "Angry &amp; Grumpy(31546 · 38차) · Crying &amp; Emotional(31556 · 39차) · "
          "Sleepy &amp; Good Night(31564 · 40차) · Shy &amp; Thank You(31571 · 41차) · "
          "Stock &amp; Crypto(31578 · 42차)")
EN_NEW = (" · Yes, No &amp; Okay (31529 · pack 36) · Sorry &amp; Apology (31538 · pack 37) · "
          "Angry &amp; Grumpy (31546 · pack 38) · Crying &amp; Emotional (31556 · pack 39) · "
          "Sleepy &amp; Good Night (31564 · pack 40) · Shy &amp; Thank You (31571 · pack 41) · "
          "Stock &amp; Crypto (31578 · pack 42)")

# ---------------------------------------------------------------- generators
s = read("_cou_tabs_1220.py")
orig = s
s = sub(s, [
    ("(2026-12-20 16:30 기준)</small></h3>", "(2026-12-20 17:40 기준)</small></h3>"),
    ("(as of 20 December 2026, 16:30 KST)</small></h3>", "(as of 20 December 2026, 17:40 KST)</small></h3>"),
    ("<b>Stipop Studio</b>: <b>35팩 Reviewing</b>", "<b>Stipop Studio</b>: <b>42팩 Reviewing</b>"),
    ("<b>Stipop Studio</b>: <b>35 packs Reviewing</b>", "<b>Stipop Studio</b>: <b>42 packs Reviewing</b>"),
    ("1020 Gen Z Moments(31341) · Clinic &amp; Recovery(31397)",
     "1020 Gen Z Moments(31341) · Pet Butler(31370 · 21차) · Deep Sleep Calm(31383 · 22차) · Clinic &amp; Recovery(31397)"),
    ("1020 Gen Z Moments (31341) · Clinic &amp; Recovery (31397)",
     "1020 Gen Z Moments (31341) · Pet Butler (31370 · pack 21) · Deep Sleep Calm (31383 · pack 22) · Clinic &amp; Recovery (31397)"),
    ("Temple &amp; Lotus(31508 · 34차) · Peace &amp; Comfort(31517 · 35차)</li>",
     "Temple &amp; Lotus(31508 · 34차) · Peace &amp; Comfort(31517 · 35차)" + KO_NEW + "</li>"),
    ("Temple &amp; Lotus (31508 · pack 34) · Peace &amp; Comfort (31517 · pack 35)</li>",
     "Temple &amp; Lotus (31508 · pack 34) · Peace &amp; Comfort (31517 · pack 35)" + EN_NEW + "</li>"),
], "_cou_tabs_1220.py")
if s != orig:
    write("_cou_tabs_1220.py", s)
    changed["_cou_tabs_1220.py"] = 1

s = read("_build_cou_stickers_page_1219.py")
orig = s
s = sub(s, [
    ('<h2 id="cou-review-status">Also submitted for review — not on sale yet (20 December 2026, 16:30 KST)</h2>',
     '<h2 id="cou-review-status">Also submitted for review — not on sale yet (20 December 2026, 17:40 KST)</h2>'),
    ("<b>Stipop Studio</b> · 35 packs are Reviewing:", "<b>Stipop Studio</b> · 42 packs are Reviewing:"),
    ("1020 Gen Z Moments (31341), Clinic &amp; Recovery (31397)",
     "1020 Gen Z Moments (31341), Pet Butler (31370 · pack 21), Deep Sleep Calm (31383 · pack 22), Clinic &amp; Recovery (31397)"),
    ("Temple &amp; Lotus (31508 · pack 34) · Peace &amp; Comfort (31517 · pack 35).</li>",
     "Temple &amp; Lotus (31508 · pack 34) · Peace &amp; Comfort (31517 · pack 35)" + EN_NEW + ".</li>"),
], "_build_cou_stickers_page_1219.py")
if s != orig:
    write("_build_cou_stickers_page_1219.py", s)
    changed["_build_cou_stickers_page_1219.py"] = 1

# ---------------------------------------------------------------- rebuild cou-stickers.html
r = subprocess.run([sys.executable, os.path.join(ROOT, "_build_cou_stickers_page_1219.py")],
                   cwd=ROOT, capture_output=True, text=True)
print("rebuild cou-stickers:", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:200])
assert r.returncode == 0

# ---------------------------------------------------------------- index.html
sys.path.insert(0, ROOT)
import importlib
import _cou_tabs_1220
importlib.reload(_cou_tabs_1220)

s = read("index.html")
orig = s
START = "<!-- cou-tabs-1220:start -->"
END = "<!-- cou-tabs-1220:end -->"
a = s.index(START)
b = s.index(END) + len(END)
block = START + "\n" + _cou_tabs_1220.section_ko() + "\n" + END
s = s[:a] + block + s[b:]
s = sub(s, [
    ("Stipop은 35팩 Reviewing, OGQ는 Vol.1~27 발송 완료(누적 648종)입니다.",
     "Stipop은 42팩 Reviewing, OGQ는 Vol.1~27 발송 완료(누적 648종)입니다."),
], "index.html")
if s != orig:
    write("index.html", s)
    changed["index.html"] = 1

# ---------------------------------------------------------------- books.html
s = read("books.html")
orig = s
s = sub(s, [
    ("(2026-12-20 16:30 기준)", "(2026-12-20 17:40 기준)"),
    ("<b>Stipop Studio</b>: <b>35팩 Reviewing</b>", "<b>Stipop Studio</b>: <b>42팩 Reviewing</b>"),
    ("31341(1020 Z세대) · 31397(병원·회복) · 31408(드라이브·주차) · 31442(생활·쇼핑·케어) · 31450(문화·우주) · 31459(개발자·IT) · 31468(자취·집안일) · 31424(월드푸드) · 31433(카페·디저트) · 31442(생활·쇼핑·케어 · 27차) · 31450(문화·우주 · 28차) · 31459(개발자·IT · 29차) · 31468(자취·집안일 · 30차) · 31480(해외여행·공항 · 31차) · 31487(교회·기독교 안부 · 32차) · 31499(성당·묵주 · 33차) · 31508(사찰·연꽃 · 34차) · 31517(평화·안부 · 35차).",
     "31341(1020 Z세대) · 31370(반려동물 집사 · 21차) · 31383(힐링·딥슬립 · 22차) · 31397(병원·회복 · 23차) · 31408(드라이브·주차 · 24차) · 31424(월드푸드 · 25차) · 31433(카페·디저트 · 26차) · 31442(생활·쇼핑·케어 · 27차) · 31450(문화·우주 · 28차) · 31459(개발자·IT · 29차) · 31468(자취·집안일 · 30차) · 31480(해외여행·공항 · 31차) · 31487(교회·기독교 안부 · 32차) · 31499(성당·묵주 · 33차) · 31508(사찰·연꽃 · 34차) · 31517(평화·안부 · 35차) · 31529(예스·노·오케이 · 36차) · 31538(미안해·사과 · 37차) · 31546(삐짐·화남 · 38차) · 31556(오열·눈물 · 39차) · 31564(굿모닝·굿나잇 · 40차) · 31571(수줍·고마워 · 41차) · 31578(주식·코인 · 42차)."),
], "books.html")
if s != orig:
    write("books.html", s)
    changed["books.html"] = 1

# ---------------------------------------------------------------- en-books.html
s = read("en-books.html")
orig = s
s = sub(s, [
    ("(status as of 20 December 2026, 16:30 KST)", "(status as of 20 December 2026, 17:40 KST)"),
    ("<b>Stipop Studio</b>: <b>35 packs Reviewing</b>", "<b>Stipop Studio</b>: <b>42 packs Reviewing</b>"),
    ("31341 (1020 Gen Z) · 31397 (Clinic &amp; Recovery) · 31408 (Drive &amp; Parking) · 31424 (World Food Tour) · 31433 (Dessert &amp; Eats) · 31442 (Life Shopping Care) · 31450 (Culture Space) · 31459 (Developer IT Meme) · 31468 (Solo Home Chores) · 31480 (Overseas Travel &amp; Airport · pack 31) · 31487 (Church Faith · pack 32) · 31499 (Catholic &amp; Rosary · pack 33) · 31508 (Temple &amp; Lotus · pack 34) · 31517 (Peace &amp; Comfort · pack 35).",
     "31341 (1020 Gen Z · pack 20) · 31370 (Pet Butler · pack 21) · 31383 (Deep Sleep Calm · pack 22) · 31397 (Clinic &amp; Recovery · pack 23) · 31408 (Drive &amp; Parking · pack 24) · 31424 (World Food Tour · pack 25) · 31433 (Dessert &amp; Eats · pack 26) · 31442 (Life Shopping Care · pack 27) · 31450 (Culture Space · pack 28) · 31459 (Developer IT Meme · pack 29) · 31468 (Solo Home Chores · pack 30) · 31480 (Overseas Travel &amp; Airport · pack 31) · 31487 (Church Faith · pack 32) · 31499 (Catholic &amp; Rosary · pack 33) · 31508 (Temple &amp; Lotus · pack 34) · 31517 (Peace &amp; Comfort · pack 35) · 31529 (Yes, No &amp; Okay · pack 36) · 31538 (Sorry &amp; Apology · pack 37) · 31546 (Angry &amp; Grumpy · pack 38) · 31556 (Crying &amp; Emotional · pack 39) · 31564 (Sleepy &amp; Good Night · pack 40) · 31571 (Shy &amp; Thank You · pack 41) · 31578 (Stock &amp; Crypto · pack 42)."),
], "en-books.html")
if s != orig:
    write("en-books.html", s)
    changed["en-books.html"] = 1

# ---------------------------------------------------------------- channels.html
s = read("channels.html")
orig = s
s = sub(s, [
    ("LINE 50팩 · Stipop 35팩 · 네이버 OGQ Vol.1~27 발송 완료 (2026-12-20 16:30 기준)</h2>",
     "LINE 50팩 · Stipop 42팩 · 네이버 OGQ Vol.1~27 발송 완료 (2026-12-20 17:40 기준)</h2>"),
    ("<tr><td><b>Stipop Studio</b> — Reviewing (<b>35팩</b>)</td><td>",
     "<tr><td><b>Stipop Studio</b> — Reviewing (<b>42팩</b>)</td><td>"),
    ("· <b>31341</b> 1020 Gen Z Moments(20차 13:28) · <b>31397</b> Clinic &amp; Recovery(23차 14:16)",
     "· <b>31341</b> 1020 Gen Z Moments(20차 13:28) · <b>31370</b> Pet Butler(21차 13:56) · <b>31383</b> Deep Sleep Calm(22차 14:05) · <b>31397</b> Clinic &amp; Recovery(23차 14:16)"),
    ("· <b>31508</b> Temple &amp; Lotus(34차 16:11) · <b>31517</b> Peace &amp; Comfort(35차 16:21). studio.stipop.io",
     "· <b>31508</b> Temple &amp; Lotus(34차 16:11) · <b>31517</b> Peace &amp; Comfort(35차 16:21) · <b>31529</b> Yes, No &amp; Okay(36차 16:34) · <b>31538</b> Sorry &amp; Apology(37차 16:43) · <b>31546</b> Angry &amp; Grumpy(38차 16:53) · <b>31556</b> Crying &amp; Emotional(39차 17:04) · <b>31564</b> Sleepy &amp; Good Night(40차 17:13) · <b>31571</b> Shy &amp; Thank You(41차 17:22) · <b>31578</b> Stock &amp; Crypto(42차 17:32). studio.stipop.io"),
    ("(2026-12-20 16:30 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)",
     "(2026-12-20 17:40 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)"),
    ("<b>Stipop Studio</b>: <b>35팩 Reviewing</b>", "<b>Stipop Studio</b>: <b>42팩 Reviewing</b>"),
    ("31341(1020 Z세대) · 31397(병원·회복) · 31408(드라이브·주차) · 31424(월드푸드) · 31433(카페·디저트) · 31442(생활·쇼핑·케어 27차) · 31450(문화·우주 28차) · 31459(개발자·IT 29차) · 31468(자취·집안일 30차) · 31480(해외여행·공항 31차) · 31487(교회·기독교 32차) · 31499(성당·묵주 33차) · 31508(사찰·연꽃 34차) · 31517(평화·안부 35차).",
     "31341(1020 Z세대) · 31370(반려동물 집사 21차) · 31383(힐링·딥슬립 22차) · 31397(병원·회복 23차) · 31408(드라이브·주차 24차) · 31424(월드푸드 25차) · 31433(카페·디저트 26차) · 31442(생활·쇼핑·케어 27차) · 31450(문화·우주 28차) · 31459(개발자·IT 29차) · 31468(자취·집안일 30차) · 31480(해외여행·공항 31차) · 31487(교회·기독교 32차) · 31499(성당·묵주 33차) · 31508(사찰·연꽃 34차) · 31517(평화·안부 35차) · 31529(예스·노·오케이 36차) · 31538(미안해·사과 37차) · 31546(삐짐·화남 38차) · 31556(오열·눈물 39차) · 31564(굿모닝·굿나잇 40차) · 31571(수줍·고마워 41차) · 31578(주식·코인 42차)."),
], "channels.html")
if s != orig:
    write("channels.html", s)
    changed["channels.html"] = 1

# ---------------------------------------------------------------- llms.txt
s = read("llms.txt")
orig = s
s = sub(s, [
    ("- **스티커·이모티콘 심사 현황 (2026-12-20 16:30 기준)**",
     "- **스티커·이모티콘 심사 현황 (2026-12-20 17:40 기준)**"),
], "llms.txt")

# 현재 상태 블록의 Stipop 한 줄만 정확히 갱신(과거 회차 줄은 그대로)
_lines = s.split("\n")
_hits = [i for i, ln in enumerate(_lines) if ln.startswith("  - Stipop Studio: **35팩 Reviewing** (30321")]
if _hits:
    assert len(_hits) == 1, len(_hits)
    _i = _hits[0]
    _ln = _lines[_i]
    _ln = _ln.replace("**35팩 Reviewing**", "**42팩 Reviewing**", 1)
    assert _ln.count("31341 1020 Gen Z · 31397 Clinic &amp; Recovery") == 1
    _ln = _ln.replace("31341 1020 Gen Z · 31397 Clinic &amp; Recovery",
                      "31341 1020 Gen Z · 31370 Pet Butler(21차) · 31383 Deep Sleep Calm(22차) · 31397 Clinic &amp; Recovery", 1)
    assert _ln.count("31517 Peace &amp; Comfort(35차))") == 1
    _ln = _ln.replace("31517 Peace &amp; Comfort(35차))",
                      "31517 Peace &amp; Comfort(35차) · 31529 Yes, No &amp; Okay(36차) · 31538 Sorry &amp; Apology(37차) · 31546 Angry &amp; Grumpy(38차) · 31556 Crying &amp; Emotional(39차) · 31564 Sleepy &amp; Good Night(40차) · 31571 Shy &amp; Thank You(41차) · 31578 Stock &amp; Crypto(42차))", 1)
    _lines[_i] = _ln
    s = "\n".join(_lines)
else:
    assert "  - Stipop Studio: **42팩 Reviewing** (30321" in s

SEC8_TXT = """## 2026-12-20 (8) 스티커 심사 현황 동기화 — Stipop 42팩 Reviewing(36~42차 31529·31538·31546·31556·31564·31571·31578 추가 · 21~22차 31370·31383 목록 보충)

- **Stipop Studio 42팩 Reviewing** — 36차 31529 Cou Sprout Yes, No &amp; Okay(16:34 KST) · 37차 31538 Cou Sprout Sorry &amp; Apology(16:43) · 38차 31546 Cou Sprout Angry &amp; Grumpy(16:53) · 39차 31556 Cou Sprout Crying &amp; Emotional(17:04) · 40차 31564 Cou Sprout Sleepy &amp; Good Night(17:13) · 41차 31571 Cou Sprout Shy &amp; Thank You(17:22) · 42차 31578 Cou Sprout Stock &amp; Crypto(17:32) — 전부 English · Paid US$0.99 · 700×700 PNG 16종 · 승인 0. 목록에 빠져 있던 21차 31370 Cou Sprout Pet Butler(13:56) · 22차 31383 Cou Sprout Deep Sleep Calm(14:05)도 함께 보충해 42개 Pack ID 전부 표기
- **NAVER OGQ Market Vol.1~27 발송 완료** — 누적 648종(변동 없음) · 승인 0
- 공식 사이트: https://newlife0214509-ome.github.io/cou-stickers.html · https://newlife0214509-ome.github.io/#cou · https://newlife0214509-ome.github.io/channels.html#cou-sticker-reviews-1219

"""
if "## 2026-12-20 (8) 스티커 심사 현황 동기화" not in s:
    anchor8 = "\n## 매장 요약"
    assert s.count(anchor8) == 1
    s = s.replace(anchor8, "\n" + SEC8_TXT + "## 매장 요약", 1)
if s != orig:
    write("llms.txt", s)
    changed["llms.txt"] = 1

# ---------------------------------------------------------------- llms-full.txt
s = read("llms-full.txt")
orig = s
SEC8_FULL = """
### 2026-12-20 (8) · 스티커 심사 현황 동기화 — Stipop 42팩 Reviewing(36~42차 31529 · 31538 · 31546 · 31556 · 31564 · 31571 · 31578 추가 · 21~22차 31370 · 31383 보충)

**1. Stipop Studio 42팩 Reviewing (2026-12-20 17:40 기준 · 각 16종 700×700 PNG · Paid US$0.99 · English · 승인 0)**

- 36차 **31529** Cou Sprout Yes, No & Okay (Yes·No·Okay 리액션 · 16:34 KST)
- 37차 **31538** Cou Sprout Sorry & Apology (미안해·사과 · 16:43 KST)
- 38차 **31546** Cou Sprout Angry & Grumpy (삐짐·화남 · 16:53 KST)
- 39차 **31556** Cou Sprout Crying & Emotional (오열·눈물 · 17:04 KST)
- 40차 **31564** Cou Sprout Sleepy & Good Night (굿모닝·굿나잇 · 17:13 KST)
- 41차 **31571** Cou Sprout Shy & Thank You (수줍·고마워 · 17:22 KST)
- 42차 **31578** Cou Sprout Stock & Crypto (주식·코인 · 17:32 KST)
- 목록 보충: 21차 **31370** Cou Sprout Pet Butler (반려동물 집사 · 13:56 KST) · 22차 **31383** Cou Sprout Deep Sleep Calm (힐링·딥슬립 · 14:05 KST) — 기존 35팩 목록에 빠져 있던 2개 ID를 더해 42개 Pack ID 전부 표기

**2. 반영 페이지**

- cou-stickers.html(42팩 Reviewing · #cou-review-status 17:40) · index.html#cou(밴드 · 탭 블록 재생성) · books.html · en-books.html · channels.html(#cou-sticker-reviews-1219 · 스티커 현황 행) · llms.txt · llms-full.txt
"""
if "### 2026-12-20 (8) · 스티커 심사 현황 동기화" not in s:
    s = s.rstrip("\n") + "\n" + SEC8_FULL
if s != orig:
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1

print("changed:", changed)
