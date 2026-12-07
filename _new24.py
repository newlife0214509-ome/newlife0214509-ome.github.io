# -*- coding: utf-8 -*-
"""24차: 자작시집 『초설』(Choseol) — 픽스유 공식 사이트의 시집 페이지 /book-choseol.html.

근거(2026-12-05 개정판·등록본에서 직접 확인):
- 부크크 등록본 내지 `work/choseol-publish/초설-부크크-내문.pdf` = A5 160쪽(실제 면수 pypdf 확인),
  도서번호 715766 · 정가 15,000원 · 2026-12-04 심사요청(승인 대기, ISBN은 승인 후 부크크 발급).
- 유페이퍼 전자책 책키 356229 · 정가 6,500원 · 판매대기(승인대기), 등록 출간일 2026-12-19.
- 영문판 `work/choseol-english/` — Kindle ASIN B0HTKHCX8T · $4.99 · KDP Select(70%),
  Paperback ASIN B0HV2M4N6R · ISBN 979-8-14872-663-0 · $12.99 · 172면. 둘 다 2026-12-07 아마존에서 출간(Live).
  (구버전 임시 도서ID 표기는 2026-12-07 실제 ASIN으로 정정)
- 개정판 편집자의 말: 769편 → 시로 남은 215편으로 초판 → 다시 83편을 덜어내고 132편.
  6부 편수 11·25·31·25·24·16 = 132편, 부별 제사(題辭)는 부 표지에서 그대로 옮겼다.
- 인용한 시 3편은 개정판 본문과 대조해 그대로 옮겼다(「눈」 15쪽 · 「고양이별」 45쪽 · 「사랑의 문법」 100쪽).
구매 링크·국내 ISBN은 아직 없으므로 쓰지 않는다(승인 후 반영).
"""

_BOOK_PARTS = [
    ("1부", "첫눈이 오는 자리", 11, "눈은 아무도 모르게 내려와, 끝내 말하지 못한 것들을 하얗게 덮는다.",
     ["설상명 (雪上名)", "눈이 내리는 게 아니야", "눈", "백시(白時)", "첫눈"]),
    ("2부", "별의 생", 25, "보이는 것은 별이 아니라 아직 돌려받지 못한 대답.",
     ["별", "고양이별", "개밥바라기", "청야(靑夜)", "새벽 4시"]),
    ("3부", "계절의 중천", 31, "계절은 죽음과 부활의 오케스트라.",
     ["은행나무길, 저녁", "여름이 나를 먹는 방식", "장마", "초록색 부고", "雨中琉璃"]),
    ("4부", "사랑의 문법", 25, "닿아야 이어지는 접속사가 아니야.",
     ["아빠 전상서", "사랑의 문법", "소비기한", "상실 너머", "보호자"]),
    ("5부", "낮은 것들의 노래", 24, "삶은 언제나 사소한 것들의 편이다.",
     ["국물은 사랑보다 깊다", "손안의 바다", "굴국밥", "땀구멍", "시간의 수제선"]),
    ("6부", "시라는 이름", 16, "언어를 죽이고 태어난 상상.",
     ["걸어다니는 시", "계절의 중천", "미완(未完)", "시 이후", "무명의 공화국"]),
]

_PART_ROWS = "\n".join(
    f'<tr><td>{no}</td><td><b>{name}</b><br><span style="color:var(--muted);font-size:13.5px">'
    f'“{epi}”</span></td><td>{n}편</td><td>{" · ".join("「%s」" % t for t in titles)}</td></tr>'
    for no, name, n, epi, titles in _BOOK_PARTS)

_BOOK_POEMS = [
    ("눈", "2026.02.12 · 1부 첫눈이 오는 자리 · 15쪽",
     "아무도 모르게\n깃털처럼 웃고\n강철처럼 아프다\n떨어지는 게 아니다\n내가 끝내 말하지 못한 것들이\n먼저 와\n하얗게 나를 소거한다\n눈아"),
    ("고양이별", "2026.10.29 · 2부 별의 생 · 45쪽",
     "사랑은\n서로의 어둠에\n고독을 묻어두는 일\n별 하나와 별 하나가\n멀리 떨어져 반짝이는 것은\n서로를 다 알지 못하는 연유입니다\n그대를 사랑한다는 건\n빛지우개로 그대를 지우는 일이 아니라\n그대라는 고독 안에\n내 고독을 묻어두는 것\n오늘 밤도\n우리 사이엔\n건널 수 없는 빛들이 흐릅니다"),
    ("사랑의 문법", "2026.04.21 · 4부 사랑의 문법 · 100쪽",
     "닿아야 이어지는 접속사가 아니야\n손잡지 않고\n주어가 생략돼도 하나가 되는\n관계대명사\n끝내 문법을 몰라\n그래도\n오탈자 하나 없이\n너에게 도착해\n사 랑\n두 글자인데\n눈물이 먼저 알아봐\n글썽"),
]

_POEM_BLOCKS = "\n".join(
    f'<figure class="poem">\n  <h3>「{t}」</h3>\n  <blockquote class="verse">{v}</blockquote>\n'
    f'  <figcaption class="poem-date">{d} · 『초설』</figcaption>\n</figure>'
    for t, d, v in _BOOK_POEMS)

# 판본 표 — 2026-12-07 06:50 KST 확인값(부크크 심사·유페이퍼 승인대기·KDP 책장 Live).
# 28차(2026-12-07): 영문판 Kindle·Paperback가 아마존에서 Live가 되어 실제 ASIN·구매 링크를 넣는다.
_EDITIONS = [
    ("종이책 (POD)", "부크크", "A5 148×210mm · 160쪽 · 흑백 · 무선제본", "15,000원",
     "출간 심사 중 · 도서번호 715766"),
    ("전자책", "유페이퍼", "EPUB 2.0 · 표지·판권 포함", "6,500원",
     "출간 심사 중 · 책키 356229"),
    ("영문판 Kindle", "Amazon KDP", "EPUB3 · 132편 · KDP Select", "$4.99",
     "<b>출간</b> · ASIN B0HTKHCX8T · "
     "<a href=\"https://www.amazon.com/dp/B0HTKHCX8T\" target=\"_blank\" rel=\"noopener\">아마존에서 보기</a>"),
    ("영문판 Paperback", "Amazon KDP", "5.5×8.5 in · 172쪽 · 흑백", "$12.99",
     "<b>출간</b> · ISBN 979-8-14872-663-0 · "
     "<a href=\"https://www.amazon.com/dp/B0HV2M4N6R\" target=\"_blank\" rel=\"noopener\">아마존에서 보기</a>"),
]

_EDITION_ROWS = "\n".join(
    f"<tr><td><b>{name}</b></td><td>{platform}</td><td>{spec}</td><td>{price}</td><td>{status}</td></tr>"
    for name, platform, spec, price, status in _EDITIONS)

BOOK_LD = {
    "@type": "Book",
    "@id": BOOK_ID,
    "name": "초설",
    "alternateName": ["Choseol", "初雪", "CHOSEOL: The First Snow"],
    "author": {"@id": PERSON_ID},
    "inLanguage": "ko",
    "numberOfPages": 160,
    "bookFormat": "Paperback",
    "image": BOOK_IMG,
    "url": BOOK_URL,
    "datePublished": "2026-12-04",
    "genre": "시",
    "abstract": ("오명은(곰곰히)이 2024년 7월부터 2026년 12월까지 쓰레드 @5loveinus에 올린 글 769편에서 "
                 "시로 남은 215편으로 초판을 만들고, 다시 83편을 덜어내 132편으로 정선한 자작시집 개정판. "
                 "6부 160쪽, 한국어. 영문판 CHOSEOL: The First Snow(172쪽)는 2026년 12월 7일 "
                 "아마존 Kindle(ASIN B0HTKHCX8T)과 종이책(ISBN 979-8-14872-663-0)으로 출간되었다."),
    "mainEntityOfPage": {"@id": BOOK_URL + "#webpage"},
    "workExample": [
        {
            "@type": "Book",
            "name": "초설 (종이책)",
            "bookFormat": "Paperback",
            "inLanguage": "ko",
            "numberOfPages": 160,
            "author": {"@id": PERSON_ID},
        },
        {
            "@type": "Book",
            "name": "초설 (전자책)",
            "bookFormat": "EBook",
            "inLanguage": "ko",
            "author": {"@id": PERSON_ID},
        },
        {
            "@type": "Book",
            "name": "CHOSEOL: The First Snow (Kindle)",
            "alternateName": "A Collection of Poems",
            "bookFormat": "EBook",
            "inLanguage": "en",
            "numberOfPages": 172,
            "author": {"@id": PERSON_ID},
            "translator": {"@type": "Person", "name": "Gomgomhi"},
            "identifier": {"@type": "PropertyValue", "propertyID": "ASIN", "value": "B0HTKHCX8T"},
            "url": "https://www.amazon.com/dp/B0HTKHCX8T",
            "offers": {"@type": "Offer", "price": "4.99", "priceCurrency": "USD",
                       "availability": "https://schema.org/InStock"},
        },
        {
            "@type": "Book",
            "name": "CHOSEOL: The First Snow (Paperback)",
            "alternateName": "A Collection of Poems",
            "bookFormat": "Paperback",
            "inLanguage": "en",
            "numberOfPages": 172,
            "isbn": "979-8-14872-663-0",
            "author": {"@id": PERSON_ID},
            "translator": {"@type": "Person", "name": "Gomgomhi"},
            "identifier": {"@type": "PropertyValue", "propertyID": "ASIN", "value": "B0HV2M4N6R"},
            "url": "https://www.amazon.com/dp/B0HV2M4N6R",
            "offers": {"@type": "Offer", "price": "12.99", "priceCurrency": "USD",
                       "availability": "https://schema.org/InStock"},
        },
    ],
}

BOOK_CRUMBS = {
    "@type": "BreadcrumbList",
    "@id": BOOK_URL + "#breadcrumb",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "홈", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "시집 『초설』", "item": BOOK_URL},
    ],
}

# 26차(2026-12-06): 국문 시집 페이지에도 FAQPage 구조화 데이터를 둔다.
# 영문판 페이지(FAQPage 7문항)와 짝을 맞춰, 한국어로 묻는 질문("초설 어떤 시집", "초설 대표 시",
# "초설 어디서 사")에 AI 검색이 이 페이지를 근거로 답할 수 있게 한다.
# 답은 모두 이 사이트·등록본에서 확인한 값만 쓴다(판매량·별점·수상·국내 ISBN은 쓰지 않는다).
BOOK_FAQ = [
    ("『초설』은 어떤 시집인가요?",
     "오명은(곰곰히)이 2024년 7월 22일부터 2026년 12월 3일까지 쓰레드 @5loveinus에 올린 글 769편에서 "
     "시로 남은 132편을 골라 여섯 부로 묶은 자작시집입니다. 6부 132편, 종이책 160쪽(A5), 한국어입니다. "
     "2026년 12월 7일 현재 영문판은 아마존에서 출간되어 판매 중이고, 국문 종이책(부크크)·전자책(유페이퍼)은 출간 심사 중입니다."),
    ("제목 ‘초설’은 무슨 뜻인가요?",
     "초설(初雪)은 그해 처음 내리는 눈, 곧 첫눈입니다. 영문 제목은 CHOSEOL: The First Snow이고 1부 제목도 "
     "「첫눈이 오는 자리」입니다. 수록 시 「눈」의 “떨어지는 게 아니다 / 내가 끝내 말하지 못한 것들이 "
     "먼저 와 / 하얗게 나를 소거한다”처럼, 이 시집에서 눈은 덮는 것보다 드러내는 것에 가깝습니다."),
    ("대표 시는 무엇인가요?",
     "1부 「눈」(15쪽), 2부 「고양이별」(45쪽), 4부 「사랑의 문법」(100쪽) 세 편을 이 페이지에 전문으로 "
     "실었습니다. 「고양이별」은 “사랑은 서로의 어둠에 고독을 묻어두는 일”로, 「사랑의 문법」은 “닿아야 "
     "이어지는 접속사가 아니야”로 시작합니다. 세 편 모두 개정판 본문과 대조해 그대로 옮겼습니다."),
    ("어디서 살 수 있고 언제 나오나요?",
     "영문판은 2026년 12월 7일부터 아마존에서 판매 중입니다. Kindle $4.99(ASIN B0HTKHCX8T, "
     "amazon.com/dp/B0HTKHCX8T), Paperback $12.99(ISBN 979-8-14872-663-0, ASIN B0HV2M4N6R, "
     "amazon.com/dp/B0HV2M4N6R)입니다. 국내 종이책은 부크크(A5·160쪽·15,000원), 전자책은 "
     "유페이퍼(6,500원)로 2026년 12월 7일 현재 출간 심사를 받고 있고, 승인이 끝나면 상품 페이지 "
     "링크를 이 페이지에 답니다. 국내 종이책 ISBN은 부크크에서 승인 뒤 발급받아 판권지와 이 페이지에 "
     "함께 넣습니다."),
    ("영문판과 국문판은 무엇이 다른가요?",
     "같은 132편입니다. 영문판 CHOSEOL: The First Snow는 5.5×8.5인치 172쪽에 삽화 7점을 넣고 시 제목을 "
     "영문과 국문으로 나란히 두었으며, 옮긴이는 곰곰히(Gomgomhi)입니다. 국문판은 A5 160쪽에 삽화 6점입니다. "
     "두 판본의 제목과 구성은 국문 시집 페이지와 영문 시집 페이지를 hreflang으로 연결해 두었습니다."),
    ("시를 인용해도 되나요?",
     "이 페이지에 실린 「눈」·「고양이별」·「사랑의 문법」은 감상·서평·인용을 위해 전문을 공개했습니다. "
     "출처를 “오명은, 『초설』”로 밝히면 인용할 수 있습니다. 저작권은 지은이 오명은에게 있으며, 시집 전체를 "
     "그대로 다시 실어 배포하는 것은 안 됩니다."),
    ("AI로 만든 책인가요?",
     "시 132편은 오명은이 직접 쓴 것입니다. 표지와 삽화 6점, 영문 번역은 지은이의 지시 아래 AI 도구를 사용해 "
     "만들었고, 영문판 Amazon KDP 등록 정보에도 그렇게 밝혔습니다."),
]

BOOK_FAQ_LD = {
    "@type": "FAQPage",
    "@id": BOOK_URL + "#faq",
    "inLanguage": "ko-KR",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in BOOK_FAQ
    ],
}

BOOK = f"""
<div class="wrap breadcrumb"><a href="/">홈</a> › 시집 『초설』</div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="{BOOK_IMG_PATH}" width="{BOOK_IMG_W}" height="{BOOK_IMG_H}" alt="{BOOK_IMG_ALT}" fetchpriority="high">
      <figcaption>표지 · 『초설』(Choseol) — 오명은 자작시집</figcaption>
    </figure>
    <div>
      <h1>초설 (Choseol) — 오명은 자작시집</h1>
      <p class="lead">2024년 7월 22일부터 2026년 12월 3일까지 쓰레드 <a href="{BIZ['threads']}" target="_blank" rel="noopener me">@5loveinus</a>에
      올린 글 769편 가운데 시로 남은 <strong>132편</strong>을 골라 여섯 부로 묶은 자작시집입니다.
      제목 <strong>『초설』</strong>은 첫눈의 이름입니다. 6부 · 종이책 160쪽 · 한국어.</p>
      <ul class="info-list">
        <li><b>제목</b><span>초설 (Choseol · 初雪)</span></li>
        <li><b>지은이</b><span>오명은 (곰곰히 · Oh Myeong-eun)</span></li>
        <li><b>수록</b><span>자작시 132편 · 6부 · 삽화 6점</span></li>
        <li><b>분량</b><span>종이책 160쪽 (A5)</span></li>
        <li><b>판본</b><span>종이책(부크크 POD) · 전자책(유페이퍼) · 영문판(Amazon KDP)</span></li>
        <li><b>출간</b><span>영문판 2026년 12월 7일 아마존 출간 · 국내판(부크크·유페이퍼) 심사 중</span></li>
        <li><b>언어</b><span>한국어 · 영문판 <em>CHOSEOL: The First Snow</em></span></li>
        <li><b>구매</b><span><a href="https://www.amazon.com/dp/B0HTKHCX8T" target="_blank" rel="noopener">Kindle $4.99</a> · <a href="https://www.amazon.com/dp/B0HV2M4N6R" target="_blank" rel="noopener">Paperback $12.99</a> (Amazon)</span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>English</b> — <em>Choseol</em> (초설, “First Snow”) is a collection of
      132 poems by Oh Myeong-eun (pen name Gomgomhi), selected from 769 posts he published on Threads
      (@5loveinus) between July 2024 and December 2026. Six parts, 160 pages, in Korean. An English edition,
      <em>CHOSEOL: The First Snow — A Collection of Poems</em> (172 pages), is published on Amazon:
      <a href="https://www.amazon.com/dp/B0HTKHCX8T" target="_blank" rel="noopener">Kindle $4.99</a> ·
      <a href="https://www.amazon.com/dp/B0HV2M4N6R" target="_blank" rel="noopener">Paperback $12.99</a>.
      Cover and illustrations were made with AI image-generation tools.
      <a href="/en-founder.html">About the author (English)</a> ·
      <a href="/en-choseol.html">English edition page</a></p>
    </div>
  </div>

  <h2>책 소개</h2>
  <p>『초설』은 한 사람이 매일의 마음에 남긴 기록에서 시작되었습니다. 쓰레드에 올라온 769편을 처음부터 끝까지
  읽고, 소설 연재와 매장 소식, 음악·사진 이야기, 일상의 인사와 농담을 덜어내 시로 남은 215편으로 초판을
  만들었습니다. 개정판에서는 그 215편을 다시 읽어, 시보다 일기와 산문에 가까운 글, 같은 생각을 되풀이한 글,
  근황과 인사를 전하는 글 83편을 덜어내고 <strong>132편</strong>을 남겼습니다.</p>
  <p>남긴 작품도 손대지 않고 두지는 않았습니다. 산문처럼 길게 늘어진 행은 시의 호흡에 맞게 끊고, 연과 연 사이에
  숨을 넣었으며, 오탈자와 어색한 조사, 설명하듯 보태 넣은 문장을 정리했습니다. 시어와 은유, 정서에는 손대지
  않았습니다. 게시물 앞머리에 붙던 ‘자작시’ 표기와 서명, 해시태그는 작품 밖으로 옮겼습니다.</p>
  <p>여섯 부로 나눴습니다. 눈이 오는 자리, 별의 생, 계절의 중천, 사랑의 문법, 낮은 것들의 노래, 그리고
  시라는 이름. 각 부는 삽화 한 장과 한 줄의 제사(題辭)로 시작합니다. 시에는 별과 바다, 눈과 국물이 같은
  무게로 놓입니다. 우주의 어휘로 상실을 말하고, 뚝배기에서 끓는 된장찌개의 어휘로 사랑을 말합니다.</p>
  <p>종이책은 부크크 POD로 A5 판형·흑백 160쪽, 삽화 6점을 회색조로 넣어 만들었습니다. 전자책은 유페이퍼
  규격(EPUB 2.0)으로 같은 132편을 담았습니다. 표지와 삽화는 AI 이미지 생성 도구로 만들었습니다.</p>

  <h2>6부 구성</h2>
  <p class="sub" style="margin-bottom:14px">각 부의 제목과 제사, 편수, 대표 시입니다. 여섯 부를 합하면 132편입니다.</p>
  <table>
    <tr><th>부</th><th>제목 · 제사</th><th>편수</th><th>대표 시</th></tr>
    {_PART_ROWS}
    <tr><th colspan="2">합계</th><th>132편</th><th>6부 · 종이책 160쪽</th></tr>
  </table>

  <h2>출간 정보</h2>
  <p class="sub" style="margin-bottom:14px">2026년 12월 7일 기준입니다. 영문판 Kindle·Paperback는 아마존에서
  판매 중이고, 국내 종이책(부크크)·전자책(유페이퍼)은 출간 심사를 받고 있습니다. 국내판 구매 링크는
  승인된 뒤 이 페이지에 답니다.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:620px">
    <tr><th>판본</th><th>출판·등록</th><th>규격</th><th>정가</th><th>상태</th></tr>
    {_EDITION_ROWS}
  </table>
  </div>
  <p class="note" style="margin-top:14px">영문판 Kindle ASIN <strong>B0HTKHCX8T</strong>($4.99)과 Paperback ASIN
  <strong>B0HV2M4N6R</strong>($12.99)는 2026년 12월 7일 아마존에서 판매를 시작했습니다. 국내 종이책 ISBN은 부크크에서 무료 발급을 신청해 두었고, 승인 뒤 번호를 받으면
  판권지와 이 페이지에 함께 넣습니다. 그 전에는 ISBN을 적지 않습니다. 전자책은 유페이퍼 검수(2~3일) 뒤 제휴
  서점으로 전송됩니다. 영문판의 ISBN <strong>979-8-14872-663-0</strong>은 아마존 KDP가 발급한 종이책 ISBN입니다.
  표지와 차례 배치를 달리해 만든 편집용 PDF는 165쪽이고, 부크크에 올린 판매본 내지는 160쪽입니다.
  이 페이지의 쪽수와 인용 쪽번호는 판매본(160쪽) 기준입니다.</p>

  <h2>CHOSEOL: The First Snow — 영문판</h2>
  <p>같은 132편을 영어로 옮긴 판본입니다. 제목 <em>CHOSEOL: The First Snow</em>, 부제 <em>A Collection of
  Poems</em>, 지은이 Myeongeun Oh, 옮긴이 Gomgomhi. 5.5×8.5인치 172쪽에 부 표지와 삽화 7점(신작 프런티스피스
  포함)을 넣었고, 시 제목은 영문과 국문을 나란히 두었습니다.</p>
  <p style="margin:18px 0;font-family:Georgia,'Nanum Myeongjo',serif;font-size:17px;line-height:1.9;color:#1f2937">“Snow does not fall on us.<br>We fall into the snow.”</p>
  <p class="sub" style="margin-top:-10px">— 「It Is Not the Snow That Falls」 (「눈이 내리는 게 아니야」), 영문판 권두 인용</p>
  <ul class="info-list">
    <li><b>Kindle</b><span>$4.99 · KDP Select 등록 · ASIN B0HTKHCX8T · <a href="https://www.amazon.com/dp/B0HTKHCX8T" target="_blank" rel="noopener">아마존에서 보기</a></span></li>
    <li><b>Paperback</b><span>$12.99 · 172쪽 · ISBN 979-8-14872-663-0 · ASIN B0HV2M4N6R · <a href="https://www.amazon.com/dp/B0HV2M4N6R" target="_blank" rel="noopener">아마존에서 보기</a></span></li>
    <li><b>판매 범위</b><span>전 세계(All territories) · 2026년 12월 7일 출간</span></li>
  </ul>
  <p class="note" style="margin-top:12px">아마존 도서 페이지에서 바로 구매할 수 있습니다(Kindle ASIN B0HTKHCX8T · Paperback ASIN B0HV2M4N6R). 영문 프로필은
  <a href="/en-founder.html">Oh Myeong-eun (Gomgomhi)</a>에서, 영문판 6부 구성과 영문 시 3편 전문은
  <a href="/en-choseol.html">CHOSEOL: The First Snow 영문 페이지</a>에서 봅니다.</p>

  <h2>수록 시에서</h2>
  <p>개정판에 실린 시 세 편을 본문 그대로 옮깁니다.</p>
  {_POEM_BLOCKS}

  <h2>자주 묻는 질문</h2>
  <div class="faq">
    {''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(BOOK_FAQ))}
  </div>

  <h2>지은이</h2>
  <p>오명은은 충남 아산시 배방읍에서 아이폰·아이패드·맥북 수리점 <strong>픽스유 천안 아이폰수리점</strong>을
  운영하는 대표입니다. 곰곰히는 시를 쓰고 그 시로 노래를 만들 때 쓰는 필명으로, 쓰레드 프로필에
  <strong>“곰곰히 = 곰곰이 + 천천히”</strong>라고 적어 두었습니다. 2024년부터 쓴 시로 만든 노래는 유튜브
  <a href="{BIZ['youtube']}" target="_blank" rel="noopener me">@gomgomhi_music</a>에 있습니다.</p>
  <ul class="check">
    <li>인물 페이지 — <a href="/author-oh-myeongeun.html">오명은(곰곰히)</a> : 하는 일과 공식 채널, 글을 쓰는 방식</li>
    <li>영문 프로필 — <a href="/en-founder.html">Oh Myeong-eun (Gomgomhi)</a> : English profile</li>
    <li>시와 일상 — <a href="{BIZ['threads']}" target="_blank" rel="noopener me">쓰레드 @5loveinus</a></li>
    <li>자작시로 만든 노래 — <a href="{BIZ['youtube']}" target="_blank" rel="noopener me">유튜브 @gomgomhi_music</a></li>
    <li>공식 채널 전체 — <a href="/channels.html">채널 모음</a></li>
  </ul>

  <p class="note" style="margin-top:26px">이 페이지는 시집의 표지와 구성, 수록 시 일부, 판본별 출간 정보를 소개합니다.
  영문판의 구매 링크·ASIN·ISBN은 아마존 상품 페이지와 KDP 책장에서 확인한 값이고, 국내판 구매 링크와
  국내 ISBN은 출간 승인 뒤에 반영합니다. 확인되지 않은 값은 적지 않습니다. 작품의 저작권은 지은이
  오명은에게 있습니다.</p>

  <div class="cta" style="margin-top:36px">
    <h2>시집 이야기나 수리 문의는 전화로</h2>
    <p>매장은 연중무휴 · 평일 10:30~20:00 / 주말·공휴일 13:00~18:00입니다.</p>
    <div class="btnrow" style="justify-content:center;margin:0">
      <a class="btn ghost" href="{BIZ['booking']}" target="_blank" rel="noopener">네이버 예약</a>
      <a class="btn ghost" href="tel:+821082228289">전화 {BIZ['phone']}</a>
    </div>
  </div>
</article>
"""
