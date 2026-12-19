# -*- coding: utf-8 -*-
"""2026-12-19 (steering 2) — 신규 라이브 5건 반영 + 정지된 fixurepair Substack 링크 제거 (멱등)."""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}
warn = []

LS_KIT = "https://listedstartups.com/products/used-iphone-field-kit"
LS_ENG = "https://listedstartups.com/products/iphone-repair-engineering"
DEVTO2 = "https://dev.to/fixucheonan/31-clicks-in-24-hours-what-tagging-every-outbound-link-at-a-one-person-shop-measured-2g3i"
PIN_EN = "https://www.pinterest.com/pin/286823070015427924/"
PIN_KO = "https://www.pinterest.com/pin/286823070015427936/"


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)


def rep(name, pairs):
    s = read(name)
    n = 0
    for old, new in pairs:
        c = s.count(old)
        if c == 0:
            continue
        s = s.replace(old, new)
        n += c
    if n:
        write(name, s)
        changed[name] = changed.get(name, 0) + n


# ---------- A. 신규 라이브 5건 → channels.html
CH_ANCHOR = "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>"
ROWS = (
    '<tr><td><a href="%s" target="_blank" rel="noopener">Listed Startups — Used iPhone Field Kit</a></td>'
    '<td>2026-12-19 신규 라이브 · 이쪽 비로그인 curl <b>200 · 12,618B</b> — 「Used iPhone Field Kit · Product · Listed Startups」(62-page PDF US$13, Kindle US$4.99)</td></tr>\n'
    '<tr><td><a href="%s" target="_blank" rel="noopener">Listed Startups — iPhone Repair Engineering</a></td>'
    '<td>2026-12-19 신규 라이브 · 이쪽 비로그인 curl <b>200 · 13,114B</b> — 「iPhone Repair Engineering · Product · Listed Startups」(6 parts 25 chapters, Kindle $8.99)</td></tr>\n'
    '<tr><td><a href="%s" target="_blank" rel="noopener">DEV Community (fixucheonan) — 「31 clicks in 24 hours: what tagging every outbound link at a one-person shop measured」</a></td>'
    '<td>2026-12-19 라이브 · 이쪽 비로그인 curl <b>200 · 82,771B</b> — 아웃바운드 링크 UTM 태깅 24시간 측정 글(@fixucheonan 계정)</td></tr>\n'
    '<tr><td>Pinterest — Color4U 핀 2개 (EN · KO)</td>'
    '<td><a href="%s" target="_blank" rel="noopener">pin/286823070015427924 (Color4U EN)</a> · <a href="%s" target="_blank" rel="noopener">pin/286823070015427936 (Color4U KO)</a> — 2026-12-19 라이브 · 이쪽 curl 200</td></tr>\n'
) % (LS_KIT, LS_ENG, DEVTO2, PIN_EN, PIN_KO)

s = read("channels.html")
if LS_KIT in s:
    print("channels.html: new rows already present")
else:
    assert s.count(CH_ANCHOR) == 1, s.count(CH_ANCHOR)
    s = s.replace(CH_ANCHOR, ROWS + CH_ANCHOR)
    write("channels.html", s)
    changed["channels.html"] = changed.get("channels.html", 0) + 1

# ---------- B. fixurepair Substack(정지 404) 링크 제거
rep("index.html", [('"https://fixurepair.substack.com/p/f0d",', "")])
rep("channels.html", [
    ('"https://fixurepair.substack.com/p/f0d",', ""),
    ('<tr><td><a href="https://fixurepair.substack.com/p/f0d" target="_blank" rel="noopener">Substack</a></td><td>아이폰 침수 대응 순서</td></tr>',
     '<tr><td>Substack — fixurepair.substack.com (일시 중단)</td><td>2026-12-19 계정 정지(404) 확인·이의신청 검토 중이라 링크 제거 — 아이폰 침수 대응 순서 글 접근 불가</td></tr>'),
])
rep("llms.txt", [
    ("- [Substack 공개 글(아이폰 침수 대응)](https://fixurepair.substack.com/p/f0d)",
     "- Substack(fixurepair.substack.com) — 2026-12-19 계정 정지(404) 확인·이의신청 검토 중이라 링크를 제거했습니다(일시 중단)."),
])
rep("llms-full.txt", [
    ("- Substack 공개 글: https://fixurepair.substack.com/p/f0d",
     "- Substack(fixurepair.substack.com) — 2026-12-19 계정 정지(404) 확인·이의신청 검토 중, 일시 중단(링크 제거)."),
])
rep("_build.py", [
    ('    "substack": "https://fixurepair.substack.com/p/f0d",\n',
     '    # 2026-12-19: fixurepair.substack.com 계정 정지(404)·이의신청 검토 중 → sameAs 제외\n'),
])

# ---------- C. llms.txt / llms-full.txt 신규 라이브 5건
LLMS_LINE = (
    "- 2026-12-19 (2) — **신규 라이브 5건**: ① Listed Startups 「Used iPhone Field Kit」 " + LS_KIT + " (curl 200) · 「iPhone Repair Engineering」 " + LS_ENG + " (curl 200) "
    "② DEV Community @fixucheonan 「31 clicks in 24 hours: what tagging every outbound link at a one-person shop measured」 " + DEVTO2 + " (curl 200, 82,771B) "
    "③ Pinterest Color4U 핀 2개 — EN " + PIN_EN + " · KO " + PIN_KO + ". "
    "**Substack(fixurepair.substack.com)은 2026-12-19 계정 정지(404) 확인·이의신청 검토 중**이라 사이트·llms 문서에서 링크를 제거하고 일시 중단으로 표기했습니다."
)

s = read("llms.txt")
if "신규 라이브 5건" not in s:
    anchor = "\nAgentWebMap verification:"
    assert anchor in s
    s = s.replace(anchor, "\n" + LLMS_LINE + "\n" + anchor, 1)
    write("llms.txt", s)
    changed["llms.txt"] = changed.get("llms.txt", 0) + 1

LBF_LINE = (
    "\n\n### 2026-12-19 (2) — 신규 라이브 5건 + 정지된 Substack 링크 제거\n\n"
    "① Listed Startups 「Used iPhone Field Kit」 " + LS_KIT + " · 「iPhone Repair Engineering」 " + LS_ENG + " (비로그인 curl 200). "
    "② DEV Community @fixucheonan 「31 clicks in 24 hours: what tagging every outbound link at a one-person shop measured」 " + DEVTO2 + " (curl 200). "
    "③ Pinterest Color4U 핀 2개 — EN " + PIN_EN + " · KO " + PIN_KO + ". "
    "**Substack(fixurepair.substack.com)은 2026-12-19 계정 정지(404) 확인·이의신청 검토 중**이라 사이트·llms 문서에서 링크를 제거하고 일시 중단으로 표기했습니다."
)
s = read("llms-full.txt")
if "신규 라이브 5건 + 정지된 Substack" not in s:
    s = s.rstrip("\n") + LBF_LINE + "\n"
    write("llms-full.txt", s)
    changed["llms-full.txt"] = changed.get("llms-full.txt", 0) + 1

print("changed:", changed)
print("warn:", warn)
