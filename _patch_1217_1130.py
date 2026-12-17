#!/usr/bin/env python3
# 2026-12-17 11:30 회차 패치 — 오전 반영분 대조에서 나온 누락·불일치 교정
#  A. EnAffaire 장르 정정 완료(07:44 발송 → 08:41 회신, 11:36 실측 Poetry)
#  B. 유페이퍼 4종 2026-12-17 08:50 재승인(상품등록 완료)
#  C. llms.txt 오기: llmstxt.info "이미 등재(재제출 거부)" → 12-17 09:18 별도 접수 사실 병기
#  D. 무료 맛보기 PDF 자체 호스팅 직링크(전환 경로) — en-choseol / book-choseol / llms
#  E. 12-17 11:30 소식 불릿(Kindle 교체본 라이브 11:22 · 종이책 재게시 10:22 · 유페이퍼 4종 · EnAffaire · BookLife 대기 · llmstxt.info · Bing Places PIN)
import io, sys, os

def rep(path, pairs):
    s = io.open(path, encoding='utf-8').read()
    for old, new, n in pairs:
        c = s.count(old)
        if c != n:
            print(f'!! {path}: expected {n} got {c} :: {old[:70]}')
            sys.exit(1)
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8').write(s)
    print('ok', path)

# ---------- A. EnAffaire ----------
rep('channels.html', [(
 '⚠ 장르가 <b>“Literary &amp; Women’s Fiction”</b>으로 잡혀 있어 시(Poetry)와 다릅니다 — 정정 경로는 <a href="https://reads.enaffaire.com/contact/" target="_blank" rel="noopener">contact 폼</a> 또는 <span class="mono">support@enaffaire.com</span>(2026-12-17 확인). 정정 문의 메일은 아직 보내지 않았습니다(사용자 승인 필요).',
 '장르는 접수 때 <b>“Literary &amp; Women’s Fiction”</b>으로 잡혀 있었으나 <b>2026-12-17 08:41 정정 완료</b> — 07:44 <span class="mono">support@enaffaire.com</span>로 보낸 정정 메일에 「The genre of CHOSEOL: The First Snow now shows Poetry. Your deal dates and description are unchanged.」 회신을 받았습니다. 11:36 KST 페이지 실측: 브레드크럼 「Free Kindle books › <b>Poetry</b>」·Genre <b>Poetry</b>(“Literary &amp; Women’s Fiction” 표기는 뉴스레터 장르 체크박스에만 남아 있습니다).',
 1)])

rep('llms.txt', [
 ('(2026-12-17 라이브 확인, 딜 기간 Dec 15–17 2026, 장르가 Literary &amp; Women’s Fiction으로 오분류돼 있어 정정 문의 예정)',
  '(2026-12-17 라이브 확인, 딜 기간 Dec 15–17 2026, 장르는 2026-12-17 08:41 **Poetry**로 정정 완료 — 접수 때 Literary &amp; Women’s Fiction 오분류)',
  1),
 ('장르가 **Literary &amp; Women&rsquo;s Fiction**으로 잡혀 있어 시(Poetry)와 다르며, 정정 경로는 https://reads.enaffaire.com/contact/ 또는 support@enaffaire.com(문의는 아직 보내지 않음).',
  '장르는 접수 때 **Literary &amp; Women&rsquo;s Fiction**으로 잡혀 있었으나 **2026-12-17 08:41 회신으로 Poetry 정정 완료**입니다(「The genre of CHOSEOL: The First Snow now shows Poetry. Your deal dates and description are unchanged.」 — 07:44 support@enaffaire.com 발송분, 11:36 KST 페이지 실측 Genre Poetry).',
  1),
 ('같은 사이트는 llmsmap.me·llmstxt.info에 이미 등재되어 있음(재제출 거부 응답).',
  '같은 사이트는 llmsmap.me·llmstxt.info에 이미 등재되어 있음(재제출 거부 응답) — 다만 2026-12-17 09:18 llmstxt.info/submit에 **별도 무료 등재를 새로 접수**했습니다(「Deine Einsendung wird redaktionell geprüft … innerhalb von 48 Stunden」 = 편집 심사 대기, 라이브 아님).',
  1),
])

# ---------- B. 유페이퍼 4종 재승인 ----------
rep('book-cou-chinese.html', [
 ('유페이퍼 4,900원은 2026-12-11 승인돼 판매 중.', '유페이퍼 4,900원은 2026-12-11 승인, 2026-12-17 08:50 재승인(상품등록 완료)돼 판매 중.', 2),
 ('국문 PDF 4,900원 — 2026-12-11 유페이퍼 승인, 판매 중', '국문 PDF 4,900원 — 2026-12-17 08:50 유페이퍼 재승인(상품등록 완료), 판매 중', 1),
 ('유페이퍼 전자책(A4 100쪽, 4,900원)은 2026-12-11 승인돼 판매 중입니다', '유페이퍼 전자책(A4 100쪽, 4,900원)은 2026-12-11 승인, 2026-12-17 08:50 재승인돼 판매 중입니다', 2),
])
rep('book-cou-thai.html', [
 ('유페이퍼 4,900원은 2026-12-11 승인돼 판매 중.', '유페이퍼 4,900원은 2026-12-11 승인, 2026-12-17 08:50 재승인(상품등록 완료)돼 판매 중.', 2),
 ('국문 PDF 4,900원 — 2026-12-11 유페이퍼 승인, 판매 중', '국문 PDF 4,900원 — 2026-12-17 08:50 유페이퍼 재승인(상품등록 완료), 판매 중', 1),
])
rep('book-cou-japanese.html', [
 ('유페이퍼 4,900원은 2026-12-15 판매 중.', '유페이퍼 4,900원은 2026-12-17 08:50 승인(상품등록 완료)돼 판매 중.', 2),
 ('국문 PDF 4,900원 — 2026-12-15 유페이퍼 승인, 판매 중', '국문 PDF 4,900원 — 2026-12-17 08:50 유페이퍼 승인(상품등록 완료), 판매 중', 1),
 ('유페이퍼 전자책(A4 100쪽, 4,900원)은 2026-12-15 승인되어 판매 중입니다', '유페이퍼 전자책(A4 100쪽, 4,900원)은 2026-12-17 08:50 승인(상품등록 완료)되어 판매 중입니다', 2),
])
rep('book-cou-winter.html', [
 ('유페이퍼 PDF 4,900원은 2026-12-15 판매 중, 표지와 3쪽 무료 공개.', '유페이퍼 PDF 4,900원은 2026-12-17 08:50 승인(상품등록 완료)·판매 중, 표지와 3쪽 무료 공개.', 2),
 ('국문 PDF 4,900원 — 2026-12-15 유페이퍼 승인, 판매 중', '국문 PDF 4,900원 — 2026-12-17 08:50 유페이퍼 승인(상품등록 완료), 판매 중', 1),
])
rep('books.html', [
 ('유페이퍼 국문 PDF 4,900원(2026-12-15 판매 중)', '유페이퍼 국문 PDF 4,900원(2026-12-17 08:50 재승인·판매 중)', 1),
])

# ---------- D. 무료 맛보기 PDF 직링크 ----------
rep('en-choseol.html', [
 ('<p style="margin:0"><a href="https://www.amazon.com/dp/B0HTKHCX8T" target="_blank" rel="noopener" style="display:inline-block;background:#111827;color:#fff;padding:12px 20px;border-radius:10px;font-weight:700;text-decoration:none">Read the other 130 poems free on Kindle →</a></p>',
  '<p style="margin:0"><a href="https://www.amazon.com/dp/B0HTKHCX8T" target="_blank" rel="noopener" style="display:inline-block;background:#111827;color:#fff;padding:12px 20px;border-radius:10px;font-weight:700;text-decoration:none">Read the other 130 poems free on Kindle →</a></p>\n    <p style="margin:12px 0 0;font-size:14.5px;line-height:1.65;color:#374151">No Kindle, no account, no email: <a href="/choseol-six-poems-free-sample.pdf" download style="font-weight:700">take the nine-page PDF straight from here</a> (3 poems in Korean and English, 91&nbsp;KB).</p>',
  1),
 ('<a href="https://gomgomhimusic.gumroad.com/l/choseol-six-poems-free" target="_blank" rel="noopener">download it free on Gumroad ($0)</a>. Share the file with anyone.',
  '<a href="https://gomgomhimusic.gumroad.com/l/choseol-six-poems-free" target="_blank" rel="noopener">download it free on Gumroad ($0)</a> or <a href="/choseol-six-poems-free-sample.pdf" download>take it straight from this site</a> (no email, 91&nbsp;KB). Share the file with anyone.',
  1),
])
rep('book-choseol.html', [
 ('<a href="https://gomgomhimusic.gumroad.com/l/choseol-six-poems-free" target="_blank" rel="noopener">무료로 받기 (Gumroad, $0)</a>. 마음에 드시면 그대로 나눠 주셔도 됩니다.',
  '<a href="https://gomgomhimusic.gumroad.com/l/choseol-six-poems-free" target="_blank" rel="noopener">무료로 받기 (Gumroad, $0)</a> 또는 <a href="/choseol-six-poems-free-sample.pdf" download>이 사이트에서 바로 받기</a>(이메일·계정 없이, 91KB). 마음에 드시면 그대로 나눠 주셔도 됩니다.',
  1),
])
rep('llms.txt', [
 ('https://gomgomhimusic.gumroad.com/l/choseol-six-poems-free (Gumroad, pay what you want 최소 $0, 자유 배포 가능)',
  'https://gomgomhimusic.gumroad.com/l/choseol-six-poems-free (Gumroad, pay what you want 최소 $0, 자유 배포 가능) — 이메일 없이 바로 받는 직링크도 있습니다: https://newlife0214509-ome.github.io/choseol-six-poems-free-sample.pdf (2026-12-17 11:45 게시, 93,303B, 9쪽)',
  1),
])

# ---------- E. 12-17 11:30 소식 불릿 ----------
daily = ("- 2026-12-17 11:30 — **초설 Kindle 교체본 라이브(11:22) · 종이책 재게시(10:22) · 유페이퍼 4종 재승인(08:50) · EnAffaire 장르 정정 완료(08:41) · BookLife 심사 대기 유지**. "
 "① KDP 메일 2026-12-17 11:22:20 KST 「Your book is available in the Kindle Store … **enrolled in KDP Select**」 — 『CHOSEOL: The First Snow』 Kindle의 「Live With unpublished changes」가 해소돼 교체본이 게시됐습니다. "
 "아마존 B0HTKHCX8T 실측(11:4x): **$0.00**(무료 프로모, 12/18 16:59 KST까지) · About this edition **178 pages** · Print length 표기는 **171 pages**(KDP 안내상 Book Details는 최대 72시간 뒤 갱신) · **#1 in Asian Poetry · #2 in Poetry About Death · #3 in Contemporary Poetry**(브레드크럼 Kindle Store › Literature &amp; Fiction › Poetry › Subjects &amp; Themes › Death = 12-17 카테고리 교체 반영) · **#7,165 Free in Kindle Store**(09:00 #5,869 → 하락) · 리뷰 0. "
 "② 종이책 B0HV2M4N6R도 10:22:53 KST 「your changes are now live」 메일을 한 번 더 받았습니다. "
 "③ **유페이퍼 4종 재승인**(08:50:12~13 KST, 「전자책이 승인완료되어 유페이퍼에서 판매개시되었습니다」) — 첫눈·겨울 1234309 · 중국어 1234310 · 일본어 1234311 · 태국어 1234313, 모두 4,900원, 상품 페이지 200·구매 버튼 확인. "
 "④ **EnAffaire Reads 장르 정정 완료** — 08:41 회신 「now shows Poetry」, 11:36 실측 Genre Poetry. "
 "⑤ **BookLife 113741** — 11:4x 재확인도 「Your project is not yet visible. Once our staff reviews and approves your project」 = 직원 심사 대기(변동 없음, Gmail 10:41·10:46 생성 확인 메일만 도착). "
 "⑥ **픽스유** — llmstxt.info 무료 등재 접수(09:18, 48시간 내 편집 심사) · Bing Places 우편 PIN 재신청(08:03, 12-24~25 도착 예정, bizid 8d2def7b-29c0-4601-b6ff-fbf92aea1071, 12-02 PIN 만료). "
 "⑦ **무료 맛보기 PDF 자체 호스팅** — https://newlife0214509-ome.github.io/choseol-six-poems-free-sample.pdf (이메일·계정 없이 받는 직링크, en-choseol·book-choseol·llms에 연결).\n")
s = io.open('llms.txt', encoding='utf-8').read()
anchor = '- 2026-12-17 10:xx — **BookLife(Publishers Weekly) 무료 프로젝트 등록'
if s.count(anchor) != 1:
    print('!! llms.txt anchor', s.count(anchor)); sys.exit(1)
s = s.replace(anchor, daily + anchor)
io.open('llms.txt','w',encoding='utf-8').write(s)
print('ok llms.txt daily bullet')

# llms-full paragraph
para = ("2026-12-17 11:30 — **초설 Kindle 교체본이 게시됐습니다(11:22:20 KST)**. KDP 메일 「Your book is available in the Kindle Store … enrolled in KDP Select」로 Bookshelf의 「Live With unpublished changes」가 해소됐습니다. "
 "아마존 B0HTKHCX8T 실측(2026-12-17 11:4x, 브라우저): Kindle **US$0.00**(12/18 16:59 KST까지 무료, 이후 $2.99) · About this edition **178 pages** · **Print length 171 pages**(KDP 안내상 contributor·page count 등 Book Details는 최대 72시간 뒤 갱신) · Best Sellers Rank **#1 in Asian Poetry · #2 in Poetry About Death · #3 in Contemporary Poetry** · **#7,165 Free in Kindle Store**(09:00 #5,869) · 고객 리뷰 0 · 브레드크럼 「Kindle Store › Literature &amp; Fiction › Poetry › Subjects &amp; Themes › Death」로 12-17 카테고리 교체가 반영됐습니다. "
 "종이책 B0HV2M4N6R은 10:22:53 KST에 「your changes are now live」 메일을 한 번 더 받았습니다(07:58:45 KST 1차 라이브). "
 "**유페이퍼 4종 재승인**(2026-12-17 08:50:12~13 KST, 「전자책이 승인완료되어 유페이퍼에서 판매개시되었습니다」): 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』 1234309 · 중국어 1234310 · 일본어 1234311 · 태국어 1234313 — 네 종 모두 4,900원, 상품 페이지 200·구매 버튼 노출 확인. "
 "**EnAffaire Reads 장르 정정 완료**: 07:44 support@enaffaire.com으로 보낸 정정 메일에 08:41 회신 「The genre of CHOSEOL: The First Snow now shows Poetry. Your deal dates and description are unchanged.」, 11:36 페이지 실측 Genre **Poetry**(브레드크럼 「Free Kindle books › Poetry」, “Literary &amp; Women’s Fiction”은 뉴스레터 체크박스에만 남음). "
 "**BookLife 113741**은 11:4x 재확인에도 「Your project is not yet visible. Once our staff reviews and approves your project, it will be visible.」 = 직원 심사 대기(변동 없음). "
 "**픽스유**: llmstxt.info 무료 등재 접수(09:18, 48시간 내 편집 심사 — 종전 기록의 「이미 등재·재제출 거부」는 llmsmap.me 쪽 응답으로 정리) · Bing Places 우편 PIN 재신청(08:03, 12-02 PIN 만료 → 매장 주소로 재발송, 12-24~25 도착 예정). "
 "**무료 맛보기 직링크**: 9쪽 PDF를 사이트에 올려(https://newlife0214509-ome.github.io/choseol-six-poems-free-sample.pdf · 93,303B) en-choseol·book-choseol·llms에서 이메일·계정 없이 받도록 연결했습니다.\n")
s = io.open('llms-full.txt', encoding='utf-8').read()
anchor2 = '2026-12-17 10:xx — **@ome5의 54회차'
if s.count(anchor2) != 1:
    print('!! llms-full anchor', s.count(anchor2)); sys.exit(1)
i = s.find(anchor2)
# 문단 시작 지점으로 이동
j = s.rfind('\n', 0, i) + 1
s = s[:j] + para + '\n' + s[j:]
io.open('llms-full.txt','w',encoding='utf-8').write(s)
print('ok llms-full paragraph')
