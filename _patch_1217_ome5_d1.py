# -*- coding: utf-8 -*-
"""2026-12-17 09:00 — @ome5 D-1(무료 마감 하루 전) 8건 검증·동기화 + 영문 5차 종이책 라이브."""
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

# ---------------------------------------------------------------- channels.html
ROWS = (
'<tr><td>Mastodon 2건 — FR · JA (API 실측 200 · 2026-12-17 07:53:59 / 07:54:51 KST) — '
'<a href="https://mastodon.social/@gomgomhi/117798446030753727" target="_blank" rel="noopener">FR 「CHOSEOL : The First Snow — 132 poèmes bilingues coréen–anglais」</a> · '
'<a href="https://mastodon.social/@gomgomhi/117798449404705161" target="_blank" rel="noopener">JA 「『初雪 — CHOSEOL: The First Snow』韓国語と英語のバイリンガル詩集」</a></td>'
'<td>@ome5 D-1 라운드. 두 글 모두 <b>public · 좋아요 0 · 부스트 0 · 답글 0</b>(mastodon.social API 실측). 본문: Kindle 무료 마감 <b>12/17 23:59 PT = 12/18 16:59 KST</b>'
'(JA판은 「日本時間 12/18 16:59」)·이번 주 26명·Kindle 「Asian Poetry」 1위·무료 6편 샘플(<span class="mono">gomgomhimusic.gumroad.com/l/choseol-six-poems-free</span>) → Kindle(<span class="mono">B0HTKHCX8T</span>) '
'·18일부터 US$2.99·아마존 한 줄 리뷰 요청. 해시태그 FR 4개(#Poésie 등)·JA 3개. '
'⚠ 「26명」은 KDP 무료 유닛 26건 기준이고 <b>지은이 본인 계정 1건이 포함</b>돼 외부 독자는 최대 25명입니다</td></tr>\n'
'<tr><td><a href="https://gomgomhi.substack.com/p/last-day-26-readers-took-choseol" target="_blank" rel="noopener">Substack — 「Last day: 26 readers took CHOSEOL home — #1 in Asian Poetry on Kindle」</a></td>'
'<td>2026-12-17 <b>07:57:20 KST</b> 게시(발행시각 <span class="mono">2026-12-16T22:57:20Z</span> · curl 실측 200). 본문은 <b>79단어·링크 0개</b> — '
'26명(미국 20, 브라질·독일 등 각 1)·#1 Asian Poetry·마감 12/17 23:59 PT(12/18 4:59 pm KST)·18일부터 $2.99·페이퍼백 $8.99만 적었고 아마존·Gumroad 링크가 없습니다. '
'읽는 사람이 바로 갈 동선이 없어 전환용으로는 약한 글입니다(링크 추가는 Substack 로그인이 필요해 이번 회차 미실행)</td></tr>\n'
'<tr><td><a href="https://www.tumblr.com/gomgomhipoems/836199816085323776/" target="_blank" rel="noopener">Tumblr — ES 「último día gratis: 26 lectores ya descargaron CHOSEOL — nº 1 en Asian Poetry」</a></td>'
'<td>2026-12-17 <b>08:04:47 KST</b> 게시(타임스탬프 1797462287 · curl 200 · gomgomhipoems). 스페인어 본문: 132 poemas bilingües · 마감 17 dic 23:59 PT(18 dic 16:59 KST) · 26 lectores · nº 1 Asian Poetry · '
'무료 6편 샘플(Gumroad) · Kindle <span class="mono">B0HTKHCX8T</span> · 중고폰 키트 <span class="mono">payhip.com/b/8enUt</span>(코드 FIRST99 US$0.99)·무료 체크리스트 <span class="mono">9eXv8</span> · '
'매장 표기(광장로 177-10 · 010-8222-8289) 표준 일치 · 태그 #poesía coreana #kindle gratis #poesía #초설</td></tr>\n'
'<tr><td><a href="https://fixu-field-notes.blogspot.com/2026/12/last-free-day-26-readers-took-choseol.html" target="_blank" rel="noopener">Blogger — 「Last free day: 26 readers took CHOSEOL home — #1 in Asian Poetry on Kindle」</a></td>'
'<td>2026-12-17 <b>08:09:34 KST</b> 게시(Blogger JSON 피드 <span class="mono">feeds/posts/default</span> 실측 — 글 페이지 직접 curl은 Google <b>429 봇 차단</b>). 영문 본문: 26명(미국 20…)·#1 Asian Poetry·'
'마감 12/17 23:59 PT = 12/18 4:59 pm KST·18일부터 $2.99·페이퍼백 $8.99·무료 6편 샘플·Kindle·중고폰 키트 <span class="mono">8enUt</span>/<span class="mono">9eXv8</span> 주소를 <b>평문으로</b> 실었습니다(앵커 태그 0개)</td></tr>\n'
'<tr><td>Pinterest 2핀 — 실측 200 · 2026-12-17 08:12 KST — '
'<a href="https://kr.pinterest.com/pin/286823070015388485/" target="_blank" rel="noopener">핀 286823070015388485 (CHOSEOL → Amazon)</a> · '
'<a href="https://kr.pinterest.com/pin/286823070015388518/" target="_blank" rel="noopener">핀 286823070015388518 (Field Kit → Payhip 8enUt)</a></td>'
'<td>보드 「Korean Poems in English」의 CHOSEOL 핀 — 「Last day: 132 Korean–English poems free on Kindle — #1 in Asian Poetry」·연결지 <span class="mono">amazon.com/dp/B0HTKHCX8T</span>·본문에 26명·마감·6편 샘플·게시 <b>08:12:46 KST</b>. '
'보드 「Used iPhone buying tips」의 핀 — 「Used iPhone Field Kit — 62 pages, $0.99 with code FIRST99 (was $13)」·연결지 <span class="mono">payhip.com/b/8enUt</span> (CHOSEOL 글이 아니라 62쪽 필드킷 크로스셀 핀). '
'⛔ <b>@ome5가 넘긴 <span class="mono">/pin/e1_AfqPSh…/</span> 주소 2개는 죽은 링크</b>입니다 — Pinterest가 로그아웃 피드에 주는 <span class="mono">e1_</span> 토큰은 실제 핀 ID가 아니라 '
'<span class="mono">/pin/e1_…/</span>가 열리지 않고(<span class="mono">PinNotFound</span> → 홈 리다이렉트), curl 200은 내용 없는 껍데기이며 <b>없는 ID로도 200</b>이 옵니다. 그래서 위 <b>숫자 ID 주소</b>로 실었습니다</td></tr>\n'
'<tr><td><a href="https://odysee.com/@gomgomhi:5/ultimo-dia-choseol-gratis-kindle-26-leitores" target="_blank" rel="noopener">Odysee — PT-BR 「último dia: CHOSEOL está grátis na Kindle — 26 leitores e nº 1 em Asian Poetry」</a></td>'
'<td>2026-12-17 <b>08:20:14 KST</b> 게시(LBRY resolve 실측 — 채널 <span class="mono">@gomgomhi:5</span> · claim <span class="mono">7a17283a…</span> · 확인 15블록 · curl 200). '
'⚠ <b>본문(설명)이 비어 있고 링크도 없습니다</b> — 제목과 태그(korean poetry·poetry·free kindle book·first snow·korean literature)만 있어 클릭 동선이 없는 글입니다</td></tr>\n'
'<tr><td>『CHOSEOL』 영문 <b>5차 종이책 라이브</b> — <a href="https://www.amazon.com/dp/B0HV2M4N6R" target="_blank" rel="noopener">B0HV2M4N6R</a> (2026-12-17 07:58 KST)</td>'
'<td>KDP 메일 <b>2026-12-16 22:58:45 UTC = 12-17 07:58:45 KST</b> 「Your paperback, &ldquo;CHOSEOL: The First Snow,&rdquo; is published … <b>your changes are now live</b>」(fulab@naver.com 수신함 실측). '
'아마존 상품 페이지 현재 <b>Print length 178 pages · In Stock · ISBN 979-8-14872-663-0</b> — 교체본 178쪽이 게시됐습니다. '
'다만 상품 설명·A+ 모듈 두 곳에 아직 「172 pages」가 남아 있습니다(KDP 안내: 설명 24~48시간·Book Details 최대 72시간 반영)</td></tr>\n'
)

patch("channels.html", [("<h2>소설 채널</h2>", ROWS + "<h2>소설 채널</h2>", "social-rows")])

# ---------------------------------------------------------------- llms.txt (지금 무료)
FREE_BULLET = (
'- **2026-12-17 09:00 실측(무료 마감 D-1)** — KDP 무료 누적 **26건**(미국 20 · 캐나다·영국·브라질·독일·이탈리아·네덜란드 각 1, **지은이 본인 1건 포함 → 외부 독자 최대 25명**)·유료 0·리뷰 0·'
'Kindle 스토어 **#1 in Asian Poetry**(#2 Poetry About Death · #3 Contemporary Poetry · 무료 스토어 #5,869) · 아마존 Kindle **US$0.00** 진행 중. '
'**영문 5차 종이책**(B0HV2M4N6R)은 2026-12-17 07:58 KST KDP 「your changes are now live」 메일과 함께 **178 pages · In Stock**(ISBN 979-8-14872-663-0)으로 게시됐습니다. '
'무료는 **2026-12-18 16:59 KST**까지, 그 뒤 Kindle US$2.99.\n'
)

patch("llms.txt", [(
    "- 소개와 시 3편 전문: https://newlife0214509-ome.github.io/en-choseol.html",
    FREE_BULLET + "- 소개와 시 3편 전문: https://newlife0214509-ome.github.io/en-choseol.html",
    "free-section"
)])

# ---------------------------------------------------------------- llms.txt (news bullet)
NEWS_BULLET = (
"- 2026-12-17 09:00 — **@ome5 D-1(무료 마감 하루 전) 8건 검증·동기화**. "
"① Mastodon FR https://mastodon.social/@gomgomhi/117798446030753727 (07:53:59 KST) · JA https://mastodon.social/@gomgomhi/117798449404705161 (07:54:51) — public, 반응 0, 본문에 26명·#1 Asian Poetry·마감 12/18 16:59 KST·6편 샘플·Kindle. "
"② Substack https://gomgomhi.substack.com/p/last-day-26-readers-took-choseol (07:57:20) — 본문 79단어·**링크 0개**(아마존·Gumroad 주소 없음). "
"③ Tumblr ES https://www.tumblr.com/gomgomhipoems/836199816085323776/ (08:04:47) — 스페인어 본문, Gumroad·Kindle·Payhip 8enUt/9eXv8·매장 표기 포함. "
"④ Blogger EN https://fixu-field-notes.blogspot.com/2026/12/last-free-day-26-readers-took-choseol.html (08:09:34, Blogger JSON 피드로 확인; 페이지 직접 curl은 429 봇 차단) — 링크 태그 없이 평문 주소. "
"⑤ Pinterest 두 핀 — **실제로 열리는 주소**는 https://kr.pinterest.com/pin/286823070015388485/ (CHOSEOL → amazon B0HTKHCX8T, 08:12:46) 와 https://kr.pinterest.com/pin/286823070015388518/ (62쪽 필드킷 → payhip 8enUt). "
"@ome5가 넘긴 `/pin/e1_AfqPSh…/` 주소는 Pinterest가 로그아웃 피드에 주는 임시 토큰이라 **열리지 않습니다**(PinNotFound → 홈 리다이렉트, curl 200은 껍데기) — 인용·링크에 쓰지 마세요. "
"⑥ Odysee PT-BR https://odysee.com/@gomgomhi:5/ultimo-dia-choseol-gratis-kindle-26-leitores (08:20:14) — 설명(본문)이 비어 제목·태그만. "
"⑦ **영문 5차 종이책 라이브** — KDP 메일 2026-12-17 07:58:45 KST 「your changes are now live」, 아마존 B0HV2M4N6R 현재 **178 pages · In Stock · ISBN 979-8-14872-663-0**. "
"⑧ 숫자 주의: 「26명/26 readers」는 KDP 무료 유닛 26건이며 **지은이 본인 1건 포함 → 외부 독자 최대 25명**입니다.\n"
)

patch("llms.txt", [(
    "- 2026-12-17 08:30 — **유료 전환 실행 세트",
    NEWS_BULLET + "- 2026-12-17 08:30 — **유료 전환 실행 세트",
    "news-bullet"
)])

# ---------------------------------------------------------------- llms-full.txt
FULL_PARA = (
"2026-12-17 09:00 — @ome5가 넘긴 D-1(무료 마감 하루 전) 8건을 이쪽에서 검증했습니다. "
"① Mastodon FR https://mastodon.social/@gomgomhi/117798446030753727 — 2026-12-17 07:53:59 KST, public, 좋아요·부스트·답글 0(mastodon.social API). "
"② Mastodon JA https://mastodon.social/@gomgomhi/117798449404705161 — 07:54:51 KST, 같은 내용(일본어판). 두 글 모두 Kindle 마감을 12/17 23:59 PT(=12/18 16:59 KST, JA 표기 「日本時間 12/18 16:59」)로 적고 26명·#1 Asian Poetry·무료 6편 샘플·Kindle·18일부터 $2.99를 안내합니다. "
"③ Substack https://gomgomhi.substack.com/p/last-day-26-readers-took-choseol — 07:57:20 KST 게시, 본문 79단어에 링크가 하나도 없습니다(아마존·Gumroad 주소 없음). "
"④ Tumblr ES https://www.tumblr.com/gomgomhipoems/836199816085323776/ — 08:04:47 KST, 스페인어 본문에 Gumroad 샘플·Kindle B0HTKHCX8T·중고폰 키트 payhip.com/b/8enUt(FIRST99 US$0.99)·무료 체크리스트 9eXv8·매장 표기(광장로 177-10·010-8222-8289)를 담았습니다. "
"⑤ Blogger EN https://fixu-field-notes.blogspot.com/2026/12/last-free-day-26-readers-took-choseol.html — 08:09:34 KST(Blogger JSON 피드로 확인, 페이지 직접 curl은 Google 429). 본문에 주소가 평문으로만 들어가 있습니다. "
"⑥ Pinterest — 넘겨받은 /pin/e1_AfqPSh…/ 주소 2개는 **죽은 링크**입니다. Pinterest는 로그아웃 피드에 실제 핀 ID 대신 e1_ 토큰을 주고 /pin/e1_…/는 PinNotFound로 홈에 리다이렉트되며, curl 200은 내용 없는 껍데기(없는 ID도 200)입니다. "
"프로필(muendeuno=@myeongeuno)에서 실제 핀을 찾아 확인했습니다 — https://kr.pinterest.com/pin/286823070015388485/ (보드 Korean Poems in English, 「Last day: 132 Korean–English poems free on Kindle — #1 in Asian Poetry」, 연결지 amazon.com/dp/B0HTKHCX8T, 08:12:46 KST) · "
"https://kr.pinterest.com/pin/286823070015388518/ (보드 Used iPhone buying tips, 「Used iPhone Field Kit — 62 pages, $0.99 with code FIRST99 (was $13)」, 연결지 payhip.com/b/8enUt — CHOSEOL 글이 아니라 필드킷 크로스셀 핀). "
"⑦ Odysee PT-BR https://odysee.com/@gomgomhi:5/ultimo-dia-choseol-gratis-kindle-26-leitores — 08:20:14 KST(LBRY resolve, claim 7a17283a…, 확인 15블록). 설명(본문)이 비어 있고 링크가 없어 제목·태그만 있는 글입니다. "
"⑧ **영문 5차 종이책이 게시됐습니다** — KDP 메일 2026-12-16 22:58:45 UTC(=12-17 07:58:45 KST) 「Your paperback, “CHOSEOL: The First Snow,” is published … your changes are now live」, 아마존 B0HV2M4N6R 현재 Print length 178 pages·In Stock·ISBN 979-8-14872-663-0. "
"상품 설명과 A+ 모듈에는 아직 「172 pages」가 남아 있습니다(설명 24~48시간·Book Details 최대 72시간 반영). "
"숫자 주의: 8건 글의 「26 readers」는 KDP 무료 유닛 26건(미국 20, 캐나다·영국·브라질·독일·이탈리아·네덜란드 각 1)이며 지은이 본인 1건이 포함돼 외부 독자는 최대 25명입니다. Kindle 무료는 2026-12-18 16:59 KST까지이고 그 뒤 US$2.99입니다.\n\n"
)

patch("llms-full.txt", [
    ("2026-12-16 22:45 — IndieFiction 3권이 정식 승인·Live 상태입니다", FULL_PARA + "2026-12-16 22:45 — IndieFiction 3권이 정식 승인·Live 상태입니다", "dated-para"),
    ("마지막 갱신: 2026-12-14", "마지막 갱신: 2026-12-17", "last-updated"),
])
