# -*- coding: utf-8 -*-
"""2026-12-20 14:05 — index.html: 쿠우 스티커 밴드(신작 14→17종 · Gumroad 겨울·메가 라이브 · LINE 50/Stipop 20/OGQ 24)와
`_cou_tabs_1220.section_ko()` 탭 섹션(세대별·일상 탭 추가, 새 카드 4종, 메가 번들 Gumroad 버튼)을 다시 그린다(멱등)."""
import io, os, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from _cou_tabs_1220 import section_ko

p = os.path.join(D, "index.html")
s = io.open(p, encoding="utf-8").read()
orig = s

old_title = '<p style="margin:0 0 8px;font-weight:800;font-size:17px">쿠우 디지털 스티커팩 — 12월 19일 12종 + 12월 20일 신작 14종 · US$2.99 → 런칭 코드 US$0.99</p>'
new_title = '<p style="margin:0 0 8px;font-weight:800;font-size:17px">쿠우 디지털 스티커팩 — 12월 19일 12종 + 12월 20일 신작 17종 · US$2.99 → 런칭 코드 US$0.99</p>'
if new_title not in s:
    assert s.count(old_title) == 1, s.count(old_title)
    s = s.replace(old_title, new_title, 1)

old_body = '<p style="margin:0 0 10px;color:#334155;font-size:15px;line-height:1.65">판다 쿠우(COU Panda) 일러스트를 굿노트·아이패드·메신저용 투명 PNG 스티커로 묶었습니다. 38종 기본팩과 계절·일상 16종 11종에 이어 12월 20일 도쿄(TOKYO99) · 교토(KYOTO99) · 태국·대만(LUCKY99) · 두바이·중동(DUBAI99) · K-POP(KPOP99) · K-푸드·먹방(KFOOD99) · 새싹 감동·위로(SPROUT99) · 새싹 심쿵 로맨스(ROMANCE99) · 새싹 365(SPROUT365) · 인도네시아(INDO99) · 브라질(BRAZIL99) · 멕시코(MEXICO99) · 새싹 글로벌 유머·텐션(HUMOR99) · 203040 남성·회식·헬스·아재개그(MEN99) 14종이 Payhip에 라이브입니다. 모두 정가 US$2.99이고 결제 화면에 런칭 코드를 넣으면 팩마다 US$0.99(선착순 100명)입니다. LINE은 39팩이 심사 대기(審査待ち) 중이고 40~44호를 제출하고 있으며, 겨울·군대 2종의 Gumroad 출간은 12월 20일 12:10 · 12:15 자동 예약입니다.</p>'
new_body = '<p style="margin:0 0 10px;color:#334155;font-size:15px;line-height:1.65">판다 쿠우(COU Panda) 일러스트를 굿노트·아이패드·메신저용 투명 PNG 스티커로 묶었습니다. 38종 기본팩과 계절·일상 16종 11종에 이어 12월 20일 도쿄(TOKYO99) · 교토(KYOTO99) · 태국·대만(LUCKY99) · 두바이·중동(DUBAI99) · K-POP(KPOP99) · K-푸드·먹방(KFOOD99) · 새싹 감동·위로(SPROUT99) · 새싹 심쿵 로맨스(ROMANCE99) · 새싹 365(SPROUT365) · 인도네시아(INDO99) · 브라질(BRAZIL99) · 멕시코(MEXICO99) · 새싹 글로벌 유머·텐션(HUMOR99) · 203040 남성·회식·헬스·아재개그(MEN99) · 2030 여성 직장인(OFFICE2030) · 405060 가족(FAMILY99) · 1020 Z세대(GENZ99) 17종이 Payhip에 라이브입니다. 모두 정가 US$2.99이고 결제 화면에 런칭 코드를 넣으면 팩마다 US$0.99(선착순 100명)입니다. 겨울·온천(WINTER99)과 올인원 메가 번들(MEGA399)은 Gumroad에도 라이브(자동 할인 적용)입니다. LINE은 50팩이 심사 대기(審査待ち · 오늘 30/30회 한도 소진, 51호부터 내일 이어 올림)이고, Stipop은 20팩 Reviewing, OGQ는 Vol.1~24 발송 완료입니다.</p>'
if new_body not in s:
    assert s.count(old_body) == 1, s.count(old_body)
    s = s.replace(old_body, new_body, 1)

old_d = '12월 19일 저녁 Payhip에 새로 올라온 상품입니다. 쿠우 올인원 메가 번들(정가 US$9.99 · 코드 MEGA399 → US$3.99) · 쿠우 배경화면 30종 팩(US$2.99 · 코드 WALL99 → US$0.99) · 2027 쿠우 판다 디지털 플래너(US$6.99 · 코드 PLAN2027 → US$2.99) · 중고 아이폰 30초 불량 감별 체크리스트(US$3.99 · 코드 CHECK99 → US$0.99) · 중고 맥북·아이패드 불량 감별 키트(US$1.99). 크몽 심사요청 2건(#952958 15,000&#50896; · #953315 19,000&#50896;)과 Redbubble 계정 심사도 함께 진행 중입니다.'
new_d = '12월 19일 저녁 Payhip에 새로 올라온 상품입니다. 쿠우 올인원 메가 번들(정가 US$9.99 · 코드 MEGA399 → US$3.99 · 12월 20일 13:50 Gumroad에도 라이브) · 쿠우 배경화면 30종 팩(US$2.99 · 코드 WALL99 → US$0.99) · 2027 쿠우 판다 디지털 플래너(US$6.99 · 코드 PLAN2027 → US$2.99) · 중고 아이폰 30초 불량 감별 체크리스트(US$3.99 · 코드 CHECK99 → US$0.99) · 중고 맥북·아이패드 불량 감별 키트(US$1.99). 크몽 심사요청 2건(#952958 15,000&#50896; · #953315 19,000&#50896;)과 Redbubble 계정 심사, 초설 OST 상업용 BGM 팩 Gumroad 라이브(US$9.99 · 코드 BGM499 → US$4.99)도 함께 진행 중입니다.'
if old_d in s:
    s = s.replace(old_d, new_d, 1)

START = "<!-- cou-tabs-1220:start -->"
END = "<!-- cou-tabs-1220:end -->"
block = START + "\n" + section_ko() + "\n" + END + "\n"
assert START in s and END in s
a = s.index(START)
b = s.index(END) + len(END) + 1
s = s[:a] + block + s[b:]

if s != orig:
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("index.html", len(orig.encode()), "->", len(s.encode()), "changed" if s != orig else "unchanged")
