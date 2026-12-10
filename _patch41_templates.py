# -*- coding: utf-8 -*-
"""41차 생성기 소스 동기화(2026-12-10): _new40.py(books.html·en-books.html)와 _build.py(llms.txt 템플릿)에
유페이퍼 1234165 판매 중 · Payhip 5권 묶음 · KPopAngel · 5쪽 샘플 v2를 반영한다(다음 빌드에서 소실 방지).
"""
import io, os

ROOT = os.path.dirname(os.path.abspath(__file__))
BUNDLE = "https://payhip.com/b/pLjWc"
S5 = "https://files.catbox.moe/sqby0t.pdf"

def rep(fn, pairs):
    p = os.path.join(ROOT, fn)
    s = io.open(p, encoding="utf-8").read()
    for old, new in pairs:
        if old not in s:
            print("MISS %s :: %s" % (fn, old[:60]))
            continue
        s = s.replace(old, new, 1)
        print("ok   %s :: %s" % (fn, old[:50]))
    io.open(p, "w", encoding="utf-8").write(s)

rep("_new40.py", [
    ('SAMPLE = "https://telegra.ph/Free-Korean-Winter-Coloring-Pages---COU-Panda-A4-printable-PDF-12-10"',
     'SAMPLE = "https://telegra.ph/Free-Korean-Winter-Coloring-Pages---COU-Panda-A4-printable-PDF-12-10"\nSAMPLE5 = "%s"          # 5쪽 샘플 v2(2026-12-10, 첫눈·겨울)\nBUNDLE = "%s"  # Payhip 5권 묶음 US$19.99\nKPOPANGEL = "https://www.kpopangel.com/independent-musicians/gomgomhi"' % (S5, BUNDLE)),
    # 국문 도서 목록 — 고양이·강아지 판매 중 + 묶음 행
    ('"국문 PDF 4,900원(유페이퍼, 승인 대기) · Gumroad US$4.99 · Payhip US$4.99",',
     '"국문 PDF 4,900원(유페이퍼, 판매 중) · Gumroad US$4.99 · Payhip US$4.99",'),
    ('% (UP["pets"], G["pets"], PH["pets"])),',
     '% (UP["pets"], G["pets"], PH["pets"])),\n    ("The COU Panda & Slow Korea Shelf", "쿠우·Slow Korea 5권 묶음 · 합 256쪽 · 인쇄용 PDF 5개 (Read Korea in Color 110쪽 · 첫눈·겨울 31쪽 · K-한류 크리스마스 31쪽 · 고양이·강아지 32쪽 · Cozy Korea 52쪽)",\n     "Payhip US$19.99 (따로 사면 US$31.95)",\n     \'<a href="%s" target="_blank" rel="noopener">Payhip 묶음</a>\' % BUNDLE),'),
    # 국문 첫눈·겨울 무료 5쪽
    ('· <a href="%s" target="_blank" rel="noopener">무료 3쪽</a>\' % (G["winter"], PH["winter"], SAMPLE)',
     '· <a href="%s" target="_blank" rel="noopener">무료 3쪽</a> · <a href="%s" target="_blank" rel="noopener">무료 5쪽 샘플</a>\' % (G["winter"], PH["winter"], SAMPLE, SAMPLE5)'),
    # 국문 Payhip 상점 카드
    ('      <p>해외 독자용 영문·출력용 PDF 5종. Read Korea in Color US$9.99 · Cozy Korea US$6.99 · 쿠우 3종 각 US$4.99.\n      미국·캐나다·EU·영국 세금 자동 처리, 수수료 5%.</p>',
     '      <p>해외 독자용 영문·출력용 PDF 5종. Read Korea in Color US$9.99 · Cozy Korea US$6.99 · 쿠우 3종 각 US$4.99.\n      다섯 권을 한 번에 받는 묶음 <a href="{bundle}" target="_blank" rel="noopener">The COU Panda &amp; Slow Korea Shelf</a> US$19.99(따로 사면 US$31.95).\n      미국·캐나다·EU·영국 세금 자동 처리, 수수료 5%.</p>'.format(bundle=BUNDLE)),
    # 국문 유페이퍼 카드
    ('      <p>국문 전자책(PDF·EPUB). 『아이폰 수리 엔지니어링』 9,900원 · 쿠우 크리스마스 4,900원 ·',
     '      <p>국문 전자책(PDF·EPUB). 『아이폰 수리 엔지니어링』 9,900원 · 쿠우 크리스마스·고양이·강아지 각 4,900원 ·'),
    # 국문 아마존 카드 뒤 KPopAngel 카드
    ('      <p>영문 종이책·전자책. CHOSEOL Kindle $2.99·Paperback $9.99 · iPhone Repair Engineering Kindle $9.99·Paperback $24.99 ·\n      Hanok Mornings Paperback $9.99.</p>\n    </div>\n  </div>',
     '      <p>영문 종이책·전자책. CHOSEOL Kindle $2.99·Paperback $9.99 · iPhone Repair Engineering Kindle $9.99·Paperback $24.99 ·\n      Hanok Mornings Paperback $9.99.</p>\n    </div>\n    <div class="card">\n      <h3><a href="{k}" target="_blank" rel="noopener">KPopAngel 아티스트 프로필</a></h3>\n      <p>곰곰히(GOMGOMHI)를 해외 음악 사이트 KPopAngel에 독립 음악가로 소개한 페이지. 시집 『초설』과 9곡 OST(US$9.99, Gumroad),\n      YouTube·Instagram 공식 링크가 함께 실려 있습니다.</p>\n    </div>\n  </div>'.format(k="https://www.kpopangel.com/independent-musicians/gomgomhi")),
    # 영문 도서 목록 — 고양이·강아지 국문판 판매 중 + 묶음 행
    ('     "US$4.99 on Gumroad and Payhip",\n     \'<a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/en-cou-pets.html">page</a>\' % (G["pets"], PH["pets"])),',
     '     "US$4.99 on Gumroad and Payhip; Korean edition 4,900 KRW on Upaper",\n     \'<a href="%s" target="_blank" rel="noopener">Gumroad</a> · <a href="%s" target="_blank" rel="noopener">Payhip</a> · <a href="/en-cou-pets.html">page</a>\' % (G["pets"], PH["pets"])),\n    ("The COU Panda &amp; Slow Korea Shelf", "Five printable books by COU Panda · 256 pages in five PDFs (Read Korea in Color 110 pp. · First Snow &amp; Winter 31 · K-Wave Christmas 31 · Cats &amp; Dogs 32 · Cozy Korea 52)",\n     "US$19.99 on Payhip (US$31.95 bought separately)",\n     \'<a href="%s" target="_blank" rel="noopener">Payhip bundle</a>\' % BUNDLE),'),
    # 영문 Payhip 상점 카드 + KPopAngel 카드
    ('      <p>Five printable English PDFs: Read Korea in Color US$9.99 · Cozy Korea US$6.99 · three COU workbooks at US$4.99 each.\n      US, Canada, EU and UK tax handled automatically.</p>',
     '      <p>Five printable English PDFs: Read Korea in Color US$9.99 · Cozy Korea US$6.99 · three COU workbooks at US$4.99 each.\n      The five books also come as one bundle, <a href="{bundle}" target="_blank" rel="noopener">The COU Panda &amp; Slow Korea Shelf</a>, for US$19.99 (US$31.95 separately).\n      US, Canada, EU and UK tax handled automatically.</p>'.format(bundle=BUNDLE)),
    ('      <p>Paperbacks and Kindle editions: CHOSEOL Kindle $2.99 · Paperback $9.99 ·\n      iPhone Repair Engineering Kindle $9.99 · Paperback $24.99 · Hanok Mornings Paperback $9.99.</p>\n    </div>\n  </div>',
     '      <p>Paperbacks and Kindle editions: CHOSEOL Kindle $2.99 · Paperback $9.99 ·\n      iPhone Repair Engineering Kindle $9.99 · Paperback $24.99 · Hanok Mornings Paperback $9.99.</p>\n    </div>\n    <div class="card">\n      <h3><a href="{k}" target="_blank" rel="noopener">KPopAngel artist profile</a></h3>\n      <p>GOMGOMHI (곰곰히) is listed as an independent musician on KPopAngel — the poetry collection <em>CHOSEOL: The First Snow</em>,\n      its nine-track OST (US$9.99 on Gumroad) and the official YouTube and Instagram links.</p>\n    </div>\n  </div>'.format(k="https://www.kpopangel.com/independent-musicians/gomgomhi")),
])

rep("_build.py", [
    ('- **Payhip 상점(영문·출력용 PDF 5종)** https://payhip.com/gomgomhimusic — Read Korea in Color(그림사전 컬러링북, 장면 50·낱말 400·110쪽) US$9.99 https://payhip.com/b/b3tyG · Cozy Korea(힐링 동물 컬러링북, 한옥·카페·K-펫 52쪽) US$6.99 https://payhip.com/b/GYONv · K-Wave Christmas Hangul & Coloring(31쪽) US$4.99 https://payhip.com/b/5URGO · Cats & Dogs — Learn Hangul & Color(32쪽) US$4.99 https://payhip.com/b/0ZfSd · First Snow & Winter Hangul & Coloring(31쪽) US$4.99 https://payhip.com/b/5p3z8',
     '- **Payhip 상점(영문·출력용 PDF 5종)** https://payhip.com/gomgomhimusic — Read Korea in Color(그림사전 컬러링북, 장면 50·낱말 400·110쪽) US$9.99 https://payhip.com/b/b3tyG · Cozy Korea(힐링 동물 컬러링북, 한옥·카페·K-펫 52쪽) US$6.99 https://payhip.com/b/GYONv · K-Wave Christmas Hangul & Coloring(31쪽) US$4.99 https://payhip.com/b/5URGO · Cats & Dogs — Learn Hangul & Color(32쪽) US$4.99 https://payhip.com/b/0ZfSd · First Snow & Winter Hangul & Coloring(31쪽) US$4.99 https://payhip.com/b/5p3z8 · **다섯 권 묶음 The COU Panda & Slow Korea Shelf(256쪽, 따로 사면 US$31.95) US$19.99** https://payhip.com/b/pLjWc'),
    ('**무료 3쪽(표지+첫눈·함박눈, 가입 없음)** https://telegra.ph/Free-Korean-Winter-Coloring-Pages---COU-Panda-A4-printable-PDF-12-10 · 국문 소개',
     '**무료 3쪽(표지+첫눈·함박눈, 가입 없음)** https://telegra.ph/Free-Korean-Winter-Coloring-Pages---COU-Panda-A4-printable-PDF-12-10 · **무료 5쪽 샘플 v2** https://files.catbox.moe/sqby0t.pdf · 국문 소개'),
])
print("done")
