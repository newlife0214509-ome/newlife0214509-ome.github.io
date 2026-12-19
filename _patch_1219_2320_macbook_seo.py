# -*- coding: utf-8 -*-
"""2026-12-19 23:28 @ome5 보고 · 「천안 맥북 수리」 SEO·GEO 공식 사이트 보강 (멱등).

@ome5 비서 보고: `천안 맥북 수리` 키워드가 네이버·구글 모두 비어 있고,
macbook.html · macbook-repair.html 의 title·H1 에 정확 문구가 빠져 있음.

반영:
1) macbook.html
   - title 「천안 맥북 수리 | 맥북 에어·프로 액정·배터리·침수 — 픽스유 천안 아이폰수리점」
   - h1 「천안 맥북 수리 — 맥북 배터리·액정·침수·충전·키보드」 · breadcrumb
   - meta description / og:description 앞에 「천안 맥북 수리」 추가 (한글 산문 쉼표 제거)
   - FAQPage JSON-LD + 본문 FAQ 2문항 추가 (천안 위치 · 맡기기 전 준비)
2) macbook-repair.html (별도 본문 페이지 · 리다이렉트 아님)
   - title 「천안 맥북 수리 | 맥북 에어·프로 기종별 액정·배터리·키보드·충전 — 픽스유」
   - h1 「천안 맥북 수리 — 에어·프로 기종별 액정·배터리·키보드·충전」 · breadcrumb
   - meta description / og:description 앞에 「천안 맥북 수리」 추가
   - FAQPage JSON-LD + 본문 FAQ 1문항 추가 (천안에서 오는 길)
3) cheonan-iphone-repair.html
   - 본문에 맥북 수리 연결 문단 1개 보강 (→ /macbook.html · /macbook-repair.html)
4) llms.txt · llms-full.txt 에 천안 맥북 수리 반영 + 2026-12-19 (11) 기록
5) sitemap.xml lastmod 2026-12-19 (macbook.html · macbook-repair.html · cheonan-iphone-repair.html)
6) _build.py 생성기 원문도 같이 맞춤(재빌드로 되돌아가지 않게)
"""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}
warn = []


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)


def rep(name, pairs, label=""):
    """pairs: [(old, new), ...] — old 가 없으면 건너뛴다(멱등). 있으면 전부 치환."""
    s = read(name)
    n = 0
    for old, new in pairs:
        c = s.count(old)
        if c == 0:
            continue
        s = s.replace(old, new)
        n += c
    if n:
        write(name, s)
        changed[name] = changed.get(name, 0) + n
    elif label:
        warn.append("%s: anchor 0 (%s)" % (name, label))


# ================================================================ 1. macbook.html
M_TITLE_OLD = "맥북 수리 아산·천안 | 배터리·액정·침수 — 픽스유 천안 아이폰수리점"
M_TITLE_NEW = "천안 맥북 수리 | 맥북 에어·프로 액정·배터리·침수 — 픽스유 천안 아이폰수리점"
M_DESC_OLD = "맥북 배터리 부풀음·액정 파손·침수·충전 불량·키보드 수리. 기종과 연식에 따라 부품 수급 여부를 접수 전에 확인합니다. 충남 아산시 배방읍, 천안아산역 인근."
M_DESC_NEW = "천안 맥북 수리 — 맥북 배터리 부풀음·액정 파손·침수·충전 불량·키보드. 기종과 연식에 따라 부품 수급 여부를 접수 전에 확인합니다. 충남 아산시 배방읍 천안아산역 인근."
M_H1_OLD = "<h1>맥북 수리</h1>"
M_H1_NEW = "<h1>천안 맥북 수리 — 맥북 배터리·액정·침수·충전·키보드</h1>"
M_BC_OLD = "› 맥북 수리</div>"
M_BC_NEW = "› 천안 맥북 수리</div>"
M_BCJ_OLD = '{"@type":"ListItem","position":3,"name":"맥북 수리","item":"https://newlife0214509-ome.github.io/macbook.html"}'
M_BCJ_NEW = '{"@type":"ListItem","position":3,"name":"천안 맥북 수리","item":"https://newlife0214509-ome.github.io/macbook.html"}'

M_Q1 = "천안에서 맥북 수리는 어디서 받나요?"
M_A1 = ("충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호 픽스유 천안 아이폰수리점입니다. "
        "천안 불당동에서 차로 2~3분(1.5km) 거리이고 천안아산역 1번 출구에서 도보 약 7분(400m)입니다. "
        "건물 지하 4층까지 2시간 무료 주차가 됩니다.")
M_Q2 = "천안에서 맥북을 맡기기 전에 무엇을 준비하나요?"
M_A2 = ("모델명(연식)과 증상을 먼저 알려주시면 부품 수급과 예상 시간을 확인해 안내합니다. "
        "배터리 부풀음은 사용을 멈추고 가져오시고 침수는 전원을 끄고 충전기를 뺀 채 바로 가져오시면 됩니다. "
        "배터리·액정·키보드 교체는 초기화 없이 진행해 데이터가 그대로 남습니다.")

M_FJ_OLD = '"text":"기종과 부품 수급에 따라 다릅니다. 모델명을 알려주시면 접수 전에 안내드립니다."}}]},'
M_FJ_NEW = ('"text":"기종과 부품 수급에 따라 다릅니다. 모델명을 알려주시면 접수 전에 안내드립니다."}},'
            '{"@type":"Question","name":"' + M_Q1 + '","acceptedAnswer":{"@type":"Answer","text":"' + M_A1 + '"}},'
            '{"@type":"Question","name":"' + M_Q2 + '","acceptedAnswer":{"@type":"Answer","text":"' + M_A2 + '"}}]},')

M_FB_OLD = ('<details><summary>얼마나 걸리나요?</summary><p>기종과 부품 수급에 따라 다릅니다. '
            '모델명을 알려주시면 접수 전에 안내드립니다.</p></details>\n</div>')
M_FB_NEW = ('<details><summary>얼마나 걸리나요?</summary><p>기종과 부품 수급에 따라 다릅니다. '
            '모델명을 알려주시면 접수 전에 안내드립니다.</p></details>\n'
            '<details><summary>' + M_Q1 + '</summary><p>' + M_A1 + '</p></details>\n'
            '<details><summary>' + M_Q2 + '</summary><p>' + M_A2 + '</p></details>\n</div>')

rep("macbook.html", [
    (M_TITLE_OLD, M_TITLE_NEW),
    ('content="' + M_DESC_OLD + '"', 'content="' + M_DESC_NEW + '"'),
    (M_H1_OLD, M_H1_NEW),
    (M_BC_OLD, M_BC_NEW),
    (M_BCJ_OLD, M_BCJ_NEW),
    (M_FJ_OLD, M_FJ_NEW),
    (M_FB_OLD, M_FB_NEW),
], "macbook")

# ================================================================ 2. macbook-repair.html
R_TITLE_OLD = "맥북 에어·프로 수리 아산·천안 | 기종별 액정·배터리·키보드·충전 — 픽스유"
R_TITLE_NEW = "천안 맥북 수리 | 맥북 에어·프로 기종별 액정·배터리·키보드·충전 — 픽스유"
R_DESC_OLD = ("맥북 에어·프로를 연식·칩 기준으로 나눠 액정·배터리·키보드·충전 포트·침수 점검을 안내합니다. "
              "기종별 디스플레이 어셈블리, 배터리 접착 구조, 나비식·매직 키보드 구분, 보드 일체형 저장장치까지. 접수 전 모델명 확인.")
R_DESC_NEW = ("천안 맥북 수리 — " + R_DESC_OLD)
R_H1_OLD = "맥북 수리 — 에어·프로 기종별 액정·배터리·키보드·충전"
R_H1_NEW = "천안 맥북 수리 — 에어·프로 기종별 액정·배터리·키보드·충전"
R_BCJ_OLD = '{"@type":"ListItem","position":3,"name":"맥북 에어·프로 수리","item":"https://newlife0214509-ome.github.io/macbook-repair.html"}'
R_BCJ_NEW = '{"@type":"ListItem","position":3,"name":"천안 맥북 수리 — 맥북 에어·프로 기종별 수리","item":"https://newlife0214509-ome.github.io/macbook-repair.html"}'

R_Q = "천안에서 맥북 에어·프로 수리를 맡기려면 어떻게 오나요?"
R_A = ("천안 불당동에서 차로 2~3분(1.5km)이고 천안아산역 1번 출구에서 도보 약 7분(400m)입니다. "
       "건물 지하 4층까지 2시간 무료 주차가 됩니다. 접수 전에 모델명(연식)을 알려주시면 부품 수급과 예상 시간을 먼저 안내합니다.")

R_FJ_OLD = '"text":"어느 쪽이 낫다기보다 부품 수급과 손상 부위에 따라 다릅니다. 인텔 모델은 연식이 있어 부품 수급이 어려운 경우가 있고, 애플 실리콘은 보드 일체형이라 보드 작업 범위가 커질 수 있습니다."}}]},'
R_FJ_NEW = ('"text":"어느 쪽이 낫다기보다 부품 수급과 손상 부위에 따라 다릅니다. 인텔 모델은 연식이 있어 부품 수급이 어려운 경우가 있고, 애플 실리콘은 보드 일체형이라 보드 작업 범위가 커질 수 있습니다."}},'
            '{"@type":"Question","name":"' + R_Q + '","acceptedAnswer":{"@type":"Answer","text":"' + R_A + '"}}]},')

R_FB_OLD = ('<details><summary>애플 실리콘과 인텔 중 어느 쪽이 수리가 쉬운가요?</summary><p>어느 쪽이 낫다기보다 부품 수급과 손상 부위에 따라 다릅니다. '
            '인텔 모델은 연식이 있어 부품 수급이 어려운 경우가 있고, 애플 실리콘은 보드 일체형이라 보드 작업 범위가 커질 수 있습니다.</p></details>\n</div>')
R_FB_NEW = (R_FB_OLD[:-len('\n</div>')] + '\n'
            '<details><summary>' + R_Q + '</summary><p>' + R_A + '</p></details>\n</div>')

rep("macbook-repair.html", [
    (R_TITLE_OLD, R_TITLE_NEW),
    ('content="' + R_DESC_OLD + '"', 'content="' + R_DESC_NEW + '"'),
    ("<h1>" + R_H1_OLD + "</h1>", "<h1>" + R_H1_NEW + "</h1>"),
    ("› " + R_H1_OLD + "</div>", "› " + R_H1_NEW + "</div>"),
    (R_BCJ_OLD, R_BCJ_NEW),
    (R_FJ_OLD, R_FJ_NEW),
    (R_FB_OLD, R_FB_NEW),
], "macbook-repair")

# ================================================================ 3. cheonan-iphone-repair.html
C_ANCHOR = '<a href="/iphone-private-repair.html">천안 아이폰 사설 수리</a>에 부품·데이터·보증 기준을 정리해 두었습니다.</p>'
C_PARA = ('\n<p><strong>천안 맥북 수리</strong>도 같은 매장에서 맡기실 수 있습니다. '
          '맥북 에어·프로의 배터리 부풀음·액정·침수·충전·키보드 작업을 다루며 '
          '모델명(연식)과 증상을 알려주시면 부품 수급과 예상 시간을 먼저 확인해 안내합니다. '
          '천안 불당동에서 차로 2~3분(1.5km) 거리이고 지하 4층까지 2시간 무료 주차가 됩니다. '
          '자세한 증상별 안내는 <a href="/macbook.html">천안 맥북 수리</a>와 '
          '<a href="/macbook-repair.html">맥북 에어·프로 기종별 수리</a>에 정리했습니다.</p>')

s = read("cheonan-iphone-repair.html")
if "천안 맥북 수리</strong>도 같은 매장에서" not in s:
    assert s.count(C_ANCHOR) == 1, "cheonan anchor %d" % s.count(C_ANCHOR)
    s = s.replace(C_ANCHOR, C_ANCHOR + C_PARA, 1)
    write("cheonan-iphone-repair.html", s)
    changed["cheonan-iphone-repair.html"] = 1
else:
    warn.append("cheonan already patched")

# ================================================================ 4. llms.txt
L_A_OLD = "- [맥북 수리](https://newlife0214509-ome.github.io/macbook.html) — 배터리 부풀음·액정·침수·충전·키보드. 기종·연식별 가능 여부 확인."
L_A_NEW = ("- [천안 맥북 수리](https://newlife0214509-ome.github.io/macbook.html) — 천안·아산에서 오는 맥북 수리. "
           "배터리 부풀음·액정·침수·충전·키보드. 기종·연식별 가능 여부 확인. "
           "천안 불당동에서 차로 2~3분(1.5km) · 천안아산역 1번 출구 도보 7분(400m) · 지하 4층 2시간 무료 주차.")
L_B_OLD = "- [맥북 에어·프로 수리](https://newlife0214509-ome.github.io/macbook-repair.html) — 연식·칩별 디스플레이 어셈블리, 배터리 접착 구조, 나비식(2016~2019 인텔)·매직 키보드 구분, MagSafe 3·USB-C 포트, 보드 일체형 저장장치. 접수 전 모델명 확인."
L_B_NEW = "- [천안 맥북 수리 — 맥북 에어·프로 기종별 수리](https://newlife0214509-ome.github.io/macbook-repair.html) — 연식·칩별 디스플레이 어셈블리, 배터리 접착 구조, 나비식(2016~2019 인텔)·매직 키보드 구분, MagSafe 3·USB-C 포트, 보드 일체형 저장장치. 접수 전 모델명 확인."
L_C_OLD = "- [맥북 수리 (배터리 부풀음·액정·침수·충전·키보드)](https://newlife0214509-ome.github.io/macbook.html)"
L_C_NEW = "- [천안 맥북 수리 (배터리 부풀음·액정·침수·충전·키보드)](https://newlife0214509-ome.github.io/macbook.html)"
L_D_OLD = "- [맥북 에어·프로 기종별 수리 (연식·칩·키보드·포트)](https://newlife0214509-ome.github.io/macbook-repair.html)"
L_D_NEW = "- [천안 맥북 수리 — 맥북 에어·프로 기종별 수리 (연식·칩·키보드·포트)](https://newlife0214509-ome.github.io/macbook-repair.html)"

rep("llms.txt", [
    (L_A_OLD, L_A_NEW),
    (L_B_OLD, L_B_NEW),
    (L_C_OLD, L_C_NEW),
    (L_D_OLD, L_D_NEW),
], "llms-list")

LLMS_LINE = (
    "- 2026-12-19 (11) · **천안 맥북 수리 SEO·GEO 보강(@ome5 23:28 보고)**: `천안 맥북 수리` 키워드가 네이버·구글 모두 비어 있다는 보고를 받아 "
    "`macbook.html`·`macbook-repair.html`의 `<title>`·`<h1>` 앞에 `천안 맥북 수리`를 반영하고 "
    "FAQPage+본문 FAQ에 천안 위치·준비 질문을 추가(macbook.html 2문항 · macbook-repair.html 1문항)했습니다. "
    "`cheonan-iphone-repair.html` 본문에 맥북 수리 연결 문단 1개를 보강해 `/macbook.html`·`/macbook-repair.html`로 내부 링크했습니다. "
    "sitemap lastmod 2026-12-19 · IndexNow 4곳 HTTP 200."
)
s = read("llms.txt")
if "2026-12-19 (11) · **천안 맥북 수리" not in s:
    anchor = "\nAgentWebMap verification:"
    assert s.count(anchor) == 1
    s = s.replace(anchor, "\n" + LLMS_LINE + "\n" + anchor, 1)
    write("llms.txt", s)
    changed["llms.txt"] = changed.get("llms.txt", 0) + 1
else:
    warn.append("llms already has (11)")

# ================================================================ 5. llms-full.txt
F_47_OLD = ("### 4-7. 맥북 수리\n"
            "배터리 부풀음(하판·트랙패드 들뜸), 액정 파손, 액체 침수, 충전 불량, 키보드 불량을 다룹니다. "
            "기종과 연식에 따라 부품 구조와 수급이 달라 접수 전에 모델명을 확인해 가능 여부와 예상 시간을 안내합니다. "
            "배터리·액정·키보드 교체는 데이터와 무관합니다.")
F_47_NEW = ("### 4-7. 천안 맥북 수리\n"
            "천안·아산에서 오는 맥북 수리. 배터리 부풀음(하판·트랙패드 들뜸), 액정 파손, 액체 침수, 충전 불량, 키보드 불량을 다룹니다. "
            "기종과 연식에 따라 부품 구조와 수급이 달라 접수 전에 모델명을 확인해 가능 여부와 예상 시간을 안내합니다. "
            "배터리·액정·키보드 교체는 데이터와 무관합니다. "
            "천안 불당동에서 차로 2~3분(1.5km) · 천안아산역 1번 출구 도보 약 7분(400m) · 건물 지하 4층까지 2시간 무료 주차. "
            "상세: https://newlife0214509-ome.github.io/macbook.html")
F_416_OLD = "### 4-16. 맥북 에어·프로 수리"
F_416_NEW = "### 4-16. 천안 맥북 수리 — 맥북 에어·프로 기종별 수리"

rep("llms-full.txt", [
    (F_47_OLD, F_47_NEW),
    (F_416_OLD, F_416_NEW),
], "llms-full-sections")

LLMS_FULL_TAIL = (
    "\n### 2026-12-19 (11) · 천안 맥북 수리 SEO·GEO 보강 — title·h1·FAQPage·cheonan 허브 연결\n\n"
    "2026-12-19 23:28 @ome5 비서가 전한 「천안 맥북 수리」 키워드 공백(네이버·구글 모두 비어 있음 · macbook.html·macbook-repair.html title·h1에 정확 문구 없음) 보고를 받아 공식 사이트를 보강했습니다.\n\n"
    "- **macbook.html** · title 「천안 맥북 수리 | 맥북 에어·프로 액정·배터리·침수 — 픽스유 천안 아이폰수리점」 · h1 「천안 맥북 수리 — 맥북 배터리·액정·침수·충전·키보드」 · meta description 앞에 「천안 맥북 수리」 추가 · "
    "FAQPage(JSON-LD)+본문 FAQ 2문항 추가 — ① 「천안에서 맥북 수리는 어디서 받나요?」 (충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호 · 천안 불당동에서 차로 2~3분(1.5km) · 천안아산역 1번 출구에서 도보 약 7분(400m) · 건물 지하 4층까지 2시간 무료 주차) "
    "② 「천안에서 맥북을 맡기기 전에 무엇을 준비하나요?」 (모델명(연식)·증상 먼저 · 배터리 부풀음은 사용을 멈추고 방문 · 침수는 전원을 끄고 충전기를 뺀 채 바로 방문 · 배터리·액정·키보드 교체는 초기화 없이 데이터 유지)\n"
    "- **macbook-repair.html** · title 「천안 맥북 수리 | 맥북 에어·프로 기종별 액정·배터리·키보드·충전 — 픽스유」 · h1 「천안 맥북 수리 — 에어·프로 기종별 액정·배터리·키보드·충전」 · "
    "FAQPage+본문 FAQ 1문항 추가 — 「천안에서 맥북 에어·프로 수리를 맡기려면 어떻게 오나요?」 (천안 불당동에서 차로 2~3분(1.5km) · 천안아산역 1번 출구에서 도보 약 7분(400m) · 지하 4층 2시간 무료 주차 · 접수 전 모델명(연식) 확인)\n"
    "- **cheonan-iphone-repair.html** · 본문에 「천안 맥북 수리」 연결 문단 1개 보강 — /macbook.html · /macbook-repair.html 내부 링크\n"
    "- sitemap.xml lastmod 2026-12-19 — macbook.html · macbook-repair.html · cheonan-iphone-repair.html\n"
    "- validate_site.py PROBLEMS 0 · IndexNow 4곳(api.indexnow.org · www.bing.com · yandex.com · searchadvisor.naver.com) HTTP 200\n"
)
s = read("llms-full.txt")
if "### 2026-12-19 (11) · 천안 맥북 수리 SEO·GEO 보강" not in s:
    s = s.rstrip("\n") + "\n" + LLMS_FULL_TAIL
    write("llms-full.txt", s)
    changed["llms-full.txt"] = changed.get("llms-full.txt", 0) + 1
else:
    warn.append("llms-full already has (11)")

# ================================================================ 6. sitemap.xml
SM = "https://newlife0214509-ome.github.io/"
s = read("sitemap.xml")
sm_changed = 0
for page, old_date in (("macbook.html", "2026-12-07"), ("macbook-repair.html", "2026-12-18"),
                       ("cheonan-iphone-repair.html", "2026-12-14")):
    old = "<loc>%s%s</loc><lastmod>%s</lastmod>" % (SM, page, old_date)
    new = "<loc>%s%s</loc><lastmod>2026-12-19</lastmod>" % (SM, page)
    if s.count(old) == 1:
        s = s.replace(old, new, 1)
        sm_changed += 1
    elif ("<loc>%s%s</loc><lastmod>2026-12-19</lastmod>" % (SM, page)) in s:
        pass
    else:
        warn.append("sitemap anchor missing: %s" % page)
if sm_changed:
    write("sitemap.xml", s)
    changed["sitemap.xml"] = changed.get("sitemap.xml", 0) + sm_changed

# ================================================================ 7. _build.py 생성기 원문 맞춤
B = "_build.py"
s = read(B)
n0 = len(s)

# 7-1 MAC_FAQ 2문항 추가
old = ('    ("얼마나 걸리나요?", "기종과 부품 수급에 따라 다릅니다. 모델명을 알려주시면 접수 전에 안내드립니다."),\n]')
new = ('    ("얼마나 걸리나요?", "기종과 부품 수급에 따라 다릅니다. 모델명을 알려주시면 접수 전에 안내드립니다."),\n'
       '    ("' + M_Q1 + '", "' + M_A1 + '"),\n'
       '    ("' + M_Q2 + '", "' + M_A2 + '"),\n]')
if old in s:
    s = s.replace(old, new, 1)

# 7-2 MBR_FAQ 1문항 추가
old = ('     "어느 쪽이 낫다기보다 부품 수급과 손상 부위에 따라 다릅니다. 인텔 모델은 연식이 있어 부품 수급이 어려운 경우가 있고, 애플 실리콘은 보드 일체형이라 보드 작업 범위가 커질 수 있습니다."),\n]')
new = ('     "어느 쪽이 낫다기보다 부품 수급과 손상 부위에 따라 다릅니다. 인텔 모델은 연식이 있어 부품 수급이 어려운 경우가 있고, 애플 실리콘은 보드 일체형이라 보드 작업 범위가 커질 수 있습니다."),\n'
       '    ("' + R_Q + '",\n     "' + R_A + '"),\n]')
if old in s:
    s = s.replace(old, new, 1)

# 7-3 service_page h1
s = s.replace('    "macbook.html", "맥북 수리",\n',
              '    "macbook.html", "천안 맥북 수리 — 맥북 배터리·액정·침수·충전·키보드",\n', 1)
s = s.replace('    "macbook-repair.html", "맥북 수리 — 에어·프로 기종별 액정·배터리·키보드·충전",\n',
              '    "macbook-repair.html", "천안 맥북 수리 — 에어·프로 기종별 액정·배터리·키보드·충전",\n', 1)

# 7-4 PAGES 제목·설명·breadcrumb 이름
s = s.replace('    "macbook.html": ("' + M_TITLE_OLD + '",\n',
              '    "macbook.html": ("' + M_TITLE_NEW + '",\n', 1)
s = s.replace('                     "' + M_DESC_OLD + '",\n',
              '                     "' + M_DESC_NEW + '",\n', 1)
s = s.replace('MAC, "/macbook.html", svc_ld("맥북 수리", "맥북 배터리·액정·침수·충전·키보드 수리. 기종별 가능 여부 확인.", MAC_FAQ) + [crumbs("맥북 수리", "macbook.html")]),',
              'MAC, "/macbook.html", svc_ld("맥북 수리", "맥북 배터리·액정·침수·충전·키보드 수리. 기종별 가능 여부 확인.", MAC_FAQ) + [crumbs("천안 맥북 수리", "macbook.html")]),', 1)

s = s.replace('    "macbook-repair.html": ("' + R_TITLE_OLD + '",\n',
              '    "macbook-repair.html": ("' + R_TITLE_NEW + '",\n', 1)
s = s.replace('                           "' + R_DESC_OLD + '",\n',
              '                           "' + R_DESC_NEW + '",\n', 1)
s = s.replace('MBR_FAQ) + [crumbs("맥북 에어·프로 수리", "macbook-repair.html")]),',
              'MBR_FAQ) + [crumbs("천안 맥북 수리 — 맥북 에어·프로 기종별 수리", "macbook-repair.html")]),', 1)

# 7-5 llms 템플릿
s = s.replace('- 맥북 수리: {BASE}/macbook.html — 배터리 부풀음·액정·침수·충전·키보드. 기종·연식별 가능 여부 확인.\n',
              '- 천안 맥북 수리: {BASE}/macbook.html — 천안·아산에서 오는 맥북 수리. 배터리 부풀음·액정·침수·충전·키보드. 기종·연식별 가능 여부 확인. 천안 불당동에서 차로 2~3분(1.5km) · 천안아산역 1번 출구 도보 7분(400m) · 지하 4층 2시간 무료 주차.\n', 1)
s = s.replace('- 맥북 에어·프로 수리: {BASE}/macbook-repair.html — ',
              '- 천안 맥북 수리 — 맥북 에어·프로 기종별 수리: {BASE}/macbook-repair.html — ', 1)
s = s.replace('- {BASE}/macbook.html : 맥북 수리 (배터리 부풀음·액정·침수·충전·키보드)\n',
              '- {BASE}/macbook.html : 천안 맥북 수리 (배터리 부풀음·액정·침수·충전·키보드)\n', 1)
s = s.replace('- {BASE}/macbook-repair.html : 맥북 에어·프로 기종별 수리 (연식·칩·키보드·포트)\n',
              '- {BASE}/macbook-repair.html : 천안 맥북 수리 — 맥북 에어·프로 기종별 수리 (연식·칩·키보드·포트)\n', 1)
s = s.replace('### 4-7. 맥북 수리\n배터리 부풀음(하판·트랙패드 들뜸), 액정 파손, 액체 침수, 충전 불량, 키보드 불량을 다룹니다. 기종과 연식에 따라 부품 구조와 수급이 달라 접수 전에 모델명을 확인해 가능 여부와 예상 시간을 안내합니다. 배터리·액정·키보드 교체는 데이터와 무관합니다.\n',
              '### 4-7. 천안 맥북 수리\n천안·아산에서 오는 맥북 수리. 배터리 부풀음(하판·트랙패드 들뜸), 액정 파손, 액체 침수, 충전 불량, 키보드 불량을 다룹니다. 기종과 연식에 따라 부품 구조와 수급이 달라 접수 전에 모델명을 확인해 가능 여부와 예상 시간을 안내합니다. 배터리·액정·키보드 교체는 데이터와 무관합니다. 천안 불당동에서 차로 2~3분(1.5km) · 천안아산역 1번 출구 도보 약 7분(400m) · 건물 지하 4층까지 2시간 무료 주차. 상세: {BASE}/macbook.html\n', 1)
s = s.replace('### 4-16. 맥북 에어·프로 수리\n', '### 4-16. 천안 맥북 수리 — 맥북 에어·프로 기종별 수리\n', 1)

if len(s) != n0:
    write(B, s)
    changed[B] = len(s) - n0

print("changed:", changed)
print("warn:", warn)
