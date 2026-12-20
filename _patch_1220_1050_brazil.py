# -*- coding: utf-8 -*-
"""2026-12-20 10:50 — 브라질 16종(NY9OP · BRAZIL99)을 이미 반영된 12-20 오전 섹션에 추가(멱등)."""
import io, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


PH = "NY9OP"
CODE = "BRAZIL99"
KO_NAME = "쿠우 브라질 카니발·삼바·축구 16종 (Cou Panda Brazil Carnival &amp; Football Edition)"
KO_ITEMS = ("카니발 깃털 머리장식 · 삼바 댄스 · 마라카스 · 축구 드리블 · 골 세리머니 · 황금 트로피 · 초록·노랑 응원 스카프 · "
            "코파카바나 해변 · 아사이 볼 · 빵 드 케이주 · 마코 앵무 인형 · 왕부리 새 인형 · 이과수 폭포 · 브라질 커피 · "
            "따뜻한 포옹 · 응원 반응 · 투명 PNG 1024×1024 (아이보리 다이컷 테두리) + 흰 테두리 채팅 512 (PNG 32장)")
EN_NAME = "Cou Panda Brazil Carnival and Football Edition Digital Sticker Pack: 16 Kawaii PNGs"
EN_ITEMS = ("Rio carnival feather headdress · samba dance · maracas · football dribble · goal celebration · golden trophy · "
            "green and yellow supporter scarf · Copacabana beach · acai bowl · Brazilian cheese bread pao de queijo · "
            "macaw plush · toucan plush · Iguazu Falls · Brazilian coffee · warm heart hug · cheer reaction · "
            "transparent PNG 1024×1024 with ivory-white die-cut border + white-border chat 512 (32 PNG files)")

# ------------------------------------------------ channels.html
s = read("channels.html")
if PH not in s:
    old = "Payhip 쿠우 스티커팩 10종 · built.indie 픽스유 제품 페이지"
    assert s.count(old) == 1
    s = s.replace(old, "Payhip 쿠우 스티커팩 11종 · built.indie 픽스유 제품 페이지", 1)
    row = (
        '<tr><td><a href="https://payhip.com/b/NY9OP" target="_blank" rel="noopener">Payhip · ' + KO_NAME + ' (NY9OP)</a></td>'
        '<td>2026-12-20 라이브 · 이쪽 reader 실측 10:50 KST <b>200</b> · 정가 <b>US$2.99</b> · 런칭 코드 <b>BRAZIL99</b> → <b>US$0.99</b> '
        '(US$2 할인 · 선착순 100명) · ' + KO_ITEMS + ' · 공식 사이트: '
        '<a href="/cou-stickers.html#cou">cou-stickers.html</a> · <a href="/#cou">index.html#cou</a></td></tr>\n'
    )
    m = re.search(r'<tr><td><a href="https://payhip\.com/b/pt5v9".*?</tr>\n', s, re.S)
    assert m, "pt5v9 row"
    s = s[:m.end()] + row + s[m.end():]
    write("channels.html", s)
    changed["channels.html"] = 1

# ------------------------------------------------ books.html
s = read("books.html")
if "payhip.com/b/NY9OP" not in s:
    reps = [
        ("쿠우 디지털 스티커팩 2026-12-20 신규 10종 · Payhip 라이브", "쿠우 디지털 스티커팩 2026-12-20 신규 11종 · Payhip 라이브"),
        ("12월 20일 Payhip에 새로 라이브된 쿠우(COU Panda) 16종 스티커팩 10종입니다.", "12월 20일 Payhip에 새로 라이브된 쿠우(COU Panda) 16종 스티커팩 11종입니다."),
        ("인도네시아 라마단·발리·한류 1종입니다.", "인도네시아 라마단·발리·한류와 브라질 카니발·삼바·축구 2종입니다."),
        ("전체 22팩은", "전체 23팩은"),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b, 1)
    row = (
        '      <tr><td><strong>' + KO_NAME + '</strong></td><td>' + KO_ITEMS + '</td>'
        '<td>US$2.99 · 코드 <b>' + CODE + '</b> → <b>US$0.99</b> (선착순 100명)</td>'
        '<td><a href="https://payhip.com/b/NY9OP?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_sticker_packs_1220&amp;utm_content=books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
    )
    m = re.search(r'      <tr><td><strong>[^<]*Indonesia.*?</tr>\n', s, re.S)
    assert m, "books indo row"
    s = s[:m.end()] + row + s[m.end():]
    write("books.html", s)
    changed["books.html"] = 1

# ------------------------------------------------ en-books.html
s = read("en-books.html")
if "payhip.com/b/NY9OP" not in s:
    reps = [
        ("COU Panda digital sticker packs: ten new editions live on Payhip (20 December 2026)", "COU Panda digital sticker packs: eleven new editions live on Payhip (20 December 2026)"),
        ("Ten new 16-sticker COU Panda packs went live on Payhip on 20 December 2026:", "Eleven new 16-sticker COU Panda packs went live on Payhip on 20 December 2026:"),
        ("and Indonesia Ramadan &amp; Bali Hallyu. List price US$2.99;", "Indonesia Ramadan &amp; Bali Hallyu and Brazil Carnival &amp; Football. List price US$2.99;"),
        ("All 22 packs are on the", "All 23 packs are on the"),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b, 1)
    row = (
        '      <tr><td><strong>' + EN_NAME + '</strong></td><td>' + EN_ITEMS + '</td>'
        '<td>US$2.99 · code <b>' + CODE + '</b> → <b>US$0.99</b> (first 100 orders)</td>'
        '<td><a href="https://payhip.com/b/NY9OP?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_sticker_packs_1220&amp;utm_content=en-books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
    )
    m = re.search(r'      <tr><td><strong>Cou Panda Indonesia.*?</tr>\n', s, re.S)
    assert m, "en-books indo row"
    s = s[:m.end()] + row + s[m.end():]
    write("en-books.html", s)
    changed["en-books.html"] = 1

# ------------------------------------------------ llms.txt
s = read("llms.txt")
if "payhip.com/b/NY9OP" not in s:
    reps = [
        ("## 2026-12-20 (2) 오전 신규 라이브: Payhip 쿠우 스티커팩 10종", "## 2026-12-20 (2) 오전 신규 라이브: Payhip 쿠우 스티커팩 11종"),
        ("- **Payhip 쿠우 스티커팩 10종 라이브", "- **Payhip 쿠우 스티커팩 11종 라이브"),
        ("- 2026-12-20 (3) · **12-20 오전 신규 라이브(이쪽 reader·브라우저 실측 10:34~10:40 KST)**: Payhip 쿠우 스티커팩 10종 —",
         "- 2026-12-20 (3) · **12-20 오전 신규 라이브(이쪽 reader·브라우저 실측 10:34~10:50 KST)**: Payhip 쿠우 스티커팩 11종 —"),
        ("인도네시아 https://payhip.com/b/pt5v9 (INDO99) — 전부 정가 US$2.99", "인도네시아 https://payhip.com/b/pt5v9 (INDO99) · 브라질 https://payhip.com/b/NY9OP (BRAZIL99) — 전부 정가 US$2.99"),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b, 1)
    line = ("- Payhip https://payhip.com/b/NY9OP · " + EN_NAME + " · US$2.99 · 런칭 코드 BRAZIL99 → US$0.99 (선착순 100명) · 이쪽 reader 10:50 KST 200 · " + EN_ITEMS + "\n")
    m = re.search(r'- Payhip https://payhip\.com/b/pt5v9[^\n]*\n', s)
    assert m
    s = s[:m.end()] + line + s[m.end():]
    write("llms.txt", s)
    changed["llms.txt"] = 1

# ------------------------------------------------ llms-full.txt
s = read("llms-full.txt")
if "payhip.com/b/NY9OP" not in s:
    reps = [
        ("### 2026-12-20 (2) · 12-20 오전 신규 라이브: Payhip 쿠우 스티커팩 10종", "### 2026-12-20 (2) · 12-20 오전 신규 라이브: Payhip 쿠우 스티커팩 11종"),
        ("**1. Payhip 쿠우 스티커팩 10종 (정가 US$2.99", "**1. Payhip 쿠우 스티커팩 11종 (정가 US$2.99"),
        ("새싹 365(SPROUT365) · 인도네시아 라마단·발리·한류(INDO99)\n", "새싹 365(SPROUT365) · 인도네시아 라마단·발리·한류(INDO99) · 브라질 카니발·삼바·축구(BRAZIL99)\n"),
        ("cou-stickers.html#cou (22팩 · 탭 섹션 · #cou-pins-1220-1000)", "cou-stickers.html#cou (23팩 · 탭 섹션 · #cou-pins-1220-1000)"),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b, 1)
    line = ("- https://payhip.com/b/NY9OP · " + EN_NAME + " · US$2.99 · 런칭 코드 BRAZIL99 → US$0.99 (US$2 할인 · 선착순 100명) · 이쪽 reader 10:50 KST 200 · " + EN_ITEMS + "\n")
    m = re.search(r'- https://payhip\.com/b/pt5v9[^\n]*\n', s)
    assert m
    s = s[:m.end()] + line + s[m.end():]
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1

print("changed:", changed)
