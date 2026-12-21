# -*- coding: utf-8 -*-
"""2026-12-22 04:40 회차 — 쿠우(COU) Pinterest 4핀(@ome5 · @myeongeuno 게시 완료) 사이트 반영 (멱등).

- ① Color4U 한옥 마당 무료 색칠 페이지  https://www.pinterest.com/pin/286823070015479804/
     보드 Korean Learning & Coloring Books → color4u.co/panda-coloring-pages/cou-sweeps-the-hanok-courtyard UTM
- ② SORRY99 (NOvfi)  https://www.pinterest.com/pin/286823070015479820/
     보드 Cou Panda Digital Stickers → payhip.com/b/NOvfi UTM · SORRY99 = $0.99
- ③ SLEEP99 (IKUr2)  https://www.pinterest.com/pin/286823070015479843/
     보드 Cou Panda Digital Stickers → payhip.com/b/IKUr2 UTM · SLEEP99 = $0.99
- ④ MEGA399 (Gumroad 대체 링크 pin_mega399_gumroad)  https://www.pinterest.com/pin/286823070015479879/
     보드 Cou Panda Digital Stickers → gomgomhimusic.gumroad.com/l/cou-panda-all-in-one-mega-bundle UTM · MEGA399 = $3.99

- channels.html #sab-1221-pm: Pinterest 13핀 행 뒤에 4핀 행 추가 + h2 제목에 4핀 표기
- llms.txt: Pinterest 13핀 줄 뒤에 4핀 줄 추가
- llms-full.txt: 끝에 2026-12-22 (1) 절 추가
- sitemap.xml: channels.html lastmod 2026-12-22 확인만 (이미 12-22)
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
MARK = "286823070015479804"


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


# ------------------------------------------------------------------ channels.html
ch = read("channels.html")
if MARK not in ch:
    lines = ch.split("\n")
    idx = None
    for i, l in enumerate(lines):
        if l.startswith('<tr><td>Pinterest <span class="mono">@myeongeuno</span> 13핀'):
            idx = i
            break
    assert idx is not None, "channels.html: 13핀 행 anchor 없음"
    row = (
        '<tr><td>Pinterest <span class="mono">@myeongeuno</span> 쿠우(COU) 4핀 '
        '(2026-12-22 오전 @ome5 게시 완료 · 0원 지출 · AI modified ON · 이쪽 비로그인 curl 2026-12-22 전부 <b>200</b>) — '
        '<a href="https://www.pinterest.com/pin/286823070015479804/" target="_blank" rel="noopener">479804 Color4U 한옥 마당 무료 색칠</a> · '
        '<a href="https://www.pinterest.com/pin/286823070015479820/" target="_blank" rel="noopener">479820 SORRY99 NOvfi</a> · '
        '<a href="https://www.pinterest.com/pin/286823070015479843/" target="_blank" rel="noopener">479843 SLEEP99 IKUr2</a> · '
        '<a href="https://www.pinterest.com/pin/286823070015479879/" target="_blank" rel="noopener">479879 MEGA399 Gumroad</a></td>'
        '<td>핀 제목·연결지(핀 페이지 원문 실측 · 보드): '
        '479804 「Free COU panda coloring page: sweeping the hanok courtyard (printable PDF)」 → color4u.co/panda-coloring-pages/cou-sweeps-the-hanok-courtyard UTM(pin_color4u_hanok) · 보드 Korean Learning &amp; Coloring Books · '
        '479820 「Cou Sprout: Sorry &amp; Apology digital sticker pack · 16 PNG · code SORRY99 = $0.99」 → payhip.com/b/NOvfi UTM(pin_sorry99) · 보드 Cou Panda Digital Stickers · '
        '479843 「Cou Sprout: Healing Deep Sleep &amp; Mindfulness sticker pack · 16 PNG · SLEEP99 = $0.99」 → payhip.com/b/IKUr2 UTM(pin_sleep99) · 같은 보드 · '
        '479879 「Cou Panda All-in-One Mega Bundle: 2027 digital planner + coloring sampler + 3 sticker packs ($3.99)」 → gomgomhimusic.gumroad.com/l/cou-panda-all-in-one-mega-bundle UTM(pin_mega399_gumroad · Gumroad 대체 링크) · 같은 보드</td></tr>'
    )
    lines.insert(idx + 1, row)
    ch = "\n".join(lines)

old_h2 = "note.com 제10~12기사 · dev.to 3편 · Pinterest 13핀 · 크몽 #910599 보강"
new_h2 = "note.com 제10~12기사 · dev.to 3편 · Pinterest 13핀 · 쿠우 Pinterest 4핀(12-22 @ome5 게시) · 크몽 #910599 보강"
if old_h2 in ch:
    assert ch.count(old_h2) == 1
    ch = ch.replace(old_h2, new_h2, 1)
write("channels.html", ch)

# ------------------------------------------------------------------ llms.txt
lt = read("llms.txt")
if MARK not in lt:
    anchor = "- **Pinterest @myeongeuno 13핀** (2026-12-21 13:05~22:39 · 이쪽 curl 전부 HTTP 200) — 286823070015467447"
    pos = lt.find(anchor)
    assert pos != -1, "llms.txt: 13핀 anchor 없음"
    eol = lt.find("\n", pos)
    if eol == -1:
        eol = len(lt)
    bullet = (
        "\n- **Pinterest @myeongeuno 쿠우(COU) 4핀** (2026-12-22 오전 @ome5 게시 완료 · 0원 지출 · AI modified ON · 이쪽 비로그인 curl 2026-12-22 전부 HTTP 200) — "
        "286823070015479804(Color4U 한옥 마당 무료 색칠 「Free COU panda coloring page: sweeping the hanok courtyard (printable PDF)」 → color4u.co/panda-coloring-pages/cou-sweeps-the-hanok-courtyard UTM · 보드 Korean Learning & Coloring Books) · "
        "286823070015479820(새싹 쿠우 Sorry & Apology 16종 SORRY99 → payhip.com/b/NOvfi UTM · $0.99 · 보드 Cou Panda Digital Stickers) · "
        "286823070015479843(새싹 쿠우 Healing, Deep Sleep & Mindfulness 16종 SLEEP99 → payhip.com/b/IKUr2 UTM · $0.99 · 같은 보드) · "
        "286823070015479879(쿠우 올인원 메가 번들 MEGA399 → Gumroad gomgomhimusic.gumroad.com/l/cou-panda-all-in-one-mega-bundle UTM pin_mega399_gumroad · $3.99 · 같은 보드)"
    )
    lt = lt[:eol] + bullet + lt[eol:]
    write("llms.txt", lt)

# ------------------------------------------------------------------ llms-full.txt
lf = read("llms-full.txt")
if MARK not in lf:
    sec = (
        "\n\n### 2026-12-22 (1) · 쿠우(COU) Pinterest 4핀(@ome5 게시 완료 · @myeongeuno · 0원 · AI modified ON)\n\n"
        "- **① Color4U 한옥 마당 무료 색칠 페이지** https://www.pinterest.com/pin/286823070015479804/ — 보드 Korean Learning & Coloring Books · 「Free COU panda coloring page: sweeping the hanok courtyard (printable PDF)」 → https://color4u.co/panda-coloring-pages/cou-sweeps-the-hanok-courtyard?utm_source=pinterest&utm_medium=pin&utm_campaign=cou_panda_1222&utm_content=pin_color4u_hanok\n"
        "- **② SORRY99** https://www.pinterest.com/pin/286823070015479820/ — 보드 Cou Panda Digital Stickers · 「Cou Sprout: Sorry & Apology digital sticker pack · 16 PNG · code SORRY99 = $0.99」 → https://payhip.com/b/NOvfi?utm_source=pinterest&utm_medium=pin&utm_campaign=cou_panda_1222&utm_content=pin_sorry99 · 16종 · $0.99\n"
        "- **③ SLEEP99** https://www.pinterest.com/pin/286823070015479843/ — 보드 Cou Panda Digital Stickers · 「Cou Sprout: Healing Deep Sleep & Mindfulness sticker pack · 16 PNG · SLEEP99 = $0.99」 → https://payhip.com/b/IKUr2?utm_source=pinterest&utm_medium=pin&utm_campaign=cou_panda_1222&utm_content=pin_sleep99 · 16종 · $0.99\n"
        "- **④ MEGA399** https://www.pinterest.com/pin/286823070015479879/ — 보드 Cou Panda Digital Stickers · 「Cou Panda All-in-One Mega Bundle: 2027 digital planner + coloring sampler + 3 sticker packs ($3.99)」 → Gumroad 대체 링크 https://gomgomhimusic.gumroad.com/l/cou-panda-all-in-one-mega-bundle?utm_source=pinterest&utm_medium=pin&utm_campaign=cou_panda_1222&utm_content=pin_mega399_gumroad · 2027 플래너 56쪽 + 색칠·한글 샘플러 + 스티커 3팩 · $3.99\n"
        "- **검증** — 4핀 모두 이쪽 비로그인 curl HTTP 200(2026-12-22 · 각 1.38~1.41MB) · 핀 페이지 원문 실측(제목·보드·연결지 확인) · channels.html#sab-1221-pm · llms.txt · llms-full.txt · sitemap.xml(lastmod 2026-12-22, channels.html) 반영\n"
    )
    lf = lf.rstrip("\n") + sec
    write("llms-full.txt", lf)

# ------------------------------------------------------------------ sitemap.xml
sm = read("sitemap.xml")
m = re.search(r'<loc>https://newlife0214509-ome\.github\.io/channels\.html</loc><lastmod>([^<]+)</lastmod>', sm)
print("sitemap channels.html lastmod:", m.group(1) if m else None)
if m and m.group(1) != "2026-12-22":
    sm = sm.replace(m.group(0), m.group(0).replace(m.group(1), "2026-12-22"), 1)
    write("sitemap.xml", sm)

print("patched: channels.html, llms.txt, llms-full.txt, sitemap.xml")
