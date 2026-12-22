# -*- coding: utf-8 -*-
"""2026-12-23 08:00 패치 — 통합 사업부 JSON-LD(단일 저자 · 3개 사업부) + 12-22 오후~밤·12-23 새벽 확정 사실 동기화.

1) author-oh-myeongeun.html (Person 허브, validate_site 규칙상 #person 정의는 이 페이지에만):
   - Person(#person): alternateName 보강(Myeongeun Oh · Gomgomhi) · jobTitle/description 보강 ·
     affiliation [#gomgomhi-studio, #gomgomhi-entertainment] · knowsAbout 보강 · sameAs 실제 라이브 허브 5곳 추가
   - Organization #gomgomhi-studio / #gomgomhi-entertainment · CreativeWorkSeries #cou-panda-ip 신설(creator/founder → #person)
   - #fixu · #org 에 founder → #person 연결
   - 본문에 사업부 섹션(가시 텍스트) 추가
2) index.html: #org founder → #person · #fixu sameAs에 listicle.fulinlabs 추가 · 初雪 배너 진행 중 반영 ·
   12-22 오후~밤 신규 밴드 #books-update-band-1222-night 신설
3) channels.html: #fixu sameAs + listicle 공개기록 행 + SAB 섹션 #sab-1222-night
4) books.html / en-books.html / book-cou-winter.html / book-choseol.html / en-choseol.html 실제 사실 동기화
5) llms.txt · llms-full.txt · feed.xml · sitemap.xml 갱신
"""
import json
import re

FILES = ['index.html', 'channels.html', 'author-oh-myeongeun.html', 'books.html', 'en-books.html',
         'book-cou-winter.html', 'book-choseol.html', 'en-choseol.html',
         'llms.txt', 'llms-full.txt', 'feed.xml', 'sitemap.xml']
S = {f: open(f, encoding='utf-8').read() for f in FILES}
LOG = []

BASE = 'https://newlife0214509-ome.github.io'
PERSON = BASE + '/#person'
LISTICLE = 'https://listicle.fulinlabs.com/tools/fix-u'


def rep(f, old, new, n=1, tag=''):
    s = S[f]
    c = s.count(old)
    if c != n:
        raise SystemExit('[FAIL] %s %s expected %d got %d: %r' % (f, tag, n, c, old[:140]))
    S[f] = s.replace(old, new)
    LOG.append('OK %-24s %-26s x%d' % (f, tag, n))


# ============================================================
# 1) author-oh-myeongeun.html JSON-LD — 단일 저자 · 3개 사업부
# ============================================================
LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def edit_jsonld(f, fn, tag):
    m = LD_RE.search(S[f])
    if not m:
        raise SystemExit('[FAIL] no jsonld ' + f)
    d = json.loads(m.group(2))
    fn(d)
    out = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    S[f] = S[f][:m.start(2)] + out + S[f][m.end(2):]
    LOG.append('OK %-24s %-26s jsonld' % (f, tag))


def author_ld(d):
    g = d['@graph']
    byid = {n.get('@id'): n for n in g if isinstance(n, dict)}
    person = byid[PERSON]

    alt = person['alternateName']
    for a in ('Myeongeun Oh', 'Gomgomhi'):
        if a not in alt:
            alt.append(a)
    person['jobTitle'] = '대표 · 아이폰·아이패드·맥북 수리 엔지니어 · 시인·작가'
    person['description'] = (
        '충남 아산시 배방읍에서 아이폰·아이패드·맥북 수리점 픽스유 천안 아이폰수리점을 운영하는 대표. '
        '매장에서 수리를 직접 진단하고, 곰곰히라는 필명으로 시를 쓰고 그 시로 노래를 만든다. '
        '곰곰히 스튜디오(출판·문학·기술·교육)와 곰곰히 엔터테인먼트(음원·OST·영상·쿠우 캐릭터 IP·굿즈)의 창작자다.'
    )
    person['affiliation'] = [
        {'@id': BASE + '/#gomgomhi-studio'},
        {'@id': BASE + '/#gomgomhi-entertainment'},
    ]
    ka = person['knowsAbout']
    for k in ('한글 교육', '컬러링북', '캐릭터 IP(쿠우)', '음원·OST', '전자책 출판'):
        if k not in ka:
            ka.append(k)
    sa = person['sameAs']
    for u in ('https://www.amazon.com/author/myeongeunoh',
              'https://note.com/gomgomhi',
              'https://loveinus.upaper.kr/',
              'https://gomgomhimusic.gumroad.com/',
              'https://color4u.co/@myeongeunohgomgomhi'):
        if u not in sa:
            sa.append(u)

    # FIX U: Organization(#org) · LocalBusiness(#fixu) 모두 founder → #person
    byid[BASE + '/#org'].setdefault('founder', {'@type': 'Person', '@id': PERSON})
    byid[BASE + '/#fixu'].setdefault('founder', {'@type': 'Person', '@id': PERSON})

    studio = {
        '@type': 'Organization',
        '@id': BASE + '/#gomgomhi-studio',
        'name': '곰곰히 스튜디오',
        'alternateName': ['Gomgomhi Studio'],
        'description': '출판·문학·기술·교육 사업부. 시집 『초설』, 기술서 『아이폰 수리 엔지니어링』, 쿠우 다국어 한글+색칠 워크북, 어르신 스마트폰 안내서.',
        'founder': {'@id': PERSON},
        'url': BASE + '/books.html',
        'sameAs': [
            'https://www.amazon.com/author/myeongeunoh',
            'https://loveinus.upaper.kr/',
            'https://dev.to/gomgomhi',
            'https://note.com/gomgomhi',
            'https://gomgomhimusic.gumroad.com/',
        ],
    }
    ent = {
        '@type': 'Organization',
        '@id': BASE + '/#gomgomhi-entertainment',
        'name': '곰곰히 엔터테인먼트',
        'alternateName': ['Gomgomhi Entertainment'],
        'description': '음원·OST·영상·캐릭터 IP(쿠우)·굿즈 사업부. 『초설 OST』 9곡, YouTube @gomgomhi_music, 상표권 제40-2407604호 쿠우(COU Panda) 스티커·굿즈.',
        'founder': {'@id': PERSON},
        'url': 'https://www.youtube.com/@gomgomhi_music',
        'sameAs': [
            'https://www.youtube.com/@gomgomhi_music',
            'https://gomgomhimusic.gumroad.com/l/choseol-ost',
            'https://www.tiktok.com/@gomgomhi_music',
            'https://color4u.co/@myeongeunohgomgomhi',
            'https://odysee.com/@gomgomhi:5',
        ],
    }
    series = {
        '@type': 'CreativeWorkSeries',
        '@id': BASE + '/#cou-panda-ip',
        'name': 'COU Panda (쿠우)',
        'alternateName': ['쿠우', 'COU Panda'],
        'description': '상표권 제40-2407604호를 보유한 판다 캐릭터 IP. 디지털 스티커팩·색칠·다국어 한글 워크북·굿즈.',
        'creator': {'@id': PERSON},
        'url': BASE + '/cou-stickers.html',
        'sameAs': [
            'https://color4u.co/@myeongeunohgomgomhi',
            'https://gomgomhimusic.gumroad.com/',
            'https://www.youtube.com/@gomgomhi_music',
        ],
    }
    # 중복 정의 방지
    ids = {n.get('@id') for n in g if isinstance(n, dict)}
    for node in (studio, ent, series):
        if node['@id'] in ids:
            raise SystemExit('[FAIL] node already exists ' + node['@id'])
    # #fixu 바로 뒤에 사업부 노드 3개 삽입
    idx = next(i for i, n in enumerate(g) if isinstance(n, dict) and n.get('@id') == BASE + '/#fixu')
    g[idx + 1:idx + 1] = [studio, ent, series]


if S['author-oh-myeongeun.html'].count('곰곰히 스튜디오') == 0:
    edit_jsonld('author-oh-myeongeun.html', author_ld, 'org jsonld')
else:
    raise SystemExit('[FAIL] author page already patched?')


# 사업부 가시 섹션 (JSON-LD와 같은 내용을 본문에도)
AUTHOR_SECTION = '''  <h2>사업부 — 곰곰히 스튜디오 · 곰곰히 엔터테인먼트 · FIX U</h2>
  <p>오명은(곰곰히)의 활동은 세 사업부로 나눠 정리합니다. 세 사업부의 대표(창작자)는 모두 오명은 한 사람입니다.</p>
  <ul class="check">
    <li><strong>곰곰히 스튜디오</strong> — 출판·문학·기술·교육. 시집 『초설』, 기술서 『아이폰 수리 엔지니어링』, 쿠우 다국어 한글+색칠 워크북, 어르신 스마트폰 안내서. → <a href="/books.html">책 전체 목록</a></li>
    <li><strong>곰곰히 엔터테인먼트</strong> — 음원·OST·영상·캐릭터 IP(쿠우)·굿즈. 『초설 OST』 9곡, 유튜브 <a href="https://www.youtube.com/@gomgomhi_music" target="_blank" rel="noopener me">@gomgomhi_music</a>, 상표권 제40-2407604호 쿠우(COU Panda) 스티커·워크북·굿즈. → <a href="/cou-stickers.html">쿠우 스티커팩</a></li>
    <li><strong>FIX U (픽스유 천안 아이폰수리점)</strong> — 충남 아산시 배방읍 아이폰·아이패드·맥북 수리. → <a href="/">매장 안내</a></li>
  </ul>

'''
rep('author-oh-myeongeun.html', '  <h2>이 사이트의 글을 쓰는 방식</h2>', AUTHOR_SECTION + '  <h2>이 사이트의 글을 쓰는 방식</h2>', 1, 'divisions section')


# ============================================================
# 2) index.html — #org founder · #fixu sameAs(listicle) · 初雪 배너 · 12-22 오후~밤 밴드
# ============================================================
def index_ld(d):
    g = d['@graph']
    byid = {n.get('@id'): n for n in g if isinstance(n, dict)}
    byid[BASE + '/#org'].setdefault('founder', {'@type': 'Person', '@id': PERSON})
    fixu = byid[BASE + '/#fixu']
    if LISTICLE not in fixu['sameAs']:
        fixu['sameAs'].append(LISTICLE)


edit_jsonld('index.html', index_ld, 'org founder+sameAs')

rep('index.html', '(미국 태평양시간 12-22~12-26 · 예약 확인).',
    '(미국 태평양시간 12-22~12-26 · 2026-12-22 17:07 KST Amazon.co.jp ¥0 실측 · KDP Promotion Manager In Progress · Awesome Gang 무료 등재 12/24(목) 예정 · Sapphire Books 라이브).',
    1, 'promo band live')

BAND = '''<div class="wrap" id="books-update-band-1222-night" style="margin:18px auto 0">
  <div style="border:1px solid var(--line,#e2e8f0);border-radius:14px;padding:18px 20px;background:#fbfcfe">
    <p style="margin:0 0 8px;font-weight:800;font-size:17px">2026-12-22 오후~밤 — 부크크 735504 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』 최종 입점 · KDP K-Culture Calm 포함 12판본 전부 Live · 크몽 #950676 판매 중</p>
    <p style="margin:0 0 10px;color:#334155;font-size:15px;line-height:1.65">부크크 전자책 <b>『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』(도서번호 735504 · ISBN 979-11-12-41452-6 · 4,900원)</b>이 2026-12-22 최종 입점해 부크크에서 판매 중인 책이 <b>7종</b>이 됐습니다. Amazon KDP <b>『K-Culture Calm』 Paperback(ASIN B0HX87M1MJ · US$12.99 · 108쪽)</b>이 Live되어 KDP <b>12판본 전부 Live</b>입니다. 크몽 <b>#950676 『홈페이지 SEO AI 노출 진단』</b>(99,000원~ · STANDARD 99,000 / DELUXE 250,000 / PREMIUM 350,000원)이 승인·판매 중이고, <b>#910599</b>는 STANDARD 10,000 / DELUXE 29,000 / PREMIUM 49,000원 3단 옵션입니다. 『初雪』 일본어판은 12-27 16:59 KST까지 무료 프로모션 진행 중이며 Awesome Gang 무료 등재가 12/24(목) 예정입니다. 전 채널 유료 판매는 0건·0원입니다.</p>
    <p style="margin:0;line-height:1.9"><a href="/books.html">책 전체 목록</a> · <a href="/book-cou-winter.html">첫눈·겨울 한글+색칠</a> · <a href="/author-oh-myeongeun.html">대표 소개 — 곰곰히 스튜디오 · 곰곰히 엔터테인먼트 · FIX U</a> · <a href="/channels.html#sab-1222-night">12-22 오후~밤 동기화 기록</a></p>
  </div>
</div>
'''
rep('index.html', '<div class="wrap" id="cou-stickers-band-1219" style="margin:18px auto 0">',
    BAND + '<div class="wrap" id="cou-stickers-band-1219" style="margin:18px auto 0">', 1, 'update band 1222 night')


# ============================================================
# 3) channels.html — #fixu sameAs(listicle) · 공개기록 행 · SAB 섹션
# ============================================================
def channels_ld(d):
    g = d['@graph']
    fixu = next(n for n in g if isinstance(n, dict) and n.get('@id') == BASE + '/#fixu')
    if LISTICLE not in fixu['sameAs']:
        fixu['sameAs'].append(LISTICLE)


edit_jsonld('channels.html', channels_ld, 'fixu sameAs listicle')

rep('channels.html', '<tr><td><a href="https://rentry.co/fixu-cheonan-iphone-repair-faq" target="_blank" rel="noopener">Rentry 공개 안내문(13차 신규)</a></td>',
    '<tr><td><a href="https://listicle.fulinlabs.com/tools/fix-u" target="_blank" rel="noopener">Listicle (fulinlabs) — FIX U 도구 목록</a> (2026-12-23 03:19 KST 야간 SEO·GEO 51회차 신규 라이브 · dofollow)</td><td>FIX U(픽스유 천안 아이폰수리점) 소개 — 충남 아산 배방읍·천안아산역 도보 7분·영업시간·주소·전화·공식 사이트 링크 수록(이쪽 curl 200)</td></tr>\n<tr><td><a href="https://rentry.co/fixu-cheonan-iphone-repair-faq" target="_blank" rel="noopener">Rentry 공개 안내문(13차 신규)</a></td>',
    1, 'public record listicle')

SAB = '''<h2 id="sab-1222-night">12월 22일 오후~밤 동기화 — 부크크 735504 최종 입점(7종) · 크몽 #950676 승인·판매중(99,000원~) · KDP K-Culture Calm(B0HX87M1MJ) 포함 12판본 전부 Live · 『初雪』 無料プロモ 진행 중 · Awesome Gang 12/24 · listicle.fulinlabs 라이브 · 통합 사업부 JSON-LD (2026-12-23 08:00 KST 정리)</h2>
<table>
<tr><th>채널</th><th>무엇이 있나</th></tr>
<tr><td>부크크 · <a href="https://bookk.co.kr/bookStore/6b239c0b3fd9e72cbcc2d81a" target="_blank" rel="noopener">735504 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』</a></td><td>전자책 · 4,900원 · ISBN 979-11-12-41452-6 · 2026-12-22 <b>최종 입점·판매 중</b>(@ome5 16:47 보고 · 이쪽 curl 08:00 KST 200 · 페이지 제목 확인) · 부크크 판매 <b>7종</b>(전자 2 + 종이 5) · 서점정보 쉼표 25→0 정리</td></tr>
<tr><td>크몽 · <a href="https://www.kmong.com/gig/950676" target="_blank" rel="noopener">#950676 『홈페이지 SEO AI 노출 진단』</a> — <b>승인·판매 중</b></td><td>99,000원~ · STANDARD 99,000 / DELUXE 250,000 / PREMIUM 350,000원(이쪽 curl 08:00 KST 200 · title 「홈페이지 SEO AI 노출 진단 : 구글 포털 챗GPT」 확인) · 크몽 판매중 2건(#910599 · #950676) · 승인 전 2건(#952958 · #953315)</td></tr>
<tr><td>크몽 · <a href="https://www.kmong.com/gig/910599" target="_blank" rel="noopener">#910599</a> 3단 옵션</td><td>12-23 08:00 KST 이쪽 curl: title 「부모님 폰 글씨 음량 사진 카톡 한 번에 정리(PDF)」 · 메타 description 「10,000원부터」 반영 확인(이전 19,000원) · body STANDARD 10,000 / DELUXE 29,000 / PREMIUM 49,000원 · 찜 128명 · 「부모님 스마트폰」 19위·「시니어 스마트폰」 23위(1페이지, @ome5 21:28 보고)</td></tr>
<tr><td>Amazon KDP · <a href="https://www.amazon.com/dp/B0HX87M1MJ" target="_blank" rel="noopener">『K-Culture Calm』 Paperback(B0HX87M1MJ)</a> — <b>Live</b></td><td>$12.99 · 8.5×8.5 108쪽 · ISBN 9798154433881 · 12-22 14:46 Publishing → 16:33 KST Amazon 출간 완료 메일 → 21:52 KST 키워드 업데이트 재출간 완료 · <b>KDP 12판본 전부 Live</b> · 이쪽 curl 200</td></tr>
<tr><td>『初雪』(B0HV2Z85FP · Amazon.co.jp) 無料プロモーション — <b>진행 중</b></td><td>12-22 17:00 ~ 12-27 16:59 KST · 17:07 KST ¥0 실측 · KDP Promotion Manager In Progress · 12-23 08:00 KST까지 다운로드 집계 0(지연) · Sapphire Books 라이브 · Awesome Gang $0.00 무료 등재 <b>12/24(목) 라이브 예정</b> · 홍보 4건(note 第11기사 · Pinterest 2핀 · dev.to)</td></tr>
<tr><td>신규 공개 디렉토리 · <a href="https://listicle.fulinlabs.com/tools/fix-u" target="_blank" rel="noopener">listicle.fulinlabs.com/tools/fix-u</a></td><td>2026-12-23 03:19 KST 야간 SEO·GEO 51회차 신규 라이브(dofollow 링크 포함) · FIX U 소개·주소·시간·전화·공식 사이트 링크 수록(이쪽 curl 200 · 40,101B) · index.html·channels.html #fixu sameAs에 추가 · 같은 회차 구글 「오명은 픽스유」 AI 개요에서 「도보 약 13분」·콜드플레이 오인 소멸 확인 · 「천안아산역」 네이버 플레이스 상위 6곳 권외 이탈 · 당근 옛 번호 0508-9593-7517 잔존</td></tr>
<tr><td>통합 사업부 구조화 데이터 — 단일 저자 1명 · 사업부 3개</td><td><a href="/author-oh-myeongeun.html">author-oh-myeongeun.html</a> JSON-LD: Person <b>#person</b>(오명은 · Myeongeun Oh · 곰곰히 · Gomgomhi) 1개 · Organization 3개(<b>#gomgomhi-studio</b> 곰곰히 스튜디오 · <b>#gomgomhi-entertainment</b> 곰곰히 엔터테인먼트 · <b>#fixu</b> FIX U) · CreativeWorkSeries <b>#cou-panda-ip</b>(상표권 제40-2407604호 쿠우) · founder/creator → #person · index.html #org founder → #person · 같은 https://newlife0214509-ome.github.io/#person @id 체계 유지</td></tr>
<tr><td>유료 판매 현황</td><td>전 채널 유료 판매 <b>0건 · 0원</b>(12-22 20:36 KST 기준) · KDP 12판본 Live · Payhip Active 70 · 유페이퍼 13종 중 7종 판매중 · 부크크 7종</td></tr>
</table>
'''
rep('channels.html', '</table>\n<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>',
    '</table>\n' + SAB + '<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>', 1, 'sab-1222-night section')


# ============================================================
# 4) books.html
# ============================================================
rep('books.html',
    '<td>Gumroad·Payhip US$3.99 · 유페이퍼 국문 PDF 4,900원(2026-12-17 08:50 재승인·판매 중)</td>',
    '<td>Gumroad·Payhip US$3.99 · 유페이퍼 국문 PDF 4,900원(2026-12-17 08:50 재승인·판매 중) · <b>부크크 전자책 4,900원(2026-12-22 최종 입점 · 도서번호 735504 · ISBN 979-11-12-41452-6)</b></td>',
    1, 'winter row price')
rep('books.html',
    '<a href="https://loveinus.upaper.kr/content/1234309" target="_blank" rel="noopener">유페이퍼</a> · <a href="/book-cou-winter.html">국문 페이지</a>',
    '<a href="https://loveinus.upaper.kr/content/1234309" target="_blank" rel="noopener">유페이퍼</a> · <a href="https://bookk.co.kr/bookStore/6b239c0b3fd9e72cbcc2d81a" target="_blank" rel="noopener">부크크 전자책</a> · <a href="/book-cou-winter.html">국문 페이지</a>',
    1, 'winter row link')
rep('books.html',
    '<tr><td><strong>『시니어 스마트폰 100문장 큰글씨 사용법』</strong></td><td>6070 어르신용 · 5부 100문장 · 순서 도해 100장 · A5 컬러 120쪽 PDF</td><td>국문 PDF 19,000원(크몽 · 2026-12-18 승인·판매 중)</td><td><a href="https://kmong.com/gig/910599" target="_blank" rel="noopener">크몽</a></td></tr>',
    '<tr><td><strong>『시니어 스마트폰 100문장 큰글씨 사용법』</strong></td><td>6070 어르신용 · 5부 100문장 · 순서 도해 100장 · A5 컬러 120쪽 PDF</td><td>국문 PDF <b>10,000원~</b>(크몽 · 2026-12-18 승인·판매 중 · 3단 옵션 STANDARD 10,000 / DELUXE 29,000 / PREMIUM 49,000원 · 12-23 08:00 KST 크몽 페이지 메타 「10,000원부터」 확인)</td><td><a href="https://kmong.com/gig/910599" target="_blank" rel="noopener">크몽</a></td></tr>\n      <tr><td><strong>『홈페이지 SEO AI 노출 진단』</strong></td><td>테크니컬 SEO · AI 검색 노출(구글·챗GPT) 실측 진단 · 5영업일</td><td><b>99,000원~</b>(크몽 · 2026-12-22 승인·판매 중 · STANDARD 99,000 / DELUXE 250,000 / PREMIUM 350,000원)</td><td><a href="https://www.kmong.com/gig/950676" target="_blank" rel="noopener">크몽</a></td></tr>',
    1, 'kmong rows')
rep('books.html',
    '이어서 같은 전자책 슬롯에 <b>『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』(도서번호 726481)</b>을 2026-12-16 15:46 <b>심사요청</b>했습니다.',
    '이어서 같은 전자책 슬롯에 <b>『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』</b>을 2026-12-16 15:46 심사요청해 <b>2026-12-22 최종 입점</b>했습니다(도서번호 <b>735504</b> · ISBN 979-11-12-41452-6 · 4,900원 · 판매 중 — <a href="https://bookk.co.kr/bookStore/6b239c0b3fd9e72cbcc2d81a" target="_blank" rel="noopener">부크크 서점 페이지</a>). 부크크에서 판매 중인 책은 <b>7종</b>(전자 2 + 종이 5)입니다.',
    1, 'bookk 735504')
rep('books.html', '·전자책 <b>726481</b> 심사 중)', '·전자책 <b>726481</b> → <b>735504</b> 최종 입점(12-22))', 1, 'bookk note')

rep('books.html', '크몽 #910599 3단 옵션 10,000원 / 29,000원 / 49,000원 수정 제출.</p>',
    '크몽 #910599 3단 옵션 10,000원 / 29,000원 / 49,000원 수정 제출.</p>\n'
    '      <p style="margin:8px 0 0;font-size:13.5px;color:#475569"><b>2026-12-22 오후~밤 업데이트</b> · <b>Amazon KDP 『K-Culture Calm』 Paperback Live</b> — ASIN <a href="https://www.amazon.com/dp/B0HX87M1MJ" target="_blank" rel="noopener">B0HX87M1MJ</a> · $12.99 · 8.5×8.5 108쪽 · ISBN 9798154433881(12-22 16:33 KST Amazon 출간 완료 메일 · 21:52 KST 키워드 업데이트 재출간 완료) → <b>KDP 12판본 전부 Live</b> · <b>부크크 735504</b> 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』 전자책 4,900원(ISBN 979-11-12-41452-6) 최종 입점 → 부크크 판매 <b>7종</b> · <b>크몽 #950676</b> 『홈페이지 SEO AI 노출 진단』 99,000원~ 승인·판매 중 · 크몽 #910599 3단 옵션 10,000 / 29,000 / 49,000원(12-23 08:00 KST 크몽 페이지 curl 200 · 메타 「10,000원부터」 · body STANDARD/DELUXE/PREMIUM 확인) · 『初雪』 無料プロモーション 12-22 17:07 KST Amazon.co.jp ¥0 실측 In Progress(12-27 16:59 KST까지) · Awesome Gang $0.00 무료 등재 12/24(목) 예정 · Sapphire Books 라이브 · 전 채널 유료 판매 0건·0원 유지.</p>',
    1, 'kdp afternoon note')


# ============================================================
# 5) en-books.html
# ============================================================
rep('en-books.html',
    '<td>US$3.99 on Gumroad and Payhip; Korean PDF 4,900 KRW on Upaper (on sale 15 Dec 2026)</td>',
    '<td>US$3.99 on Gumroad and Payhip; Korean PDF 4,900 KRW on Upaper (on sale 15 Dec 2026); Korean ebook 4,900 KRW on Bookk (book no. 735504 · ISBN 979-11-12-41452-6 · live 22 Dec 2026)</td>',
    1, 'en winter row price')
rep('en-books.html',
    '<a href="https://loveinus.upaper.kr/content/1234309" target="_blank" rel="noopener">Upaper</a> · <a href="/en-cou-winter.html">page</a>',
    '<a href="https://loveinus.upaper.kr/content/1234309" target="_blank" rel="noopener">Upaper</a> · <a href="https://bookk.co.kr/bookStore/6b239c0b3fd9e72cbcc2d81a" target="_blank" rel="noopener">Bookk ebook</a> · <a href="/en-cou-winter.html">page</a>',
    1, 'en winter row link')
rep('en-books.html',
    '(ISBN 979-11-12-39421-7). Other Korean paperbacks are still in review.</p>',
    '(ISBN 979-11-12-39421-7). Korean ebooks on Bookk: 『쿠우와 함께하는 한글 쓰기 + 색칠』 4,900 KRW (book no. 726346) and 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』 4,900 KRW (book no. 735504 · ISBN 979-11-12-41452-6, live 22 Dec 2026; 7 titles on sale on Bookk).</p>',
    1, 'en bookk card')
rep('en-books.html',
    '<b>Free Book Promotion 22 December 17:00 KST – 27 December 16:59 KST</b> (US Pacific 22–26 December · Scheduled)',
    '<b>Free Book Promotion 22 December 17:00 KST – 27 December 16:59 KST</b> (US Pacific 22–26 December · <b>In Progress</b> — ¥0 confirmed 17:07 KST on 22 December · Awesome Gang free listing scheduled 24 December)',
    1, 'en promo live')
rep('en-books.html',
    'Kmong #910599 revised to three tiers 10,000 / 29,000 / 49,000 KRW.</p>',
    'Kmong #910599 revised to three tiers 10,000 / 29,000 / 49,000 KRW (Kmong page checked 23 Dec 2026 08:00 KST: title and meta now say “10,000원부터”).</p>\n'
    '      <p style="margin:8px 0 0;font-size:13.5px;color:#475569"><b>22 December 2026 afternoon–night update</b> · <b>K-Culture Calm paperback is live on Amazon KDP</b> — ASIN <a href="https://www.amazon.com/dp/B0HX87M1MJ" target="_blank" rel="noopener">B0HX87M1MJ</a> · US$12.99 · 8.5×8.5 108 pages · ISBN 9798154433881 (published email 16:33 KST, 22 Dec) → all 12 KDP editions live · <b>Bookk 735504</b> 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』 ebook 4,900 KRW (ISBN 979-11-12-41452-6) is live → 7 titles on sale on Bookk · <b>Kmong #950676</b> 『홈페이지 SEO AI 노출 진단』 (from 99,000 KRW) approved and on sale · 初雪 free promotion in progress to 27 Dec 16:59 KST · Awesome Gang free listing scheduled for 24 December · paid sales across all channels remain 0.</p>',
    1, 'en kdp afternoon note')


# ============================================================
# 6) book-cou-winter.html
# ============================================================
rep('book-cou-winter.html',
    '<tr><td>유페이퍼</td><td>국문 PDF · A4 31쪽 · 4.9MB</td><td>4,900원</td><td><a href="https://loveinus.upaper.kr/content/1234309" target="_blank" rel="noopener">content/1234309</a> (2026-12-15 승인·<strong>판매 중</strong>)</td></tr>',
    '<tr><td>유페이퍼</td><td>국문 PDF · A4 31쪽 · 4.9MB</td><td>4,900원</td><td><a href="https://loveinus.upaper.kr/content/1234309" target="_blank" rel="noopener">content/1234309</a> (2026-12-15 승인·<strong>판매 중</strong>)</td></tr>\n'
    '      <tr><td>부크크</td><td>국문 전자책(PDF) · A4 31쪽</td><td>4,900원</td><td><a href="https://bookk.co.kr/bookStore/6b239c0b3fd9e72cbcc2d81a" target="_blank" rel="noopener">bookk.co.kr 도서번호 735504</a> (2026-12-22 <strong>최종 입점·판매 중</strong> · ISBN 979-11-12-41452-6)</td></tr>',
    1, 'winter bookk row')
rep('book-cou-winter.html',
    '  부크크 전자책 「쿠우와 함께하는 첫눈·겨울 한글 + 색칠」도 2026-12-16 심사요청했습니다(도서번호 726481) — 심사를 통과하면 위 표에 더합니다.</p>',
    '  부크크 전자책 「쿠우와 함께하는 첫눈·겨울 한글 + 색칠」(도서번호 <b>735504</b> · ISBN 979-11-12-41452-6)이 <b>2026-12-22 최종 입점</b>해 4,900원에 판매 중입니다 — <a href="https://bookk.co.kr/bookStore/6b239c0b3fd9e72cbcc2d81a" target="_blank" rel="noopener">부크크 서점 페이지</a>.</p>',
    1, 'winter bookk note')


# ============================================================
# 7) book-choseol.html · en-choseol.html
# ============================================================
rep('book-choseol.html',
    '12-22~12-26 KST 무료 프로모션 예약 · ASIN <a href="https://www.amazon.co.jp/dp/B0HV2Z85FP" target="_blank" rel="noopener">B0HV2Z85FP</a> · Title ID A3M06XH7ATK2IU).',
    '12-22~12-26 KST 무료 프로모션 <b>진행 중</b>(2026-12-22 17:07 KST Amazon.co.jp <b>¥0</b> 실측 · KDP Promotion Manager In Progress · 12-27 16:59 KST까지 · Awesome Gang $0.00 무료 등재 12/24(목) 예정 · Sapphire Books 라이브) · ASIN <a href="https://www.amazon.co.jp/dp/B0HV2Z85FP" target="_blank" rel="noopener">B0HV2Z85FP</a> · Title ID A3M06XH7ATK2IU).',
    1, 'choseol promo live')
rep('en-choseol.html',
    '(¥680, cut to ¥99 on 21 December 2026 with a Free Book Promotion booked for 22–26 December 2026 KST · ASIN <a href="https://www.amazon.co.jp/dp/B0HV2Z85FP" target="_blank" rel="noopener">B0HV2Z85FP</a> · Title ID A3M06XH7ATK2IU).',
    '(¥680, cut to ¥99 on 21 December 2026 with a Free Book Promotion running 22–26 December 2026 KST — ¥0 confirmed on Amazon.co.jp at 17:07 KST on 22 December, KDP Promotion Manager In Progress until 27 December 16:59 KST, Awesome Gang free listing scheduled for 24 December, Sapphire Books live · ASIN <a href="https://www.amazon.co.jp/dp/B0HV2Z85FP" target="_blank" rel="noopener">B0HV2Z85FP</a> · Title ID A3M06XH7ATK2IU).',
    1, 'en choseol promo live')


# ============================================================
# 8) llms.txt — 새 절 삽입
# ============================================================
LLMS_SECTION = '''## 2026-12-22 (13) 오후~밤 동기화 — 부크크 735504 최종 입점(부크크 7종) · 크몽 #950676 승인·판매중 99,000원~ · KDP K-Culture Calm(B0HX87M1MJ) 포함 12판본 전부 Live · 『初雪』 무료 프로모션 진행 중(12-27 16:59까지) · Awesome Gang 12/24 · listicle.fulinlabs 라이브 · 통합 사업부 JSON-LD

- **부크크 735504 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』 전자책 최종 입점**(2026-12-22 16:47 @ome5 보고 · 이쪽 curl 08:00 KST 200): 4,900원 · ISBN 979-11-12-41452-6 · 판매 중 https://bookk.co.kr/bookStore/6b239c0b3fd9e72cbcc2d81a — 부크크 판매 **7종**(전자 2 + 종이 5). 서점정보 정리(쉼표 25→0 · `@5loveinus` 삭제 · 누락 낱말 복구).
- **Amazon KDP 『K-Culture Calm』 Paperback(ASIN B0HX87M1MJ) Live** — $12.99 · 8.5×8.5 108쪽 · ISBN 9798154433881 · 12-22 16:33 KST 출간 완료 메일 · 21:52 KST 키워드 업데이트 재출간 완료 → **KDP 12판본 전부 Live** https://www.amazon.com/dp/B0HX87M1MJ
- **크몽 #950676 『홈페이지 SEO AI 노출 진단』 승인·판매 중** — 99,000원~ · STANDARD 99,000 / DELUXE 250,000 / PREMIUM 350,000원(12-23 08:00 KST curl 200) https://www.kmong.com/gig/950676 · 크몽 판매중 2건(#910599 · #950676) · 승인 전 2건(#952958 · #953315).
- **크몽 #910599 『부모님 폰 글씨 음량 사진 카톡 한 번에 정리(PDF)』** — 3단 옵션 STANDARD 10,000 / DELUXE 29,000 / PREMIUM 49,000원 · 12-23 08:00 KST 페이지 메타 「10,000원부터」 반영 확인 · 찜 128명 · 「부모님 스마트폰」 19위·「시니어 스마트폰」 23위(1페이지).
- **『初雪: 静かな夜に届く 132の韓国詩』(ASIN B0HV2Z85FP · Amazon.co.jp) 무료 프로모션 진행 중** — 2026-12-22 17:00 ~ 12-27 16:59 KST · 17:07 KST Amazon.co.jp **¥0** 실측 · KDP Promotion Manager In Progress · **Awesome Gang $0.00 무료 등재 12/24(목) 라이브 예정**(12-22 21:21 KST 확인 메일) · **Sapphire Books 라이브** https://www.sapphirebooks.space/promo/165dd896-ac72-48d6-95b0-ba1126967b56 · 홍보 4건(note 第11기사 · Pinterest 2핀 · dev.to).
- **listicle.fulinlabs.com/tools/fix-u 신규 라이브(dofollow)** — 2026-12-23 03:19 KST 야간 SEO·GEO 51회차 · FIX U 소개·주소·영업시간·전화·공식 사이트 링크 수록 https://listicle.fulinlabs.com/tools/fix-u · index.html · channels.html #fixu sameAs에 추가. 같은 회차 구글 「오명은 픽스유」 AI 개요에서 「도보 약 13분」·콜드플레이 오인 소멸 확인.
- **통합 사업부 구조화 데이터(JSON-LD)** — 단일 저자 `Person #person`(오명은 · Myeongeun Oh · 곰곰히 · Gomgomhi) 1개, `Organization` 3개(`#gomgomhi-studio` 곰곰히 스튜디오 · `#gomgomhi-entertainment` 곰곰히 엔터테인먼트 · `#fixu` FIX U), `CreativeWorkSeries #cou-panda-ip`(상표권 제40-2407604호 쿠우). 정의는 https://newlife0214509-ome.github.io/author-oh-myeongeun.html 에 있고 모든 페이지의 author/creator/founder가 같은 `#person` @id를 가리킵니다. sameAs는 살아 있는 공개 허브만 씁니다(비활성 계정 제외).
- 전 채널 유료 판매 **0건 · 0원** 유지(12-22 20:36 KST 기준) · 유페이퍼 13종 중 7종 판매중 · Payhip Active 70 · 부크크 7종 · KDP 12판본 Live.
- 검증: `validate_site.py` PROBLEMS 0 · channels.html#sab-1222-night · sitemap lastmod 2026-12-23.

'''
rep('llms.txt', '## 매장 요약', LLMS_SECTION + '## 매장 요약', 1, 'llms new section')

LLMS_FULL = '''### 2026-12-22 (3) 오후~밤 동기화 — 부크크 735504 최종 입점(7종) · 크몽 #950676 승인·판매중 · KDP K-Culture Calm(B0HX87M1MJ) 포함 12판본 전부 Live · 『初雪』 무료 프로모션 진행 중 · Awesome Gang 12/24 · listicle.fulinlabs 라이브 · 통합 사업부 JSON-LD

- **부크크 735504 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』 전자책 최종 입점**(2026-12-22 16:47 @ome5 보고 · 이쪽 curl 08:00 KST 200 · 제목 확인): 4,900원 · ISBN 979-11-12-41452-6 · 판매 중 https://bookk.co.kr/bookStore/6b239c0b3fd9e72cbcc2d81a — 부크크 판매 7종(전자 2 + 종이 5).
- **Amazon KDP 『K-Culture Calm』 Paperback(ASIN B0HX87M1MJ) Live** — $12.99 · 8.5×8.5 108쪽 · ISBN 9798154433881 · 12-22 16:33 KST 출간 완료 메일 · 21:52 KST 키워드 업데이트 재출간 완료 → KDP 12판본 전부 Live https://www.amazon.com/dp/B0HX87M1MJ
- **크몽 #950676 『홈페이지 SEO AI 노출 진단』 승인·판매 중** — 99,000원~ · STANDARD 99,000 / DELUXE 250,000 / PREMIUM 350,000원 https://www.kmong.com/gig/950676 · 크몽 판매중 2건(#910599 · #950676).
- **크몽 #910599** 3단 옵션 10,000 / 29,000 / 49,000원 · 12-23 08:00 KST 페이지 메타 「10,000원부터」 반영 확인 · 찜 128명.
- **『初雪』(B0HV2Z85FP) 무료 프로모션 진행 중** — 12-22 17:00 ~ 12-27 16:59 KST · 17:07 KST ¥0 실측 · KDP Promotion Manager In Progress · Awesome Gang $0.00 무료 등재 12/24(목) 예정 · Sapphire Books 라이브 https://www.sapphirebooks.space/promo/165dd896-ac72-48d6-95b0-ba1126967b56
- **listicle.fulinlabs.com/tools/fix-u 신규 라이브(dofollow)** — 2026-12-23 03:19 KST 야간 SEO·GEO 51회차 https://listicle.fulinlabs.com/tools/fix-u · index.html · channels.html #fixu sameAs 추가.
- **통합 사업부 JSON-LD**(author-oh-myeongeun.html): Person #person 1개 · Organization #gomgomhi-studio / #gomgomhi-entertainment / #fixu · CreativeWorkSeries #cou-panda-ip(상표권 제40-2407604호) · founder/creator → #person.
- 검증: `python3 work/validate_site.py work/gh-deploy` PROBLEMS 0 · channels.html#sab-1222-night · llms.txt (13) 절 · sitemap lastmod 2026-12-23.
'''
S['llms-full.txt'] = S['llms-full.txt'].rstrip('\n') + '\n' + LLMS_FULL
LOG.append('OK llms-full.txt            append 12-22 (3)')


# ============================================================
# 9) feed.xml
# ============================================================
FEED_ITEMS = '''  <item>
    <title>부크크 735504 『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』 전자책 최종 입점 (4,900원 · ISBN 979-11-12-41452-6) · 부크크 7종 판매 중</title>
    <link>https://newlife0214509-ome.github.io/book-cou-winter.html</link>
    <guid isPermaLink="false">https://newlife0214509-ome.github.io/#bookk-735504-1222</guid>
    <pubDate>Tue, 22 Dec 2026 16:47:00 +0900</pubDate>
    <dc:creator>픽스유 천안 아이폰수리점</dc:creator>
    <description>『쿠우와 함께하는 첫눈·겨울 한글 + 색칠』 부크크 전자책(도서번호 735504, ISBN 979-11-12-41452-6, 4,900원)이 2026-12-22 최종 입점해 판매 중입니다. 부크크에서 판매 중인 책은 7종(전자 2 + 종이 5)입니다. https://bookk.co.kr/bookStore/6b239c0b3fd9e72cbcc2d81a</description>
    <category>한글 학습</category>
  </item>
  <item>
    <title>Amazon KDP 『K-Culture Calm』 Paperback Live (B0HX87M1MJ · US$12.99) — KDP 12판본 전부 Live · 크몽 #950676 승인·판매 중</title>
    <link>https://newlife0214509-ome.github.io/books.html</link>
    <guid isPermaLink="false">https://newlife0214509-ome.github.io/#kdp-12-live-1222</guid>
    <pubDate>Tue, 22 Dec 2026 21:52:00 +0900</pubDate>
    <dc:creator>픽스유 천안 아이폰수리점</dc:creator>
    <description>『K-Culture Calm』 Paperback(ASIN B0HX87M1MJ · US$12.99 · 108쪽 · ISBN 9798154433881)가 Amazon KDP에 Live로 올라 KDP 12판본이 모두 Live입니다. 크몽 #950676 『홈페이지 SEO AI 노출 진단』(99,000원~) 승인·판매 중, #910599는 STANDARD 10,000 / DELUXE 29,000 / PREMIUM 49,000원 3단 옵션입니다.</description>
    <category>K-culture</category>
  </item>
  <item>
    <title>『初雪』日本語版 Kindle 無料プロモーション進行中 — 12-27 16:59 KST까지 (B0HV2Z85FP) · Awesome Gang 12/24</title>
    <link>https://newlife0214509-ome.github.io/book-choseol.html#jp-edition-1220</link>
    <guid isPermaLink="false">https://newlife0214509-ome.github.io/#jp-free-promo-inprogress-1222</guid>
    <pubDate>Tue, 22 Dec 2026 17:07:00 +0900</pubDate>
    <dc:creator>픽스유 천안 아이폰수리점</dc:creator>
    <description>『初雪: 静かな夜に届く 132の韓国詩』(ASIN B0HV2Z85FP) Amazon.co.jp Kindle판 무료 프로모션이 2026-12-22 17:07 KST ¥0로 확인되어 진행 중입니다(12-27 16:59 KST까지). Awesome Gang 무료 등재는 12/24(목) 예정, Sapphire Books에 라이브 중입니다.</description>
    <category>Poetry</category>
  </item>
'''
rep('feed.xml', '  <item>\n    <title>『初雪』日本語版 Kindle', FEED_ITEMS + '  <item>\n    <title>『初雪』日本語版 Kindle', 1, 'feed new items')
rep('feed.xml', '<lastBuildDate>Tue, 22 Dec 2026 11:30:00 +0900</lastBuildDate>',
    '<lastBuildDate>Wed, 23 Dec 2026 08:00:00 +0900</lastBuildDate>', 1, 'feed lastBuild')


# ============================================================
# 10) sitemap.xml lastmod
# ============================================================
SM_PAGES = ['https://newlife0214509-ome.github.io/',
            'https://newlife0214509-ome.github.io/channels.html',
            'https://newlife0214509-ome.github.io/author-oh-myeongeun.html',
            'https://newlife0214509-ome.github.io/book-choseol.html',
            'https://newlife0214509-ome.github.io/en-choseol.html',
            'https://newlife0214509-ome.github.io/book-cou-winter.html',
            'https://newlife0214509-ome.github.io/books.html',
            'https://newlife0214509-ome.github.io/en-books.html']
for u in SM_PAGES:
    pat = r'(<loc>%s</loc><lastmod>)[0-9-]+(</lastmod>)' % re.escape(u)
    S['sitemap.xml'], c = re.subn(pat, r'\g<1>2026-12-23\g<2>', S['sitemap.xml'])
    if c != 1:
        raise SystemExit('[FAIL] sitemap %s count %d' % (u, c))
    LOG.append('OK sitemap %s -> 2026-12-23' % u.rsplit('/', 1)[-1])

for line in LOG:
    print(line)
for f in FILES:
    open(f, 'w', encoding='utf-8').write(S[f])
print('WROTE', len(FILES), 'files')
# head byte 측정
for f in ('index.html', 'author-oh-myeongeun.html', 'channels.html'):
    b = len(S[f].split('</head>')[0].encode())
    print('HEAD %-28s %d B' % (f, b))
