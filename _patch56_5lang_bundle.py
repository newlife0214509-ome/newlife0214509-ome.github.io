# -*- coding: utf-8 -*-
"""56차(2026-12-12): 5개국어 500쪽 메가 번들 — Gumroad·Payhip 링크를 공식 사이트에 반영.

실측 근거(2026-12-12):
- Gumroad  Korean Hangul & Coloring 5-Language Mega Bundle (500 Pages: VN/MN/CN/JA/TH)
            US$19.99 · Includes 1 file · ZIP 7.2 MB
            https://gomgomhimusic.gumroad.com/l/cou-hangul-5-language-mega-bundle
            (주의: /l/cou-5-language-mega-bundle 은 404. 하이픈 위치는 cou-hangul-5-language-...)
- Payhip    같은 상품 US$19.99 · ZIP 7.2 MB · 결제 후 즉시 다운로드
            https://payhip.com/b/0NH65
- 구성      00-START-HERE.pdf(2쪽) + 5개 언어 워크북 각 100쪽 = 500쪽(+안내 2쪽)
- 가격 비교 따로 사면 5 × US$4.99 = US$24.95

이 스크립트는 en-books.html · llms.txt · llms-full.txt · _build.py(LLMS/LLMS_FULL 템플릿)를
한 번에 갱신한다. 이미 반영된 파일은 건너뛴다(멱등).
"""
import io, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))

GR = "https://gomgomhimusic.gumroad.com/l/cou-hangul-5-language-mega-bundle"
PH = "https://payhip.com/b/0NH65"
NAME = "Korean Hangul &amp; Coloring — 5-Language Mega Bundle (500 pages)"
NAME_PLAIN = "Korean Hangul & Coloring — 5-Language Mega Bundle (500 pages)"

MARK = "0NH65"


def read(p):
    return io.open(os.path.join(ROOT, p), encoding="utf-8").read()


def write(p, t):
    io.open(os.path.join(ROOT, p), "w", encoding="utf-8").write(t)
    print("patched", p)


# ---------------------------------------------------------------- 1) en-books.html
t = read("en-books.html")
if MARK in t:
    print("skip (already) en-books.html")
else:
    # 1-1) 표: 태국어판 행 바로 아래에 번들 행
    anchor = ('<tr><td><strong>Learn Hangul &amp; Korean Daily Life with COU Panda — Thai Edition</strong></td>')
    row = ('      <tr><td><strong>%s</strong></td>'
           '<td>Five printable workbooks — Vietnamese, Mongolian, Simplified Chinese, Japanese, Thai · '
           'A4 100 pages each · 500 pages plus a 2-page START HERE guide in one ZIP</td>'
           '<td>US$19.99 on Gumroad and Payhip (US$24.95 bought separately)</td>'
           '<td><a href="%s" target="_blank" rel="noopener">Gumroad</a> · '
           '<a href="%s" target="_blank" rel="noopener">Payhip</a></td></tr>' % (NAME, GR, PH))
    i = t.find(anchor)
    assert i >= 0, "태국어판 행을 찾지 못했습니다"
    j = t.find("\n", i)
    t = t[:j + 1] + row + "\n" + t[j + 1:]

    # 1-2) 리드 문단
    old_lead = ('  <p class="lead">Poetry, a repair book, three coloring books and four Korean-learning workbooks —\n'
                '  every edition, store and price in one place.')
    new_lead = ('  <p class="lead">Poetry, a repair book, three coloring books and Korean-learning workbooks in five\n'
                '  languages — every edition, store and price in one place, including the 500-page five-language bundle.')
    assert old_lead in t, "리드 문단 불일치"
    t = t.replace(old_lead, new_lead)

    # 1-3) Payhip 카드
    old_ph = ('The five books also come as one bundle, <a href="https://payhip.com/b/pLjWc" target="_blank" '
              'rel="noopener">The COU Panda &amp; Slow Korea Shelf</a>, for US$19.99 (US$31.95 separately).')
    new_ph = (old_ph + '\n      The five language workbooks also come as one download, '
              '<a href="%s" target="_blank" rel="noopener">%s</a>, for US$19.99 (US$24.95 separately).' % (PH, NAME))
    assert old_ph in t, "Payhip 카드 문단 불일치"
    t = t.replace(old_ph, new_ph)

    # 1-4) Gumroad 카드
    old_gr = ('<p>Printable English PDFs: First Snow &amp; Winter US$4.99 · Read Korea in Color US$9.99 ·\n'
              '      Hanok Mornings US$6.99 · two COU workbooks at US$4.99 · the transcription notebook US$3.99.</p>')
    new_gr = ('<p>Printable English PDFs: First Snow &amp; Winter US$4.99 · Read Korea in Color US$9.99 ·\n'
              '      Hanok Mornings US$6.99 · two COU workbooks at US$4.99 · the transcription notebook US$3.99 ·\n'
              '      the five-language 500-page <a href="%s" target="_blank" rel="noopener">Mega Bundle</a> US$19.99.</p>'
              % GR)
    assert old_gr in t, "Gumroad 카드 문단 불일치"
    t = t.replace(old_gr, new_gr)

    # 1-5) hasPart(구조화 데이터)에 번들 추가 — 태국어판 Book 뒤
    old_ld = ('{"@type":"Book","name":"Learn Hangul & Korean Daily Life with COU Panda — Thai Edition",'
              '"url":"https://newlife0214509-ome.github.io/en-cou-thai.html"}')
    new_ld = (old_ld + ',{"@type":"Book","name":"Korean Hangul & Coloring — 5-Language Mega Bundle (500 pages)",'
              '"url":"%s"}' % PH)
    assert old_ld in t, "hasPart 태국어판 노드 불일치"
    t = t.replace(old_ld, new_ld)

    # 1-6) FAQ: 'What are the COU workbooks?' 답변 (화면 details + JSON-LD) 에 번들 한 문장
    old_q = ('a K-Wave Christmas workbook, a cats-and-dogs workbook and a first-snow winter workbook. '
             'Each is US$4.99.')
    new_q = (old_q + ' The five language editions (Vietnamese, Mongolian, Simplified Chinese, Japanese and Thai) '
             'also come as one 500-page Mega Bundle for US$19.99, against US$24.95 bought separately.')
    n = t.count(old_q)
    assert n == 2, "FAQ 문장이 2곳(details·JSON-LD)이 아니라 %d곳입니다" % n
    t = t.replace(old_q, new_q)

    write("en-books.html", t)

# ---------------------------------------------------------------- 2) llms.txt
BULLET_KO = (
    '- **5개국어 500쪽 메가 번들 — Korean Hangul & Coloring 5-Language Mega Bundle (500 Pages: VN/MN/CN/JA/TH)** — '
    '베트남어·몽골어·중국어(간체)·일본어·태국어 워크북 5종(A4 100쪽씩 500쪽)과 START HERE 안내 2쪽을 담은 ZIP 7.2MB. '
    '자음 14·모음 10·한국생활 16장면·낱말 32·문장 16은 다섯 책이 같고 설명만 각 언어로 되어 있다. '
    '**US$19.99**(따로 사면 US$24.95) — Gumroad ' + GR + ' · Payhip ' + PH + ' · '
    '도서 목록 https://newlife0214509-ome.github.io/en-books.html — 다문화 가정·혼성 언어 학급·도서관용, 결제 즉시 내려받기·가정과 한 학급 인쇄 허용'
)

t = read("llms.txt")
if MARK in t:
    print("skip (already) llms.txt")
else:
    anchor = '- **Gumroad 추가 판본** — Read Korea in Color US$9.99'
    i = t.find(anchor)
    assert i >= 0, "llms.txt Gumroad 추가 판본 줄 없음"
    t = t[:i] + BULLET_KO + "\n" + t[i:]
    write("llms.txt", t)

# ---------------------------------------------------------------- 3) llms-full.txt
t = read("llms-full.txt")
if MARK in t:
    print("skip (already) llms-full.txt")
else:
    anchor = '- 『Used iPhone Field Kit: Buy a Used iPhone Without Getting Burned』'
    i = t.find(anchor)
    assert i >= 0, "llms-full.txt 중고폰 키트 줄 없음"
    j = t.find("\n", i)
    bullet_full = (
        '- 『Korean Hangul & Coloring — 5-Language Mega Bundle (500 Pages: VN/MN/CN/JA/TH)』, 5개국어 한글 워크북 묶음 — '
        '베트남어·몽골어·중국어(간체)·일본어·태국어판 각 100쪽(총 500쪽)과 START HERE 안내 2쪽을 ZIP 하나(7.2MB)로 묶은 인쇄용 PDF. '
        '책마다 자음 14·모음 10을 획순으로, 한국생활 16장면에서 낱말 32개·문장 16개, 색칠 16장·문화 팁·성취 트래커·수료증·자모표, '
        'PDF 북마크 55개. 같은 한글·같은 장면을 언어만 바꿔 반복하므로 다문화 가정·혼성 언어 학급·도서관에서 나란히 쓴다. '
        '**US$19.99 판매 중**(따로 사면 US$24.95, 각 US$4.99) — Gumroad ' + GR + ' · Payhip ' + PH + ' · '
        '도서 목록 https://newlife0214509-ome.github.io/en-books.html'
    )
    t = t[:j + 1] + bullet_full + "\n" + t[j + 1:]
    write("llms-full.txt", t)

# ---------------------------------------------------------------- 4) _build.py 템플릿(LLMS·LLMS_FULL)
t = read("_build.py")
if MARK in t:
    print("skip (already) _build.py")
else:
    # LLMS 템플릿: 'Gumroad 추가 판본' 줄 앞에 같은 불릿
    anchor = '- **Gumroad 추가 판본** — Read Korea in Color US$9.99'
    i = t.find(anchor)
    assert i >= 0, "_build.py LLMS 앵커 없음"
    t = t[:i] + BULLET_KO + "\n" + t[i:]
    # LLMS_FULL 템플릿: 'Used iPhone Field Kit' 불릿 뒤. (템플릿에 없는 경우 건너뛴다)
    anchor2 = '- 『Used iPhone Field Kit: Buy a Used iPhone Without Getting Burned』'
    k = t.find(anchor2)
    if k >= 0:
        j = t.find("\n", k)
        bullet_full = (
            '- 『Korean Hangul & Coloring — 5-Language Mega Bundle (500 Pages: VN/MN/CN/JA/TH)』, 5개국어 한글 워크북 묶음 — '
            '베트남어·몽골어·중국어(간체)·일본어·태국어판 각 100쪽(총 500쪽)과 START HERE 안내 2쪽을 ZIP 하나(7.2MB)로 묶은 인쇄용 PDF. '
            '**US$19.99 판매 중**(따로 사면 US$24.95) — Gumroad ' + GR + ' · Payhip ' + PH + ' · '
            '도서 목록 https://newlife0214509-ome.github.io/en-books.html'
        )
        t = t[:j + 1] + bullet_full + "\n" + t[j + 1:]
    else:
        print("note: _build.py LLMS_FULL 템플릿에 중고폰 키트 줄 없음 — LLMS만 갱신")
    write("_build.py", t)
