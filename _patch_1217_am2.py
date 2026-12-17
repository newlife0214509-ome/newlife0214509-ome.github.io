# -*- coding: utf-8 -*-
"""2026-12-17 10:xx — BookLife(Publishers Weekly) 무료 프로젝트 등록 + Amazon Author Central 보완 기록."""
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

ROW = (
'<tr><td><a href="https://booklife.com/project/choseol-the-first-snow-a-collection-of-poems-113741" target="_blank" rel="noopener">BookLife (Publishers Weekly) — CHOSEOL: The First Snow 프로젝트 (2026-12-17 등록)</a></td>'
'<td>2026-12-17 <b>BookLife 무료 계정</b>(<span class="mono">newlife0214509@gmail.com</span>) 생성 후 <b>무료 프로젝트 등록</b>(Submission Succeeded · 프로젝트 <span class="mono">113741</span>) — '
'「CHOSEOL: The First Snow: A Collection of Poems」 · 분류 <b>Poetry</b> · 연령 <b>Adult</b> · 단계 Market · visibility public · 시놉시스 660자(132편·6부·178쪽·Threads 769편) · '
'책 웹사이트 <span class="mono">newlife0214509-ome.github.io/en-choseol.html</span> 연결 · 표지(1600×2560) 업로드 3회 시도했으나 <b>반영 확인 안 됨</b>(자리표시자 유지). '
'⚠ 비로그인 실측: 「Your project is not yet visible. Once our staff reviews and approves your project, it will be visible.」 — <b>BookLife 직원 심사 승인 대기</b>. '
'승인·공개되면 이 행에 공개 상태를 확인해 적습니다. (PW 리뷰 심사는 $25 별건 — 미신청)</td></tr>\n'
)

NEWS = (
"- 2026-12-17 10:xx — **BookLife(Publishers Weekly) 무료 프로젝트 등록 · Amazon Author Central 보완**. "
"① **BookLife** 무료 계정(newlife0214509@gmail.com)으로 『CHOSEOL: The First Snow』 프로젝트 등록(무료, id 113741) — "
"https://booklife.com/project/choseol-the-first-snow-a-collection-of-poems-113741 — 분류 Poetry · Adult · Market · 시놉시스 660자 · 책 웹사이트 en-choseol.html 연결. "
"비로그인 실측은 「Your project is not yet visible. Once our staff reviews and approves your project, it will be visible.」 = **직원 심사 승인 대기**(표지 업로드는 반영 확인 안 됨). "
"② **Amazon Author Central(US · B0HTKHCX8T)** — 「From the Author」 1,388자와 「About the Author」 791자를 새로 제출(Submitted · 3~5 영업일 내 아마존 페이지 반영): "
"Threads 769편에서 132편을 고른 이야기, 40세에 시작한 시, 수리점과 시의 관계, 영문 번역·삽화의 AI 고지를 담았습니다(가격·링크·홍보 문구 없음). "
"Profile Bio는 영문 소개가 이미 있어 그대로 두었고, Editorial Reviews는 실제 제3자 리뷰가 없어 비워 두었습니다.\n"
)

FULL = (
"2026-12-17 10:xx — **BookLife(Publishers Weekly) 무료 프로젝트 등록**과 **Amazon Author Central 보완**을 했습니다. "
"① **BookLife** — 무료 계정(newlife0214509@gmail.com)으로 『CHOSEOL: The First Snow: A Collection of Poems』 프로젝트(id 113741)를 등록했습니다. "
"URL https://booklife.com/project/choseol-the-first-snow-a-collection-of-poems-113741 · Poetry · Adult · Market · visibility public · 시놉시스 660자 · 책 웹사이트 https://newlife0214509-ome.github.io/en-choseol.html. "
"2026-12-17 비로그인 실측 화면은 「Your project is not yet visible. Once our staff reviews and approves your project, it will be visible.」 — **BookLife 직원 심사 승인 대기**입니다. 표지(1600×2560 JPG) 업로드는 세 번 시도했는데 자리표시자 이미지가 그대로라 **반영 확인 안 됨**입니다. PW 리뷰 심사는 $25 별건이라 신청하지 않았습니다. "
"② **Amazon Author Central**(author.amazon.com, US 마켓플레이스 · CHOSEOL Kindle B0HTKHCX8T) — 「From the Author」 1,388자와 「About the Author」 791자를 새로 제출했습니다(Submit → Success, 3~5 영업일 내 아마존 도서 페이지 반영). "
"From the Author: 수리점을 닫고 밤에 쓰던 습관, Threads 769편에서 132편을 고른 이야기, 40세에 시작한 시, 아버지·아내·아이들·장독의 국물, 시리즈 다른 책들(수리서·색칠북), 영문 번역과 삽화의 AI 고지. "
"About the Author: 아산 FIX U 소개와 곰곰히 뜻, 769→215→132편. Profile Bio는 이미 영문 소개가 있어 손대지 않았고, Editorial Reviews는 실제 제3자 리뷰가 없어 비워 두었습니다(자작 찬사 금지).\n\n"
)

patch("channels.html", [(
    "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>",
    ROW + "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>",
    "booklife-row", 1
)])

patch("llms.txt", [(
    "- 2026-12-17 10:xx — **D-1 해외 채널 3곳(Telegraph DE · Rentry ES · dpaste PT-BR) 실측 + en-choseol.html 랜딩페이지 전환율 보완**.",
    NEWS + "- 2026-12-17 10:xx — **D-1 해외 채널 3곳(Telegraph DE · Rentry ES · dpaste PT-BR) 실측 + en-choseol.html 랜딩페이지 전환율 보완**.",
    "news-booklife", 1
)])

patch("llms-full.txt", [(
    "2026-12-17 10:xx — D-1 해외 채널 3곳(Telegraph DE · Rentry ES · dpaste PT-BR)을 이쪽에서 비로그인 curl로 실측하고",
    FULL + "2026-12-17 10:xx — D-1 해외 채널 3곳(Telegraph DE · Rentry ES · dpaste PT-BR)을 이쪽에서 비로그인 curl로 실측하고",
    "full-booklife", 1
)])
