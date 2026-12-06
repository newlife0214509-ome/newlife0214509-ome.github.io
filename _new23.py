# -*- coding: utf-8 -*-
"""23차: 영문 인물 허브 /en-founder.html — 오명은(Oh Myeong-eun / 곰곰히 GOMGOMHI) 영문 프로필.

근거(2026-12-04 확인): 22차 인물 페이지와 같은 사실만 쓴다.
- 쓰레드 @5loveinus 프로필: 이름 오명은, 소개 "곰곰히 = 곰곰이+천천히", 링크 5개.
- YouTube @gomgomhi_music 채널 소개 "2024년부터 써온 자작시를 노래로 만듭니다." + 영상 제목.
- 매장 정보는 BIZ(사업자등록 기준) 값만 사용.
확인되지 않은 학력·수상·경력 연수·자격·매출은 쓰지 않는다. 금액도 쓰지 않는다.
"""

EN_PROFILE_URL = BASE + "/en-founder.html"

EN_FAQ = [
    ("Who is Oh Myeong-eun?",
     "Oh Myeong-eun (오명은) is the founder and owner of FIX U Cheonan iPhone Repair (픽스유 천안 아이폰수리점), "
     "an independent iPhone, iPad and MacBook repair shop in Baebang-eup, Asan-si, Chungcheongnam-do, Korea, "
     "about seven minutes on foot from Cheonan-Asan Station. He repairs devices himself and, under the pen name "
     "Gomgomhi, writes poems and turns them into songs."),
    ("What does the name Gomgomhi mean?",
     "Gomgomhi (곰곰히) is his pen name. On his Threads profile (@5loveinus) he explains it as "
     "“곰곰히 = 곰곰이 + 천천히” — thinking something over carefully, and slowly. The same profile describes his "
     "writing as words that resonate, the way rainwater gathers to make a sea."),
    ("Where is FIX U and how do I get there?",
     "2F #202, Pentapolis, 177-10 Gwangjang-ro, Baebang-eup, Asan-si, Chungcheongnam-do 31470, Korea. "
     "It is about 400 m from exit 1 of Cheonan-Asan Station (roughly seven minutes on foot) and about five minutes "
     "on foot from the Apple official service centre on the ninth floor of Galleria Center City. "
     "Open every day: weekdays 10:30–20:00, weekends and public holidays 13:00–18:00."),
    ("What can be repaired, and how long does it take?",
     "iPhone screen, battery, back glass, charging port, camera, speaker, microphone and buttons; water damage and "
     "mainboard repair; data recovery; iPad and MacBook repair; and used iPhone checks and buyback. Most iPhone "
     "repairs are finished the same day when the part is in stock, while iPads are usually ready the next evening. "
     "Repairs that need a board-level diagnosis or a part order take longer and the schedule is given at drop-off."),
    ("Is the device erased during repair?",
     "No — the shop does not erase a customer's device in order to repair it. When a device will not boot, the "
     "shop first tries to recover the data without erasing it, and tells the customer when a repair cannot be done "
     "without losing data before any work starts."),
    ("Where can I find his poems and songs?",
     "Songs made from his own poems are on YouTube at @gomgomhi_music, and poems and everyday writing are on Threads "
     "at @5loveinus. The channels are listed on this page and on the channel list of the official site."),
]

EN_FAQ_LD = {
    "@type": "FAQPage",
    "@id": EN_PROFILE_URL + "#faq",
    "inLanguage": "en",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in EN_FAQ
    ],
}

EN_PROFILE_LD = {
    "@type": "ProfilePage",
    "@id": EN_PROFILE_URL + "#profilepage",
    "url": EN_PROFILE_URL,
    "name": "Oh Myeong-eun (Gomgomhi) — Founder of FIX U Cheonan iPhone Repair",
    "inLanguage": "en",
    "primaryImageOfPage": {"@type": "ImageObject", "url": AUTHOR_IMG, "contentUrl": AUTHOR_IMG,
                           "width": AUTHOR_IMG_W, "height": AUTHOR_IMG_H, "caption": AUTHOR_IMG_ALT},
    "isPartOf": {"@id": BASE + "/#website"},
    "mainEntity": {"@id": PERSON_ID},
    "author": {"@id": PERSON_ID},
    "about": {"@id": PERSON_ID},
    # 24차: 같은 인물의 대표작(자작시집 『초설』). 작품 정의는 시집 페이지(#book-choseol)에 있다.
    "subjectOf": {"@type": "Book", "@id": BOOK_ID, "name": "초설", "url": BOOK_URL},
}

EN_CRUMBS = {
    "@type": "BreadcrumbList",
    "@id": EN_PROFILE_URL + "#breadcrumb",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "About the founder", "item": EN_PROFILE_URL},
    ],
}

_EN_LINKS = [
    ("Official website (FIX U)", BASE + "/", "Store information, repair guides and directions"),
    ("Korean profile (오명은)", "/author-oh-myeongeun.html", "The same person's profile in Korean"),
    ("Threads @5loveinus (personal)", BIZ["threads"], "Poems, everyday writing and shop stories"),
    ("Threads @loveinfixu (shop)", BIZ["threads_brand"], "The shop's own account"),
    ("YouTube @gomgomhi_music", BIZ["youtube"], "Songs made from his own poems since 2024"),
    ("Instagram @5loveinus (personal)", BIZ["insta_rep"], "Personal account"),
    ("Instagram @loveinfixu (shop)", BIZ["insta_fixu"], "Shop account"),
    ("Instagram @coucoffeeu (Coffee U)", BIZ["insta_cou"], "The café he also runs"),
    ("Naver blog (shop)", BIZ["blog"], "Shop news and repair notes"),
    ("GitHub newlife0214509-ome", BIZ["github"], "Official site source and public documents"),
    ("GitHub profile README", BIZ["github_profile"], "Bilingual profile on GitHub"),
    ("Telegraph — English profile", BIZ["telegraph23en"], "Public English profile"),
    ("Telegraph — Korean profile", BIZ["telegraph23ko"], "Public Korean profile of the English page"),
    ("Rentry — English profile", BIZ["rentry23en"], "Public English profile"),
    ("Poetry collection — Choseol (초설)", "/book-choseol.html", "132 poems, six parts, 160 pages, in Korean — and the English edition, CHOSEOL: The First Snow"),
    ("Technical book — iPhone Repair Engineering", "/en-iphone-repair.html", "How iPhones Fail and How to Decide — six parts, 25 chapters, 250 pages, ISBN 979-8-14935-557-0, in review at Amazon KDP"),
    ("Channel list (official site)", "/channels.html", "Every public channel in one place"),
]

_EN_ROWS = "\n".join(
    (f'<tr><td><a href="{u}" target="_blank" rel="noopener">{n}</a></td><td>{note}</td></tr>' if u.startswith("http")
     else f'<tr><td><a href="{u}">{n}</a></td><td>{note}</td></tr>')
    for n, u, note in _EN_LINKS)

ENF = f"""
<div class="wrap breadcrumb"><a href="/">Home</a> › About the founder (English)</div>
<article class="wrap">
  <h1>Oh Myeong-eun (Gomgomhi) — Founder of FIX U, iPhone Repair in Cheonan and Asan, Korea</h1>
  <div class="author-card">
    <img src="{AUTHOR_IMG_PATH}" width="{AUTHOR_IMG_W}" height="{AUTHOR_IMG_H}" alt="{AUTHOR_IMG_ALT}" fetchpriority="high">
    <div>
      <p class="lead"><strong>Oh Myeong-eun</strong> (오명은) runs <strong>FIX U Cheonan iPhone Repair</strong>
      (픽스유 천안 아이폰수리점), an independent iPhone, iPad and MacBook repair shop in Baebang-eup, Asan-si,
      Korea — about seven minutes on foot from Cheonan-Asan Station. He diagnoses and repairs devices himself and,
      under the pen name <strong>Gomgomhi</strong> (곰곰히), writes poems and turns them into songs.</p>
      <p class="note">This is the English profile of the person who writes the repair guides on this site.
      Facts that are not verified — education, awards, years of experience, revenue, review counts — are not
      stated here. The Korean version is <a href="/author-oh-myeongeun.html">오명은 (곰곰히) 인물 페이지</a>.</p>
    </div>
  </div>

  <h2>At a glance</h2>
  <ul class="info-list">
    <li><b>Name</b><span>Oh Myeong-eun (오명은) · pen name Gomgomhi (곰곰히 / GOMGOMHI)</span></li>
    <li><b>Role</b><span>Founder and owner, FIX U Cheonan iPhone Repair — opened November 2025</span></li>
    <li><b>Work</b><span>iPhone, iPad and MacBook repair · water damage and board-level repair ·
      data recovery · used iPhone checks and buyback</span></li>
    <li><b>Shop</b><span>2F #202, Pentapolis, 177-10 Gwangjang-ro, Baebang-eup, Asan-si,
      Chungcheongnam-do 31470, Korea</span></li>
    <li><b>Hours</b><span>Open every day · weekdays 10:30–20:00 · weekends and public holidays 13:00–18:00</span></li>
    <li><b>Writing</b><span>Poems since 2024, songs made from those poems, and a first collection, 초설 (Choseol), December 2026</span></li>
    <li><b>Also runs</b><span>Coffee U (커피유), a 24-hour unmanned café — a separate business</span></li>
  </ul>

  <h2>What he does at FIX U</h2>
  <p>FIX U is a small independent shop a short walk from Cheonan-Asan Station, the KTX stop between Seoul and
  Busan, and about five minutes on foot from the Apple official service centre at Galleria Center City. Genuine
  pulled parts are used by default, a customer's device is never erased in order to repair it, most iPhone repairs
  are finished the same day when the part is in stock, and iPads are usually ready the next evening. Warranty is
  two weeks for general parts and one month for mainboard work. Prices depend on model, condition and part supply,
  so they are quoted at drop-off rather than published.</p>
  <table>
    <tr><th>Repair area</th><th>What it covers</th><th>Guide</th></tr>
    <tr><td>iPhone hardware</td><td>Screen (glass, OLED/LCD panel, touch), battery, back glass, charging port,
        camera, speaker, microphone and buttons</td>
        <td><a href="/iphone-screen.html">screen</a> · <a href="/iphone-battery.html">battery</a> ·
        <a href="/iphone-back-glass.html">back glass</a> · <a href="/iphone-charging.html">charging</a></td></tr>
    <tr><td>Water damage and mainboard</td><td>Ultrasonic cleaning, corrosion and circuit repair, short tracing,
        component-level replacement and micro-soldering</td>
        <td><a href="/water-damage.html">water damage</a> ·
        <a href="/mainboard-power-short.html">mainboard</a></td></tr>
    <tr><td>Data recovery</td><td>Boot loops, black screens and devices that will not power on — recovering
        photos and messages without erasing the device where possible</td>
        <td><a href="/data-recovery.html">data recovery</a> ·
        <a href="/iphone-error-code-recovery.html">error codes</a></td></tr>
    <tr><td>iPad and MacBook</td><td>Screen, battery, charging port and bent housing; MacBook battery swelling,
        display, keyboard and liquid damage</td>
        <td><a href="/ipad.html">iPad</a> · <a href="/macbook.html">MacBook</a></td></tr>
    <tr><td>Used iPhones</td><td>Battery health, parts and service history, Activation Lock and IMEI checks before
        buying or selling; buyback of broken phones</td>
        <td><a href="/used-iphone-check.html">used iPhone check</a> ·
        <a href="/broken-phone-buyback.html">buyback</a></td></tr>
  </table>
  <p>Directions, parking and opening hours are on the <a href="/visit.html">visit page</a>; the full list of
  repair guides is on <a href="/services.html">services</a>.</p>

  <h2>Gomgomhi — poems that become songs</h2>
  <p>The YouTube channel <a href="{BIZ['youtube']}" target="_blank" rel="noopener me">@gomgomhi_music</a> introduces
  itself with a single line: <em>“2024년부터 써온 자작시를 노래로 만듭니다.”</em> — “Songs made from poems I have
  written since 2024.” He writes the lyrics from his own poems and builds the songs around them. Tracks include
  “Sigan-ui Sujeseon”, “Gaebapbaragi-byeol”, “Goyang-i-byeol”, “Ujung-yuri”, “Mulbineul-cheoreom”, “Neo-ui Jari”,
  “Ppuri-buteo” and “Sobigihan”.</p>
  <p>On Threads <a href="{BIZ['threads']}" target="_blank" rel="noopener me">@5loveinus</a> he explains the pen name
  as <strong>“곰곰히 = 곰곰이 + 천천히”</strong> — thinking something over carefully, and slowly — and describes his
  writing, in translation, as <em>“words that resonate, the way rainwater gathers to make a sea — poems by the owner
  of FIX U, the iPhone repair shop in Cheonan and Asan.”</em> In December 2026 he gathered the poems from that
  record — 215 of them in the first draft, then 132 after a final revision — into a first collection,
  <em>초설</em> (Choseol, “First Snow”): six parts, 160 pages, in Korean, sent to Bookk (paperback) and
  Upaper (ebook) for publication. The cover, the six parts and three of the poems are on the
  <a href="/book-choseol.html">Choseol page</a>, and the English edition has its own page with six parts and three poems in full:
  <a href="/en-choseol.html">CHOSEOL: The First Snow</a>. Poems and songs are a separate body of work from the repair
  guides.</p>

  <h2>CHOSEOL: The First Snow — the English edition</h2>
  <p>All 132 poems also appear in English as <strong>CHOSEOL: The First Snow — A Collection of Poems</strong>,
  translated line by line by Gomgomhi, with the Korean titles kept beside the English ones. The edition is
  5.5 × 8.5 inches, 172 pages, with seven full-page plates, published on Amazon on 7 December 2026:
  a Kindle eBook (US$4.99, enrolled in KDP Select) and a paperback (US$12.99, ISBN
  <strong>979-8-14872-663-0</strong>), sold in all territories.</p>
  <p>Both editions are <strong>live on Amazon</strong> — the Kindle eBook (ASIN B0HTKHCX8T) and the
  paperback (ASIN B0HV2M4N6R): <a href="https://www.amazon.com/dp/B0HTKHCX8T" target="_blank" rel="noopener">Kindle</a> ·
  <a href="https://www.amazon.com/dp/B0HV2M4N6R" target="_blank" rel="noopener">paperback</a>. The
  <a href="/en-choseol.html">CHOSEOL: The First Snow</a> (English edition page) lists the contents and three poems in full. The edition opens with two lines from
  one of the poems, 「It Is Not the Snow That Falls」: <em>“Snow does not fall on us. We fall into the snow.”</em></p>

  <h2>iPhone Repair Engineering — the technical book</h2>
  <p>Alongside the poems he wrote a technical book from the shop: <strong>iPhone Repair Engineering: How
iPhones Fail and How to Decide</strong> (Korean title 『아이폰 수리 엔지니어링 — 고장의 원리와 안전한 판단』).
It explains why iPhones fail — lithium-ion chemistry, OLED ageing and the display stack, USB-PD negotiation,
corrosion electrochemistry — and then how to decide what to check and where to stop. Six parts and 25 chapters,
50 diagrams, 43 photographs and 66 tables, with five appendices including a 120-entry symptom table and a
printable 30-minute used-iPhone inspection sheet of six stages and 60 checks.</p>
  <p>It is deliberately not a repair manual: no disassembly order, screw map, temperature, torque value or
voltage to inject is printed, and the boundary the book is built around is the moment a device is opened.
The English edition runs to 250 pages at 6 × 9 in, ISBN <strong>979-8-14935-557-0</strong>, and was submitted
to Amazon KDP on 6 December 2026 as a Kindle eBook (US$9.99, KDP Select) and a paperback (US$24.99); both
are <strong>in review</strong>. The Korean paperback (Bookk, A5 308 pages) and ebook (Upaper) followed the same
day. Errata and technical questions go to <a href="mailto:fulab@naver.com">fulab@naver.com</a>.
The six parts, its full chapter list and the errata policy are on the
<a href="/en-iphone-repair.html">iPhone Repair Engineering page</a>; the Korean page is
<a href="/book-iphone-repair.html">『아이폰 수리 엔지니어링』</a>.</p>

  <h2>Coffee U — a 24-hour unmanned café</h2>
  <p>He also runs <strong>Coffee U</strong> (커피유), a 24-hour unmanned café. It is a separate business from the
  repair shop, and its information is published on Instagram
  <a href="{BIZ['insta_cou']}" target="_blank" rel="noopener me">@coucoffeeu</a>.</p>

  <h2>How the guides on this site are written</h2>
  <ul class="check">
    <li><strong>Only what has been checked.</strong> Repair judgements rest on symptoms seen at the shop and on
    Apple support documents, cited with their document numbers.</li>
    <li><strong>No prices.</strong> Cost depends on model, condition and part supply, so no amount is posted; it is
    quoted when the device is dropped off.</li>
    <li><strong>No invented numbers.</strong> Ratings, review counts, repair counts and “number one” claims are not
    published anywhere on this site.</li>
    <li><strong>No overstatement.</strong> Hours that are not operated (after 20:00 and late at night) are stated
    as closed, and outcomes that cannot be guaranteed — such as successful data recovery — are not promised.</li>
    <li><strong>Dates for facts that can change.</strong> Measured distances and times are given with the date they
    were measured, so a later reader can see when they were last checked.</li>
  </ul>

  <h2>Official channels</h2>
  <p>Every address below is a channel he runs or a public document published under his name. Accounts with a
  similar name and a different address are not his.</p>
  <table>
    <tr><th>Channel</th><th>What it holds</th></tr>
    {_EN_ROWS}
  </table>

  <h2>Frequently asked questions</h2>
  <div class="faq">
    {''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(EN_FAQ))}
  </div>

  <div class="cta" style="margin-top:36px">
    <h2>Tell us the model and the symptom</h2>
    <p>We answer whether it can be repaired, how long it takes and what it costs before any work starts.
    Open every day, including weekends and public holidays.</p>
    <div class="btnrow" style="justify-content:center;margin:0">
      <a class="btn ghost" href="{BIZ['booking']}" target="_blank" rel="noopener">Naver booking</a>
      <a class="btn ghost" href="tel:+821082228289">Call {BIZ['phone']}</a>
    </div>
  </div>
  <p class="note" style="margin-top:22px">한국어 소개는 <a href="/author-oh-myeongeun.html">오명은(곰곰히) 인물 페이지</a>에서 봅니다.</p>
</article>
"""
