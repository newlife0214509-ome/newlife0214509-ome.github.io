# -*- coding: utf-8 -*-
"""2026-12-20 21:30 회차 — 멱등 패치.

Stipop Studio 43~45차 애니메이션 3팩 심사 제출(20:00~20:17 KST · Paid US$1.99 · Reviewing):
  - 43차 31685 Cou Sprout Reaction Anim
  - 44차 31696 Cou Sprout Romance Anim
  - 45차 31704 Cou Sprout Greeting Anim
기존 42팩 목록에는 애니메이션 1호 30373(Cou Panda Animated Everyday)이 이미 포함(정지 41 + 애니 1)
→ 추가 후 **45팩 Reviewing(정지 41 + 애니메이션 4)**.

OGQ Market Vol.28~30 애니메이션 3종(각 24종 · 19:41/19:43/19:46 KST · fulab INBOX uid 2117·2118·2120)
발송 → 회원님이 20:05 KST PC에서 OGQ 마켓에 업로드 완료
→ **Vol.1~30 발송·업로드 완료 · 심사중 30팩(정지 27 + 애니메이션 3) · 누적 720종 · 반려 0건**.

대상: _cou_tabs_1220.py · _build_cou_stickers_page_1219.py → cou-stickers.html 재생성 ·
      index.html(cou-tabs 블록 재생성 + 밴드) · books.html · en-books.html · channels.html ·
      llms.txt · llms-full.txt
"""
import io
import os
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


# ---------------------------------------------------------------- _cou_tabs_1220.py
s = read("_cou_tabs_1220.py")
orig = s
s = sub(s, [
    ("(2026-12-20 17:40 기준)</small></h3>", "(2026-12-20 21:30 기준)</small></h3>"),
    ("(as of 20 December 2026, 17:40 KST)</small></h3>", "(as of 20 December 2026, 21:30 KST)</small></h3>"),
    ("<b>Stipop Studio</b>: <b>42팩 Reviewing</b>", "<b>Stipop Studio</b>: <b>45팩 Reviewing</b>(정지 41 + 애니메이션 4)"),
    ("<b>Stipop Studio</b>: <b>42 packs Reviewing</b>", "<b>Stipop Studio</b>: <b>45 packs Reviewing</b> (41 static + 4 animated)"),
    ("· Shy &amp; Thank You(31571 · 41차) · Stock &amp; Crypto(31578 · 42차)</li>",
     "· Shy &amp; Thank You(31571 · 41차) · Stock &amp; Crypto(31578 · 42차) · Cou Sprout Reaction Anim(31685 · 43차 · Animated US$1.99) · Cou Sprout Romance Anim(31696 · 44차 · Animated US$1.99) · Cou Sprout Greeting Anim(31704 · 45차 · Animated US$1.99)</li>"),
    ("· Shy &amp; Thank You (31571 · pack 41) · Stock &amp; Crypto (31578 · pack 42)</li>",
     "· Shy &amp; Thank You (31571 · pack 41) · Stock &amp; Crypto (31578 · pack 42) · Cou Sprout Reaction Anim (31685 · pack 43 · Animated US$1.99) · Cou Sprout Romance Anim (31696 · pack 44 · Animated US$1.99) · Cou Sprout Greeting Anim (31704 · pack 45 · Animated US$1.99)</li>"),
    ("<b>NAVER OGQ Market</b>: <b>Vol.1~27 발송 완료</b>(각 24종 · 누적 648종).",
     "<b>NAVER OGQ Market</b>: <b>Vol.1~30 발송·업로드 완료 · 심사중 30팩</b>(각 24종 · 누적 720종 · 정지 27 + 애니메이션 3 · 반려 0건)."),
    ("Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8)은 15:40 KST에 발송해 네이버 메일함(fulab@naver.com) 수신(uid 2116)을 확인했습니다. 아직 승인된 팩은 없습니다</li>",
     "Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8)은 15:40 KST에 발송해 네이버 메일함(fulab@naver.com) 수신(uid 2116)을 확인했습니다. Vol.28 새싹 쿠우 일상·리액션 애니메이션 24종은 19:41 KST(uid 2117), Vol.29 새싹 쿠우 심쿵·로맨스 애니메이션 24종은 19:43 KST(uid 2118), Vol.30 새싹 쿠우 인사·굿모닝·굿나잇 애니메이션 24종은 19:46 KST(uid 2120)에 발송했고, 회원님이 20:05 KST PC에서 OGQ 마켓에 업로드해 30팩(720종)이 심사중입니다(반려 0건). 승인된 팩은 아직 없습니다</li>"),
    ("<b>NAVER OGQ Market</b>: <b>Vol.1 to 27 sent</b> (24 stickers each · 648 stickers in all).",
     "<b>NAVER OGQ Market</b>: <b>Vol.1 to 30 sent and uploaded · 30 packs in review</b> (24 stickers each · 720 stickers in all · 27 static + 3 animated · 0 rejected)."),
    ("Vol.27 Catholic · Temple · Peace (24 stickers) was emailed on 20 December 2026 at 15:40 KST, received in the store's NAVER mailbox (fulab@naver.com · uid 2116). No pack has been approved yet</li>",
     "Vol.27 Catholic · Temple · Peace (24 stickers) was emailed on 20 December 2026 at 15:40 KST, received in the store's NAVER mailbox (fulab@naver.com · uid 2116). Vol.28 Sprout Reaction animation (24 stickers) was emailed at 19:41 KST (uid 2117), Vol.29 Sprout Romance animation at 19:43 KST (uid 2118) and Vol.30 Sprout Greeting animation at 19:46 KST (uid 2120); the owner uploaded all three to NAVER OGQ Market from a PC at 20:05 KST. 30 packs (720 stickers) are in review (0 rejected). No pack has been approved yet</li>"),
], "_cou_tabs_1220.py")
if s != orig:
    write("_cou_tabs_1220.py", s)
    changed["_cou_tabs_1220.py"] = 1

# ---------------------------------------------------------------- _build_cou_stickers_page_1219.py
s = read("_build_cou_stickers_page_1219.py")
orig = s
s = sub(s, [
    ('<h2 id="cou-review-status">Also submitted for review — not on sale yet (20 December 2026, 17:40 KST)</h2>',
     '<h2 id="cou-review-status">Also submitted for review — not on sale yet (20 December 2026, 21:30 KST)</h2>'),
    ("<b>Stipop Studio</b> · 42 packs are Reviewing: Office Reaction (ID 30321 · US$0.99)",
     "<b>Stipop Studio</b> · 45 packs are Reviewing (41 static + 4 animated): Office Reaction (ID 30321 · US$0.99)"),
    ("· Shy &amp; Thank You (31571 · pack 41) · Stock &amp; Crypto (31578 · pack 42).</li>",
     "· Shy &amp; Thank You (31571 · pack 41) · Stock &amp; Crypto (31578 · pack 42) · Cou Sprout Reaction Anim (31685 · pack 43 · Animated · US$1.99) · Cou Sprout Romance Anim (31696 · pack 44 · Animated · US$1.99) · Cou Sprout Greeting Anim (31704 · pack 45 · Animated · US$1.99).</li>"),
    ("<li><b>NAVER OGQ Market</b> · volumes 1 to 27 (24 stickers each) have been emailed to the store's NAVER mailbox (the latest are Vol.23 World Food &amp; Cafe Dessert at 13:45 KST, Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST, Vol.25 Developer &amp; Home at 14:51 KST, Vol.26 Overseas Travel &amp; Airport plus Church Faith at 15:35 KST, Naver Mail uid 2114 · 2115, and Vol.27 Catholic · Temple · Peace at 15:40 KST, Naver Mail uid 2116). No pack has been approved yet.</li>",
     "<li><b>NAVER OGQ Market</b> · volumes 1 to 30 (24 stickers each · 720 stickers in all) have been emailed to the store's NAVER mailbox and uploaded to NAVER OGQ Market (the latest are Vol.23 World Food &amp; Cafe Dessert at 13:45 KST, Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST, Vol.25 Developer &amp; Home at 14:51 KST, Vol.26 Overseas Travel &amp; Airport plus Church Faith at 15:35 KST, Naver Mail uid 2114 · 2115, Vol.27 Catholic · Temple · Peace at 15:40 KST, Naver Mail uid 2116, Vol.28 Sprout Reaction animation at 19:41 KST · uid 2117, Vol.29 Sprout Romance animation at 19:43 KST · uid 2118 and Vol.30 Sprout Greeting animation at 19:46 KST · uid 2120; uploaded to OGQ from the owner's PC at 20:05 KST). 30 packs are in review (27 static + 3 animated · 0 rejected). No pack has been approved yet.</li>"),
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
    ("Stipop은 42팩 Reviewing, OGQ는 Vol.1~27 발송 완료(누적 648종)입니다.",
     "Stipop은 45팩 Reviewing(정지 41 + 애니메이션 4), OGQ는 Vol.1~30 발송·업로드 완료(심사중 30팩 · 누적 720종 · 반려 0건)입니다."),
], "index.html")
if s != orig:
    write("index.html", s)
    changed["index.html"] = 1

# ---------------------------------------------------------------- books.html
s = read("books.html")
orig = s
s = sub(s, [
    ("(2026-12-20 17:40 기준)", "(2026-12-20 21:30 기준)"),
    ("<b>Stipop Studio</b>: <b>42팩 Reviewing</b>", "<b>Stipop Studio</b>: <b>45팩 Reviewing</b>(정지 41 + 애니메이션 4)"),
    ("31578(주식·코인 · 42차).",
     "31578(주식·코인 · 42차) · 31685(새싹 일상·리액션 애니메이션 · 43차 · US$1.99) · 31696(새싹 심쿵·로맨스 애니메이션 · 44차 · US$1.99) · 31704(새싹 인사·굿모닝·굿나잇 애니메이션 · 45차 · US$1.99)."),
    ("<b>NAVER OGQ Market</b>: <b>Vol.1~27 발송 완료</b>(각 24종 ·",
     "<b>NAVER OGQ Market</b>: <b>Vol.1~30 발송·업로드 완료 · 심사중 30팩</b>(각 24종 ·"),
    ("Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8) 15:40 KST uid 2116 · 누적 648종). 승인된 팩은 아직 없습니다.",
     "Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8) 15:40 KST uid 2116 · Vol.28 새싹 일상·리액션 애니메이션 24종 19:41 KST uid 2117 · Vol.29 새싹 심쿵·로맨스 애니메이션 24종 19:43 KST uid 2118 · Vol.30 새싹 인사·굿모닝·굿나잇 애니메이션 24종 19:46 KST uid 2120 → 20:05 KST 회원님 PC 업로드 완료 · 정지 27 + 애니메이션 3 = 30팩 심사중 · 누적 720종 · 반려 0건). 승인된 팩은 아직 없습니다."),
], "books.html")
if s != orig:
    write("books.html", s)
    changed["books.html"] = 1

# ---------------------------------------------------------------- en-books.html
s = read("en-books.html")
orig = s
s = sub(s, [
    ("(status as of 20 December 2026, 17:40 KST)", "(status as of 20 December 2026, 21:30 KST)"),
    ("<b>Stipop Studio</b>: <b>42 packs Reviewing</b>", "<b>Stipop Studio</b>: <b>45 packs Reviewing</b> (41 static + 4 animated)"),
    ("31578 (Stock &amp; Crypto · pack 42).",
     "31578 (Stock &amp; Crypto · pack 42) · 31685 (Sprout Reaction Anim · pack 43 · Animated US$1.99) · 31696 (Sprout Romance Anim · pack 44 · Animated US$1.99) · 31704 (Sprout Greeting Anim · pack 45 · Animated US$1.99)."),
    ("<b>NAVER OGQ Market</b>: <b>Vol.1 to 27 sent</b> (24 stickers each;",
     "<b>NAVER OGQ Market</b>: <b>Vol.1 to 30 sent and uploaded · 30 packs in review</b> (24 stickers each;"),
    ("Vol.26 Overseas Travel &amp; Airport plus Church Faith at 15:35 KST, and Vol.27 Catholic · Temple · Peace at 15:40 KST — all received in fulab@naver.com · uid 2114 · 2115 · 2116 · 648 stickers in all). No pack has been approved yet.",
     "Vol.26 Overseas Travel &amp; Airport plus Church Faith at 15:35 KST, Vol.27 Catholic · Temple · Peace at 15:40 KST, Vol.28 Sprout Reaction animation at 19:41 KST, Vol.29 Sprout Romance animation at 19:43 KST and Vol.30 Sprout Greeting animation at 19:46 KST — all received in fulab@naver.com · uid 2114 · 2115 · 2116 · 2117 · 2118 · 2120; the owner uploaded the packs to OGQ from a PC at 20:05 KST · 27 static + 3 animated = 30 packs in review (0 rejected) · 720 stickers in all). No pack has been approved yet."),
], "en-books.html")
if s != orig:
    write("en-books.html", s)
    changed["en-books.html"] = 1

# ---------------------------------------------------------------- channels.html
s = read("channels.html")
orig = s
s = sub(s, [
    ("<h2 id=\"cou-sticker-reviews-1219\">쿠우 스티커 팩 심사 제출 — LINE 50팩 · Stipop 42팩 · 네이버 OGQ Vol.1~27 발송 완료 (2026-12-20 17:40 기준)</h2>",
     "<h2 id=\"cou-sticker-reviews-1219\">쿠우 스티커 팩 심사 제출 — LINE 50팩 · Stipop 45팩 · 네이버 OGQ Vol.1~30 발송·업로드 완료 (2026-12-20 21:30 기준)</h2>"),
    ("<tr><td><b>Stipop Studio</b> — Reviewing (<b>42팩</b>)</td><td>",
     "<tr><td><b>Stipop Studio</b> — Reviewing (<b>45팩</b> · 정지 41 + 애니메이션 4)</td><td>"),
    ("<b>31578</b> Stock &amp; Crypto(42차 17:32). studio.stipop.io",
     "<b>31578</b> Stock &amp; Crypto(42차 17:32) · <b>31685</b> Cou Sprout Reaction Anim(43차 20:00 · Animated US$1.99) · <b>31696</b> Cou Sprout Romance Anim(44차 20:09 · Animated US$1.99) · <b>31704</b> Cou Sprout Greeting Anim(45차 20:17 · Animated US$1.99). studio.stipop.io"),
    ("<tr><td><b>네이버 OGQ 마켓</b> — <b>Vol.1~27 발송 완료</b></td><td>",
     "<tr><td><b>네이버 OGQ 마켓</b> — <b>Vol.1~30 발송·업로드 완료 · 심사중 30팩</b></td><td>"),
    ("Vol.27은 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8)으로 12월 20일 15:40 KST에 발송해 INBOX uid 2116 수신을 확인했습니다(누적 648종). 승인된 팩은 아직 없습니다.</td></tr>",
     "Vol.27은 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8)으로 12월 20일 15:40 KST에 발송해 INBOX uid 2116 수신을 확인했습니다. 이어 Vol.28 새싹 쿠우 일상·리액션 애니메이션 24종(19:41 KST · uid 2117) · Vol.29 새싹 쿠우 심쿵·로맨스 애니메이션 24종(19:43 KST · uid 2118) · Vol.30 새싹 쿠우 인사·굿모닝·굿나잇 애니메이션 24종(19:46 KST · uid 2120)을 발송했고, 회원님이 20:05 KST PC에서 OGQ 마켓에 업로드해 정지 27팩 + 애니메이션 3팩 = <b>30팩(720종)</b>이 심사중입니다(반려 0건). 승인된 팩은 아직 없습니다.</td></tr>"),
    ("<tr><td>스티커 · 이모티콘 심사 현황 (2026-12-20 17:40 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)</td><td>",
     "<tr><td>스티커 · 이모티콘 심사 현황 (2026-12-20 21:30 기준 · @ome5 보고 · 이쪽 브라우저는 Payhip 3종만 실측)</td><td>"),
    ("<b>Stipop Studio</b>: <b>42팩 Reviewing</b> · 30321 · 30346",
     "<b>Stipop Studio</b>: <b>45팩 Reviewing</b>(정지 41 + 애니메이션 4) · 30321 · 30346"),
    ("31578(주식·코인 42차). <b>NAVER OGQ Market</b>: <b>Vol.1~27 발송 완료</b>(각 24종 ·",
     "31578(주식·코인 42차) · 31685(새싹 일상·리액션 애니 43차) · 31696(새싹 심쿵·로맨스 애니 44차) · 31704(새싹 인사·굿모닝 애니 45차). <b>NAVER OGQ Market</b>: <b>Vol.1~30 발송·업로드 완료 · 심사중 30팩</b>(각 24종 ·"),
    ("Vol.27 성당·사찰·평화 24종 15:40 KST uid 2116 · 누적 648종). 승인된 팩은 아직 없습니다.</td></tr>",
     "Vol.27 성당·사찰·평화 24종 15:40 KST uid 2116 · Vol.28 새싹 일상·리액션 애니 24종 19:41 KST uid 2117 · Vol.29 새싹 심쿵·로맨스 애니 24종 19:43 KST uid 2118 · Vol.30 새싹 인사·굿모닝 애니 24종 19:46 KST uid 2120 → 20:05 KST 회원님 PC 업로드 완료 · 정지 27 + 애니 3 = 30팩 심사중 · 누적 720종 · 반려 0건). 승인된 팩은 아직 없습니다.</td></tr>"),
], "channels.html")
if s != orig:
    write("channels.html", s)
    changed["channels.html"] = 1

# ---------------------------------------------------------------- llms.txt
s = read("llms.txt")
orig = s
s = sub(s, [
    ("- **스티커·이모티콘 심사 현황 (2026-12-20 17:40 기준)**",
     "- **스티커·이모티콘 심사 현황 (2026-12-20 21:30 기준)**"),
    ("  - Stipop Studio: **42팩 Reviewing** (30321",
     "  - Stipop Studio: **45팩 Reviewing** (정지 41 + 애니메이션 4 · 30321"),
    ("· 31571 Shy &amp; Thank You(41차) · 31578 Stock &amp; Crypto(42차))",
     "· 31571 Shy &amp; Thank You(41차) · 31578 Stock &amp; Crypto(42차) · 31685 Cou Sprout Reaction Anim(43차 · Animated US$1.99) · 31696 Cou Sprout Romance Anim(44차 · Animated US$1.99) · 31704 Cou Sprout Greeting Anim(45차 · Animated US$1.99))"),
], "llms.txt")
_lines = s.split("\n")
_hits = [i for i, ln in enumerate(_lines) if ln.startswith("  - NAVER OGQ Market: **Vol.1~27 발송 완료** (각 24종 · Vol.26")]
if _hits:
    assert len(_hits) == 1, len(_hits)
    _lines[_hits[0]] = "  - NAVER OGQ Market: **Vol.1~30 발송·업로드 완료 · 심사중 30팩** (각 24종 · Vol.26 해외여행·공항 12 + 교회·기독교 안부 12 = 24종 · 15:35 KST uid 2115 · Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8) · 15:40 KST uid 2116 · Vol.28 새싹 일상·리액션 애니메이션 24종 · 19:41 KST uid 2117 · Vol.29 새싹 심쿵·로맨스 애니메이션 24종 · 19:43 KST uid 2118 · Vol.30 새싹 인사·굿모닝·굿나잇 애니메이션 24종 · 19:46 KST uid 2120 → 20:05 KST 회원님 PC 업로드 완료 · 정지 27 + 애니메이션 3 = 30팩 심사중 · 누적 720종 · 반려 0건 · 승인된 팩 0)"
    s = "\n".join(_lines)
else:
    assert "  - NAVER OGQ Market: **Vol.1~30 발송·업로드 완료 · 심사중 30팩**" in s

SEC9_TXT = """## 2026-12-20 (9) 스티커 심사 현황 동기화 — Stipop 45팩 Reviewing(정지 41 + 애니메이션 4 · 43~45차 31685·31696·31704 추가) · OGQ Vol.1~30 발송·업로드 완료(심사중 30팩 · 누적 720종 · 반려 0건)

- **Stipop Studio 45팩 Reviewing (정지 41 + 애니메이션 4)** — 43차 **31685** Cou Sprout Reaction Anim(20:00 KST) · 44차 **31696** Cou Sprout Romance Anim(20:09) · 45차 **31704** Cou Sprout Greeting Anim(20:17) — 전부 **Animated GIF 16종 · Paid US$1.99 · English** · 승인 0. 기존 42팩 목록에 애니메이션 1호 30373이 이미 포함이라 총 45팩(정지 41 + 애니 4)
- **NAVER OGQ Market Vol.1~30 발송·업로드 완료 · 심사중 30팩** — Vol.28 새싹 일상·리액션 애니메이션 24종(19:41 KST · uid 2117) · Vol.29 새싹 심쿵·로맨스 애니메이션 24종(19:43 KST · uid 2118) · Vol.30 새싹 인사·굿모닝·굿나잇 애니메이션 24종(19:46 KST · uid 2120) → 회원님이 20:05 KST PC에서 OGQ 마켓에 업로드 완료 · 정지 27 + 애니메이션 3 = 30팩 · 누적 720종 · 반려 0건 · 승인 0
- 공식 사이트: https://newlife0214509-ome.github.io/cou-stickers.html · https://newlife0214509-ome.github.io/#cou · https://newlife0214509-ome.github.io/channels.html#cou-sticker-reviews-1219

"""
if "## 2026-12-20 (9) 스티커 심사 현황 동기화" not in s:
    anchor9 = "\n## 매장 요약"
    assert s.count(anchor9) == 1
    s = s.replace(anchor9, "\n" + SEC9_TXT + "## 매장 요약", 1)
if s != orig:
    write("llms.txt", s)
    changed["llms.txt"] = 1

# ---------------------------------------------------------------- llms-full.txt
s = read("llms-full.txt")
orig = s
SEC9_FULL = """
### 2026-12-20 (9) · 스티커 심사 현황 동기화 — Stipop 45팩 Reviewing(정지 41 + 애니메이션 4 · 43~45차 31685 · 31696 · 31704 추가) · OGQ Vol.1~30 발송·업로드 완료(심사중 30팩 · 누적 720종 · 반려 0건)

**1. Stipop Studio 45팩 Reviewing (2026-12-20 21:30 기준 · 정지 41 + 애니메이션 4 · 승인 0)**

- 43차 **31685** Cou Sprout Reaction Anim (Animated GIF 16종 · 700×700 · Paid US$1.99 · English · 20:00 KST) — Animated Cou Sprout everyday reaction GIFs: birthday, running, yes/no, angry, tears. AI art.
- 44차 **31696** Cou Sprout Romance Anim (Animated GIF 16종 · Paid US$1.99 · English · 20:09 KST) — Animated Cou Sprout romance GIFs: heart beat, shy blush, hug, warm tea, love balloon. AI art.
- 45차 **31704** Cou Sprout Greeting Anim (Animated GIF 16종 · Paid US$1.99 · English · 20:17 KST) — Animated Cou Sprout morning and goodnight GIFs: stretch, coffee, sleep, bow, hello. AI art.
- 기존 42팩 목록에 애니메이션 1호 30373 Cou Panda Animated Everyday(GIF 16 · US$1.99)가 이미 포함되어 있어, 3팩 추가 후 **총 45팩 = 정지 41 + 애니메이션 4**. 승인 0 · 심사 보통 영업일 2~3일.

**2. NAVER OGQ Market Vol.1~30 발송·업로드 완료 · 심사중 30팩 (각 24종 · 누적 720종 · 반려 0건)**

- Vol.28 **새싹 쿠우 일상·리액션 애니메이션 24종** (Animated GIF 740×640) · 2026-12-20 19:41 KST 발송 · fulab@naver.com INBOX uid 2117
- Vol.29 **새싹 쿠우 심쿵·로맨스 애니메이션 24종** · 19:43 KST · INBOX uid 2118
- Vol.30 **새싹 쿠우 인사·굿모닝·굿나잇 애니메이션 24종** · 19:46 KST · INBOX uid 2120
- 회원님이 2026-12-20 20:05 KST PC에서 OGQ 마켓에 3팩(Vol.28~30) 업로드 완료 → 정지 27팩(Vol.1~27) + 애니메이션 3팩(Vol.28~30) = **심사중 30팩 · 720종 · 반려 0건** · 승인 0

**3. 반영 페이지**

- cou-stickers.html(45팩 Reviewing · #cou-review-status 21:30 · 심사중 30팩 · 720종) · index.html#cou(밴드 · 탭 블록 재생성) · books.html · en-books.html · channels.html(#cou-sticker-reviews-1219 · 스티커 현황 행) · llms.txt · llms-full.txt
"""
if "### 2026-12-20 (9) · 스티커 심사 현황 동기화" not in s:
    s = s.rstrip("\n") + "\n" + SEC9_FULL
if s != orig:
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1

print("changed:", changed)
