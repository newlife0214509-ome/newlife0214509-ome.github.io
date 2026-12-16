# -*- coding: utf-8 -*-
"""2026-12-16 18:10 — @ome5 추가 돌파 라운드(8건) + 픽스유 SEO·GEO 4건 동기화."""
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

DIR_ROWS = (
'<tr><td><a href="https://backlinkmarkt24.de/website/newlife0214509-ome-github-io" target="_blank" rel="noopener">BacklinkMarkt24 — 픽스유 천안 아이폰수리점 (FIX U)</a></td>'
'<td>2026-12-16 등재(실측 200) — 독일 웹 디렉터리. Kategorie Dienstleistungen · HTTPS Ja · Erreichbarkeit HTTP 200 · Eingetragen 16.12.2026 · 설명에 177-10 Gwangjang-ro · +82 10-8222-8289 포함</td></tr>\n'
'<tr><td><a href="https://llmstxt.studio/audit/newlife0214509-ome.github.io" target="_blank" rel="noopener">llmstxt.studio — AI Readiness 감사</a></td>'
'<td>AI Readiness <b>97/100</b>(@ome5 보고) — 감사 페이지는 이쪽 curl·브라우저 모두 HTTP <b>429</b>(&ldquo;run a lot of audits in the last hour&rdquo;)로 막혀 점수는 이쪽에서 직접 재확인하지 못했습니다</td></tr>\n'
'<tr><td>2026-12-16 저녁 추가 @ome5 보고 — Powerful Websites · Website Launches</td>'
'<td><b>Powerful Websites</b> 무료 큐 등록 · <b>Website Launches</b> 심사 중 — 둘 다 URL이 전달되지 않아 이쪽에서 확인하지 못함(사실 기록)</td></tr>\n'
)

SOCIAL_ROWS = (
'<tr><td>Mastodon 추가 2건 — ES · DE (API 실측 200 · 2026-12-16 18:03 KST) — '
'<a href="https://mastodon.social/@gomgomhi/117795180090323168" target="_blank" rel="noopener">ES 「¿Aprender hangeul en 24 días?」</a> · '
'<a href="https://mastodon.social/@gomgomhi/117795181799651749" target="_blank" rel="noopener">DE 「CHOSEOL: Der erste Schnee」</a></td>'
'<td>스페인어판 쿠우 워크북(「Aprende el hangeul en 24 días」 — A4 100쪽·14자음·10모음·16장면·32낱말) · 독일어판 『CHOSEOL: Der erste Schnee』(132 koreanisch-englische Gedichte, Kindle 무료 17. Dezember 23:59 PT)</td></tr>\n'
'<tr><td>Tumblr 추가 2건 — ES · DE (실측 200) — '
'<a href="https://www.tumblr.com/gomgomhipoems/836147031535960064/c%C3%B3mo-comprar-un-iPhone-de-segunda-mano-sin-que-te" target="_blank" rel="noopener">ES 「Cómo comprar un iPhone de segunda mano sin que te engañen: 10 comprobaciones」</a> · '
'<a href="https://www.tumblr.com/gomgomhipoems/836147141273649152/choseol-der-erste-Schnee-132" target="_blank" rel="noopener">DE 「CHOSEOL – Der erste Schnee: 132 koreanisch-englische Gedichte, kostenlos bis 17. Dezember」</a></td>'
'<td>gomgomhipoems 블로그 — 스페인어 중고 아이폰 10점검 글 · 독일어 시집 무료 안내 글</td></tr>\n'
'<tr><td>Pinterest 추가 2핀 — DE · ES (브라우저 실측 200) — '
'<a href="https://kr.pinterest.com/pin/286823070015374792/" target="_blank" rel="noopener">DE 핀 286823070015374792</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015374847/" target="_blank" rel="noopener">ES 핀 286823070015374847</a></td>'
'<td>DE 핀 「CHOSEOL – Der erste Schnee: 132 koreanisch-englische Gedichte, kostenlos bis 17. Dezember」 — 보드 「Korean Poems in English」(핀 7개), amazon.com 연결, 설명에 177-10 · 010-8222-8289 · newlife0214509-ome.github.io. '
'ES 핀 「10 comprobaciones antes de pagar por un iPhone de segunda mano」 — 보드 「Used iPhone buying tips」(핀 13개), payhip.com 연결(9eXv8 무료 10점 목록 · 8enUt $13 → 코드 FIRST99 $0.99), 177-10 · 010-8222-8289</td></tr>\n'
'<tr><td><a href="https://telegra.ph/CHOSEOL-Der-erste-Schnee--132-koreanisch-englische-Gedichte-kostenlos-bis-17-Dezember-12-16" target="_blank" rel="noopener">Telegraph — CHOSEOL: Der erste Schnee – 132 koreanisch-englische Gedichte, kostenlos bis 17. Dezember (DE)</a> · '
'<a href="https://telegra.ph/C%C3%B3mo-comprar-un-iPhone-de-segunda-mano-10-comprobaciones-antes-de-pagar-12-16" target="_blank" rel="noopener">Telegraph — Cómo comprar un iPhone de segunda mano: 10 comprobaciones antes de pagar (ES)</a></td>'
'<td>2026-12-16 저녁 작성(실측 200) — DE 11,557 bytes · ES 11,031 bytes. 독일어 시집 무료 안내(12/17 23:59 PT) · 스페인어 중고 아이폰 10점검 안내</td></tr>\n'
)

DOC_ROWS = (
'<tr><td>2026-12-16 저녁 무료 도서 프로모 접수 — Bargain Booksy(@ome5 보고)</td>'
'<td><b>Bargain Booksy</b> 무료 편집 심사 접수 — 『Used iPhone Field Kit』 Kindle <span class="mono">B0HTKDMSNT</span> · $4.99. 공개 게재 페이지는 아직 확인하지 못했습니다(접수·심사 단계)</td></tr>\n'
)

patch("channels.html", [
    ("</table>\n<h2>블로그·공개 아티클</h2>", DIR_ROWS + "</table>\n<h2>블로그·공개 아티클</h2>", "dir-rows2"),
    ("</table>\n<h2>소설 채널</h2>", SOCIAL_ROWS + "</table>\n<h2>소설 채널</h2>", "social-rows2"),
    ("</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>", DOC_ROWS + "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>", "doc-rows2"),
])

NEWS2_TXT = (
"- 2026-12-16 18:10 — @ome5 추가 돌파 라운드(이쪽 실측). "
"**Telegraph** [DE 「CHOSEOL: Der erste Schnee – 132 koreanisch-englische Gedichte, kostenlos bis 17. Dezember」](https://telegra.ph/CHOSEOL-Der-erste-Schnee--132-koreanisch-englische-Gedichte-kostenlos-bis-17-Dezember-12-16) (200 · 11,557 bytes) · [ES 「Cómo comprar un iPhone de segunda mano: 10 comprobaciones antes de pagar」](https://telegra.ph/C%C3%B3mo-comprar-un-iPhone-de-segunda-mano-10-comprobaciones-antes-de-pagar-12-16) (200 · 11,031 bytes). "
"**Mastodon ES·DE 2건** — [117795180090323168](https://mastodon.social/@gomgomhi/117795180090323168) · [117795181799651749](https://mastodon.social/@gomgomhi/117795181799651749) (API 200 · 18:03 KST). "
"**Tumblr ES·DE 2건** — [836147031535960064](https://www.tumblr.com/gomgomhipoems/836147031535960064/c%C3%B3mo-comprar-un-iPhone-de-segunda-mano-sin-que-te) · [836147141273649152](https://www.tumblr.com/gomgomhipoems/836147141273649152/choseol-der-erste-Schnee-132) (200). "
"**Pinterest DE·ES 2핀** — [286823070015374792](https://kr.pinterest.com/pin/286823070015374792/) (보드 Korean Poems in English · amazon 링크) · [286823070015374847](https://kr.pinterest.com/pin/286823070015374847/) (보드 Used iPhone buying tips · payhip 9eXv8·8enUt·FIRST99). "
"**픽스유 SEO·GEO** — [BacklinkMarkt24](https://backlinkmarkt24.de/website/newlife0214509-ome-github-io) 등재(200 · Eingetragen 16.12.2026 · Dienstleistungen) · [llmstxt.studio 감사](https://llmstxt.studio/audit/newlife0214509-ome.github.io) AI Readiness **97/100**(@ome5 보고 — 이쪽 curl·브라우저 모두 429로 재확인 불가) · "
"**Bargain Booksy** 무료 편집 심사 접수(Field Kit B0HTKDMSNT · $4.99, @ome5) · Powerful Websites 무료 큐 · Website Launches 심사 중(@ome5 보고 · URL 미확인).\n"
)

NEWS2_FULL = (
"2026-12-16 18:10 — @ome5 추가 돌파 라운드(이쪽 실측). "
"Telegraph DE https://telegra.ph/CHOSEOL-Der-erste-Schnee--132-koreanisch-englische-Gedichte-kostenlos-bis-17-Dezember-12-16 (200, 11,557 bytes) · ES https://telegra.ph/C%C3%B3mo-comprar-un-iPhone-de-segunda-mano-10-comprobaciones-antes-de-pagar-12-16 (200, 11,031 bytes). "
"Mastodon ES·DE: https://mastodon.social/@gomgomhi/117795180090323168 · https://mastodon.social/@gomgomhi/117795181799651749 (API 200, 18:03 KST). "
"Tumblr ES·DE: https://www.tumblr.com/gomgomhipoems/836147031535960064/ · https://www.tumblr.com/gomgomhipoems/836147141273649152/ (200). "
"Pinterest DE·ES: https://kr.pinterest.com/pin/286823070015374792/ (보드 Korean Poems in English·amazon 링크) · https://kr.pinterest.com/pin/286823070015374847/ (보드 Used iPhone buying tips·payhip 9eXv8·8enUt·FIRST99). "
"픽스유 SEO·GEO: BacklinkMarkt24 https://backlinkmarkt24.de/website/newlife0214509-ome-github-io (200, Eingetragen 16.12.2026) · llmstxt.studio 감사 https://llmstxt.studio/audit/newlife0214509-ome.github.io AI Readiness 97/100 (@ome5 보고, 이쪽은 429로 재확인 불가). "
"Bargain Booksy 무료 편집 심사 접수(Field Kit B0HTKDMSNT, $4.99) · Powerful Websites 무료 큐 · Website Launches 심사 중 (@ome5 보고, URL 미확인).\n"
)

patch("llms.txt", [
    ("- 2026-12-16 17:00 — @ome5 오후 추가분을 이쪽에서 실측 검증·동기화했습니다.",
     NEWS2_TXT + "- 2026-12-16 17:00 — @ome5 오후 추가분을 이쪽에서 실측 검증·동기화했습니다.",
     "llms-news2"),
])
patch("llms-full.txt", [
    ("2026-12-16 17:00 — @ome5 오후 추가분을 이쪽에서 실측 검증·동기화했습니다.",
     NEWS2_FULL + "2026-12-16 17:00 — @ome5 오후 추가분을 이쪽에서 실측 검증·동기화했습니다.",
     "full-news2"),
])
