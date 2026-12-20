# -*- coding: utf-8 -*-
"""2026-12-20 14:55 — 소스 빌더 갱신(멱등).

1) _cou_tabs_1220.py — 2027 플래너 · 배경화면 30종 카드에 Gumroad 라이브 버튼/상태 추가(KO·EN),
   심사 현황(LINE 50팩 · Stipop 26팩 Reviewing · OGQ Vol.1~24 발송 + Vol.25 진행 중) 갱신.
2) _build_cou_stickers_page_1219.py — 군대·충성 Gumroad 라이브(slug) 연결, GUMROAD_WAITING 제거,
   lead·note·review status 갱신, 디지털 팩 표 3종에 Gumroad 링크, 30초 체크리스트·베트남 교실팩 Gumroad 안내.
"""
import io, os

D = os.path.dirname(os.path.abspath(__file__))


def patch(name, edits):
    p = os.path.join(D, name)
    s = io.open(p, encoding="utf-8").read()
    orig = s
    for old, new in edits:
        n = s.count(old)
        if n == 0 and new in s:
            continue  # already applied
        assert n == 1, "%s: anchor count %d for %r" % (name, n, old[:80])
        s = s.replace(old, new, 1)
    if s != orig:
        io.open(p, "w", encoding="utf-8", newline="\n").write(s)
    print(name, "changed" if s != orig else "unchanged")


# ------------------------------------------------------------------ _cou_tabs_1220.py
patch("_cou_tabs_1220.py", [
    # --- KO planner
    ('        "📒 2027 플래너 · 12/19 라이브", "mint",\n'
     '        "2027 쿠우 디지털 플래너 &amp; 시 노트", "2027 Cou Panda Digital Planner &amp; Poem Diary · 56쪽 PDF + 스티커 24종",\n'
     '        "2027 한국 공휴일이 반영된 월간·주간·일간 플래너 · 습관 트래커 · 『초설』 시 12편 수록 · 색칠 페이지 2쪽 · 메모 페이지 4쪽",\n'
     '        \'US$6.99 · 런칭 코드 <b>PLAN2027</b> → <span class="cou-99">US$2.99</span>\',\n'
     '        None,\n'
     '        "/assets/cou-tab-planner.jpg", "2027 쿠우 디지털 플래너·시 노트 미리보기",\n'
     '        [pay("https://payhip.com/b/w6rWK", "index_planner", "Payhip US$2.99"),\n'
     '         store()],\n'
     '        [])',
     '        "📒 2027 플래너 · Payhip · Gumroad 라이브", "mint",\n'
     '        "2027 쿠우 디지털 플래너 &amp; 시 노트", "2027 Cou Panda Digital Planner &amp; Poem Diary · 56쪽 PDF + 스티커 24종",\n'
     '        "2027 한국 공휴일이 반영된 월간·주간·일간 플래너 · 습관 트래커 · 『초설』 시 12편 수록 · 색칠 페이지 2쪽 · 메모 페이지 4쪽",\n'
     '        \'US$6.99 · 런칭 코드 <b>PLAN2027</b> → <span class="cou-99">US$2.99</span>\',\n'
     '        "Gumroad 12/20 14:29 KST 게시 <b>라이브</b> (US$6.99 → US$2.99) · Payhip 라이브",\n'
     '        "/assets/cou-tab-planner.jpg", "2027 쿠우 디지털 플래너·시 노트 미리보기",\n'
     '        [pay("https://payhip.com/b/w6rWK", "index_planner", "Payhip US$2.99"),\n'
     '         gum("https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner", "index_planner_gumroad", "Gumroad US$2.99"),\n'
     '         store()],\n'
     '        [])'),
    # --- KO wallpapers
    ('        "🖼 배경화면 · 12/19 라이브", "sun",\n'
     '        "쿠우 미적 배경화면 30종", "Aesthetic Wallpapers 30-Pack · iPhone · iPad · Desktop 4K",\n'
     '        "파스텔 테마 10종 × 아이폰 1290×2796 · 아이패드 2048×2732 · 데스크톱 4K 3840×2160 · 잠금화면 시계 자리를 비워 둔 구성",\n'
     '        \'US$2.99 · 런칭 코드 <b>WALL99</b> → <span class="cou-99">US$0.99</span>\',\n'
     '        None,\n'
     '        "/assets/cou-tab-wallpapers.jpg", "쿠우 배경화면 30종 미리보기",\n'
     '        [pay("https://payhip.com/b/E76AB", "index_wallpapers", "Payhip US$0.99"),\n'
     '         store()],\n'
     '        [])',
     '        "🖼 배경화면 · Payhip · Gumroad 라이브", "sun",\n'
     '        "쿠우 미적 배경화면 30종", "Aesthetic Wallpapers 30-Pack · iPhone · iPad · Desktop 4K",\n'
     '        "파스텔 테마 10종 × 아이폰 1290×2796 · 아이패드 2048×2732 · 데스크톱 4K 3840×2160 · 잠금화면 시계 자리를 비워 둔 구성",\n'
     '        \'US$2.99 · 런칭 코드 <b>WALL99</b> → <span class="cou-99">US$0.99</span>\',\n'
     '        "Gumroad 12/20 게시 <b>라이브</b> (US$2.99 → US$0.99) · Payhip 라이브",\n'
     '        "/assets/cou-tab-wallpapers.jpg", "쿠우 배경화면 30종 미리보기",\n'
     '        [pay("https://payhip.com/b/E76AB", "index_wallpapers", "Payhip US$0.99"),\n'
     '         gum("https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack", "index_wallpapers_gumroad", "Gumroad US$0.99"),\n'
     '         store()],\n'
     '        [])'),
    # --- EN planner
    ('        "📒 2027 Planner · live 19 Dec 2026", "mint",\n'
     '        "2027 Cou Panda Digital Planner &amp; Poem Diary", "56-Page Hyperlinked PDF + 24 Stickers",\n'
     '        "12 monthly planners with 2027 Korean public holidays · weekly and daily pages · habit trackers · 12 CHOSEOL poem notes in Korean and English · 2 coloring pages · 4 note pages",\n'
     '        \'US$6.99 · launch code <b>PLAN2027</b> → <span class="cou-99">US$2.99</span>\',\n'
     '        None,\n'
     '        "/assets/cou-tab-planner.jpg", "2027 Cou Panda Digital Planner and Poem Diary preview",\n'
     '        [pay("https://payhip.com/b/w6rWK", "cou_page_planner", "Payhip US$2.99"),\n'
     '         store()],\n'
     '        [])',
     '        "📒 2027 Planner · live on Payhip and Gumroad", "mint",\n'
     '        "2027 Cou Panda Digital Planner &amp; Poem Diary", "56-Page Hyperlinked PDF + 24 Stickers",\n'
     '        "12 monthly planners with 2027 Korean public holidays · weekly and daily pages · habit trackers · 12 CHOSEOL poem notes in Korean and English · 2 coloring pages · 4 note pages",\n'
     '        \'US$6.99 · launch code <b>PLAN2027</b> → <span class="cou-99">US$2.99</span>\',\n'
     '        "Gumroad <b>live</b> (published 20 Dec 2026 14:29 KST · US$6.99 → US$2.99) · Payhip live",\n'
     '        "/assets/cou-tab-planner.jpg", "2027 Cou Panda Digital Planner and Poem Diary preview",\n'
     '        [pay("https://payhip.com/b/w6rWK", "cou_page_planner", "Payhip US$2.99"),\n'
     '         gum("https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner", "cou_page_planner_gumroad", "Gumroad US$2.99"),\n'
     '         store()],\n'
     '        [])'),
    # --- EN wallpapers
    ('        "🖼 Wallpapers · live 19 Dec 2026", "sun",\n'
     '        "Cou Panda Aesthetic Wallpapers 30-Pack", "iPhone · iPad · Desktop 4K",\n'
     '        "10 pastel themes × 3 sizes: iPhone 1290×2796 (top kept clear for the lock-screen clock) · iPad 2048×2732 · Desktop 4K 3840×2160",\n'
     '        \'US$2.99 · launch code <b>WALL99</b> → <span class="cou-99">US$0.99</span>\',\n'
     '        None,\n'
     '        "/assets/cou-tab-wallpapers.jpg", "Cou Panda Aesthetic Wallpapers 30-Pack preview",\n'
     '        [pay("https://payhip.com/b/E76AB", "cou_page_wallpapers", "Payhip US$0.99"),\n'
     '         store()],\n'
     '        [])',
     '        "🖼 Wallpapers · live on Payhip and Gumroad", "sun",\n'
     '        "Cou Panda Aesthetic Wallpapers 30-Pack", "iPhone · iPad · Desktop 4K",\n'
     '        "10 pastel themes × 3 sizes: iPhone 1290×2796 (top kept clear for the lock-screen clock) · iPad 2048×2732 · Desktop 4K 3840×2160",\n'
     '        \'US$2.99 · launch code <b>WALL99</b> → <span class="cou-99">US$0.99</span>\',\n'
     '        "Gumroad <b>live</b> (published 20 Dec 2026 · US$2.99 → US$0.99) · Payhip live",\n'
     '        "/assets/cou-tab-wallpapers.jpg", "Cou Panda Aesthetic Wallpapers 30-Pack preview",\n'
     '        [pay("https://payhip.com/b/E76AB", "cou_page_wallpapers", "Payhip US$0.99"),\n'
     '         gum("https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack", "cou_page_wallpapers_gumroad", "Gumroad US$0.99"),\n'
     '         store()],\n'
     '        [])'),
    # --- platform KO
    ('<h3>LINE · OGQ · Stipop 심사 현황 <small style="font-weight:600;color:#8a7784;font-size:13px">(2026-12-20 14:05 기준)</small></h3>',
     '<h3>LINE · OGQ · Stipop 심사 현황 <small style="font-weight:600;color:#8a7784;font-size:13px">(2026-12-20 14:55 기준)</small></h3>'),
    ('<li><b>Stipop Studio</b>: <b>20팩 Reviewing</b> · Office Reaction(30321) · Convenience Daily(30346) · Animated Everyday(30373) · Dubai Middle East(31101) · Thailand &amp; Taiwan(31109) · K-POP(31133) · K-Food(31158) · Sprout Heart Comfort(31168) · Sprout Romance(31182) · Sprout 365 Everyday(31191) · Indonesia Ramadan(31205) · Brazil Carnival(31213) · Philippines Fiesta(31223) · Paris K-Beauty(31248) · Mexico(31266) · Sprout Humor(31279) · 203040 Men\'s Moments(31289) · Cou Sprout Office Woman(31301) · 405060 Family Love(31332) · 1020 Gen Z Moments(31341). 21~22차(반려동물·힐링) 제출 진행 중</li>',
     '<li><b>Stipop Studio</b>: <b>26팩 Reviewing</b> · Office Reaction(30321) · Convenience Daily(30346) · Animated Everyday(30373) · Dubai Middle East(31101) · Thailand &amp; Taiwan(31109) · K-POP(31133) · K-Food(31158) · Sprout Heart Comfort(31168) · Sprout Romance(31182) · Sprout 365 Everyday(31191) · Indonesia Ramadan(31205) · Brazil Carnival(31213) · Philippines Fiesta(31223) · Paris K-Beauty(31248) · Mexico(31266) · Sprout Humor(31279) · 203040 Men\'s Moments(31289) · Cou Sprout Office Woman(31301) · 405060 Family Love(31332) · 1020 Gen Z Moments(31341) · Clinic &amp; Recovery(31397) · Drive &amp; Parking(31408) · World Food Tour(31424) · Dessert &amp; Eats(31433)</li>'),
    ('<li><b>NAVER OGQ Market</b>: <b>Vol.1~24 발송 완료</b>(각 24종). Vol.23 월드푸드·카페디저트 24종은 12월 20일 13:45 KST, Vol.24 생활케어·문화·우주 24종은 13:53 KST에 발송해 네이버 메일함(fulab@naver.com) 수신을 확인했습니다. 아직 승인된 팩은 없습니다</li>',
     '<li><b>NAVER OGQ Market</b>: <b>Vol.1~24 발송 완료 · Vol.25 발송 진행 중</b>(각 24종). Vol.23 월드푸드·카페디저트 24종은 12월 20일 13:45 KST, Vol.24 생활케어·문화·우주 24종은 13:53 KST에 발송해 네이버 메일함(fulab@naver.com) 수신을 확인했습니다. Vol.25는 개발자·IT·AI 직장인 12종 + 자취·집안일·분리수거 12종 = 24종입니다. 아직 승인된 팩은 없습니다</li>'),
    # --- platform EN
    ('<h3>LINE · OGQ · Stipop review status <small style="font-weight:600;color:#8a7784;font-size:13px">(as of 20 December 2026, 14:05 KST)</small></h3>',
     '<h3>LINE · OGQ · Stipop review status <small style="font-weight:600;color:#8a7784;font-size:13px">(as of 20 December 2026, 14:55 KST)</small></h3>'),
    ('<li><b>Stipop Studio</b>: <b>20 packs Reviewing</b> · Office Reaction (30321) · Convenience Daily (30346) · Animated Everyday (30373) · Dubai Middle East (31101) · Thailand &amp; Taiwan (31109) · K-POP (31133) · K-Food (31158) · Sprout Heart Comfort (31168) · Sprout Romance (31182) · Sprout 365 Everyday (31191) · Indonesia Ramadan (31205) · Brazil Carnival (31213) · Philippines Fiesta (31223) · Paris K-Beauty (31248) · Mexico (31266) · Sprout Humor (31279) · 203040 Men\'s Moments (31289) · Office Woman (31301) · 405060 Family Love (31332) · 1020 Gen Z Moments (31341). Packs 21 and 22 (Pet Butler · Healing) are being submitted next</li>',
     '<li><b>Stipop Studio</b>: <b>26 packs Reviewing</b> · Office Reaction (30321) · Convenience Daily (30346) · Animated Everyday (30373) · Dubai Middle East (31101) · Thailand &amp; Taiwan (31109) · K-POP (31133) · K-Food (31158) · Sprout Heart Comfort (31168) · Sprout Romance (31182) · Sprout 365 Everyday (31191) · Indonesia Ramadan (31205) · Brazil Carnival (31213) · Philippines Fiesta (31223) · Paris K-Beauty (31248) · Mexico (31266) · Sprout Humor (31279) · 203040 Men\'s Moments (31289) · Office Woman (31301) · 405060 Family Love (31332) · 1020 Gen Z Moments (31341) · Clinic &amp; Recovery (31397) · Drive &amp; Parking (31408) · World Food Tour (31424) · Dessert &amp; Eats (31433)</li>'),
    ('<li><b>NAVER OGQ Market</b>: <b>Vol.1 to 24 sent</b> (24 stickers each). Vol.23 World Food &amp; Cafe Dessert was emailed on 20 December 2026 at 13:45 KST and Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST, both received in the store\'s NAVER mailbox (fulab@naver.com). No pack has been approved yet</li>',
     '<li><b>NAVER OGQ Market</b>: <b>Vol.1 to 24 sent · Vol.25 being sent</b> (24 stickers each). Vol.23 World Food &amp; Cafe Dessert was emailed on 20 December 2026 at 13:45 KST and Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST, both received in the store\'s NAVER mailbox (fulab@naver.com). Vol.25 holds 24 stickers: 12 Developer &amp; IT Office plus 12 Home &amp; Chores. No pack has been approved yet</li>'),
])

# ------------------------------------------------------------------ _build_cou_stickers_page_1219.py
patch("_build_cou_stickers_page_1219.py", [
    ('     "9JMaV", None, "MILITARY99"),',
     '     "9JMaV", "cou-panda-pastel-military-salute-sticker-pack", "MILITARY99"),'),
    ('# Gumroad: 겨울·온천은 12-20 12:20 KST 게시 완료(PACKS의 gm로 연결). 남은 군대·충성 1종만 일일 생성 한도로 출간 준비 중이다.\n'
     'GUMROAD_WAITING = {"MILITARY99": "Gumroad: not listed yet (waiting for the daily product slot)"}',
     '# Gumroad: 12-19 첫 12팩 모두 라이브(겨울·온천 12-20 12:20 KST · 군대·충성 12-20 14:40 KST). 대기 중인 팩 없음.\n'
     'GUMROAD_WAITING = {}'),
    ('The Winter Snow &amp; Onsen pack is also live on Gumroad with the code applied automatically.</p>',
     'All twelve packs from 19 December are also live on Gumroad (the Winter Snow &amp; Onsen pack since 20 December 12:20 KST and Military &amp; Salute since 14:40 KST), with the same launch code: US$2.99 → US$0.99 (first 100 orders).</p>'),
    ('and Office Woman, 405060 Family, 1020 Gen Z and the Gumroad edition of Winter Snow &amp; Onsen on 20 December 2026 (14:05 KST, browser).',
     'and Office Woman, 405060 Family, 1020 Gen Z and the Gumroad edition of Winter Snow &amp; Onsen on 20 December 2026 (14:05 KST, browser); the Gumroad editions of the Wallpapers 30-Pack, the 2027 Planner, the 30-Second Defect Check, the Vietnamese Classroom Pack and Military &amp; Salute were checked on 20 December 2026 around 14:55 KST (curl 200).'),
    ('<h2 id="cou-review-status">Also submitted for review — not on sale yet (20 December 2026, 14:05 KST)</h2>',
     '<h2 id="cou-review-status">Also submitted for review — not on sale yet (20 December 2026, 14:55 KST)</h2>'),
    ('<li><b>Stipop Studio</b> · 20 packs are Reviewing: Office Reaction (ID 30321 · US$0.99), Convenience Daily (30346 · US$0.99), Animated Everyday (30373 · US$1.99), Dubai Middle East (31101 · US$0.99), Thailand &amp; Taiwan (31109), K-POP (31133), K-Food (31158), Sprout Heart Comfort (31168), Sprout Romance (31182), Sprout 365 Everyday (31191), Indonesia Ramadan (31205), Brazil Carnival (31213), Philippines Fiesta (31223), Paris K-Beauty (31248), Mexico (31266), Sprout Humor (31279), 203040 Men\'s Moments (31289), Office Woman (31301), 405060 Family Love (31332) and 1020 Gen Z Moments (31341); packs 21 and 22 (Pet Butler · Healing) are being submitted next.</li>',
     '<li><b>Stipop Studio</b> · 26 packs are Reviewing: Office Reaction (ID 30321 · US$0.99), Convenience Daily (30346 · US$0.99), Animated Everyday (30373 · US$1.99), Dubai Middle East (31101 · US$0.99), Thailand &amp; Taiwan (31109), K-POP (31133), K-Food (31158), Sprout Heart Comfort (31168), Sprout Romance (31182), Sprout 365 Everyday (31191), Indonesia Ramadan (31205), Brazil Carnival (31213), Philippines Fiesta (31223), Paris K-Beauty (31248), Mexico (31266), Sprout Humor (31279), 203040 Men\'s Moments (31289), Office Woman (31301), 405060 Family Love (31332), 1020 Gen Z Moments (31341), Clinic &amp; Recovery (31397), Drive &amp; Parking (31408), World Food Tour (31424) and Dessert &amp; Eats (31433).</li>'),
    ('<li><b>NAVER OGQ Market</b> · volumes 1 to 24 (24 stickers each) have been emailed to the store\'s NAVER mailbox; the latest are Vol.23 World Food &amp; Cafe Dessert (sent 20 December 2026 at 13:45 KST) and Vol.24 Lifestyle Care &amp; Culture Space (13:53 KST). No pack has been approved yet.</li>',
     '<li><b>NAVER OGQ Market</b> · volumes 1 to 24 (24 stickers each) have been emailed to the store\'s NAVER mailbox (the latest are Vol.23 World Food &amp; Cafe Dessert at 13:45 KST and Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST); Vol.25 Developer &amp; Home (24 stickers) is being sent. No pack has been approved yet.</li>'),
    # digital packs rows: add Gumroad links
    ('<td><a href="https://payhip.com/b/E76AB?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<td><a href="https://payhip.com/b/E76AB?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Payhip</a> · <a href="https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ('<td><a href="https://payhip.com/b/w6rWK?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Payhip</a></td></tr>',
     '<td><a href="https://payhip.com/b/w6rWK?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Payhip</a> · <a href="https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Gumroad</a></td></tr>'),
    ('The All-in-One Mega Bundle is also live on Gumroad (published 20 December 2026 at 13:50 KST; US$9.99 → US$3.99 with MEGA399 applied at checkout, first 100 orders). All three are instant digital downloads;',
     'All three are also live on Gumroad: the All-in-One Mega Bundle (published 20 December 2026 at 13:50 KST; US$9.99 → US$3.99 with MEGA399 applied at checkout, first 100 orders), the Aesthetic Wallpapers 30-Pack (US$2.99 → US$0.99 with WALL99, first 100 orders) and the 2027 Planner (published 20 December 2026 at 14:29 KST; US$6.99 → US$2.99 with PLAN2027, first 100 orders). Two more FIX U and COU downloads are on Gumroad too: the <a href="https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check" target="_blank" rel="noopener">Used iPhone 30-Second Defect Check</a> (US$3.99 → US$0.99 with CHECK99) and the <a href="https://gomgomhimusic.gumroad.com/l/cou-panda-hangul-classroom-pack-vietnamese" target="_blank" rel="noopener">Cou Panda Hangul Classroom Pack · Vietnamese Edition</a> (US$14.99 → US$9.99 with VNCLASS99). All are instant digital downloads;'),
])
