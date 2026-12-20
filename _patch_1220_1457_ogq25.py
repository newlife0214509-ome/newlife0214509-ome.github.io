# -*- coding: utf-8 -*-
"""2026-12-20 14:57 — OGQ Vol.25 발송 완료 반영(14:51:01 KST · fulab@naver.com INBOX uid 2114 · PASS 26/26).
'Vol.1~24 발송 완료 · Vol.25 진행 중' → 'Vol.1~25 발송 완료'(누적 600종). 멱등.
"""
import io, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from _cou_tabs_1220 import section_ko


def rd(n):
    return io.open(os.path.join(D, n), encoding="utf-8").read()


def wr(n, s):
    io.open(os.path.join(D, n), "w", encoding="utf-8", newline="\n").write(s)


def rep(s, old, new, label):
    n = s.count(old)
    if n == 0:
        assert new in s, "%s: anchor missing %r" % (label, old[:80])
        return s
    s = s.replace(old, new)
    return s


# ------------------------------------------------------------------ _cou_tabs_1220.py
s = rd("_cou_tabs_1220.py")
s = rep(s,
        "<li><b>NAVER OGQ Market</b>: <b>Vol.1~24 발송 완료 · Vol.25 발송 진행 중</b>(각 24종). Vol.23 월드푸드·카페디저트 24종은 12월 20일 13:45 KST, Vol.24 생활케어·문화·우주 24종은 13:53 KST에 발송해 네이버 메일함(fulab@naver.com) 수신을 확인했습니다. Vol.25는 개발자·IT·AI 직장인 12종 + 자취·집안일·분리수거 12종 = 24종입니다. 아직 승인된 팩은 없습니다</li>",
        "<li><b>NAVER OGQ Market</b>: <b>Vol.1~25 발송 완료</b>(각 24종 · 누적 600종). Vol.23 월드푸드·카페디저트 24종은 12월 20일 13:45 KST, Vol.24 생활케어·문화·우주 24종은 13:53 KST, Vol.25 개발자·IT·AI 직장인 12종 + 자취·집안일·분리수거 12종 24종은 14:51 KST에 발송해 네이버 메일함(fulab@naver.com) 수신(uid 2114)을 확인했습니다. 아직 승인된 팩은 없습니다</li>",
        "tabs-ko-ogq")
s = rep(s,
        "<li><b>NAVER OGQ Market</b>: <b>Vol.1 to 24 sent · Vol.25 being sent</b> (24 stickers each). Vol.23 World Food &amp; Cafe Dessert was emailed on 20 December 2026 at 13:45 KST and Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST, both received in the store's NAVER mailbox (fulab@naver.com). Vol.25 holds 24 stickers: 12 Developer &amp; IT Office plus 12 Home &amp; Chores. No pack has been approved yet</li>",
        "<li><b>NAVER OGQ Market</b>: <b>Vol.1 to 25 sent</b> (24 stickers each · 600 stickers in all). Vol.23 World Food &amp; Cafe Dessert was emailed on 20 December 2026 at 13:45 KST, Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST and Vol.25 Developer &amp; IT Office plus Home &amp; Chores (24 stickers) at 14:51 KST, all received in the store's NAVER mailbox (fulab@naver.com · uid 2114). No pack has been approved yet</li>",
        "tabs-en-ogq")
wr("_cou_tabs_1220.py", s)

# ------------------------------------------------------------------ _build_cou_stickers_page_1219.py
s = rd("_build_cou_stickers_page_1219.py")
s = rep(s,
        "<li><b>NAVER OGQ Market</b> · volumes 1 to 24 (24 stickers each) have been emailed to the store's NAVER mailbox (the latest are Vol.23 World Food &amp; Cafe Dessert at 13:45 KST and Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST); Vol.25 Developer &amp; Home (24 stickers) is being sent. No pack has been approved yet.</li>",
        "<li><b>NAVER OGQ Market</b> · volumes 1 to 25 (24 stickers each) have been emailed to the store's NAVER mailbox (the latest are Vol.23 World Food &amp; Cafe Dessert at 13:45 KST, Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST and Vol.25 Developer &amp; Home at 14:51 KST, Naver Mail uid 2114). No pack has been approved yet.</li>",
        "builder-ogq")
wr("_build_cou_stickers_page_1219.py", s)

# rebuild cou-stickers.html
import subprocess
r = subprocess.run([sys.executable, os.path.join(D, "_build_cou_stickers_page_1219.py")], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip()[:300])

# regenerate index.html cou-tabs block (section_ko) without touching other band text
p = os.path.join(D, "index.html")
s = io.open(p, encoding="utf-8").read()
START = "<!-- cou-tabs-1220:start -->"
END = "<!-- cou-tabs-1220:end -->"
assert START in s and END in s
a = s.index(START)
b = s.index(END) + len(END)
block = START + "\n" + section_ko() + "\n" + END
s = s[:a] + block + s[b:]
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("index cou-tabs block regenerated")

# ------------------------------------------------------------------ remaining files
for name in ("index.html", "books.html", "en-books.html", "channels.html", "llms.txt", "llms-full.txt"):
    s = rd(name)
    o = s
    s = s.replace("Vol.1~24 발송 완료 · Vol.25 발송 진행 중", "Vol.1~25 발송 완료")
    s = s.replace("Vol.1~24 발송 완료 · Vol.25 진행 중", "Vol.1~25 발송 완료")
    s = s.replace("OGQ는 Vol.1~25 발송 완료입니다.", "OGQ는 Vol.1~25 발송 완료(누적 600종)입니다.")
    s = s.replace("Vol.1 to 24 sent · Vol.25 being sent", "Vol.1 to 25 sent")
    if s != o:
        wr(name, s)
        print("updated", name)

# add uid detail in channels / books / en-books / llms
s = rd("channels.html")
old = "Vol.25는 개발자·IT·AI 직장인 12종 + 자취·집안일·분리수거 12종 = 24종으로 발송 준비 중입니다. 승인된 팩은 아직 없습니다."
new = "Vol.25는 개발자·IT·AI 직장인 12종 + 자취·집안일·분리수거 12종 = 24종으로 12월 20일 14:51 KST에 발송해 INBOX uid 2114 수신을 확인했습니다(누적 600종). 승인된 팩은 아직 없습니다."
if old in s:
    s = s.replace(old, new)
    wr("channels.html", s)
    print("channels ogq detail")

s = rd("books.html")
old = "Vol.25 개발자·IT 12 + 자취·집안일·분리수거 12 = 24종)."
if old in s:
    s = s.replace(old, "Vol.25 개발자·IT 12 + 자취·집안일·분리수거 12 = 24종 · 14:51 KST uid 2114 · 누적 600종).")
    wr("books.html", s)
    print("books ogq detail")

s = rd("en-books.html")
old = "Vol.25 Developer &amp; Home 24 stickers)."
if old in s:
    s = s.replace(old, "Vol.25 Developer &amp; Home 24 stickers, sent 14:51 KST · uid 2114 · 600 stickers in all).")
    wr("en-books.html", s)
    print("en-books ogq detail")

for name in ("llms.txt", "llms-full.txt"):
    s = rd(name)
    o = s
    s = s.replace("OGQ Vol.25 진행 중", "OGQ Vol.25 발송 완료")
    if s != o:
        wr(name, s)
    old = "Vol.25 개발자·IT·AI 직장인 12 + 자취·집안일·분리수거 12 = 24종 · 승인된 팩 0)"
    if old in s:
        s = s.replace(old, "Vol.25 개발자·IT·AI 직장인 12 + 자취·집안일·분리수거 12 = 24종 · 14:51 KST uid 2114 · 누적 600종 · 승인된 팩 0)")
        wr(name, s)
        print(name, "ogq detail")

print("done")
