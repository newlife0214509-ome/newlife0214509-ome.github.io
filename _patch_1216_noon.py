# -*- coding: utf-8 -*-
"""2026-12-16 11:00 무료 SEO·GEO 채널 발굴 — Internet Archive 등재 + 발굴 결과 기록."""
import io, sys

def patch(path, edits):
    s = io.open(path, encoding="utf-8").read()
    for old, new, label in edits:
        n = s.count(old)
        if n != 1:
            print("!! ANCHOR %s in %s: %d hits" % (label, path, n)); sys.exit(1)
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("ok", path, len(edits))

# ---------------- channels.html ----------------
IA_ROW = (
'<tr><td><a href="https://archive.org/details/used-iphone-10-point-check-fixu-cheonan" target="_blank" rel="noopener">Internet Archive — 중고 아이폰 10항목 체크시트(영문 PDF, CC BY 4.0)</a></td>'
'<td>2026-12-16 11:05 업로드 · 실측 200(metadata API로 제목·태그·라이선스 확인) — 3쪽 A4 「Used iPhone 10-Point Scam Check」 무료 점검표(71KB). 지은이 Myeongeun Oh (FIX U iPhone Repair, Cheonan &amp; Asan), 태그 iPhone repair·used iPhone·buying guide·checklist·Korea·Cheonan·Asan·iPhone 수리·중고폰, 라이선스 <b>CC BY 4.0</b>, 컬렉션 opensource(공개). 설명문에 매장 표준 표기(177-10 Gwangjang-ro 펜타폴리스 2F #202 · +82 10-8222-8289 · 평일 10:30–20:00 / 주말·공휴일 13:00–18:00 · 천안아산역 1번 출구 도보 7분)와 무료 1장(9eXv8)·62쪽 키트 US$13 → 코드 <b>FIRST99</b> US$0.99·FR/ES/PT 4쪽 무료 샘플과 100쪽 US$3.99(WINTER30 $2.79)·『초설』 Kindle 무료(12/18 16:59 KST)로 가는 링크를 함께 적었습니다</td></tr>\n'
)
LOG_ROW = (
'<tr><td>2026-12-16 무료 채널 발굴 — 접수 1곳 · 규정·계정 사정으로 불가 4곳(사실 기록)</td>'
'<td><b>접수 완료</b> — Book Angel(bookangel.co.uk, 영국·무료/99p 전용·계정 없는 무료 폼): ASIN <span class="mono">B0HTKHCX8T</span>·시작 2026/12/17·기간 2일·Free Book Offer·Fiction › Poetry로 제출, 제출 화면에서 &ldquo;Thank you, your book has been successfully submitted … available on the site in 15 minutes&rdquo;와 입력값 재확인(사이트 게시 여부는 11:30 시점 미노출 — 다음 회차 확인). '
'<b>불가</b> — Book Cave(mybookcave.com): 제출 화면이 <b>&ldquo;promotion must start no earlier than 18 Dec 2026(최소 3일 전)&rdquo;</b>이라 안내해, 12/17 태평양시간에 끝나는 이번 무료 창에는 노출이 불가능합니다. Write.as: 게시 버튼이 <b>&ldquo;Blocked Post&rdquo;</b>(과도한 백링크·검색엔진 전용 콘텐츠)로 막혔고 재시도 금지 안내가 있어 중단했습니다. Hashnode: 계정 <b>@fixucheonan이 &ldquo;Account suspended&rdquo;</b> 상태이고 기존 https://fixu-repair.hashnode.dev/ 는 <b>404(Publiation not found)</b> — 2026-12-16 오전에 발행한 글도 비노출입니다. Medium: 저장된 로그인이 없고 기존 @sudombly.com 계정의 로그인 수단을 확인하지 못해 보류. '
'llms.txt 디렉터리는 LLMS Central·LLMSTXTs 모두 &ldquo;이미 등록된 도메인&rdquo;으로 확인되어 신규 등재 없음(중복 방지).</td></tr>\n'
)

patch("channels.html", [
    ('<tr><td><a href="https://zenodo.org/records/24746174" target="_blank" rel="noopener">Zenodo 공개 리포트(DOI)</a></td><td>수리 접수 판단 기준·권역별 접근성 자료, DOI 10.5281/zenodo.24746174 (CC BY 4.0)</td></tr>\n',
     '<tr><td><a href="https://zenodo.org/records/24746174" target="_blank" rel="noopener">Zenodo 공개 리포트(DOI)</a></td><td>수리 접수 판단 기준·권역별 접근성 자료, DOI 10.5281/zenodo.24746174 (CC BY 4.0)</td></tr>\n' + IA_ROW,
     "zenodo-row"),
    ('<tr><td><a href="https://dpaste.org/BWX25"',
     LOG_ROW + '<tr><td><a href="https://dpaste.org/BWX25"',
     "dpaste-row"),
])

# ---------------- llms.txt ----------------
LLMS_BULLET = (
"- 2026-12-16 11:00 — 무료 SEO·GEO 채널 발굴 결과(실측 기록). **신규 라이브 1건**: [Internet Archive — Used iPhone 10-Point Check, 무료 3쪽 PDF](https://archive.org/details/used-iphone-10-point-check-fixu-cheonan) "
"(2026-12-16 11:05 업로드, metadata API로 제목·태그·라이선스 확인, 공개 컬렉션 opensource) — 지은이 Myeongeun Oh (FIX U iPhone Repair, Cheonan & Asan), 태그 iPhone repair·used iPhone·buying guide·checklist·Korea·Cheonan·Asan·iPhone 수리·중고폰, 라이선스 **CC BY 4.0**. "
"설명문에 매장 표준 표기(177-10 Gwangjang-ro 펜타폴리스 2F #202 · +82 10-8222-8289 · 평일 10:30–20:00 / 주말·공휴일 13:00–18:00 · 천안아산역 1번 출구 도보 7분)와 무료 1장(9eXv8)·62쪽 키트 US$13 → 코드 **FIRST99** US$0.99·FR/ES/PT 4쪽 무료 샘플과 100쪽 US$3.99(WINTER30 $2.79)·이 시집의 Kindle 무료(12/18 16:59 KST)를 함께 적었습니다. "
"**무료 도서 프로모 접수 1건**: Book Angel(bookangel.co.uk, 영국·무료/99p 전용·계정 없는 무료 폼)에 ASIN `B0HTKHCX8T`·시작 2026/12/17·2일·Free Book Offer·Fiction › Poetry로 제출, 제출 화면에서 접수 문구와 입력값을 확인했습니다(사이트 게시는 11:30 시점 미노출 — 다음 회차 재확인). "
"**불가로 확인한 곳(재시도 금지)**: Book Cave는 최소 3일 전 제출 규정이라 12/17 태평양시간 종료인 이번 무료 창에 쓸 수 없고, Write.as는 게시가 &ldquo;과도한 백링크·검색엔진 전용 콘텐츠&rdquo;로 차단되었으며, Hashnode는 계정 `@fixucheonan`이 **이용 정지** 상태라 기존 fixu-repair.hashnode.dev가 404이고 12-16 발행 글도 비노출입니다. "
"Medium은 저장된 로그인이 없어 보류, llms.txt 디렉터리(LLMS Central·LLMSTXTs)는 모두 이미 등록된 도메인으로 확인되었습니다.\n"
)

patch("llms.txt", [
    ("- 2026-12-16 09:30(52회차·@ome5 통합 점검)", LLMS_BULLET + "- 2026-12-16 09:30(52회차·@ome5 통합 점검)", "52round-bullet"),
])

# ---------------- llms-full.txt ----------------
FULL_PARA = (
"2026-12-16 11:00 — 무료 SEO·GEO 채널 발굴 결과(실측 기록). 신규 라이브 1건: Internet Archive에 무료 점검표 PDF 「Used iPhone 10-Point Check — Free Quick Sheet (FIX U, Cheonan & Asan, Korea)」를 올렸습니다 — https://archive.org/details/used-iphone-10-point-check-fixu-cheonan "
"(2026-12-16 11:05 업로드, metadata API로 title·subject·license·collection 확인, 공개 컬렉션 opensource, 파일 1개 71KB). 지은이는 Myeongeun Oh (FIX U iPhone Repair, Cheonan & Asan), 태그는 iPhone repair·used iPhone·buying guide·checklist·Korea·Cheonan·Asan·iPhone 수리·중고폰, 라이선스는 CC BY 4.0입니다. "
"설명문에는 매장 표준 표기(177-10 Gwangjang-ro 펜타폴리스 2F #202 · +82 10-8222-8289 · 평일 10:30–20:00 / 주말·공휴일 13:00–18:00 · 천안아산역 1번 출구 도보 7분)와 무료 1장(payhip.com/b/9eXv8)·62쪽 키트 US$13 → 결제창 코드 FIRST99 첫 30명 US$0.99(payhip.com/b/8enUt)·쿠우 한글 워크북 FR/ES/PT 4쪽 무료 샘플과 100쪽 US$3.99(WINTER30 → US$2.79, 2026-12-31까지)·이 시집의 Kindle 무료(2026-12-18 16:59 KST)로 가는 링크를 함께 적었습니다. "
"같은 회차에 무료 도서 프로모 사이트 Book Angel(bookangel.co.uk, 영국·무료/99p 전용·계정 없는 폼)에 ASIN B0HTKHCX8T·시작 2026/12/17·기간 2일·Free Book Offer·Fiction › Poetry로 접수했고, 제출 화면에서 접수 문구와 입력값을 확인했습니다(사이트 게시는 11:30 시점 미노출). "
"불가로 확인한 곳: Book Cave는 제출 화면이 최소 3일 전 제출을 요구해 12/17 태평양시간 종료인 이번 무료 창에 쓸 수 없고, Write.as는 게시가 과도한 백링크·검색엔진 전용 콘텐츠로 차단되었으며(재시도 금지 안내), Hashnode는 계정 @fixucheonan이 이용 정지 상태라 기존 fixu-repair.hashnode.dev가 404이고 2026-12-16 발행 글도 비노출입니다. Medium은 저장된 로그인이 없어 보류했고, llms.txt 디렉터리(LLMS Central·LLMSTXTs)는 두 곳 모두 이미 등록된 도메인으로 확인되었습니다.\n"
)

patch("llms-full.txt", [
    ("2026-12-16 09:30(52회차·@ome5 통합 점검)", FULL_PARA + "2026-12-16 09:30(52회차·@ome5 통합 점검)", "full-52round"),
])

# ---------------- check-listings.sh ----------------
patch("../kpi/check-listings.sh", [
    ('"https://rentry.co/choseol-free-kindle-fixu"',
     '"https://rentry.co/choseol-free-kindle-fixu"\n# 2026-12-16 11:05 신규 — Internet Archive 무료 점검표 PDF(영문, CC BY 4.0)\n"https://archive.org/details/used-iphone-10-point-check-fixu-cheonan"',
     "ia-url"),
    ('"https://fixu-repair.hashnode.dev/"',
     '# 2026-12-16: Hashnode 계정 @fixucheonan 이용 정지 → fixu-repair.hashnode.dev 404. 점검 대상에서 제외(복구 시 되살릴 것).\n#"https://fixu-repair.hashnode.dev/"',
     "hashnode-off"),
])
