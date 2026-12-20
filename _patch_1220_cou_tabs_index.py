# -*- coding: utf-8 -*-
"""2026-12-20 index.html — 쿠우 탄생 스토리 + 탭 섹션 반영(멱등).

1) <head>: stylesheet 버전만 20261204a → 20261220a(같은 길이) + /assets/cou-tabs.js defer 한 줄(≈46B, 허브 15KB 상한 안).
2) #cou-stickers-band-1219 문구를 12/20 신작 6종·새싹 2종 기준으로 동기화하고 #cou 탭으로 연결.
3) </main> 앞에 section_ko()를 마커(<!-- cou-tabs-1220:start/end -->)와 함께 삽입.
"""
import io, os, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from _cou_tabs_1220 import section_ko

p = os.path.join(D, "index.html")
s = io.open(p, encoding="utf-8").read()
orig = s

# 1) head: CSS 버전 + JS 로드
s = s.replace('/assets/style.css?v=20261204a', '/assets/style.css?v=20261220a')
if '/assets/cou-tabs.js' not in s:
    s = s.replace('</head>', '<script defer src="/assets/cou-tabs.js"></script>\n</head>', 1)

# 2) 밴드 문구 동기화
old_title = '<p style="margin:0 0 8px;font-weight:800;font-size:17px">쿠우 디지털 스티커팩 12종 — 12월 19일 라이브 · US$2.99 → 런칭 코드 US$0.99</p>'
new_title = '<p style="margin:0 0 8px;font-weight:800;font-size:17px">쿠우 디지털 스티커팩 — 12월 19일 12종 + 12월 20일 신작 6종 · US$2.99 → 런칭 코드 US$0.99</p>'
assert old_title in s
s = s.replace(old_title, new_title, 1)

old_body = '<p style="margin:0 0 10px;color:#334155;font-size:15px;line-height:1.65">판다 쿠우(COU Panda) 일러스트를 굿노트·아이패드·메신저용 투명 PNG 스티커로 묶었습니다. 38종 기본팩과 크리스마스·오쇼가쓰·회사생활·편의점·춘절·설·추석·봄·여름·가을·겨울·군대 16종 에디션 11종 — Payhip에 12종 모두, Gumroad에 10종이 라이브이며 겨울·군대 2종은 12월 20일 자동 출간 예약입니다. 결제 화면에 런칭 코드를 넣으면 US$0.99(선착순 100명)입니다.</p>'
new_body = '<p style="margin:0 0 10px;color:#334155;font-size:15px;line-height:1.65">판다 쿠우(COU Panda) 일러스트를 굿노트·아이패드·메신저용 투명 PNG 스티커로 묶었습니다. 38종 기본팩과 계절·일상 16종 11종에 이어 12월 20일 도쿄(TOKYO99) · 교토(KYOTO99) · 태국·대만(LUCKY99) · 두바이·중동(DUBAI99) · K-POP(KPOP99) · K-푸드·먹방(KFOOD99) 6종이 Payhip에 새로 라이브됐습니다. 머리 위 새싹이 살아 움직이는 새싹 쿠우 2종(감동·위로 · 심쿵 로맨스)도 완성해 LINE 심사와 Payhip 등록을 진행 중입니다. 결제 화면에 런칭 코드를 넣으면 팩마다 US$0.99(선착순 100명)입니다. 겨울·군대 2종의 Gumroad 출간은 12월 20일 12:10 · 12:15 자동 예약입니다.</p>'
assert old_body in s
s = s.replace(old_body, new_body, 1)

old_links = '<p style="margin:0;line-height:1.9"><a href="/books.html#cou-sticker-packs">스티커팩 12종 전체 보기 — 가격·코드·구매 링크</a> · <a href="/en-books.html#cou-sticker-packs">English: COU Panda digital sticker packs</a></p>'
new_links = '<p style="margin:0;line-height:1.9"><a href="#cou">↓ 쿠우 탭에서 오늘의 신작 한눈에 보기</a> · <a href="/books.html#cou-sticker-packs">스티커팩 전체 가격·코드·구매 링크</a> · <a href="/en-books.html#cou-sticker-packs">English: COU Panda digital sticker packs</a></p>'
assert old_links in s
s = s.replace(old_links, new_links, 1)

# 3) 탭 섹션 삽입(마커로 멱등)
START = '<!-- cou-tabs-1220:start -->'
END = '<!-- cou-tabs-1220:end -->'
block = START + "\n" + section_ko() + "\n" + END + "\n"
if START in s:
    a = s.index(START)
    b = s.index(END) + len(END) + 1
    s = s[:a] + block + s[b:]
else:
    assert s.count('</main>') == 1
    s = s.replace('</main>', block + '</main>', 1)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("index.html", len(orig.encode()), "->", len(s.encode()), "changed" if s != orig else "unchanged")
