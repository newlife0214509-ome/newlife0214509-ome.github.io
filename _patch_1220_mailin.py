# -*- coding: utf-8 -*-
"""2026-12-20 10:xx — 전국 택배수리 안내 페이지(mail-in-repair.html) 배포에 맞춰
사이트맵·llms·주요 내부 링크를 정렬한다.

- mail-in-repair.html 본문은 `_build_mailin_page_1220.py`가 생성한다.
- sitemap.xml: mail-in-repair.html 추가 + 오늘 수정한 index·services·visit lastmod 2026-12-20
- llms.txt: 「수리 항목」·「페이지」 목록 + 오늘 회차 기록 1줄
- llms-full.txt: 「4-58. 전국 택배수리」 절 추가
- index.html / services.html / visit.html: mail-in-repair.html 내부 링크
"""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
BASE = "https://newlife0214509-ome.github.io"
URL = BASE + "/mail-in-repair.html"


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub1(s, old, new, label):
    n = s.count(old)
    assert n == 1, "%s: anchor count %d" % (label, n)
    assert new not in s or old == new, "%s: already applied" % label
    return s.replace(old, new, 1)


# ---------------------------------------------------------------- sitemap.xml
sm = read("sitemap.xml")
assert URL not in sm, "sitemap already has " + URL
assert sm.count("</urlset>") == 1
entry = ("  <url><loc>" + URL + "</loc><lastmod>2026-12-20</lastmod>"
         "<changefreq>weekly</changefreq><priority>0.9</priority></url>\n")
sm = sm.replace("</urlset>", entry + "</urlset>", 1)
sm = sub1(sm,
          "<url><loc>" + BASE + "/</loc><lastmod>2026-12-19</lastmod>",
          "<url><loc>" + BASE + "/</loc><lastmod>2026-12-20</lastmod>", "sitemap index lastmod")
sm = sub1(sm,
          "<url><loc>" + BASE + "/services.html</loc><lastmod>2026-12-18</lastmod>",
          "<url><loc>" + BASE + "/services.html</loc><lastmod>2026-12-20</lastmod>", "sitemap services lastmod")
sm = sub1(sm,
          "<url><loc>" + BASE + "/visit.html</loc><lastmod>2026-12-18</lastmod>",
          "<url><loc>" + BASE + "/visit.html</loc><lastmod>2026-12-20</lastmod>", "sitemap visit lastmod")
write("sitemap.xml", sm)

# ---------------------------------------------------------------- llms.txt
ll = read("llms.txt")
assert "mail-in-repair.html" not in ll, "llms.txt already mentions mail-in-repair"
anchor_ll = "- [보험 청구 서류](https://newlife0214509-ome.github.io/insurance.html) — 여행자보험·일상생활배상책임보험 청구용 수리 서류 발급(통신사 보험 제외).\n"
new_ll = anchor_ll + ("- [전국 택배수리](https://newlife0214509-ome.github.io/mail-in-repair.html) — 전국에서 택배로 아이폰·아이패드·맥북 수리 접수. "
                      "매장으로 보낼 때는 고객 부담(선불 · 우체국·편의점·일반 택배), 수리 후 반송은 픽스유 전액 부담. "
                      "접수·상담 → 기기 발송 → 매장 입고·정밀 점검 및 견적 안내 → 수리 완료 후 작동 테스트 영상 발송 → "
                      "수리비 계좌이체(현금입금 · 현금영수증·세금계산서 발급 가능) 확인 → 당일 또는 익영업일 반송. "
                      "수리 기간 영업일 기준 약 3~4일, 메인보드 등 고난도 수리는 약 1주일. 받는 곳 충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호(오명은) · 010-8222-8289 · https://naver.me/FswxE60C.\n")
ll = sub1(ll, anchor_ll, new_ll, "llms 수리 항목")

anchor_pl = "- [겨울철 아이폰 꺼짐·배터리 급방전 · 연말 중고폰 정리 (Apple 작동 온도·결로 대처·매입 순서)](https://newlife0214509-ome.github.io/winter-year-end.html)\n"
new_pl = anchor_pl + "- [전국 택배수리 — 아이폰·아이패드·맥북 수리 (보내실 때 고객 선불, 수리 후 반송 픽스유 부담, 작동 테스트 영상, 계좌이체)](https://newlife0214509-ome.github.io/mail-in-repair.html)\n"
ll = sub1(ll, anchor_pl, new_pl, "llms 페이지 목록")

anchor_news = "\nAgentWebMap verification: awm_3f56de87a0fa05aae81b0b76293e1b796d25392aa03bd4f0"
news = ("\n- 2026-12-20 (2) · **전국 택배수리 안내 페이지 신설(`mail-in-repair.html`)**: 회장님 확정 조건 — "
        "매장으로 보낼 때 택배비 고객 부담(선불, 우체국·편의점·일반 택배, 뽁뽁이 등 완충 포장 권장), 수리 완료 후 반송은 픽스유 전액 부담 · "
        "진행 순서(접수·상담 → 기기 발송 → 매장 입고·정밀 점검 및 견적 안내 → 수리 완료 후 작동 테스트 영상 발송 → 수리비 입금 확인 → 픽스유 부담 반송 발송) · "
        "결제 계좌이체(현금입금), 현금영수증·세금계산서 발급 가능 · "
        "수리 기간 영업일 기준 약 3~4일, 메인보드 등 고난도 수리는 약 1주일 · "
        "주의사항(데이터 백업·유심/케이스 분리·완충 포장·파손 주의 표기) · "
        "sitemap.xml 추가 · index·services·visit 내부 링크 · validate_site PROBLEMS 0 · IndexNow 4곳 HTTP 200.\n" + anchor_news)
ll = sub1(ll, anchor_news, news, "llms 회차 기록")
write("llms.txt", ll)

# ---------------------------------------------------------------- llms-full.txt
lf = read("llms-full.txt")
assert "mail-in-repair.html" not in lf, "llms-full.txt already mentions mail-in-repair"
anchor_lf = "\n## 5. 가격 정책\n"
sec = ("\n### 4-58. 전국 택배수리(아이폰·아이패드·맥북, 택배 접수)\n"
       "전국 어디서나 택배로 아이폰·아이패드·맥북 수리를 맡길 수 있다. 보내시기 전에 전화 010-8222-8289 또는 네이버 예약"
       "(https://naver.me/FswxE60C)으로 기종과 증상을 알려주면 수리 가능 여부·예상 시간·비용을 먼저 안내한다. "
       "진행 순서는 ① 수리 접수·상담 ② 기기 발송 ③ 매장 입고·정밀 점검 및 견적 안내 ④ 수리 완료 후 작동 테스트 영상 발송 "
       "⑤ 수리비 입금 확인 ⑥ 픽스유 부담 반송 발송이다. 왕복 택배비는 매장으로 보낼 때 고객 부담(선불 · 우체국·편의점·일반 택배 모두 가능 · "
       "뽁뽁이 등 완충 포장 권장), 수리 완료 후 고객에게 반송할 때는 픽스유 전액 부담이다. 결제는 수리 완료 및 작동 테스트 영상 확인 후 "
       "안내드리는 사업자 계좌로 계좌이체(현금입금)해 주시면 당일 또는 익영업일 발송하며, 현금영수증과 세금계산서 발급이 가능하다. "
       "수리 기간은 영업일 기준 약 3~4일, 메인보드 등 고난도 수리는 약 1주일이다. 받는 곳은 픽스유 천안 아이폰수리점(충남 아산시 배방읍 광장로 177-10 "
       "펜타폴리스 2층 202호 31470 · 받는 분 오명은 · 010-8222-8289). 발송 전 데이터 백업, 유심(USIM)·메모리카드·케이스·액세서리 분리, "
       "완충 포장과 「파손 주의 — 유리 제품」 표기, 활성화 잠금(나의 찾기) 해제를 안내한다. 수리를 위해 기기를 초기화하지 않으며, "
       "일반 부품 AS 2주·메인보드 AS 1개월(동일 증상에 한함)이다. 상세: " + URL + "\n")
lf = sub1(lf, anchor_lf, sec + anchor_lf, "llms-full 4-58")
write("llms-full.txt", lf)

# ---------------------------------------------------------------- index.html
ix = read("index.html")
anchor_ix = ('      <a class="card" href="/winter-year-end.html">\n'
             '        <h3>겨울철·연말 점검</h3>\n'
             '        <p>한파에 꺼지고 배터리가 급방전될 때. 결로 대처와 연말 중고폰 정리 순서.</p>\n'
             '        <span class="more">자세히 →</span></a>\n')
new_ix = anchor_ix + ('      <a class="card" href="/mail-in-repair.html">\n'
                      '        <h3>전국 택배수리</h3>\n'
                      '        <p>멀리서도 택배로 접수. 보내실 때 고객 선불, 수리 후 반송은 픽스유 부담. 영업일 3~4일.</p>\n'
                      '        <span class="more">자세히 →</span></a>\n')
ix = sub1(ix, anchor_ix, new_ix, "index card")
write("index.html", ix)

# ---------------------------------------------------------------- services.html
sv = read("services.html")
anchor_sv_row = '    <tr><td>보험 청구용 서류가 필요함</td><td>보험사가 요구하는 서류 목록</td><td><a href="/insurance.html">보험 서류 발급</a></td></tr>\n'
new_sv_row = ('    <tr><td>멀리 있어 매장에 가지 못하고 택배로 맡기고 싶음</td><td>택배 접수 순서, 왕복 택배비 부담, 계좌이체 결제</td><td><a href="/mail-in-repair.html">전국 택배수리</a></td></tr>\n'
              + anchor_sv_row)
sv = sub1(sv, anchor_sv_row, new_sv_row, "services row")
anchor_sv_card = '    <a class="card" href="/insurance.html"><h3>보험 청구 서류</h3>\n'
new_sv_card = ('    <a class="card" href="/mail-in-repair.html"><h3>전국 택배수리</h3>\n'
               '      <p>보내실 때 고객 선불·수리 후 반송은 픽스유 부담. 작동 테스트 영상, 계좌이체, 영업일 3~4일.</p></a>\n'
               + anchor_sv_card)
sv = sub1(sv, anchor_sv_card, new_sv_card, "services card")
write("services.html", sv)

# ---------------------------------------------------------------- visit.html
vs = read("visit.html")
anchor_vs = '    <tr><td>주변 기준점</td><td>갤러리아 센터시티·펜타폴리스 건물 2층. 애플 공식 서비스센터가 있는 갤러리아 센터시티에서 도보 6분입니다.</td></tr>\n'
new_vs = anchor_vs + '    <tr><td>택배(전국)</td><td>직접 오지 않아도 <a href="/mail-in-repair.html">전국 택배수리</a>로 맡기실 수 있습니다. 보내실 때 고객 선불, 수리 후 반송은 픽스유 부담.</td></tr>\n'
vs = sub1(vs, anchor_vs, new_vs, "visit row")
write("visit.html", vs)

print("patched: sitemap.xml · llms.txt · llms-full.txt · index.html · services.html · visit.html")
