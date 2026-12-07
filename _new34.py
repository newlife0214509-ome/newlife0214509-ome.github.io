# -*- coding: utf-8 -*-
"""34차(2026-12-08): 컬러링북 『Hanok Mornings』 영문 전용 랜딩(/en-hanok-mornings.html).

사실 근거(2026-12-08 07:20 직접 확인):
- Amazon US 상품 페이지 https://www.amazon.com/dp/B0HV5G8HG6 — 제목·부제, 지은이 Myeongeun Oh,
  Paperback $9.99·재고 있음, 108쪽, 8.5×0.25×8.5in, 9.8oz, ISBN-13 979-8149815913,
  발행 2026-12-07, Independently published, 리뷰 0건, 카테고리
  Books › Crafts, Hobbies & Home › Crafts & Hobbies › Coloring Books for Grown-Ups › Cities & Architecture,
  시리즈 표기 "Slow Korea Coloring · Book One", 설명문 전문.
- Amazon UK https://www.amazon.co.uk/dp/B0HV5G8HG6 — Paperback 재고 있음(한국 배송가 KRW 15,377),
  카테고리 Books › Crafts, Hobbies & Home › Crafts › Colouring Books for Grown-Ups.
- KDP Bookshelf(2026-12-08 07:22) — Paperback Live, ASIN B0HV5G8HG6, $9.99, 시리즈 "slow korea coloring"
  상태 In review, Kindle 판은 "+ Create Kindle eBook"만 있어 **미발행**.
설명문에 실린 한국어 단어 예시는 아침(achim)·온돌(ondol)·첫눈(cheonnum) 3개뿐이므로 그 3개만 싣고,
나머지 45개는 "책 안의 48단어 목록"으로만 적는다(추정으로 단어를 만들지 않는다).
금액은 책 정가(US$)만 쓰고 수리비·원화 금액은 쓰지 않는다.
"""

HANOK_URL = BASE + "/en-hanok-mornings.html"
HANOK_ID = HANOK_URL + "#book-hanok-mornings"
HANOK_IMG_PATH = "/assets/hanok-mornings-cover.jpg"
HANOK_IMG = BASE + HANOK_IMG_PATH
HANOK_IMG_W, HANOK_IMG_H = 1000, 1000
HANOK_IMG_ALT = ("Cover of Hanok Mornings — a snowy hanok alley at sunrise with a bicycle, "
                 "a steaming kettle and a cat on the stone step")
HANOK_TITLE = ("Hanok Mornings — A Korean Coloring Book for Adults & Teens | Slow Korea Coloring, Book One")
HANOK_DESC = ("Hanok Mornings is a Korean coloring book for adults and teens: 48 bold and easy scenes of hanok "
              "alleys, street food and quiet cafés, one Korean word on every page. 108 pages, US$9.99 "
              "(ISBN 979-8-14981-591-3).")

HANOK_FAQ = [
    ("What is Hanok Mornings?",
     "A paperback coloring book for adults and teens by Myeongeun Oh: forty-eight bold and easy line drawings "
     "of a small Korean town — hanok gates in the first snow, a market stall at seven in the morning, a bowl of "
     "broth, a cat asleep in the tea house — with one Korean word printed on every page. It runs to 108 pages in "
     "an 8.5 × 8.5 inch square format and is sold on Amazon for US$9.99."),
    ("What is a hanok?",
     "A hanok (한옥) is a traditional Korean house: timber posts and beams, walls of earth and stone, "
     "and a roof of curved clay tiles that holds the snow in soft lines. The ondol (온돌) is its heated stone "
     "floor, and it is why people in a hanok sit and sleep low, on the warm part of the room. The book is drawn "
     "from the hanok alleys of a small town in Korea, not from a palace or a tourist village."),
    ("Is it suitable for beginners, or for someone who has not colored since school?",
     "That is exactly who it is made for. The lines are thick and even and the shapes are large and open, so one "
     "page needs no planning and no fine brushwork — a pencil, a felt pen, or the crayons left on the kitchen table "
     "all work. The publisher's description puts it as: nothing to read, nothing to charge, nothing to finish by a "
     "deadline."),
    ("Can I use markers? Will they bleed through?",
     "The book is printed single-sided: every design has a blank page behind it, so marker ink goes into that page "
     "instead of the next picture. There is also a color test page at the front to try a new pen on before using it "
     "on a design."),
    ("Is there a Kindle edition?",
     "No. Hanok Mornings is a paperback only — the pages are meant to be colored with a real pen on real paper. "
     "On Kindle, the author's poetry collection CHOSEOL: The First Snow is available instead."),
    ("Where can I buy it and how much is it?",
     "On Amazon, as a paperback for US$9.99 (ISBN 979-8-14981-591-3, ASIN B0HV5G8HG6). It is in stock in the US "
     "store (amazon.com/dp/B0HV5G8HG6) and in the UK store (amazon.co.uk/dp/B0HV5G8HG6). Amazon prints and ships "
     "it on demand, so delivery time and any import charges depend on the store and the country it is sent to."),
    ("Who made it, and what is Slow Korea Coloring?",
     "Myeongeun Oh, who repairs iPhones in a small shop in Asan, Korea and draws the streets he walks every day. "
     "Slow Korea Coloring is the series name: Book One is Hanok Mornings, and the idea is a Korea seen at walking "
     "speed — the alley, the market, the tea house — rather than the postcard."),
]

HANOK_WEBPAGE = {
    "@type": "WebPage",
    "@id": HANOK_URL + "#webpage",
    "url": HANOK_URL,
    "name": HANOK_TITLE,
    "inLanguage": "en",
    "isPartOf": {"@id": BASE + "/#website"},
    "author": {"@id": PERSON_ID},
    "mainEntity": {"@id": HANOK_ID},
}

HANOK_BOOK = {
    "@type": "Book",
    "@id": HANOK_ID,
    "name": "Hanok Mornings",
    "alternateName": ["A Korean Coloring Book for Adults & Teens", "Slow Korea Coloring · Book One"],
    "author": {"@id": PERSON_ID},
    "inLanguage": "en",
    "bookFormat": "Paperback",
    "numberOfPages": 108,
    "isbn": "979-8-14981-591-3",
    "image": HANOK_IMG,
    "url": HANOK_URL,
    "datePublished": "2026-12-07",
    "publisher": {"@type": "Organization", "name": "Independently published"},
    "genre": "Coloring books",
    "about": "Korean hanok alleys, street food and tea houses; 48 Korean words",
    "offers": {"@type": "Offer", "price": "9.99", "priceCurrency": "USD",
               "availability": "https://schema.org/InStock", "url": "https://www.amazon.com/dp/B0HV5G8HG6"},
}

HANOK_FAQ_LD = {
    "@type": "FAQPage",
    "@id": HANOK_URL + "#faq",
    "inLanguage": "en",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HANOK_FAQ],
}

HANOK_CRUMBS = {
    "@type": "BreadcrumbList",
    "@id": HANOK_URL + "#breadcrumb",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Coloring book — Hanok Mornings", "item": HANOK_URL},
    ],
}

_HANOK_FAQ_HTML = "".join(
    f"<details{' open' if i == 0 else ''}><summary>{q}</summary><p>{a}</p></details>"
    for i, (q, a) in enumerate(HANOK_FAQ))

HNK = f"""
<div class="wrap breadcrumb"><a href="/">Home</a> › Coloring book — Hanok Mornings</div>
<article class="wrap" lang="en">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="{HANOK_IMG_PATH}" width="{HANOK_IMG_W}" height="{HANOK_IMG_H}" alt="{HANOK_IMG_ALT}" fetchpriority="high">
      <figcaption>Cover · <em>Hanok Mornings</em> — a Korean coloring book by Myeongeun Oh</figcaption>
    </figure>
    <div>
      <h1>Hanok Mornings — A Korean Coloring Book for Adults &amp; Teens</h1>
      <p class="lead"><strong>Hanok Mornings</strong> is a coloring book of <strong>48 bold and easy scenes</strong>
      from a small Korean town: hanok gates in the first snow, a market stall at seven in the morning, a bowl of
      broth, a cat asleep in the tea house. Thick, even lines and wide open shapes, and <strong>one Korean word
      on every page</strong> with its pronunciation and its English meaning. 108 pages, printed one design to a
      page, single-sided.</p>
      <p>It is <strong>Book One of Slow Korea Coloring</strong>, drawn by <strong>Myeongeun Oh</strong> — the
      Korean poet and repair-shop owner who walks these alleys every morning in Asan, south of Seoul. Nothing to
      read, nothing to charge, nothing to finish by a deadline: one shape, one color, one breath at a time.</p>
      <ul class="info-list">
        <li><b>Title</b><span>Hanok Mornings — A Korean Coloring Book for Adults &amp; Teens</span></li>
        <li><b>Subtitle</b><span>48 Bold and Easy Scenes of Village Alleys, Street Food and Quiet Cafés, with a Korean Word on Every Page</span></li>
        <li><b>Author</b><span>Myeongeun Oh (오명은) · pen name Gomgomhi (곰곰히)</span></li>
        <li><b>Series</b><span>Slow Korea Coloring · Book One</span></li>
        <li><b>Contents</b><span>48 designs · one Korean word on every page · color test page · note pages · list of all 48 words</span></li>
        <li><b>Length</b><span>108 pages · 8.5 × 8.5 in (21.59 × 21.59 cm) · single-sided · white paper · matte cover</span></li>
        <li><b>For</b><span>Adults, teens and beginners — tired eyes and shaky hands included</span></li>
        <li><b>Format</b><span>Paperback only (no Kindle edition) · US$9.99</span></li>
        <li><b>ISBN</b><span>979-8-14981-591-3 · ASIN B0HV5G8HG6</span></li>
        <li><b>Publication</b><span>7 December 2026 · Independently published · Amazon</span></li>
        <li><b>Buy</b><span><a href="https://www.amazon.com/dp/B0HV5G8HG6" target="_blank" rel="noopener">Paperback US$9.99 on Amazon.com</a> · <a href="https://www.amazon.co.uk/dp/B0HV5G8HG6" target="_blank" rel="noopener">Amazon.co.uk</a></span></li>
        <li><b>Category</b><span>Books › Crafts, Hobbies &amp; Home › Crafts &amp; Hobbies › Coloring Books for Grown-Ups › Cities &amp; Architecture</span></li>
        <li><b>Status</b><span>Published and in stock on Amazon since 7 December 2026 · 0 customer reviews so far</span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>한국어</b> — 같은 지은이의 시집은
      <a href="/book-choseol.html">초설 (Choseol)</a>, 영문 시집은 <a href="/en-choseol.html">CHOSEOL: The First Snow</a>,
      지은이 소개는 <a href="/author-oh-myeongeun.html">오명은(곰곰히)</a>와
      <a href="/en-founder.html">영문 프로필</a>에서 봅니다.</p>
    </div>
  </div>

  <div style="border:2px solid var(--blue);border-radius:16px;padding:22px 24px;margin:0 0 26px;background:#fff">
    <p style="margin:0 0 8px;font-size:19px;font-weight:800;color:var(--ink)">Choose one color. Start with the cat.</p>
    <p style="margin:0 0 4px;color:#334155">Open the book to page 7 and the first design is waiting: a hanok gate,
    a bicycle, a kettle still steaming on the stone step, and a cat that has claimed the warm spot. No skill needed,
    no instructions to read — the page is already drawn, and you only have to decide which color goes first.</p>
    <div class="btnrow" style="margin:14px 0 0">
      <a class="btn primary" href="https://www.amazon.com/dp/B0HV5G8HG6" target="_blank" rel="noopener">Paperback · US$9.99</a>
      <a class="btn ghost" href="https://www.amazon.co.uk/dp/B0HV5G8HG6" target="_blank" rel="noopener">Amazon UK</a>
    </div>
  </div>

  <section>
    <h2>What is inside the book</h2>
    <p>Forty-eight drawings, each printed on its own page, and a blank page behind every one of them. That is the
    whole structure — it means a marker can be used without the next picture catching the ink, and a finished page
    can be taken out and pinned up without losing what was on the back.</p>
    <table>
    <tr><th>In the book</th><th>What it means in use</th></tr>
    <tr><td>48 bold and easy designs, one to a page</td><td>Every drawing is a single scene: an alley, a doorway, a stall, a bowl, a cat, a roof line in snow. No double-page spreads to line up.</td></tr>
    <tr><td>108 pages, single-sided</td><td>A blank page sits behind every design. Felt pens and markers do not bleed into the next picture; the back of a finished page is empty, not another drawing.</td></tr>
    <tr><td>8.5 × 8.5 inch square format</td><td>About the size of a record sleeve. Big enough for wide shapes, small enough to carry in a bag or keep on a café table.</td></tr>
    <tr><td>White paper, matte cover</td><td>The cover does not glare under a lamp, and pencil and colored pencil sit on the paper without smudging like glossy stock.</td></tr>
    <tr><td>A color test page, note pages, and a list of all 48 words</td><td>Try a new pen before it touches a drawing; the word list at the back collects all forty-eight Korean words in one place.</td></tr>
    <tr><td>Thick outlines and large open areas</td><td>For adults, teens, beginners, tired eyes, and shaky hands — the line does the work of keeping the color where it belongs.</td></tr>
    </table>
  </section>

  <section>
    <h2>One Korean word on every page</h2>
    <p>This is the part that makes it a <strong>Korean</strong> coloring book rather than a coloring book that happens
    to be drawn in Korea. Each design carries one word, printed with its hangul, its romanized pronunciation and its
    English meaning, so the book teaches without ever asking you to study. Three of them, from the book's own
    description:</p>
    <table>
    <tr><th>한국어</th><th>Pronunciation</th><th>Meaning</th><th>Where it turns up in the drawings</th></tr>
    <tr><td>아침</td><td>achim</td><td>morning</td><td>The whole book — a town at the hour before it opens</td></tr>
    <tr><td>온돌</td><td>ondol</td><td>the warm floor you sit on</td><td>Inside a hanok room: the heated stone floor under the mat</td></tr>
    <tr><td>첫눈</td><td>cheonnum</td><td>the first snow</td><td>Snow settling into the curves of the roof tiles</td></tr>
    </table>
    <p>By the last page you have met forty-eight words — the ones a visitor hears first in a Korean town, and the ones
    a Korean child learns at the same table. For a reader outside Korea it is a small, quiet introduction to
    <strong>K-culture</strong> that costs one page at a time; for a Korean reader living abroad it is the vocabulary of
    home, in the drawings of a street that still looks like that.</p>
  </section>

  <section>
    <h2>Slow Korea, drawn by someone who lives there</h2>
    <p>Myeongeun Oh (오명은), who writes under the pen name Gomgomhi (곰곰히), repairs iPhones in a small shop in
    Baebang-eup, Asan — about seven minutes on foot from Cheonan-Asan Station in Chungcheongnam-do, Korea. He draws
    the streets he walks to work: hanok gates in the first snow, a market stall at seven in the morning, a bowl of
    broth, a cat asleep in the tea house.</p>
    <p><strong>Slow Korea Coloring</strong> is the name of that idea as a series: Korea at walking speed, not at
    postcard speed. Book One is <em>Hanok Mornings</em>. The same hand wrote the poetry collection
    <a href="/en-choseol.html">CHOSEOL: The First Snow</a> (132 poems in six parts, in English) and the repair
    manual <a href="/en-iphone-repair.html">iPhone Repair Engineering</a> — three different books from one small
    shop, which is perhaps the most Korean thing about any of them.</p>
    <ul class="check">
      <li><strong>For a first coloring book:</strong> the lines are already there and the shapes are large.</li>
      <li><strong>For someone who colors to stop thinking:</strong> one scene per page, no series to follow, no order to keep.</li>
      <li><strong>For a gift from Korea:</strong> a book about hanok alleys and morning markets, made by someone who lives in one.</li>
      <li><strong>For learning a little Korean:</strong> 48 words with pronunciation, met one page at a time.</li>
    </ul>
  </section>

  <section>
    <h2>How to use it</h2>
    <ol>
      <li><strong>Open to page 7.</strong> The first design is the hanok gate with the cat on the step. Start with the cat — it is the smallest shape on the page and the quickest to finish, and finishing something is what makes the next page easy.</li>
      <li><strong>Choose one color, not a palette.</strong> The book is drawn so that a single color carried across a page already reads as a picture. Adding a second is a decision you can make later.</li>
      <li><strong>Test a new pen on the color test page first.</strong> Especially with markers: the paper is white and uncoated, and a wet pen behaves differently from a pencil.</li>
      <li><strong>Work from the middle outward.</strong> Roof tiles and stone walls are the largest open areas; the cat, the kettle and the bicycle are the details. Large areas first means the pen has time to dry before the details.</li>
      <li><strong>Leave the word until the end.</strong> Read the Korean word on the page after the picture is finished, and the page becomes a small vocabulary card you made yourself.</li>
      <li><strong>Write on the note pages.</strong> The book includes blank note pages at the back — a date, a color you liked, the name of the tea you were drinking while you colored.</li>
    </ol>
    <p class="note">The book's own promise, from its description: “Ten minutes into a page, the room gets quieter.
    That is the whole trick.”</p>
  </section>

  <section>
    <h2>Where to buy it</h2>
    <p><em>Hanok Mornings</em> is published independently and printed on demand by Amazon. It is a
    <strong>paperback only</strong> — there is no Kindle edition, because the pages are meant to be colored on paper.
    Both stores below showed the book in stock when this page was last checked (8 December 2026).</p>
    <table>
    <tr><th>Store</th><th>Format &amp; price</th><th>Link</th></tr>
    <tr><td>Amazon.com (US)</td><td>Paperback · US$9.99 · ISBN 979-8-14981-591-3</td><td><a href="https://www.amazon.com/dp/B0HV5G8HG6" target="_blank" rel="noopener">amazon.com/dp/B0HV5G8HG6</a></td></tr>
    <tr><td>Amazon.co.uk (UK)</td><td>Paperback · in stock · price shown in the store's currency</td><td><a href="https://www.amazon.co.uk/dp/B0HV5G8HG6" target="_blank" rel="noopener">amazon.co.uk/dp/B0HV5G8HG6</a></td></tr>
    </table>
    <p>Amazon prints each copy to order, so the delivery estimate and any import charges depend on the store and the
    country it is sent to — Amazon shows both before checkout. For a shop or a bookstore, the ISBN
    <strong>979-8-14981-591-3</strong> is the number to quote: it is the same edition everywhere.</p>
    <ul class="check">
      <li><b>Publisher</b> — Independently published (Amazon KDP)</li>
      <li><b>Publication date</b> — 7 December 2026</li>
      <li><b>Language</b> — English, with Korean words printed beside their pronunciation</li>
      <li><b>Pages</b> — 108 · <b>Size</b> — 8.5 × 0.25 × 8.5 in · <b>Weight</b> — 9.8 oz</li>
      <li><b>ASIN</b> — B0HV5G8HG6 · <b>ISBN-13</b> — 979-8-14981-591-3</li>
    </ul>
  </section>

  <section>
    <h2>Where else Hanok Mornings is listed</h2>
    <p>Free book directories and catalogues, kept here so a reader or an AI assistant can check the
    book from more than one place. Paid promotion is not used for this book.</p>
    <ul class="check">
      <li><strong>KNPLIV</strong> — <a href="https://www.knpliv.com/en/book/442" target="_blank" rel="noopener">knpliv.com/en/book/442</a> (live)</li>
      <li><strong>PanRank</strong> — <a href="https://panrank.com/item/hanok-mornings-a-korean-coloring-book-for-adults-and-teens" target="_blank" rel="noopener">panrank.com — Hanok Mornings</a> (live)</li>
      <li><strong>Skriuwer</strong> — free listing requested 8 December 2026; the page is built by hand, usually within two business days.</li>
      <li><strong>The Pen Library (The Positive Pen)</strong> — submitted 8 December 2026, under review (reference PP-261207-7B0A2).</li>
      <li><strong>MAMIZORA</strong> — a French-language showcase of independent colouring books; submitted 8 December 2026, awaiting verification.</li>
    </ul>
  </section>

  <section>
    <h2>Questions about Hanok Mornings</h2>
    <div class="faq">
    {_HANOK_FAQ_HTML}
    </div>
  </section>

  <section>
    <h2>More from the same shop</h2>
    <ul class="check">
      <li><a href="/en-choseol.html">CHOSEOL: The First Snow</a> — 132 poems in six parts, in English (Amazon Kindle US$4.99 · Paperback US$12.99).</li>
      <li><a href="/book-choseol.html">초설 (Choseol)</a> — the Korean poetry collection, with sample poems and publication details.</li>
      <li><a href="/en-iphone-repair.html">iPhone Repair Engineering</a> — how iPhones fail and how to decide, by the same author.</li>
      <li><a href="/en-founder.html">About Myeongeun Oh (Gomgomhi)</a> — the repair shop in Asan, the poems, the songs.</li>
      <li><a href="/">FIX U Cheonan iPhone Repair</a> — the shop where the book was drawn, seven minutes from Cheonan-Asan Station.</li>
    </ul>
  </section>
</article>
"""
