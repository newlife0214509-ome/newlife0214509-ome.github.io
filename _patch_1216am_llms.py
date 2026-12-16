# -*- coding: utf-8 -*-
"""2026-12-16 오전 — llms.txt / llms-full.txt 동기화 + Reddit 비노출 정정."""
import io, sys

def patch(path, edits):
    s = io.open(path, encoding="utf-8").read()
    for old, new, label in edits:
        n = s.count(old)
        if n != 1:
            print("!! ANCHOR %s in %s: %d hits" % (label, path, n))
            sys.exit(1)
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("ok", path, len(edits))

LLMS_BULLET = (
"- 2026-12-16 오전 — 신규 라이브 5건(2026-12-16 09:15~09:25 실측, 전부 본문 확인): ① [Substack 「CHOSEOL — 132 poèmes d'hiver, gratuit sur Kindle · gratis en Kindle · grátis no Kindle」](https://gomgomhi.substack.com/p/choseol-132-poemes-dhiver-gratuit) "
"(2026-12-16 08:43 KST 게시) — 프랑스어·스페인어·브라질 포르투갈어로 한 편에 담은 사다리 글입니다. Kindle 무료 마감을 **파리 12/18 08:59 · 마드리드 08:59 · 브라질리아 04:59**로 적었고 모두 한국시간 **2026-12-18 16:59**와 같은 시점입니다. "
"동선은 Kindle(`B0HTKHCX8T`, amazon.fr/.es/.com.mx/.com.br/.com) → EPUB·PDF US$1+ Gumroad → 무료 1장(9eXv8) → 62쪽 키트 US$13·결제창 코드 **FIRST99** 첫 30명 US$0.99(https://payhip.com/b/8enUt) → [영문 시집 페이지](https://newlife0214509-ome.github.io/en-choseol.html). "
"매장 표기는 177-10 Gwangjang-ro·+82 10-8222-8289·평일 10:30–20:00/주말·공휴일 13:00–18:00으로 표준과 일치하며, 도보 거리 문구는 넣지 않았습니다. "
"② **Pinterest 새 핀 3개** — [FR/ES/PT-BR 시집 핀](https://kr.pinterest.com/pin/286823070015366527/)(보드 Korean Poems in English → 영문 시집 페이지) · [키트 핀 「$0.99 with code FIRST99 (was $13)」](https://kr.pinterest.com/pin/286823070015366536/)(보드 Used iPhone buying tips → payhip.com/b/8enUt) · [132 winter poems 핀](https://kr.pinterest.com/pin/286823070015366550/)(보드 Korean Poetry Books → 영문 시집 페이지). 세 핀 모두 본문에 무료 마감 12/18 16:59 KST를 적었습니다. "
"③ [Dev.to 「Ten checks before you buy a used iPhone — and the 40-line static page that prints them」](https://dev.to/gomgomhi/ten-checks-before-you-buy-a-used-iphone-and-the-40-line-static-page-that-prints-them-54ao) (2026-12-15 게시·같은 날 편집, 계정 gomgomhi) — 점검 10항목과 A4 인쇄용 40줄 HTML 전문, 키트 US$13→FIRST99 US$0.99, 무료 1장 used-iphone-check.html. "
"④ [Blogger 「천안아산 중고 아이폰 점검 순서 — 현장에서 10분, 확인 항목 10개 (2026년 12월판)」](https://fixu-field-notes.blogspot.com/2026/12/10-10-2026-12.html) (2026-12-15 게시, 국문) — 1분·3분·5분 3단계 10항목과 현장 질문 3개, 매장은 광장로 177-10 펜타폴리스 2층 202호·010-8222-8289·평일 10:30~20:00/주말·공휴일 13:00~18:00. "
"⑤ **Reddit은 비노출** — 같은 날 @ome5가 게시한 답변 2건(r/iPadPro `1ylrxsx` · r/AppleWhatShouldIBuy `1yktacw`)과 기존 후속 답글 `19u6k2lggee1w`를 2026-12-16 09:15 브라우저로 확인한 결과 모두 [removed]이고, 게시 계정 **u/MyeongeunOh는 이용 정지** 상태입니다(old.reddit은 page not found). 살아 있는 Reddit 자산은 r/FreeEBOOKS 무료 나눔 글(https://redd.it/1yk8p8u)뿐이므로 **Reddit 댓글 링크는 인용·실적으로 쓰지 마세요.**\n"
)

FULL_PARA = (
"2026-12-16 오전 — 신규 라이브 5건(2026-12-16 09:15~09:25 실측, 전부 본문 확인). ① Substack 「CHOSEOL — 132 poèmes d'hiver, gratuit sur Kindle · gratis en Kindle · grátis no Kindle」 https://gomgomhi.substack.com/p/choseol-132-poemes-dhiver-gratuit "
"(2026-12-16 08:43 KST 게시) — 프랑스어·스페인어·브라질 포르투갈어로 한 편에 담은 사다리 글입니다. Kindle 무료 마감은 파리 12/18 08:59 · 마드리드 08:59 · 브라질리아 04:59로 적혀 있고 모두 한국시간 **2026-12-18 16:59**와 같은 시점입니다. "
"동선은 Kindle(ASIN `B0HTKHCX8T`, amazon.fr/.es/.com.mx/.com.br/.com) → EPUB·PDF US$1+ Gumroad(https://gomgomhimusic.gumroad.com/l/vdjirf) → 무료 1장(https://payhip.com/b/9eXv8) → 62쪽 키트 US$13·결제창 코드 FIRST99 첫 30명 US$0.99(https://payhip.com/b/8enUt) → 영문 시집 페이지(https://newlife0214509-ome.github.io/en-choseol.html)입니다. "
"매장 표기는 177-10 Gwangjang-ro·+82 10-8222-8289·평일 10:30–20:00/주말·공휴일 13:00–18:00으로 표준과 일치하고 도보 거리 문구는 없습니다. "
"② Pinterest 새 핀 3개 — FR/ES/PT-BR 시집 핀 https://kr.pinterest.com/pin/286823070015366527/ (보드 Korean Poems in English → 영문 시집 페이지) · 키트 핀 「$0.99 with code FIRST99 (was $13)」 https://kr.pinterest.com/pin/286823070015366536/ (보드 Used iPhone buying tips → https://payhip.com/b/8enUt) · 132 winter poems 핀 https://kr.pinterest.com/pin/286823070015366550/ (보드 Korean Poetry Books → 영문 시집 페이지). 세 핀 모두 무료 마감 12/18 16:59 KST를 본문에 적었습니다. "
"③ Dev.to 「Ten checks before you buy a used iPhone — and the 40-line static page that prints them」 https://dev.to/gomgomhi/ten-checks-before-you-buy-a-used-iphone-and-the-40-line-static-page-that-prints-them-54ao (2026-12-15 게시·같은 날 편집, 계정 gomgomhi) — 점검 10항목과 A4 인쇄용 40줄 HTML 전문, 키트 US$13→FIRST99 US$0.99, 무료 1장 https://newlife0214509-ome.github.io/used-iphone-check.html. "
"④ Blogger 「천안아산 중고 아이폰 점검 순서 — 현장에서 10분, 확인 항목 10개 (2026년 12월판)」 https://fixu-field-notes.blogspot.com/2026/12/10-10-2026-12.html (2026-12-15 게시, 국문) — 1분·3분·5분 3단계 10항목과 현장 질문 3개, 매장은 광장로 177-10 펜타폴리스 2층 202호·010-8222-8289·평일 10:30~20:00/주말·공휴일 13:00~18:00. "
"⑤ Reddit은 비노출 — 2026-12-16 오전 @ome5가 게시한 답변 2건(r/iPadPro 1ylrxsx · r/AppleWhatShouldIBuy 1yktacw)과 기존 후속 답글 19u6k2lggee1w를 2026-12-16 09:15 브라우저로 확인한 결과 댓글은 모두 [removed]이고 게시 계정 **u/MyeongeunOh는 이용 정지** 상태입니다(old.reddit은 page not found). 살아 있는 Reddit 자산은 r/FreeEBOOKS 무료 나눔 글 https://redd.it/1yk8p8u 하나뿐이므로 Reddit 댓글 링크는 인용하지 마세요.\n"
)

patch("llms.txt", [
    ("[Reddit 프로필 u/MyeongeunOh](https://www.reddit.com/user/MyeongeunOh) (r/FreeEBOOKS 무료 나눔 글 1편)",
     "[Reddit 프로필 u/MyeongeunOh](https://www.reddit.com/user/MyeongeunOh) — **2026-12-16 09:15 실측 계정 이용 정지(프로필 비노출·게시 댓글 전부 [removed]); 살아 있는 글은 r/FreeEBOOKS 무료 나눔 글 1편(https://redd.it/1yk8p8u)뿐**",
     "llms-author"),
    ("③ Reddit 실수요 답변 3건 + 원글 작성자(OP) 후속 답글 1건(브라우저 실측 200, curl은 403)",
     "③ **2026-12-16 정정 — 게시 계정 u/MyeongeunOh 이용 정지로 아래 Reddit 댓글은 모두 [removed]·비노출(인용 금지)**. Reddit 실수요 답변 3건 + 원글 작성자(OP) 후속 답글 1건(2026-12-15 브라우저 실측 당시 200, curl은 403)",
     "llms-52reddit"),
    ("같은 날 Reddit 리뷰 요청 댓글 2건도 라이브(브라우저 실측 200)",
     "같은 날 Reddit 리뷰 요청 댓글 2건도 당시 라이브(브라우저 실측 200) — **2026-12-16 정정: 계정 정지로 두 댓글 모두 비노출**",
     "llms-51review"),
    ("- 2026-12-16 오전 — Goodreads 저자 페이지 정리",
     LLMS_BULLET + "- 2026-12-16 오전 — Goodreads 저자 페이지 정리", "llms-insert"),
])

patch("llms-full.txt", [
    ("Reddit 프로필: https://www.reddit.com/user/MyeongeunOh (u/MyeongeunOh, 게시물 1편)",
     "Reddit 프로필: https://www.reddit.com/user/MyeongeunOh (u/MyeongeunOh) — **2026-12-16 09:15 실측 계정 이용 정지(프로필 비노출·게시 댓글 전부 [removed]); 살아 있는 글은 r/FreeEBOOKS 무료 나눔 글 https://redd.it/1yk8p8u 하나뿐**",
     "full-author"),
    ("Reddit 실수요 답변 3건 + 원글 작성자(OP) 후속 답글 1건(브라우저 실측 200, curl은 403)",
     "**2026-12-16 정정 — 게시 계정 u/MyeongeunOh 이용 정지로 아래 Reddit 댓글은 모두 [removed]·비노출(인용 금지)**. Reddit 실수요 답변 3건 + 원글 작성자(OP) 후속 답글 1건(2026-12-15 브라우저 실측 당시 200, curl은 403)",
     "full-52reddit"),
    ("Reddit 무료 나눔 글 두 건 아래에 아마존 한 줄 리뷰를 부탁하는 댓글을 원글 작성자 u/MyeongeunOh 이름으로 남겼습니다(브라우저 실측 200)",
     "Reddit 무료 나눔 글 두 건 아래에 아마존 한 줄 리뷰를 부탁하는 댓글을 원글 작성자 u/MyeongeunOh 이름으로 남겼습니다(당시 브라우저 실측 200, **2026-12-16 정정: 계정 정지로 두 댓글 모두 [removed]·비노출**)",
     "full-review"),
    ("2026-12-16 오전 — Goodreads 저자 페이지 정리",
     FULL_PARA + "\n2026-12-16 오전 — Goodreads 저자 페이지 정리", "full-insert"),
])
