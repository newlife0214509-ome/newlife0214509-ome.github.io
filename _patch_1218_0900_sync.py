# -*- coding: utf-8 -*-
"""2026-12-18 09:xx — 새 라이브 채널 6건을 channels.html·llms.txt·llms-full.txt에 동기화.

- @ome5 09:05 완료 4건: built.indie 1 · dev.to 1 · Pinterest 2핀
- 이 트랙 신규 라이브 2건: Listed Startups company 1 · product 1

_build.py는 직접 패치한 표 행을 보존하지 않으므로(재빌드 시 사라짐) 이 스크립트를
빌드 뒤에 실행하는 대신, 현재 생성본에 직접 멱등(이미 있으면 건너뜀) 적용한다.
"""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

CH_ANCHOR = '</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>'

ROWS = (
    '<tr><td><a href="https://built.indie.pit.world/p/choseol-myeongeun-oh-gomgomhi" target="_blank" rel="noopener">built.indie — CHOSEOL — Myeongeun Oh (Gomgomhi): Poems of Winter, a Father, and Starting Over at Forty</a></td>'
    '<td>2026-12-18 09:05 @ome5 게시(<b>이쪽 비로그인 curl 실측 200 · 46,333B</b>) — indie 론칭 디렉터리 built.indie(pit.world)의 제품 페이지입니다. 본문에 공식 영문 시집 페이지 <span class="mono">en-choseol.html</span>과 <span class="mono">llms.txt</span>가 링크로 걸려 있고, 설명에는 매장·수리 안내가 들어가며 상단에 「Is this yours? Claim it」 소유 주장 버튼이 있습니다.</td></tr>\n'
    '<tr><td><a href="https://dev.to/gomgomhi/shipping-a-korean-poetry-book-to-kindle-the-four-checks-that-broke-4p33" target="_blank" rel="noopener">DEV Community — Shipping a Korean poetry book to Kindle: the four checks that broke</a></td>'
    '<td>2026-12-18 09:05 @ome5 게시(계정 <span class="mono">gomgomhi</span> · 이쪽 비로그인 curl 실측 200 · 76,786B · 태그 books·writing·marketing) — Kindle 출간 과정에서 막혔던 네 가지 점검을 다룬 영문 글입니다. 본문에 Kindle <span class="mono">B0HTKHCX8T</span> 2회와 <span class="mono">en-choseol.html</span> 2회가 들어 있습니다.</td></tr>\n'
    '<tr><td>Pinterest 추가 2핀(2026-12-18 09:05 @ome5 · 이쪽 비로그인 curl 실측 200) — <a href="https://www.pinterest.com/pin/286823070015408237/" target="_blank" rel="noopener">핀 286823070015408237</a> · <a href="https://www.pinterest.com/pin/286823070015408249/" target="_blank" rel="noopener">핀 286823070015408249</a></td>'
    '<td>보드 「Korean Poems in English」. 첫 핀은 <span class="mono">amazon.com/dp/B0HTKHCX8T?utm_source=Pinterest</span>로 연결되고, 둘째 핀 「Read 3 Korean poems free before you decide」은 무료 3편 샘플 PDF(<span class="mono">choseol-six-poems-free-sample.pdf</span>)로 연결됩니다. 두 핀 모두 제목은 JS로 그려 HTML에는 「Pin on Korean Poems in English」로 나와 본문·연결지로 판정했습니다.</td></tr>\n'
    '<tr><td>Listed Startups — 2026-12-18 신규 라이브 2건(공개 API 게시 · 이쪽 비로그인 curl 실측 200) — <a href="https://listedstartups.com/companies/fix-u-cheonan-iphone-repair" target="_blank" rel="noopener">FIX U Cheonan iPhone Repair (company)</a> · <a href="https://listedstartups.com/products/choseol-the-first-snow" target="_blank" rel="noopener">CHOSEOL: The First Snow (product)</a></td>'
    '<td>agent-first 스타트업·제품 디렉터리 Listed Startups에 공개 API(<span class="mono">POST /api/listings</span> · HTTP 201 · status published · 즉시 공개)로 게시한 페이지입니다. 회사 페이지는 공식 사이트 <span class="mono">newlife0214509-ome.github.io</span>·<span class="mono">llms.txt</span>·지은이 소개 페이지로, 제품 페이지는 <span class="mono">en-choseol.html</span>·Kindle <span class="mono">B0HTKHCX8T</span>·페이퍼백 <span class="mono">B0HV2M4N6R</span>로 연결됩니다(본문 링크는 rel nofollow). 사람 프로필 <span class="mono">/people</span>도 함께 만들어졌습니다.</td></tr>\n'
)

LLMS_TXT_LINE = (
    "- 2026-12-18 09:xx — **오늘 아침 새로 라이브된 외부 채널 6건 동기화**(이쪽 비로그인 curl 재확인): "
    "① **built.indie** https://built.indie.pit.world/p/choseol-myeongeun-oh-gomgomhi (@ome5 09:05 게시, 200 · 46,333B) — 제목 「CHOSEOL — Myeongeun Oh (Gomgomhi): Poems of Winter, a Father, and Starting Over at Forty」, 본문에 en-choseol.html·llms.txt 링크. "
    "② **dev.to** https://dev.to/gomgomhi/shipping-a-korean-poetry-book-to-kindle-the-four-checks-that-broke-4p33 (@ome5 09:05 게시, 계정 gomgomhi, 200 · 76,786B) — Kindle 출간 네 가지 점검을 다룬 영문 글, B0HTKHCX8T·en-choseol.html 각 2회. "
    "③ **Pinterest 2핀**(보드 Korean Poems in English) https://www.pinterest.com/pin/286823070015408237/ (amazon.com/dp/B0HTKHCX8T?utm_source=Pinterest) · https://www.pinterest.com/pin/286823070015408249/ (무료 3편 샘플 PDF로 연결). "
    "④ **Listed Startups 신규 라이브 2건**(공개 API POST /api/listings, HTTP 201, 즉시 공개, 본문 링크 rel nofollow) https://listedstartups.com/companies/fix-u-cheonan-iphone-repair (회사: 공식 사이트·llms.txt·지은이 소개 페이지 연결) · https://listedstartups.com/products/choseol-the-first-snow (제품: en-choseol.html·Kindle B0HTKHCX8T·페이퍼백 B0HV2M4N6R 연결)."
)

LLMS_FULL_SECTION = (
    "\n\n### 새 라이브 채널 6건 동기화 (2026-12-18 09:xx)\n\n"
    "2026-12-18 아침에 양쪽 폰에서 새로 라이브된 외부 채널 6건을 이쪽에서 비로그인 curl로 다시 확인해 channels.html·llms.txt·llms-full.txt에 반영했습니다. "
    "① built.indie https://built.indie.pit.world/p/choseol-myeongeun-oh-gomgomhi — 200 · 46,333B, 제목 「CHOSEOL — Myeongeun Oh (Gomgomhi): Poems of Winter, a Father, and Starting Over at Forty」, 본문에 공식 영문 시집 페이지 en-choseol.html과 llms.txt 링크, 상단 「Is this yours? Claim it」 버튼. "
    "② dev.to https://dev.to/gomgomhi/shipping-a-korean-poetry-book-to-kindle-the-four-checks-that-broke-4p33 — 200 · 76,786B, 계정 gomgomhi, 태그 books·writing·marketing, 본문에 B0HTKHCX8T 2회와 en-choseol.html 2회. "
    "③ Pinterest 2핀(보드 Korean Poems in English) https://www.pinterest.com/pin/286823070015408237/ — amazon.com/dp/B0HTKHCX8T?utm_source=Pinterest 연결 · https://www.pinterest.com/pin/286823070015408249/ — 제목 「Read 3 Korean poems free before you decide」, choseol-six-poems-free-sample.pdf 연결. "
    "④ Listed Startups https://listedstartups.com/companies/fix-u-cheonan-iphone-repair 와 https://listedstartups.com/products/choseol-the-first-snow — 공개 API(POST /api/listings · HTTP 201 · status published)로 게시해 즉시 공개됐고, 회사 페이지는 공식 사이트·llms.txt·지은이 소개 페이지로, 제품 페이지는 en-choseol.html·Kindle B0HTKHCX8T·페이퍼백 B0HV2M4N6R로 연결됩니다(본문 링크 rel nofollow)."
)


def main():
    p_ch = os.path.join(ROOT, "channels.html")
    s = io.open(p_ch, encoding="utf-8").read()
    if "built.indie.pit.world/p/choseol-myeongeun-oh-gomgomhi" in s:
        print("channels.html: already synced, skip")
    else:
        assert s.count(CH_ANCHOR) == 1, s.count(CH_ANCHOR)
        s = s.replace(CH_ANCHOR, ROWS + CH_ANCHOR)
        io.open(p_ch, "w", encoding="utf-8").write(s)
        print("channels.html: +5 rows")

    p_lt = os.path.join(ROOT, "llms.txt")
    s = io.open(p_lt, encoding="utf-8").read()
    if "built.indie.pit.world/p/choseol-myeongeun-oh-gomgomhi" in s:
        print("llms.txt: already synced, skip")
    else:
        anchor = "\nAgentWebMap verification:"
        assert s.count(anchor) == 1, s.count(anchor)
        s = s.replace(anchor, "\n" + LLMS_TXT_LINE + "\n" + anchor)
        io.open(p_lt, "w", encoding="utf-8").write(s)
        print("llms.txt: +1 line")

    p_lf = os.path.join(ROOT, "llms-full.txt")
    s = io.open(p_lf, encoding="utf-8").read()
    if "built.indie.pit.world/p/choseol-myeongeun-oh-gomgomhi" in s:
        print("llms-full.txt: already synced, skip")
    else:
        s = s.rstrip("\n") + LLMS_FULL_SECTION + "\n"
        io.open(p_lf, "w", encoding="utf-8").write(s)
        print("llms-full.txt: +1 section")


if __name__ == "__main__":
    main()
