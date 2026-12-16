# -*- coding: utf-8 -*-
"""2026-12-16 13:20 — @ome5 FR/ES/PT 워크북 무료 확장 신규 7건 동기화."""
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

ROWS = (
'<tr><td>Pinterest 새 핀 3개 — FR·ES·PT 워크북(2026-12-16 13:10 실측 200, 보드 「Korean Learning &amp; Coloring Books」) — '
'<a href="https://kr.pinterest.com/pin/286823070015368637/" target="_blank" rel="noopener">프랑스어판 핀</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015368704/" target="_blank" rel="noopener">스페인어판 핀</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015368718/" target="_blank" rel="noopener">포르투갈어판 핀</a></td>'
'<td>핀 셋 모두 연결지가 각 언어 판매 페이지로 실측 확인됩니다 — FR → <span class="mono">payhip.com/b/a8tJo</span> · ES → <span class="mono">bZ0yv</span> · PT → <span class="mono">g6Q87</span>. '
'핀 설명은 각 현지어로 &ldquo;14 consonnes, 10 voyelles, 16 scènes du quotidien, 32 mots — un cahier A4 de 100 pages, une page par jour pendant 24 jours&rdquo;(FR) / &ldquo;14 consonantes, 10 vocales, 16 escenas cotidianas, 32 palabras&rdquo;(ES) / &ldquo;14 consoantes, 10 vogais, 16 cenas do cotidiano, 32 palavras&rdquo;(PT)로 적혀 있습니다. '
'핀 제목은 JS로만 그려져 HTML에는 「Pin on Korean Learning &amp; Coloring Books」로 나옵니다(핀 ID·연결지로 판정)</td></tr>\n'
'<tr><td><a href="https://fixu-field-notes.blogspot.com/2026/12/learn-hangul-in-24-days-workbook-now.html" target="_blank" rel="noopener">Blogger — Learn Hangul in 24 days: the workbook now exists in French, Spanish and Portuguese</a> · '
'<a href="https://www.tumblr.com/gomgomhipoems/836120682578460672/" target="_blank" rel="noopener">Tumblr 「한글 in 24 days — 100-page workbooks in French…」</a></td>'
'<td>2026-12-16 게시(실측 200·본문 확인) — 영문 Blogger 글 제목 그대로, 세 판매 링크(a8tJo·bZ0yv·g6Q87)가 본문에 각 2회, 매장 표기 <b>177-10 Gwangjang-ro</b>·+82 10-8222-8289 표준 일치, 코드 <b>WINTER30</b> 안내 포함. '
'Tumblr 글은 <span class="mono">gomgomhipoems</span> 블로그 836120682578460672로, 주소를 따라가면 200(최종 주소가 「한글 in 24 days — 100-page workbooks in French…」)이고 본문에 a8tJo·bZ0yv·g6Q87 세 링크가 모두 들어 있습니다</td></tr>\n'
'<tr><td><a href="https://telegra.ph/Learn-Hangul-in-24-days--a-100-page-workbook-in-French-Spanish-and-Portuguese-12-16" target="_blank" rel="noopener">Telegraph — Learn Hangul in 24 days: a 100-page workbook in French, Spanish and Portuguese</a> · '
'<a href="https://odysee.com/@gomgomhi:5/learn-hangul-24-days-fr-es-pt:e3cb478139" target="_blank" rel="noopener">Odysee 아티클(영문)</a></td>'
'<td>Telegraph 1면(실측 200·11,985 bytes) — 세 언어 판매 링크 각 2회, 매장 표기 177-10 Gwangjang-ro·+82 10-8222-8289, 코드 WINTER30 안내. '
'Odysee 아티클은 <span class="mono">@gomgomhi:5</span> 채널의 같은 제목 글(200 확인 — 본문 설명은 스크립트로 그려져 HTML에서 링크 개수는 셀 수 없습니다)</td></tr>\n'
)

patch("channels.html", [
    ("<tr><td>2026-12-16 무료 채널 발굴 — 접수 1곳",
     ROWS + "<tr><td>2026-12-16 무료 채널 발굴 — 접수 1곳",
     "before-log-row"),
])

LLMS = (
"- 2026-12-16 13:20 — @ome5가 FR·ES·PT 워크북 무료 확장으로 올린 신규 7건을 이쪽에서 전부 실측 검증했습니다(전부 200). "
"**Pinterest 핀 3개**(보드 Korean Learning &amp; Coloring Books) — [프랑스어판](https://kr.pinterest.com/pin/286823070015368637/) → https://payhip.com/b/a8tJo · [스페인어판](https://kr.pinterest.com/pin/286823070015368704/) → https://payhip.com/b/bZ0yv · [포르투갈어판](https://kr.pinterest.com/pin/286823070015368718/) → https://payhip.com/b/g6Q87. "
"핀 설명은 각 현지어로 「14 consonnes, 10 voyelles, 16 scènes du quotidien, 32 mots — un cahier A4 de 100 pages, une page par jour pendant 24 jours」(FR)·「14 consonantes, 10 vocales, 16 escenas cotidianas, 32 palabras」(ES)·「14 consoantes, 10 vogais, 16 cenas do cotidiano, 32 palavras」(PT)이고, 제목은 JS로만 그려져 HTML에는 「Pin on Korean Learning &amp; Coloring Books」로 나옵니다. "
"**Blogger 영문 글** 「Learn Hangul in 24 days — the workbook now exists in French, Spanish and Portuguese」 https://fixu-field-notes.blogspot.com/2026/12/learn-hangul-in-24-days-workbook-now.html (세 판매 링크 각 2회·177-10 Gwangjang-ro·+82 10-8222-8289·코드 WINTER30) · "
"**Tumblr** 「한글 in 24 days — 100-page workbooks in French…」 https://www.tumblr.com/gomgomhipoems/836120682578460672/ (최종 주소 200, a8tJo·bZ0yv·g6Q87 세 링크 모두) · "
"**Telegraph** 「Learn Hangul in 24 days — a 100-page workbook in French, Spanish and Portuguese」 https://telegra.ph/Learn-Hangul-in-24-days--a-100-page-workbook-in-French-Spanish-and-Portuguese-12-16 (11,985 bytes·세 링크 각 2회·표준 표기) · "
"**Odysee 아티클** 「Learn Hangul in 24 days — a 100-page workbook in French, Spanish and Portuguese」 https://odysee.com/@gomgomhi:5/learn-hangul-24-days-fr-es-pt:e3cb478139 (200 — 본문 설명은 스크립트로 렌더돼 HTML 링크 집계 불가). "
"세 워크북은 모두 US$3.99(Payhip·Gumroad)이고 코드 **WINTER30**으로 US$2.79입니다.\n"
)

patch("llms.txt", [
    ("- 2026-12-16 11:00 — 무료 SEO·GEO 채널 발굴 결과", LLMS + "- 2026-12-16 11:00 — 무료 SEO·GEO 채널 발굴 결과", "before-1100"),
])

FULL = (
"2026-12-16 13:20 — @ome5가 FR·ES·PT 워크북 무료 확장으로 올린 신규 7건을 전부 실측했습니다(모두 HTTP 200). "
"Pinterest 핀 3개(보드 Korean Learning & Coloring Books): 프랑스어판 https://kr.pinterest.com/pin/286823070015368637/ → https://payhip.com/b/a8tJo, 스페인어판 https://kr.pinterest.com/pin/286823070015368704/ → https://payhip.com/b/bZ0yv, 포르투갈어판 https://kr.pinterest.com/pin/286823070015368718/ → https://payhip.com/b/g6Q87. "
"핀 설명은 각 현지어(FR 「14 consonnes, 10 voyelles, 16 scènes du quotidien, 32 mots — un cahier A4 de 100 pages, une page par jour pendant 24 jours」, ES 「14 consonantes, 10 vocales, 16 escenas cotidianas, 32 palabras」, PT 「14 consoantes, 10 vogais, 16 cenas do cotidiano, 32 palavras」)이고 제목은 JS 렌더라 HTML에서는 「Pin on Korean Learning & Coloring Books」로 보입니다. "
"Blogger 영문 글 「Learn Hangul in 24 days — the workbook now exists in French, Spanish and Portuguese」 https://fixu-field-notes.blogspot.com/2026/12/learn-hangul-in-24-days-workbook-now.html — 세 판매 링크가 본문에 각 2회, 매장 표기 177-10 Gwangjang-ro·+82 10-8222-8289 표준 일치, 코드 WINTER30 안내 포함. "
"Tumblr 「한글 in 24 days — 100-page workbooks in French…」 https://www.tumblr.com/gomgomhipoems/836120682578460672/ — 최종 주소 200, 본문에 a8tJo·bZ0yv·g6Q87 세 링크 모두 있음. "
"Telegraph 「Learn Hangul in 24 days — a 100-page workbook in French, Spanish and Portuguese」 https://telegra.ph/Learn-Hangul-in-24-days--a-100-page-workbook-in-French-Spanish-and-Portuguese-12-16 — 11,985 bytes, 세 링크 각 2회, 표준 표기 확인. "
"Odysee 아티클 https://odysee.com/@gomgomhi:5/learn-hangul-24-days-fr-es-pt:e3cb478139 — 200(본문 설명은 스크립트로 렌더돼 HTML 링크 집계 불가). "
"세 워크북은 Payhip·Gumroad 모두 US$3.99이고 코드 WINTER30으로 US$2.79(2026-12-31까지)입니다.\n"
)

patch("llms-full.txt", [
    ("2026-12-16 11:00 — 무료 SEO·GEO 채널 발굴 결과", FULL + "2026-12-16 11:00 — 무료 SEO·GEO 채널 발굴 결과", "full-before-1100"),
])

patch("../kpi/check-listings.sh", [
    ('"https://archive.org/details/used-iphone-10-point-check-fixu-cheonan"',
     '"https://archive.org/details/used-iphone-10-point-check-fixu-cheonan"\n'
     '# 2026-12-16 13:20 @ome5 FR/ES/PT 워크북 무료 확장 7건(Pinterest는 check_pin으로 판정)\n'
     '"https://fixu-field-notes.blogspot.com/2026/12/learn-hangul-in-24-days-workbook-now.html"\n'
     '"https://www.tumblr.com/gomgomhipoems/836120682578460672/"\n'
     '"https://telegra.ph/Learn-Hangul-in-24-days--a-100-page-workbook-in-French-Spanish-and-Portuguese-12-16"\n'
     '"https://odysee.com/@gomgomhi:5/learn-hangul-24-days-fr-es-pt:e3cb478139"\n'
     '"https://kr.pinterest.com/pin/286823070015368637/"\n'
     '"https://kr.pinterest.com/pin/286823070015368704/"\n'
     '"https://kr.pinterest.com/pin/286823070015368718/"',
     "ome5-7"),
])
