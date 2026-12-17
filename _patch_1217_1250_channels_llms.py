#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import io, sys

def rep(path, pairs):
    s = io.open(path, encoding='utf-8').read()
    for old, new, n in pairs:
        c = s.count(old)
        if c != n:
            print(f'!! {path}: expected {n} got {c} :: {old[:100]!r}')
            sys.exit(1)
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8').write(s)
    print('ok', path)

# ---------------- channels.html ----------------
s = io.open('channels.html', encoding='utf-8').read()
lines = s.split('\n')
for i, ln in enumerate(lines):
    if ln.startswith('<tr><td><a href="https://gomgomhimusic.gumroad.com/l/choseol-first-snow-pay-what-you-want"'):
        lines[i] = ('<tr><td>Gumroad — CHOSEOL pay what you want (US$1+) — <b>비공개(Unpublished) · 2026-12-17</b></td>'
                    '<td>KDP Select 90일 독점 기간 중 영문 전자책 전문(132편 EPUB+PDF)의 타 채널 유통 금지 규정에 따른 비공개 조치입니다(2026-12-17 12:44 KST Gumroad 상품 목록 Status <b>Unpublished</b> 확인, 공개 페이지 「Only you can buy this product until you publish it」). '
                    '원래 Kindle를 쓰지 않는 독자를 위한 <b>DRM-free EPUB + 인쇄용 PDF</b> 판(178쪽)으로 2026-12-15 개설했던 상품이며, 사이트·샘플 PDF·llms의 안내 문구도 같은 날 제거했습니다.</td></tr>')
        print('replaced line', i+1)
        break
else:
    sys.exit('channel row not found')
s = '\n'.join(lines)
io.open('channels.html', 'w', encoding='utf-8').write(s)

rep('channels.html', [
 ('② EPUB+PDF 원하는 값(US$1~) ③ 페이퍼백 $8.99로 이어지는 동선을 넣었습니다.',
  '② 페이퍼백 $8.99로 이어지는 동선을 넣었습니다(당시 ② EPUB+PDF $1+ Gumroad 상품은 2026-12-17 KDP Select 독점 안전 조치로 비공개).', 1),
 ('무료 상품에는 <b>EPUB+PDF $1+·필사 노트 $3.99·OST $6.99·쿠우 5개 언어 번들 $14.99</b>가, 워크북에는 <b>번들·CHOSEOL·수리서</b>가, 수리서에는 <b>무료 점검표·iPhone Repair Engineering·CHOSEOL</b>가 서로 연결됩니다.</td></tr>',
  '무료 상품에는 <b>EPUB+PDF $1+·필사 노트 $3.99·OST $6.99·쿠우 5개 언어 번들 $14.99</b>가, 워크북에는 <b>번들·CHOSEOL·수리서</b>가, 수리서에는 <b>무료 점검표·iPhone Repair Engineering·CHOSEOL</b>가 서로 연결됩니다. <b>※ 2026-12-17:</b> 이 중 CHOSEOL EPUB+PDF $1+ 상품은 KDP Select 독점 안전 조치로 비공개 전환·사이트 안내 제거.</td></tr>', 1),
 ('링크를 추가하고, 9쪽 ‘나머지 129편’ 표에 EPUB+PDF 직접 구매·OST/필사 노트·쿠우 워크북·국문판 링크를 넣었습니다(쪽수 172 표기 삭제).</td></tr>',
  '링크를 추가하고, 9쪽 ‘나머지 129편’ 표에 EPUB+PDF 직접 구매·OST/필사 노트·쿠우 워크북·국문판 링크를 넣었습니다(쪽수 172 표기 삭제). <b>※ 3판(2026-12-17 12:50):</b> 제목 <b>Three Poems: Free Sample</b> · 저자명 <b>Myeongeun Oh (Gomgomhi)</b> · <b>2024년 7월부터</b>로 고치고 EPUB+PDF $1+ 링크 제거(Kindle US$0.00→US$2.99·Paperback US$8.99만).</td></tr>\n<tr><td>KDP Select 독점 안전 조치 — Gumroad $1+ 상품 비공개 · 무료 맛보기 PDF 3판 교체 (2026-12-17 12:44~)</td><td>① Gumroad <span class="mono">choseol-first-snow-pay-what-you-want</span> → <b>Unpublished</b>(상품 목록 Status Unpublished · 공개 페이지 「Only you can buy this product until you publish it」 확인). ② 무료 맛보기 PDF 3판(9쪽) — <b>Three Poems: Free Sample</b> · <b>Myeongeun Oh (Gomgomhi)</b> · <b>2024년 7월부터</b>, 1쪽·9쪽의 EPUB+PDF from US$1 링크 제거 → 사이트 직링크(<span class="mono">choseol-six-poems-free-sample.pdf</span>)와 Gumroad <span class="mono">kkmbv</span> 교체. ③ en-choseol·books·en-books·cou-hangul-fr-es-pt 페이지 $1+ 링크 제거, llms.txt·llms-full.txt 안내 정정.</td></tr>', 1),
 ('무료 6편 PDF(<span class="mono">choseol-six-poems-free</span>) · EPUB+PDF US$1+ · 공식 랜딩(en-choseol.html) 링크.',
  '무료 맛보기 PDF(<span class="mono">choseol-six-poems-free</span>) · 공식 랜딩(en-choseol.html) 링크(EPUB+PDF US$1+ 링크는 2026-12-17 KDP Select 독점 조치로 비공개).', 1),
 ('→ EPUB·PDF $1+ → OST $6.99 → 중고폰 키트 US$13·코드 <b>FIRST99</b> US$0.99 순서',
  '→ EPUB·PDF $1+(상품 2026-12-17 비공개) → OST $6.99 → 중고폰 키트 US$13·코드 <b>FIRST99</b> US$0.99 순서', 1),
 ('→ EPUB·PDF US$1+ Gumroad → 무료 1장(9eXv8)',
  '→ EPUB·PDF US$1+ Gumroad(상품 2026-12-17 비공개) → 무료 1장(9eXv8)', 1),
])

# ---------------- llms.txt ----------------
rep('llms.txt', [
 ('- Kindle를 쓰지 않는 독자를 위해 **DRM-free EPUB + 인쇄용 PDF**를 Gumroad에서 **pay what you want(최소 US$1)**로 팝니다 — Apple Books·Google Play Books·Kobo·PDF로 읽고 무료 기간이 끝난 뒤에도 소장할 수 있습니다: https://gomgomhimusic.gumroad.com/l/choseol-first-snow-pay-what-you-want',
  '- 영문 전자책은 **KDP Select(90일 독점)**이라 Kindle에서만 읽을 수 있습니다 — Kindle **US$0.00**(무료 프로모션, 2026-12-18 16:59 KST까지) → 이후 **US$2.99** · 종이책(Paperback) **US$8.99**. (Gumroad의 영문 132편 EPUB+PDF US$1+ 상품은 2026-12-17 KDP Select 독점 안전 조치로 비공개 전환했고, 사이트 안내도 제거했습니다.)', 1),
 ('그리고 나머지 129편을 찾는 안내(2판: Kindle 이후 US$2.99 · EPUB+PDF $1+ · 쿠우 한글 워크북 8개 언어 번들 링크 추가). 결제 없이 $0으로 받고 그대로 나눠 줄 수 있습니다: https://gomgomhimusic.gumroad.com/l/choseol-six-poems-free — 이메일·계정 없이 바로 받는 직링크도 있습니다: https://newlife0214509-ome.github.io/choseol-six-poems-free-sample.pdf (2026-12-17 게시, 93,303B)',
  '그리고 나머지 129편을 찾는 안내(3판 2026-12-17: 제목 Three Poems: Free Sample · 저자명 Myeongeun Oh (Gomgomhi) · 2024년 7월부터 · EPUB+PDF $1+ 링크 제거, Kindle US$0.00 → US$2.99 · Paperback US$8.99만 안내). 결제 없이 $0으로 받고 그대로 나눠 줄 수 있습니다: https://gomgomhimusic.gumroad.com/l/choseol-six-poems-free — 이메일·계정 없이 바로 받는 직링크도 있습니다: https://newlife0214509-ome.github.io/choseol-six-poems-free-sample.pdf (2026-12-17 게시, 92,458B)', 1),
 ('→ **EPUB+PDF 원하는 값 US$1~**(https://gomgomhimusic.gumroad.com/l/choseol-first-snow-pay-what-you-want) → 페',
  '→ 페', 1),
 ('동선은 Kindle(`B0HTKHCX8T`, amazon.fr/.es/.com.mx/.com.br/.com) → EPUB·PDF US$1+ Gumroad → 무료 1장(9eXv8)',
  '동선은 Kindle(`B0HTKHCX8T`, amazon.fr/.es/.com.mx/.com.br/.com) → EPUB·PDF US$1+ Gumroad(상품 2026-12-17 비공개) → 무료 1장(9eXv8)', 1),
 ('페이퍼백 $8.99, 무료 6편 PDF, EPUB+PDF $1+, 공식 랜딩.',
  '페이퍼백 $8.99, 무료 맛보기 PDF, 공식 랜딩.', 1),
 ('① Gumroad 15개 상품 설명란에 상호 유료 링크를 넣었습니다(무료 샘플 → EPUB+PDF $1+ · OST $6.99 · 필사 노트 $3.99 · 쿠우 5개 언어 번들 $14.99,',
  '① Gumroad 15개 상품 설명란에 상호 유료 링크를 넣었습니다(무료 샘플 → OST $6.99 · 필사 노트 $3.99 · 쿠우 5개 언어 번들 $14.99, 당시 EPUB+PDF $1+ 링크는 2026-12-17 비공개로 제거,', 1),
])

# ---------------- llms-full.txt ----------------
rep('llms-full.txt', [
 ('- Kindle를 쓰지 않는 독자를 위해 **DRM-free EPUB + 인쇄용 PDF**를 Gumroad에서 **pay what you want(최소 US$1)**로 팝니다 — Apple Books·Google Play Books·Kobo·PDF로 읽고 무료 기간이 끝난 뒤에도 소장할 수 있습니다: https://gomgomhimusic.gumroad.com/l/choseol-first-snow-pay-what-you-want',
  '- 영문 전자책은 **KDP Select(90일 독점)**이라 Kindle에서만 읽을 수 있습니다 — Kindle **US$0.00**(무료 프로모션, 2026-12-18 16:59 KST까지) → 이후 **US$2.99** · 종이책(Paperback) **US$8.99**. (Gumroad의 영문 132편 EPUB+PDF US$1+ 상품은 2026-12-17 KDP Select 독점 안전 조치로 비공개 전환했고, 사이트 안내도 제거했습니다.)', 1),
 ('+ 나머지 129편 안내(2판: Kindle US$2.99 · Paperback US$8.99 · EPUB+PDF $1+ · 『초설 OST』 · 필사 노트 · 쿠우 한글 워크북 8개 언어 번들 링크).',
  '+ 나머지 129편 안내(3판 2026-12-17: 제목 Three Poems: Free Sample · 저자명 Myeongeun Oh (Gomgomhi) · 2024년 7월부터 · Kindle US$0.00 → US$2.99 · Paperback US$8.99 · 『초설 OST』 · 필사 노트 · 쿠우 한글 워크북 8개 언어 번들 링크, EPUB+PDF $1+ 링크 제거).', 1),
 ('https://newlife0214509-ome.github.io/choseol-six-poems-free-sample.pdf (93,303B, 2026-12-17 게시)',
  'https://newlife0214509-ome.github.io/choseol-six-poems-free-sample.pdf (92,458B, 2026-12-17 게시)', 1),
 ('→ EPUB·PDF US$1+ Gumroad(https://gomgomhimusic.gumroad.com/l/vdjirf) → 무료 1장(https://payhip.com/b/9eXv8)',
  '→ EPUB·PDF US$1+ Gumroad(상품 2026-12-17 비공개) → 무료 1장(https://payhip.com/b/9eXv8)', 1),
 ('페이퍼백 178쪽 US$8.99, 6편 무료 PDF·EPUB+PDF $1+를 안내합니다.',
  '페이퍼백 178쪽 US$8.99, 무료 맛보기 PDF를 안내합니다.', 1),
 ('페이퍼백 US$8.99, 무료 6편 PDF, EPUB+PDF US$1+, 공식 랜딩(en-choseol.html).',
  '페이퍼백 US$8.99, 무료 맛보기 PDF, 공식 랜딩(en-choseol.html).', 1),
])
