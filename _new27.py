# -*- coding: utf-8 -*-
"""27차: 기술서 『아이폰 수리 엔지니어링: 고장의 원리와 안전한 판단』(영문 iPhone Repair Engineering:
How iPhones Fail and How to Decide) 국·영문 페이지 + 정오표(Errata) 안내.

근거(2026-12-06~07 등록 기록·조판본에서 직접 확인):
- 국문 종이책: 부크크 도서번호 718390 · A5 148×210mm · 308쪽 · 흑백 · 정가 27,000원 · 2026-12-07 17:53 재심사 신청
  심사요청(영업일 2~3일). 국내 ISBN은 승인 후 부크크 무료 발급 → 발급 전에는 쓰지 않는다.
  (`work/fixu-tech-book/조판/부크크-A5-등록-기록.md`)
- 국문 전자책: 유페이퍼 책키 356487 · EPUB2 · 15,900원 · DRM 미적용 · 등록 출간일 2026-12-21 · 승인대기
  (2026-12-06 23:25 판매신청). (`work/fixu-tech-book/조판/유페이퍼-등록-기록.md`)
- 영문판: Amazon KDP — Kindle $9.99(KDP Select 90일, In review) · Paperback $24.99 · 6×9in 250쪽 ·
  ISBN 979-8-14935-557-0(In review). 2026-12-06 23:5x 제출, 심사 최대 72시간.
  (`work/fixu-tech-book/en/KDP-SUBMISSION-RECORD.md`)
- 수록 스펙: 6부 25장 · 도해 50컷(안전 도해 2 + 본문 48) · 실사 43컷(부 도입 6 + 장 말미 37) ·
  실전 표 66개(표 블록 73개 중 2열 서식표 7개 제외, 조판본 실측) · 증상 분기표 120항 · 부록 5종.
  (`work/fixu-tech-book/조판/표지-사양.md`, `covers/표지-시안-설계-노트.md`)
- 부록 B: 30분 6단계 시간표 · 번호 항목 60개(1~60). (`manuscript/appendix-B-중고폰-감별-시트.md`)
- 6부 25장 제목·부 제목은 국문·영문 원고 front matter와 장 제목에서 그대로 옮겼다.
- 판매 링크·국내 ISBN·판매량·별점·수상·외부 감수자는 쓰지 않는다(모두 미확정 또는 사실 아님 —
  이 책은 외부 감수자를 세우지 않았고 그렇게 밝히고 있다).
"""

TECH_URL = BASE + "/book-iphone-repair.html"
TECH_ID = TECH_URL + "#book-iphone-repair"
TECH_IMG_PATH = "/assets/book-iphone-repair-cover.jpg"
TECH_IMG = BASE + TECH_IMG_PATH
TECH_IMG_W, TECH_IMG_H = 800, 1135
TECH_IMG_ALT = ("『아이폰 수리 엔지니어링』 표지 — 검은 바탕에 금색 선으로 그린 아이폰 내부"
                "(카메라 모듈과 메인보드 배선), 제목과 부제, 지은이 오명은")

EN_TECH_URL = BASE + "/en-iphone-repair.html"
EN_TECH_ID = EN_TECH_URL + "#book-iphone-repair-en"
EN_TECH_IMG_PATH = "/assets/book-iphone-repair-en-cover.jpg"
EN_TECH_IMG = BASE + EN_TECH_IMG_PATH
EN_TECH_IMG_W, EN_TECH_IMG_H = 900, 1440
EN_TECH_IMG_ALT = ("Cover of iPhone Repair Engineering — gold line art of an iPhone's camera module "
                   "and logic board on black, with the title and the author's name")

_KR_PARTS = [
    ("1부", "진단의 공학", "지금 무엇을 확인해야 하는가 — 증상에서 원인으로 내려가는 네 층", [
        "1장 · 고장은 증상이 아니라 경로다 — 4계층 진단 모델",
        "2장 · 전원이 흐르는 순서 — 부팅 체인과 전류 서명",
        "3장 · 측정이 먼저다 — 숫자로 확인하는 진단, 그 한계",
        "4장 · 오진은 어디서 생기는가 — 재방문이 알려 준 여섯 자리",
    ]),
    ("2부", "에너지 — 배터리와 전력관리", "성능 82%인 기기가 왜 어떤 날은 버티고 어떤 날은 30%에서 꺼지는가", [
        "5장 · 리튬이온의 화학 — 삽입·탈리, SEI, 열화의 세 축",
        "6장 · 왜 추우면 꺼지는가 — 내부저항과 전압강하",
        "7장 · BMS와 잔량의 진실 — 쿨롱 카운팅·임피던스 트래킹·성능 %",
        "8장 · 충전 알고리즘과 수명 — CC/CV, PPS, 80% 리밋, 발열",
        "9장 · 배터리 안전과 규제 — 스웰링·열폭주·KC·폐배터리",
    ]),
    ("3부", "시각 — 디스플레이", "액정을 갈면 왜 트루톤이 사라지고 Face ID가 죽는가", [
        "10장 · OLED의 발광과 열화 — 서브픽셀·번인·PWM",
        "11장 · LTPO와 가변주사율 — LTPS+IGZO, ProMotion, 전력",
        "12장 · 화면의 적층 — 유리만 교체의 조건과 위험",
        "13장 · 트루톤·자동밝기·부품 페어링 — MtSN과 ‘알 수 없는 부품’",
        "14장 · Face ID의 구조 — TrueDepth 3요소와 이식 규칙",
    ]),
    ("4부", "전원 유입 — 충전", "같은 충전기로 어떤 기기는 38W, 어떤 기기는 5W인 이유", [
        "15장 · USB-PD의 협상 — CC·BMC·PDO·PPS, Lightning과 USB-C",
        "16장 · 충전 IC의 계보 — Tristar·Hydra·U2·Tigris",
        "17장 · 충전 불량 진단 — 케이블에서 보드까지 5단계",
        "18장 · 보호회로와 수리 후 안전 검증 — TVS·OVP·무선충전·Apple Pay",
    ]),
    ("5부", "물과 금속 — 침수·부식", "물에 빠진 기기가 왜 두 달 뒤에 고장 나는가", [
        "19장 · 물과 전기의 화학 — 갈바닉·전해 부식·ECM·덴드라이트",
        "20장 · 골든타임 — 소비자가 할 일, 전문가가 하는 일",
        "21장 · 늦게 오는 고장 — creep corrosion과 재발",
    ]),
    ("6부", "보드·데이터·중고", "보드는 어디까지 고칠 수 있고, 중고 기기는 30분에 어떻게 판별하는가", [
        "22장 · 보드 해부와 미세수리 — 원리, 가능성, 그리고 경계",
        "23장 · 데이터 구출 — 부팅 불가 기기에서 사진·카톡",
        "24장 · 중고폰 정밀 감별 30분 — 비파괴 검수",
        "25장 · 수리의 품질·보증·윤리 — 좋은 수리점을 고르는 기준",
    ]),
]

_KR_PART_ROWS = "\n".join(
    f"<tr><td><b>{p}</b><br><span style=\"color:var(--muted);font-size:13.5px\">{name}</span></td>"
    f"<td>{'<br>'.join(ch)}</td><td style=\"font-size:14.5px;color:var(--muted)\">{q}</td></tr>"
    for p, name, q, ch in _KR_PARTS)

_KR_APPENDIX = [
    ("A", "증상 → 원인 분기표 120항", "증상 하나에서 후보를 지워 가는 순서. 120항."),
    ("B", "중고폰 30분 감별 시트 (인쇄용)", "비파괴 검수 6단계·60항목. 기기를 열지 않고 30분에 판단."),
    ("C", "견적·수리 상담 체크리스트", "수리점에 물어볼 열 가지 — 견적의 구성, 진단과 추측의 구분."),
    ("D", "기종별 구조 차이 지도", "iPhone 11~17 · iPad · MacBook의 구조 차이."),
    ("E", "용어·기호 사전 · 표준·문헌 목록 · 검증 등급표", "본문 용어, 근거가 된 표준·문헌, A/B/C/D 검증 등급."),
]
_KR_APPENDIX_ROWS = "\n".join(
    f"<tr><td><b>부록 {k}</b></td><td>{n}</td><td style=\"font-size:14.5px;color:var(--muted)\">{d}</td></tr>"
    for k, n, d in _KR_APPENDIX)

_KR_30MIN = [
    ("1", "0~4분", "외관·나사·틈새·후판", "B-1"),
    ("2", "4~9분", "설정에서 이력·배터리·잠금", "B-2"),
    ("3", "9~17분", "화면·터치·센서·Face ID", "B-3"),
    ("4", "17~23분", "카메라·소리·진동", "B-4"),
    ("5", "23~27분", "충전과 발열", "B-5"),
    ("6", "27~30분", "종합 판정", "B-6"),
]
_KR_30MIN_ROWS = "\n".join(
    f"<tr><td>{n}</td><td>{t}</td><td>{w}</td><td>{b}</td></tr>" for n, t, w, b in _KR_30MIN)

_KR_GRADES = [
    ("누구나", "비파괴·설정·정보 확인", "전원 차단, 충전 중지, 외관·설정 확인, 백업, 상담"),
    ("숙련자·교육", "도구·지식이 필요한 확인", "USB 전력계로 충전 조건 확인, 소프트웨어 진단, 공식 문서 기반 점검"),
    ("전문 장비·교육", "기기 개방·부품 교체·보드 수리", "원리·위험·확인 질문만 — 절차는 싣지 않음"),
]
_KR_GRADE_ROWS = "\n".join(
    f"<tr><td><b>{g}</b></td><td>{d}</td><td>{s}</td></tr>" for g, d, s in _KR_GRADES)

_KR_TWELVE = [
    "부푼 배터리를 누르거나, 찌르거나, 충전하지 않는다.",
    "물에 빠진 기기의 전원을 켜거나 충전하지 않는다.",
    "드라이기·히터로 직접 말리지 않는다.",
    "쌀·소금·베이킹소다에 넣지 않는다.",
    "젖은 기기를 흔들어 액체를 빼려 하지 않는다.",
    "배터리·액정을 임의로 분리하지 않는다.",
    "무리한 힘으로 후판·액정을 들어내지 않는다.",
    "충전 단자를 금속·물티슈·면봉으로 긁거나 닦지 않는다.",
    "초기화·복구 모드를 백업 없이 반복하지 않는다.",
    "출처가 불분명한 배터리·충전기를 쓰지 않는다.",
    "수리 후 방수 성능이 되살아났다고 가정하지 않는다.",
    "발열·연기·탄 냄새가 나면 즉시 전원을 끄고 격리한 뒤 전문가에게 맡긴다.",
]
_KR_TWELVE_LI = "\n".join(f"    <li>{t}</li>" for t in _KR_TWELVE)

_KR_EDITIONS = [
    ("종이책 (POD)", "부크크", "A5 148×210mm · 308쪽 · 흑백 · 무선제본", "27,000원",
     "재심사 신청 2026-12-07 · 도서번호 718390"),
    ("전자책", "유페이퍼", "EPUB 2.0 · DRM 미적용", "15,900원",
     "승인대기 · 책키 356487 · 등록 출간일 2026-12-21"),
    ("영문판 Kindle", "Amazon KDP", "EPUB3 · KDP Select 90일", "$9.99", "In review"),
    ("영문판 Paperback", "Amazon KDP", "6×9 in · 250쪽 · 흑백", "$24.99",
     "In review · ISBN 979-8-14935-557-0"),
]
_KR_EDITION_ROWS = "\n".join(
    f"<tr><td><b>{n}</b></td><td>{p}</td><td>{s}</td><td>{pr}</td><td>{st}</td></tr>"
    for n, p, s, pr, st in _KR_EDITIONS)

# 27차: Book 노드는 이 페이지 한 곳에만 정의하고 지은이는 #person을 가리킨다.
# 출간 전이므로 datePublished·offers(구매 링크)는 넣지 않는다. 국내 ISBN은 미발급이라 넣지 않는다.
TECH_LD = {
    "@type": "Book",
    "@id": TECH_ID,
    "name": "아이폰 수리 엔지니어링",
    "alternateName": ["고장의 원리와 안전한 판단", "iPhone Repair Engineering",
                      "iPhone Repair Engineering: How iPhones Fail and How to Decide"],
    "author": {"@id": PERSON_ID},
    "inLanguage": "ko",
    "numberOfPages": 308,
    "bookFormat": "Paperback",
    "image": TECH_IMG,
    "url": TECH_URL,
    "genre": "기술 · 공학",
    "abstract": ("아이폰이 왜 고장 나는지를 배터리 화학·OLED 구동·USB-PD 협상·부식 전기화학의 언어로 설명하고, "
                 "그 원리 위에서 지금 무엇을 확인하고 무엇을 멈춰야 하는지 판단하는 법을 다룬 기술 안내서. "
                 "6부 25장·도해 50컷·실사 43컷·실전 표 66개·부록 5종(증상 분기표 120항, 중고폰 30분 감별 시트 등), "
                 "A5 308쪽, 한국어. 부품 교체·분해·납땜 절차는 싣지 않는다. 2026년 12월 기준 종이책(부크크)·"
                 "전자책(유페이퍼)·영문판(Amazon KDP) 출간 심사 중."),
    "mainEntityOfPage": {"@id": TECH_URL + "#webpage"},
    "workExample": [
        {"@type": "Book", "name": "아이폰 수리 엔지니어링 (종이책)", "bookFormat": "Paperback",
         "inLanguage": "ko", "numberOfPages": 308, "author": {"@id": PERSON_ID},
         "publisher": {"@type": "Organization", "name": "부크크"}},
        {"@type": "Book", "name": "아이폰 수리 엔지니어링 (전자책)", "bookFormat": "EBook",
         "inLanguage": "ko", "author": {"@id": PERSON_ID},
         "publisher": {"@type": "Organization", "name": "유페이퍼"}},
        {"@type": "Book", "name": "iPhone Repair Engineering (Kindle)", "bookFormat": "EBook",
         "inLanguage": "en", "author": {"@id": PERSON_ID},
         "publisher": {"@type": "Organization", "name": "Independently published"}},
        {"@type": "Book", "name": "iPhone Repair Engineering (Paperback)", "bookFormat": "Paperback",
         "inLanguage": "en", "numberOfPages": 250, "isbn": "979-8-14935-557-0",
         "author": {"@id": PERSON_ID},
         "publisher": {"@type": "Organization", "name": "Independently published"}},
    ],
}

_KR_FAQ = [
    ("『아이폰 수리 엔지니어링』은 어떤 책인가요?",
     "아이폰이 왜 고장 나는지를 원리로 설명하고, 그 원리 위에서 무엇을 확인하고 무엇을 멈춰야 하는지 "
     "판단하는 법을 다룬 기술 안내서입니다. 6부 25장, A5 308쪽, 한국어이며 도해 50컷·실사 43컷·실전 표 66개와 "
     "부록 5종(증상 분기표 120항, 중고폰 30분 감별 시트 등)을 담았습니다. 2026년 12월 7일 기준 종이책(부크크)과 "
     "전자책(유페이퍼), 영문판(Amazon KDP)이 모두 출간 심사 중입니다."),
    ("수리 절차나 분해 방법을 알려 주나요?",
     "아니요. 이 책은 부품 교체 절차서가 아닙니다. 기기 개방, 배터리 탈거, 액정 분리, 보드 측정·수리, "
     "초음파 세척은 전문 장비와 교육이 필요한 공정이라 절차·수치·나사 지도·온도·토크를 싣지 않았습니다. "
     "대신 왜 그 공정이 위험한지, 맡길 때 무엇을 확인해야 하는지를 다룹니다. 경계는 ‘기기를 여는 순간’ "
     "한 곳입니다."),
    ("아이폰 수리비가 나오나요?",
     "금액은 싣지 않았습니다. 수리비는 지역·부품 등급·시기에 따라 달라서입니다. 대신 견적서에 들어 있어야 할 "
     "구성, ‘보드 교체가 필요하다’는 말을 검증하는 질문, 진단과 추측을 구분하는 법을 다룹니다."),
    ("중고폰 30분 감별 시트는 무엇인가요?",
     "부록 B에 실린 인쇄용 검수 시트입니다. 기기를 열지 않고 30분 동안 6단계·60항목으로 확인합니다. "
     "외관과 조립(0~4분), 설정에서 읽는 이력(4~9분), 화면·터치·센서·Face ID(9~17분), 카메라·소리·진동"
     "(17~23분), 충전과 발열(23~27분), 종합 판정(27~30분) 순서이며, 배터리 팽창처럼 거래를 멈춰야 하는 "
     "신호를 먼저 찾도록 만들었습니다."),
    ("어디서 살 수 있고 언제 나오나요?",
     "2026년 12월 7일 기준으로 아직 판매 전입니다. 종이책은 부크크(A5·308쪽·정가 27,000원, 도서번호 718390)로 "
     "심사요청, 전자책은 유페이퍼(15,900원, 책키 356487, 등록 출간일 2026-12-21)로 승인대기 중이고, 영문판은 "
     "Amazon KDP(Kindle $9.99, Paperback $24.99·ISBN 979-8-14935-557-0)에서 In review입니다. 승인이 끝나면 "
     "구매 링크를 이 페이지에 답니다. 국내 종이책 ISBN은 부크크 승인 뒤 발급받아 판권지와 이 페이지에 함께 "
     "넣으며, 그 전에는 ISBN을 적지 않습니다."),
    ("책의 오류를 발견하면 어디에 알리나요?",
     "fulab@naver.com으로 알려 주세요. 판본(종이책·전자책·영문판), 쪽 번호나 장·절, 해당 문장, 근거(표준 문서 "
     "번호나 Apple 지원 문서 번호, 실측값)를 함께 적어 주시면 확인이 빠릅니다. 확인된 정오는 이 페이지의 "
     "정오표에 날짜와 함께 공개하고, 다음 인쇄와 전자책 개정판에 반영합니다."),
    ("영문판은 무엇이 다른가요?",
     "같은 원고를 영어로 옮긴 판본 iPhone Repair Engineering: How iPhones Fail and How to Decide입니다. "
     "6×9인치 250쪽, ISBN 979-8-14935-557-0(Amazon KDP 발급), Kindle $9.99·Paperback $24.99로 심사 중입니다. "
     "두 판본은 이 페이지와 영문 페이지를 hreflang으로 연결해 두었습니다."),
]

TECH_FAQ_LD = {
    "@type": "FAQPage",
    "@id": TECH_URL + "#faq",
    "inLanguage": "ko-KR",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in _KR_FAQ
    ],
}

TECH_CRUMBS = {
    "@type": "BreadcrumbList",
    "@id": TECH_URL + "#breadcrumb",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "홈", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "책 『아이폰 수리 엔지니어링』", "item": TECH_URL},
    ],
}

_KR_FAQ_HTML = "".join(
    f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
    for i, (q, a) in enumerate(_KR_FAQ))

TECH = f"""
<div class="wrap breadcrumb"><a href="/">홈</a> › 책 『아이폰 수리 엔지니어링』</div>
<article class="wrap">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="{TECH_IMG_PATH}" width="{TECH_IMG_W}" height="{TECH_IMG_H}" alt="{TECH_IMG_ALT}" fetchpriority="high">
      <figcaption>표지 · 『아이폰 수리 엔지니어링: 고장의 원리와 안전한 판단』</figcaption>
    </figure>
    <div>
      <h1>아이폰 수리 엔지니어링 — 고장의 원리와 안전한 판단</h1>
      <p class="lead">부품 교체 절차서가 아닙니다. 아이폰이 <strong>왜</strong> 고장 나는지를 배터리 화학·OLED
      구동·USB-PD 협상·부식 전기화학의 언어로 설명하고, 그 원리 위에서 <strong>지금 무엇을 확인하고 무엇을
      멈춰야 하는지</strong> 판단하는 법을 다룹니다. 6부 25장 · A5 308쪽 · 한국어.</p>
      <ul class="info-list">
        <li><b>제목</b><span>아이폰 수리 엔지니어링</span></li>
        <li><b>부제</b><span>고장의 원리와 안전한 판단 — 배터리·디스플레이·충전·보드, 중고폰 감별까지</span></li>
        <li><b>지은이</b><span>오명은 (픽스유 천안 아이폰수리점 대표 · Oh Myeong-eun)</span></li>
        <li><b>구성</b><span>6부 25장 · 도해 50컷 · 실사 43컷 · 실전 표 66개 · 부록 5종</span></li>
        <li><b>분량</b><span>종이책 308쪽 (A5 148×210mm, 흑백)</span></li>
        <li><b>판본</b><span>종이책(부크크 POD) · 전자책(유페이퍼) · 영문판(Amazon KDP)</span></li>
        <li><b>출간</b><span>2026년 12월 — 네 판본 모두 심사·승인 대기</span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>English</b> — <em>iPhone Repair Engineering: How iPhones Fail
      and How to Decide</em> explains why iPhones fail — lithium-ion chemistry, OLED ageing, USB-PD negotiation,
      corrosion electrochemistry — and how to decide what to check and what to stop. Six parts, 25 chapters,
      50 diagrams, 66 tables, five appendices; 250 pages, ISBN 979-8-14935-557-0, in review at Amazon KDP.
      <a href="/en-iphone-repair.html">English edition page</a> ·
      <a href="/en-founder.html">About the author (English)</a></p>
    </div>
  </div>

  <h2>책 소개</h2>
  <p>이 책은 한 수리점의 접수대에서 시작되었습니다. 손님이 “그냥 안 켜져요”라고 말할 때, 그 문장에는 관찰이
  하나도 들어 있지 않습니다. 켜지지 않는다는 것은 결과이고, 그 결과에 이르는 경로는 여러 개입니다. 마지막으로
  쓴 시각, 그때 화면에 무엇이 떠 있었는지, 충전기를 꽂았을 때 반응이 있었는지, 진동은 있었는지, 물이나 충격이
  있었는지 — 이 여섯 가지가 비어 있으면 진단은 추측으로 시작하고, 추측으로 시작한 진단은 대개 교체로 끝납니다.</p>
  <p>그래서 이 책은 <strong>증상에서 경로로 내려가는 구조</strong>를 먼저 세웁니다. 증상 → 기능 블록 → 회로 →
  물리, 네 층으로 나누고 각 층에서 무엇을 볼 수 있고 무엇은 볼 수 없는지를 적었습니다. 그 위에 배터리 화학,
  OLED 구동, USB-PD 협상, 침수 부식의 전기화학을 놓았습니다. 원리는 교과서 수준으로 깊게, 실행은 하지 않도록
  분명하게 — 이 둘은 모순이 아닙니다. 원리를 아는 사람은 무엇을 물어야 하는지 알고, 무엇을 물을 줄 아는 사람은
  잘못된 수리를 피합니다.</p>
  <p>이 책의 세 문장은 뒤표지에서 그대로 가져왔습니다.</p>
  <blockquote class="verse" style="border-left:4px solid var(--accent);padding:10px 0 10px 16px;margin:16px 0;color:#1f2937">배터리 성능 82%인 기기가 왜 어떤 날은 하루를 버티고 어떤 날은 30%에서 꺼지는지,<br>
  액정을 갈면 왜 트루톤이 사라지고 Face ID가 죽는지,<br>
  물에 빠진 기기가 왜 두 달 뒤에 고장 나는지.</blockquote>

  <h2>이 책이 하지 않는 것 — 경계</h2>
  <p>이 책은 <strong>수리 설명서가 아닙니다</strong>. 기기 개방, 배터리 탈거, 액정 분리, 보드 측정·수리,
  초음파 세척은 전문 장비와 교육이 필요한 공정이며, 이 책은 그 절차를 가르치지 않습니다. 분해 순서, 나사 지도,
  온도, 토크, 전압 주입값을 <strong>하나도 싣지 않았습니다</strong>. 절차는 글로 옮기는 순간 가장 중요한 것을
  잃습니다 — 조건입니다. 같은 나사라도 배터리가 부푼 기기와 그렇지 않은 기기에서 같은 힘으로 풀면 결과가
  다릅니다. 활자로 적힌 것은 조건을 지우고 순서만 남깁니다.</p>
  <p>대신 소비자가 직접 할 수 있는 <strong>관찰·확인·백업·질문·중지</strong>를 두껍게 다뤘습니다. 견적서를 읽는
  법, 중고 기기를 30분에 감별하는 시트, 좋은 수리점에 묻는 열 가지 질문까지 — 책상이 아니라 작업대 옆과 가방
  안에 두는 책입니다.</p>

  <h2>6부 25장 — 각 부가 답하는 질문</h2>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:680px">
    <tr><th>부</th><th>장</th><th>이 부가 답하는 질문</th></tr>
{_KR_PART_ROWS}
    <tr><th colspan="3">6부 25장 · A5 308쪽</th></tr>
  </table>
  </div>

  <h2>수록 스펙 — 숫자로 본 구성</h2>
  <ul class="check">
    <li><strong>도해 50컷</strong> — 안전 도해 2컷과 본문 48컷. 지은이가 직접 그린 벡터 도해입니다.</li>
    <li><strong>실사 43컷</strong> — 부 도입 6컷과 장 말미 37컷. 모두 매장에서 직접 촬영한 사진입니다.</li>
    <li><strong>실전 표 66개</strong> — 관찰 항목, 증상별 후보, 판단 기준을 표로 정리했습니다(조판본 실측).</li>
    <li><strong>증상 분기표 120항</strong> — 부록 A. 증상 하나에서 후보를 지워 가는 순서.</li>
    <li><strong>부록 5종</strong> — 증상 분기표, 중고폰 30분 감별 시트, 견적·상담 체크리스트, 기종별 구조 지도,
      용어·문헌·검증 등급표.</li>
    <li><strong>검증 등급 A/B/C</strong> — A는 국제표준·공식 문서, B는 다수 독립 문헌의 일치, C는 현장 관행.
      미검증(D)은 싣지 않았습니다. 숫자는 언제나 그 숫자를 만든 조건과 함께 적었습니다.</li>
  </ul>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:560px">
    <tr><th>부록</th><th>제목</th><th>무엇을 담았나</th></tr>
{_KR_APPENDIX_ROWS}
  </table>
  </div>

  <h2>부록 B — 중고폰 30분 감별 시트</h2>
  <p class="sub" style="margin-bottom:14px">기기를 열지 않고, 배터리를 떼지 않고, 초기화하지 않습니다. 30분은 좋은
  기기를 찾는 시간이 아니라 <strong>멈춰야 할 신호를 찾는 시간</strong>입니다.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:520px">
    <tr><th>단계</th><th>시간</th><th>하는 일</th><th>시트</th></tr>
{_KR_30MIN_ROWS}
  </table>
  </div>
  <p class="note" style="margin-top:14px">시트는 6단계 60항목입니다. 설정에서 읽는 항목에는 모델·용량, iOS 버전,
  부품 및 서비스 기록, 배터리 성능 최대치와 사이클, 활성화 잠금, 기기 관리(MDM), IMEI 일치, 분석 데이터의 패닉
  기록이 들어 있습니다. <strong>멈춤 신호</strong> — 화면이나 후판이 들떠 있거나 평평한 바닥에서 유난히 흔들리면
  배터리 팽창을 의심하고 거래를 멈춥니다. 만지거나 눌러 확인하지 않습니다.</p>

  <h2>안전과 행동 등급</h2>
  <p>모든 장 첫머리에는 그 장이 다루는 행동의 등급이 표시됩니다. 등급은 “이 책이 어디까지를 다루는가”의
  표시이지 “여기까지는 안전하다”는 보증이 아닙니다.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:560px">
    <tr><th>등급</th><th>뜻</th><th>이 등급에서 다루는 것</th></tr>
{_KR_GRADE_ROWS}
  </table>
  </div>
  <p style="margin-top:18px">그리고 장이 바뀌어도 반복해 표시하는 <strong>절대 하지 말아야 할 열두 가지</strong>가
  있습니다. 반복은 편집의 실수가 아니라 안전 설계입니다.</p>
  <ol>
{_KR_TWELVE_LI}
  </ol>

  <h2>출간 정보</h2>
  <p class="sub" style="margin-bottom:14px">2026년 12월 7일 기준입니다. 네 판본 모두 아직 판매 전이며, 승인된 뒤
  구매 링크를 이 페이지에 답니다.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:640px">
    <tr><th>판본</th><th>출판·등록</th><th>규격</th><th>정가</th><th>상태</th></tr>
{_KR_EDITION_ROWS}
  </table>
  </div>
  <p class="note" style="margin-top:14px">국내 종이책 ISBN은 부크크 승인 뒤 무료로 발급받아 판권지와 이 페이지에
  함께 넣습니다. 그 전에는 ISBN을 적지 않습니다. 부크크 등록 판형은 A5이며, 신국판은 부크크가 지원하지 않아
  A5로 재조판했습니다. 전자책은 유페이퍼 검수(영업일 2~3일) 뒤 판매가 열립니다. 영문판의
  ISBN <strong>979-8-14935-557-0</strong>은 아마존 KDP가 발급한 종이책 ISBN입니다.</p>

  <h2 id="errata">정오표(Errata)와 기술 문의</h2>
  <p class="sub" style="margin-bottom:14px">이 책은 확인된 오류를 숨기지 않습니다. 오탈자, 수치, 근거, 인용이
  틀린 곳을 발견하면 알려 주세요. 확인한 뒤 이 목록에 날짜와 함께 공개하고, 다음 인쇄와 전자책 개정판에
  반영합니다.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:560px">
    <tr><th>항목</th><th>내용</th></tr>
    <tr><td><b>확인된 정오표</b></td><td><b>없음</b> — 2026년 12월 7일 기준, 1판 1쇄(심사 중). 제보가 접수되어
      근거를 확인하면 이 표에 날짜·쪽·수정 전후 문장으로 올립니다.</td></tr>
    <tr><td><b>제보 주소</b></td><td><a href="mailto:fulab@naver.com">fulab@naver.com</a> — 메일 제목에
      ‘정오표’를 적어 주세요.</td></tr>
    <tr><td><b>적어 주실 것</b></td><td>① 판본(종이책·전자책·영문판) ② 쪽 번호 또는 장·절 ③ 해당 문장
      ④ 근거(표준 문서 번호, Apple 지원 문서 번호, 실측값 등)</td></tr>
    <tr><td><b>처리</b></td><td>영업일 기준 2~3일 안에 접수 회신. 인용 근거를 확인한 뒤 반영 여부를 정하고,
      반영된 항목은 이 페이지 정오표와 다음 인쇄에 기록합니다.</td></tr>
    <tr><td><b>기술 문의</b></td><td>책의 원리·근거·서술에 대한 문의도 같은 주소로 받습니다. 다만 개별 기기의
      수리 방법·측정값·절차는 이 책이 다루지 않는 영역이라 답하지 않습니다.</td></tr>
    <tr><td><b>기기 수리 상담</b></td><td><a href="tel:+821082228289">010-8222-8289</a> ·
      <a href="{BIZ['booking']}" target="_blank" rel="noopener">네이버 예약</a> — 픽스유 천안 아이폰수리점</td></tr>
  </table>
  </div>
  <p class="note" style="margin-top:14px">영문판 Amazon KDP 등록 정보에는 AI 활용(초안 작성·번역·언어 교정, 표지
  아트)을 고지했습니다. 기술 내용과 판단, 최종 검수는 지은이가 했고, 외부 감수자를 세우지 않았다는 사실도 책에
  그대로 적었습니다. 근거 없는 판매량·별점·수상은 이 페이지에도 쓰지 않습니다.</p>

  <h2>자주 묻는 질문</h2>
  <div class="faq">
    {_KR_FAQ_HTML}
  </div>

  <h2>지은이</h2>
  <p>오명은은 충남 아산시 배방읍에서 아이폰·아이패드·맥북 수리점 <strong>픽스유 천안 아이폰수리점</strong>을
  운영하는 대표입니다. 매일 기기를 진단하고 복구하며 쌓은 기록을 블로그 205편으로 남겼고, 그 기록에서 반복되는
  오진과 손실을 원리로 다시 정리해 이 책을 썼습니다. 아이폰·아이패드·맥북 수리와 중고폰 판매를 함께 합니다.</p>
  <ul class="check">
    <li>인물 페이지 — <a href="/author-oh-myeongeun.html">오명은(곰곰히)</a> : 하는 일과 공식 채널, 글을 쓰는 방식</li>
    <li>영문 프로필 — <a href="/en-founder.html">Oh Myeong-eun (Gomgomhi)</a> : English profile</li>
    <li>영문판 페이지 — <a href="/en-iphone-repair.html">iPhone Repair Engineering</a></li>
    <li>시집 — <a href="/book-choseol.html">『초설』(Choseol)</a> · <a href="/en-choseol.html">CHOSEOL: The First Snow</a></li>
    <li>수리 안내 — <a href="/services.html">수리 항목 전체</a></li>
  </ul>

  <p class="note" style="margin-top:26px">이 페이지는 책의 구성과 수록 스펙, 판본별 출간 상태, 정오표·기술 문의
  창구를 안내합니다. 구매 링크와 국내 ISBN은 출간 승인 뒤에 반영하며, 확인되지 않은 값은 적지 않습니다.
  Apple Inc.와 제휴·후원·보증 관계가 없는 독립 출판물입니다. 저작권은 지은이 오명은에게 있습니다.</p>

  <div class="cta" style="margin-top:36px">
    <h2>책 이야기나 수리 문의는 전화로</h2>
    <p>매장은 연중무휴 · 평일 10:30~20:00 / 주말·공휴일 13:00~18:00입니다.</p>
    <div class="btnrow" style="justify-content:center;margin:0">
      <a class="btn ghost" href="{BIZ['booking']}" target="_blank" rel="noopener">네이버 예약</a>
      <a class="btn ghost" href="tel:+821082228289">전화 {BIZ['phone']}</a>
    </div>
  </div>
</article>
"""

# ------------------------------------------------------------------ 영문판
_EN_PARTS = [
    ("I", "The Engineering of Diagnosis",
     "What should be checked now — four layers from symptom down to cause", [
         "1 · Failure Is a Path, Not a Symptom — The Four-Layer Diagnostic Model",
         "2 · The Order in Which Power Flows — Boot Chain and Current Signature",
         "3 · Measure First — Diagnosis by Numbers, and Its Limits",
         "4 · Where Misdiagnosis Comes From — Six Places a Return Visit Reveals",
     ]),
    ("II", "Energy — Battery and Power Management",
     "Why a battery at 82% lasts a day on one device and shuts down at 30% on another", [
         "5 · The Chemistry of Lithium-Ion — Intercalation, the SEI, and the Three Axes of Ageing",
         "6 · Why It Shuts Down in the Cold — Internal Resistance and Voltage Sag",
         "7 · The BMS and the Truth About Charge — Coulomb Counting, Impedance Tracking, and the Percentage",
         "8 · Charging Algorithms and Battery Life — CC/CV, PPS, the 80% Limit, and Heat",
         "9 · Battery Safety and Regulation — Swelling, Thermal Runaway, Certification, and Disposal",
     ]),
    ("III", "Sight — The Display",
     "Why replacing a screen loses True Tone and kills Face ID", [
         "10 · How OLED Emits and Ages — Subpixels, Burn-In, and PWM",
         "11 · LTPO and Variable Refresh — LTPS with Oxide, ProMotion, and Power",
         "12 · The Screen Stack — When Glass-Only Replacement Works, and What It Risks",
         "13 · True Tone, Automatic Brightness, and Parts Pairing — MtSN and the Unknown Part",
         "14 · The Structure of Face ID — The Three TrueDepth Elements and the Transplant Rules",
     ]),
    ("IV", "Power In — Charging",
     "Why the same charger delivers 38 W to one device and 5 W to another", [
         "15 · The USB-PD Handshake — CC, BMC, PDO, PPS, and Lightning Versus USB-C",
         "16 · The Charging IC Lineage — Tristar, Hydra, U2, Tigris",
         "17 · Diagnosing a Charging Fault — Five Stages from Cable to Board",
         "18 · Protection Circuits and Post-Repair Safety Verification — TVS, OVP, Wireless Charging, Apple Pay",
     ]),
    ("V", "Water and Metal — Liquid and Corrosion",
     "Why a splashed phone fails two months later", [
         "19 · The Chemistry of Water and Electricity — Galvanic, Electrolytic, ECM, Dendrites",
         "20 · The First Hour — What the Reader Does, What the Specialist Does",
         "21 · Failure That Arrives Late — Creep Corrosion and Recurrence",
     ]),
    ("VI", "Board, Data, Pre-Owned",
     "How far a board can be repaired, and how to judge a used phone in 30 minutes", [
         "22 · Anatomy of the Board and Micro-Soldering — Principle, Possibility, and the Boundary",
         "23 · Data Recovery — Photos and Messages from a Device That Will Not Boot",
         "24 · Inspecting a Used iPhone in 30 Minutes — A Non-Destructive Check",
         "25 · Repair Quality, Warranty and Ethics — How to Choose a Repair Shop",
     ]),
]
_EN_PART_ROWS = "\n".join(
    f"<tr><td><b>Part {p}</b><br><span style=\"color:var(--muted);font-size:13.5px\">{name}</span></td>"
    f"<td>{'<br>'.join(ch)}</td><td style=\"font-size:14.5px;color:var(--muted)\">{q}</td></tr>"
    for p, name, q, ch in _EN_PARTS)

_EN_APPENDIX = [
    ("A", "Symptom-to-Cause Table, 120 entries", "One symptom, then the order in which candidates are eliminated."),
    ("B", "The 30-Minute Used-iPhone Inspection Sheet (Printable)",
     "Six stages and 60 numbered checks. No disassembly, no erasing."),
    ("C", "Quote and Consultation Checklist", "Ten questions for a repair shop — what a quote should contain, diagnosis versus guess."),
    ("D", "A Map of Structural Differences by Model", "iPhone 11 to 17, iPad and MacBook."),
    ("E", "Glossary of Terms and Symbols, Standards and Literature, Evidence Grades", "Terms used in the book, the standards behind them, A/B/C/D grading."),
]
_EN_APPENDIX_ROWS = "\n".join(
    f"<tr><td><b>{k}</b></td><td>{n}</td><td style=\"font-size:14.5px;color:var(--muted)\">{d}</td></tr>"
    for k, n, d in _EN_APPENDIX)

_EN_30MIN = [
    ("1", "0–4 min", "Exterior, screws, gaps, back glass", "B-1"),
    ("2", "4–9 min", "History, battery and lock state in Settings", "B-2"),
    ("3", "9–17 min", "Screen, touch, sensors, Face ID", "B-3"),
    ("4", "17–23 min", "Camera, sound, haptics", "B-4"),
    ("5", "23–27 min", "Charging and heat", "B-5"),
    ("6", "27–30 min", "Verdict", "B-6"),
]
_EN_30MIN_ROWS = "\n".join(
    f"<tr><td>{n}</td><td>{t}</td><td>{w}</td><td>{b}</td></tr>" for n, t, w, b in _EN_30MIN)

_EN_GRADES = [
    ("Anyone", "Non-destructive checks, settings, information", "Power off, stop charging, inspect the exterior and settings, back up, ask"),
    ("Trained", "Checks that need a tool or knowledge", "Confirm charging conditions with a USB power meter, software diagnostics, checks from official documents"),
    ("Specialist equipment", "Opening the device, part replacement, board work", "Principle, hazard and the questions to ask — no procedure"),
]
_EN_GRADE_ROWS = "\n".join(
    f"<tr><td><b>{g}</b></td><td>{d}</td><td>{s}</td></tr>" for g, d, s in _EN_GRADES)

_EN_TWELVE = [
    "Do not press, puncture or charge a swollen battery.",
    "Do not power on or charge a phone that has been in liquid.",
    "Do not dry it with a hair dryer or a heater.",
    "Do not put it in rice, salt or baking soda.",
    "Do not shake a wet phone to get the liquid out.",
    "Do not remove the battery or the display on your own.",
    "Do not force the back glass or the display off.",
    "Do not scrape or wipe the charging port with metal, a wet wipe or a cotton bud.",
    "Do not repeat erase or recovery mode without a backup.",
    "Do not use a battery or charger of unknown origin.",
    "Do not assume water resistance has returned after a repair.",
    "If there is heat, smoke or a burnt smell, switch it off, isolate it and hand it to a specialist.",
]
_EN_TWELVE_LI = "\n".join(f"    <li>{t}</li>" for t in _EN_TWELVE)

_EN_EDITIONS = [
    ("Kindle eBook", "Amazon KDP", "EPUB3 · KDP Select (90 days)", "$9.99", "In review"),
    ("Paperback", "Amazon KDP", "6 × 9 in · 250 pages · black &amp; white", "$24.99",
     "In review · ISBN 979-8-14935-557-0"),
    ("Korean paperback", "Bookk (POD)", "A5 148×210 mm · 308 pages · black &amp; white", "₩27,000",
     "Resubmitted 2026-12-07 · book no. 718390"),
    ("Korean ebook", "Upaper", "EPUB 2.0 · no DRM", "₩15,900",
     "Awaiting approval · key 356487 · release 2026-12-21"),
]
_EN_EDITION_ROWS = "\n".join(
    f"<tr><td><b>{n}</b></td><td>{p}</td><td>{s}</td><td>{pr}</td><td>{st}</td></tr>"
    for n, p, s, pr, st in _EN_EDITIONS)

EN_TECH_LD = {
    "@type": "Book",
    "@id": EN_TECH_ID,
    "name": "iPhone Repair Engineering",
    "alternateName": ["How iPhones Fail and How to Decide", "아이폰 수리 엔지니어링"],
    "author": {"@id": PERSON_ID},
    "inLanguage": "en",
    "numberOfPages": 250,
    "bookFormat": "Paperback",
    "isbn": "979-8-14935-557-0",
    "image": EN_TECH_IMG,
    "url": EN_TECH_URL,
    "genre": "Engineering · Technology",
    "publisher": {"@type": "Organization", "name": "Independently published"},
    "abstract": ("A technical guide to why iPhones fail — lithium-ion chemistry, OLED ageing, USB-PD negotiation, "
                 "corrosion electrochemistry — and to deciding what to check and what to stop. Six parts, "
                 "25 chapters, 50 diagrams, 43 photographs and 66 tables, with five appendices including a "
                 "120-entry symptom table and a 30-minute used-iPhone inspection sheet. 250 pages. No "
                 "disassembly, repair procedure or torque value is printed. In review at Amazon KDP as a "
                 "Kindle eBook and a 6 × 9 in paperback."),
    "translationOfWork": {"@id": TECH_ID},
    "mainEntityOfPage": {"@id": EN_TECH_URL + "#webpage"},
    "workExample": [
        {"@type": "Book", "name": "iPhone Repair Engineering (Kindle)", "bookFormat": "EBook",
         "inLanguage": "en", "author": {"@id": PERSON_ID}},
        {"@type": "Book", "name": "iPhone Repair Engineering (Paperback)", "bookFormat": "Paperback",
         "inLanguage": "en", "numberOfPages": 250, "isbn": "979-8-14935-557-0",
         "author": {"@id": PERSON_ID}},
        {"@type": "Book", "name": "아이폰 수리 엔지니어링 (Korean edition)", "bookFormat": "Paperback",
         "inLanguage": "ko", "numberOfPages": 308, "author": {"@id": PERSON_ID}},
    ],
}

_EN_FAQ = [
    ("What is iPhone Repair Engineering?",
     "A technical guide to why iPhones fail and how to decide what to do about it. Six parts and 25 chapters "
     "covering four-layer diagnostics, lithium-ion chemistry, OLED ageing and display stacking, USB-PD "
     "charging, liquid damage and corrosion, logic-board repair, data recovery and used-phone inspection — "
     "with 50 diagrams, 43 photographs, 66 tables and five appendices. 250 pages in paperback. As of "
     "7 December 2026 the Kindle and paperback editions are in review at Amazon KDP."),
    ("Does the book teach how to open or repair an iPhone?",
     "No. It is not a repair manual. Disassembly, battery removal, display separation, board measurement and "
     "soldering, and ultrasonic cleaning need specialist equipment and training, so the book prints no "
     "procedure, no screw map, no temperature, no torque value and no current to inject. What it does explain "
     "is why those processes are hazardous and what to verify when you hand a device to someone qualified. "
     "The boundary the book is built around is the moment a device is opened."),
    ("Does it list repair prices?",
     "No prices are printed, because repair cost depends on region, parts grade and season. Instead the book "
     "covers what a quote should contain, the questions that test 'the logic board needs replacing', and how "
     "to tell a diagnosis from a guess."),
    ("What is the 30-minute used-iPhone inspection?",
     "Appendix B, a printable sheet that checks a used device in six stages and 60 numbered items without "
     "opening it: exterior and assembly (0–4 min), history and battery in Settings (4–9 min), screen, touch, "
     "sensors and Face ID (9–17 min), camera, sound and haptics (17–23 min), charging and heat (23–27 min), "
     "and the verdict (27–30 min). It is designed to find the signals that say stop — a swollen battery "
     "first among them."),
    ("Where can I buy it, and when does it come out?",
     "Neither English edition is on sale yet. As of 7 December 2026 both are in review at Amazon Kindle "
     "Direct Publishing: a Kindle eBook at US$9.99 (enrolled in KDP Select for 90 days) and a paperback at "
     "US$24.99 with ISBN 979-8-14935-557-0, sold in all territories. Store links are added to this page once "
     "the review is complete. Korean editions (Bookk paperback, Upaper ebook) are also awaiting approval."),
    ("How do I report an error?",
     "Write to fulab@naver.com with the edition (Kindle, paperback or Korean), the page or chapter, the "
     "sentence, and the evidence (a standard or Apple support document number, or a measurement). Confirmed "
     "corrections are listed in the errata section of this page with the date, and carried into the next "
     "printing and the ebook revision."),
    ("Is the English edition the same book?",
     "Yes — the same manuscript in English. The Korean original, 아이폰 수리 엔지니어링, is the 308-page A5 "
     "paperback with the same six parts and 25 chapters. This page and the Korean page are linked with "
     "hreflang and translationOfWork."),
]

EN_TECH_FAQ_LD = {
    "@type": "FAQPage",
    "@id": EN_TECH_URL + "#faq",
    "inLanguage": "en",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in _EN_FAQ
    ],
}

EN_TECH_CRUMBS = {
    "@type": "BreadcrumbList",
    "@id": EN_TECH_URL + "#breadcrumb",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "iPhone Repair Engineering", "item": EN_TECH_URL},
    ],
}

_EN_FAQ_HTML = "".join(
    f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
    for i, (q, a) in enumerate(_EN_FAQ))

ENT = f"""
<div class="wrap breadcrumb"><a href="/">Home</a> › iPhone Repair Engineering</div>
<article class="wrap" lang="en">
  <div class="book-hero">
    <figure class="book-cover">
      <img src="{EN_TECH_IMG_PATH}" width="{EN_TECH_IMG_W}" height="{EN_TECH_IMG_H}" alt="{EN_TECH_IMG_ALT}" fetchpriority="high">
      <figcaption>Cover · <em>iPhone Repair Engineering: How iPhones Fail and How to Decide</em></figcaption>
    </figure>
    <div>
      <h1>iPhone Repair Engineering — How iPhones Fail and How to Decide</h1>
      <p class="lead">Not a parts-replacement manual. It explains <strong>why</strong> iPhones fail — the
      chemistry that ages a lithium-ion cell, the physics that collapses voltage below freezing, the emitter
      degradation behind burn-in, the USB Power Delivery negotiation that drops a 38 W charger to 5 W, the
      electrochemistry that turns a splash of water into a failure two months later — and then how to
      <strong>decide</strong> what to check and where to stop. Six parts, 25 chapters, 250 pages.</p>
      <ul class="info-list">
        <li><b>Title</b><span>iPhone Repair Engineering — How iPhones Fail and How to Decide</span></li>
        <li><b>Author</b><span>Myeongeun Oh (오명은) — owner of FIX U Cheonan iPhone Repair, Korea</span></li>
        <li><b>Contents</b><span>6 parts · 25 chapters · 50 diagrams · 43 photographs · 66 tables · 5 appendices</span></li>
        <li><b>Length</b><span>Paperback 250 pages · 6 × 9 in · black &amp; white</span></li>
        <li><b>Formats</b><span>Kindle eBook (US$9.99) · Paperback (US$24.99, ISBN 979-8-14935-557-0)</span></li>
        <li><b>Publication</b><span>December 2026 · Amazon KDP · all territories</span></li>
        <li><b>Status</b><span>In review on Amazon KDP — <strong>Coming Soon</strong></span></li>
      </ul>
      <p class="note" style="margin-top:16px"><b>한국어</b> — 같은 책의 국문판 안내는
      <a href="/book-iphone-repair.html">『아이폰 수리 엔지니어링』 페이지</a>에 있습니다. 지은이 소개는
      <a href="/en-founder.html">영문 프로필</a>과 <a href="/author-oh-myeongeun.html">국문 인물 페이지</a>에서 봅니다.</p>
    </div>
  </div>

  <h2>About the book</h2>
  <p>It began at a repair counter. A customer says “it just won't turn on,” and that sentence contains no
  observation at all. Not turning on is a result; the paths to that result are several. When the time it was
  last used, what was on the screen, whether anything happened when the charger went in, whether it vibrated,
  whether it met water or a drop — when those are missing, diagnosis starts as a guess, and a diagnosis that
  starts as a guess usually ends as a replacement.</p>
  <p>So the book builds the structure first: <strong>from symptom down to cause</strong> in four layers —
  symptom, functional block, circuit, physical — with a note at each layer of what can be seen there and what
  cannot. On top of that sit lithium-ion chemistry, OLED emission and ageing, USB-PD negotiation and the
  electrochemistry of liquid damage. Principle at textbook depth, execution left clearly undone: a reader who
  knows the principle knows what to ask, and a reader who knows what to ask avoids the wrong repair.</p>
  <p>These three lines come from the back cover:</p>
  <blockquote class="verse" style="border-left:4px solid var(--accent);padding:10px 0 10px 16px;margin:16px 0;color:#1f2937">Why a device whose battery reads 82% lasts a day on one phone and shuts down at 30% on another;<br>
  why replacing a screen loses True Tone and kills Face ID;<br>
  why a phone that fell in water fails two months later.</blockquote>

  <h2>What the book does not do — the boundary</h2>
  <p>It is <strong>not a repair manual</strong>. Opening a device, removing a battery, separating a display,
  measuring or repairing a board, and ultrasonic cleaning require specialist equipment and training, and the
  book does not teach those procedures. It prints <strong>no</strong> disassembly order, screw map,
  temperature, torque value or voltage to inject. A procedure loses the most important thing the moment it is
  written down — the conditions. The same screw, on a device with a swollen battery and one without, gives a
  different result at the same force.</p>
  <p>What it covers instead, at length, is what a reader can do: <strong>observe, confirm, back up, ask and
  stop</strong> — how to read a quote, a sheet that inspects a used device in 30 minutes, and ten questions
  to ask a good repair shop. A book for the bench and the bag, not the desk.</p>

  <h2>Six parts, 25 chapters — the question each part answers</h2>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:680px">
    <tr><th>Part</th><th>Chapters</th><th>The question it answers</th></tr>
{_EN_PART_ROWS}
    <tr><th colspan="3">6 parts · 25 chapters · 250 pages</th></tr>
  </table>
  </div>

  <h2>What is inside — the numbers</h2>
  <ul class="check">
    <li><strong>50 diagrams</strong> — two safety diagrams and 48 in the chapters, drawn by the author as vector artwork.</li>
    <li><strong>43 photographs</strong> — six part openers and 37 at chapter ends, all taken by the author in the shop.</li>
    <li><strong>66 tables</strong> — observation items, candidates per symptom and decision criteria.</li>
    <li><strong>120-entry symptom table</strong> — Appendix A: one symptom, then the order in which candidates are eliminated.</li>
    <li><strong>Five appendices</strong> — symptom table, 30-minute used-iPhone sheet, quote and consultation checklist, structural map by model, glossary and evidence grades.</li>
    <li><strong>Evidence grades A/B/C</strong> — A for international standards and manufacturer documentation, B for agreement across independent sources, C for field practice stated as field practice. Unverified claims (D) are not printed, and every number travels with the conditions that produced it.</li>
  </ul>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:560px">
    <tr><th>Appendix</th><th>Title</th><th>What it holds</th></tr>
{_EN_APPENDIX_ROWS}
  </table>
  </div>

  <h2>Appendix B — the 30-minute used-iPhone sheet</h2>
  <p class="sub" style="margin-bottom:14px">No disassembly, no battery removal, no erasing. Thirty minutes is
  not the time to find a good device; it is the time to find the signal that says <strong>stop</strong>.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:520px">
    <tr><th>Stage</th><th>Time</th><th>What you do</th><th>Sheet</th></tr>
{_EN_30MIN_ROWS}
  </table>
  </div>
  <p class="note" style="margin-top:14px">Sixty numbered checks across six stages. The Settings stage covers
  model and capacity, iOS version, parts and service history, battery maximum capacity and cycle count,
  activation lock, device management (MDM), IMEI agreement and panic logs in Analytics Data.
  <strong>The stop signal</strong> — a lifted screen or back glass, or a device that rocks on a flat surface,
  means suspect a swollen battery and stop the deal. Do not press on it to check.</p>

  <h2>Safety and the three boundaries</h2>
  <p>Every chapter opens with the grade of action it covers. The grade marks how far the book goes; it is not a
  promise that everything up to that line is safe.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:560px">
    <tr><th>Grade</th><th>Meaning</th><th>What is covered at this grade</th></tr>
{_EN_GRADE_ROWS}
  </table>
  </div>
  <p style="margin-top:18px">And a list that repeats in every chapter — <strong>twelve things never to
  do</strong>. The repetition is safety design, not an editing accident.</p>
  <ol>
{_EN_TWELVE_LI}
  </ol>

  <h2>Editions and availability</h2>
  <p class="sub" style="margin-bottom:14px">As of 7 December 2026. None of the editions is on sale yet; store
  links are added to this page once the review is complete.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:640px">
    <tr><th>Edition</th><th>Platform</th><th>Format</th><th>Price</th><th>Status</th></tr>
{_EN_EDITION_ROWS}
  </table>
  </div>
  <p class="note" style="margin-top:14px">The paperback ISBN <strong>979-8-14935-557-0</strong> was issued by
  Amazon KDP. The Korean paperback was re-laid out at A5, 308 pages, because Bookk does not offer the original
  trim size; its Korean ISBN is issued after Bookk approves the title, and is not printed anywhere until then.
  The Kindle eBook is enrolled in KDP Select for 90 days, so it can be borrowed in Kindle Unlimited.</p>

  <h2 id="errata">Errata &amp; Technical Contact</h2>
  <p class="sub" style="margin-bottom:14px">Confirmed errors are not concealed. If a typo, a number, a source
  or a quotation is wrong, please report it. Confirmed corrections are listed here with the date and carried
  into the next printing and the ebook revision.</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch">
  <table style="min-width:560px">
    <tr><th>Item</th><th>Details</th></tr>
    <tr><td><b>Confirmed errata</b></td><td><b>None</b> as of 7 December 2026 (first edition, in review). Once a
      report is received and its evidence checked, it is listed here with the date, the page and the sentence
      before and after.</td></tr>
    <tr><td><b>Contact</b></td><td><a href="mailto:fulab@naver.com">fulab@naver.com</a> — please put “Errata” in
      the subject line.</td></tr>
    <tr><td><b>Please include</b></td><td>① edition (Kindle, paperback, Korean) ② page or chapter ③ the
      sentence ④ the evidence (a standard or Apple support document number, or a measurement)</td></tr>
    <tr><td><b>What happens</b></td><td>An acknowledgement within two to three business days. The cited evidence
      is checked, a decision is made, and accepted corrections are recorded in this errata table and in the next
      printing.</td></tr>
    <tr><td><b>Technical questions</b></td><td>Questions about the principle, the evidence or the wording are
      welcome at the same address. Questions about a particular device — how to repair it, what to measure — are
      outside what this book covers and are not answered.</td></tr>
    <tr><td><b>Device repair</b></td><td>FIX U Cheonan iPhone Repair, Asan, Korea — call
      <a href="tel:+821082228289">+82 10-8222-8289</a> or book online at
      <a href="{BIZ['booking']}" target="_blank" rel="noopener">Naver</a>.</td></tr>
  </table>
  </div>
  <p class="note" style="margin-top:14px">The Amazon KDP listing discloses the use of AI tools (drafting,
  translation and language editing, and the cover art). The technical content, the judgements and the final
  review were the author's, and the book states plainly that no external reviewer was appointed. No sales
  figures, ratings or awards are claimed on this page.</p>

  <h2>Frequently asked questions</h2>
  <div class="faq">
    {_EN_FAQ_HTML}
  </div>

  <h2>About the author</h2>
  <p><strong>Myeongeun Oh</strong> runs <a href="/en-founder.html">FIX U Cheonan iPhone Repair</a> in
  Baebang-eup, Asan, South Korea — an independent iPhone, iPad and MacBook repair shop about seven minutes on
  foot from Cheonan-Asan Station. He kept a record of the devices he diagnosed and recovered in 205 blog posts,
  then rewrote the misdiagnoses and losses that kept repeating into this book, starting from the principle.</p>
  <ul class="check">
    <li>English profile — <a href="/en-founder.html">Oh Myeong-eun (Gomgomhi)</a></li>
    <li>Korean profile — <a href="/author-oh-myeongeun.html">오명은 (곰곰히)</a></li>
    <li>Korean edition page — <a href="/book-iphone-repair.html">아이폰 수리 엔지니어링</a></li>
    <li>Poetry — <a href="/en-choseol.html">CHOSEOL: The First Snow</a> · <a href="/book-choseol.html">초설</a></li>
    <li>Repair guides — <a href="/services.html">FIX U repair services</a></li>
  </ul>

  <p class="note" style="margin-top:26px">This page describes the book's structure, its contents and the
  publication status of each edition, and gives the address for errata and technical questions. Store links and
  the Korean ISBN are added after approval; no unverified figure is printed. Independent publication, not
  affiliated with, sponsored by, or endorsed by Apple Inc. Copyright remains with Myeongeun Oh.</p>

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
