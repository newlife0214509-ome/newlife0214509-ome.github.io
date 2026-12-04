# -*- coding: utf-8 -*-
"""24차: 자작시집 『초설』(Choseol) — 픽스유 공식 사이트의 시집 페이지 /book-choseol.html.

근거(2026-12-04, 시집 원본 EPUB·PDF에서 직접 확인):
- 판권: 초설 / 지은이 오명은 (곰곰히) / 엮음·편집 곰곰히 / 초판 1쇄 발행 2026년 12월 4일, 전자책판 /
  수록 시 215편 / 표지·삽화 AI 이미지 생성 도구로 제작 / © 2026 오명은.
- 편집자의 말: 쓰레드 @5loveinus에 2024년 7월부터 2026년 12월까지 올라온 글 769편에서
  소설 연재·매장 소식·음악·사진·일상 글을 덜어내고 시로 남은 215편을 모음. 행갈이·띄어쓰기·문장부호는
  원문 그대로, 게시물 앞머리의 '자작시' 표기만 덜어냄.
- 6부 구성과 편수(첫눈이 오는 자리 13 · 별의 생 42 · 계절의 중천 58 · 사랑의 문법 43 ·
  낮은 것들의 노래 33 · 시라는 이름 26 = 215편), 부별 제사(題辭).
- 인용한 시 3편은 원문 그대로 옮겼다(「눈」·「고양이별」·「사랑의 문법」).
ISBN·출판사명·정가·판매량은 확인된 값이 없어 쓰지 않는다.
"""

_BOOK_PARTS = [
    ("1부", "첫눈이 오는 자리", 13, "눈은 아무도 모르게 내려와, 끝내 말하지 못한 것들을 하얗게 덮는다.",
     ["설상명 (雪上名)", "눈이 내리는게 아니야 우리가 눈에 내리는거지", "눈", "백시(白時)", "첫눈"]),
    ("2부", "별의 생", 42, "보이는 것은 별이 아니라 아직 돌려받지 못한 대답.",
     ["기도를 타고 유영하는 공기", "별이 멈춘 밤", "고양이별", "개밥바라기", "물병자리"]),
    ("3부", "계절의 중천", 58, "계절은 죽음과 부활의 오케스트라.",
     ["은행나무길, 저녁", "여름이 나를 먹는 방식", "장마", "가을이 오는 자리마다", "초록색 부고"]),
    ("4부", "사랑의 문법", 43, "닿아야 이어지는 접속사가 아니야.",
     ["그대여", "사랑의 문법", "연리지", "소비기한", "보호자"]),
    ("5부", "낮은 것들의 노래", 33, "삶은 언제나 사소한 것들의 편이다.",
     ["국물은 사랑보다 깊다", "손안의 바다", "굴국밥", "땀구멍", "시간의 수제선"]),
    ("6부", "시라는 이름", 26, "언어를 죽이고 태어난 상상.",
     ["삶이라는 종이 위를 걷는 걸어다니는 시", "계절의 중천", "미완(未完)", "시 이후", "무명의 공화국"]),
]

_PART_ROWS = "\n".join(
    f'<tr><td>{no}</td><td><b>{name}</b><br><span style="color:var(--muted);font-size:13.5px">'
    f'“{epi}”</span></td><td>{n}편</td><td>{" · ".join("「%s」" % t for t in titles)}</td></tr>'
    for no, name, n, epi, titles in _BOOK_PARTS)

_BOOK_POEMS = [
    ("눈", "2026.02.12 · 1부 첫눈이 오는 자리",
     "아무도 모르게\n깃털처럼 웃고\n강철처럼 아프다\n떨어지는 게 아니다\n내가 끝내 말하지 못한 것들이\n먼저 와\n하얗게 나를 소거한다\n눈아"),
    ("고양이별", "2026.10.29 · 2부 별의 생",
     "사랑은\n서로의 어둠에\n고독을 묻어두는 일\n별 하나와 별 하나가\n멀리 떨어져 반짝이는 것은\n서로를 다 알지 못하는 연유입니다\n그대를 사랑한다는 건\n빛지우개로 그대를 지우는 일이 아니라\n그대라는 고독 안에\n내 고독을 묻어두는 것\n오늘 밤도\n우리 사이엔\n건널 수 없는 빛들이 흐릅니다"),
    ("사랑의 문법", "2026.04.21 · 4부 사랑의 문법",
     "닿아야 이어지는 접속사가 아니야\n손잡지 않고\n주어가 생략되도 하나가 되는\n관계대명사\n끝내 문법을 몰라\n그래도\n오탈자 하나 없이\n너에게 도착해\n사 랑\n두 글자인데\n눈물이 먼저 알아봐\n글썽"),
]

_POEM_BLOCKS = "\n".join(
    f'<figure class="poem">\n  <h3>「{t}」</h3>\n  <blockquote class="verse">{v}</blockquote>\n'
    f'  <figcaption class="poem-date">{d} · 『초설』</figcaption>\n</figure>'
    for t, d, v in _BOOK_POEMS)

BOOK_LD = {
    "@type": "Book",
    "@id": BOOK_ID,
    "name": "초설",
    "alternateName": ["Choseol", "初雪"],
    "author": {"@id": PERSON_ID},
    "inLanguage": "ko",
    "numberOfPages": 243,
    "image": BOOK_IMG,
    "url": BOOK_URL,
    "bookFormat": "EBook",
    "datePublished": "2026-12-04",
    "genre": "시",
    "abstract": ("오명은(곰곰히)이 2024년 7월부터 2026년 12월까지 쓰레드 @5loveinus에 올린 글 769편에서 "
                 "시로 남은 215편을 골라 묶은 자작시집. 6부 243쪽, 한국어."),
    "mainEntityOfPage": {"@id": BOOK_URL + "#webpage"},
}

BOOK_CRUMBS = {
    "@type": "BreadcrumbList",
    "@id": BOOK_URL + "#breadcrumb",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "홈", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "시집 『초설』", "item": BOOK_URL},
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
      올린 글 769편 가운데 시로 남은 <strong>215편</strong>을 골라 여섯 부로 묶은 자작시집입니다.
      제목 <strong>『초설』</strong>은 첫눈의 이름입니다. 6부 · 243쪽 · 한국어.</p>
      <ul class="info-list">
        <li><b>제목</b><span>초설 (Choseol · 初雪)</span></li>
        <li><b>지은이</b><span>오명은 (곰곰히 · Oh Myeong-eun)</span></li>
        <li><b>수록</b><span>자작시 215편 · 6부</span></li>
        <li><b>분량</b><span>243쪽</span></li>
        <li><b>판</b><span>전자책 초판 2026년 12월 4일</span></li>
        <li><b>언어</b><span>한국어</span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>English</b> — <em>Choseol</em> (초설, “First Snow”) is a collection of
      215 poems by Oh Myeong-eun (pen name Gomgomhi), selected from 769 posts he published on Threads
      (@5loveinus) between July 2024 and December 2026. Six parts, 243 pages, in Korean. Cover and
      illustrations were made with AI image-generation tools.
      <a href="/en-founder.html">About the author (English)</a></p>
    </div>
  </div>

  <h2>책 소개</h2>
  <p>『초설』은 한 사람이 매일의 마음에 남긴 기록에서 시작되었습니다. 쓰레드에 올라온 769편을 처음부터 끝까지
  읽고, 소설 연재와 매장 소식, 음악·사진 이야기, 일상의 인사와 농담을 덜어내고 시로 남은 215편을 모았습니다.
  고르는 일보다 어려웠던 것은 옮기는 일이었습니다. 행갈이와 띄어쓰기, 문장부호 하나까지 손대지 않았고,
  게시물 앞머리에 붙던 ‘자작시’라는 표기만 작품명에서 덜어냈습니다. 해시태그와 후기, 곡 소개는 작품 밖으로
  옮겼습니다.</p>
  <p>여섯 부로 나눴습니다. 눈이 오는 자리, 별의 생, 계절의 중천, 사랑의 문법, 낮은 것들의 노래, 그리고
  시라는 이름. 각 부는 삽화 한 장과 한 줄의 제사(題辭)로 시작합니다. 시에는 별과 바다, 눈과 국물이 같은
  무게로 놓입니다. 우주의 어휘로 상실을 말하고, 뚝배기에서 끓는 된장찌개의 어휘로 사랑을 말합니다.</p>
  <p>부록에는 심리학·정신분석학 관점의 감상 노트와 출판·전자책 등록을 준비할 때 볼 체크리스트를 두었습니다.
  표지와 삽화는 AI 이미지 생성 도구로 만들었습니다.</p>

  <h2>6부 구성</h2>
  <p class="sub" style="margin-bottom:14px">각 부의 제목과 제사, 편수, 대표 시입니다. 수록 시 215편의 전체 목록은 목차에 실었습니다.</p>
  <table>
    <tr><th>부</th><th>제목 · 제사</th><th>편수</th><th>대표 시</th></tr>
    {_PART_ROWS}
    <tr><th colspan="2">합계</th><th>215편</th><th>6부 · 243쪽</th></tr>
  </table>

  <h2>수록 시에서</h2>
  <p>책에 실린 시 세 편을 원문 그대로 옮깁니다.</p>
  {_POEM_BLOCKS}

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

  <p class="note" style="margin-top:26px">이 페이지는 시집의 표지와 구성, 수록 시 일부를 소개합니다.
  ISBN·출판사·정가·판매 정보는 확인된 값이 없어 적지 않았습니다. 작품의 저작권은 지은이 오명은에게 있습니다.</p>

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
