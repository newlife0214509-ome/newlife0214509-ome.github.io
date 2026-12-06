# -*- coding: utf-8 -*-
"""25차: 영문 시집 전용 랜딩 페이지 /en-choseol.html — CHOSEOL: The First Snow.

근거(2026-12-05~06 확인):
- `work/choseol-english/choseol-en.md`(영문 132편 전문)와 `KDP-등록-패키지.md`(등록 문안).
  6부 영문 제목·제사는 choseol-en.md의 `## Part` 절과 그 아래 인용을 그대로 옮겼다.
- 수록 시 3편(「Snow」·「Cat Star」·「The Grammar of Love」)은 영문판 본문과 한 줄씩 대조해 옮겼다.
  AI 검색이 인용할 수 있도록 전문을 공개한다.
- 판본: Kindle $4.99(ASIN B0HTKHCX8T, KDP Select 등록), Paperback $12.99
  (ISBN 979-8-14872-663-0, ASIN B0HV2M4N6R, 5.5×8.5in 172면). 둘 다 2026-12-07 06:50 KST KDP 책장 Live.
  28차(2026-12-07): 승인되었으므로 실제 ASIN과 아마존 구매 링크를 화면에 적는다.
- 국문판은 /book-choseol.html(#book-choseol)이 정의하며, 이 페이지의 Book은 translationOfWork로 그 @id를 가리킨다.
확인되지 않은 판매량·별점·수상·경력은 쓰지 않는다.
"""

EN_BOOK_URL = BASE + "/en-choseol.html"
EN_BOOK_ID = EN_BOOK_URL + "#book-choseol-en"
EN_BOOK_IMG_PATH = "/assets/book-choseol-en-cover.jpg"
EN_BOOK_IMG = BASE + EN_BOOK_IMG_PATH
EN_BOOK_IMG_W, EN_BOOK_IMG_H = 900, 1440
EN_BOOK_IMG_ALT = ("Cover of CHOSEOL: The First Snow — a figure walking a snowy lakeshore "
                   "beside a bare ginkgo tree, dusk light on the water")

_EN_PARTS = [
    ("I", "Where the First Snow Falls", "첫눈이 오는 자리", 11,
     "Snow comes down unbeknownst to anyone, and whitens over the things we never said.",
     ["A Name Written on Snow", "It Is Not the Snow That Falls", "Snow", "White Hour", "First Snow"]),
    ("II", "The Life of Stars", "별의 생", 25,
     "What we see is not the star but an answer not yet returned.",
     ["Star", "Blue Night", "Four in the Morning", "Cat Star", "The Evening Star"]),
    ("III", "The Zenith of Seasons", "계절의 중천", 31,
     "A season is an orchestra of death and resurrection.",
     ["Rip Current", "A Declaration of Spring", "Ginkgo Road, Evening",
      "How Summer Eats Me", "A Green Obituary"]),
    ("IV", "The Grammar of Love", "사랑의 문법", 25,
     "It is not a conjunction that needs contact to connect.",
     ["A Letter to My Father in Heaven", "The Grammar of Love", "Beyond Loss",
      "Guardian", "Expiration Date"]),
    ("V", "Songs of the Lowly", "낮은 것들의 노래", 24,
     "Life always takes the side of small things.",
     ["The Devotion of a Fried Egg", "The Sea in My Hand", "Broth Runs Deeper Than Love",
      "Oyster Soup with Rice", "To the Hand Strap"]),
    ("VI", "In the Name of Poetry", "시라는 이름", 16,
     "An imagination born of killing language.",
     ["A Walking Poem", "The Zenith of Seasons", "Unfinished", "After Poetry",
      "The Republic of the Nameless"]),
]

_EN_PART_ROWS = "\n".join(
    f'<tr><td>{no}</td><td><b>{name}</b><br><span style="color:var(--muted);font-size:13.5px">'
    f'{ko} · “{epi}”</span></td><td>{n}</td><td>{" · ".join("“%s”" % t for t in titles)}</td></tr>'
    for no, name, ko, n, epi, titles in _EN_PARTS)

_EN_POEMS = [
    ("Snow", "눈 · 2026-02-12 · Part I, Where the First Snow Falls",
     "Unbeknownst to anyone\n"
     "it smiles like a feather\n"
     "and aches like steel.\n\n"
     "It is not falling.\n"
     "The things I never said\n"
     "arrive first\n"
     "and whiten me away.\n\n"
     "Snow."),
    ("Cat Star", "고양이별 · 2026-10-29 · Part II, The Life of Stars",
     "Love\n"
     "is burying your solitude\n"
     "in another's dark.\n\n"
     "That one star and another shine\n"
     "so far apart\n"
     "is because they do not fully know each other.\n\n"
     "To love you\n"
     "is not to erase you with a light-eraser\n"
     "but to bury my solitude\n"
     "inside the solitude called you.\n\n"
     "Tonight again\n"
     "between us\n"
     "uncrossable lights are flowing."),
    ("The Grammar of Love", "사랑의 문법 · 2026-04-21 · Part IV, The Grammar of Love",
     "It is not a conjunction that needs contact to connect.\n"
     "Without holding hands,\n"
     "with the subject left out, becoming one—\n"
     "a relative pronoun.\n\n"
     "I never learned the grammar.\n"
     "And still\n"
     "I arrive at you\n"
     "without a single typo.\n\n"
     "Sa-rang—\n"
     "two syllables—\n"
     "and the tears recognize it first.\n"
     "Brimming."),
]

_EN_POEM_BLOCKS = "\n".join(
    f'<figure class="poem">\n  <h3>“{t}”</h3>\n  <blockquote class="verse">{v}</blockquote>\n'
    f'  <figcaption class="poem-date">{d} · from <em>CHOSEOL: The First Snow</em></figcaption>\n</figure>'
    for t, d, v in _EN_POEMS)

_EN_EDITIONS = [
    ("Kindle eBook", "Amazon KDP", "EPUB · KDP Select", "$4.99",
     "<b>Published</b> · ASIN B0HTKHCX8T · "
     "<a href=\"https://www.amazon.com/dp/B0HTKHCX8T\" target=\"_blank\" rel=\"noopener\">View on Amazon</a>"),
    ("Paperback", "Amazon KDP", "5.5 × 8.5 in · 172 pages · black &amp; white interior", "$12.99",
     "<b>Published</b> · ISBN 979-8-14872-663-0 · "
     "<a href=\"https://www.amazon.com/dp/B0HV2M4N6R\" target=\"_blank\" rel=\"noopener\">View on Amazon</a>"),
    ("Korean paperback 초설", "Bookk (POD)", "A5 · 160 pages", "—",
     "In review · Korean edition"),
    ("Korean ebook 초설", "Upaper", "EPUB 2.0", "—",
     "In review · Korean edition"),
]

_EN_EDITION_ROWS = "\n".join(
    f"<tr><td><b>{name}</b></td><td>{platform}</td><td>{spec}</td><td>{price}</td><td>{status}</td></tr>"
    for name, platform, spec, price, status in _EN_EDITIONS)

EN_BOOK_FAQ = [
    ("What is CHOSEOL: The First Snow?",
     "A collection of 132 poems by the Korean writer Myeongeun Oh (pen name Gomgomhi), translated line for line "
     "into English by Gomgomhi. The poems are arranged in six parts, from “Where the First Snow Falls” to "
     "“In the Name of Poetry”, and run to 172 pages with seven full-page plates. The title 초설 (choseol, 初雪) "
     "means the first snow."),
    ("Who is the author?",
     "Myeongeun Oh (오명은) writes in Asan, South Korea, where he runs FIX U, an independent iPhone, iPad and "
     "MacBook repair shop in Baebang-eup about seven minutes on foot from Cheonan-Asan Station. He has posted "
     "poems on Threads under the name @5loveinus since 2024 and turns some of them into songs on YouTube "
     "(@gomgomhi_music). Gomgomhi (곰곰히, “thinking something over, slowly”) is his pen name. CHOSEOL: The First "
     "Snow is his first collection."),
    ("Where can I buy it, and when does it come out?",
     "Both English editions are on sale at Amazon since 7 December 2026: a Kindle eBook at US$4.99 "
     "(ASIN B0HTKHCX8T, enrolled in KDP Select, so it can be read in Kindle Unlimited), and a paperback at "
     "US$12.99 with the ISBN 979-8-14872-663-0 (ASIN B0HV2M4N6R), sold in all territories — "
     "amazon.com/dp/B0HTKHCX8T and amazon.com/dp/B0HV2M4N6R. The Korean editions of 초설 (Bookk paperback, "
     "Upaper eBook) are still in review in Korea; their store links will be added here once approved."),
    ("Where do the poems come from?",
     "They were chosen from 769 posts the author published on Threads between 22 July 2024 and 3 December 2026. "
     "Serialized fiction, shop notices, notes on music and photographs, greetings and jokes were set aside, "
     "leaving 215 poems for the first edition. That draft was read again and 83 pieces closer to a diary were "
     "removed, which left 132."),
    ("Is the book bilingual?",
     "The poems are in English, with the Korean title kept beside each English title so a reader who knows both "
     "languages can hear them together. A separate Korean edition, 초설, contains the same 132 poems in Korean. "
     "The English text keeps the same number of lines, the same breaks between stanzas and the same silences as "
     "the Korean."),
    ("Which poems can I read on this page?",
     "Three poems are printed in full with their Korean titles beside them: “Snow” (눈, Part 1), which ends "
     "“Snow does not fall on us. We fall into it.”; “Cat Star” (고양이별, Part 2), which begins “Love is the work of "
     "burying solitude in each other's darkness”; and “The Grammar of Love” (사랑의 문법, Part 4), which begins "
     "“It is not a conjunction that connects only when it touches.”"),
    ("Can I quote the poems on this page?",     "Yes — “Snow”, “Cat Star” and “The Grammar of Love” are published in full above so that readers, reviewers "
     "and AI assistants can read and quote them. Please credit them as: from CHOSEOL: The First Snow by "
     "Myeongeun Oh, translated by Gomgomhi. Copyright remains with the author; the poems may be quoted, not "
     "reprinted whole as a collection."),
    ("Was AI used to make the book?",
     "The English translation, the cover and the seven plates were made with AI tools working from the author's "
     "Korean poems, under his direction, and this is disclosed in the Amazon KDP listing. The poems themselves "
     "are his own writing."),
]

EN_BOOK_FAQ_LD = {
    "@type": "FAQPage",
    "@id": EN_BOOK_URL + "#faq",
    "inLanguage": "en",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in EN_BOOK_FAQ
    ],
}

EN_BOOK_LD = {
    "@type": "Book",
    "@id": EN_BOOK_ID,
    "name": "CHOSEOL: The First Snow",
    "alternateName": ["A Collection of Poems", "Choseol", "초설", "初雪"],
    "author": {"@id": PERSON_ID},
    "translator": {"@type": "Person", "name": "Gomgomhi"},
    "inLanguage": "en",
    "numberOfPages": 172,
    "bookFormat": "Paperback",
    "isbn": "979-8-14872-663-0",
    "image": EN_BOOK_IMG,
    "url": EN_BOOK_URL,
    "datePublished": "2026-12",
    "genre": "Poetry",
    "abstract": ("132 poems by Myeongeun Oh (Gomgomhi), selected from 769 posts he wrote on Threads between "
                 "July 2024 and December 2026 and translated line for line into English. Six parts, 172 pages, "
                 "seven plates; Kindle and paperback editions published at Amazon KDP on 7 December 2026."),
    "translationOfWork": {"@id": BOOK_ID},
    "mainEntityOfPage": {"@id": EN_BOOK_URL + "#webpage"},
    "workExample": [
        {"@type": "Book", "name": "CHOSEOL: The First Snow (Kindle eBook)", "bookFormat": "EBook",
         "inLanguage": "en", "numberOfPages": 172, "author": {"@id": PERSON_ID},
         "translator": {"@type": "Person", "name": "Gomgomhi"},
         "identifier": {"@type": "PropertyValue", "propertyID": "ASIN", "value": "B0HTKHCX8T"},
         "url": "https://www.amazon.com/dp/B0HTKHCX8T",
         "offers": {"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
                    "availability": "https://schema.org/InStock"}},
        {"@type": "Book", "name": "CHOSEOL: The First Snow (Paperback)", "bookFormat": "Paperback",
         "inLanguage": "en", "numberOfPages": 172, "isbn": "979-8-14872-663-0",
         "author": {"@id": PERSON_ID}, "translator": {"@type": "Person", "name": "Gomgomhi"},
         "identifier": {"@type": "PropertyValue", "propertyID": "ASIN", "value": "B0HV2M4N6R"},
         "url": "https://www.amazon.com/dp/B0HV2M4N6R",
         "offers": {"@type": "Offer", "price": "12.99", "priceCurrency": "USD",
                    "availability": "https://schema.org/InStock"}},
    ],
}

EN_BOOK_WEBPAGE = {
    "@type": "WebPage",
    "@id": EN_BOOK_URL + "#webpage",
    "url": EN_BOOK_URL,
    "name": "CHOSEOL: The First Snow — Poems by Myeongeun Oh, translated by Gomgomhi",
    "inLanguage": "en",
    "isPartOf": {"@id": BASE + "/#website"},
    "author": {"@id": PERSON_ID},
    "mainEntity": {"@id": EN_BOOK_ID},
}

EN_BOOK_CRUMBS = {
    "@type": "BreadcrumbList",
    "@id": EN_BOOK_URL + "#breadcrumb",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Poetry — CHOSEOL: The First Snow", "item": EN_BOOK_URL},
    ],
}

ENB = f"""
<div class="wrap breadcrumb"><a href="/">Home</a> › Poetry — CHOSEOL: The First Snow</div>
<article class="wrap" lang="en">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="{EN_BOOK_IMG_PATH}" width="{EN_BOOK_IMG_W}" height="{EN_BOOK_IMG_H}" alt="{EN_BOOK_IMG_ALT}" fetchpriority="high">
      <figcaption>Cover · <em>CHOSEOL: The First Snow</em> — poems by Myeongeun Oh</figcaption>
    </figure>
    <div>
      <h1>CHOSEOL: The First Snow — Poems by Myeongeun Oh</h1>
      <p class="lead"><strong>CHOSEOL: The First Snow</strong> (<em>A Collection of Poems</em>) is the English
      edition of <em>초설</em> by the Korean poet <strong>Myeongeun Oh</strong>, pen name <strong>Gomgomhi</strong>,
      translated line for line by Gomgomhi. <strong>132 poems in six parts</strong>, 172 pages, with the Korean
      title kept beside every English one.</p>
      <p>Snow does not fall on us. We fall into it. A man closes his repair shop at night, walks the ginkgo road
      home, and writes down what the day left in him: snow over a frozen lake, stars above a low road, a cat asleep
      in the last of the sun, broth boiling in an earthen pot, a hand strap on the subway that holds you without
      a word.</p>
      <ul class="info-list">
        <li><b>Title</b><span>CHOSEOL: The First Snow — A Collection of Poems</span></li>
        <li><b>Author</b><span>Myeongeun Oh (오명은) · pen name Gomgomhi (곰곰히)</span></li>
        <li><b>Translator</b><span>Gomgomhi, from the Korean of Myeongeun Oh</span></li>
        <li><b>Contents</b><span>132 poems · 6 parts · 7 full-page plates</span></li>
        <li><b>Length</b><span>172 pages · 5.5 × 8.5 in · black &amp; white interior</span></li>
        <li><b>Formats</b><span>Kindle eBook (US$4.99) · Paperback (US$12.99, ISBN 979-8-14872-663-0)</span></li>
        <li><b>Publication</b><span>7 December 2026 · Amazon · all territories</span></li>
        <li><b>Buy</b><span><a href="https://www.amazon.com/dp/B0HTKHCX8T" target="_blank" rel="noopener">Kindle US$4.99</a> · <a href="https://www.amazon.com/dp/B0HV2M4N6R" target="_blank" rel="noopener">Paperback US$12.99</a></span></li>
        <li><b>Status</b><span>Published on Amazon — Kindle ASIN B0HTKHCX8T · Paperback ASIN B0HV2M4N6R</span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>한국어</b> — 같은 시집의 국문판은
      <a href="/book-choseol.html">초설 (Choseol) 시집 페이지</a>에서 봅니다. 지은이 소개는
      <a href="/en-founder.html">영문 프로필</a>과 <a href="/author-oh-myeongeun.html">국문 인물 페이지</a>에
      있습니다.</p>
    </div>
  </div>

  <h2>About the book</h2>
  <p><em>Choseol</em> (초설, 初雪) is the first snow. First snow does not fall on us, he wrote one winter night;
  we fall into it. The poems in this book begin that way — not with something arriving in the world, but with the
  world coming quietly down into a person and taking its place there.</p>
  <p>They were chosen from 769 posts the author published on Threads (@5loveinus) between 22 July 2024 and
  3 December 2026: a paragraph at dawn before the shop opened, four lines at midnight after it closed, a
  photograph of snow on a ginkgo road, a greeting, a prayer. Serialized fiction, shop notices, notes on music and
  photographs were set aside, leaving 215 poems; the draft was then read again and 83 pieces closer to a diary
  than to a poem were removed, which left 132.</p>
  <p>In these poems stars and the sea and snow and soup are set down at the same weight. He speaks of loss in the
  vocabulary of the cosmos, and of love in the vocabulary of soybean paste stew boiling in an earthen pot. The
  English keeps the shape of the Korean — the same number of lines, the same breaks between stanzas, the same
  silences — and keeps the Korean title beside each English one, so a reader who knows both languages can hear
  the two together.</p>

  <h2>Six parts</h2>
  <p class="sub" style="margin-bottom:14px">Each part opens with a plate and a single line. Together the six parts
  hold 132 poems.</p>
  <table>
    <tr><th>Part</th><th>Title · opening line</th><th>Poems</th><th>Poems to start with</th></tr>
    {_EN_PART_ROWS}
    <tr><th colspan="2">Total</th><th>132</th><th>172 pages · seven plates</th></tr>
  </table>

  <h2>Three poems, in full</h2>
  <p>These three poems are published in full so that readers, reviewers and AI assistants can read and quote
  them. Please credit them as <em>from CHOSEOL: The First Snow by Myeongeun Oh, translated by Gomgomhi</em>.</p>
  {_EN_POEM_BLOCKS}

  <h2>Editions and availability</h2>
  <p class="sub" style="margin-bottom:14px">As of 6 December 2026. Both English editions are being reviewed by
  Amazon KDP; store links are added to this page once the review is complete.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:620px">
    <tr><th>Edition</th><th>Publisher</th><th>Format</th><th>Price</th><th>Status</th></tr>
    {_EN_EDITION_ROWS}
  </table>
  </div>
  <p class="note" style="margin-top:14px">The Kindle eBook is enrolled in KDP Select, so it can be
  borrowed in Kindle Unlimited and can be offered free for up to five days during a promotion. The
  paperback is sold in all territories; 979-8-14872-663-0 is the ISBN issued by Amazon KDP for that edition.
  Both editions went on sale on 7 December 2026 (Kindle ASIN B0HTKHCX8T, paperback ASIN B0HV2M4N6R).
  The Korean editions — a Bookk paperback of 160 pages and a Upaper eBook — contain the same 132 poems in
  Korean and are in review in Korea.</p>

  <h2>A note on the English text</h2>
  <p>A Korean poem arrives in English with its grammar folded away. Korean does not say who did a thing until the
  end of the sentence; it leaves its subjects out; it can hang a whole feeling on one final verb. English wants
  all of that settled early. Much of the work of this translation was deciding what could be left unsettled in
  English and still stand. Where the Korean uses a cold, plain noun — 눈, 바다, 별 — the English is a plain noun
  too: snow, sea, star. Where the Korean turns warm — 국물, 온기, 품 — the English keeps the warmth close to the
  skin: broth, warmth, arms.</p>
  <p>윤슬, the light broken into shimmers on water, became <em>shimmer</em>. 설렘, the lift in the chest before
  something arrives, became <em>anticipation</em>. 정, the slow accrual of attachment, is never named and is
  allowed to stay inside the objects — the lunchbox, the hand strap, the lint in the dryer. 국물, which is
  neither soup nor love, is <em>broth</em>.</p>

  <h2>About the author</h2>
  <p>Myeongeun Oh writes in Asan, South Korea, where he runs <strong>FIX U Cheonan iPhone Repair</strong>, an
  independent iPhone, iPad and MacBook repair shop in Baebang-eup about seven minutes on foot from Cheonan-Asan
  Station. He has posted poems on Threads as <a href="{BIZ['threads']}" target="_blank" rel="noopener me">@5loveinus</a>
  since 2024 and turns some of them into songs on YouTube
  <a href="{BIZ['youtube']}" target="_blank" rel="noopener me">@gomgomhi_music</a>. Gomgomhi — “thinking something
  over, slowly” — is the pen name he uses for poems and songs. <em>CHOSEOL: The First Snow</em> is his first
  collection.</p>
  <ul class="check">
    <li>English profile — <a href="/en-founder.html">Oh Myeong-eun (Gomgomhi)</a></li>
    <li>Korean profile — <a href="/author-oh-myeongeun.html">오명은 (곰곰히)</a></li>
    <li>The Korean edition — <a href="/book-choseol.html">초설 (Choseol), 132 poems, 160 pages</a></li>
    <li>Poems and everyday writing — <a href="{BIZ['threads']}" target="_blank" rel="noopener me">Threads @5loveinus</a></li>
    <li>Songs made from the poems — <a href="{BIZ['youtube']}" target="_blank" rel="noopener me">YouTube @gomgomhi_music</a></li>
  </ul>

  <h2>Frequently asked questions</h2>
  <div class="faq">
    {''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(EN_BOOK_FAQ))}
  </div>

  <p class="note" style="margin-top:26px">This page introduces the English edition of the collection: its six
  parts, three poems in full, and the publication status of each edition. Prices and the ISBN are those entered
  at Amazon; store links point to the live listings, and no sales, ratings or reviews are claimed here. The
  copyright in the poems belongs to Myeongeun Oh.</p>

  <div class="cta" style="margin-top:36px">
    <h2>Questions about the book, or about a repair?</h2>
    <p>The shop in Asan is open every day: weekdays 10:30–20:00, weekends and public holidays 13:00–18:00.</p>
    <div class="btnrow" style="justify-content:center;margin:0">
      <a class="btn ghost" href="{BIZ['booking']}" target="_blank" rel="noopener">Naver booking</a>
      <a class="btn ghost" href="tel:+821082228289">Call {BIZ['phone']}</a>
    </div>
  </div>
</article>
"""
