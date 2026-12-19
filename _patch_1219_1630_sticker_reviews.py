# -*- coding: utf-8 -*-
"""2026-12-19 16:30 누락·구멍 회차 — 쿠우 스티커 심사 제출 현황 반영 (멱등).

LINE 13팩(정지 12 + 애니메이션 50335645) 審査待ち · Stipop 3팩(30321·30346·30373) Reviewing ·
네이버 OGQ 6팩 144종 심사중(2026-12-19 16:35 KST) + 애니메이션 24종 메일 발송(등록 대기).
"""
import io, os, sys

D = os.path.dirname(os.path.abspath(__file__))

def rd(p):
    return io.open(os.path.join(D, p), encoding="utf-8").read()

def wr(p, s):
    io.open(os.path.join(D, p), "w", encoding="utf-8", newline="\n").write(s)

# ---------- en-books.html ----------
p = "en-books.html"
s = rd(p)
old_sent = "The eleven 16-sticker editions were also submitted to LINE Creators Market for sticker-shop review on 19 December 2026 (status: under review — not on sale on LINE until approved)."
new_sent = "Twelve still packs (Cou Panda's Cozy Day plus the eleven 16-sticker editions) and one animated pack (Cou Panda Animated Everyday, 16 APNG stickers) were submitted to LINE Creators Market for sticker-shop review on 19 December 2026 — 13 packs, status 審査待ち (under review; not on sale on LINE until approved)."
if old_sent in s:
    s = s.replace(old_sent, new_sent)
    print("en-books: note sentence updated")

EN_BLOCK = (
'  <p id="cou-sticker-reviews-1219" class="note" style="margin-top:12px"><b>Other sticker stores — all under review on 19 December 2026 (status checked 15:57–16:35 KST) and not on sale there until approved.</b> '
'<b>LINE Creators Market</b>: 13 packs 審査待ち — the 12 still packs plus the animated <b>Cou Panda Animated Everyday</b> (16 APNG stickers, sticker ID 50335645, KRW 2,500+ tier, submitted 15:57 KST). '
'<b>Stipop Studio</b> (studio.stipop.io · artist GomGomHiStudio): 3 packs Reviewing — Cou Panda Office Reaction (ID 30321 · 16 PNG · US$0.99 · 15:10 KST), Cou Panda Convenience Daily (ID 30346 · 16 PNG · US$0.99 · 15:34 KST) and Cou Panda Animated Everyday (ID 30373 · 16 GIF · US$1.99 · 16:20 KST); Stipop says review usually takes 2–3 business days. '
'<b>NAVER OGQ Market</b>: six 24-sticker packs, 144 stickers in all — Vol.1 Cou Panda Everyday · Vol.2 Cou Panda Winter Holidays · Vol.3 Cou Panda Office &amp; Convenience Day · Vol.4 Cou Panda Spring &amp; Autumn Outing · Vol.5 Cou Panda Summer Vacation · Vol.6 Cou Panda Loyalty! Military &amp; Discharge Edition (740 × 640 px, white border, AI-generated; for Naver Blog and Cafe comments, Band and Chat+). '
'One more animated 24-sticker OGQ pack, <b>Cou Panda Animated Moments</b> (GIF 740 × 640), has been emailed to the creator\'s mailbox with its upload copy and is waiting to be uploaded.</p>'
)
if 'id="cou-sticker-reviews-1219"' not in s:
    anchor = '  <p id="cou-sticker-links-1219"'
    i = s.find(anchor)
    assert i > 0, "en-books anchor missing"
    s = s[:i] + EN_BLOCK + "\n" + s[i:]
    print("en-books: reviews paragraph inserted")
wr(p, s)

# ---------- books.html ----------
p = "books.html"
s = rd(p)
old_ko = "같은 16종 에디션 11종은 2026-12-19 LINE 크리에이터스 마켓 스티커샵 심사를 요청해 심사 중(審査待ち)이며, 승인 전에는 LINE에서 판매하지 않습니다."
new_ko = "정지 스티커 12종(쿠우의 하루 + 16종 에디션 11종)과 애니메이션 1종(쿠우의 움직이는 하루 · APNG 16종)이 2026-12-19 LINE 크리에이터스 마켓 스티커샵 심사를 요청해 총 13팩이 심사 중(審査待ち)이며, 승인 전에는 LINE에서 판매하지 않습니다."
if old_ko in s:
    s = s.replace(old_ko, new_ko)
    print("books: note sentence updated")

KO_BLOCK = (
'  <p id="cou-sticker-reviews-1219" class="note" style="margin-top:12px"><b>다른 스티커 판매처 — 모두 2026-12-19 심사 중이며 승인 전에는 판매하지 않습니다(15:57~16:35 KST 확인).</b> '
'<b>LINE 크리에이터스 마켓</b>: 13팩 심사 중(審査待ち) — 정지 12팩 + 애니메이션 <b>Cou Panda Animated Everyday</b>(쿠우의 움직이는 하루 · APNG 16종 · 스티커 ID 50335645 · 2,500&#50896;〜 티어 · 15:57 제출). '
'<b>Stipop Studio</b>(studio.stipop.io · 작가 GomGomHiStudio): 3팩 Reviewing — Cou Panda Office Reaction(ID 30321 · PNG 16종 · US$0.99 · 15:10 제출) · Cou Panda Convenience Daily(ID 30346 · PNG 16종 · US$0.99 · 15:34 제출) · Cou Panda Animated Everyday(ID 30373 · GIF 16종 · US$1.99 · 16:20 제출). 심사는 보통 영업일 2~3일. '
'<b>네이버 OGQ 마켓</b>: 6팩 144종 심사 중(각 24종 · 740×640 투명 PNG · 흰 테두리 · AI 생성(전부) · 네이버 블로그·카페 댓글, 밴드, 채팅+용) — Vol.1 쿠우 판다의 하루 · Vol.2 쿠우의 겨울 축제 · Vol.3 쿠우의 갓생 직장·편의점 일상 · Vol.4 쿠우의 봄·가을 감성 나들이 · Vol.5 쿠우의 시원한 여름 바캉스 · Vol.6 쿠우의 충성! 군대·전역 에디션. '
'움직이는 스티커 24종 <b>쿠우 판다의 움직이는 순간들</b>(GIF 740×640)은 등록 문안·ZIP을 fulab@naver.com 메일로 보내 등록 대기 중입니다.</p>'
)
if 'id="cou-sticker-reviews-1219"' not in s:
    anchor = '  <p id="cou-sticker-links-1219"'
    i = s.find(anchor)
    assert i > 0, "books anchor missing"
    s = s[:i] + KO_BLOCK + "\n" + s[i:]
    print("books: reviews paragraph inserted")
wr(p, s)

# ---------- channels.html ----------
p = "channels.html"
s = rd(p)
CH_BLOCK = '''
<h2 id="cou-sticker-reviews-1219">쿠우 스티커 팩 심사 제출 — LINE 13팩 · Stipop 3팩 · 네이버 OGQ 6팩(144종) 심사 중 (2026-12-19)</h2>
<table>
<tr><th>플랫폼</th><th>제출한 팩 · 상태</th></tr>
<tr><td><b>LINE Creators Market</b> — 審査待ち (심사 중)</td><td>정지 스티커 12팩: vol1 <b>Cou Panda's Cozy Day</b> (50327960) · 크리스마스 50330290 · 오쇼가쓰 50330410 · 회사생활 50330538 · 편의점 50330666 · 추석 50330885 · 춘절 50331018 · 봄 50331132 · 여름 50331447 · 가을 50331561 · 겨울 50331680 · 군대 50331865 + 애니메이션 1팩 <b>Cou Panda Animated Everyday</b> (쿠우의 움직이는 하루 · APNG 16종 · 스티커 ID <b>50335645</b> · 2,500&#50896;〜 티어 · 15:57 KST 제출) = <b>총 13팩</b>. 승인 전에는 LINE에서 판매하지 않습니다.</td></tr>
<tr><td><b>Stipop Studio</b> — Reviewing</td><td>① <b>30321</b> Cou Panda Office Reaction — PNG 16종 · Paid US$0.99 (15:10 KST) ② <b>30346</b> Cou Panda Convenience Daily — PNG 16종 · Paid US$0.99 (15:34 KST) ③ <b>30373</b> Cou Panda Animated Everyday — GIF 16종 · Paid US$1.99 (16:20 KST). studio.stipop.io · 작가 GomGomHiStudio · 심사 보통 영업일 2~3일. 승인 전에는 Stipop에서 판매하지 않습니다.</td></tr>
<tr><td><b>네이버 OGQ 마켓</b> — 심사 중</td><td><b>6팩 144종</b>(각 24종 · 740×640 투명 PNG · 흰 테두리 · AI 생성(전부) · 네이버 블로그·카페 댓글, 밴드, 채팅+용): Vol.1 쿠우 판다의 하루 · Vol.2 쿠우의 겨울 축제 · Vol.3 쿠우의 갓생 직장·편의점 일상 · Vol.4 쿠우의 봄·가을 감성 나들이 · Vol.5 쿠우의 시원한 여름 바캉스 · Vol.6 쿠우의 충성! 군대·전역 에디션 (16:35 KST 6팩 전량 심사중 확인). 움직이는 스티커 24종 <b>쿠우 판다의 움직이는 순간들</b>(GIF 740×640)은 등록 문안·ZIP을 fulab@naver.com 메일로 보내 등록 대기 중입니다.</td></tr>
</table>'''
if 'id="cou-sticker-reviews-1219"' not in s:
    i = s.find('쿠우 디지털 스티커팩 — Payhip 12종')
    j = s.find('</table>', i)
    assert i > 0 and j > 0, "channels sticker table anchor missing"
    j += len('</table>')
    s = s[:j] + CH_BLOCK + s[j:]
    print("channels: reviews table inserted")
wr(p, s)

# ---------- llms.txt ----------
p = "llms.txt"
s = rd(p)
old_line = "- **LINE Creators Market 심사** — 쿠우 스티커 12종이 2026-12-19 `審査待ち`(심사 중): vol1 `Cou Panda's Cozy Day` 50327960 · 크리스마스 50330290 · 오쇼가쓰 50330410 · 회사생활 50330538 · 편의점 50330666 · 추석 50330885 · 춘절 50331018 · 봄 50331132 · 여름 50331447 · 가을 50331561 · 겨울 50331680 · 군대 50331865(14:01 제출). 승인 전에는 LINE에서 판매하지 않습니다."
NEW_LINE_BLOCK = (
"- **LINE Creators Market 심사(2026-12-19)** — 쿠우 스티커 **13팩** `審査待ち`(심사 중, 15:57 KST 확인): 정지 스티커 12팩 vol1 `Cou Panda's Cozy Day` 50327960 · 크리스마스 50330290 · 오쇼가쓰 50330410 · 회사생활 50330538 · 편의점 50330666 · 추석 50330885 · 춘절 50331018 · 봄 50331132 · 여름 50331447 · 가을 50331561 · 겨울 50331680 · 군대 50331865(14:01 제출) + **애니메이션 1팩** `Cou Panda Animated Everyday`(쿠우의 움직이는 하루 · APNG 16종 · 스티커 ID **50335645** · 2,500 KRW〜 티어 · 15:57 제출). 승인 전에는 LINE에서 판매하지 않습니다.\n"
"- **Stipop Studio 심사(2026-12-19)** — 쿠우 스티커 **3팩** `Reviewing`: ① `Cou Panda Office Reaction` **30321**(PNG 16종 · Paid US$0.99 · 15:10 KST 제출) ② `Cou Panda Convenience Daily` **30346**(PNG 16종 · Paid US$0.99 · 15:34 KST 제출) ③ `Cou Panda Animated Everyday` **30373**(GIF 16종 · Paid US$1.99 · 16:20 KST 제출). studio.stipop.io · 작가 GomGomHiStudio · 심사 보통 영업일 2~3일. 승인 전에는 Stipop에서 판매하지 않습니다.\n"
"- **네이버 OGQ 마켓 심사(2026-12-19 16:35 KST)** — 쿠우 스티커 **6팩 144종** `심사중`(각 24종 · 740×640 투명 PNG · 흰 테두리 · AI 생성(전부) · 네이버 블로그·카페 댓글, 밴드, 채팅+용): Vol.1 `쿠우 판다의 하루` · Vol.2 `쿠우의 겨울 축제` · Vol.3 `쿠우의 갓생 직장·편의점 일상` · Vol.4 `쿠우의 봄·가을 감성 나들이` · Vol.5 `쿠우의 시원한 여름 바캉스` · Vol.6 `쿠우의 충성! 군대·전역 에디션`. 움직이는 스티커 24종 `쿠우 판다의 움직이는 순간들`(GIF 740×640)은 등록 문안·ZIP을 fulab@naver.com 메일로 보내 등록 대기 중입니다. 승인 전에는 판매하지 않습니다."
)
if old_line in s:
    s = s.replace(old_line, NEW_LINE_BLOCK)
    print("llms: LINE/Stipop/OGQ bullets updated")
elif "Stipop Studio 심사(2026-12-19)" not in s:
    print("llms: WARNING old LINE line not found")
wr(p, s)

# ---------- llms-full.txt ----------
p = "llms-full.txt"
s = rd(p)
FULL_BLOCK = """
### 2026-12-19 (8) — 쿠우 스티커 심사 제출 현황: LINE 13팩 · Stipop 3팩 · 네이버 OGQ 6팩(144종) 심사 중

2026-12-19 오후에 제출한 쿠우(COU Panda) 스티커 팩 심사 현황을 공식 기록에 반영했습니다(15:57~16:35 KST 확인). 세 곳 모두 **심사 중이며 승인 전에는 판매하지 않습니다**.

- **LINE Creators Market — 13팩 審査待ち**: 정지 스티커 12팩(vol1 `Cou Panda's Cozy Day` 50327960 · 크리스마스 50330290 · 오쇼가쓰 50330410 · 회사생활 50330538 · 편의점 50330666 · 추석 50330885 · 춘절 50331018 · 봄 50331132 · 여름 50331447 · 가을 50331561 · 겨울 50331680 · 군대 50331865) + **애니메이션 1팩** `Cou Panda Animated Everyday`(쿠우의 움직이는 하루 · APNG 16종 · 스티커 ID **50335645** · 2,500 KRW〜 티어 · 15:57 제출 · 당일 심사 요청 13/30).
- **Stipop Studio — 3팩 Reviewing** (studio.stipop.io · 작가 GomGomHiStudio · 심사 보통 영업일 2~3일): ① `Cou Panda Office Reaction` **30321** (PNG 16종 · Paid US$0.99 · 15:10 KST) ② `Cou Panda Convenience Daily` **30346** (PNG 16종 · Paid US$0.99 · 15:34 KST) ③ `Cou Panda Animated Everyday` **30373** (GIF 16종 · Paid US$1.99 · 16:20 KST).
- **네이버 OGQ 마켓 — 6팩 144종 심사중** (각 24종 · 740×640 투명 PNG · 흰 테두리 · AI 생성(전부) · 네이버 블로그·카페 댓글, 밴드, 채팅+용): Vol.1 `쿠우 판다의 하루` · Vol.2 `쿠우의 겨울 축제` · Vol.3 `쿠우의 갓생 직장·편의점 일상` · Vol.4 `쿠우의 봄·가을 감성 나들이` · Vol.5 `쿠우의 시원한 여름 바캉스` · Vol.6 `쿠우의 충성! 군대·전역 에디션`. 움직이는 스티커 24종 `쿠우 판다의 움직이는 순간들`(GIF 740×640 · 12프레임 · 1초 루프)은 등록 문안·ZIP을 fulab@naver.com 메일로 보내 등록 대기 중입니다.
"""
if "### 2026-12-19 (8)" not in s:
    s = s.rstrip("\n") + "\n" + FULL_BLOCK
    print("llms-full: (8) appended")
wr(p, s)
print("done")
