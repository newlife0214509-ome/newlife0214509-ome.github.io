
# ================================================================ 3) books.html / en-books.html
PH = "https://payhip.com/b/GYONv"

K_ROW = ('      <tr><td><strong>『Cozy Korea: Healing Animal Coloring Book with COU Panda』</strong></td>'
         '<td>한국 힐링 24장면 · 쿠우·진돗개·고양이 · 52쪽 8.5×11in · 어른·아이 겸용</td>'
         '<td>Gumroad·Payhip US$6.99(판매 중) · Amazon KDP 종이책 US$9.99(등록 준비)</td>'
         '<td><a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · '
         '<a href="/book-cou-cozy-korea.html">국문 페이지</a> · '
         '<a href="/en-cou-cozy-korea.html">영문 페이지</a></td></tr>' % (GR, PH))
E_ROW = ('      <tr><td><strong>Cozy Korea: Healing Animal Coloring Book with COU Panda</strong></td>'
         '<td>24 Korean healing scenes · COU, Jindo, Korean cat · 52 pages, 8.5 × 11 in · adults and kids together</td>'
         '<td>US$6.99 on Gumroad and Payhip; Amazon KDP paperback US$9.99 being prepared</td>'
         '<td><a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/en-cou-cozy-korea.html">page</a></td></tr>' % (GR, PH))
K_LD = ('{"@type":"Book","name":"Cozy Korea: Healing Animal Coloring Book with COU Panda",'
        '"url":"%s/book-cou-cozy-korea.html"}' % BASE)
E_LD = ('{"@type":"Book","name":"Cozy Korea: Healing Animal Coloring Book with COU Panda (English page)",'
        '"url":"%s/en-cou-cozy-korea.html"}' % BASE)

for fn, row, ld, prev_marker, old_k, nav, nav_label in (
        ("books.html", K_ROW, K_LD,
         'learn-hangul-korean-daily-life-thai" target="_blank" rel="noopener">Gumroad</a>',
         '{"@type":"Book","name":"쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠","url":"%s/book-cou-thai.html"}' % BASE,
         "/book-cou-cozy-korea.html", "컬러링북 Cozy Korea 쿠우 힐링 동물 (국문)"),
        ("en-books.html", E_ROW, E_LD,
         'learn-hangul-korean-daily-life-thai" target="_blank" rel="noopener">Gumroad</a>',
         '{"@type":"Book","name":"Learn Hangul & Korean Daily Life with COU Panda — Thai Edition","url":"%s/en-cou-thai.html"}' % BASE,
         "/en-cou-cozy-korea.html", "Cozy Korea — Healing Animal Coloring Book")):
    t = io.open(os.path.join(ROOT, fn), encoding="utf-8").read()
    if "cou-cozy-korea" in t:
        print("skip (already)", fn)
        continue
    lines = t.split("\n")
    inserted = False
    for i, l in enumerate(lines):
        if prev_marker in l and l.lstrip().startswith("<tr>"):
            lines.insert(i + 1, row)
            inserted = True
            break
    if not inserted:
        print("!! row anchor missing", fn)
    t = "\n".join(lines)
    if ld in t:
        pass
    elif old_k in t:
        t = t.replace(old_k, old_k + "," + ld, 1)
    else:
        print("!! hasPart anchor missing", fn)
    li = '<li><a href="%s">%s</a></li>' % (nav, nav_label)
    if fn == "books.html":
        anchor = '<li><a href="/book-cou-thai.html">'
    else:
        anchor = '<li><a href="/en-cou-thai.html">'
    if anchor in t:
        t = t.replace(anchor, li + "\n        " + anchor, 1)
    else:
        print("!! nav anchor missing", fn)
    io.open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(t)
    print("patched", fn)

# ================================================================ 4) index.html (홈 소개 줄·바로가기)
idx_path = os.path.join(ROOT, "index.html")
it = io.open(idx_path, encoding="utf-8").read()
if "cou-cozy-korea" not in it:
    a = ' · <a href="/book-cou-japanese.html">쿠우 일본어 첫 한글+한국생활 색칠 (국문) →</a>'
    b = (' · <a href="/book-cou-cozy-korea.html">컬러링북 Cozy Korea 쿠우 힐링 동물 (국문) →</a>'
         ' · <a href="/en-cou-cozy-korea.html">English: Cozy Korea Coloring Book →</a>')
    if a in it:
        it = it.replace(a, b + a, 1)
    else:
        print("!! index note anchor missing")
    c = '<li><a href="/en-cou-thai.html">English: Learn Hangul — Thai Edition</a></li>'
    d = ('\n        <li><a href="/book-cou-cozy-korea.html">컬러링북 Cozy Korea 쿠우 힐링 동물 (국문)</a></li>'
         '\n        <li><a href="/en-cou-cozy-korea.html">English: Cozy Korea Coloring Book</a></li>')
    if c in it:
        it = it.replace(c, c + d, 1)
    else:
        print("!! index li anchor missing")
    io.open(idx_path, "w", encoding="utf-8").write(it)
    print("patched index.html")
else:
    print("skip (already) index.html")

# ================================================================ 5) llms.txt / llms-full.txt
LL_K = ('- [컬러링북 Cozy Korea — 쿠우 힐링 동물 컬러링북(국문)](%s/book-cou-cozy-korea.html) — 한옥 마당의 아침·카페 창가의 고양이·'
        '등불 축제·눈밭의 아기 호랑이까지 한국의 힐링 24장면을 담은 어른·아이 겸용 컬러링북. 가는 보태니컬 선과 넓은 면을 함께 두고, '
        '그림마다 짧은 한국어 힐링 문구. 52쪽 8.5×11in, 장면마다 한글 제목, 여는 페이지에 한국어 낱말 8개. '
        '쿠우(COU) 상표 제40-2407604호. Gumroad·Payhip US$6.99(%s · %s) 판매 중. '
        '검색어: 한국 컬러링북 · 어른 색칠공부 · 힐링 컬러링 · 판다 컬러링북 · korean coloring book' % (BASE, GR, PH))
LL_E = ('- [Cozy Korea: Healing Animal Coloring Book with COU Panda(영문)](%s/en-cou-cozy-korea.html) — 24 Korean healing scenes '
        '(hanok courtyard, cafe cat, lanterns, snow, ondol) with COU the panda and Korean animal friends; fine botanical line art for adults '
        'and wide shapes for children, one Korean phrase page behind every picture; 52 pages, 8.5 × 11 in, US$6.99 on Gumroad (%s) and Payhip (%s). '
        '검색어: korean coloring book for adults · cozy coloring book · hanok coloring · panda coloring book · mindfulness coloring' % (BASE, GR, PH))

t = io.open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
if "cou-cozy-korea" not in t:
    anchor = "- [Learn Hangul & Korean Daily Life with COU Panda — Thai Edition(영문)]"
    i = t.find(anchor)
    if i == -1:
        print("!! llms.txt anchor missing")
    else:
        j = t.find("\n", i)
        t = t[:j + 1] + LL_K + "\n" + LL_E + "\n" + t[j + 1:]
        io.open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write(t)
        print("patched llms.txt")
else:
    print("skip (already) llms.txt")

FULL_K = ('- 『Cozy Korea: Healing Animal Coloring Book with COU Panda』, 쿠우와 함께하는 힐링 동물 컬러링북 — 한옥 마당의 아침·대문 앞의 진돗개·'
          '카페 창가의 고양이·북촌 골목·한강 피크닉·찻집·눈 내리는 창가·등불 축제·동네 서점·계곡의 수달·눈밭의 아기 호랑이·토끼와 보름달·'
          '까치와 매화·한복 입은 친구들·김장하는 날·온돌방·언덕 위의 연·꽃시장·비 오는 골목·시장 국수집·절 마당·해바라기 밭·모두 모인 저녁 24장면. '
          '그림 24쪽 + 힐링 문구 24쪽 + 여는 4쪽 = 52쪽, 8.5×11in 무도련, 장면마다 한글·영문 제목, 여는 페이지에 한국어 낱말 8개(한옥·마당·진돗개·고양이·찻집·등불·서점·온돌). '
          'AI 생성 그림 사용 고지·쿠우 상표 제40-2407604호 판권지 수록. '
          'Gumroad·Payhip US$6.99 판매 중 %s · %s · Amazon KDP 종이책 US$9.99 등록 준비(아직 업로드 전) · '
          '국문 페이지 %s/book-cou-cozy-korea.html · 영문 페이지 %s/en-cou-cozy-korea.html' % (GR, PH, BASE, BASE))
t = io.open(os.path.join(ROOT, "llms-full.txt"), encoding="utf-8").read()
if "cou-cozy-korea" not in t:
    anchor = "- 『쿠우와 함께하는 태국어 첫 한글 + 한국생활 색칠』"
    i = t.find(anchor)
    if i != -1:
        j = t.find("\n", i)
        t = t[:j + 1] + FULL_K + "\n" + t[j + 1:]
        io.open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8").write(t)
        print("patched llms-full.txt")
    else:
        print("!! llms-full anchor missing")
else:
    print("skip (already) llms-full.txt")

# ================================================================ 6) sitemap.xml / feed.xml
sm = io.open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
if "cou-cozy-korea" not in sm:
    add = ""
    for p in ("book-cou-cozy-korea.html", "en-cou-cozy-korea.html"):
        add += ('  <url><loc>%s/%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>0.9</priority></url>\n'
                % (BASE, p, DATE))
    anchor = "  <url><loc>%s/en-cou-thai.html</loc>" % BASE
    i = sm.find(anchor)
    if i == -1:
        print("!! sitemap anchor missing")
    else:
        j = sm.find("\n", i)
        sm = sm[:j + 1] + add + sm[j + 1:]
        io.open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
        print("patched sitemap.xml")
else:
    print("skip (already) sitemap.xml")

fd = io.open(os.path.join(ROOT, "feed.xml"), encoding="utf-8").read()
if "cou-cozy-korea" not in fd:
    item = """  <item>
    <title>컬러링북 Cozy Korea — 쿠우와 함께하는 힐링 동물 컬러링북, 24장면</title>
    <link>{b}/book-cou-cozy-korea.html</link>
    <guid isPermaLink="true">{b}/book-cou-cozy-korea.html</guid>
    <description>한옥 마당의 아침·카페 창가의 고양이·등불 축제·눈밭의 아기 호랑이까지 한국의 힐링 24장면을 담은 어른·아이 겸용 컬러링북. 가는 보태니컬 선과 넓은 면, 그림마다 짧은 한국어 힐링 문구. 52쪽 8.5×11in, 장면마다 한글 제목. Gumroad US$6.99 판매 중.</description>
    <pubDate>{d}</pubDate>
  </item>
""".format(b=BASE, d="Fri, 11 Dec 2026 08:00:00 +0900")
    i = fd.find("</channel>")
    fd = fd[:i] + item + fd[i:]
    io.open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8").write(fd)
    print("patched feed.xml")
else:
    print("skip (already) feed.xml")

# ================================================================ 7) _build.py sitemap 목록
b = io.open(os.path.join(ROOT, "_build.py"), encoding="utf-8").read()
if "book-cou-cozy-korea.html" not in b:
    b = b.replace('"book-cou-thai.html", "en-cou-thai.html"]:',
                  '"book-cou-thai.html", "en-cou-thai.html", '
                  '"book-cou-cozy-korea.html", "en-cou-cozy-korea.html"]:', 1)
    io.open(os.path.join(ROOT, "_build.py"), "w", encoding="utf-8").write(b)
    print("patched _build.py")
else:
    print("skip (already) _build.py")
