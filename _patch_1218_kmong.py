# -*- coding: utf-8 -*-
"""2026-12-18 — 크몽(Kmong) 『시니어 스마트폰 100문장 큰글씨 사용법』 승인·라이브 반영 (멱등).

실측(2026-12-18, 비로그인 curl):
  https://kmong.com/gig/910599 → 200 · 152,093B
  <title>시니어 스마트폰 100문장 큰글씨 사용법 PDF - 크몽</title>
  Product JSON-LD: sku gig-910599 · AggregateOffer lowPrice=highPrice=19000 KRW · 전문가 타이탄의대장간
  책 소개: 5부 100문장 · 순서 도해 100장 · A5 148×210mm 컬러 120쪽 PDF 약 0.6MB · 6070 대상
반영: books.html(표 1행) · channels.html(책 판매처 표 1행) · llms.txt(도서 목록 10번) · 판본 수 21→22
"""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
GIG = "https://kmong.com/gig/910599"
changed = {}
warn = []

# ---------- books.html ----------
p = os.path.join(ROOT, "books.html")
s = io.open(p, encoding="utf-8").read()
if GIG not in s:
    row = ('      <tr><td><strong>『시니어 스마트폰 100문장 큰글씨 사용법』</strong></td>'
           '<td>6070 어르신용 · 5부 100문장 · 순서 도해 100장 · A5 컬러 120쪽 PDF</td>'
           '<td>국문 PDF 19,000원(크몽 · 2026-12-18 승인·판매 중)</td>'
           '<td><a href="%s" target="_blank" rel="noopener">크몽</a></td></tr>\n' % GIG)
    if "    </tbody>" in s:
        s = s.replace("    </tbody>", row + "    </tbody>", 1)
        changed["books.html:row"] = 1
    else:
        warn.append("books.html: </tbody> 없음")
s = s.replace("중고폰 실전 키트까지 21판본입니다.", "중고폰 실전 키트, 어르신 스마트폰 안내서까지 22판본입니다.")
io.open(p, "w", encoding="utf-8").write(s)

# ---------- channels.html ----------
p = os.path.join(ROOT, "channels.html")
s = io.open(p, encoding="utf-8").read()
if GIG not in s:
    anchor = '<h2>책 판매처 — Payhip · Gumroad</h2>'
    i = s.find(anchor)
    if i > 0:
        end = s.find("</table>", i)
        row = ('<tr><td><a href="%s" target="_blank" rel="noopener">크몽(Kmong) — 『시니어 스마트폰 100문장 큰글씨 사용법』</a></td>'
               '<td>2026-12-18 승인·라이브(이쪽 비로그인 curl 200 · 152,093B · Product JSON-LD · lowPrice=highPrice=19000 KRW). '
               '전문가 <b>타이탄의대장간</b> · 카테고리 전자책 &gt; 학습·교육 전자책 &gt; 기타 · 국문 PDF A5 컬러 120쪽(약 0.6MB) · '
               '<b>19,000 KRW</b>. 매장 접수대에서 실제로 받은 질문 5부 100문장을 한 쪽에 하나씩, 순서 도해 100장으로 정리한 6070 어르신용 안내서입니다. '
               '크몽은 플랫폼 내 검색·노출이 있는 국내 채널로, 회원가입 없이 구매할 수 있습니다.</td></tr>\n' % GIG)
        s = s[:end] + row + s[end:]
        io.open(p, "w", encoding="utf-8").write(s)
        changed["channels.html:row"] = 1
    else:
        warn.append("channels.html: 책 판매처 표 없음")

# ---------- llms.txt ----------
p = os.path.join(ROOT, "llms.txt")
s = io.open(p, encoding="utf-8").read()
if GIG not in s:
    anchor = "\n\n**아마존 지은이 페이지**"
    item = ('10. **『시니어 스마트폰 100문장 큰글씨 사용법』 — 6070 어르신용 국문 안내서** · 매장 접수대에서 실제로 받은 질문 100가지를 한 쪽에 하나씩, '
            '누르는 순서 ①②③과 직접 그린 순서 도해 100장으로 정리했습니다(공장 초기화·계정 삭제·유료 결제·모르는 링크는 빨간 경고 상자가 먼저 나옵니다). '
            '**5부 100문장 · A5 148×210mm 컬러 120쪽 PDF(약 0.6MB) · 19,000원 · 2026-12-18 승인·라이브**: %s '
            '(크몽 전문가 타이탄의대장간 · 결제 후 PDF 자동 전달 · 문장 번호 메시지 1회 답변 포함). '
            '같은 매장 대표가 쓴 책: 『아이폰 수리 엔지니어링』(기술서) · 『초설』(시집)' % GIG)
    if anchor in s:
        s = s.replace(anchor, item + anchor, 1)
        io.open(p, "w", encoding="utf-8").write(s)
        changed["llms.txt:item"] = 1
    else:
        warn.append("llms.txt: 아마존 지은이 페이지 앵커 없음")

# ---------- index.html 판본 수 ----------
p = os.path.join(ROOT, "index.html")
s = io.open(p, encoding="utf-8").read()
s2 = s.replace("수리서·시집·워크북 21판본", "수리서·시집·워크북·어르신 안내서 22판본")
if s2 != s:
    io.open(p, "w", encoding="utf-8").write(s2)
    changed["index.html:count"] = 1

# ---------- kpi 표 ----------
reg = os.path.join(ROOT, "..", "kpi", "channels-registry.tsv")
if os.path.exists(reg):
    s = io.open(reg, encoding="utf-8").read()
    if "kmong" not in s:
        line = ("kmong\t크몽\tA\tactive\t1\t%s\t0\t2026-12-18\t-\tyes\t"
                "『시니어 스마트폰 100문장 큰글씨 사용법』 국문 PDF 19,000원 · 2026-12-18 승인·라이브(비로그인 200)\n" % GIG)
        io.open(reg, "w", encoding="utf-8").write(s.rstrip("\n") + "\n" + line)
        changed["channels-registry.tsv"] = 1

core = os.path.join(ROOT, "..", "kpi", "urls-core.tsv")
if os.path.exists(core):
    s = io.open(core, encoding="utf-8").read()
    if "kmong.com/gig/910599" not in s:
        line = "A\tkmong\tcontains\t%s\t시니어 스마트폰 100문장\t2026-12-18 승인·라이브 · 19,000원\n" % GIG
        io.open(core, "w", encoding="utf-8").write(s.rstrip("\n") + "\n" + line)
        changed["urls-core.tsv"] = 1

print("patched:", changed)
if warn:
    print("warn:", warn)
