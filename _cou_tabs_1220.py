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


def gum(url, content, label):
    """Gumroad 버튼 — pay()와 같은 UTM(cou_tabs_1220)을 붙인다."""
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
    c_humor = card(
        "🌱 NEW · 12/20 라이브", "mint",
        "새싹 쿠우: 글로벌 유머·텐션 폭발", "Cou Sprout: Global Humor &amp; High-Tension Reaction · 16종",
        "배꼽 잡고 뒹굴 웃음 · 입 벌린 충격 · 둥근 안경 쓰고 짜릿한 미소 · 팝콘 몰입 · 식은땀 · 볼 빵빵 뾰로통 · 미러볼 디스코 · 선글라스 엄지척 · 무지개 아래 황홀 기절 · 큰 컵 원샷 · 베개에 얼굴 묻고 발 버둥 · 까치발 기립 박수 · 금빛 별 세례 환호 · 탐정 돋보기 · 영혼 빠져나가기 · 로켓 발사",
        'US$2.99 · 런칭 코드 <b>HUMOR99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 33호 <b>심사 대기</b>(審査待ち · 50370434)",
        "/assets/cou-tab-humor.jpg",
        "새싹 쿠우 글로벌 유머·텐션 폭발 16종 미리보기",
        [pay("https://payhip.com/b/lhRuK", "index_sprout_humor", "Payhip US$0.99"),
         soon("sprout-u-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("sprout-u-booth", SOON_BOOTH)])
    p_sprout = _panel(
        "cou-panel-sprout", "cou-tab-sprout", True,
        "머리 위 두 갈래 새싹이 기쁠 땐 쫑긋 · 위로가 필요할 땐 살며시 기대어 감정을 대신 말해요. 오늘 가장 가까운 마음을 골라 눌러 주세요. 12월 20일 감동·위로 · 심쿵 로맨스 · 365 일상·기념일 · 글로벌 유머·텐션 네 팩이 모두 Payhip에 라이브입니다.",
        c1 + "\n" + c2 + "\n" + c3 + "\n" + c_humor,
        '\n        <p class="cou-foot">🌱 머리 위 두 갈래 초록 새싹이 감정에 따라 쫑긋 솟거나 살며시 처지고 하트로 휘어지는 새싹 특화 에디션이에요. 감동·위로 · 심쿵 로맨스 · 365 일상·기념일 · 글로벌 유머·텐션 네 팩이 라이브이고 다음 새싹 에디션도 차례로 준비 중입니다.</p>')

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
    c_mexico = card(
        "🇲🇽 멕시코 · 12/20 라이브", "sun",
        "쿠우 멕시코 타코·마리아치·피에스타", "Cou Panda Mexico Taco Mariachi and Fiesta Edition · 16종",
        "파스텔 솜브레로·사라페 · 마리아치 기타 · 타코 · 과카몰리와 나초 · 피냐타 · 파펠 피카도 · 선인장 화분 · 메리골드 화환 · 아홀로틀 인형 · 츄러스와 핫초코 · 마야 피라미드 · 칸쿤 해먹 낮잠 · 타말레와 부리토 · 아미고 인사 · 피에스타 불꽃놀이 · 별빛 굿나잇",
        'US$2.99 · 런칭 코드 <b>MEXICO99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 32호 <b>심사 대기</b>(審査待ち · 50370155)",
        "/assets/cou-tab-mexico.jpg", "쿠우 멕시코 타코·마리아치·피에스타 16종 미리보기",
        [pay("https://payhip.com/b/XC6VB", "index_mexico", "Payhip US$0.99"),
         soon("mexico-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("mexico-booth", SOON_BOOTH)])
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
        "쿠우가 도쿄의 벚꽃길 · 교토의 대나무 숲 · 방콕의 송크란 · 타이베이의 홍등 · 두바이의 사막 · 인도네시아의 라마단과 발리 · 브라질의 카니발과 삼바 · 멕시코의 타코와 마리아치까지 여행을 다녀왔어요. 각 나라의 달콤하고 신나고 행운 가득한 순간을 16컷에 담았습니다.",
        c_tokyo + "\n" + c_kyoto + "\n" + c_thai + "\n" + c_dubai + "\n" + c_indo + "\n" + c_brazil + "\n" + c_mexico, travel_shorts)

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
    c_men = card(
        "👨 203040 남성 · 12/20 라이브", "sun",
        "쿠우 203040 남성·회식·헬스·아재개그", "Cou Panda 203040 Men's Hoesik Gym &amp; Dad Joke · 16종",
        "헬스 덤벨 근육 자랑 · 프로틴 원샷 · 회식 비어 건배 · 귀가 길 졸음 · 월요일 출근길 · 아재개그 윙크 · 썰렁 개그에 질색 · 사우나 휴식 · 캠핑 낚시 멍때리기 · 축구 전력 질주 · 야구 배트 스윙 · 소파에 뒹굴 · 식은땀 간절한 부탁 · 보너스 하트 눈 · 짬뽕 · 금요일 퇴근 하이파이브",
        'US$2.99 · 런칭 코드 <b>MEN99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 34호 <b>심사 대기</b>(審査待ち · 50371000)",
        "/assets/cou-tab-men.jpg", "쿠우 203040 남성·회식·헬스·아재개그 16종 미리보기",
        [pay("https://payhip.com/b/uqTjQ", "index_men_203040", "Payhip US$0.99"),
         soon("men-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("men-booth", SOON_BOOTH)])
    c_office = card(
        "👩 2030 직장인 · 12/20 라이브", "mint",
        "새싹 쿠우: 2030 여성 직장인·갓생·칼퇴", "Cou Sprout: 2030 Office Woman &amp; Gatsaeng · 16종",
        "출근길 아이스아메리카노 수혈 · 점심 메뉴 고민 · 상사 눈치에 식은땀 · 칼퇴 시각 환호 · 야근 멍·다크서클 · 월급날 반짝 · 샐러드 vs 야식 유혹 · 주말 침대 껌딱지 · 갓생 필라테스 · 갓생 야간 러닝 · 택배 언박싱 행복 · 휴가 비행기 · 지각 위기 토스트 질주 · 회의 중 졸음 · 단톡방 수다 폭발 · 셀프 토닥",
        'US$2.99 · 런칭 코드 <b>OFFICE2030</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 35호 <b>심사 대기</b>(審査待ち · 50371503) · Stipop 31301 Reviewing",
        "/assets/cou-tab-office.jpg",
        "새싹 쿠우 2030 여성 직장인·갓생·칼퇴 16종 미리보기",
        [pay("https://payhip.com/b/5c4HU", "index_office_2030", "Payhip US$0.99"),
         soon("office-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("office-booth", SOON_BOOTH)])
    c_family = card(
        "👨‍👩‍👧 405060 가족 · 12/20 라이브", "sun",
        "쿠우 405060 가족 단톡방·안부·효도", "Cou Panda: 405060 Family Group Chat &amp; Filial Love · 16종",
        "아침 인사 · 유자차 · 등산 · 보자기 반찬 · 감사 인사 · 카네이션 꽃다발 · 미역국 밥상 · 토닥토닥 · 우산 · 비타민 · 꽃벤치 · 가족 앨범 · 안전운전 · 생신 케이크 · 노을 굿나잇 · 네잎클로버",
        'US$2.99 · 런칭 코드 <b>FAMILY99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 36호 <b>심사 대기</b>(審査待ち · 50371901) · Stipop 31332 Reviewing",
        "/assets/cou-tab-family.jpg",
        "쿠우 405060 가족 단톡방·안부·효도 16종 미리보기",
        [pay("https://payhip.com/b/0dqo7", "index_family_405060", "Payhip US$0.99"),
         soon("family-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("family-booth", SOON_BOOTH)])
    c_genz = card(
        "🎓 1020 Z세대 · 12/20 라이브", "sun",
        "쿠우 1020 Z세대·시험·알바·밈", "Cou Panda: 1020 Gen Z Exam &amp; Part-Time &amp; Meme · 16종",
        "밤샘 시험 공부 · 합격 점프 · 시험 망침 · 알바 카운터 · 알바 탈진 · 월급날 금고 · 헤드폰 음악 · 셀카 · 탕후루·버블티 · 흘겨보기 · 레이저 집중 · 눈물 엄지척 · 수업 졸음 · 방학 환호 · 지각 질주 · 새벽 3시 폰",
        'US$2.99 · 런칭 코드 <b>GENZ99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 37호 <b>심사 대기</b>(審査待ち · 50372563) · Stipop 31341 Reviewing",
        "/assets/cou-tab-genz.jpg",
        "쿠우 1020 Z세대·시험·알바·밈 16종 미리보기",
        [pay("https://payhip.com/b/5asRL", "index_genz_1020", "Payhip US$0.99"),
         soon("genz-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("genz-booth", SOON_BOOTH)])
    c_gamer = card(
        "🌱 NEW · 12/20 라이브", "mint",
        "새싹 쿠우: 게이머·밤샘·야식·게임 리액션", "Cou Sprout: Gamer &amp; All-Nighter · 16종",
        "헤드폰 끼고 집중 · 승리 왕관 트로피 · 패배 비구름 · 렉 분노 · 새벽 2시 컵라면 · 치킨 콜라 쟁반 · 에너지 드링크 · 광클 연타 · 매칭 졸음 · 가챠 잭팟 · 빈 지갑 · 나이스 플레이 · 스트레칭 · 일출 깜짝 · 담요 속 게임 · 한 판만",
        'US$2.99 · 런칭 코드 <b>GAMER99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 38호 <b>심사 대기</b>(審査待ち · 50372779)",
        "/assets/cou-tab-gamer.jpg",
        "새싹 쿠우 게이머·밤샘·야식·게임 리액션 16종 미리보기",
        [pay("https://payhip.com/b/steWT", "index_gamer", "Payhip US$0.99"),
         soon("gamer-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("gamer-booth", SOON_BOOTH)])
    c_shop = card(
        "🌱 NEW · 12/20 라이브", "mint",
        "새싹 쿠우: 쇼핑·플렉스·택배 언박싱·짠테크", "Cou Sprout: Shopping Haul &amp; Thrifty · 16종",
        "카트 산더미 · 결제 버튼 앞 고민 · 플렉스 런웨이 포즈 · 텅 빈 저금통 · 택배 상자 산 · 언박싱 설렘 · 별 코인 저축 · 완판 절망 · 알뜰 발견 · 충동구매 후회 · 반값·무료배송 환호 · 빈 카트 명상 · 위시리스트 망원경 · 1+1 아이스크림 · 월급날 온라인 쇼핑 · 긴 영수증",
        'US$2.99 · 런칭 코드 <b>SHOP99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 39호 <b>심사 대기</b>(審査待ち · 50373015)",
        "/assets/cou-tab-shopping.jpg",
        "새싹 쿠우 쇼핑·플렉스·택배 언박싱·짠테크 16종 미리보기",
        [pay("https://payhip.com/b/WfrlG", "index_shopping", "Payhip US$0.99"),
         soon("shop-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("shop-booth", SOON_BOOTH)])
    c_pet = card(
        "🌱 NEW · 12/20 라이브", "mint",
        "새싹 쿠우: 반려동물·댕냥이 집사", "Cou Sprout: Pet Butler · 16종",
        "산책 줄 당김 · 냥이 꾹꾹이 · 짜먹는 간식 · 털 돌돌이 · 고양이 박스 점령 · 흙발 닦기 · 산책 후 뻗음 · 반려동물 셀피 · 간식 눈빛 · 동물병원 긴장 · 현관 환영 · 무릎 위 냥잠 · 머리 박치기 · 새벽 우다다 · 목욕 후 물기 흔들기 · 입양 기념일 케이크",
        'US$2.99 · 런칭 코드 <b>PAW99</b> → <span class="cou-99">US$0.99</span> (선착순 100명)',
        "LINE 40호 <b>심사 대기</b>(審査待ち · 50373434)",
        "/assets/cou-tab-pet.jpg",
        "새싹 쿠우 반려동물·댕냥이 집사 16종 미리보기",
        [pay("https://payhip.com/b/M3XWF", "index_pet_butler", "Payhip US$0.99"),
         soon("pet-booth", "BOOTH 준비 중", "booth soon"), store()],
        [note("pet-booth", SOON_BOOTH)])
    c_winter = card(
        "❄️ 겨울·온천 · Payhip · Gumroad 라이브", "sun",
        "쿠우 겨울·눈·온천·힐링", "Cou Panda Cozy Winter Snow &amp; Onsen · 16종",
        "눈사람과 목도리 · 붕어빵 · 유자 온천 · 귀마개·스카프 인사 · 니트 장갑 · 고타쓰와 귤 · 눈싸움 윙크 · 뜨개질 · 호빵 · 레트로 난로 코코아 · 투명 눈 우산 · 아이스 스케이트 · 핫팩 · 별 잠옷·양말 · 눈천사 · 오로라 소원",
        'US$2.99 · 런칭 코드 <b>WINTER99</b> → <span class="cou-99">US$0.99</span> (선착순 100명 · Gumroad 자동 적용)',
        "Gumroad 12/20 12:20 KST 게시 <b>라이브</b> (US$2.99 → US$0.99 자동 적용) · Payhip 라이브",
        "/assets/cou-tab-winter.jpg",
        "쿠우 겨울·눈·온천·힐링 16종 미리보기",
        [gum("https://gomgomhimusic.gumroad.com/l/cou-panda-winter-snow-onsen-sticker-pack", "index_winter_gumroad", "Gumroad US$0.99"),
         pay("https://payhip.com/b/AptBj", "index_winter_payhip", "Payhip US$0.99"), store()],
        [])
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

    # --- 탭 3b: 세대별·일상 (2026-12-20 14:00 추가 — 겨울·온천 Gumroad 라이브 · 2030 직장인 · 405060 가족 · 1020 Z세대
    #     2026-12-20 15:45 추가 — 새싹 쿠우 게이머 GAMER99 · 쇼핑 SHOP99 · 반려동물 집사 PAW99)
    p_daily = _panel(
        "cou-panel-daily", "cou-tab-daily", False,
        "같은 하루도 나이와 처지에 따라 다른 말이 필요합니다. 겨울·온천의 포근함, 2030 직장인의 칼퇴와 갓생, 203040 남성의 회식과 아재개그, 405060 가족의 안부와 효도, 1020 Z세대의 시험·알바·밈, 게이머의 밤샘·야식·게임 리액션, 쇼핑·플렉스·짠테크, 반려동물 집사의 하루까지 세대별·취미별 일상 16종 에디션을 모았어요.",
        c_winter + "\n" + c_office + "\n" + c_men + "\n" + c_family + "\n" + c_genz + "\n" + c_gamer + "\n" + c_shop + "\n" + c_pet)

    # --- 탭 4: 플래너·올인원 번들
    c_mega = card(
        "🎁 올인원 · Payhip · Gumroad 라이브", "lilac",
        "쿠우 올인원 메가 번들", "All-in-One Mega Bundle · 2027 플래너 + 색칠·한글 샘플러 + 스티커팩 3종 (96 PNG)",
        "56쪽 2027 디지털 플래너 + 22쪽 색칠·한글 샘플러 + 스티커팩 3종(카페·오시카쓰 · 크리스마스 · 오쇼가쓰) 96 PNG · 파일 150개 구성",
        'US$9.99 · 런칭 코드 <b>MEGA399</b> → <span class="cou-99">US$3.99</span> (US$6 할인)',
        "Gumroad 12/20 13:50 KST 게시 <b>라이브</b> (US$9.99 → US$3.99 자동 적용) · Payhip 라이브",
        "/assets/cou-tab-mega.jpg", "쿠우 올인원 메가 번들 미리보기",
        [pay("https://payhip.com/b/1quLU", "index_mega", "Payhip US$3.99"),
         gum("https://gomgomhimusic.gumroad.com/l/cou-panda-all-in-one-mega-bundle", "index_mega_gumroad", "Gumroad US$3.99"),
         store()],
        [])
    c_planner = card(
        "📒 2027 플래너 · Payhip · Gumroad 라이브", "mint",
        "2027 쿠우 디지털 플래너 &amp; 시 노트", "2027 Cou Panda Digital Planner &amp; Poem Diary · 56쪽 PDF + 스티커 24종",
        "2027 한국 공휴일이 반영된 월간·주간·일간 플래너 · 습관 트래커 · 『초설』 시 12편 수록 · 색칠 페이지 2쪽 · 메모 페이지 4쪽",
        'US$6.99 · 런칭 코드 <b>PLAN2027</b> → <span class="cou-99">US$2.99</span>',
        "Gumroad 12/20 14:29 KST 게시 <b>라이브</b> (US$6.99 → US$2.99) · Payhip 라이브",
        "/assets/cou-tab-planner.jpg", "2027 쿠우 디지털 플래너·시 노트 미리보기",
        [pay("https://payhip.com/b/w6rWK", "index_planner", "Payhip US$2.99"),
         gum("https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner", "index_planner_gumroad", "Gumroad US$2.99"),
         store()],
        [])
    c_wall = card(
        "🖼 배경화면 · Payhip · Gumroad 라이브", "sun",
        "쿠우 미적 배경화면 30종", "Aesthetic Wallpapers 30-Pack · iPhone · iPad · Desktop 4K",
        "파스텔 테마 10종 × 아이폰 1290×2796 · 아이패드 2048×2732 · 데스크톱 4K 3840×2160 · 잠금화면 시계 자리를 비워 둔 구성",
        'US$2.99 · 런칭 코드 <b>WALL99</b> → <span class="cou-99">US$0.99</span>',
        "Gumroad 12/20 게시 <b>라이브</b> (US$2.99 → US$0.99) · Payhip 라이브",
        "/assets/cou-tab-wallpapers.jpg", "쿠우 배경화면 30종 미리보기",
        [pay("https://payhip.com/b/E76AB", "index_wallpapers", "Payhip US$0.99"),
         gum("https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack", "index_wallpapers_gumroad", "Gumroad US$0.99"),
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
      <h3>LINE · OGQ · Stipop 심사 현황 <small style="font-weight:600;color:#8a7784;font-size:13px">(2026-12-20 21:30 기준)</small></h3>
      <ul>
        <li><b>LINE Creators Market</b>: <b>64팩 심사 대기</b>(審査待ち). 12월 20일 35~50호를 하루 만에 더했습니다: 35호 2030 여성 직장인(50371503) · 36호 405060 가족(50371901) · 37호 1020 Z세대(50372563) · 38호 게이머·밤샘·야식(50372779) · 39호 쇼핑·플렉스·텅장(50373015) · 40호 반려동물 집사(50373434) · 41호 힐링·딥슬립(50373656) · 42호 예스·노·오케이·거절(50373871) · 43호 미안해·사과·화해(50374106) · 44호 삐짐·화남·투정(50374383) · 45호 오열·눈물·감동(50374895) · 46호 굿모닝·굿나잇(50375144) · 47호 수줍·고마워(50375363) · 48호 주식·코인·투자 희비(50376824) · 49호 병원·치과·검진(50377253) · 50호 드라이브·주차·안전운전(50377477). 같은 날 제출한 멕시코(50370155) · 새싹 유머·텐션(50370434) · 203040 남성(50371000) · 도쿄(50338452) · 교토(50338655) · 두바이·중동(50365309) · 태국·대만(50365616) · K-POP(50365815) · K-푸드(50366124) · 새싹 25~28호(50367209 · 50367508 · 50368009 · 50368499)도 심사 중. 12월 21일 51~64호 14팩을 더했습니다: 51호 새싹 애니 1탄 일상·리액션(50409530) · 52호 새싹 애니 2탄 설렘·로맨스(50409622) · 53호 새싹 애니 3탄 굿모닝·굿나잇(50409728) · 54호 월드푸드(50409856) · 55호 카페·디저트(50409994) · 56호 생활·쇼핑·케어(50410103) · 57호 문화·자연·우주(50410194) · 58호 개발자·IT(50410304) · 59호 자취·집안일(50410472) · 60호 해외여행(50410644) · 61호 교회(50410876) · 62호 성당(50410974) · 63호 사찰(50411097) · 64호 평화(50411197). 12월 21일 요청 14/30회 사용</li>
        <li><b>Stipop Studio</b>: <b>45팩 Reviewing</b>(정지 41 + 애니메이션 4) · Office Reaction(30321) · Convenience Daily(30346) · Animated Everyday(30373) · Dubai Middle East(31101) · Thailand &amp; Taiwan(31109) · K-POP(31133) · K-Food(31158) · Sprout Heart Comfort(31168) · Sprout Romance(31182) · Sprout 365 Everyday(31191) · Indonesia Ramadan(31205) · Brazil Carnival(31213) · Philippines Fiesta(31223) · Paris K-Beauty(31248) · Mexico(31266) · Sprout Humor(31279) · 203040 Men's Moments(31289) · Cou Sprout Office Woman(31301) · 405060 Family Love(31332) · 1020 Gen Z Moments(31341) · Pet Butler(31370 · 21차) · Deep Sleep Calm(31383 · 22차) · Clinic &amp; Recovery(31397) · Drive &amp; Parking(31408) · World Food Tour(31424) · Dessert &amp; Eats(31433) · Life Shopping Care(31442 · 27차) · Culture Space(31450 · 28차) · Developer IT Meme(31459 · 29차) · Solo Home Chores(31468 · 30차) · Flight &amp; Duty Free(31480 · 31차) · Church &amp; Blessing(31487 · 32차) · Catholic &amp; Rosary(31499 · 33차) · Temple &amp; Lotus(31508 · 34차) · Peace &amp; Comfort(31517 · 35차) · Yes, No &amp; Okay(31529 · 36차) · Sorry &amp; Apology(31538 · 37차) · Angry &amp; Grumpy(31546 · 38차) · Crying &amp; Emotional(31556 · 39차) · Sleepy &amp; Good Night(31564 · 40차) · Shy &amp; Thank You(31571 · 41차) · Stock &amp; Crypto(31578 · 42차) · Cou Sprout Reaction Anim(31685 · 43차 · Animated US$1.99) · Cou Sprout Romance Anim(31696 · 44차 · Animated US$1.99) · Cou Sprout Greeting Anim(31704 · 45차 · Animated US$1.99)</li>
        <li><b>NAVER OGQ Market</b>: <b>Vol.1~30 발송·업로드 완료 · 심사중 30팩</b>(각 24종 · 누적 720종 · 정지 27 + 애니메이션 3 · 반려 0건). Vol.23 월드푸드·카페디저트 24종은 12월 20일 13:45 KST, Vol.24 생활케어·문화·우주 24종은 13:53 KST, Vol.25 개발자·IT·AI 직장인 12종 + 자취·집안일·분리수거 12종은 14:51 KST, Vol.26 해외여행·공항 12종 + 교회·기독교 안부 12종 24종은 15:35 KST에 발송해 네이버 메일함(fulab@naver.com) 수신(uid 2115)을 확인했습니다. Vol.27 성당·사찰·평화 24종(성당 8 · 사찰 8 · 평화 안부 8)은 15:40 KST에 발송해 네이버 메일함(fulab@naver.com) 수신(uid 2116)을 확인했습니다. Vol.28 새싹 쿠우 일상·리액션 애니메이션 24종은 19:41 KST(uid 2117), Vol.29 새싹 쿠우 심쿵·로맨스 애니메이션 24종은 19:43 KST(uid 2118), Vol.30 새싹 쿠우 인사·굿모닝·굿나잇 애니메이션 24종은 19:46 KST(uid 2120)에 발송했고, 회원님이 20:05 KST PC에서 OGQ 마켓에 업로드해 30팩(720종)이 심사중입니다(반려 0건). 승인된 팩은 아직 없습니다</li>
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
      <button type="button" class="cou-tab" role="tab" id="cou-tab-daily" aria-selected="false" aria-controls="cou-panel-daily" tabindex="-1" data-cou-tab="daily">👥 세대별·일상</button>
      <button type="button" class="cou-tab" role="tab" id="cou-tab-bundle" aria-selected="false" aria-controls="cou-panel-bundle" tabindex="-1" data-cou-tab="bundle">🎁 플래너·올인원 번들</button>
    </div>

    <div class="cou-panels">
%(panels)s
    </div>

%(platform)s
  </div>
</section>''' % {"panels": "\n".join([p_sprout, p_travel, p_kwave, p_daily, p_bundle]), "platform": platform}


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
    c_humor = card(
        "🌱 NEW · live 20 Dec 2026", "mint",
        "Cou Sprout: Global Humor &amp; High-Tension Reaction", "Cou Sprout Global Humor High-Tension Reaction Digital Sticker Pack: 16 Kawaii PNGs",
        "Rolling belly laugh · jaw-drop shock · scheming round glasses · popcorn watch · cold sweat shiver · puffed cheeks pout · disco ball dance · cool shades thumbs up · rainbow happy faint · energy chug · pillow kick · standing ovation · golden star shower · detective lens · soul float · rocket launch",
        'US$2.99 · launch code <b>HUMOR99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 33 under review (審査待ち · sticker ID 50370434)",
        "/assets/cou-tab-humor.jpg",
        "Cou Sprout Global Humor and High-Tension Reaction 16-sticker preview sheet",
        [pay("https://payhip.com/b/lhRuK", "cou_page_sprout_humor", "Payhip US$0.99"),
         soon("sprout-u-booth", "BOOTH soon", "booth soon"), store()],
        [note("sprout-u-booth", SOON_BOOTH)])
    p_sprout = _panel(
        "cou-panel-sprout", "cou-tab-sprout", True,
        "Two living sprouts on his head perk up with joy and lean in softly when you need comfort. Pick the feeling closest to your heart today. Four Sprout packs are live on Payhip: Heart-Comfort &amp; Healing, Sprout Romance, Sprout 365 and Global Humor &amp; High-Tension Reaction.",
        c1 + "\n" + c2 + "\n" + c3 + "\n" + c_humor,
        '\n        <p class="cou-foot">🌱 Every Sprout edition shows the two green leaves on top of Cou\'s head in every single sticker, bending into a heart or drooping gently to match the mood. Heart-Comfort &amp; Healing, Sprout Romance, Sprout 365 and Global Humor &amp; High-Tension Reaction are live on Payhip.</p>')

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
    c_mexico = card(
        "🇲🇽 Mexico · live 20 Dec 2026", "sun",
        "Cou Panda Mexico Taco, Mariachi &amp; Fiesta Edition", "Cou Panda Mexico Taco Mariachi and Fiesta Edition Digital Sticker Pack: 16 Kawaii PNGs",
        "Pastel sombrero &amp; serape · mariachi guitar · tacos in both paws · guacamole &amp; nachos · star pinata · papel picado jump · cactus pot hug · marigold garland · axolotl plush · churros &amp; hot chocolate · Maya pyramid · Cancun hammock nap · tamale &amp; burrito · amigo finger heart · fiesta fireworks · starlight goodnight",
        'US$2.99 · launch code <b>MEXICO99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 32 under review (審査待ち · sticker ID 50370155)",
        "/assets/cou-tab-mexico.jpg", "Cou Panda Mexico Taco Mariachi and Fiesta Edition 16-sticker preview sheet",
        [pay("https://payhip.com/b/XC6VB", "cou_page_mexico", "Payhip US$0.99"),
         soon("mexico-booth", "BOOTH soon", "booth soon"), store()],
        [note("mexico-booth", SOON_BOOTH)])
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
        "Cou travelled from the cherry blossom streets of Tokyo and the bamboo groves of Kyoto to Songkran in Thailand, the red lanterns of Jiufen, the desert of Dubai, Ramadan and Bali in Indonesia, the carnival and samba of Brazil and the tacos and mariachi of Mexico. Each country gets 16 sweet and lucky moments.",
        c_tokyo + "\n" + c_kyoto + "\n" + c_thai + "\n" + c_dubai + "\n" + c_indo + "\n" + c_brazil + "\n" + c_mexico, travel_shorts)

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
    c_men = card(
        "👨 203040 Men · live 20 Dec 2026", "sun",
        "Cou Panda 203040 Men's Hoesik, Gym &amp; Dad Joke", "Cou Panda 203040 Men's Hoesik Gym &amp; Dad Joke Digital Sticker Pack: 16 Kawaii PNGs",
        "Gym dumbbell curl · protein shake chug · hoesik beer toast · sleepy ride home · Monday commute · dad joke wink · dad joke cringe · sauna refresh · campfire fishing · soccer sprint · baseball swing · sofa lazy · cold sweat please · bonus heart eyes · spicy jjamppong · Friday high five jump",
        'US$2.99 · launch code <b>MEN99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 34 under review (審査待ち · sticker ID 50371000)",
        "/assets/cou-tab-men.jpg", "Cou Panda 203040 Men's Hoesik Gym and Dad Joke 16-sticker preview",
        [pay("https://payhip.com/b/uqTjQ", "cou_page_men_203040", "Payhip US$0.99"),
         soon("men-booth", "BOOTH soon", "booth soon"), store()],
        [note("men-booth", SOON_BOOTH)])
    c_office = card(
        "👩 2030 Office Woman · live 20 Dec 2026", "mint",
        "Cou Sprout: 2030 Office Woman &amp; Gatsaeng", "Cou Sprout: 2030 Office Woman &amp; Gatsaeng Digital Sticker Pack: 16 Kawaii PNGs",
        "Iced americano transfusion before work · lunch menu dilemma · sweating under the boss's eye · clock-out cheer at the clock · overtime daze with dark circles · payday sparkle · salad vs midnight snack temptation · weekend bed sticky · gatsaeng pilates stretch · gatsaeng night run · parcel unboxing joy · vacation airplane · late rush with toast in mouth · struggling not to doze in a meeting · group chat laugh · self-hug after work",
        'US$2.99 · launch code <b>OFFICE2030</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 35 under review (審査待ち · sticker ID 50371503) · Stipop 31301 Reviewing",
        "/assets/cou-tab-office.jpg",
        "Cou Sprout 2030 Office Woman and Gatsaeng 16-sticker preview sheet",
        [pay("https://payhip.com/b/5c4HU", "cou_page_office_2030", "Payhip US$0.99"),
         soon("office-booth", "BOOTH soon", "booth soon"), store()],
        [note("office-booth", SOON_BOOTH)])
    c_family = card(
        "👨‍👩‍👧 405060 Family · live 20 Dec 2026", "sun",
        "Cou Panda: 405060 Family Group Chat &amp; Filial Love", "Cou Panda: 405060 Family Group Chat &amp; Filial Love Digital Sticker Pack (16 Kawaii PNGs)",
        "Warm morning hello wave · citron tea tray · hiking yahoo cheer · bojagi bundle of side dishes · grateful bow · carnation bouquet · seaweed soup table · pat pat with heart · umbrella care · vitamins thumbs up · flower bench calm · family photo album · safe drive wink · birthday cake joy · sunset goodnight · four-leaf clover",
        'US$2.99 · launch code <b>FAMILY99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 36 under review (審査待ち · sticker ID 50371901) · Stipop 31332 Reviewing",
        "/assets/cou-tab-family.jpg",
        "Cou Panda 405060 Family Group Chat and Filial Love 16-sticker preview sheet",
        [pay("https://payhip.com/b/0dqo7", "cou_page_family_405060", "Payhip US$0.99"),
         soon("family-booth", "BOOTH soon", "booth soon"), store()],
        [note("family-booth", SOON_BOOTH)])
    c_genz = card(
        "🎓 1020 Gen Z · live 20 Dec 2026", "sun",
        "Cou Panda: 1020 Gen Z Exam &amp; Part-Time &amp; Meme", "Cou Panda: 1020 Gen Z Exam & Part-Time & Meme Digital Sticker Pack (16 Kawaii PNGs)",
        "Exam cram night · exam pass jump · exam result meltdown · part-time counter wave · part-time soul drain · payday treasure box · headphones vibe · mirror selfie · tanghulu and bubble tea · suspicious squint · laser focus · thumbs up happy tears · class yawn doze · vacation bag toss · 10-minute dash · 3 AM phone giggle",
        'US$2.99 · launch code <b>GENZ99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 37 under review (審査待ち · sticker ID 50372563) · Stipop 31341 Reviewing",
        "/assets/cou-tab-genz.jpg",
        "Cou Panda 1020 Gen Z Exam and Part-Time and Meme 16-sticker preview sheet",
        [pay("https://payhip.com/b/5asRL", "cou_page_genz_1020", "Payhip US$0.99"),
         soon("genz-booth", "BOOTH soon", "booth soon"), store()],
        [note("genz-booth", SOON_BOOTH)])
    c_gamer = card(
        "🌱 NEW · live 20 Dec 2026", "mint",
        "Cou Sprout: Gamer &amp; All-Nighter &amp; Midnight Snack", "Cou Sprout: Gamer &amp; All-Nighter Digital Sticker Pack · 16 PNGs",
        "Headset focus · victory crown trophy · defeat rain cloud · lag rage glare · 2 AM cup noodle · chicken cola tray · energy cans spark · click frenzy · queue doze · gacha jackpot · empty wallet · nice play wink · stretch break · sunrise shock · blanket burrow · one more game",
        'US$2.99 · launch code <b>GAMER99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 38 under review (審査待ち · sticker ID 50372779)",
        "/assets/cou-tab-gamer.jpg",
        "Cou Sprout Gamer and All-Nighter and Midnight Snack 16-sticker preview sheet",
        [pay("https://payhip.com/b/steWT", "cou_page_gamer", "Payhip US$0.99"),
         soon("gamer-booth", "BOOTH soon", "booth soon"), store()],
        [note("gamer-booth", SOON_BOOTH)])
    c_shop = card(
        "🌱 NEW · live 20 Dec 2026", "mint",
        "Cou Sprout: Shopping Haul, Flex &amp; Smart Thrifty", "Cou Sprout: Shopping Haul &amp; Thrifty Digital Sticker Pack · 16 PNGs",
        "Cart overload push · checkout button hesitation · flex haul runway pose · empty piggy bank shock · delivery box mountain · unboxing glow · thrift coin star piggy bank · sold out despair · bargain tag wink · impulse buy regret · half price free shipping dance · empty cart meditation · wishlist treasure hunt · one plus one double ice cream · payday online shopping · long receipt ribbon",
        'US$2.99 · launch code <b>SHOP99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 39 under review (審査待ち · sticker ID 50373015)",
        "/assets/cou-tab-shopping.jpg",
        "Cou Sprout Shopping Haul and Flex and Smart Thrifty 16-sticker preview sheet",
        [pay("https://payhip.com/b/WfrlG", "cou_page_shopping", "Payhip US$0.99"),
         soon("shop-booth", "BOOTH soon", "booth soon"), store()],
        [note("shop-booth", SOON_BOOTH)])
    c_pet = card(
        "🌱 NEW · live 20 Dec 2026", "mint",
        "Cou Sprout: Pet Butler", "Cou Sprout: Pet Butler Digital Sticker Pack · 16 Kawaii Pet PNGs",
        "Walk leash pull · cat knead on my belly · squeeze treat joy · lint roller fur · cat box claim · muddy paw wipe · post-walk sploot · pet selfie · begging puppy eyes · vet day nerves · welcome home puppy · lap cat sleep · cat head bunt · night zoomies · bath shake splash · gotcha day cake",
        'US$2.99 · launch code <b>PAW99</b> → <span class="cou-99">US$0.99</span> (first 100 orders)',
        "LINE pack 40 under review (審査待ち · sticker ID 50373434)",
        "/assets/cou-tab-pet.jpg",
        "Cou Sprout Pet Butler 16-sticker preview sheet",
        [pay("https://payhip.com/b/M3XWF", "cou_page_pet_butler", "Payhip US$0.99"),
         soon("pet-booth", "BOOTH soon", "booth soon"), store()],
        [note("pet-booth", SOON_BOOTH)])
    c_winter = card(
        "❄️ Winter &amp; Onsen · live on Payhip and Gumroad", "sun",
        "Cou Panda Cozy Winter Snow &amp; Onsen", "Cou Panda Cozy Winter Snow &amp; Onsen Digital Sticker Pack: 16 Kawaii PNGs",
        "Mini snowman and scarf · steaming taiyaki · yuzu outdoor onsen · earmuffs and scarf wave · knitted mittens · kotatsu and mandarin · snowball wink · knitting a scarf · steamed bun smile · retro stove and marshmallow cocoa · clear snow umbrella · pastel ice skates · hot pack cheeks · star pajamas and socks · snow angel · aurora wish",
        'US$2.99 · launch code <b>WINTER99</b> → <span class="cou-99">US$0.99</span> (first 100 orders · applied automatically on Gumroad)',
        "Gumroad <b>live</b> (published 20 Dec 2026 12:20 KST · US$2.99 → US$0.99 applied at checkout) · Payhip live",
        "/assets/cou-tab-winter.jpg",
        "Cou Panda Cozy Winter Snow and Onsen 16-sticker preview",
        [gum("https://gomgomhimusic.gumroad.com/l/cou-panda-winter-snow-onsen-sticker-pack", "cou_page_winter_gumroad", "Gumroad US$0.99"),
         pay("https://payhip.com/b/AptBj", "cou_page_winter_payhip", "Payhip US$0.99"), store()],
        [])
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

    # --- tab 3b: Generations & Everyday (added 2026-12-20 14:00 — Winter Onsen live on Gumroad, 2030 Office Woman, 405060 Family, 1020 Gen Z
    #     2026-12-20 15:45 added — Cou Sprout Gamer GAMER99 · Shopping SHOP99 · Pet Butler PAW99)
    p_daily = _panel(
        "cou-panel-daily", "cou-tab-daily", False,
        "The same day needs different words at every stage of life. The warmth of Winter and Onsen, the clock-out and gatsaeng of the 2030 office worker, the 203040 men's hoesik and dad jokes, the 405060 family good-morning and filial love, the 1020 Gen Z exams, part-time shifts and memes, the gamer's all-nighter and midnight snacks, the shopping haul and smart thrifty life, and the pet butler's day with a puppy and a cat: sixteen-sticker editions for every generation and hobby.",
        c_winter + "\n" + c_office + "\n" + c_men + "\n" + c_family + "\n" + c_genz + "\n" + c_gamer + "\n" + c_shop + "\n" + c_pet)

    c_mega = card(
        "🎁 All-in-One · live on Payhip and Gumroad", "lilac",
        "Cou Panda All-in-One Mega Bundle", "2027 Digital Planner + Coloring &amp; Hangul Sampler + 3 Sticker Packs (96 PNGs)",
        "56-page 2027 hyperlinked digital planner + 22-page Coloring &amp; Hangul Sampler + 3 themed sticker packs (Cafe &amp; Oshikatsu · Christmas · Oshogatsu) · 96 PNGs · 150 files",
        'US$9.99 · launch code <b>MEGA399</b> → <span class="cou-99">US$3.99</span> (US$6 off)',
        "Gumroad <b>live</b> (published 20 Dec 2026 13:50 KST · US$9.99 → US$3.99 applied at checkout) · Payhip live",
        "/assets/cou-tab-mega.jpg", "Cou Panda All-in-One Mega Bundle preview",
        [pay("https://payhip.com/b/1quLU", "cou_page_mega", "Payhip US$3.99"),
         gum("https://gomgomhimusic.gumroad.com/l/cou-panda-all-in-one-mega-bundle", "cou_page_mega_gumroad", "Gumroad US$3.99"),
         store()],
        [])
    c_planner = card(
        "📒 2027 Planner · live on Payhip and Gumroad", "mint",
        "2027 Cou Panda Digital Planner &amp; Poem Diary", "56-Page Hyperlinked PDF + 24 Stickers",
        "12 monthly planners with 2027 Korean public holidays · weekly and daily pages · habit trackers · 12 CHOSEOL poem notes in Korean and English · 2 coloring pages · 4 note pages",
        'US$6.99 · launch code <b>PLAN2027</b> → <span class="cou-99">US$2.99</span>',
        "Gumroad <b>live</b> (published 20 Dec 2026 14:29 KST · US$6.99 → US$2.99) · Payhip live",
        "/assets/cou-tab-planner.jpg", "2027 Cou Panda Digital Planner and Poem Diary preview",
        [pay("https://payhip.com/b/w6rWK", "cou_page_planner", "Payhip US$2.99"),
         gum("https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner", "cou_page_planner_gumroad", "Gumroad US$2.99"),
         store()],
        [])
    c_wall = card(
        "🖼 Wallpapers · live on Payhip and Gumroad", "sun",
        "Cou Panda Aesthetic Wallpapers 30-Pack", "iPhone · iPad · Desktop 4K",
        "10 pastel themes × 3 sizes: iPhone 1290×2796 (top kept clear for the lock-screen clock) · iPad 2048×2732 · Desktop 4K 3840×2160",
        'US$2.99 · launch code <b>WALL99</b> → <span class="cou-99">US$0.99</span>',
        "Gumroad <b>live</b> (published 20 Dec 2026 · US$2.99 → US$0.99) · Payhip live",
        "/assets/cou-tab-wallpapers.jpg", "Cou Panda Aesthetic Wallpapers 30-Pack preview",
        [pay("https://payhip.com/b/E76AB", "cou_page_wallpapers", "Payhip US$0.99"),
         gum("https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack", "cou_page_wallpapers_gumroad", "Gumroad US$0.99"),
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
      <h3>LINE · OGQ · Stipop review status <small style="font-weight:600;color:#8a7784;font-size:13px">(as of 20 December 2026, 21:30 KST)</small></h3>
      <ul>
        <li><b>LINE Creators Market</b>: <b>64 packs under review (審査待ち)</b>. Packs 35 to 50 were added on 20 December 2026: 35 Office Woman (50371503) · 36 405060 Family (50371901) · 37 1020 Gen Z (50372563) · 38 Gamer &amp; All-Nighter (50372779) · 39 Shopping Haul &amp; Thrifty (50373015) · 40 Pet Butler (50373434) · 41 Healing &amp; Deep Sleep (50373656) · 42 Yes No OK Decline (50373871) · 43 Sorry &amp; Apology (50374106) · 44 Pout &amp; Grumpy (50374383) · 45 Crying &amp; Emotional (50374895) · 46 Good Morning &amp; Night (50375144) · 47 Shy &amp; Thank You (50375363) · 48 Stock &amp; Crypto (50376824) · 49 Clinic &amp; Checkup (50377253) · 50 Drive &amp; Parking (50377477). Also in review from the same day: Mexico (50370155) · Sprout Humor (50370434) · 203040 Men (50371000) · Tokyo (50338452) · Kyoto (50338655) · Dubai &amp; Middle East (50365309) · Thailand &amp; Taiwan (50365616) · K-POP (50365815) · K-Food &amp; Mukbang (50366124) and Sprout packs 25 to 28 (50367209 · 50367508 · 50368009 · 50368499). Packs 51 to 64 were added on 21 December 2026: 51 Sprout Animated 1 (50409530) · 52 Sprout Animated 2 (50409622) · 53 Sprout Animated 3 (50409728) · 54 World Food Tour (50409856) · 55 Cafe, Dessert &amp; Street Food (50409994) · 56 Lifestyle, Shopping, Beauty &amp; Care (50410103) · 57 Culture, Campus, Nature &amp; Space (50410194) · 58 Developer, IT &amp; AI (50410304) · 59 Solo Home, Chores &amp; Cooking (50410472) · 60 Flight &amp; Overseas Travel (50410644) · 61 Church, Faith, Gratitude &amp; Blessing (50410876) · 62 Catholic, Rosary &amp; Peace (50410974) · 63 Temple, Zen &amp; Lotus (50411097) · 64 Peace, Comfort &amp; Mindfulness (50411197). 14 of 30 daily submissions used on 21 December 2026</li>
        <li><b>Stipop Studio</b>: <b>45 packs Reviewing</b> (41 static + 4 animated) · Office Reaction (30321) · Convenience Daily (30346) · Animated Everyday (30373) · Dubai Middle East (31101) · Thailand &amp; Taiwan (31109) · K-POP (31133) · K-Food (31158) · Sprout Heart Comfort (31168) · Sprout Romance (31182) · Sprout 365 Everyday (31191) · Indonesia Ramadan (31205) · Brazil Carnival (31213) · Philippines Fiesta (31223) · Paris K-Beauty (31248) · Mexico (31266) · Sprout Humor (31279) · 203040 Men's Moments (31289) · Office Woman (31301) · 405060 Family Love (31332) · 1020 Gen Z Moments (31341) · Pet Butler (31370 · pack 21) · Deep Sleep Calm (31383 · pack 22) · Clinic &amp; Recovery (31397) · Drive &amp; Parking (31408) · World Food Tour (31424) · Dessert &amp; Eats (31433) · Life Shopping Care (31442 · pack 27) · Culture Space (31450 · pack 28) · Developer IT Meme (31459 · pack 29) · Solo Home Chores (31468 · pack 30) · Flight &amp; Duty Free (31480 · pack 31) · Church &amp; Blessing (31487 · pack 32) · Catholic &amp; Rosary (31499 · pack 33) · Temple &amp; Lotus (31508 · pack 34) · Peace &amp; Comfort (31517 · pack 35) · Yes, No &amp; Okay (31529 · pack 36) · Sorry &amp; Apology (31538 · pack 37) · Angry &amp; Grumpy (31546 · pack 38) · Crying &amp; Emotional (31556 · pack 39) · Sleepy &amp; Good Night (31564 · pack 40) · Shy &amp; Thank You (31571 · pack 41) · Stock &amp; Crypto (31578 · pack 42) · Cou Sprout Reaction Anim (31685 · pack 43 · Animated US$1.99) · Cou Sprout Romance Anim (31696 · pack 44 · Animated US$1.99) · Cou Sprout Greeting Anim (31704 · pack 45 · Animated US$1.99)</li>
        <li><b>NAVER OGQ Market</b>: <b>Vol.1 to 30 sent and uploaded · 30 packs in review</b> (24 stickers each · 720 stickers in all · 27 static + 3 animated · 0 rejected). Vol.23 World Food &amp; Cafe Dessert was emailed on 20 December 2026 at 13:45 KST, Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST, Vol.25 Developer &amp; IT Office plus Home &amp; Chores at 14:51 KST and Vol.26 Overseas Travel &amp; Airport plus Church Faith (24 stickers) at 15:35 KST, all received in the store's NAVER mailbox (fulab@naver.com · uid 2114 · 2115). Vol.27 Catholic · Temple · Peace (24 stickers) was emailed on 20 December 2026 at 15:40 KST, received in the store's NAVER mailbox (fulab@naver.com · uid 2116). Vol.28 Sprout Reaction animation (24 stickers) was emailed at 19:41 KST (uid 2117), Vol.29 Sprout Romance animation at 19:43 KST (uid 2118) and Vol.30 Sprout Greeting animation at 19:46 KST (uid 2120); the owner uploaded all three to NAVER OGQ Market from a PC at 20:05 KST. 30 packs (720 stickers) are in review (0 rejected). No pack has been approved yet</li>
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
      <button type="button" class="cou-tab" role="tab" id="cou-tab-daily" aria-selected="false" aria-controls="cou-panel-daily" tabindex="-1" data-cou-tab="daily">👥 Generations &amp; Everyday</button>
      <button type="button" class="cou-tab" role="tab" id="cou-tab-bundle" aria-selected="false" aria-controls="cou-panel-bundle" tabindex="-1" data-cou-tab="bundle">🎁 Planner &amp; Mega Bundle</button>
    </div>

    <div class="cou-panels">
%(panels)s
    </div>

%(platform)s
  </div>
</section>''' % {"panels": "\n".join([p_sprout, p_travel, p_kwave, p_daily, p_bundle]), "platform": platform}


if __name__ == "__main__":
    print(len(section_ko().encode()), len(section_en().encode()))
