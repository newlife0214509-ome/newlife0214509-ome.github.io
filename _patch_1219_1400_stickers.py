# -*- coding: utf-8 -*-
"""2026-12-19 14:00 회차 — 쿠우(COU Panda) 디지털 스티커팩 12종(페이힙 12 · 구무로드 10 라이브 + 2종 12-20 예약) 공식 사이트 반영 (멱등).

- en-books.html / books.html : 전용 쇼케이스 섹션(#cou-sticker-packs) + 미리보기 이미지
- index.html : 하단 스티커팩 카드 밴드(#cou-stickers-band-1219)
- channels.html : 「쿠우 디지털 스티커팩 — Payhip · Gumroad」 표 12행
- llms.txt / llms-full.txt : 제품 절 + 2026-12-19 (4) 뉴스
- sitemap.xml : 바뀐 4개 페이지 lastmod 2026-12-19
"""
import io
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}
warn = []


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)


# key, EN title, EN desc, KR name, KR desc, code, payhip id, gumroad slug
PACKS = [
    ("38", "Cou Panda Digital Sticker Pack — 38 stickers",
     "23 full-color stickers (New Year · cafe · work · seasonal friends) + 15 color-your-own line-art stickers · 1024 px PNG + 512 px white-border die-cut (38 each)",
     "쿠우 디지털 스티커팩 38종",
     "컬러 23종(신년·카페·직장·절기 친구) + 색칠 선화 15종 · 1024px 투명 PNG + 512px 흰 테두리 다이컷 각 38종",
     "STICKER99", "snRYM", "cou-panda-digital-sticker-pack"),
    ("christmas", "Cou Panda Christmas Digital Sticker Pack — 16 Kawaii Korean Panda PNGs",
     "Santa hat, tree decorating, snowman, reindeer headband, hot chocolate, Christmas cake, sledding, candle wish",
     "쿠우 크리스마스 16종",
     "산타모자·트리 꾸미기·눈사람·루돌프 머리띠·핫초코·크리스마스 케이크·썰매·촛불 소원",
     "XMAS99", "JUiy1", "cou-panda-christmas-sticker-pack"),
    ("oshogatsu", "Cou Panda Japanese New Year (Oshogatsu) Digital Sticker Pack — 16 Kawaii PNGs",
     "Haregi kimono, kagami mochi, kotatsu and mikan, omikuji, otoshidama, first sunrise over Mt. Fuji, maneki-neko, daruma",
     "쿠우 오쇼가쓰(일본 신년) 16종",
     "하레기 기모노·가가미모치·고타쓰와 귤·오미쿠지·오토시다마·후지산 일출·마네키네코·다루마",
     "NEWYEAR99", "HMI8Q", "cou-panda-oshogatsu-sticker-pack"),
    ("office", "Cou Panda Kawaii Office & Toilet Reaction Sticker Pack — 16 PNGs",
     "10 office scenes (Monday morning, meeting sweat, payday, overtime collapse, vacation) + 6 toilet scenes",
     "쿠우 회사생활·야근·화장실 16종",
     "회사 장면 10종(월요일 아침·회의 땀·월급날·야근 탈진·휴가) + 화장실 장면 6종",
     "OFFICE99", "4Mu39", "cou-panda-office-reaction-sticker-pack"),
    ("convenience", "Cou Panda Kawaii Convenience Store & Daily Sticker Pack — 16 PNGs",
     "Rice ball, cup noodles, soft-serve, snack basket, clear umbrella, tangerines, parcel, laundry, kitten cuddle",
     "쿠우 편의점·일상 16종",
     "주먹밥·컵라면·소프트아이스크림·과자 바구니·투명 우산·귤·택배·빨래·아기 고양이",
     "DAILY99", "f6TJe", "cou-panda-convenience-daily-sticker-pack"),
    ("lunar", "Cou Panda Kawaii Lunar New Year & Seollal Sticker Pack — 16 PNGs",
     "Sebae bow, lucky pouch, rice cake soup, red envelope, lantern, yutnori, dumplings, yuja tea",
     "쿠우 춘절·설 16종",
     "세배·복주머니·떡국·홍바오·초롱·윷놀이·만두·유자차",
     "LUNAR99", "ZCl8B", "cou-panda-lunar-new-year-sticker-pack"),
    ("chuseok", "Cou Panda Korean Autumn Moon (Chuseok) Digital Sticker Pack — 16 Kawaii PNGs",
     "Full moon wish, songpyeon, hanbok big bow, ganggangsullae, jeon frying, cheongsachorong lantern, cosmos walk",
     "쿠우 추석 한가위 16종",
     "보름달 소원·송편 빚기·한복 큰절·강강술래·전 부치기·청사초롱·코스모스 산책",
     "MOON99", "1EF3m", "cou-panda-chuseok-sticker-pack"),
    ("spring", "Cou Panda Kawaii Spring & Sakura Picnic Sticker Pack — 16 PNGs",
     "Sakura bento, strawberry parfait, picnic mat, matcha latte, three-color dango, cherry tree nap, night sakura lanterns",
     "쿠우 봄·벚꽃 피크닉 16종",
     "벚꽃 도시락·딸기 파르페·피크닉 매트·말차 라테·삼색 당고·벚나무 낮잠·밤 벚꽃 초롱",
     "SPRING99", "3a7Uf", "cou-panda-spring-sakura-picnic-sticker-pack"),
    ("summer", "Cou Panda Kawaii Summer & Beach Vacation Sticker Pack — 16 PNGs",
     "Watermelon bite, kakigori, round uchiwa fan, wind chime, ramune, yukata and fireworks, swim ring, sandcastle, hammock nap",
     "쿠우 여름·바다 바캉스 16종",
     "수박 베어 물기·빙수·둥근 부채·풍경·라무네·유카타와 불꽃놀이·튜브·모래성·해먹 낮잠",
     "SUMMER99", "A6spm", "cou-panda-summer-beach-fireworks-sticker-pack"),
    ("autumn", "Cou Panda Kawaii Autumn Maple & Reading Sticker Pack — 16 PNGs",
     "Maple leaves, roasted sweet potato, pumpkin spice latte, plaid scarf, acorn basket, mont blanc cake, moon gazing",
     "쿠우 가을·단풍·독서 16종",
     "단풍잎·군고구마·펌킨 스파이스 라테·체크 목도리·도토리 바구니·몽블랑 케이크·달맞이",
     "AUTUMN99", "QIR8P", "cou-panda-autumn-maple-reading-sticker-pack"),
    ("winter", "Cou Panda Kawaii Winter Snow & Onsen Sticker Pack — 16 PNGs",
     "Snowman, yuzu onsen, kotatsu with mandarin, taiyaki, steamed bun, knit socks, snow angel, aurora wish",
     "쿠우 겨울·눈·온천·힐링 16종",
     "눈사람·유자 온천·고타쓰와 귤·붕어빵·호빵·니트 양말·눈천사·오로라 소원",
     "WINTER99", "AptBj", None),
    ("military", "Cou Panda Kawaii Military & Salute Sticker Pack — 16 PNGs",
     "Beret salute, helmet wave, mess tin ramen, choco pie, PX snack basket, night watch, discharge bouquet",
     "쿠우 군대·충성 16종",
     "베레모 경례·헬멧 인사·밥통 라면·초코파이·PX 과자·불침번·전역 꽃다발",
     "MILITARY99", "9JMaV", None),
]

UTM_EN = "?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_sticker_packs_1219&amp;utm_content=en-books"
UTM_KR = "?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_sticker_packs_1219&amp;utm_content=books"

GM_SCHED = {
    "winter": "Gumroad: scheduled 20 Dec 2026, 12:10 KST",
    "military": "Gumroad: scheduled 20 Dec 2026, 12:15 KST",
}
GM_SCHED_KR = {
    "winter": "Gumroad: 2026-12-20 12:10 KST 자동 출간 예약",
    "military": "Gumroad: 2026-12-20 12:15 KST 자동 출간 예약",
}


def esc_amp(s):
    return s.replace("&", "&amp;")


# ---------------------------------------------------------------- en-books.html
EN_ROWS = []
for key, en_title, en_desc, kr_name, kr_desc, code, pid, gid in PACKS:
    if gid:
        buy = ('<a href="https://payhip.com/b/%s" target="_blank" rel="noopener">Payhip</a> · '
               '<a href="https://gomgomhimusic.gumroad.com/l/%s%s" target="_blank" rel="noopener">Gumroad</a>'
               % (pid, gid, UTM_EN))
    else:
        buy = ('<a href="https://payhip.com/b/%s" target="_blank" rel="noopener">Payhip</a> · '
               '<span style="color:#64748b">%s</span>' % (pid, GM_SCHED[key]))
    EN_ROWS.append(
        '      <tr><td><strong>%s</strong></td><td>%s</td>'
        '<td>US$2.99 · code <b>%s</b> → <b>US$0.99</b> (first 100 orders)</td><td>%s</td></tr>'
        % (esc_amp(en_title), esc_amp(en_desc), code, buy))

EN_SECTION = (
    '  <h2 id="cou-sticker-packs">COU Panda digital sticker packs — new on 19 December 2026</h2>\n'
    '  <p class="lead">Twelve digital sticker packs made from the COU Panda illustrations, released on 19 December 2026: the 38-sticker <b>Cou Panda Digital Sticker Pack</b> and eleven 16-sticker seasonal and everyday editions — Christmas, Oshogatsu (Japanese New Year), Office &amp; Toilet reactions, Convenience Store &amp; Daily, Lunar New Year &amp; Seollal, Chuseok, Spring Sakura Picnic, Summer Beach &amp; Fireworks, Autumn Maple &amp; Reading, Winter Snow &amp; Onsen and Military &amp; Salute. Each is <b>US$2.99</b> on Payhip and Gumroad; a launch code entered at checkout brings it to <b>US$0.99</b> (first 100 orders, one code per pack). Every pack holds transparent 1024 × 1024 px PNG stickers (300 dpi) plus a 512 px white-border die-cut set for dark-mode chat, with a preview sheet. The stickers carry no text, so they work in any language; the art is AI-generated, then cut out and cleaned by hand. Cou Panda is Myeongeun Oh\'s registered trademark character (Korean trademark registration no. 40-2407604).</p>\n'
    '  <p style="margin:10px 0 0"><img src="/assets/cou-sticker-pack-preview.png" width="1200" height="800" loading="lazy" alt="Preview sheet of the 38-sticker Cou Panda digital sticker pack — 23 full-color and 15 color-your-own line-art panda stickers" style="max-width:100%;height:auto;border:1px solid #e2e8f0;border-radius:12px"></p>\n'
    '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
    '    <thead><tr><th>Sticker pack</th><th>What\'s inside</th><th>Price · launch code</th><th>Buy</th></tr></thead>\n'
    '    <tbody>\n' + "\n".join(EN_ROWS) + '\n'
    '    </tbody>\n'
    '  </table></div>\n'
    '  <p class="note" style="margin-top:12px">Prices and codes are as displayed on the live product pages on 19 December 2026. Payhip has all twelve packs live; Gumroad has ten live and has the Winter (20 Dec 2026, 12:10 KST) and Military (20 Dec 2026, 12:15 KST) packs scheduled to publish when its daily product limit resets. The eleven 16-sticker editions were also submitted to LINE Creators Market for sticker-shop review on 19 December 2026 (status: under review — not on sale on LINE until approved).</p>\n'
    '\n'
)

s = read("en-books.html")
if 'id="cou-sticker-packs"' not in s:
    anchor = "\n  <h2>Stores</h2>"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, "\n" + EN_SECTION + "  <h2>Stores</h2>", 1)
    write("en-books.html", s)
    changed["en-books.html"] = 1
else:
    warn.append("en-books already")

# ---------------------------------------------------------------- books.html
KR_ROWS = []
for key, en_title, en_desc, kr_name, kr_desc, code, pid, gid in PACKS:
    if gid:
        buy = ('<a href="https://payhip.com/b/%s" target="_blank" rel="noopener">Payhip</a> · '
               '<a href="https://gomgomhimusic.gumroad.com/l/%s%s" target="_blank" rel="noopener">Gumroad</a>'
               % (pid, gid, UTM_KR))
    else:
        buy = ('<a href="https://payhip.com/b/%s" target="_blank" rel="noopener">Payhip</a> · '
               '<span style="color:#64748b">%s</span>' % (pid, GM_SCHED_KR[key]))
    KR_ROWS.append(
        '      <tr><td><strong>%s</strong></td><td>%s</td>'
        '<td>US$2.99 · 코드 <b>%s</b> → <b>US$0.99</b> (선착순 100명)</td><td>%s</td></tr>'
        % (kr_name, kr_desc, code, buy))

KR_SECTION = (
    '  <h2 id="cou-sticker-packs">쿠우 디지털 스티커팩 — 2026-12-19 라이브 12종</h2>\n'
    '  <p class="lead">판다 쿠우(COU Panda)의 AI 일러스트를 굿노트·아이패드·메신저용 투명 PNG 스티커로 묶은 <b>쿠우 디지털 스티커팩</b>입니다. 38종 기본팩 1종과 절기·테마 16종 에디션 11종으로, 모두 <b>US$2.99</b>이며 결제 화면에 런칭 코드를 넣으면 <b>US$0.99</b>입니다(선착순 100명, 팩마다 코드 하나). 16종 에디션은 1024×1024 px 투명 PNG 16장 + 512×512 px 흰 테두리 다이컷 16장 + 1200×800 미리보기 시트를 ZIP 하나로 담았고, 스티커 안에 글자가 없어 어느 언어권에서나 그대로 쓸 수 있습니다(그림은 AI 생성, 컷아웃·정리는 손 작업 · 쿠우는 오명은의 등록상표 캐릭터, 한국 특허청 상표등록 제40-2407604호).</p>\n'
    '  <p style="margin:10px 0 0"><img src="/assets/cou-sticker-pack-preview.png" width="1200" height="800" loading="lazy" alt="쿠우 디지털 스티커팩 38종 미리보기 — 컬러 23종과 색칠 선화 15종" style="max-width:100%;height:auto;border:1px solid #e2e8f0;border-radius:12px"></p>\n'
    '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
    '    <thead><tr><th>스티커팩</th><th>수록</th><th>가격 · 런칭 코드</th><th>구매</th></tr></thead>\n'
    '    <tbody>\n' + "\n".join(KR_ROWS) + '\n'
    '    </tbody>\n'
    '  </table></div>\n'
    '  <p class="note" style="margin-top:12px">가격·코드는 2026-12-19 판매처 상품 페이지 표시 기준입니다. Payhip에는 12종 모두 라이브이고, Gumroad에는 10종이 라이브이며 겨울·군대 2종은 2026-12-20 12:10·12:15 KST 자동 출간 예약입니다. 같은 16종 에디션 11종은 2026-12-19 LINE 크리에이터스 마켓 스티커샵 심사를 요청해 심사 중(審査待ち)이며, 승인 전에는 LINE에서 판매하지 않습니다.</p>\n'
    '\n'
)

s = read("books.html")
if 'id="cou-sticker-packs"' not in s:
    anchor = "\n  <h2>판매처 한눈에</h2>"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, "\n" + KR_SECTION + "  <h2>판매처 한눈에</h2>", 1)
    write("books.html", s)
    changed["books.html"] = 1
else:
    warn.append("books already")

# ---------------------------------------------------------------- index.html
INDEX_BAND = (
    '<div class="wrap" id="cou-stickers-band-1219" style="margin:18px auto 0">\n'
    '  <div style="border:1px solid var(--line,#e2e8f0);border-radius:14px;padding:18px 20px;background:#fbfcfe">\n'
    '    <p style="margin:0 0 8px;font-weight:800;font-size:17px">쿠우 디지털 스티커팩 12종 — 12월 19일 라이브 · US$2.99 → 런칭 코드 US$0.99</p>\n'
    '    <p style="margin:0 0 10px;color:#334155;font-size:15px;line-height:1.65">판다 쿠우(COU Panda) 일러스트를 굿노트·아이패드·메신저용 투명 PNG 스티커로 묶었습니다. 38종 기본팩과 크리스마스·오쇼가쓰·회사생활·편의점·춘절·설·추석·봄·여름·가을·겨울·군대 16종 에디션 11종 — Payhip에 12종 모두, Gumroad에 10종이 라이브이며 겨울·군대 2종은 12월 20일 자동 출간 예약입니다. 결제 화면에 런칭 코드를 넣으면 US$0.99(선착순 100명)입니다.</p>\n'
    '    <p style="margin:0;line-height:1.9"><a href="/books.html#cou-sticker-packs">스티커팩 12종 전체 보기 — 가격·코드·구매 링크</a> · <a href="/en-books.html#cou-sticker-packs">English: COU Panda digital sticker packs</a></p>\n'
    '  </div>\n'
    '</div>\n'
)

s = read("index.html")
if 'id="cou-stickers-band-1219"' not in s:
    anchor = '</main>\n<footer class="site">'
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, INDEX_BAND + anchor, 1)
    write("index.html", s)
    changed["index.html"] = 1
else:
    warn.append("index already")

# ---------------------------------------------------------------- channels.html
CH_ROWS = []
for key, en_title, en_desc, kr_name, kr_desc, code, pid, gid in PACKS:
    if gid:
        gm = ('<a href="https://gomgomhimusic.gumroad.com/l/%s" target="_blank" rel="noopener">Gumroad</a>' % gid)
        gm_txt = "Gumroad curl 200 · $2.99 → $0.99"
    else:
        gm = "Gumroad 예약"
        gm_txt = "Gumroad " + ("2026-12-20 12:10" if key == "winter" else "2026-12-20 12:15") + " KST 자동 출간 예약(19일 404 확인)"
    CH_ROWS.append(
        '<tr><td><a href="https://payhip.com/b/%s" target="_blank" rel="noopener">Payhip — %s (%s)</a> · %s</td>'
        '<td>2026-12-19 라이브 · 브라우저 실측 <b>US$2.99</b> · 런칭 코드 <b>%s</b> → <b>US$0.99</b>(선착순 100명) · %s</td></tr>'
        % (pid, esc_amp(en_title), pid, gm, code, gm_txt))

CH_SECTION = (
    '<h2>쿠우 디지털 스티커팩 — Payhip 12종 · Gumroad 10종 라이브 (2026-12-19)</h2>\n'
    '<table>\n'
    '<tr><th>상품</th><th>무엇이 있나</th></tr>\n' + "\n".join(CH_ROWS) + '\n'
    '</table>\n'
)

s = read("channels.html")
if '쿠우 디지털 스티커팩 — Payhip 12종' not in s:
    anchor = '\n<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>'
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, "\n" + CH_SECTION + '<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>', 1)
    write("channels.html", s)
    changed["channels.html"] = 1
else:
    warn.append("channels already")

# ---------------------------------------------------------------- llms.txt
LLMS_SEC = (
    '## 2026-12-19 쿠우 디지털 스티커팩 12종 라이브 — Payhip 12 · Gumroad 10 (겨울·군대 2종은 12-20 예약)\n\n'
    '- **쿠우(COU Panda) 디지털 스티커팩 — 2026-12-19 라이브.** 판다 쿠우 일러스트 38종(컬러 23 + 색칠 선화 15)을 굿노트·아이패드·메신저용 투명 PNG(1024×1024 px, 300 dpi) + 흰 테두리 다이컷(512×512 px)으로 묶은 **디지털 스티커팩 38종** 1종과 절기·테마 **16종 에디션 11종**(크리스마스 · 오쇼가쓰(일본 신년) · 회사생활·야근·화장실 · 편의점·일상 · 춘절·설 · 추석 한가위 · 봄·벚꽃 피크닉 · 여름·바다 바캉스 · 가을·단풍·독서 · 겨울·눈·온천·힐링 · 군대·충성). 모두 **US$2.99**, 결제 화면 런칭 코드를 넣으면 **US$0.99(선착순 100명, 팩마다 코드 하나)**. 스티커에 글자 없음(모든 언어권 사용 가능), AI 생성 표기. 공식 쇼케이스: https://newlife0214509-ome.github.io/en-books.html#cou-sticker-packs · https://newlife0214509-ome.github.io/books.html#cou-sticker-packs\n'
    '- **Payhip 12종 라이브(이쪽 브라우저 실측 2026-12-19, 각 US$2.99)** — 38종 https://payhip.com/b/snRYM (`STICKER99`) · 크리스마스 https://payhip.com/b/JUiy1 (`XMAS99`) · 오쇼가쓰 https://payhip.com/b/HMI8Q (`NEWYEAR99`) · 회사생활 https://payhip.com/b/4Mu39 (`OFFICE99`) · 편의점·일상 https://payhip.com/b/f6TJe (`DAILY99`) · 춘절·설 https://payhip.com/b/ZCl8B (`LUNAR99`) · 추석 https://payhip.com/b/1EF3m (`MOON99`) · 봄 https://payhip.com/b/3a7Uf (`SPRING99`) · 여름 https://payhip.com/b/A6spm (`SUMMER99`) · 가을 https://payhip.com/b/QIR8P (`AUTUMN99`) · 겨울 https://payhip.com/b/AptBj (`WINTER99`) · 군대 https://payhip.com/b/9JMaV (`MILITARY99`)\n'
    '- **Gumroad 10종 라이브(이쪽 curl 200, 각 $2.99 → 자동 적용 $0.99)** — 38종 https://gomgomhimusic.gumroad.com/l/cou-panda-digital-sticker-pack (`STICKER99`) · 크리스마스 https://gomgomhimusic.gumroad.com/l/cou-panda-christmas-sticker-pack (`XMAS99`) · 오쇼가쓰 https://gomgomhimusic.gumroad.com/l/cou-panda-oshogatsu-sticker-pack (`NEWYEAR99`) · 회사생활 https://gomgomhimusic.gumroad.com/l/cou-panda-office-reaction-sticker-pack (`OFFICE99`) · 편의점·일상 https://gomgomhimusic.gumroad.com/l/cou-panda-convenience-daily-sticker-pack (`DAILY99`) · 춘절·설 https://gomgomhimusic.gumroad.com/l/cou-panda-lunar-new-year-sticker-pack (`LUNAR99`) · 추석 https://gomgomhimusic.gumroad.com/l/cou-panda-chuseok-sticker-pack (`MOON99`) · 봄 https://gomgomhimusic.gumroad.com/l/cou-panda-spring-sakura-picnic-sticker-pack (`SPRING99`) · 여름 https://gomgomhimusic.gumroad.com/l/cou-panda-summer-beach-fireworks-sticker-pack (`SUMMER99`) · 가을 https://gomgomhimusic.gumroad.com/l/cou-panda-autumn-maple-reading-sticker-pack (`AUTUMN99`)\n'
    '- **Gumroad 겨울·군대 2종은 2026-12-20 12:10·12:15 KST 자동 출간 예약**(하루 10개 상품 생성 한도, 2026-12-19 13:45 실측 404) — 겨울 16종 `WINTER99` · 군대 16종 `MILITARY99`. Payhip에는 두 종 모두 라이브.\n'
    '- **LINE Creators Market 심사** — 쿠우 스티커 12종이 2026-12-19 `審査待ち`(심사 중): vol1 `Cou Panda\'s Cozy Day` 50327960 · 크리스마스 50330290 · 오쇼가쓰 50330410 · 회사생활 50330538 · 편의점 50330666 · 추석 50330885 · 춘절 50331018 · 봄 50331132 · 여름 50331447 · 가을 50331561 · 겨울 50331680 · 군대 50331865(14:01 제출). 승인 전에는 LINE에서 판매하지 않습니다.\n'
)

LT = read("llms.txt")
if "## 2026-12-19 쿠우 디지털 스티커팩 12종 라이브" not in LT:
    anchor = "\n## 매장 요약"
    assert LT.count(anchor) == 1, LT.count(anchor)
    LT = LT.replace(anchor, "\n" + LLMS_SEC + anchor, 1)
    write("llms.txt", LT)
    changed["llms.txt"] = changed.get("llms.txt", 0) + 1

LT = read("llms.txt")
if "2026-12-19 (4)" not in LT:
    line = (
        "- 2026-12-19 (4) — **쿠우 디지털 스티커팩 22개 라이브 동기화(Payhip 12 · Gumroad 10)**. "
        "2026-12-19 새로 라이브된 쿠우(COU Panda) 디지털 스티커팩 12종(38종 기본팩 + 절기·테마 16종 에디션 11종)을 공식 쇼케이스(en-books.html#cou-sticker-packs · books.html#cou-sticker-packs · index.html 카드 · channels.html 표 · sitemap lastmod)에 반영했습니다. "
        "Payhip 12종은 이쪽 브라우저 실측(제목·US$2.99·코드→US$0.99), Gumroad 10종은 이쪽 curl 200($2.99→$0.99), Gumroad 겨울·군대 2종은 2026-12-20 12:10·12:15 KST 자동 출간 예약(19일 404)입니다. "
        "LINE Creators Market에는 쿠우 스티커 12종(vol1 포함)이 `審査待ち`입니다."
    )
    anchor = "\nAgentWebMap verification:"
    assert anchor in LT
    LT = LT.replace(anchor, "\n" + line + "\n" + anchor, 1)
    write("llms.txt", LT)
    changed["llms.txt"] = changed.get("llms.txt", 0) + 1

# ---------------------------------------------------------------- llms-full.txt
LLMSFULL_SEC = (
    "\n\n### 2026-12-19 (4) — 쿠우 디지털 스티커팩 22개 라이브 동기화 (Payhip 12 · Gumroad 10)\n\n"
    "2026-12-19 새로 라이브된 **쿠우(COU Panda) 디지털 스티커팩 12종**을 공식 사이트에 반영했습니다 — 38종 기본팩(컬러 23 + 색칠 선화 15, 1024×1024 px 투명 PNG 38 + 512×512 px 흰 테두리 다이컷 38) 1종과 절기·테마 16종 에디션 11종(크리스마스 · 오쇼가쓰(일본 신년) · 회사생활·야근·화장실 · 편의점·일상 · 춘절·설 · 추석 한가위 · 봄·벚꽃 피크닉 · 여름·바다 바캉스 · 가을·단풍·독서 · 겨울·눈·온천·힐링 · 군대·충성). "
    "모두 US$2.99에 런칭 코드가 US$0.99(선착순 100명)이며, 스티커에 글자가 없고 AI 생성 표기가 있습니다. "
    "**Payhip 12종**(이쪽 브라우저 실측, 제목·US$2.99·코드 확인): 38종 https://payhip.com/b/snRYM (STICKER99) · 크리스마스 https://payhip.com/b/JUiy1 (XMAS99) · 오쇼가쓰 https://payhip.com/b/HMI8Q (NEWYEAR99) · 회사생활 https://payhip.com/b/4Mu39 (OFFICE99) · 편의점·일상 https://payhip.com/b/f6TJe (DAILY99) · 춘절·설 https://payhip.com/b/ZCl8B (LUNAR99) · 추석 https://payhip.com/b/1EF3m (MOON99) · 봄 https://payhip.com/b/3a7Uf (SPRING99) · 여름 https://payhip.com/b/A6spm (SUMMER99) · 가을 https://payhip.com/b/QIR8P (AUTUMN99) · 겨울 https://payhip.com/b/AptBj (WINTER99) · 군대 https://payhip.com/b/9JMaV (MILITARY99). "
    "**Gumroad 10종**(이쪽 curl 200, $2.99→$0.99): 38종 https://gomgomhimusic.gumroad.com/l/cou-panda-digital-sticker-pack · 크리스마스 https://gomgomhimusic.gumroad.com/l/cou-panda-christmas-sticker-pack · 오쇼가쓰 https://gomgomhimusic.gumroad.com/l/cou-panda-oshogatsu-sticker-pack · 회사생활 https://gomgomhimusic.gumroad.com/l/cou-panda-office-reaction-sticker-pack · 편의점·일상 https://gomgomhimusic.gumroad.com/l/cou-panda-convenience-daily-sticker-pack · 춘절·설 https://gomgomhimusic.gumroad.com/l/cou-panda-lunar-new-year-sticker-pack · 추석 https://gomgomhimusic.gumroad.com/l/cou-panda-chuseok-sticker-pack · 봄 https://gomgomhimusic.gumroad.com/l/cou-panda-spring-sakura-picnic-sticker-pack · 여름 https://gomgomhimusic.gumroad.com/l/cou-panda-summer-beach-fireworks-sticker-pack · 가을 https://gomgomhimusic.gumroad.com/l/cou-panda-autumn-maple-reading-sticker-pack. "
    "**Gumroad 겨울·군대 2종은 2026-12-20 12:10·12:15 KST 자동 출간 예약**(하루 10개 상품 생성 한도, 2026-12-19 13:45 실측 404)이며 Payhip에는 두 종 모두 라이브입니다. "
    "**LINE Creators Market**에는 vol1(50327960) · 크리스마스(50330290) · 오쇼가쓰(50330410) · 회사생활(50330538) · 편의점(50330666) · 추석(50330885) · 춘절(50331018) · 봄(50331132) · 여름(50331447) · 가을(50331561) · 겨울(50331680) · 군대(50331865) 12종이 2026-12-19 `審査待ち`(심사 중)입니다. "
    "사이트: en-books.html#cou-sticker-packs(영문 표 12행·미리보기 이미지) · books.html#cou-sticker-packs(국문 표 12행) · index.html 하단 카드(#cou-stickers-band-1219) · channels.html 표 · sitemap.xml lastmod(4페이지 2026-12-19)."
)

LF = read("llms-full.txt")
if "2026-12-19 (4)" not in LF:
    LF = LF.rstrip("\n") + LLMSFULL_SEC + "\n"
    write("llms-full.txt", LF)
    changed["llms-full.txt"] = 1
else:
    warn.append("llms-full already")

# ---------------------------------------------------------------- sitemap.xml
SM = read("sitemap.xml")
for loc in ["https://newlife0214509-ome.github.io/", "https://newlife0214509-ome.github.io/books.html",
            "https://newlife0214509-ome.github.io/en-books.html", "https://newlife0214509-ome.github.io/channels.html"]:
    pat = re.compile(r'(<loc>' + re.escape(loc) + r'</loc><lastmod>)([^<]+)(</lastmod>)')
    m = pat.search(SM)
    assert m, loc
    if m.group(2) != "2026-12-19":
        SM = pat.sub(r'\g<1>2026-12-19\g<3>', SM, count=1)
        changed["sitemap.xml"] = changed.get("sitemap.xml", 0) + 1
if "sitemap.xml" not in changed:
    warn.append("sitemap already 2026-12-19")
else:
    write("sitemap.xml", SM)

print("changed:", changed)
print("warn:", warn)
