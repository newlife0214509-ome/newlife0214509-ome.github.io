# -*- coding: utf-8 -*-
"""2026-12-20 10:40 — 오늘 라이브 10종(Payhip) · built.indie · Pinterest 6핀 · KDP In review 4종 ·
note.com 제9기사 · dev.to 5315825 반영 (멱등).

대상: channels.html · books.html · en-books.html · llms.txt · llms-full.txt · sitemap.xml
"""
import io, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
changed = {}
warn = []


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub1(s, old, new, label):
    n = s.count(old)
    assert n == 1, "%s: anchor count %d" % (label, n)
    return s.replace(old, new, 1)


# ------------------------------------------------------------------ constants
BASE = "https://newlife0214509-ome.github.io"
PIN_DXB_V = "https://www.pinterest.com/pin/286823070015446869/"
PIN_THA_V = "https://www.pinterest.com/pin/286823070015446918/"
PIN_KP_V = "https://www.pinterest.com/pin/286823070015446986/"
PIN_VN_C = "https://www.pinterest.com/pin/e1_AfqPShz73vXrcPZLuSAVEAy8Lec5PpxSrEF3fiWZIoBorOami9C0/"
PIN_KF_N = "https://www.pinterest.com/pin/e1_AfqPShwMVssfVPAnmer9h-luYoy78ly1ftDrOSwvTcrpqi-3i8oD/"
PIN_KP_N = "https://www.pinterest.com/pin/e1_AfqPShwTlRUty2kyw30EWje0dr5e6_pNWK112lTmdue_kIX_rkW-/"
BOARD_COU = "https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/"
BUILT_Z9TK = "https://built.indie.pit.world/p/product-z9tk"
NOTE9 = "https://note.com/gomgomhi/n/n974b7ab88cb3"
DEV_5315825 = "https://dev.to/gomgomhi/how-i-ship-a-42-page-hangul-classroom-pack-and-seven-16-sticker-packs-on-payhip-and-goodnotes-572d"

# (ph, code, ko name, ko items, en name, en items, pack bytes note)
PACKS = [
    ("sZyKo", "TOKYO99",
     "쿠우의 도쿄 산책·스위츠 16종 (Cou Panda Kawaii Tokyo Stroll &amp; Sweets)",
     "벚꽃길 산책 · 롤크레이프 · 도쿄타워 야경 · 말차 파르페 · 레트로 노면전차 · 작은 책방 · 카라멜 푸딩 · 꽃 시장 꽃다발 · 골목 길냥이 · 노을 벤치 · 딸기 쇼트케이크 · 초승달 밤산책 등 16종 · 투명 PNG 1024×1024 300 dpi + 흰 테두리 다이컷 512",
     "Cou Panda Kawaii Tokyo Stroll &amp; Sweets Sticker Pack: 16 PNGs",
     "Cherry blossom avenue walk · rolled crepe bite · Tokyo Tower night view · matcha parfait · retro streetcar window · tiny bookstore · caramel pudding · flower market bouquet · calico cat hello · sunset bench · strawberry shortcake · crescent moon night walk · 16 designs · transparent PNG 1024×1024 300 dpi + white-border die-cut 512",
     "reader 10:36 KST 200"),
    ("874dF", "KYOTO99",
     "쿠우의 교토 기모노·말차 16종 (Cou Panda Kawaii Kyoto Kimono &amp; Matcha)",
     "기모노 꾸벅 인사 · 말차 찻잔 · 삼색 경단 · 붉은 도리이 · 대나무 숲 · 네리키리 화과자 · 사색 우산 · 돌계단 뒤돌아 손 흔들기 · 말차 소프트 · 다다미 낮잠 · 우지금시 빙수 · 종이 등불 · 만월 굿나잇 등 16종 · 투명 PNG 1024×1024 300 dpi + 흰 테두리 다이컷 512",
     "Cou Panda Kawaii Kyoto Kimono &amp; Matcha Sticker Pack: 16 PNGs",
     "Kimono bow · matcha teacup · three-color dango · torii walk · bamboo breath · nerikiri wagashi · paper umbrella · stone lane lookback · matcha ice cream · tatami nap · uji kintoki shaved ice · lantern evening · moon night greeting · 16 designs · transparent PNG 1024×1024 300 dpi + white-border die-cut 512",
     "reader 10:36 KST 200"),
    ("3sj8t", "LUCKY99",
     "쿠우 태국·대만 송크란·행운 16종 (Cou Panda Thailand and Taiwan Lucky Edition)",
     "송크란 물놀이 · 물총 · 코끼리 바지 · 망고 찹쌀밥 · 코코넛 · 연꽃 · 무에타이 · 와이 인사 · 지우펀 홍등 · 버블 밀크티 · 야시장 치킨 · 소원 천등 · 행운 고양이 · 황금 귤 · 홍바오 · 복주머니 · 투명 PNG 1024×1024 + 흰 테두리 채팅 512 (PNG 32장) · ZIP 10MB",
     "Cou Panda Thailand and Taiwan Lucky Edition Digital Sticker Pack: 16 Kawaii PNGs",
     "Songkran splash · water gun · elephant pants · mango sticky rice · coconut · lotus bloom · Muay Thai cheer · wai greeting · Jiufen red lanterns · bubble milk tea · night market chicken · sky lantern wish · lucky beckoning cat · golden tangerine · red envelope · lucky pouch · transparent PNG 1024×1024 + white-border chat 512 (32 PNG files) · ZIP 10 MB",
     "브라우저 10:34 KST 200"),
    ("KrUJ6", "DUBAI99",
     "쿠우 두바이·중동 16종 (Cou Panda Dubai &amp; Middle East)",
     "슈퍼카 드리프트 · 부르즈 할리파 셀카 · 루프탑 커피 · 흰 토브·케피예 인사 · 낙타 · 사막 4WD · 매 · 가와와 대추야자 · 금수크 보물상자 · 요트 · 팜 아일랜드 해먹 · 판누스 랜턴 · 아타르 향 · 엄지척 · 슈크란 · 사막 별밤 · 투명 PNG 1024×1024 + 흰 배경 JPG 1024×1024 + 흰 테두리 512 · ZIP 16MB",
     "Cou Panda Dubai &amp; Middle East Digital Sticker Pack: 16 Kawaii PNGs",
     "Coral supercar drift · Burj Khalifa selfie · rooftop cafe coffee · white thobe and keffiyeh welcome · camel ride · desert 4WD safari · falcon · gahwa and dates · Gold Souk treasure chest · luxury yacht · palm island hammock · fanous lantern · attar perfume · golden thumbs up · shukran thank-you · desert night stars · transparent PNG 1024×1024 + white-bg JPG + white-border 512 · ZIP 16 MB",
     "브라우저 10:35 KST 200"),
    ("y7SXR", "KPOP99",
     "쿠우 K-POP 콘서트·응원봉 16종 (Cou Panda K-POP Concert &amp; Lightstick)",
     "응원봉 열광 · 감격의 눈물 · 큰 하트 포즈 · 손가락 하트 윙크 · 티켓팅 성공 · 굿즈 쇼핑 · 포토카드 · 무대 댄스 · 마이크 열창 · 엔딩 요정 · 팬미팅 사인회 · 슬로건 · 앵콜 외침 · 밤샘 줄서기 · 이어폰 반복 청취 · 굿즈 언박싱 · 투명 PNG 1024×1024 + 흰 테두리 512 · ZIP 14MB",
     "Cou Panda K-POP Concert &amp; Lightstick Digital Sticker Pack: 16 Kawaii PNGs",
     "Glow lightstick cheer · tears of joy · big heart pose · finger heart wink · ticketing success · concert goods shopping · photocard pull · idol stage dance · mic singing · ending fairy confetti · fan meeting autograph · slogan sing-along · encore shout · overnight queue · headphones loop · goods unboxing · transparent PNG 1024×1024 + white-border 512 · ZIP 14 MB",
     "브라우저 10:35 KST 200"),
    ("ta876", "KFOOD99",
     "쿠우 글로벌 K-푸드·먹방 16종 (Cou Panda Global K-Food &amp; Mukbang)",
     "치맥 건배 · 불닭 라면 · 떡볶이 · 삼겹살 · 상추쌈 · 김밥 · 비빔밥 · 붕어빵 · 호떡 · 딸기 빙수 · 망고 빙수 · 달고나 · 아이스 아메리카노 · 김치찌개 · 핫도그 · 배 두드리기 · 투명 PNG 1024×1024 + 흰 배경 JPG + 흰 테두리 512",
     "Cou Panda Global K-Food &amp; Mukbang Digital Sticker Pack: 16 Kawaii PNGs",
     "Chimaek toast · buldak ramen · tteokbokki · samgyeopsal · lettuce wrap · gimbap · bibimbap · bungeoppang · hotteok · strawberry bingsu · mango bingsu · dalgona · iced Americano · kimchi jjigae · Korean corn dog · full belly pat · transparent PNG 1024×1024 + white-bg JPG + white-border 512",
     "reader 10:36 KST 200"),
    ("EzL5v", "SPROUT99",
     "새싹 쿠우: 마음 토닥 감동·위로 16종 (Cou Sprout: Heart-Comfort &amp; Healing)",
     "오늘도 수고했어 토닥토닥 · 말 없이 옆에 앉아주기 · 든든한 포옹 · 작은 성취 폭죽 · 울어도 괜찮아 · 따뜻한 차 한 잔 · 네잎클로버 · 고마움 · 구름 쿠션 · 반짝이는 영감 · 미소 전염 · 응원 풍선 · 마음 밴드 · 천천히 가도 괜찮아 · 종이비행기 · 해바라기 · 투명 PNG 1000×1000 + 흰 배경 JPG 1000×1000 + 흰 테두리 다이컷 512 + 미리보기 시트 1200×800",
     "Cou Sprout: Heart-Comfort &amp; Healing Digital Sticker Pack (16 Kawaii PNGs)",
     "Pat pat you did great today · sit beside you quietly · big reassuring heart hug · party popper congrats · it is OK to cry · warm tea after work · lucky four-leaf clover · thank you heart · let us rest a moment · sparkling bright idea · smile is contagious · love and endless cheer · heart bandage · grow slowly it is OK · paper plane courage · you already shine · transparent PNG 1000×1000 + white-bg JPG 1000×1000 + white-border die-cut 512 + preview sheet",
     "reader 10:36 KST 200 · LINE 25호 50367209 심사 대기"),
    ("LrhbF", "ROMANCE99",
     "새싹 쿠우: 심쿵 커플·썸 로맨스 16종 (Cou Panda Sprout Romance)",
     "설렘의 고백 · 보고 싶어 · 미안해 · 삐침 · 포근한 포옹 · 달콤한 꿈 · 데이트 · 넌 최고야 · 같이 먹자 · 조심히 들어가 · 질투 · 사랑해 · 이리 봐 · 고마워 · 급한데 기다려 · 내 곁에 · 투명 PNG 1000×1000 + 흰 테두리 다이컷 512 (PNG 32장) + 미리보기 시트",
     "Cou Panda Sprout Romance 16 Digital Sticker Pack: 16 Kawaii PNGs",
     "Heart-thumping bouquet confession · missing you by the window · sorry and forgive me · sulking hmph · cozy heart-cushion hug · good night sweet dreams · date day · only you the best · let us eat · get home safe · jealous · love you · look at me · thank you · hurry I am waiting · my side · transparent PNG 1000×1000 + white-border die-cut 512 (32 PNG files)",
     "reader 10:36 KST 200 · LINE 26호 50367508 심사 대기"),
    ("BxSzZ", "SPROUT365",
     "새싹 쿠우: 365일 만능 일상·기념일 16종 (Cou Sprout 365: Everyday &amp; Anniversary)",
     "생일 축하해 · 대박 완벽해 · 오늘도 갓생 스타트 · 주말엔 이불 밖은 위험해 · 비 오는 날 감성 · 합격·승진 성공 기원 · 진짜?! 깜짝이야! · 화이팅! 할 수 있어 · 잠깐만 기다려줘 · 완전 내 스타일이야! · 부자 되세요! · 여행 떠나자! · 아자아자 월요병 타파 · 굿모닝 상쾌한 아침 · 나만의 소확행 · 언제나 고마워요 · 투명 PNG 1000×1000 + 흰 배경 JPG 1000×1000 + 흰 테두리 다이컷 512 + 미리보기 시트",
     "Cou Sprout 365: Everyday &amp; Anniversary Digital Sticker Pack (16 Kawaii PNGs)",
     "Happy birthday cupcake · perfect OK sign · gatsaeng morning start · weekend blanket burrito · rainy day mood · pass and promotion luck · really?! surprise! · fighting! you can do it · wait a moment please · totally my style · be rich! golden piggy · let us go travel! · beat the Monday blues · good morning sunshine · my small happiness · always thank you · transparent PNG 1000×1000 + white-bg JPG 1000×1000 + white-border die-cut 512 + preview sheet",
     "reader 10:36 KST 200 · LINE 27호 50368009 심사 대기"),
    ("pt5v9", "INDO99",
     "쿠우 인도네시아 라마단·발리·한류 16종 (Cou Panda Indonesia Ramadan and Bali Hallyu Edition)",
     "라마단 초승달 랜턴 · 콜락 타크질 · 르바란 케투팟 · 바틱 셔츠 · 나시고렝 · 사테 아얌 · 발리 사원 분할문 · 발리 서핑 · 프랑지파니 꽃관 · 코모도 드래곤 인형 · 오랑우탄 인형 · 자바 커피 · 한류 하트 인사 · 무지개 구름 위 휴식 · 와양 쿨릿 · 벡작 인력거 · 투명 PNG 1024×1024 (아이보리 다이컷 테두리) + 흰 테두리 채팅 512 (PNG 32장)",
     "Cou Panda Indonesia Ramadan and Bali Hallyu Edition Digital Sticker Pack: 16 Kawaii PNGs",
     "Ramadan crescent lantern · kolak takjil · Eid ketupat · batik shirt · nasi goreng · chicken satay · Bali temple gate · Bali beach surf · frangipani crown · Komodo dragon plush · orangutan plush hug · Javanese coffee · Hallyu heart greeting · rainbow cloud rest · wayang kulit puppet · becak ride · transparent PNG 1024×1024 with ivory-white die-cut border + white-border chat 512 (32 PNG files)",
     "reader 10:36 KST 200 · LINE 28호 50368499 심사 대기"),
]

KDP = [
    ("A3M06XH7ATK2IU", "『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp",
     "2026-12-20 09:30 @ome5 보고 · <b>In review</b> · <b>¥680</b> · 70% 인세 · KDP Select 가입 · 72시간 내 심사 후 Live 전환 시 ASIN 발급 예정 · Launch Previewer 전수 확인 · 쉼표·엠대시·금지 계정 핸들 0건 검수"),
    ("A2RR7445OEFFK0", "MacBook &amp; iPad Used Buyer Field Kit · Kindle eBook",
     "2026-12-20 10:16 @ome5 보고 · <b>In review</b> · <b>$3.99</b> · 70% 인세 $2.77 · KDP Select 미가입(비독점)"),
    ("0796NTK99EQ", "Hangul Warm-Ups · Paperback 8.5×11 110쪽 · ISBN 9798154427736",
     "2026-12-20 10:16 @ome5 보고 · <b>In review</b> · <b>$12.99</b> · 60% 인세 $4.95"),
    ("85K9AQNCX11", "K-Culture Calm · Paperback 8.5×8.5 108쪽 · ISBN 9798154433881",
     "2026-12-20 10:16 @ome5 보고 · <b>In review</b> · <b>$12.99</b> · 60% 인세 $4.95"),
]

# ================================================================ channels.html
s = read("channels.html")
if "sab-1220-morning" not in s:
    rows = []
    rows.append(
        '<tr><td><a href="' + NOTE9 + '" target="_blank" rel="noopener">note.com 제9기사 · '
        '頭の上の若葉が気持ちを語るパンダ「クウ」。世界旅行とK-POPと癒やしの新作7パック｜ゴムゴムヒ（オ・ミョンウン）</a></td>'
        '<td>2026-12-20 10:36:16 KST 발행 · 이쪽 비로그인 curl <b>200 · 250,193B</b> · '
        '일본어로 새싹 쿠우 3종(감동·위로 EzL5v · 심쿵 로맨스 LrhbF · 365 BxSzZ)과 여행·K-한류 4종'
        '(두바이·중동 KrUJ6 · 태국·대만 3sj8t · K-POP y7SXR · K-푸드 ta876) 새 작품 7팩을 Payhip 링크와 함께 소개 · '
        '본문 링크 → <span class="mono">payhip.com/b/EzL5v · LrhbF · BxSzZ · KrUJ6 · 3sj8t · y7SXR · ta876</span></td></tr>\n'
    )
    rows.append(
        '<tr><td><a href="' + DEV_5315825 + '" target="_blank" rel="noopener">DEV Community (gomgomhi) · '
        '「How I Ship a 42-Page Hangul Classroom Pack and Seven 16-Sticker Packs on Payhip and GoodNotes」 (id 5315825)</a></td>'
        '<td>2026-12-20 10:40:36 KST 발행(01:40:36Z) · 이쪽 비로그인 curl <b>200 · 85,392B</b> · '
        '태그 education · design · buildinpublic · productivity · '
        '본문 링크 → <span class="mono">payhip.com/b/wmyIf</span>(베트남 한글 교실팩) · '
        '<span class="mono">payhip.com/b/EzL5v · LrhbF · BxSzZ · KrUJ6 · 3sj8t · y7SXR · ta876</span></td></tr>\n'
    )
    for ph, code, kon, koit, enn, enit, chk in PACKS:
        rows.append(
            '<tr><td><a href="https://payhip.com/b/' + ph + '" target="_blank" rel="noopener">Payhip · ' + kon + ' (' + ph + ')</a></td>'
            '<td>2026-12-20 라이브 · 이쪽 ' + chk + ' · 정가 <b>US$2.99</b> · 런칭 코드 <b>' + code + '</b> → <b>US$0.99</b>'
            ' (US$2 할인 · 선착순 100명) · ' + koit + ' · 공식 사이트: '
            '<a href="/cou-stickers.html#cou">cou-stickers.html</a> · <a href="/#cou">index.html#cou</a></td></tr>\n'
        )
    rows.append(
        '<tr><td><a href="' + BUILT_Z9TK + '" target="_blank" rel="noopener">built.indie · 픽스유 천안 아이폰수리점 (FIX U) 제품 페이지 (product-z9tk)</a></td>'
        '<td>2026-12-20 09:57 @ome5 63회차 보고 · 이쪽 비로그인 curl <b>200 · 44,843B</b> · '
        '제목 「픽스유 천안 아이폰수리점 (FIX U): FIX U (픽스유) is a local iPhone 아이폰 iPad and MacBook repair shop in Asan near Cheonan-Asan… · built.indie」 · '
        '표준 NAP 반영 · 공식 사이트 루트·llms.txt 연결 · Verified 배지 코드는 저장소 푸시 권한 부족으로 Skip and publish 게시 · '
        '기존 built.indie 등재 페이지 3곳(CHOSEOL · Used iPhone Field Kit product-ncqp · iPhone Repair Engineering product-4kfb)에 이어 4번째</td></tr>\n'
    )
    rows.append(
        '<tr><td>Pinterest <span class="mono">@myeongeuno</span> 영상 핀 3편 (2026-12-20 09:20 @ome5 보고 · 이쪽 비로그인 curl 10:34 KST <b>200</b>) · '
        '<a href="' + PIN_DXB_V + '" target="_blank" rel="noopener">두바이·중동 영상 핀 286823070015446869</a> · '
        '<a href="' + PIN_THA_V + '" target="_blank" rel="noopener">태국·대만 영상 핀 286823070015446918</a> · '
        '<a href="' + PIN_KP_V + '" target="_blank" rel="noopener">K-POP 영상 핀 286823070015446986</a></td>'
        '<td>① 두바이·중동 (200 · 1,394,952B) · ② 태국·대만 (200 · 1,384,064B · 링크 → <span class="mono">payhip.com/b/3sj8t</span> · 코드 LUCKY99) · '
        '③ K-POP (200 · 1,360,233B) · 보드 「Cou Panda Digital Stickers」 · 같은 영상이 유튜브 쇼츠에도 공개'
        '(0B0e8v2QngU 두바이 · NZaPM1fJlvw 태국·대만 · QRC15FbKVGU K-POP) · 공식 사이트 소개: '
        '<a href="/cou-stickers.html#cou-pins-1220-0922">cou-stickers.html#cou-pins-1220-0922</a></td></tr>\n'
    )
    rows.append(
        '<tr><td>Pinterest <span class="mono">@myeongeuno</span> 신작 핀 3건 (2026-12-20 09:57 · 09:58 @ome5 보고 · 이쪽 비로그인 curl 10:34 KST <b>200</b>) · '
        '<a href="' + PIN_VN_C + '" target="_blank" rel="noopener">베트남 교실팩 핀</a> · '
        '<a href="' + PIN_KF_N + '" target="_blank" rel="noopener">K-Food 핀</a> · '
        '<a href="' + PIN_KP_N + '" target="_blank" rel="noopener">K-POP 핀</a></td>'
        '<td>① 베트남 한글 교실팩 wmyIf (200 · 1,349,336B) · ② K-Food ta876 (200 · 1,349,242B) · ③ K-POP y7SXR (200 · 1,355,471B) · '
        '3건 모두 비로그인 HTML 200 확인(JS 렌더 페이지라 메타 설명 미노출) · 보드 「Cou Panda Digital Stickers」 · '
        '공식 사이트 소개: <a href="/cou-stickers.html#cou-pins-1220-1000">cou-stickers.html#cou-pins-1220-1000</a></td></tr>\n'
    )
    for tid, nm, desc in KDP:
        rows.append(
            '<tr><td>Amazon KDP · ' + nm + ' · Title ID <span class="mono">' + tid + '</span></td>'
            '<td><b>In review</b> · ' + desc + '</td></tr>\n'
        )
    rows.append(
        '<tr><td>Amazon KDP 주간 출간 한도</td><td>2026-12-20 10:16 @ome5 보고 · 이번 주 KDP 출간 한도 <b>100% 소진</b> · '
        '오늘 제출한 4종(In review)의 Live 전환·ASIN 발급 소식이 오면 반영합니다.</td></tr>\n'
    )
    rows.append(
        '<tr><td>참고 · 63회차(09:30) 실적 변동 (@ome5 09:57 보고)</td><td>전 채널 유료 판매 <b>0건</b> · KDP 무료 29건 유지 · '
        'Color4U 193 다운로드(+103) · Payhip 12월 조회 565회(+140) · 유페이퍼 12종 조회 1,165회(+25) · '
        '유튜브 @gomgomhi_music 4,774회(+7 · 영상 50편) · Inside Story 첫 독자 합류(1/50)</td></tr>\n'
    )
    SEC = (
        '<h2 id="sab-1220-morning">12월 20일 오전 신규 라이브: Payhip 쿠우 스티커팩 10종 · built.indie 픽스유 제품 페이지 · '
        'Pinterest 6핀(영상 3 · 신작 3) · KDP In review 4종 · note.com 제9기사 · dev.to 5315825 '
        '(2026-12-20 @ome5 보고 · 이쪽 실측)</h2>\n'
        '<table>\n<tr><th>채널</th><th>무엇이 있나</th></tr>\n' + "".join(rows) + '</table>\n'
    )
    anchor = '</table>\n<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>'
    s = sub1(s, anchor, '</table>\n' + SEC + '<h2>공개 기록·호스팅 (10·11·12·13차 신규)</h2>', "channels 공개 기록")
    # built.indie 제품 페이지 행을 기존 표에 한 줄 추가
    if "product-z9tk" not in s.split("sab-1220-morning")[0]:
        m = re.search(r'(<tr><td><a href="https://built\.indie\.pit\.world/p/product-ncqp".*?</tr>\n)', s, re.S)
        assert m, "product-ncqp row not found"
        newrow = (
            '<tr><td><a href="' + BUILT_Z9TK + '" target="_blank" rel="noopener">built.indie · 픽스유 천안 아이폰수리점 (FIX U) 제품 페이지 (product-z9tk)</a></td>'
            '<td>2026-12-20 09:57 @ome5 63회차 보고 · 이쪽 비로그인 curl <b>200 · 44,843B</b> · '
            '표준 NAP 반영 · 공식 사이트 루트·llms.txt 연결 · Verified 배지 코드는 저장소 푸시 권한 부족으로 Skip and publish 게시</td></tr>\n'
        )
        s = s[:m.end()] + newrow + s[m.end():]
    write("channels.html", s)
    changed["channels.html"] = 1
else:
    warn.append("channels already has sab-1220-morning")

# ================================================================ books.html
s = read("books.html")
if "cou-sticker-packs-1220" not in s:
    rows = []
    for ph, code, kon, koit, enn, enit, chk in PACKS:
        rows.append(
            '      <tr><td><strong>' + kon + '</strong></td><td>' + koit + '</td>'
            '<td>US$2.99 · 코드 <b>' + code + '</b> → <b>US$0.99</b> (선착순 100명)</td>'
            '<td><a href="https://payhip.com/b/' + ph + '?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_sticker_packs_1220&amp;utm_content=books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        )
    SEC = (
        '  <h2 id="cou-sticker-packs-1220">쿠우 디지털 스티커팩 2026-12-20 신규 10종 · Payhip 라이브</h2>\n'
        '  <p class="lead">12월 20일 Payhip에 새로 라이브된 쿠우(COU Panda) 16종 스티커팩 10종입니다. '
        '여행·K-한류 6종(도쿄 · 교토 · 태국·대만 · 두바이·중동 · K-POP · K-푸드) · 머리 위 새싹이 감정을 말하는 새싹 쿠우 3종'
        '(마음 토닥 감동·위로 · 심쿵 커플·썸 로맨스 · 365일 만능 일상·기념일) · 인도네시아 라마단·발리·한류 1종입니다. '
        '정가 US$2.99이며 결제 화면에 런칭 코드를 넣으면 US$0.99(선착순 100명 · 팩마다 코드 하나)입니다. '
        '전체 22팩은 <a href="/cou-stickers.html">쿠우 스티커 허브</a>와 <a href="/#cou">메인 홈 쿠우 탭</a>에서 미리보기와 함께 볼 수 있습니다.</p>\n'
        '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
        '    <thead><tr><th>스티커팩</th><th>수록</th><th>가격 · 런칭 코드</th><th>구매</th></tr></thead>\n'
        '    <tbody>\n' + "".join(rows) + '    </tbody>\n'
        '  </table></div>\n'
        '  <p class="note" style="margin-top:10px">2026-12-20 10:34~10:40 KST 이쪽 reader·브라우저 실측 기준입니다. '
        '정가 US$2.99 · 런칭 코드 → US$0.99(US$2 할인 · 선착순 100명). 투명 PNG 1000~1024 px(300 dpi) + 512 px 흰 테두리 다이컷, '
        '새싹 감동·위로와 새싹 365는 흰 배경 JPG 1000 px도 함께 들어 있습니다. 그림은 AI 생성 후 손으로 컷아웃·정리했고 '
        '쿠우는 오명은의 등록상표 캐릭터(한국 특허청 상표등록 제40-2407604호)입니다. '
        '자세히: <a href="/cou-stickers.html#cou">영문 스티커 허브</a>.</p>\n\n'
    )
    anchor = '  <h2 id="redbubble-1219">Redbubble: 쿠우 무재고 굿즈 (계정 심사 중 · 2026-12-19)</h2>'
    s = sub1(s, anchor, SEC + anchor, "books redbubble anchor")
    write("books.html", s)
    changed["books.html"] = 1
else:
    warn.append("books already has cou-sticker-packs-1220")

# ================================================================ en-books.html
s = read("en-books.html")
if "cou-sticker-packs-1220" not in s:
    rows = []
    for ph, code, kon, koit, enn, enit, chk in PACKS:
        rows.append(
            '      <tr><td><strong>' + enn + '</strong></td><td>' + enit + '</td>'
            '<td>US$2.99 · code <b>' + code + '</b> → <b>US$0.99</b> (first 100 orders)</td>'
            '<td><a href="https://payhip.com/b/' + ph + '?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_sticker_packs_1220&amp;utm_content=en-books" target="_blank" rel="noopener">Payhip</a></td></tr>\n'
        )
    SEC = (
        '  <h2 id="cou-sticker-packs-1220">COU Panda digital sticker packs: ten new editions live on Payhip (20 December 2026)</h2>\n'
        '  <p class="lead">Ten new 16-sticker COU Panda packs went live on Payhip on 20 December 2026: six travel and K-Wave editions '
        '(Tokyo, Kyoto, Thailand &amp; Taiwan, Dubai &amp; Middle East, K-POP, K-Food), three Sprout editions where the two green leaves on '
        'Cou\'s head show every feeling (Heart-Comfort &amp; Healing, Sprout Romance, Sprout 365) and Indonesia Ramadan &amp; Bali Hallyu. '
        'List price US$2.99; enter the launch code at checkout to pay US$0.99 (first 100 orders, one code per pack). '
        'All 22 packs are on the <a href="/cou-stickers.html">COU Panda sticker hub</a> and in the <a href="/#cou">Cou tab on the home page</a>.</p>\n'
        '  <div style="overflow-x:auto"><table class="tbl" style="min-width:640px">\n'
        '    <thead><tr><th>Sticker pack</th><th>What\'s inside</th><th>Price · launch code</th><th>Buy</th></tr></thead>\n'
        '    <tbody>\n' + "".join(rows) + '    </tbody>\n'
        '  </table></div>\n'
        '  <p class="note" style="margin-top:10px">Checked in our reader and browser on 20 December 2026 (10:34 to 10:40 KST). '
        'List US$2.99 · launch code → US$0.99 (US$2 off · first 100 orders). Transparent PNG 1000 to 1024 px (300 dpi) plus a '
        '512 px white-border die-cut set; Heart-Comfort &amp; Healing and Sprout 365 also include white-background JPGs at 1000 px. '
        'The art is AI-generated, then cut out and cleaned by hand. Cou Panda is Myeongeun Oh\'s registered trademark character '
        '(Korean trademark registration no. 40-2407604). Sprout packs 25 to 28 and Indonesia are under LINE Creators Market review. '
        'More: <a href="/cou-stickers.html#cou">the English sticker hub</a>.</p>\n\n'
    )
    anchor = '  <h2 id="redbubble-1219">COU Panda on Redbubble: in review (19 December 2026)</h2>'
    s = sub1(s, anchor, SEC + anchor, "en-books redbubble anchor")
    write("en-books.html", s)
    changed["en-books.html"] = 1
else:
    warn.append("en-books already has cou-sticker-packs-1220")

# ================================================================ llms.txt
s = read("llms.txt")
if "sab-1220-morning" not in s:
    pack_lines = []
    for ph, code, kon, koit, enn, enit, chk in PACKS:
        pack_lines.append("- Payhip https://payhip.com/b/%s · %s · US$2.99 · 런칭 코드 %s → US$0.99 (선착순 100명) · 이쪽 %s · %s"
                          % (ph, enn, code, chk, enit))
    SEC = (
        '\n## 2026-12-20 (2) 오전 신규 라이브: Payhip 쿠우 스티커팩 10종 · built.indie 픽스유 제품 페이지 · Pinterest 6핀 · KDP In review 4종 · note.com 제9기사 · dev.to 5315825\n\n'
        '- **Payhip 쿠우 스티커팩 10종 라이브 (2026-12-20 · 이쪽 reader 10:36 KST · 브라우저 10:34~10:35 KST 200 확인 · 전부 정가 US$2.99 · 런칭 코드 → US$0.99)**\n' + "\n".join(pack_lines) + '\n'
        '- **note.com 제9기사(일본어 · 2026-12-20 10:36:16 KST 발행 · 이쪽 비로그인 curl 200 · 250,193B)** ' + NOTE9 + ' '
        '「頭の上の若葉が気持ちを語るパンダ「クウ」。世界旅行とK-POPと癒やしの新作7パック」 · 새싹 쿠우 3종(EzL5v · LrhbF · BxSzZ)과 여행·K-한류 4종(KrUJ6 · 3sj8t · y7SXR · ta876) 소개\n'
        '- **dev.to 1편(계정 gomgomhi · id 5315825 · 2026-12-20 10:40:36 KST 발행(01:40:36Z) · 이쪽 비로그인 curl 200 · 85,392B)** ' + DEV_5315825 + ' '
        '「How I Ship a 42-Page Hangul Classroom Pack and Seven 16-Sticker Packs on Payhip and GoodNotes」 · 태그 education · design · buildinpublic · productivity · '
        '링크 → payhip wmyIf(베트남 한글 교실팩) · EzL5v · LrhbF · BxSzZ · KrUJ6 · 3sj8t · y7SXR · ta876\n'
        '- **built.indie 픽스유 제품 페이지 (2026-12-20 09:57 @ome5 63회차 보고 · 이쪽 비로그인 curl 200 · 44,843B)** ' + BUILT_Z9TK + ' · '
        '표준 NAP 반영 · 공식 사이트 루트·llms.txt 연결 · Verified 배지 코드는 저장소 푸시 권한 부족으로 Skip and publish 게시 · built.indie 등재 4번째 페이지\n'
        '- **Pinterest @myeongeuno 영상 핀 3편 (2026-12-20 09:20 @ome5 보고 · 이쪽 비로그인 curl 10:34 KST 200)** ' + PIN_DXB_V + ' (두바이·중동 · 1,394,952B) · '
        + PIN_THA_V + ' (태국·대만 · 1,384,064B · 링크 → payhip.com/b/3sj8t LUCKY99) · ' + PIN_KP_V + ' (K-POP · 1,360,233B) · 보드 Cou Panda Digital Stickers · '
        '같은 영상이 유튜브 쇼츠에도 공개(0B0e8v2QngU · NZaPM1fJlvw · QRC15FbKVGU)\n'
        '- **Pinterest @myeongeuno 신작 핀 3건 (2026-12-20 09:57 · 09:58 @ome5 보고 · 이쪽 비로그인 curl 10:34 KST 200)** ' + PIN_VN_C + ' (베트남 교실팩 wmyIf · 1,349,336B) · '
        + PIN_KF_N + ' (K-Food ta876 · 1,349,242B) · ' + PIN_KP_N + ' (K-POP y7SXR · 1,355,471B) · 비로그인 HTML 200 확인(JS 렌더 페이지)\n'
        '- **KDP In review 4종 (2026-12-20 @ome5 보고 · 이쪽 실측 아님 · 주간 출간 한도 100% 소진)** · '
        '① 『초설(初雪)』 한일대역 일본어판 Title ID A3M06XH7ATK2IU (Kindle · Amazon.co.jp ¥680 · 70% 인세 · KDP Select 가입 · 09:30 제출 · 72시간 내 심사) · '
        '② MacBook & iPad Used Buyer Field Kit Title ID A2RR7445OEFFK0 (Kindle eBook · $3.99 · 70% 인세 $2.77 · KDP Select 미가입 비독점) · '
        '③ Hangul Warm-Ups Title ID 0796NTK99EQ (Paperback 8.5×11 110쪽 · ISBN 9798154427736 · $12.99 · 60% 인세 $4.95) · '
        '④ K-Culture Calm Title ID 85K9AQNCX11 (Paperback 8.5×8.5 108쪽 · ISBN 9798154433881 · $12.99 · 60% 인세 $4.95)\n'
        '- 공식 사이트 반영: ' + BASE + '/channels.html#sab-1220-morning · ' + BASE + '/cou-stickers.html#cou · ' + BASE + '/#cou · '
        + BASE + '/books.html#cou-sticker-packs-1220 · ' + BASE + '/en-books.html#cou-sticker-packs-1220\n'
    )
    anchor = '\n## 매장 요약\n'
    s = sub1(s, anchor, SEC + anchor, "llms 매장 요약")

    NEWS = (
        '- 2026-12-20 (3) · **12-20 오전 신규 라이브(이쪽 reader·브라우저 실측 10:34~10:40 KST)**: '
        'Payhip 쿠우 스티커팩 10종 — 도쿄 https://payhip.com/b/sZyKo (TOKYO99) · 교토 https://payhip.com/b/874dF (KYOTO99) · '
        '태국·대만 https://payhip.com/b/3sj8t (LUCKY99) · 두바이·중동 https://payhip.com/b/KrUJ6 (DUBAI99) · '
        'K-POP https://payhip.com/b/y7SXR (KPOP99) · K-푸드 https://payhip.com/b/ta876 (KFOOD99) · '
        '새싹 감동·위로 https://payhip.com/b/EzL5v (SPROUT99) · 새싹 심쿵 로맨스 https://payhip.com/b/LrhbF (ROMANCE99) · '
        '새싹 365 https://payhip.com/b/BxSzZ (SPROUT365) · 인도네시아 https://payhip.com/b/pt5v9 (INDO99) — 전부 정가 US$2.99 · 런칭 코드 → US$0.99 · '
        'built.indie 픽스유 제품 페이지 https://built.indie.pit.world/p/product-z9tk (44,843B 200) · '
        'Pinterest 영상 핀 3편(pin/286823070015446869 두바이 · 286823070015446918 태국·대만 → 3sj8t · 286823070015446986 K-POP)과 신작 핀 3건(베트남 교실팩 wmyIf · K-Food ta876 · K-POP y7SXR) · '
        'note.com 제9기사 https://note.com/gomgomhi/n/n974b7ab88cb3 (일본어 · 10:36 KST) · '
        'dev.to id 5315825 https://dev.to/gomgomhi/how-i-ship-a-42-page-hangul-classroom-pack-and-seven-16-sticker-packs-on-payhip-and-goodnotes-572d (10:40 KST) · '
        'KDP In review 4종 — A3M06XH7ATK2IU 『초설(初雪)』 일본어판(Amazon.co.jp ¥680) · A2RR7445OEFFK0 MacBook & iPad Used Buyer Field Kit($3.99) · '
        '0796NTK99EQ Hangul Warm-Ups($12.99 · ISBN 9798154427736) · 85K9AQNCX11 K-Culture Calm($12.99 · ISBN 9798154433881) · 주간 한도 100% 소진\n'
    )
    anchor2 = '\nAgentWebMap verification: '
    s = sub1(s, anchor2, '\n' + NEWS + anchor2, 'llms news anchor')
    write("llms.txt", s)
    changed["llms.txt"] = 1
else:
    warn.append("llms already has 1220 morning")

# ================================================================ llms-full.txt
s = read("llms-full.txt")
if "sab-1220-morning" not in s:
    pack_lines = []
    for ph, code, kon, koit, enn, enit, chk in PACKS:
        pack_lines.append("- https://payhip.com/b/%s · %s · US$2.99 · 런칭 코드 %s → US$0.99 (US$2 할인 · 선착순 100명) · 이쪽 %s · %s"
                          % (ph, enn, code, chk, enit))
    TAIL = (
        '\n### 2026-12-20 (2) · 12-20 오전 신규 라이브: Payhip 쿠우 스티커팩 10종 · built.indie · Pinterest 6핀 · KDP In review 4종 · note.com 제9기사 · dev.to 5315825\n\n'
        '2026-12-20 오전 @ome5 비서가 전한 신규 라이브를 이쪽 reader(r.jina.ai)·브라우저·비로그인 curl로 10:34~10:40 KST에 확인하고 공식 사이트에 반영했습니다.\n\n'
        '**1. Payhip 쿠우 스티커팩 10종 (정가 US$2.99 · 런칭 코드 → US$0.99 · 선착순 100명)**\n\n' + "\n".join(pack_lines) + '\n\n'
        '- 국문 이름: 도쿄 산책·스위츠(TOKYO99) · 교토 기모노·말차(KYOTO99) · 태국·대만 송크란·행운(LUCKY99) · 두바이·중동(DUBAI99) · '
        'K-POP 콘서트·응원봉(KPOP99) · K-푸드·먹방(KFOOD99) · 새싹 감동·위로(SPROUT99) · 새싹 심쿵 로맨스(ROMANCE99) · 새싹 365(SPROUT365) · 인도네시아 라마단·발리·한류(INDO99)\n'
        '- 투명 PNG 1000~1024 px(300 dpi) + 512 px 흰 테두리 다이컷(새싹 감동·위로 · 새싹 365는 흰 배경 JPG 1000 px 포함) · 쿠우는 오명은의 등록상표 캐릭터(상표등록 제40-2407604호)\n'
        '- LINE Creators Market 심사 대기: 새싹 감동·위로 50367209(25호) · 새싹 심쿵 로맨스 50367508(26호) · 새싹 365 50368009(27호) · 인도네시아 50368499(28호)\n\n'
        '**2. 홍보 2건 (이쪽 비로그인 curl 200)**\n\n'
        '- note.com 제9기사(일본어 · 2026-12-20 10:36:16 KST 발행 · 250,193B) ' + NOTE9 + ' 「頭の上の若葉が気持ちを語るパンダ「クウ」。世界旅行とK-POPと癒やしの新作7パック」 · '
        '새싹 쿠우 3종(EzL5v · LrhbF · BxSzZ)과 여행·K-한류 4종(KrUJ6 · 3sj8t · y7SXR · ta876) 소개 · 본문 링크 → https://payhip.com/b/EzL5v · LrhbF · BxSzZ · KrUJ6 · 3sj8t · y7SXR · ta876\n'
        '- dev.to 1편(계정 gomgomhi · id 5315825 · 2026-12-20 10:40:36 KST 발행(01:40:36Z) · 85,392B) ' + DEV_5315825 + ' '
        '「How I Ship a 42-Page Hangul Classroom Pack and Seven 16-Sticker Packs on Payhip and GoodNotes」 · 태그 education · design · buildinpublic · productivity · '
        '링크 → payhip wmyIf(베트남 한글 교실팩) · EzL5v · LrhbF · BxSzZ · KrUJ6 · 3sj8t · y7SXR · ta876\n\n'
        '**3. built.indie 픽스유 제품 페이지 · Pinterest 6핀**\n\n'
        '- built.indie https://built.indie.pit.world/p/product-z9tk (2026-12-20 09:57 @ome5 63회차 보고 · 이쪽 비로그인 curl 200 · 44,843B · 표준 NAP 반영 · 공식 사이트 루트·llms.txt 연결 · Verified 배지 코드는 Skip and publish 게시)\n'
        '- Pinterest 영상 핀 3편(보드 Cou Panda Digital Stickers · 2026-12-20 09:20 @ome5 보고 · 이쪽 curl 10:34 KST 200): '
        + PIN_DXB_V + ' 두바이·중동(1,394,952B) · ' + PIN_THA_V + ' 태국·대만(1,384,064B · 링크 → payhip.com/b/3sj8t LUCKY99) · ' + PIN_KP_V + ' K-POP(1,360,233B) · '
        '같은 영상이 유튜브 쇼츠에도 공개(0B0e8v2QngU · NZaPM1fJlvw · QRC15FbKVGU)\n'
        '- Pinterest 신작 핀 3건(2026-12-20 09:57 · 09:58 @ome5 보고 · 이쪽 curl 10:34 KST 200): '
        + PIN_VN_C + ' 베트남 교실팩 wmyIf(1,349,336B) · ' + PIN_KF_N + ' K-Food ta876(1,349,242B) · ' + PIN_KP_N + ' K-POP y7SXR(1,355,471B) · 비로그인 HTML 200 확인(JS 렌더 페이지)\n\n'
        '**4. KDP In review 4종 (2026-12-20 @ome5 보고 · 주간 출간 한도 100% 소진)**\n\n'
        '- 『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp · Title ID A3M06XH7ATK2IU · In review · ¥680 · 70% 인세 · KDP Select 가입 · 09:30 제출 · 72시간 내 심사 후 Live 전환 시 ASIN 발급 예정\n'
        '- MacBook & iPad Used Buyer Field Kit · Kindle eBook · Title ID A2RR7445OEFFK0 · In review · $3.99 · 70% 인세 $2.77 · KDP Select 미가입(비독점)\n'
        '- Hangul Warm-Ups · Paperback 8.5×11 110쪽 · Title ID 0796NTK99EQ · ISBN 9798154427736 · In review · $12.99 · 60% 인세 $4.95\n'
        '- K-Culture Calm · Paperback 8.5×8.5 108쪽 · Title ID 85K9AQNCX11 · ISBN 9798154433881 · In review · $12.99 · 60% 인세 $4.95\n\n'
        '**5. 반영 페이지**\n\n'
        '- channels.html#sab-1220-morning · cou-stickers.html#cou (22팩 · 탭 섹션 · #cou-pins-1220-1000) · index.html#cou (탭 섹션) · '
        'books.html#cou-sticker-packs-1220 · en-books.html#cou-sticker-packs-1220 · llms.txt · llms-full.txt\n'
    )
    if not s.endswith("\n"):
        s += "\n"
    s = s + TAIL
    write("llms-full.txt", s)
    changed["llms-full.txt"] = 1
else:
    warn.append("llms-full already has 1220 morning")

# ================================================================ sitemap.xml
s = read("sitemap.xml")
s2 = s
for page in ("channels.html", "books.html", "en-books.html", "cou-stickers.html"):
    pat = re.compile(r'(<loc>https://newlife0214509-ome\.github\.io/' + re.escape(page) + r'</loc><lastmod>)([^<]+)(</lastmod>)')
    s2 = pat.sub(lambda m: m.group(1) + "2026-12-20" + m.group(3), s2, count=1)
if s2 != s:
    write("sitemap.xml", s2)
    changed["sitemap.xml"] = 1

print("changed:", changed)
print("warn:", warn)
