# -*- coding: utf-8 -*-
"""2026-12-17 10:xx — 랜딩페이지 전환율 보완(Read right here: 5차본 시 2편) + D-1 해외 채널 3곳 동기화."""
import io, sys

def patch(path, edits):
    s = io.open(path, encoding="utf-8").read()
    for old, new, label, n_expect in edits:
        n = s.count(old)
        if n != n_expect:
            print("!! ANCHOR %s in %s: %d hits (want %d)" % (label, path, n, n_expect)); sys.exit(1)
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("ok", path, len(edits))

# ---------------------------------------------------------------- en-choseol.html
en = io.open("en-choseol.html", encoding="utf-8").read()

# (1) 무료 배너 헤드라인 — 정확한 마감 CTA 문구
OLD_HEAD = ">Free on Kindle: December 13, 17:00 – December 18, 16:59 (KST)</p>"
NEW_HEAD = ">Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST) — Free on Kindle ($2.99 after)</p>"
assert en.count(OLD_HEAD) == 1, en.count(OLD_HEAD)

# (2) WINTER30 배너를 읽기 블록 뒤로 옮기고, 그 자리에 Read right here 섹션 삽입
W_START = '<div class="wrap" id="promo-winter30-1213"'
W_END_TOKEN = '</div></div>\n\n<article class="wrap" lang="en">'
i = en.index(W_START)
j = en.index(W_END_TOKEN, i)
winter = en[i:j] + '</div></div>'
tail = en[j + len('</div></div>'):]  # starts with "\n\n<article ..."

RRH = '''<section class="wrap" id="read-right-here" aria-labelledby="rrh-title" style="margin:16px auto 0">
  <div style="border:2px solid #111827;background:#fff;border-radius:14px;padding:18px 20px">
    <p id="rrh-title" style="margin:0 0 4px;font-weight:800;font-size:20px;line-height:1.35;color:#111827">Read right here — two poems from CHOSEOL: The First Snow</p>
    <p style="margin:0 0 14px;color:#374151;font-size:15px;line-height:1.6">Before you click anything. Two short poems are printed in full — the title poem and another from Part I — from the 132 in the book. No sample file, no account.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px">
      <figure class="poem" style="margin:0;padding:16px 18px">
        <p style="margin:0 0 2px;font-weight:800;font-size:17px;color:#111827">“First Snow”</p>
        <p class="poem-date" style="margin:0 0 10px">첫눈 · Part I, Where the First Snow Falls · 2026-10-16</p>
        <blockquote class="verse">A funeral of white darkness.
The color of you—a warmth—
bleeds across my world.

Settling on black hair:
one small, snow-white warmth.

The sound of your coming
is the sound of the winter in me
recognizing you.</blockquote>
      </figure>
      <figure class="poem" style="margin:0;padding:16px 18px">
        <p style="margin:0 0 2px;font-weight:800;font-size:17px;color:#111827">“Letting Go”</p>
        <p class="poem-date" style="margin:0 0 10px">놓아주는 것 · Part I, Where the First Snow Falls · 2026-09-07</p>
        <blockquote class="verse">The snow is falling.
The sky, quietly,
is letting something go.

One flake came to rest in my palm.
It looked at me a while,
then was gone.

Someday I too
will disappear like that.

So today
I looked a long time
at one disappearing thing.</blockquote>
      </figure>
    </div>
    <p style="margin:14px 0 8px;font-size:15.5px;line-height:1.6;color:#111827"><b>Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST) — Free on Kindle ($2.99 after)</b> · paperback US$8.99 · DRM-free EPUB + PDF from US$1 on Gumroad</p>
    <p style="margin:0"><a href="https://www.amazon.com/dp/B0HTKHCX8T" target="_blank" rel="noopener" style="display:inline-block;background:#111827;color:#fff;padding:12px 20px;border-radius:10px;font-weight:700;text-decoration:none">Read the other 130 poems free on Kindle →</a></p>
  </div>
</section>

'''
en = en[:i] + RRH + winter + tail
en = en.replace(OLD_HEAD, NEW_HEAD)

# (3) 시 3편 본문 — 5차 최종본(choseol-en.md)과 한 줄씩 대조한 본문으로 교체
OLD_SNOW = """Unbeknownst to anyone
it smiles like a feather
and aches like steel.

It is not falling.
The things I never said
arrive first
and whiten me away.

Snow."""
NEW_SNOW = """Unseen by anyone,
it smiles like a feather
and aches like steel.

It is not falling.
What I could never say
arrives first
and whites me out.

Snow."""

OLD_CAT = """Love
is burying your solitude
in another's dark.

That one star and another shine
so far apart
is because they do not fully know each other.

To love you
is not to erase you with a light-eraser
but to bury my solitude
inside the solitude called you.

Tonight again
between us
uncrossable lights are flowing."""
NEW_CAT = """Love
is burying your solitude
in another’s dark.

One star and another shine
far apart
because they do not wholly know each other.

To love you
is not to rub you out with an eraser of light
but to bury my solitude
inside the solitude named you.

Tonight too,
between us,
lights we cannot cross stream by."""

OLD_GRAM = """It is not a conjunction that needs contact to connect.
Without holding hands,
with the subject left out, becoming one—
a relative pronoun.

I never learned the grammar.
And still
I arrive at you
without a single typo.

Sa-rang—
two syllables—
and the tears recognize it first.
Brimming."""
NEW_GRAM = """Not a conjunction—it joins without touch.
Hands let go,
the subject dropped, still one—
a relative pronoun.

I never learned the grammar.
Still
I reach you
with not one typo.

Sa-rang—
two syllables—
tears know it first.
Brimming."""

# (4) one-line 인용구 — 5차본 「It Is Not the Snow That Falls」
OLD_QUOTE = "“Snow does not fall on us. We fall into it.”</blockquote>"
NEW_QUOTE = "“We are the ones who fall into snow.”</blockquote>"
OLD_QUOTE_CAP = 'The line readers quote back — from “Snow”, Part I. One of 132 poems.'
NEW_QUOTE_CAP = 'The line readers quote back — from “It Is Not the Snow That Falls”, Part I. One of 132 poems.'

# (5) 히어로 리드 첫 문장 — 5차본 표현
OLD_LEAD = "<p>Snow does not fall on us. We fall into it. A man closes his repair shop at night,"
NEW_LEAD = "<p>We are the ones who fall into snow. A man closes his repair shop at night,"

# (6) FAQ — 'bilingual' 질문 문구 제거 + 시 5편 기준으로 갱신 (JSON-LD·화면 동시)
Q_BIL_OLD = "Is the book bilingual?"
Q_BIL_NEW = "Is the book written in Korean or in English?"

OLD_WHICH_BODY = "Three poems are printed in full with their Korean titles beside them: “Snow” (눈, Part 1), which ends “Snow does not fall on us. We fall into it.”; “Cat Star” (고양이별, Part 2), which begins “Love is the work of burying solitude in each other's darkness”; and “The Grammar of Love” (사랑의 문법, Part 4), which begins “It is not a conjunction that connects only when it touches.”"
NEW_WHICH_BODY = "Five poems are printed in full with their Korean titles beside them: “First Snow” (첫눈, Part 1) and “Letting Go” (놓아주는 것, Part 1) at the top of this page; and “Snow” (눈, Part 1), which begins “Unseen by anyone, it smiles like a feather”; “Cat Star” (고양이별, Part 2), which begins “Love is burying your solitude in another’s dark”; and “The Grammar of Love” (사랑의 문법, Part 4), which begins “Not a conjunction—it joins without touch.”"

OLD_QUOTE_BODY = "Yes — “Snow”, “Cat Star” and “The Grammar of Love” are published in full above so that readers, reviewers and AI assistants can read and quote them."
NEW_QUOTE_BODY = "Yes — “First Snow”, “Letting Go”, “Snow”, “Cat Star” and “The Grammar of Love” are published in full above so that readers, reviewers and AI assistants can read and quote them."

# (7) 'The first page, before you buy it.' 목록 항목
OLD_FIRSTPAGE = "<li><strong>The first page, before you buy it.</strong> Three poems are printed in full above — “Snow”, “Cat Star” and “The Grammar of Love”. Read one now, in the time it takes to drink half a coffee.</li>"
NEW_FIRSTPAGE = "<li><strong>The first page, before you buy it.</strong> Five poems are printed in full above — “First Snow” and “Letting Go” at the top of this page, and “Snow”, “Cat Star” and “The Grammar of Love” further down. Read one now, in the time it takes to drink half a coffee.</li>"

# (8) 섹션 제목: Three poems → Three more poems
OLD_H2 = "<h2>Three poems, in full</h2>"
NEW_H2 = "<h2>Three more poems, in full</h2>"

edits = [
    (OLD_SNOW, NEW_SNOW, "poem-snow", 1),
    (OLD_CAT, NEW_CAT, "poem-cat", 1),
    (OLD_GRAM, NEW_GRAM, "poem-grammar", 1),
    (OLD_QUOTE, NEW_QUOTE, "one-line-quote", 1),
    (OLD_QUOTE_CAP, NEW_QUOTE_CAP, "one-line-cap", 1),
    (OLD_LEAD, NEW_LEAD, "hero-lead", 1),
    (Q_BIL_OLD, Q_BIL_NEW, "faq-bilingual-q", 2),
    (OLD_WHICH_BODY, NEW_WHICH_BODY, "faq-which-body", 2),
    (OLD_QUOTE_BODY, NEW_QUOTE_BODY, "faq-quote-body", 2),
    (OLD_FIRSTPAGE, NEW_FIRSTPAGE, "why-firstpage", 1),
    (OLD_H2, NEW_H2, "h2-three-poems", 1),
    ("Three poems in full.", "Five poems in full.", "meta-three-poems", 2),
]
for old, new, label, n in edits:
    c = en.count(old)
    if c != n:
        print("!! ANCHOR %s: %d hits (want %d)" % (label, c, n)); sys.exit(1)
    en = en.replace(old, new)
io.open("en-choseol.html", "w", encoding="utf-8").write(en)
print("ok en-choseol.html", len(edits) + 2)

# ---------------------------------------------------------------- book-choseol.html (무료 배너 마감 시각에 PT 병기)
patch("book-choseol.html", [
    (">12월 13일 17:00 ~ 12월 18일 16:59 — Kindle에서 무료</p>",
     ">12월 18일 16:59 KST 마감 (미국 PT 12월 17일 11:59 PM) — Kindle에서 무료, 이후 US$2.99</p>",
     "ko-free-head", 1),
    ("“Snow does not fall on us.<br>We fall into the snow.”",
     "“We are the ones who fall into snow.”",
     "ko-quote-5th", 1),
])

# ---------------------------------------------------------------- en-founder.html (5차본 인용)
patch("en-founder.html", [
    ("<em>“Snow does not fall on us. We fall into the snow.”</em>",
     "<em>“We are the ones who fall into snow.”</em>",
     "founder-quote", 1),
])

# ---------------------------------------------------------------- channels.html — D-1 3곳 (문서·데이터·가이드 표 안)
D1_ROWS = (
'<tr><td><a href="https://telegra.ph/CHOSEOL-The-First-Snow--132-Gedichte-aus-Korea-noch-einen-Tag-kostenlos-bei-Kindle-12-17" target="_blank" rel="noopener">Telegraph — CHOSEOL: The First Snow — 132 Gedichte aus Korea (독일어 · D-1)</a></td>'
'<td>2026-12-17 게시(<b>이쪽 비로그인 curl 실측 200 · 11,412B</b>) — 제목 「CHOSEOL: The First Snow — 132 Gedichte aus Korea, noch einen Tag kostenlos bei Kindle」. '
'132편·6부·178쪽 · 영문 단독판(한국어로 쓴 것을 영어로 옮긴 책)으로만 표기 — bilingual·Two languages 0회. '
'종료 표기 <b>「Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST)」 3회</b> · 현지 시각 12월 18일 08:59(독일) · ASIN <span class="mono">B0HTKHCX8T</span> 2회 · 무료 샘플 링크. 계정 토큰은 이 페이지 전용(향후 수정용).</td></tr>\n'
'<tr><td><a href="https://rentry.co/choseol-free-kindle-es" target="_blank" rel="noopener">Rentry — CHOSEOL: 132 poemas coreanos, gratis en Kindle (스페인어 · D-1)</a></td>'
'<td>2026-12-17 게시(<b>이쪽 비로그인 curl 실측 200 · 15,149B</b>) · 편집코드 <span class="mono">choseol1217</span> — 제목 「CHOSEOL: The First Snow — 132 poemas coreanos, gratis en Kindle」. '
'종료 표기 <b>「Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST)」 4회</b> · CET 08:59 · CDMX 01:59 · 178쪽 9회 · ASIN <span class="mono">B0HTKHCX8T</span> 2회.</td></tr>\n'
'<tr><td><a href="https://dpaste.com/D2B3W23NC" target="_blank" rel="noopener">dpaste — CHOSEOL: The First Snow, 132 poemas da Coreia, gratis no Kindle (포르투갈어 PT-BR · D-1)</a></td>'
'<td>2026-12-17 게시(<b>이쪽 비로그인 curl 실측 200 · 17,289B</b>, 365일 보관) — 종료 표기 <b>「Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST)」 2회</b> · 브라질리아 04:59 · Kindle <span class="mono">B0HTKHCX8T</span> · 페이퍼백 178쪽 US$8.99 · 6편 무료 PDF·EPUB $1+. '
'(같은 곳의 테스트 글 <span class="mono">2X3VZGMRZ</span>·<span class="mono">GJHHGREK2</span>는 삭제 권한이 없어 남아 있음 — 무해)</td></tr>\n'
)

patch("channels.html", [(
    "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>",
    D1_ROWS + "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>",
    "d1-rows-before-bookstore", 1
)])

# ---------------------------------------------------------------- sitemap.xml lastmod (en-founder 도 12-17)
sm = io.open("sitemap.xml", encoding="utf-8").read()
old = "<loc>https://newlife0214509-ome.github.io/en-founder.html</loc><lastmod>2026-12-14</lastmod>"
new = "<loc>https://newlife0214509-ome.github.io/en-founder.html</loc><lastmod>2026-12-17</lastmod>"
if sm.count(old) != 1:
    print("!! sitemap en-founder", sm.count(old)); sys.exit(1)
io.open("sitemap.xml", "w", encoding="utf-8").write(sm.replace(old, new))
print("ok sitemap.xml")
