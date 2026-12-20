# -*- coding: utf-8 -*-
"""2026-12-20 쿠우(Cou) 탄생 스토리 + 탭 섹션 HTML 빌더.

index.html(국문)과 cou-stickers.html(영문)이 같은 구조·클래스·스크립트(/assets/cou-tabs.js)를 쓴다.
- 탭: data-cou-tab / data-cou-panel (role=tablist · tab · tabpanel)
- 준비 중 버튼: data-cou-note="<key>" → data-cou-note-for="<key>" 안내를 토글(죽은 링크 0)
- Payhip 링크에는 UTM: utm_source=official_site&utm_medium=referral&utm_campaign=cou_tabs_1220
"""
import html as _html

CAMPAIGN = "cou_tabs_1220"


def pay(url, content, label):
    u = "%s?utm_source=official_site&utm_medium=referral&utm_campaign=%s&utm_content=%s" % (
        url, CAMPAIGN, content)
    return ('<a class="cou-btn pay" href="%s" target="_blank" rel="noopener">%s</a>'
            % (u, label))


def soon(key, label, cls="pay soon"):
    return ('<button type="button" class="cou-btn %s" data-cou-note="%s">%s</button>'
            % (cls, key, label))


def store(label=None):
    return ('<a class="cou-btn store" href="#cou-platform-status">%s</a>'
            % (label or "LINE·OGQ·Stipop"))


def note(key, text):
    return ('<p class="cou-booth-note" data-cou-note-for="%s" hidden>%s</p>' % (key, text))


def card(badge, badge_cls, title, sub, desc, price, status, img, alt, buttons, notes, sq=False):
    parts = ['          <article class="cou-card">']
    if img:
        parts.append('            <figure class="cou-card-img%s"><img src="%s" width="%d" height="%d" loading="lazy" alt="%s"></figure>'
                     % (" sq" if sq else "", img, 900, 900 if sq else 600, _html.escape(alt, quote=True)))
    parts.append('            <div class="cou-card-body">')
    if badge:
        parts.append('              <span class="cou-badge%s">%s</span>' % ((" " + badge_cls) if badge_cls else "", badge))
    parts.append('              <h3>%s<small>%s</small></h3>' % (title, sub))
    parts.append('              <p>%s</p>' % desc)
    if price:
        parts.append('              <p class="cou-price">%s</p>' % price)
    if status:
        parts.append('              <p class="cou-status">%s</p>' % status)
    parts.append('              <div class="cou-btns">%s</div>' % " ".join(buttons))
    for n in notes:
        parts.append('              ' + n)
    parts.append('            </div>')
    parts.append('          </article>')
    return "\n".join(parts)


def short(url, img, alt, label):
    return ('          <a class="cou-short" href="%s" target="_blank" rel="noopener">'
            '<img src="%s" width="360" height="640" loading="lazy" alt="%s"><span>%s</span></a>'
            % (url, img, _html.escape(alt, quote=True), label))


def _panel(pid, tid, active, lead, cards_html, extra=""):
    return ('      <div class="cou-panel%s" id="%s" role="tabpanel" aria-labelledby="%s" data-cou-panel="%s"%s>\n'
            '        <p class="cou-panel-lead">%s</p>\n'
            '        <div class="cou-grid">\n%s\n        </div>%s\n      </div>'
            % (" is-active" if active else "", pid, tid, pid.split("-")[-1], "" if active else " hidden",
               lead, cards_html, extra))


def section_ko():
    """index.html 국문 섹션."""
    SOON_PAY = "Payhip 등록이 진행 중이에요. 라이브되면 이 버튼이 바로 구매 링크로 바뀝니다."
    SOON_BOOTH = "일본 BOOTH 숍은 개설 준비 중이에요. 열리는 날 이 자리에서 가장 먼저 연결됩니다."

    # --- 탭 1: 새싹 감동·로맨스
    c1 = card(
        "🌱 라이브 · 12/20", "mint",
        "새싹 쿠우: 마음 토닥 감동·위로", "Cou Sprout: Heart-Comfort &amp; Healing · 16종",
        "오늘도 수고했어 토닥토닥 · 말 없이 옆에 앉아주기 · 든든한 포옹 · 작은 성취 폭죽 · 울어도 괜찮아 · 따뜻한 차 한 잔 · 네잎클로버 · 고마움 · 구름 쿠션 · 반짝이는 영감 · 미소 전염 · 응원 풍선 · 마음 밴드 · 천천히 가도 괜찮아 · 종이비행기 · 해바라기",
        'US$2.99 · 런칭 코드 <b>SPROUT99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 25호 <b>심사 대기</b>(審査待ち · 50367209) · OGQ Vol.10 메일 발송 완료",
        "/assets/cou-tab-sprout-healing.jpg",
        "새싹 쿠우 마음 토닥 감동·위로 16종 미리보기",
        [pay("https://payhip.com/b/EzL5v", "index_sprout_healing", "Payhip US$0.99"),
         soon("sprout-h-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("sprout-h-booth", SOON_BOOTH)])
    c2 = card(
        "💕 라이브 · 12/20", "lilac",
        "새싹 쿠우: 심쿵 커플·썸 로맨스", "Cou Panda: Sprout Romance · 16종",
        "설렘의 고백 · 보고 싶어 · 미안해 · 삐침 · 포근한 포옹 · 달콤한 꿈 · 데이트 · 넌 최고야 · 같이 먹자 · 조심히 들어가 · 질투 · 사랑해 · 이리 봐 · 고마워 · 급한데 기다려 · 내 곁에",
        'US$2.99 · 런칭 코드 <b>ROMANCE99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 26호 <b>심사 대기</b>(審査待ち · 50367508) · OGQ Vol.10(감동·위로 16 + 로맨스 8 = 24종) 메일 발송 완료",
        "/assets/cou-tab-sprout-romance.jpg",
        "새싹 쿠우 심쿵 커플·썸 로맨스 16종 미리보기",
        [pay("https://payhip.com/b/LrhbF", "index_sprout_romance", "Payhip US$0.99"),
         soon("sprout-r-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("sprout-r-booth", SOON_BOOTH)])
    c3 = card(
        "🌱 NEW · 12/20 라이브", "mint",
        "새싹 쿠우: 365일 만능 일상·기념일", "Cou Sprout 365: Everyday &amp; Anniversary · 16종",
        "생일 축하해 · 대박 완벽해 · 오늘도 갓생 스타트 · 주말엔 이불 밖은 위험해 · 비 오는 날 감성 · 합격·승진 성공 기원 · 진짜?! 깜짝이야! · 화이팅! 할 수 있어 · 잠깐만 기다려줘 · 완전 내 스타일이야! · 부자 되세요! · 여행 떠나자! · 아자아자 월요병 타파 · 굿모닝 상쾌한 아침 · 나만의 소확행 · 언제나 고마워요",
        'US$2.99 · 런칭 코드 <b>SPROUT365</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 27호 <b>심사 대기</b>(審査待ち · 50368009)",
        "/assets/cou-tab-sprout-365.jpg",
        "새싹 쿠우 365일 만능 일상·기념일 16종 미리보기",
        [pay("https://payhip.com/b/BxSzZ", "index_sprout_365", "Payhip US$0.99"),
         soon("sprout-365-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("sprout-365-booth", SOON_BOOTH)])
    p_sprout = _panel(
        "cou-panel-sprout", "cou-tab-sprout", True,
        "머리 위 두 갈래 새싹이 기쁠 땐 쫑긋 · 위로가 필요할 땐 살며시 기대어 감정을 대신 말해요. 오늘 가장 가까운 마음을 골라 눌러 주세요. 12월 20일 감동·위로 · 심쿵 로맨스 · 365 일상·기념일 세 팩이 모두 Payhip에 라이브입니다.",
        c1 + "\n" + c2 + "\n" + c3,
        '\n        <p class="cou-foot">🌱 머리 위 두 갈래 초록 새싹이 감정에 따라 쫑긋 솟거나 살며시 처지고 하트로 휘어지는 새싹 특화 에디션이에요. 감동·위로 · 심쿵 로맨스 · 365 일상·기념일 세 팩이 라이브이고 다음 새싹 에디션도 차례로 준비 중입니다.</p>')

    # --- 탭 2: 세계여행
    c_tokyo = card(
        "🇯🇵 도쿄 · 12/20 라이브", "mint",
        "쿠우의 도쿄 산책·스위츠", "Cou Panda Kawaii Tokyo Stroll &amp; Sweets Sticker Pack · 16 PNG",
        "벚꽃길 산책 · 롤크레이프 한 입 · 도쿄타워 야경 · 말차 파르페 · 레트로 노면전차 · 작은 책방 · 카라멜 푸딩 · 꽃 시장 꽃다발 · 골목 길냥이 · 노을 벤치 · 딸기 쇼트케이크 · 초승달 밤산책",
        'US$2.99 · 런칭 코드 <b>TOKYO99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        None,
        "/assets/cou-tab-tokyo.jpg", "쿠우 도쿄 산책·스위츠 16종 미리보기 시트",
        [pay("https://payhip.com/b/sZyKo", "index_tokyo", "Payhip US$0.99"),
         soon("tokyo-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("tokyo-booth", SOON_BOOTH)], sq=True)
    c_kyoto = card(
        "🇯🇵 교토 · 12/20 라이브", "mint",
        "쿠우의 교토 기모노·말차", "Cou Panda Kawaii Kyoto Kimono &amp; Matcha Sticker Pack · 16 PNG",
        "기모노 꾸벅 인사 · 말차 찻잔 · 삼색 경단 · 붉은 도리이 · 대나무 숲 심호흡 · 네리키리 화과자 · 사색 우산 · 돌계단 뒤돌아 손 흔들기 · 말차 소프트 · 다다미 낮잠 · 우지금시 빙수 · 종이 등불 · 만월 굿나잇",
        'US$2.99 · 런칭 코드 <b>KYOTO99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        None,
        "/assets/cou-tab-kyoto.jpg", "쿠우 교토 기모노·말차 16종 미리보기 시트",
        [pay("https://payhip.com/b/874dF", "index_kyoto", "Payhip US$0.99"),
         soon("kyoto-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("kyoto-booth", SOON_BOOTH)], sq=True)
    c_thai = card(
        "🇹🇭🇹🇼 태국·대만 · 12/20 라이브", "sun",
        "쿠우 태국·대만 송크란·행운", "Cou Panda Thailand and Taiwan Lucky Edition · 16 PNG",
        "송크란 물놀이 · 코끼리 바지 · 망고 찹쌀밥 · 무에타이 · 와이 인사 · 지우펀 홍등 · 버블티 · 야시장 치킨 · 소원 천등 · 행운 고양이 · 황금 귤 · 홍바오 · 복주머니",
        'US$2.99 · 런칭 코드 <b>LUCKY99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        None,
        "/assets/cou-tab-thai-taiwan.jpg", "쿠우 태국·대만 송크란·행운 16종 미리보기 시트",
        [pay("https://payhip.com/b/3sj8t", "index_thai_taiwan", "Payhip US$0.99"),
         soon("thai-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("thai-booth", SOON_BOOTH)], sq=True)
    c_dubai = card(
        "🇦🇪 두바이·중동 · 12/20 라이브", "sun",
        "쿠우 두바이·중동", "Cou Panda Dubai &amp; Middle East Sticker Pack · 16 PNG",
        "슈퍼카 드리프트 · 부르즈 할리파 셀카 · 루프탑 커피 · 케피예 인사 · 낙타 투어 · 사막 4WD · 매 · 가와와 대추야자 · 금수크 보물상자 · 요트 · 팜 아일랜드 해먹 · 판누스 랜턴 · 사막 별밤",
        'US$2.99 · 런칭 코드 <b>DUBAI99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        None,
        "/assets/cou-tab-dubai.jpg", "쿠우 두바이·중동 16종 미리보기",
        [pay("https://payhip.com/b/KrUJ6", "index_dubai", "Payhip US$0.99"),
         soon("dubai-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("dubai-booth", SOON_BOOTH)])
    c_indo = card(
        "🇮🇩 인도네시아 · 12/20 라이브", "sun",
        "쿠우 인도네시아 라마단·발리·한류", "Cou Panda Indonesia Ramadan &amp; Bali Hallyu Edition · 16종",
        "라마단 초승달 랜턴 · 콜락 타크질 · 르바란 케투팟 · 바틱 셔츠 · 나시고렝 · 사테 아얌 · 발리 사원 분할문 · 발리 서핑 · 프랑지파니 꽃관 · 코모도 드래곤 인형 · 오랑우탄 인형 · 자바 커피 · 한류 하트 인사 · 무지개 구름 위 휴식 · 와양 쿨릿 · 벡작 인력거",
        'US$2.99 · 런칭 코드 <b>INDO99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 28호 <b>심사 대기</b>(審査待ち · 50368499) · 한국어·English·日本語·中文(繁體)·Bahasa Indonesia 5개 언어",
        "/assets/cou-tab-indonesia.jpg", "쿠우 인도네시아 라마단·발리·한류 16종 미리보기",
        [pay("https://payhip.com/b/pt5v9", "index_indonesia", "Payhip US$0.99"),
         soon("indo-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("indo-booth", SOON_BOOTH)])
    c_brazil = card(
        "🇧🇷 브라질 · 12/20 라이브", "sun",
        "쿠우 브라질 카니발·삼바·축구", "Cou Panda Brazil Carnival &amp; Football Edition · 16종",
        "카니발 깃털 머리장식 · 삼바 댄스 · 마라카스 · 축구 드리블 · 골 세리머니 · 황금 트로피 · 초록·노랑 응원 스카프 · 코파카바나 해변 · 아사이 볼 · 빵 드 케이주 · 마코 앵무 인형 · 왕부리 새 인형 · 이과수 폭포 · 브라질 커피 · 따뜻한 포옹 · 응원 반응",
        'US$2.99 · 런칭 코드 <b>BRAZIL99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        None,
        "/assets/cou-tab-brazil.jpg", "쿠우 브라질 카니발·삼바·축구 16종 미리보기",
        [pay("https://payhip.com/b/NY9OP", "index_brazil", "Payhip US$0.99"),
         soon("brazil-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("brazil-booth", SOON_BOOTH)])
    travel_shorts = ('\n        <div class="cou-shorts">\n'
                     '          <h3>▶ 쿠우 팬더나라 천국 · 유튜브 쇼츠</h3>\n'
                     '          <p>무지개 구름 위에서 날개 달고 노는 8초 천국 영상이에요. 영상을 본 뒤 스티커가 더 궁금해지면 위의 카드에서 바로 받아 보세요.</p>\n'
                     '          <div class="cou-shorts-row">\n'
                     + short("https://www.youtube.com/shorts/0B0e8v2QngU", "/assets/cou-shorts-dubai.jpg",
                             "쿠우 팬더나라 천국 두바이 편 유튜브 쇼츠", "🇦🇪 두바이·중동 천국 ▶")
                     + "\n"
                     + short("https://www.youtube.com/shorts/NZaPM1fJlvw", "/assets/cou-shorts-thai-taiwan.jpg",
                             "쿠우 팬더나라 천국 태국·대만 편 유튜브 쇼츠", "🇹🇭🇹🇼 태국·대만 천국 ▶")
                     + '\n          </div>\n        </div>')
    p_travel = _panel(
        "cou-panel-travel", "cou-tab-travel", False,
        "쿠우가 도쿄의 벚꽃길 · 교토의 대나무 숲 · 방콕의 송크란 · 타이베이의 홍등 · 두바이의 사막 · 인도네시아의 라마단과 발리 · 브라질의 카니발과 삼바까지 여행을 다녀왔어요. 각 나라의 달콤하고 신나고 행운 가득한 순간을 16컷에 담았습니다.",
        c_tokyo + "\n" + c_kyoto + "\n" + c_thai + "\n" + c_dubai + "\n" + c_indo + "\n" + c_brazil, travel_shorts)

    # --- 탭 3: K-한류·K-푸드
    c_kpop = card(
        "🎤 K-POP · 12/20 라이브", "lilac",
        "쿠우 K-POP 콘서트·응원봉", "Cou Panda K-POP Concert &amp; Lightstick Sticker Pack · 16 PNG",
        "응원봉 열광 · 감격의 눈물 · 큰 하트 포즈 · 손가락 하트 · 티켓팅 성공 · 굿즈 쇼핑 · 포토카드 · 무대 댄스 · 앵콜 외침 · 팬미팅 사인회 · 밤샘 줄서기 · 굿즈 언박싱",
        'US$2.99 · 런칭 코드 <b>KPOP99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        None,
        "/assets/cou-tab-kpop.jpg", "쿠우 K-POP 콘서트·응원봉 16종 미리보기",
        [pay("https://payhip.com/b/y7SXR", "index_kpop", "Payhip US$0.99"),
         soon("kpop-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("kpop-booth", SOON_BOOTH)])
    c_kfood = card(
        "🍗 K-푸드 · 12/20 라이브", "sun",
        "쿠우 글로벌 K-푸드·먹방", "Cou Panda Global K-Food &amp; Mukbang Sticker Pack · 16 PNG",
        "치맥 건배 · 불닭 라면 · 떡볶이 · 삼겹살 · 상추쌈 · 김밥 · 비빔밥 · 붕어빵 · 호떡 · 딸기 빙수 · 망고 빙수 · 달고나 · 아이스 아메리카노 · 김치찌개 · 핫도그 · 배 두드리기",
        'US$2.99 · 런칭 코드 <b>KFOOD99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        None,
        "/assets/cou-tab-kfood.jpg", "쿠우 글로벌 K-푸드·먹방 16종 미리보기",
        [pay("https://payhip.com/b/ta876", "index_kfood", "Payhip US$0.99"),
         soon("kfood-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("kfood-booth", SOON_BOOTH)])
    kwave_shorts = ('\n        <div class="cou-shorts">\n'
                    '          <h3>▶ 쿠우 팬더나라 천국 · 유튜브 쇼츠</h3>\n'
                    '          <p>벚꽃과 남산타워, 하트 응원봉과 음표가 가득한 한국 K-POP 천국 편이에요.</p>\n'
                    '          <div class="cou-shorts-row">\n'
                    + short("https://www.youtube.com/shorts/QRC15FbKVGU", "/assets/cou-shorts-kpop.jpg",
                            "쿠우 팬더나라 천국 한국 K-POP 편 유튜브 쇼츠", "🇰🇷 한국 K-POP 천국 ▶")
                    + '\n          </div>\n        </div>')
    p_kwave = _panel(
        "cou-panel-kwave", "cou-tab-kwave", False,
        "응원봉과 치맥 사이에서 쿠우가 한국의 신나는 밤과 맛있는 낮을 오갑니다. K-한류의 열기와 K-푸드의 정을 16컷씩 담았어요.",
        c_kpop + "\n" + c_kfood, kwave_shorts)

    # --- 탭 4: 플래너·올인원 번들
    c_mega = card(
        "🎁 올인원 · 12/19 라이브", "lilac",
        "쿠우 올인원 메가 번들", "All-in-One Mega Bundle · 2027 플래너 + 색칠·한글 샘플러 + 스티커팩 3종 (96 PNG)",
        "56쪽 2027 디지털 플래너 + 22쪽 색칠·한글 샘플러 + 스티커팩 3종(카페·오시카쓰 · 크리스마스 · 오쇼가쓰) 96 PNG · 파일 150개 구성",
        'US$9.99 · 런칭 코드 <b>MEGA399</b> → <span class="cou-99">US$3.99</span> (US$6 할인)',
        None,
        "/assets/cou-tab-mega.jpg", "쿠우 올인원 메가 번들 미리보기",
        [pay("https://payhip.com/b/1quLU", "index_mega", "Payhip US$3.99"),
         store()],
        [])
    c_planner = card(
        "📒 2027 플래너 · 12/19 라이브", "mint",
        "2027 쿠우 디지털 플래너 &amp; 시 노트", "2027 Cou Panda Digital Planner &amp; Poem Diary · 56쪽 PDF + 스티커 24종",
        "2027 한국 공휴일이 반영된 월간·주간·일간 플래너 · 습관 트래커 · 『초설』 시 12편 수록 · 색칠 페이지 2쪽 · 메모 페이지 4쪽",
        'US$6.99 · 런칭 코드 <b>PLAN2027</b> → <span class="cou-99">US$2.99</span>',
        None,
        "/assets/cou-tab-planner.jpg", "2027 쿠우 디지털 플래너·시 노트 미리보기",
        [pay("https://payhip.com/b/w6rWK", "index_planner", "Payhip US$2.99"),
         store()],
        [])
    c_wall = card(
        "🖼 배경화면 · 12/19 라이브", "sun",
        "쿠우 미적 배경화면 30종", "Aesthetic Wallpapers 30-Pack · iPhone · iPad · Desktop 4K",
        "파스텔 테마 10종 × 아이폰 1290×2796 · 아이패드 2048×2732 · 데스크톱 4K 3840×2160 · 잠금화면 시계 자리를 비워 둔 구성",
        'US$2.99 · 런칭 코드 <b>WALL99</b> → <span class="cou-99">US$0.99</span>',
        None,
        "/assets/cou-tab-wallpapers.jpg", "쿠우 배경화면 30종 미리보기",
        [pay("https://payhip.com/b/E76AB", "index_wallpapers", "Payhip US$0.99"),
         store()],
        [])
    c_hub = card(
        "🐼 기본 라인업", "",
        "쿠우 스티커팩 12종", "38종 기본팩 + 계절·일상 16종 11종",
        "크리스마스 · 오쇼가쓰 · 회사생활 · 편의점 · 설 · 추석 · 봄 · 여름 · 가을 · 겨울 · 군대 16종 에디션과 38종 기본팩. 팩마다 런칭 코드로 US$0.99.",
        None, None, None, None,
        ['<a class="cou-btn store" href="/cou-stickers.html">스티커 허브에서 12종 보기</a>'],
        [])
    p_bundle = _panel(
        "cou-panel-bundle", "cou-tab-bundle", False,
        "2027년의 매일을 쿠우와 함께. 플래너 · 배경화면 · 올인원 번들로 한 번에 챙기고 기본 스티커팩 12종도 함께 둘러보세요.",
        c_mega + "\n" + c_planner + "\n" + c_wall + "\n" + c_hub)

    platform = '''    <div class="cou-platform" id="cou-platform-status">
      <h3>LINE · OGQ · Stipop 심사 현황 <small style="font-weight:600;color:#8a7784;font-size:13px">(2026-12-20 오전 기준)</small></h3>
      <ul>
        <li><b>LINE Creators Market</b>: 25~28호 모두 심사 대기(審査待ち): 새싹 감동·위로(50367209) · 새싹 심쿵 로맨스(50367508) · 새싹 365(50368009) · 인도네시아(50368499). 12월 20일 제출한 도쿄(50338452) · 교토(50338655) · 두바이·중동(50365309) · 태국·대만(50365616) · K-POP(50365815) · K-푸드(50366124)도 심사 중</li>
        <li><b>Stipop Studio</b>: Reviewing: Office Reaction(30321) · Convenience Daily(30346) · Animated Everyday(30373) · Dubai Middle East(31101) · Thailand &amp; Taiwan(31109) · K-POP(31133) · K-Food · 새싹 · 인도네시아 차례로 제출</li>
        <li><b>NAVER OGQ Market</b>: Vol.8(두바이·방콕·타이베이 24종) · Vol.9(K-POP·K-푸드 24종) · Vol.10(새싹 24종) 메일 발송 완료 · 앞선 7팩은 심사 중</li>
      </ul>
      <p>심사가 끝나면 각 스토어에 차례로 공개됩니다. 자세한 현황은 <a href="/channels.html">공식 채널 페이지</a>에서 확인하실 수 있어요.</p>
    </div>
    <p class="cou-foot">🐼 <a href="/cou-stickers.html">쿠우 스티커 허브(영문)</a>에서 12종 기본 라인업과 가격·코드를 한눈에 볼 수 있어요 · <a href="/books.html#cou-sticker-packs">책·워크북 판매처</a> · <a href="/channels.html">공식 채널 모아보기</a></p>'''

    return '''<section id="cou" class="cou-section" data-cou-tabs aria-labelledby="cou-title">
  <div class="wrap">
    <div class="cou-hero">
      <div>
        <span class="cou-eyebrow">🐼 COU Panda · 쿠우 이야기</span>
        <h2 id="cou-title">머리 위 두 갈래 새싹 🌱<br>작은 아이디어에서 태어난 친구</h2>
        <p class="cou-story">작은 아이디어 두 개에서 시작됐습니다. 어머니의 판다 얼굴 한마디와 아들의 머리 위 새싹 한마디. 그렇게 태어난 쿠우(COU Panda)의 머리에는 오늘도 두 갈래 초록 새싹이 살아 있어요. 기쁠 땐 쫑긋, 지칠 땐 살며시 기대고, 웃고 싶은 날엔 한 번 더 흔들립니다. 말로 다 못한 마음을 대신 전하는 스티커로 오늘 하루에 작은 위로와 웃음을 건네고 싶습니다.</p>
        <ul class="cou-chips">
          <li>🧸 투명 PNG 1024px</li>
          <li>✂️ 흰 테두리 다이컷 512px</li>
          <li>🌍 글자 없는 그림</li>
          <li>💝 16종 한 팩</li>
        </ul>
      </div>
      <figure class="cou-hero-img" style="margin:0">
        <img src="/assets/cou-tab-sprout-healing.jpg" width="900" height="600" loading="lazy" alt="새싹 쿠우 마음 토닥 감동·위로 16종 미리보기 · 머리 위 두 갈래 새싹이 달린 판다 스티커들">
      </figure>
    </div>

    <div class="cou-tabs" role="tablist" aria-label="쿠우 라인업 탭">
      <button type="button" class="cou-tab is-active" role="tab" id="cou-tab-sprout" aria-selected="true" aria-controls="cou-panel-sprout" data-cou-tab="sprout">🌱 새싹 감동·로맨스</button>
      <button type="button" class="cou-tab" role="tab" id="cou-tab-travel" aria-selected="false" aria-controls="cou-panel-travel" tabindex="-1" data-cou-tab="travel">🌏 세계여행 에디션</button>
      <button type="button" class="cou-tab" role="tab" id="cou-tab-kwave" aria-selected="false" aria-controls="cou-panel-kwave" tabindex="-1" data-cou-tab="kwave">🎤 K-한류·K-푸드</button>
      <button type="button" class="cou-tab" role="tab" id="cou-tab-bundle" aria-selected="false" aria-controls="cou-panel-bundle" tabindex="-1" data-cou-tab="bundle">🎁 플래너·올인원 번들</button>
    </div>

    <div class="cou-panels">
%(panels)s
    </div>

%(platform)s
  </div>
</section>''' % {"panels": "\n".join([p_sprout, p_travel, p_kwave, p_bundle]), "platform": platform}


def section_en():
    """cou-stickers.html 영문 섹션."""
    SOON_PAY = "The Payhip listing is being prepared. This button will become the live checkout link as soon as it is published."
    SOON_BOOTH = "The BOOTH (Japan) shop is being prepared. This button will link to it as soon as the shop opens."

    c1 = card(
        "🌱 NEW · live 20 Dec 2026", "mint",
        "Cou Sprout: Heart-Comfort &amp; Healing", "Cou Sprout: Heart-Comfort &amp; Healing Digital Sticker Pack · 16 PNGs",
        "Pat pat, you did great today · Sit beside you quietly · Big reassuring heart hug · Party popper congrats · It is OK to cry · Warm tea after work · Lucky four-leaf clover · Thank you heart · Cloud cushion · Bright idea · Smile is contagious · Love &amp; endless cheer · Heart bandage · Grow slowly, it is OK · Paper plane courage · Sunflower shine",
        'US$2.99 · launch code <b>SPROUT99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 25 under review (審査待ち · sticker ID 50367209) · OGQ Vol.10 emailed",
        "/assets/cou-tab-sprout-healing.jpg",
        "Cou Sprout Heart-Comfort and Healing 16-sticker preview sheet",
        [pay("https://payhip.com/b/EzL5v", "cou_page_sprout_healing", "Payhip US$0.99"),
         soon("sprout-h-booth", "BOOTH soon", "booth soon"), store()],
        [note("sprout-h-booth", SOON_BOOTH)])
    c2 = card(
        "💕 NEW · live 20 Dec 2026", "lilac",
        "Cou Panda: Sprout Romance", "Cou Panda Sprout Romance Digital Sticker Pack · 16 PNGs",
        "Heart confession · Miss you · Sorry, forgive me · Pout hmph · Cozy hug · Sweet dreams · Date day · You are the best · Let us eat · Get home safe · Jealous · Love you · Look at me · Thank you · Hurry, waiting · My side",
        'US$2.99 · launch code <b>ROMANCE99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 26 under review (審査待ち · sticker ID 50367508) · OGQ Vol.10 (Sprout Healing 16 + Sprout Romance 8 = 24 stickers) emailed",
        "/assets/cou-tab-sprout-romance.jpg",
        "Cou Panda Sprout Romance 16-sticker preview sheet",
        [pay("https://payhip.com/b/LrhbF", "cou_page_sprout_romance", "Payhip US$0.99"),
         soon("sprout-r-booth", "BOOTH soon", "booth soon"), store()],
        [note("sprout-r-booth", SOON_BOOTH)])
    c3 = card(
        "🌱 NEW · live 20 Dec 2026", "mint",
        "Cou Sprout 365: Everyday &amp; Anniversary", "Cou Sprout 365 Digital Sticker Pack · 16 PNGs",
        "Happy birthday cupcake · Perfect OK sign · Gatsaeng morning start · Weekend blanket burrito · Rainy day mood · Pass and promotion luck · Really?! Surprise! · Fighting! You can do it · Wait a moment please · Totally my style · Be rich! golden piggy · Let's go travel! · Beat the Monday blues · Good morning sunshine · My small happiness · Always thank you",
        'US$2.99 · launch code <b>SPROUT365</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 27 under review (審査待ち · sticker ID 50368009)",
        "/assets/cou-tab-sprout-365.jpg",
        "Cou Sprout 365 Everyday and Anniversary 16-sticker preview sheet",
        [pay("https://payhip.com/b/BxSzZ", "cou_page_sprout_365", "Payhip US$0.99"),
         soon("sprout-365-booth", "BOOTH soon", "booth soon"), store()],
        [note("sprout-365-booth", SOON_BOOTH)])
    p_sprout = _panel(
        "cou-panel-sprout", "cou-tab-sprout", True,
        "Two living sprouts on his head perk up with joy and lean in softly when you need comfort. Pick the feeling closest to your heart today. Three Sprout packs are live on Payhip: Heart-Comfort &amp; Healing, Sprout Romance and Sprout 365.",
        c1 + "\n" + c2 + "\n" + c3,
        '\n        <p class="cou-foot">🌱 Every Sprout edition shows the two green leaves on top of Cou\'s head in every single sticker, bending into a heart or drooping gently to match the mood. Heart-Comfort &amp; Healing, Sprout Romance and Sprout 365 are live on Payhip.</p>')

    c_tokyo = card(
        "🇯🇵 Tokyo · live 20 Dec 2026", "mint",
        "Cou Panda Kawaii Tokyo Stroll &amp; Sweets", "Cou Panda Kawaii Tokyo Stroll &amp; Sweets Sticker Pack: 16 PNGs",
        "Cherry blossom avenue · rolled crepe bite · Tokyo Tower night view · matcha parfait · retro streetcar window · tiny bookstore · caramel pudding · flower market bouquet · calico cat hello · sunset bench · strawberry shortcake · crescent moon night walk",
        'US$2.99 · launch code <b>TOKYO99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        None,
        "/assets/cou-tab-tokyo.jpg", "Cou Panda Tokyo Stroll and Sweets 16-sticker preview sheet",
        [pay("https://payhip.com/b/sZyKo", "cou_page_tokyo", "Payhip US$0.99"),
         soon("tokyo-booth", "BOOTH soon", "booth soon"), store()],
        [note("tokyo-booth", SOON_BOOTH)], sq=True)
    c_kyoto = card(
        "🇯🇵 Kyoto · live 20 Dec 2026", "mint",
        "Cou Panda Kawaii Kyoto Kimono &amp; Matcha", "Cou Panda Kawaii Kyoto Kimono &amp; Matcha Sticker Pack: 16 PNGs",
        "Kimono bow · matcha teacup · three-color dango · torii walk · bamboo breath · nerikiri gift · paper umbrella · stone lane lookback · matcha ice cream · tatami nap · uji kintoki · lantern evening · yukata goldfish · moon night greeting",
        'US$2.99 · launch code <b>KYOTO99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        None,
        "/assets/cou-tab-kyoto.jpg", "Cou Panda Kyoto Kimono and Matcha 16-sticker preview sheet",
        [pay("https://payhip.com/b/874dF", "cou_page_kyoto", "Payhip US$0.99"),
         soon("kyoto-booth", "BOOTH soon", "booth soon"), store()],
        [note("kyoto-booth", SOON_BOOTH)], sq=True)
    c_thai = card(
        "🇹🇭🇹🇼 Thailand &amp; Taiwan · live 20 Dec 2026", "sun",
        "Cou Panda Thailand and Taiwan Lucky Edition", "Cou Panda Thailand and Taiwan Lucky Edition Digital Sticker Pack: 16 Kawaii PNGs",
        "Songkran splash · elephant pants · mango sticky rice · Muay Thai cheer · wai greeting · Jiufen red lanterns · bubble milk tea · night market chicken · sky lantern wish · lucky beckoning cat · golden tangerine · red envelope · lucky pouch",
        'US$2.99 · launch code <b>LUCKY99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        None,
        "/assets/cou-tab-thai-taiwan.jpg", "Cou Panda Thailand and Taiwan Lucky Edition 16-sticker preview sheet",
        [pay("https://payhip.com/b/3sj8t", "cou_page_thai_taiwan", "Payhip US$0.99"),
         soon("thai-booth", "BOOTH soon", "booth soon"), store()],
        [note("thai-booth", SOON_BOOTH)], sq=True)
    c_dubai = card(
        "🇦🇪 Dubai &amp; Middle East · live 20 Dec 2026", "sun",
        "Cou Panda Dubai &amp; Middle East", "Cou Panda Dubai &amp; Middle East Digital Sticker Pack: 16 Kawaii PNGs",
        "Supercar drift · Burj Khalifa selfie · rooftop coffee · keffiyeh welcome · camel ride · 4WD dune safari · falcon friend · gahwa and dates · Gold Souk treasure · luxury yacht · palm island hammock · fanous lantern · desert night stars",
        'US$2.99 · launch code <b>DUBAI99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        None,
        "/assets/cou-tab-dubai.jpg", "Cou Panda Dubai and Middle East 16-sticker preview",
        [pay("https://payhip.com/b/KrUJ6", "cou_page_dubai", "Payhip US$0.99"),
         soon("dubai-booth", "BOOTH soon", "booth soon"), store()],
        [note("dubai-booth", SOON_BOOTH)])
    c_indo = card(
        "🇮🇩 Indonesia · live 20 Dec 2026", "sun",
        "Cou Panda Indonesia Ramadan &amp; Bali Hallyu Edition", "Cou Panda Indonesia Ramadan and Bali Hallyu Edition · 16 PNGs",
        "Ramadan crescent lantern · Ramadan kolak takjil · Eid ketupat · Batik shirt · Nasi goreng · Chicken satay · Bali temple gate · Bali beach surf · Frangipani crown · Komodo dragon plush · Orangutan plush hug · Javanese coffee · Hallyu heart greeting · Rainbow cloud rest · Wayang kulit puppet · Becak ride",
        'US$2.99 · launch code <b>INDO99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 28 under review (審査待ち · sticker ID 50368499) · five languages: 한국어 · English · 日本語 · 中文(繁體) · Bahasa Indonesia",
        "/assets/cou-tab-indonesia.jpg", "Cou Panda Indonesia Ramadan and Bali Hallyu Edition 16-sticker preview sheet",
        [pay("https://payhip.com/b/pt5v9", "cou_page_indonesia", "Payhip US$0.99"),
         soon("indo-booth", "BOOTH soon", "booth soon"), store()],
        [note("indo-booth", SOON_BOOTH)])
    c_brazil = card(
        "🇧🇷 Brazil · live 20 Dec 2026", "sun",
        "Cou Panda Brazil Carnival &amp; Football Edition", "Cou Panda Brazil Carnival and Football Edition · 16 PNGs",
        "Carnival feather headdress · samba dance · maracas · football dribble · goal celebration · golden trophy · supporter scarf · Copacabana beach · acai bowl · cheese bread · macaw plush · toucan plush · Iguazu Falls · Brazilian coffee · warm heart hug · cheer reaction",
        'US$2.99 · launch code <b>BRAZIL99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        None,
        "/assets/cou-tab-brazil.jpg", "Cou Panda Brazil Carnival and Football Edition 16-sticker preview",
        [pay("https://payhip.com/b/NY9OP", "cou_page_brazil", "Payhip US$0.99"),
         soon("brazil-booth", "BOOTH soon", "booth soon"), store()],
        [note("brazil-booth", SOON_BOOTH)])
    travel_shorts = ('\n        <div class="cou-shorts">\n'
                     '          <h3>▶ Cou Panda Paradise · YouTube Shorts</h3>\n'
                     '          <p>Eight-second paradise clips of Cou flying above a rainbow cloud. Watch first, then pick the matching sticker pack above.</p>\n'
                     '          <div class="cou-shorts-row">\n'
                     + short("https://www.youtube.com/shorts/0B0e8v2QngU", "/assets/cou-shorts-dubai.jpg",
                             "Cou Panda Paradise Dubai YouTube Short", "🇦🇪 Dubai &amp; Middle East paradise ▶")
                     + "\n"
                     + short("https://www.youtube.com/shorts/NZaPM1fJlvw", "/assets/cou-shorts-thai-taiwan.jpg",
                             "Cou Panda Paradise Thailand and Taiwan YouTube Short", "🇹🇭🇹🇼 Thailand &amp; Taiwan paradise ▶")
                     + '\n          </div>\n        </div>')
    p_travel = _panel(
        "cou-panel-travel", "cou-tab-travel", False,
        "Cou travelled from the cherry blossom streets of Tokyo and the bamboo groves of Kyoto to Songkran in Thailand, the red lanterns of Jiufen, the desert of Dubai, Ramadan and Bali in Indonesia and the carnival and samba of Brazil. Each country gets 16 sweet and lucky moments.",
        c_tokyo + "\n" + c_kyoto + "\n" + c_thai + "\n" + c_dubai + "\n" + c_indo + "\n" + c_brazil, travel_shorts)

    c_kpop = card(
        "🎤 K-POP · live 20 Dec 2026", "lilac",
        "Cou Panda K-POP Concert &amp; Lightstick", "Cou Panda K-POP Concert &amp; Lightstick Digital Sticker Pack: 16 Kawaii PNGs",
        "Lightstick cheer · tears of joy · big heart pose · finger heart wink · ticketing success · goods shopping · photocard pull · idol stage dance · mic singing · ending fairy · fan meeting autograph · encore shout · overnight queue · headphones loop · goods unboxing",
        'US$2.99 · launch code <b>KPOP99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        None,
        "/assets/cou-tab-kpop.jpg", "Cou Panda K-POP Concert and Lightstick 16-sticker preview",
        [pay("https://payhip.com/b/y7SXR", "cou_page_kpop", "Payhip US$0.99"),
         soon("kpop-booth", "BOOTH soon", "booth soon"), store()],
        [note("kpop-booth", SOON_BOOTH)])
    c_kfood = card(
        "🍗 K-Food · live 20 Dec 2026", "sun",
        "Cou Panda Global K-Food &amp; Mukbang", "Cou Panda Global K-Food &amp; Mukbang Digital Sticker Pack: 16 Kawaii PNGs",
        "Chimaek toast · buldak ramen fire breath · tteokbokki · samgyeopsal grill · lettuce wrap · gimbap roll · bibimbap mix · bungeoppang · hotteok · strawberry bingsu · mango bingsu · dalgona · iced Americano · kimchi jjigae · corn dog cheese pull · full belly pat",
        'US$2.99 · launch code <b>KFOOD99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        None,
        "/assets/cou-tab-kfood.jpg", "Cou Panda Global K-Food and Mukbang 16-sticker preview",
        [pay("https://payhip.com/b/ta876", "cou_page_kfood", "Payhip US$0.99"),
         soon("kfood-booth", "BOOTH soon", "booth soon"), store()],
        [note("kfood-booth", SOON_BOOTH)])
    kwave_shorts = ('\n        <div class="cou-shorts">\n'
                    '          <h3>▶ Cou Panda Paradise · YouTube Shorts</h3>\n'
                    '          <p>A Korea K-POP paradise clip with cherry blossoms, N Seoul Tower, heart lightsticks and music notes.</p>\n'
                    '          <div class="cou-shorts-row">\n'
                    + short("https://www.youtube.com/shorts/QRC15FbKVGU", "/assets/cou-shorts-kpop.jpg",
                            "Cou Panda Paradise Korea K-POP YouTube Short", "🇰🇷 Korea K-POP paradise ▶")
                    + '\n          </div>\n        </div>')
    p_kwave = _panel(
        "cou-panel-kwave", "cou-tab-kwave", False,
        "Between lightsticks and chimaek, Cou dances through Korea's loudest night and tastiest day. Sixteen stickers each for the K-Wave and K-Food lines.",
        c_kpop + "\n" + c_kfood, kwave_shorts)

    c_mega = card(
        "🎁 All-in-One · live 19 Dec 2026", "lilac",
        "Cou Panda All-in-One Mega Bundle", "2027 Digital Planner + Coloring &amp; Hangul Sampler + 3 Sticker Packs (96 PNGs)",
        "56-page 2027 hyperlinked digital planner + 22-page Coloring &amp; Hangul Sampler + 3 themed sticker packs (Cafe &amp; Oshikatsu · Christmas · Oshogatsu) · 96 PNGs · 150 files",
        'US$9.99 · launch code <b>MEGA399</b> → <span class="cou-99">US$3.99</span> (US$6 off)',
        None,
        "/assets/cou-tab-mega.jpg", "Cou Panda All-in-One Mega Bundle preview",
        [pay("https://payhip.com/b/1quLU", "cou_page_mega", "Payhip US$3.99"),
         store()],
        [])
    c_planner = card(
        "📒 2027 Planner · live 19 Dec 2026", "mint",
        "2027 Cou Panda Digital Planner &amp; Poem Diary", "56-Page Hyperlinked PDF + 24 Stickers",
        "12 monthly planners with 2027 Korean public holidays · weekly and daily pages · habit trackers · 12 CHOSEOL poem notes in Korean and English · 2 coloring pages · 4 note pages",
        'US$6.99 · launch code <b>PLAN2027</b> → <span class="cou-99">US$2.99</span>',
        None,
        "/assets/cou-tab-planner.jpg", "2027 Cou Panda Digital Planner and Poem Diary preview",
        [pay("https://payhip.com/b/w6rWK", "cou_page_planner", "Payhip US$2.99"),
         store()],
        [])
    c_wall = card(
        "🖼 Wallpapers · live 19 Dec 2026", "sun",
        "Cou Panda Aesthetic Wallpapers 30-Pack", "iPhone · iPad · Desktop 4K",
        "10 pastel themes × 3 sizes: iPhone 1290×2796 (top kept clear for the lock-screen clock) · iPad 2048×2732 · Desktop 4K 3840×2160",
        'US$2.99 · launch code <b>WALL99</b> → <span class="cou-99">US$0.99</span>',
        None,
        "/assets/cou-tab-wallpapers.jpg", "Cou Panda Aesthetic Wallpapers 30-Pack preview",
        [pay("https://payhip.com/b/E76AB", "cou_page_wallpapers", "Payhip US$0.99"),
         store()],
        [])
    c_hub = card(
        "🐼 Original line-up", "",
        "The first 12 sticker packs", "38-sticker pack + eleven 16-sticker editions",
        "Christmas · Oshogatsu · Office &amp; Toilet · Convenience Store · Lunar New Year · Chuseok · Spring · Summer · Autumn · Winter · Military, plus the 38-sticker main pack. US$0.99 with each launch code.",
        None, None, None, None,
        ['<a class="cou-btn store" href="#cou-packs-12">See the 12 packs</a>'],
        [])
    p_bundle = _panel(
        "cou-panel-bundle", "cou-tab-bundle", False,
        "Plan 2027 with Cou. Grab the planner, the wallpapers or the all-in-one bundle, then browse the original 12 sticker packs below.",
        c_mega + "\n" + c_planner + "\n" + c_wall + "\n" + c_hub)

    platform = '''    <div class="cou-platform" id="cou-platform-status">
      <h3>LINE · OGQ · Stipop review status <small style="font-weight:600;color:#8a7784;font-size:13px">(as of 20 December 2026, morning KST)</small></h3>
      <ul>
        <li><b>LINE Creators Market</b>: packs 25 to 28 are 審査待ち (under review): Sprout Heart-Comfort (50367209) · Sprout Romance (50367508) · Sprout 365 (50368009) · Indonesia (50368499). The 20 December editions also in review include Tokyo (50338452), Kyoto (50338655), Dubai &amp; Middle East (50365309), Thailand &amp; Taiwan (50365616), K-POP (50365815) and K-Food &amp; Mukbang (50366124).</li>
        <li><b>Stipop Studio</b>: Reviewing: Office Reaction (30321) · Convenience Daily (30346) · Animated Everyday (30373) · Dubai Middle East (31101) · Thailand &amp; Taiwan (31109) · K-POP (31133) · K-Food, Sprout and Indonesia submissions follow in order.</li>
        <li><b>NAVER OGQ Market</b>: Vol.8 (Dubai · Bangkok · Taipei, 24 stickers), Vol.9 (K-POP · K-Food, 24) and Vol.10 (Sprout, 24) were emailed to the store's NAVER mailbox on 20 December 2026; seven earlier packs are under review.</li>
      </ul>
      <p>None of these are on sale on those platforms until approved. Status details are kept on the <a href="/channels.html">channels page</a>.</p>
    </div>
    <p class="cou-foot">🐼 <a href="#cou-packs-12">The original 12 COU Panda sticker packs</a> · <a href="/books.html#cou-sticker-packs">Korean price and storefront guide</a> · <a href="/channels.html">Official channels</a></p>'''

    return '''<section id="cou" class="cou-section" data-cou-tabs aria-labelledby="cou-title">
  <div class="wrap">
    <div class="cou-hero">
      <div>
        <span class="cou-eyebrow">🐼 COU Panda · the Cou story</span>
        <h2 id="cou-title">Two little sprouts on his head 🌱<br>a friend born from two small ideas</h2>
        <p class="cou-story">Cou started with two small ideas: a mother's panda face and a son's sprout. The little Korean panda with two living green leaves on his head was born from that conversation. His sprout perks up when he is happy, leans in softly when you need comfort, and wiggles one more time when you feel like laughing. Cou's stickers are here to carry the words that are hard to say and to bring a little warmth and a smile to ordinary days.</p>
        <ul class="cou-chips">
          <li>🧸 Transparent PNG 1024px</li>
          <li>✂️ White-border die-cut 512px</li>
          <li>🌍 No text, any language</li>
          <li>💝 16 stickers per pack</li>
        </ul>
      </div>
      <figure class="cou-hero-img" style="margin:0">
        <img src="/assets/cou-tab-sprout-healing.jpg" width="900" height="600" loading="lazy" alt="Cou Sprout Heart-Comfort and Healing 16-sticker preview sheet">
      </figure>
    </div>

    <div class="cou-tabs" role="tablist" aria-label="COU Panda line-up tabs">
      <button type="button" class="cou-tab is-active" role="tab" id="cou-tab-sprout" aria-selected="true" aria-controls="cou-panel-sprout" data-cou-tab="sprout">🌱 Sprout Comfort &amp; Romance</button>
      <button type="button" class="cou-tab" role="tab" id="cou-tab-travel" aria-selected="false" aria-controls="cou-panel-travel" tabindex="-1" data-cou-tab="travel">🌏 World Travel Editions</button>
      <button type="button" class="cou-tab" role="tab" id="cou-tab-kwave" aria-selected="false" aria-controls="cou-panel-kwave" tabindex="-1" data-cou-tab="kwave">🎤 K-Wave · K-Food</button>
      <button type="button" class="cou-tab" role="tab" id="cou-tab-bundle" aria-selected="false" aria-controls="cou-panel-bundle" tabindex="-1" data-cou-tab="bundle">🎁 Planner &amp; Mega Bundle</button>
    </div>

    <div class="cou-panels">
%(panels)s
    </div>

%(platform)s
  </div>
</section>''' % {"panels": "\n".join([p_sprout, p_travel, p_kwave, p_bundle]), "platform": platform}


if __name__ == "__main__":
    print(len(section_ko().encode()), len(section_en().encode()))
