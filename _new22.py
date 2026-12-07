# -*- coding: utf-8 -*-
"""22차: 오명은(곰곰히) 인물 허브 페이지.

근거로 쓴 것(2026-12-04 직접 확인):
- 쓰레드 @5loveinus 프로필: 이름 오명은, 소개 "곰곰히 = 곰곰이+천천히", "천안·아산 아이폰수리 픽스유 사장이 쓰는 시",
  링크 5개(공식 홈페이지·네이버 플레이스·유튜브 @gomgomhi_music·매장 쓰레드·커피유 인스타그램).
- YouTube @gomgomhi_music: 채널명 곰곰히 GOMGOMHI, 소개 "2024년부터 써온 자작시를 노래로 만듭니다.",
  영상 제목(자작시로 작사한 노래): 시간의 수제선 / 보호자 / 개밥바라기별 / 설레임 / 우중유리 / 고양이별 /
  너의 자리 / 뿌리부터 / 소비기한 / 수장 / 물비늘처럼 / 사랑은 노란색 / 유실물 / 나로의 귀환 / 초록색 부고 / 역설.
- 매장 정보는 BIZ(사업자등록 기준) 값만 사용: 개업 2025-11-01, 대표 오명은.
확인되지 않은 학력·수상·경력 연수·자격은 쓰지 않는다.
"""

AUTHOR_FAQ = [
    ("오명은은 누구인가요?",
     "충남 아산시 배방읍에서 아이폰·아이패드·맥북 수리점 픽스유 천안 아이폰수리점을 운영하는 대표입니다. "
     "매장에서는 액정·배터리 같은 기본 수리부터 침수·메인보드·데이터 복구까지 직접 진단하고, "
     "곰곰히라는 필명으로 시를 쓰고 그 시로 노래를 만듭니다."),
    ("수리를 직접 하나요?",
     "네. 접수한 기기의 증상 확인과 작업, 인도 전 점검을 대표가 직접 합니다. "
     "침수·메인보드·데이터 복구처럼 판단이 갈리는 작업은 특히 직접 봅니다. "
     "부품 주문이 필요한 기종은 인도 일정이 늘어날 수 있어 접수할 때 먼저 알려드립니다."),
    ("곰곰히는 무슨 뜻인가요?",
     "쓰레드(@5loveinus) 소개에 '곰곰히 = 곰곰이 + 천천히'라고 적어 둔 필명입니다. "
     "같은 소개에서 '빗물이 모여 바다를 이루듯 마음의 울림이 있는 글을 씁니다. 천안·아산 아이폰수리 픽스유 사장이 쓰는 시'라고 밝히고 있습니다."),
    ("시는 어디에서 볼 수 있나요?",
     "유튜브 @gomgomhi_music에서 자작시로 만든 노래를, 쓰레드 @5loveinus에서 시와 일상을 봅니다. "
     "두 채널 주소는 이 페이지 아래 '공식 채널'과 채널 모음 페이지에 함께 적어 두었습니다."),
    ("이 사이트의 글은 누가 쓰나요?",
     "수리 안내와 지역 안내는 대표 오명은이 매장에서 확인한 내용과 Apple 지원 문서를 근거로 정리합니다. "
     "금액·별점·리뷰 수처럼 확인되지 않은 수치는 쓰지 않고, 학력·수상처럼 확인되지 않은 이력도 이 페이지에 적지 않습니다."),
]

AUTHOR_FAQ_LD = {
    "@type": "FAQPage",
    "@id": PERSON_URL + "#faq",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in AUTHOR_FAQ
    ],
}

PROFILE_LD = {
    "@type": "ProfilePage",
    "@id": PERSON_URL + "#profilepage",
    "url": PERSON_URL,
    "name": "오명은 (곰곰히) — 픽스유 천안 아이폰수리점 대표",
    "inLanguage": "ko-KR",
    # 22차 보강: 대표 사진을 ProfilePage의 대표 이미지로 함께 알린다.
    "primaryImageOfPage": {"@type": "ImageObject", "url": AUTHOR_IMG, "contentUrl": AUTHOR_IMG,
                           "width": AUTHOR_IMG_W, "height": AUTHOR_IMG_H, "caption": AUTHOR_IMG_ALT},
    "isPartOf": {"@id": BASE + "/#website"},
    "mainEntity": {"@id": PERSON_ID},
    "author": {"@id": PERSON_ID},
    "about": {"@id": PERSON_ID},
}

_AUTHOR_LINKS = [
    ("쓰레드 @5loveinus", BIZ["threads"], "오명은의 시·일상·수리 이야기 — 페디버스 @5loveinus@threads.net"),
    ("YouTube @gomgomhi_music", BIZ["youtube"], "자작시를 노래로 만드는 음악 채널"),
    ("인스타그램 @5loveinus", BIZ["insta_rep"], "오명은 개인 계정"),
    ("인스타그램 @loveinfixu", BIZ["insta_fixu"], "픽스유 매장 계정"),
    ("인스타그램 @coucoffeeu", BIZ["insta_cou"], "커피유(무인카페) 계정"),
    ("네이버 블로그 loveinfixu", BIZ["blog"], "매장 소식·수리 사례"),
    ("GitHub newlife0214509-ome", BIZ["github"], "공식 사이트·공개 문서 저장소"),
    ("Telegraph 인물 소개(22차)", BIZ["telegraph22"], "오명은(곰곰히) 공개 프로필"),
    ("Rentry 인물 소개(22차)", BIZ["rentry22"], "오명은(곰곰히) 공개 프로필"),
    ("시집 『초설』(Choseol) — 공식 페이지", BOOK_URL, "자작시 132편(개정판)·6부·종이책 160쪽, 표지·구성·수록 시·판본별 출간 정보"),
    ("기술서 『아이폰 수리 엔지니어링』 — 공식 페이지", TECH_URL, "6부 25장·A5 308쪽·도해 50컷·실전 표 66개·부록 5종, 부크크·유페이퍼·Amazon KDP 출간 상태, 정오표·기술 문의"),
    ("English: iPhone Repair Engineering", EN_TECH_URL, "How iPhones Fail and How to Decide — 25 chapters, 250 pages, ISBN 979-8-14935-557-0"),
]

_AUTHOR_ROWS = "\n".join(
    (f'<tr><td><a href="{u}">{n}</a></td><td>{note}</td></tr>' if u.startswith("/")
     else f'<tr><td><a href="{u}" target="_blank" rel="noopener me">{n}</a></td><td>{note}</td></tr>')
    for n, u, note in _AUTHOR_LINKS)

AUTHOR = f"""
<div class="wrap breadcrumb"><a href="/">홈</a> › 대표 소개</div>
<article class="wrap">
  <h1>오명은 (곰곰히) — 픽스유 천안 아이폰수리점 대표</h1>
  <div class="author-card">
    <img src="{AUTHOR_IMG_PATH}" width="{AUTHOR_IMG_W}" height="{AUTHOR_IMG_H}" alt="{AUTHOR_IMG_ALT}" fetchpriority="high">
    <div>
      <p class="lead">충남 아산시 배방읍에서 아이폰·아이패드·맥북 수리점 <strong>픽스유 천안 아이폰수리점</strong>을 운영합니다.
      매장에서는 액정·배터리 같은 기본 수리부터 침수·메인보드·데이터 복구까지 직접 진단하고,
      밖에서는 <strong>곰곰히</strong>라는 필명으로 시를 쓰고 그 시로 노래를 만듭니다.</p>
      <p class="note">이 페이지는 이 사이트의 수리 안내를 쓰는 사람이 누구인지 밝히기 위한 인물 페이지입니다.
      확인되지 않은 학력·수상·경력 연수는 적지 않습니다.
      영문 소개는 <a href="/en-founder.html">Oh Myeong-eun (Gomgomhi) — English profile</a>에서 봅니다.</p>
    </div>
  </div>

  <h2>한눈에</h2>
  <ul class="info-list">
    <li><b>이름</b><span>오명은 (필명 곰곰히 · GOMGOMHI)</span></li>
    <li><b>하는 일</b><span>픽스유 천안 아이폰수리점 대표 · 아이폰·아이패드·맥북 수리</span></li>
    <li><b>매장</b><span>{BIZ['addr_full']} (2025년 11월 개업)</span></li>
    <li><b>영업시간</b><span>연중무휴 · 평일 10:30~20:00 · 주말·공휴일 13:00~18:00</span></li>
    <li><b>쓰는 글</b><span>아이폰·아이패드·맥북 수리 안내, 지역별 오시는 길, 자작시</span></li>
    <li><b>공식 사이트</b><span><a href="{BASE}/">{BASE}/</a></span></li>
  </ul>

  <h2>매장에서 하는 일</h2>
  <p>픽스유는 천안아산역 1번 출구에서 도보 약 7분(400m 내외), 애플 공식 서비스센터가 있는
  갤러리아 센터시티에서 도보 5분 거리에 있습니다. 정품 추출 부품을 기본으로 쓰고,
  수리를 위해 고객 기기를 초기화하지 않습니다. 아이폰은 대부분 당일, 아이패드는 보통 다음 날 저녁에 인도합니다.</p>
  <table>
    <tr><th>업무</th><th>내용</th><th>안내</th></tr>
    <tr><td>아이폰 수리</td><td>액정·배터리·후판(뒷유리)·충전단자·카메라·스피커·마이크·버튼</td>
        <td><a href="/services.html">수리 항목</a></td></tr>
    <tr><td>침수·메인보드</td><td>초음파 세척, 보드 부식·회로 수리, 쇼트(합선) 추적, 부품 단위 교체·미세 납땜</td>
        <td><a href="/water-damage.html">침수 수리</a> · <a href="/mainboard-power-short.html">메인보드 수리</a></td></tr>
    <tr><td>데이터 복구</td><td>무한 사과·부팅 불량·전원 불량에서 초기화 없이 데이터를 살리는 진단</td>
        <td><a href="/data-recovery.html">데이터 복구</a></td></tr>
    <tr><td>아이패드·맥북</td><td>액정·배터리·충전 단자·하우징, 맥북 배터리 부풀음·액정·키보드·침수</td>
        <td><a href="/ipad.html">아이패드</a> · <a href="/macbook.html">맥북</a></td></tr>
    <tr><td>중고폰 진단·매입</td><td>배터리 성능, 부품 및 서비스 이력, 활성화 잠금, IMEI 확인 후 매입 판단</td>
        <td><a href="/used-iphone-check.html">중고 아이폰 점검</a> · <a href="/broken-phone-buyback.html">파손폰 매입</a></td></tr>
  </table>
  <p>수리 뒤에는 일반 부품 2주, 메인보드 1개월의 AS를 두고 있습니다(<a href="/repair-warranty-as.html">AS 기준</a>).
  금액은 기종·증상·부품 수급에 따라 달라서 사이트에 적지 않고, 접수할 때 확인해 안내합니다.</p>

  <h2>곰곰히 — 시를 쓰고 노래로 만듭니다</h2>
  <p>유튜브 채널 <a href="{BIZ['youtube']}" target="_blank" rel="noopener me">@gomgomhi_music</a>은
  채널 소개에 <strong>“2024년부터 써온 자작시를 노래로 만듭니다.”</strong>라고 적혀 있는 음악 채널입니다.
  직접 쓴 시로 가사를 쓰고, 그 가사로 곡을 만듭니다. 채널에 올라온 곡 가운데
  「시간의 수제선」「개밥바라기별」「고양이별」「우중유리」「물비늘처럼」「너의 자리」「뿌리부터」「소비기한」 같은 곡들이
  자작시로 만든 노래입니다.</p>
  <p>쓰레드 <a href="{BIZ['threads']}" target="_blank" rel="noopener me">@5loveinus</a>에는
  시와 일상, 매장 이야기를 올립니다. 프로필에는 이름을 오명은으로 두고
  <strong>“곰곰히 = 곰곰이 + 천천히”</strong>,
  <strong>“빗물이 모여 바다를 이루듯 마음의 울림이 있는 글을 씁니다. 천안·아산 아이폰수리 픽스유 사장이 쓰는 시.”</strong>라고
  소개하고 있습니다. 쓰레드 프로필의 링크에는 이 홈페이지가 공식 사이트로 연결되어 있습니다.</p>
  <p>2026년 12월, 2024년 7월 22일부터 2026년 12월 3일까지 쓰레드에 올린 글 769편에서 시로 남은 215편으로
  초판을 만들고, 다시 83편을 덜어내 132편으로 정선해 시집 <strong>『초설』(Choseol)</strong> 개정판을 냈습니다.
  6부 · 종이책 160쪽 · 삽화 6점이며, 종이책(부크크)·전자책(유페이퍼)은 출간 심사 중이고 같은 132편의
  영문판 <em>CHOSEOL: The First Snow</em>는 2026년 12월 7일 아마존에서 출간되었습니다
  (Kindle $4.99 ASIN B0HTKHCX8T · Paperback $12.99 ASIN B0HV2M4N6R).
  표지와 구성, 수록 시, 판본별 출간 정보는 <a href="/book-choseol.html">시집 『초설』 페이지</a>에서 봅니다.
  시와 노래는 수리 안내와 별개의 작업이지만, 이 사이트에서 같은 사람의 작업으로 함께 소개합니다.</p>

  <h2>기술서 『아이폰 수리 엔지니어링』 — 고장의 원리와 안전한 판단</h2>
  <p>수리점을 하면서 매일 진단한 기기와 오진의 기록을, 원리부터 다시 써서 한 권의 기술서로 묶었습니다.
  <strong>『아이폰 수리 엔지니어링 — 고장의 원리와 안전한 판단』</strong>은 부품 교체 절차서가 아니라,
  아이폰이 <strong>왜</strong> 고장 나는지를 배터리 화학·OLED 구동·USB-PD 협상·부식 전기화학의 언어로
  설명하고, 그 원리 위에서 무엇을 확인하고 무엇을 멈춰야 하는지 판단하는 법을 다루는 책입니다.
  6부 25장 · A5 308쪽 · 도해 50컷 · 실사 43컷 · 실전 표 66개 · 부록 5종이며, 부록 B에는 중고 기기를
  30분에 검수하는 인쇄용 시트(6단계 60항목)를 넣었습니다.</p>
  <p>기기 개방·배터리 탈거·보드 수리 절차는 싣지 않았습니다. 경계는 ‘기기를 여는 순간’ 한 곳이고, 그 앞에서
  독자가 할 수 있는 관찰·확인·백업·질문을 두껍게 다뤘습니다. 2026년 12월 7일 기준 종이책(부크크·도서번호 718390)과
  전자책(유페이퍼·책키 356487)은 출간 심사·승인 대기 중이고, 같은 원고의 영문판
  <em>iPhone Repair Engineering</em>(Amazon KDP·ISBN 979-8-14935-557-0)도 In review입니다.
  판본별 정가·규격·상태와 정오표, 기술 문의 창구는 <a href="/book-iphone-repair.html">기술서 페이지</a>에서,
  영문 안내는 <a href="/en-iphone-repair.html">영문판 페이지</a>에서 봅니다.</p>

  <h2>24시간 무인카페 커피유</h2>
  <p>수리점과 함께 24시간 무인카페 <strong>커피유</strong>를 운영합니다.
  매장 안내는 인스타그램 <a href="{BIZ['insta_cou']}" target="_blank" rel="noopener me">@coucoffeeu</a>에서 봅니다.
  수리점과는 별개의 매장이고, 커피유 관련 문의는 이 사이트가 아니라 그 계정으로 받습니다.</p>

  <h2>이 사이트의 글을 쓰는 방식</h2>
  <ul class="check">
    <li><strong>확인한 것만 씁니다.</strong> 수리 판단의 근거는 매장에서 확인한 증상과 Apple 지원 문서(문서 번호를 함께 적습니다)입니다.</li>
    <li><strong>금액을 쓰지 않습니다.</strong> 기종·증상·부품 수급에 따라 달라지므로 사이트에 금액을 적지 않고 접수할 때 안내합니다.</li>
    <li><strong>수치를 만들지 않습니다.</strong> 별점·리뷰 수·수리 건수·&ldquo;1위&rdquo; 같은 평가 수치는 이 사이트가 제공하지 않습니다.</li>
    <li><strong>과장하지 않습니다.</strong> 운영하지 않는 시간(20시 이후·심야)은 운영하지 않는다고 적고, 보장할 수 없는 결과(데이터 복구 성공 등)는 보장하지 않는다고 적습니다.</li>
    <li><strong>고칠 수 있게 적습니다.</strong> 날짜가 있는 정보(실측 거리·시간, Apple 문서 확인일)는 기준일을 함께 적어 나중에 달라진 점을 확인할 수 있게 합니다.</li>
  </ul>

  <h2>공식 채널</h2>
  <p>아래 주소는 모두 오명은이 직접 운영하거나 글이 게시된 공개 채널입니다. 같은 이름을 쓰는 다른 계정과 혼동하지 마세요.</p>
  <table>
    <tr><th>채널</th><th>무엇이 있나</th></tr>
    {_AUTHOR_ROWS}
  </table>
  <p>매장 단위 채널(예약·지도·사업자 정보·공개 문서)은 <a href="/channels.html">공식 채널 모음</a>에 따로 정리했습니다.</p>

  <h2>자주 묻는 질문</h2>
  <div class="faq">
    {''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(AUTHOR_FAQ))}
  </div>

  <div class="cta" style="margin-top:36px">
    <h2>기종과 증상만 알려주세요</h2>
    <p>수리 가능 여부와 걸리는 시간, 비용을 먼저 안내드립니다. 연중무휴로 상담받으실 수 있습니다.</p>
    <div class="btnrow" style="justify-content:center;margin:0">
      <a class="btn ghost" href="{BIZ['booking']}" target="_blank" rel="noopener">네이버 예약</a>
      <a class="btn ghost" href="tel:+821082228289">전화 {BIZ['phone']}</a>
    </div>
  </div>
</article>
"""
