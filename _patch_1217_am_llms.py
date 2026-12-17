# -*- coding: utf-8 -*-
"""2026-12-17 10:xx — llms.txt / llms-full.txt에 D-1 해외 채널 3곳 · 랜딩페이지 전환율 보완 기록."""
import io, sys

def patch(path, edits):
    s = io.open(path, encoding="utf-8").read()
    for old, new, label, n in edits:
        c = s.count(old)
        if c != n:
            print("!! ANCHOR %s in %s: %d hits (want %d)" % (label, path, c, n)); sys.exit(1)
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("ok", path, len(edits))

NEWS = (
"- 2026-12-17 10:xx — **D-1 해외 채널 3곳(Telegraph DE · Rentry ES · dpaste PT-BR) 실측 + en-choseol.html 랜딩페이지 전환율 보완**. "
"① **Telegraph 독일어** https://telegra.ph/CHOSEOL-The-First-Snow--132-Gedichte-aus-Korea-noch-einen-Tag-kostenlos-bei-Kindle-12-17 "
"(이쪽 비로그인 curl 200 · 11,412B) — 「Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST)」 3회 · B0HTKHCX8T · 독일 12월 18일 08:59. "
"② **Rentry 스페인어** https://rentry.co/choseol-free-kindle-es (200 · 15,149B · 편집코드 `choseol1217`) — 종료 표기 4회 · CET 08:59 · CDMX 01:59 · 178쪽 9회. "
"③ **dpaste 포르투갈어(PT-BR)** https://dpaste.com/D2B3W23NC (200 · 17,289B · 365일 보관) — 종료 표기 2회 · 브라질리아 04:59. "
"세 글 모두 영문 단독판(한국어로 쓴 것을 영어로 옮긴 책) 표기 · Kindle 무료 중 → US$2.99. "
"④ **전환율 보완** — dev.to 첫 독자 댓글(Abdullah Naseer: 「266조회에 결제 시작 0 = 랜딩이 시작할 이유를 못 줬다 · 리뷰 요청은 책 마지막 장에」)을 반영해, "
"무료 배너 바로 아래에 **「Read right here」 섹션 — 5차 최종본 대표 시 2편 「First Snow」(첫눈) · 「Letting Go」(놓아주는 것) 전문**과 "
"「Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST) — Free on Kindle ($2.99 after)」 CTA를 넣었습니다. "
"기존 시 3편(「Snow」·「Cat Star」·「The Grammar of Love」)과 인용구·FAQ 인용도 **5차 최종본(choseol-en.md) 본문과 대조해 교체**(「Snow」 Unbeknownst to anyone → Unseen by anyone 등) — 페이지에 전문이 실린 시는 모두 5편. "
"⑤ en-choseol.html 오기 점검: `bilingual` · `Two languages` · `$4.99` · `#CHOSEUL` **0회**(FAQ 질문은 「Is the book written in Korean or in English?」로 정리).\n"
)

patch("llms.txt", [
    ("- 소개와 시 3편 전문: https://newlife0214509-ome.github.io/en-choseol.html",
     "- 소개와 시 5편 전문(맨 위에 「First Snow」·「Letting Go」 바로 읽기): https://newlife0214509-ome.github.io/en-choseol.html",
     "free-5-poems", 1),
    ("- 2026-12-17 10:xx — **@ome5 54회차 신규 채널 2곳 검증·동기화**.",
     NEWS + "- 2026-12-17 10:xx — **@ome5 54회차 신규 채널 2곳 검증·동기화**.",
     "news-d1-landing", 1),
    ("the collection's signature line is “Snow does not fall on us. We fall into it.”",
     "the collection's signature line is “We are the ones who fall into snow.”",
     "signature-line", 1),
])

FULL = (
"2026-12-17 10:xx — D-1 해외 채널 3곳(Telegraph DE · Rentry ES · dpaste PT-BR)을 이쪽에서 비로그인 curl로 실측하고, en-choseol.html 랜딩페이지의 전환율을 보완했습니다. "
"① **Telegraph 독일어** https://telegra.ph/CHOSEOL-The-First-Snow--132-Gedichte-aus-Korea-noch-einen-Tag-kostenlos-bei-Kindle-12-17 — 200 · 11,412B · 종료 표기「Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST)」 3회 · B0HTKHCX8T · 독일 12월 18일 08:59. "
"② **Rentry 스페인어** https://rentry.co/choseol-free-kindle-es — 200 · 15,149B · 편집코드 choseol1217 · 종료 표기 4회 · CET 08:59 · CDMX 01:59 · 178쪽 9회. "
"③ **dpaste 포르투갈어** https://dpaste.com/D2B3W23NC — 200 · 17,289B · 365일 보관 · 종료 표기 2회 · 브라질리아 04:59. "
"세 글 모두 영문 단독판 표기(한국어로 쓴 것을 영어로 옮긴 책)이며 Kindle 무료 중 → US$2.99, 페이퍼백 178쪽 US$8.99, 6편 무료 PDF·EPUB+PDF $1+를 안내합니다. "
"④ **en-choseol.html 전환율 보완** — dev.to 첫 독자 댓글(Abdullah Naseer: 「266조회에 결제 시작 0은 트래픽이 아니라 랜딩페이지가 시작할 이유를 못 준 것, 리뷰 요청은 책 마지막 장에서」)을 반영해, 무료 배너 바로 아래에 「Read right here」 섹션으로 5차 최종본의 대표 시 2편 「First Snow」(첫눈, Part I) · 「Letting Go」(놓아주는 것, Part I) 전문과 「Ends Dec 17, 11:59 PM PT (Dec 18, 16:59 KST) — Free on Kindle ($2.99 after)」 CTA를 넣었습니다. "
"기존 3편(「Snow」·「Cat Star」·「The Grammar of Love」) 본문과 one-line 인용구·FAQ 인용은 5차 최종본(choseol-en.md)과 한 줄씩 대조해 교체했고(「Snow」 첫 행 Unbeknownst to anyone → Unseen by anyone, 「The Grammar of Love」 Not a conjunction—it joins without touch. 등), 지금 페이지에 전문이 실린 시는 모두 5편입니다. "
"⑤ en-choseol.html 오기 점검: bilingual · Two languages · $4.99 · #CHOSEUL 0회(FAQ 질문을 「Is the book written in Korean or in English?」로 바꾸고, 슬러그에 bilingual이 있던 외부 SubmitPR 보도자료 링크는 서비스 홈페이지만 남겼습니다).\n\n"
)

patch("llms-full.txt", [
    ("- 소개와 시 3편 전문: https://newlife0214509-ome.github.io/en-choseol.html",
     "- 소개와 시 5편 전문(맨 위에 「First Snow」·「Letting Go」 바로 읽기): https://newlife0214509-ome.github.io/en-choseol.html",
     "free-5-poems", 1),
    ("2026-12-17 10:xx — @ome5의 54회차(09:30) 보고 가운데 신규 라이브 2곳을 이쪽에서 직접 검증하고",
     FULL + "2026-12-17 10:xx — @ome5의 54회차(09:30) 보고 가운데 신규 라이브 2곳을 이쪽에서 직접 검증하고",
     "full-para", 1),
    ("영문 시 3편 전문 공개",
     "영문 시 5편 전문 공개(맨 위 바로 읽기 2편 + 아래 3편)",
     "full-3-to-5", 1),
])
