# -*- coding: utf-8 -*-
"""2026-12-20 10:xx 회차 — 회장님 확정 조건으로 전국 택배수리 안내 페이지 `mail-in-repair.html` 생성.

확정 조건(2026-12-20 09:xx~10:xx 지시):
- 왕복 택배비: 매장으로 보낼 때 고객 부담(선불 · 우체국·편의점·일반 택배 모두 가능 · 뽁뽁이 등 완충 포장 권장),
  수리 완료 후 고객에게 반송할 때 픽스유 전액 부담
- 절차: 접수/상담 → 기기 발송 → 매장 입고·정밀 점검 및 견적 안내 → 수리 완료 후 작동 테스트 영상 발송
  → 수리비 입금 확인 → 픽스유 부담 반송 발송
- 결제: 계좌이체(현금입금). 「수리 완료 및 작동 테스트 영상 확인 후 안내드리는 사업자 계좌로
  계좌이체(현금입금)해 주시면 당일 또는 익영업일 발송」 · 현금영수증·세금계산서 발급 가능
- 수리 기간: 영업일 기준 약 3~4일, 메인보드 등 고난도 수리는 약 1주일
- NAP: 기존 사이트와 100% 일치(충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호 · 오명은 ·
  010-8222-8289 · https://naver.me/FswxE60C · 2025년 11월 개업)
- 주의사항: 분실·파손 방지를 위한 데이터 백업·유심/케이스 분리·완충 포장·파손 주의 표기 (실용 안내)

구조: winter-year-end.html 과 같은 상세 페이지와 동일한 <head>·헤더·푸터를 쓰고,
JSON-LD @graph에 Organization/LocalBusiness/WebSite/WebPage/Service/FAQPage/BreadcrumbList 를 싣는다.
멱등: 매번 같은 파일을 다시 만든다.
"""
import hashlib
import io
import json
import os
import re

D = os.path.dirname(os.path.abspath(__file__))
BASE = "https://newlife0214509-ome.github.io"
PAGE = "mail-in-repair.html"
URL = BASE + "/" + PAGE
PERSON_ID = BASE + "/#person"
TITLE = "전국 택배수리 — 아이폰·아이패드·맥북 수리, 반송비 픽스유 부담 | 픽스유 천안 아이폰수리점"
DESC = ("전국에서 택배로 아이폰·아이패드·맥북 수리를 맡기세요. 보내실 때 택배비는 고객 선불, 수리 후 반송은 "
        "픽스유 전액 부담. 정밀 점검·견적 안내 → 수리 완료 후 작동 테스트 영상 → 수리비 계좌이체(현금입금·"
        "현금영수증·세금계산서) 확인 → 당일 또는 익영업일 반송. 영업일 기준 약 3~4일, 메인보드 등 고난도 약 1주일.")
SERVICE_NAME = "전국 택배수리"
SERVICE_DESC = ("전국에서 택배로 아이폰·아이패드·맥북 수리를 접수. 매장으로 보낼 때는 고객 부담(선불), 수리 후 반송은 "
                "픽스유 전액 부담. 입고 후 정밀 점검·견적 안내, 수리 완료 후 작동 테스트 영상 발송, 수리비 계좌이체"
                "(현금입금) 확인 후 당일 또는 익영업일 반송. 영업기준 약 3~4일, 메인보드 등 고난도 수리는 약 1주일.")

AREAS = ["아산시 배방읍", "아산시 탕정면", "천안시 서북구 불당동", "천안시 동남구 쌍용동",
         "천안시 서북구 두정동", "천안시 서북구 성정동", "천안시 서북구 백석동",
         "천안시 동남구 신부동", "천안역 일대", "천안아산역 일대",
         "아산시 온양동", "천안시 동남구 청수동", "천안시 동남구 신방동",
         "천안시 서북구 성성동", "천안시 동남구 봉명동", "아산시 신창면",
         "세종특별자치시", "공주시", "예산군", "홍성군 내포신도시", "당진시", "평택시",
         "아산시", "천안시"]

FAQ = [
    ("어떤 기기까지 택배수리가 되나요?",
     "아이폰·아이패드·맥북의 액정, 배터리, 후판(뒷유리), 충전단자, 침수 세척, 메인보드, 데이터 복구를 다룹니다. 기종과 증상을 먼저 알려주시면 수리 가능 여부를 확인해 안내드립니다."),
    ("택배비는 누가 부담하나요?",
     "매장으로 보내실 때는 고객님 부담(선불)이고, 수리 후 고객님께 반송할 때는 픽스유가 전액 부담합니다."),
    ("수리비는 어떻게 결제하나요?",
     "수리 완료 및 작동 테스트 영상 확인 후 안내드리는 사업자 계좌로 계좌이체(현금입금)해 주시면 당일 또는 익영업일 발송합니다. 현금영수증과 세금계산서 발급이 가능합니다."),
    ("수리는 얼마나 걸리나요?",
     "영업일 기준 약 3~4일이며, 메인보드 등 고난도 수리는 약 1주일입니다. 부품 수급과 택배 일정에 따라 달라질 수 있어 접수할 때 예상 기간을 안내드립니다."),
    ("수리 후 작동 확인은 어떻게 하나요?",
     "수리가 끝나면 화면·터치·충전·카메라 등 작동 테스트 영상을 찍어 보내드립니다. 영상을 확인하신 뒤 수리비를 입금해 주시면 됩니다."),
    ("데이터는 지워지나요?",
     "수리를 위해 기기를 초기화하지 않습니다. 다만 분실·파손에 대비해 발송 전에 백업해 주세요."),
    ("가격은 얼마인가요?",
     "기종·증상·부품 수급에 따라 달라서 먼저 연락 주시면 수리 가능 여부와 예상 비용을 안내드립니다."),
    ("현금영수증·세금계산서 발급이 되나요?",
     "네, 현금영수증과 세금계산서 모두 발급 가능합니다."),
]

BODY = """<div class="wrap breadcrumb"><a href="/">홈</a> › <a href="/services.html">수리 항목</a> › 전국 택배수리</div>
<article class="wrap">
<h1>전국 택배수리 — 아이폰·아이패드·맥북 수리</h1>
<p class="lead">멀리서도 택배로 아이폰·아이패드·맥북 수리를 맡기실 수 있습니다. 매장으로 보내실 때의 택배비는 고객님 부담(선불)이고, 수리 후 고객님께 반송하는 택배비는 픽스유가 전액 부담합니다. 보내시기 전에 전화(010-8222-8289)나 네이버 예약으로 <strong>기종과 증상</strong>을 알려주시면 수리 가능 여부·예상 시간·비용을 먼저 안내드립니다.</p>
<div class="kv">
<div><b>영업일 3~4일</b><span>택배수리 기간</span></div>
<div><b>약 1주일</b><span>메인보드 등 고난도 수리</span></div>
<div><b>픽스유 전액 부담</b><span>수리 후 반송 택배비</span></div>
<div><b>계좌이체(현금입금)</b><span>현금영수증·세금계산서 가능</span></div>
</div>

<h2>택배수리 진행 순서</h2>
<table>
<tr><th>순서</th><th>할 일</th><th>안내</th></tr>
<tr><td>1</td><td><strong>수리 접수·상담</strong></td><td>전화 <a href="tel:+821082228289">010-8222-8289</a> 또는 <a href="https://naver.me/FswxE60C" target="_blank" rel="noopener">네이버 예약</a>으로 기종·증상·연락처를 알려주세요. 수리 가능 여부, 예상 시간, 비용을 먼저 안내드립니다.</td></tr>
<tr><td>2</td><td><strong>기기 발송</strong></td><td>안내드린 주소(아래 「보내실 곳」)로 고객님이 기기를 보내 주세요. 보내실 때 택배비는 고객님 부담(선불)입니다. 우체국·편의점·일반 택배 모두 가능합니다.</td></tr>
<tr><td>3</td><td><strong>매장 입고·정밀 점검 및 견적 안내</strong></td><td>기기가 입고되면 정밀 점검을 하고 작업 범위와 수리비를 안내드립니다. 진행 여부를 확인한 뒤 수리를 시작합니다.</td></tr>
<tr><td>4</td><td><strong>수리 완료 후 작동 테스트 영상 발송</strong></td><td>수리가 끝나면 화면·터치·충전·카메라·소리 등 작동 테스트 영상을 찍어 보내드립니다.</td></tr>
<tr><td>5</td><td><strong>수리비 입금 확인</strong></td><td>작동 테스트 영상을 확인하신 뒤 안내드리는 사업자 계좌로 수리비를 계좌이체(현금입금)해 주세요. 입금을 확인합니다.</td></tr>
<tr><td>6</td><td><strong>픽스유 부담 반송 발송</strong></td><td>입금이 확인되면 반송 택배비는 픽스유가 전액 부담하여 당일 또는 익영업일 발송합니다.</td></tr>
</table>
<p class="note">수리를 위해 기기를 초기화하지 않습니다. 다만 침수·메인보드 손상처럼 저장장치가 영향을 받은 경우에는 작업 전에 먼저 말씀드립니다.</p>

<h2>왕복 택배비 — 보내실 때와 받으실 때</h2>
<table>
<tr><th>구간</th><th>부담</th><th>안내</th></tr>
<tr><td>보내실 때 (고객 → 픽스유)</td><td><strong>고객 부담(선불)</strong></td><td>우체국·편의점·일반 택배 모두 이용하실 수 있습니다. 뽁뽁이(에어캡) 등 완충재로 포장해 주세요.</td></tr>
<tr><td>수리 후 반송 (픽스유 → 고객)</td><td><strong>픽스유 전액 부담</strong></td><td>수리비 입금이 확인되면 당일 또는 익영업일 발송합니다.</td></tr>
</table>

<h2>수리 기간</h2>
<p>택배수리는 <strong>영업일 기준 약 3~4일</strong>이 걸립니다. <strong>메인보드 등 고난도 수리는 약 1주일</strong>이 걸립니다. 주말·공휴일과 택배 일정, 부품 수급에 따라 달라질 수 있어 접수할 때 예상 기간을 먼저 안내드립니다.</p>
<p>매장 입고 후 작업 자체는 아이폰은 부품 재고가 있으면 보통 당일, 아이패드는 보통 다음 날 저녁입니다 — <a href="/iphone-repair-time.html">수리 시간 안내</a>.</p>

<h2>보내실 곳 — 받는 주소와 연락처</h2>
<ul class="info-list">
<li><b>받는 분</b><span>오명은 (픽스유 천안 아이폰수리점)</span></li>
<li><b>주소</b><span>충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호 (우 31470)</span></li>
<li><b>전화</b><span><a href="tel:+821082228289">010-8222-8289</a></span></li>
<li><b>예약</b><span><a href="https://naver.me/FswxE60C" target="_blank" rel="noopener">네이버 예약</a></span></li>
<li><b>영업시간</b><span>연중무휴 · 평일 10:30~20:00 · 주말·공휴일 13:00~18:00</span></li>
</ul>
<p>보내시기 전에 전화나 네이버 예약으로 <strong>기종과 증상</strong>을 먼저 알려주시면 수리 가능 여부와 예상 기간·비용을 안내드린 뒤 보내실 주소를 다시 확인해 드립니다.</p>

<h2>결제·증빙 — 계좌이체(현금입금)</h2>
<p>수리 완료 및 작동 테스트 영상 확인 후 안내드리는 <strong>사업자 계좌로 계좌이체(현금입금)</strong>해 주시면 당일 또는 익영업일 발송합니다.</p>
<ul class="check">
<li><strong>결제 수단</strong> — 계좌이체(현금입금). 계좌번호는 수리 완료·작동 테스트 영상과 함께 안내드립니다.</li>
<li><strong>현금영수증·세금계산서</strong> — 현금영수증과 세금계산서 발급이 가능합니다. 필요하시면 말씀해 주세요.</li>
<li><strong>금액 안내</strong> — 수리비는 정밀 점검 뒤 견적 안내 단계에서 먼저 말씀드리고, 작업을 진행한 뒤 입금을 요청합니다.</li>
</ul>

<h2>택배수리로 맡기실 수 있는 작업</h2>
<p>아이폰·아이패드·맥북의 <strong>액정, 배터리, 후판(뒷유리), 충전단자, 침수 세척, 메인보드, 데이터 복구</strong>를 다룹니다. 수리 항목 전체는 <a href="/services.html">수리 항목</a>에 정리했습니다.</p>

<h2>보내시기 전에 확인해 주세요</h2>
<ul class="check">
<li><strong>데이터 백업</strong> — 분실·파손에 대비해 발송 전에 사진·연락처 등을 꼭 백업해 주세요 — <a href="/iphone-backup-before-repair.html">수리 전 백업 안내</a></li>
<li><strong>유심·케이스 분리</strong> — 유심(USIM), 메모리카드, 케이스, 액세서리는 빼고 기기 본체만 보내 주세요.</li>
<li><strong>완충 포장</strong> — 뽁뽁이(에어캡) 등 완충재로 두툼하게 감싸 주세요. 기기보다 조금 큰 박스를 쓰면 더 안전합니다.</li>
<li><strong>파손 주의 표기</strong> — 박스 겉면에 「파손 주의 — 유리 제품」처럼 적어 주시면 취급에 도움이 됩니다.</li>
<li><strong>활성화 잠금(나의 찾기)</strong> — 활성화 잠금이 걸린 기기는 수리할 수 없습니다. 가능하면 잠금을 해제하거나 비밀번호를 알려주세요.</li>
<li><strong>비밀번호</strong> — 수리를 위해 초기화하지 않습니다. 다만 비밀번호를 모르는 기기는 부팅 확인이 제한될 수 있습니다.</li>
<li><strong>물·충격 이력</strong> — 침수나 낙하 이력이 있으면 접수할 때 미리 알려주세요.</li>
</ul>
<p class="note">택배 운송 중 분실·파손은 택배사 약관에 따라 처리됩니다. 보내실 때 운송장 번호를 저장해 두시면 확인이 빠릅니다.</p>

<h2>보증과 AS</h2>
<ul class="check">
<li>일반 부품 <strong>2주</strong>, 메인보드 <strong>1개월</strong> (동일 증상에 한함) — <a href="/repair-warranty-as.html">수리 후 보증·AS</a></li>
<li>아이폰은 부품 재고가 있으면 보통 <strong>당일</strong>, 아이패드는 보통 <strong>다음 날 저녁</strong> 출고</li>
<li><strong>택배 왕복 기간은 수리 기간과 별개</strong>입니다</li>
</ul>

<h2>매장 오시는 길·영업시간</h2>
<p>직접 방문하실 때는 2025년 11월 개업한 충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호 매장으로 오시면 됩니다. 천안아산역 1번 출구에서 도보 약 7분(400m)이고 건물 지하 4층까지 2시간 무료 주차가 됩니다. 평일 10:30~20:00, 주말·공휴일 13:00~18:00(연중무휴)입니다 — <a href="/visit.html">오시는 길·주차</a>.</p>
<p>수리비가 어떻게 정해지는지, 같은 증상의 견적을 비교하는 기준은 <a href="/iphone-repair-cost.html">수리비 견적 기준</a>에 정리했습니다.</p>
"""

CTA = """<div class="faq">
<h2>자주 묻는 질문</h2>
%s
</div>
<div class="cta" style="margin-top:34px">
      <h2>기종과 증상을 알려주시면 바로 안내드립니다</h2>
      <p>충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호 · 연중무휴 · 지하 4층 2시간 무료 주차</p>
      <div class="btnrow" style="justify-content:center;margin:0">
        <a class="btn ghost" href="https://naver.me/FswxE60C" target="_blank" rel="noopener">네이버 예약</a>
        <a class="btn ghost" href="tel:+821082228289">전화 010-8222-8289</a>
      </div>
    </div>
<p style="margin-top:22px"><a href="/services.html">← 수리 항목 전체 보기</a></p>
</article>"""

# ---------------------------------------------------------------- 템플릿(상세 페이지와 같은 헤더·푸터)
tpl = io.open(os.path.join(D, "winter-year-end.html"), encoding="utf-8").read()
m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', tpl, re.S)
graph = json.loads(m.group(1))["@graph"]
org, lb, site = graph[0], graph[1], graph[2]
assert org["@type"] == "Organization" and lb["@type"] == "LocalBusiness" and site["@type"] == "WebSite"
assert lb.get("sameAs") == ["https://blog.naver.com/loveinfixu", "https://place.map.kakao.com/1409498665", "https://naver.me/FswxE60C"]

webpage = {"@type": "WebPage", "@id": URL + "#webpage", "name": TITLE, "inLanguage": "ko-KR",
           "isPartOf": {"@id": BASE + "/#website"},
           "author": {"@type": "Person", "@id": PERSON_ID, "name": "오명은", "alternateName": "곰곰히"}}
service = {"@type": "Service",
           "@id": BASE + "/#service-" + hashlib.md5(SERVICE_NAME.encode("utf-8")).hexdigest()[:8],
           "name": SERVICE_NAME, "serviceType": SERVICE_NAME, "category": "수리 서비스 (RepairService)",
           "description": SERVICE_DESC, "provider": {"@id": BASE + "/#fixu"},
           "brand": {"@id": BASE + "/#org"}, "areaServed": AREAS}
faqpage = {"@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in FAQ]}
breadcrumbs = {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "홈", "item": BASE + "/"},
    {"@type": "ListItem", "position": 2, "name": "수리 항목", "item": BASE + "/services.html"},
    {"@type": "ListItem", "position": 3, "name": "전국 택배수리", "item": URL},
]}
ld_json = json.dumps({"@context": "https://schema.org", "@graph": [org, lb, site, webpage, service, faqpage, breadcrumbs]},
                     ensure_ascii=False, separators=(",", ":"))

faq_html = "\n".join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in FAQ)
main_html = BODY + "\n" + (CTA % faq_html)

out = tpl
out = re.sub(r"<title>.*?</title>", "<title>" + TITLE + "</title>", out, count=1)
out = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + DESC + '">', out, count=1)
out = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="' + URL + '">', out, count=1)
out = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="' + TITLE + '">', out, count=1)
out = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="' + DESC + '">', out, count=1)
out = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="' + URL + '">', out, count=1)
assert out.count('<script type="application/ld+json">') == 1
out = re.sub(r'<script type="application/ld\+json">.*?</script>',
             lambda _: '<script type="application/ld+json">' + ld_json + '</script>', out, count=1, flags=re.S)
i = out.index('<main id="main">')
j = out.index('</main>')
out = out[:i] + '<main id="main">\n' + main_html + '\n' + out[j:]

# 내부 링크 확인: 존재하지 않는 /xxx.html 링크가 없는지
for href in set(re.findall(r'href="(/[^"#]*\.html)', out)):
    assert os.path.exists(os.path.join(D, href[1:])), href

path = os.path.join(D, PAGE)
io.open(path, "w", encoding="utf-8", newline="\n").write(out)
head = out.split("</head>")[0].encode()
print("wrote", path, len(out.encode()), "bytes · head", len(head), "bytes (limit 9300)")
