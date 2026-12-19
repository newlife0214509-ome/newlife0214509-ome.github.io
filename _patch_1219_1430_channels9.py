# -*- coding: utf-8 -*-
"""2026-12-19 14:22 @ome5 보고 — 신규 홍보 9건(핀터레스트 7핀 · note.com 제5기사 · dev.to 신규 글) 반영 (멱등).

- channels.html: 표에 3행 추가(핀 7개 묶음 1행 + note.com 1행 + dev.to 1행)
- en-books.html / books.html: #cou-sticker-packs 섹션 끝에 「핀·소개 글」 문단 추가
- llms.txt: - 2026-12-19 (6) 1줄
- llms-full.txt: ### 2026-12-19 (6) 절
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


PINS = (
    ("286823070015431527", "크리스마스 XMAS99", "JUiy1"),
    ("286823070015431543", "오쇼가쓰 NEWYEAR99", "HMI8Q"),
    ("286823070015431547", "봄·벚꽃 SPRING99", "3a7Uf"),
    ("286823070015431554", "여름·바다 SUMMER99", "A6spm"),
    ("286823070015431566", "가을·단풍 AUTUMN99", "QIR8P"),
    ("286823070015431572", "겨울·온천 WINTER99", "AptBj"),
    ("286823070015431587", "회사생활 OFFICE99", "4Mu39"),
)
BOARD = "https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/"
NOTE5 = "https://note.com/gomgomhi/n/n163eea645402"
DEV5 = "https://dev.to/gomgomhi/building-a-goodnotes-sticker-pack-transparent-png-matte-cleanup-and-a-099-launch-jhn"

# ---------------- channels.html ----------------
pin_links = " · ".join(
    '<a href="https://www.pinterest.com/pin/%s/" target="_blank" rel="noopener">%s → payhip.com/b/%s</a>' % (pid, label, code)
    for pid, label, code in PINS
)

ROWS = (
    '<tr><td>Pinterest <span class="mono">@myeongeuno</span> 신규 보드 '
    '<a href="%s" target="_blank" rel="noopener">「Cou Panda Digital Stickers」</a> 7핀 '
    '(2026-12-19 14:22 @ome5 보고 · 이쪽 비로그인 curl <b>200</b>, 각 1,357,555~1,381,790B · 핀→Payhip 직결) — %s</td>'
    '<td>각 핀 페이지 원문에서 링크(<span class="mono">payhip.com/b/…</span>)·런칭 코드 문구·보드 URL을 확인했습니다'
    '(핀 페이지 제목 「Pin on Cou Panda Digital Stickers」, 핀 생성 2026-12-19 05:02~05:07 UTC = 14:02~14:07 KST). '
    '핀 설명: Regular $2.99 → 코드 입력 시 $0.99. 보드 <a href="%s" target="_blank" rel="noopener">pinterest.com/myeongeuno/cou-panda-digital-stickers</a> (200 · 1,409,851B)</td></tr>\n'
    '<tr><td><a href="%s" target="_blank" rel="noopener">note.com 제5기사 — 頭に若葉のパンダ「クウ」がかわいい。GoodNotesで使えるパステルデジタルステッカー7種｜ゴムゴムヒ（オ・ミョンウン）</a></td>'
    '<td>2026-12-19 14:16 발행 · 14:22 @ome5 보고 · 이쪽 비로그인 curl <b>200 · 224,111B</b> — 일본어로 쿠우 디지털 스티커 7종(크리스마스·오쇼가쓰·봄·여름·가을·겨울·회사생활)을 Payhip 링크·런칭 코드와 함께 소개</td></tr>\n'
    '<tr><td><a href="%s" target="_blank" rel="noopener">DEV Community (gomgomhi) — 「Building a GoodNotes sticker pack: transparent PNG matte cleanup and a $0.99 launch」</a></td>'
    '<td>2026-12-19 14:20 발행(05:20 UTC) · 14:22 @ome5 보고 · 이쪽 curl <b>200 · 87,418B</b> — 태그 design · productivity · showdev · tutorial</td></tr>\n'
) % (BOARD, pin_links, BOARD, NOTE5, DEV5)

s = read("channels.html")
if "286823070015431527" not in s:
    anchor = "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, ROWS + anchor, 1)
    write("channels.html", s)
    changed["channels.html"] = 1
else:
    warn.append("channels already has 9")

# ---------------- en-books.html / books.html ----------------
EN_LINE = (
    '  <p id="cou-sticker-links-1219" style="margin:10px 0 0;font-size:14.5px;line-height:1.7;color:#374151"><b>Pins and write-ups (19 December 2026)</b> — '
    'the Pinterest board <a href="%s" target="_blank" rel="noopener">“Cou Panda Digital Stickers”</a> (@myeongeuno) holds seven pins, each linking straight to its Payhip page: '
    '<a href="https://www.pinterest.com/pin/286823070015431527/" target="_blank" rel="noopener">Christmas (XMAS99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431543/" target="_blank" rel="noopener">Oshogatsu (NEWYEAR99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431547/" target="_blank" rel="noopener">Spring (SPRING99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431554/" target="_blank" rel="noopener">Summer (SUMMER99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431566/" target="_blank" rel="noopener">Autumn (AUTUMN99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431572/" target="_blank" rel="noopener">Winter (WINTER99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431587/" target="_blank" rel="noopener">Office (OFFICE99)</a>. '
    'A Japanese walkthrough of the seven 16-sticker packs is on <a href="%s" target="_blank" rel="noopener">note.com</a>, '
    'and the build notes are on <a href="%s" target="_blank" rel="noopener">dev.to</a> — “Building a GoodNotes sticker pack: transparent PNG matte cleanup and a $0.99 launch”.</p>\n'
) % (BOARD, NOTE5, DEV5)

KO_LINE = (
    '  <p id="cou-sticker-links-1219" style="margin:10px 0 0;font-size:14.5px;line-height:1.7;color:#374151"><b>핀·소개 글 (2026-12-19)</b> — '
    'Pinterest 보드 <a href="%s" target="_blank" rel="noopener">「Cou Panda Digital Stickers」</a>(@myeongeuno)에 7핀을 올렸고, 각 핀은 해당 Payhip 페이지로 바로 연결됩니다: '
    '<a href="https://www.pinterest.com/pin/286823070015431527/" target="_blank" rel="noopener">크리스마스 (XMAS99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431543/" target="_blank" rel="noopener">오쇼가쓰 (NEWYEAR99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431547/" target="_blank" rel="noopener">봄 (SPRING99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431554/" target="_blank" rel="noopener">여름 (SUMMER99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431566/" target="_blank" rel="noopener">가을 (AUTUMN99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431572/" target="_blank" rel="noopener">겨울 (WINTER99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015431587/" target="_blank" rel="noopener">회사생활 (OFFICE99)</a>. '
    '16종 팩 7종은 일본어 <a href="%s" target="_blank" rel="noopener">note.com 기사</a>에서도 소개했고, '
    '제작기는 <a href="%s" target="_blank" rel="noopener">dev.to</a> 「Building a GoodNotes sticker pack: transparent PNG matte cleanup and a $0.99 launch」에 올렸습니다.</p>\n'
) % (BOARD, NOTE5, DEV5)

for fname, line, anchor_note in (
    ("en-books.html", EN_LINE, "</p>\n\n  <h2>Stores</h2>"),
    ("books.html", KO_LINE, "</p>\n\n  <h2>판매처 한눈에</h2>"),
):
    t = read(fname)
    if "cou-sticker-links-1219" not in t:
        assert t.count(anchor_note) == 1, (fname, t.count(anchor_note))
        t = t.replace(anchor_note, "</p>\n" + line + "\n  <h2>" + ("Stores" if fname == "en-books.html" else "판매처 한눈에") + "</h2>", 1)
        write(fname, t)
        changed[fname] = 1
    else:
        warn.append(fname + " already")

# ---------------- llms.txt ----------------
LLMS_LINE = (
    "- 2026-12-19 (6) — **신규 홍보 9건(@ome5 14:22 보고 · 이쪽 비로그인 curl 200 재확인)**: "
    "① Pinterest @myeongeuno 신규 보드 「Cou Panda Digital Stickers」 7핀 — 각 핀→Payhip 직결: "
    "크리스마스 XMAS99 https://www.pinterest.com/pin/286823070015431527/ (payhip.com/b/JUiy1) · "
    "오쇼가쓰 NEWYEAR99 https://www.pinterest.com/pin/286823070015431543/ (payhip.com/b/HMI8Q) · "
    "봄·벚꽃 SPRING99 https://www.pinterest.com/pin/286823070015431547/ (payhip.com/b/3a7Uf) · "
    "여름·바다 SUMMER99 https://www.pinterest.com/pin/286823070015431554/ (payhip.com/b/A6spm) · "
    "가을·단풍 AUTUMN99 https://www.pinterest.com/pin/286823070015431566/ (payhip.com/b/QIR8P) · "
    "겨울·온천 WINTER99 https://www.pinterest.com/pin/286823070015431572/ (payhip.com/b/AptBj) · "
    "회사생활 OFFICE99 https://www.pinterest.com/pin/286823070015431587/ (payhip.com/b/4Mu39) · "
    "보드 https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/ "
    "② note.com 제5기사(14:16 발행, 일본어) 「頭に若葉のパンダ「クウ」がかわいい。GoodNotesで使えるパステルデジタルステッカー7種｜ゴムゴムヒ（オ・ミョンウン）」 https://note.com/gomgomhi/n/n163eea645402 (224,111B · 스티커 7종 소개) "
    "③ dev.to (gomgomhi) 「Building a GoodNotes sticker pack: transparent PNG matte cleanup and a $0.99 launch」 https://dev.to/gomgomhi/building-a-goodnotes-sticker-pack-transparent-png-matte-cleanup-and-a-099-launch-jhn (87,418B · 14:20 발행 · design·productivity·showdev·tutorial)"
)

LT = read("llms.txt")
if "2026-12-19 (6)" not in LT:
    anchor = "\nAgentWebMap verification:"
    assert anchor in LT
    LT = LT.replace(anchor, "\n" + LLMS_LINE + "\n" + anchor, 1)
    write("llms.txt", LT)
    changed["llms.txt"] = 1
else:
    warn.append("llms already has 6")

# ---------------- llms-full.txt ----------------
LLMSFULL = (
    "\n\n### 2026-12-19 (6) — 신규 홍보 9건: Pinterest 스티커 보드 7핀 · note.com 제5기사 · dev.to 신규 글\n\n"
    "@ome5가 2026-12-19 14:22에 보고한 신규 홍보 9건을 이쪽 비로그인 curl로 전부 200 확인해 channels.html·en-books.html·books.html·llms.txt에 반영했습니다. "
    "① **Pinterest @myeongeuno 신규 보드 「Cou Panda Digital Stickers」** — 쿠우 디지털 스티커팩 7종을 각각 Payhip 페이지로 직결한 핀: "
    "크리스마스(XMAS99 → payhip.com/b/JUiy1) https://www.pinterest.com/pin/286823070015431527/ (200 · 1,356,969B) · "
    "오쇼가쓰(NEWYEAR99 → payhip.com/b/HMI8Q) https://www.pinterest.com/pin/286823070015431543/ (200 · 1,381,790B) · "
    "봄·벚꽃(SPRING99 → payhip.com/b/3a7Uf) https://www.pinterest.com/pin/286823070015431547/ (200 · 1,357,602B) · "
    "여름·바다(SUMMER99 → payhip.com/b/A6spm) https://www.pinterest.com/pin/286823070015431554/ (200 · 1,357,555B) · "
    "가을·단풍(AUTUMN99 → payhip.com/b/QIR8P) https://www.pinterest.com/pin/286823070015431566/ (200 · 1,365,918B) · "
    "겨울·온천(WINTER99 → payhip.com/b/AptBj) https://www.pinterest.com/pin/286823070015431572/ (200 · 1,357,826B) · "
    "회사생활(OFFICE99 → payhip.com/b/4Mu39) https://www.pinterest.com/pin/286823070015431587/ (200 · 1,357,667B). "
    "보드 https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/ (200 · 1,409,851B). 각 핀 설명은 Regular $2.99 → 코드 입력 시 $0.99. "
    "② **note.com 제5기사**(2026-12-19 14:16 발행, 일본어) 「頭に若葉のパンダ「クウ」がかわいい。GoodNotesで使えるパステルデジタルステッカー7種｜ゴムゴムヒ（オ・ミョンウン）」 https://note.com/gomgomhi/n/n163eea645402 (200 · 224,111B) — 16종 스티커 7종(크리스마스·오쇼가쓰·봄·여름·가을·겨울·회사생활)을 Payhip 링크·런칭 코드와 함께 소개. "
    "③ **dev.to (gomgomhi)** 「Building a GoodNotes sticker pack: transparent PNG matte cleanup and a $0.99 launch」 https://dev.to/gomgomhi/building-a-goodnotes-sticker-pack-transparent-png-matte-cleanup-and-a-099-launch-jhn (200 · 87,418B · 14:20 발행 · 태그 design·productivity·showdev·tutorial)."
)

LF = read("llms-full.txt")
if "2026-12-19 (6)" not in LF:
    LF = LF.rstrip("\n") + LLMSFULL + "\n"
    write("llms-full.txt", LF)
    changed["llms-full.txt"] = 1
else:
    warn.append("llms-full already has 6")

print("changed:", changed)
print("warn:", warn)
