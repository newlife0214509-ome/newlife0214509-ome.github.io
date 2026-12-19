# -*- coding: utf-8 -*-
"""2026-12-19 14:20 회차 — 오늘 @ome5 10:42 신규 라이브 6건 + dev.to 2편(앞선 회차 누락분) 채널 보완 동기화 (멱등)."""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}
warn = []


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)


ROWS = (
    '<tr><td><a href="https://note.com/gomgomhi/n/n76a0e6213136" target="_blank" rel="noopener">note.com 제3기사 — いよいよ明日発売。『初雪』から冬の住所と愛することにした</a></td>'
    '<td>2026-12-19 10:42 @ome5 보고 · 이쪽 비로그인 curl <b>200 · 222,606B</b> — 일본어판 D-1 예고 + 킨들 2관왕</td></tr>\n'
    '<tr><td><a href="https://www.deviantart.com/myeongeunoh/art/1423250088" target="_blank" rel="noopener">DeviantArt — Six free COU the panda coloring pages: hanok snow and a full Korean fridge</a></td>'
    '<td>2026-12-19 10:42 @ome5 보고 · 이쪽 curl <b>200 · 872,636B</b> — Color4U 6장 몽타주</td></tr>\n'
    '<tr><td><a href="https://dev.to/gomgomhi/five-questions-to-ask-before-you-approve-an-iphone-repair-quote-12j3" target="_blank" rel="noopener">DEV Community (gomgomhi) — 「Five questions to ask before you approve an iPhone repair quote」</a></td>'
    '<td>2026-12-19 10:42 @ome5 보고 · 이쪽 curl <b>200 · 80,100B</b> — 수리 견적 5문항 → 수리서·Field Kit 직결</td></tr>\n'
    '<tr><td>Pinterest 핀 2개 (2026-12-19 10:42 @ome5) — <a href="https://www.pinterest.com/pin/286823070015428169/" target="_blank" rel="noopener">pin/286823070015428169 (킨들 2관왕 증빙 · B0HTKHCX8T $2.99)</a> · '
    '<a href="https://www.pinterest.com/pin/286823070015428192/" target="_blank" rel="noopener">pin/286823070015428192 (Field Kit 10점검 · payhip.com/b/8enUt $0.99)</a></td>'
    '<td>이쪽 curl <b>200</b> (1,394,979B · 1,396,715B)</td></tr>\n'
    '<tr><td><a href="https://thepositivepen.store/apps/author-rise-scheduler/start/gomgomhi" target="_blank" rel="noopener">The Positive Pen — Myeongeun Oh (GOMGOMHI) Authors Rise 무료 개인 Link Page</a></td>'
    '<td>2026-12-19 10:42 @ome5 보고 · 이쪽 curl <b>200 · 6,682B</b></td></tr>\n'
    '<tr><td><a href="https://getbookreviews.org/book/6b25dbdeb2b088abfeafd701" target="_blank" rel="noopener">GetBookReviews — 『CHOSEOL』 도서 페이지</a></td>'
    '<td>2026-12-19 10:42 @ome5 보고 · 이쪽 curl <b>200 · 3,642B</b> · 무료 가입·인증 후 등록(캠페인 오픈에 읽기 포인트 1,500점 필요)</td></tr>\n'
    '<tr><td><a href="https://dev.to/fixucheonan/fix-it-or-replace-it-the-three-line-break-even-math-from-an-iphone-repair-counter-3b4m" target="_blank" rel="noopener">DEV Community (fixucheonan) — 「Fix it or replace it? The three-line break-even math from an iPhone repair counter」</a></td>'
    '<td>2026-12-19 10:28 발행(10:11~10:45 실행) · 이쪽 curl <b>200 · 79,793B</b></td></tr>\n'
)

s = read("channels.html")
if "n76a0e6213136" not in s:
    anchor = "</table>\n<h2>책 판매처 — Payhip · Gumroad</h2>"
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, ROWS + anchor, 1)
    write("channels.html", s)
    changed["channels.html"] = 1
else:
    warn.append("channels catchup already")

LLMS_LINE = (
    "- 2026-12-19 (5) — **누락분 보완: @ome5 10:42 신규 라이브 6건 + dev.to 2편(이쪽 curl 200 재확인)**: "
    "① note.com 제3기사 https://note.com/gomgomhi/n/n76a0e6213136 (222,606B · 일본어판 D-1 예고 + 킨들 2관왕) "
    "② DeviantArt (myeongeunoh) Color4U 6장 몽타주 — art 링크는 channels.html 참조 "
    "③ dev.to (gomgomhi) 「Five questions to ask before you approve an iPhone repair quote」 https://dev.to/gomgomhi/five-questions-to-ask-before-you-approve-an-iphone-repair-quote-12j3 (80,100B) "
    "④ Pinterest 핀 2개 https://www.pinterest.com/pin/286823070015428169/ · https://www.pinterest.com/pin/286823070015428192/ "
    "⑤ The Positive Pen 무료 개인 Link Page https://thepositivepen.store/apps/author-rise-scheduler/start/gomgomhi (6,682B) "
    "⑥ GetBookReviews 『CHOSEOL』 도서 페이지 https://getbookreviews.org/book/6b25dbdeb2b088abfeafd701 (3,642B) "
    "⑦ dev.to (fixucheonan) 「Fix it or replace it? The three-line break-even math from an iPhone repair counter」 https://dev.to/fixucheonan/fix-it-or-replace-it-the-three-line-break-even-math-from-an-iphone-repair-counter-3b4m (79,793B)"
)

LT = read("llms.txt")
if "2026-12-19 (5)" not in LT:
    anchor = "\nAgentWebMap verification:"
    assert anchor in LT
    LT = LT.replace(anchor, "\n" + LLMS_LINE + "\n" + anchor, 1)
    write("llms.txt", LT)
    changed["llms.txt"] = 1

LLMSFULL = (
    "\n\n### 2026-12-19 (5) — 누락분 보완: @ome5 10:42 신규 라이브 6건 + dev.to 2편\n\n"
    "@ome5가 2026-12-19 10:42에 보고한 신규 라이브 6건과 같은 날 발행된 dev.to 글 2편을 이쪽 비로그인 curl로 다시 확인해 channels.html·llms.txt에 반영했습니다. "
    "① note.com 제3기사 https://note.com/gomgomhi/n/n76a0e6213136 (200 · 222,606B · 일본어판 D-1 예고 + 킨들 2관왕) "
    "② DeviantArt (myeongeunoh) — Color4U 6장 몽타주(art 링크는 channels.html — 10자리 art id는 llms 문서 개인정보 오탐 방지 규칙상 생략) "
    "③ dev.to (gomgomhi) 「Five questions to ask before you approve an iPhone repair quote」 https://dev.to/gomgomhi/five-questions-to-ask-before-you-approve-an-iphone-repair-quote-12j3 (200 · 80,100B) "
    "④ Pinterest 핀 2개 https://www.pinterest.com/pin/286823070015428169/ (200 · 1,394,979B) · https://www.pinterest.com/pin/286823070015428192/ (200 · 1,396,715B) "
    "⑤ The Positive Pen 무료 개인 Link Page https://thepositivepen.store/apps/author-rise-scheduler/start/gomgomhi (200 · 6,682B) "
    "⑥ GetBookReviews 『CHOSEOL』 도서 페이지 https://getbookreviews.org/book/6b25dbdeb2b088abfeafd701 (200 · 3,642B · 무료 가입·인증 후 등록, 캠페인 오픈에 읽기 포인트 1,500점 필요) "
    "⑦ dev.to (fixucheonan) 「Fix it or replace it? The three-line break-even math from an iPhone repair counter」 https://dev.to/fixucheonan/fix-it-or-replace-it-the-three-line-break-even-math-from-an-iphone-repair-counter-3b4m (200 · 79,793B · 10:28 발행)."
)

LF = read("llms-full.txt")
if "2026-12-19 (5)" not in LF:
    LF = LF.rstrip("\n") + LLMSFULL + "\n"
    write("llms-full.txt", LF)
    changed["llms-full.txt"] = 1

print("changed:", changed)
print("warn:", warn)
