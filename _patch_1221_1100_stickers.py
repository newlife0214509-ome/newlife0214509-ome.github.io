# -*- coding: utf-8 -*-
"""2026-12-21 11:00 회차 — 쿠우 스티커 허브 동기화 (멱등).

- Payhip 새싹 쿠우 5종 라이브 → PACKS 32 → 37팩 (YESNO99 R6UcO · SORRY99 NOvfi ·
  SLEEP99 IKUr2 · ANGRY99 1YdMh · CRY99 pSLw0)
- LINE 51~64호 14팩 추가 → 누적 64팩 심사 대기
대상: _build_cou_stickers_page_1219.py · _cou_tabs_1220.py → cou-stickers.html 재생성 ·
      index.html(cou-tabs 블록 재생성 + 밴드) · sitemap.xml lastmod
"""
import importlib
import io
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
changed = {}


def read(name):
    return io.open(os.path.join(ROOT, name), encoding="utf-8").read()


def write(name, s):
    io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n").write(s)


def sub(s, edits, label):
    for old, new in edits:
        if new in s and old not in s:
            continue
        n = s.count(old)
        assert n == 1, "%s: anchor count %d: %r" % (label, n, old[:120])
        s = s.replace(old, new, 1)
    return s


LINE_51_64_EN = (
    "Packs 51 to 64 were added on 21 December 2026: <b>51 Sprout Animated 1 Everyday &amp; Reaction</b> (50409530, pack 51) · "
    "<b>52 Sprout Animated 2 Crush &amp; Romance</b> (50409622, pack 52) · <b>53 Sprout Animated 3 Good Morning &amp; Night</b> (50409728, pack 53) · "
    "<b>54 World Food Tour</b> (50409856, pack 54) · <b>55 Cafe, Dessert &amp; Street Food</b> (50409994, pack 55) · "
    "<b>56 Lifestyle, Shopping, Beauty &amp; Care</b> (50410103, pack 56) · <b>57 Culture, Campus, Nature &amp; Space</b> (50410194, pack 57) · "
    "<b>58 Developer, IT &amp; AI</b> (50410304, pack 58) · <b>59 Solo Home, Chores &amp; Cooking</b> (50410472, pack 59) · "
    "<b>60 Flight &amp; Overseas Travel</b> (50410644, pack 60) · <b>61 Church, Faith, Gratitude &amp; Blessing</b> (50410876, pack 61) · "
    "<b>62 Catholic, Rosary &amp; Peace</b> (50410974, pack 62) · <b>63 Temple, Zen &amp; Lotus</b> (50411097, pack 63) · "
    "<b>64 Peace, Comfort &amp; Mindfulness</b> (50411197, pack 64). 14 of 30 daily submissions were used on 21 December 2026."
)

LINE_51_64_KO = (
    "12월 21일 51~64호 14팩을 더했습니다: 51호 새싹 애니 1탄 일상·리액션(50409530) · 52호 새싹 애니 2탄 설렘·로맨스(50409622) · "
    "53호 새싹 애니 3탄 굿모닝·굿나잇(50409728) · 54호 월드푸드(50409856) · 55호 카페·디저트·스트리트푸드(50409994) · "
    "56호 생활·쇼핑·뷰티·케어(50410103) · 57호 문화·캠퍼스·자연·우주(50410194) · 58호 개발자·IT·AI(50410304) · "
    "59호 자취·집안일·요리(50410472) · 60호 비행기·해외여행(50410644) · 61호 교회·신앙·감사·축복(50410876) · "
    "62호 성당·로사리오·평화(50410974) · 63호 사찰·명상·연꽃(50411097) · 64호 평화·위로·마음챙김(50411197). 12월 21일 요청 14/30회 사용"
)

LINE_51_64_KO_TABS = (
    "12월 21일 51~64호 14팩을 더했습니다: 51호 새싹 애니 1탄 일상·리액션(50409530) · 52호 새싹 애니 2탄 설렘·로맨스(50409622) · "
    "53호 새싹 애니 3탄 굿모닝·굿나잇(50409728) · 54호 월드푸드(50409856) · 55호 카페·디저트(50409994) · "
    "56호 생활·쇼핑·케어(50410103) · 57호 문화·자연·우주(50410194) · 58호 개발자·IT(50410304) · "
    "59호 자취·집안일(50410472) · 60호 해외여행(50410644) · 61호 교회(50410876) · 62호 성당(50410974) · "
    "63호 사찰(50411097) · 64호 평화(50411197). 12월 21일 요청 14/30회 사용"
)

# ================================================================ _build_cou_stickers_page_1219.py
s = read("_build_cou_stickers_page_1219.py")
orig = s

s = sub(s, [
    # PACKS 5종 추가
    ('     "M3XWF", None, "PAW99"),\n]',
     '     "M3XWF", None, "PAW99"),\n'
     '    # --- 2026-12-21 라이브 5종 (새싹 쿠우) ---\n'
     '    ("Cou Sprout: Yes or No &amp; Okay &amp; Refuse Digital Sticker Pack (16 Kawaii PNGs)",\n'
     '     "Yes and no · okay sign · stop palm · of course yes · pretend not to hear · it is your fault point · shy polite decline · promise heart · green approval flag · coral objection card · big happy nod with sprout · firm head shake no · wink and okay hand sign · doubtful crossed arms · double thumbs up and down · thumbs-down grumpy pout · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px",\n'
     '     "R6UcO", None, "YESNO99"),\n'
     '    ("Cou Sprout: Sorry &amp; Apology Digital Sticker Pack (16 Kawaii PNGs)",\n'
     '     "Deep polite bow · lying flat sorry reflection · watery puppy eyes plea · awkward oops head scratch · paws over mouth gasp · yellow flower peace offering · bandage heart sorry · late hello-sorry run · kneeling forgive me · peeking from behind blanket · tipped cup spill · guilty paws up · macaron make-up treat · wide reconciliation hug · shy blushing fan · relieved thank you for forgiving me · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px",\n'
     '     "NOvfi", None, "SORRY99"),\n'
     '    ("Cou Sprout: Healing, Deep Sleep &amp; Mindfulness Digital Sticker Pack (16 Kawaii PNGs)",\n'
     '     "Deep sleep quilt · warm chamomile tea · aroma candle meditation · gentle yoga stretch · rainy window daydream · warm self-hug comfort · digital detox phone off · relaxing bubble bath · floating on a cloud · morning sun stretch · deep breath eyes closed · warm fuzzy sleep socks · sleep mask · sleepy nod · stargazing · morning smile · transparent PNG 1024 px + white-background JPG 1024 px + white-border die-cut 512 px",\n'
     '     "IKUr2", None, "SLEEP99"),\n'
     '    ("Cou Sprout: Angry &amp; Grumpy Digital Sticker Pack (16 Kawaii PNGs)",\n'
     '     "Steam from both ears · folded arms grumpy glance · fist stomp tantrum · pastel table flip · chili flame eyes · lavender blanket sulk · pointing it is your fault · squeezing plush bunny · tiny thundercloud gloom · puffed cheek do not talk to me · temples red stress mark · desk slam · cold sidelong glare · cushion punch · spicy annoyed snort · tsundere side peek · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px",\n'
     '     "1YdMh", None, "ANGRY99"),\n'
     '    ("Cou Sprout: Crying &amp; Emotional Digital Sticker Pack (16 Kawaii PNGs)",\n'
     '     "Waterfall tears bawling · tissue sniffle wipe · starry happy tears · single teardrop pout · rainy cloud corner crouch · sad movie ice cream · peeking while crying · heart letter happy tears · shooting star awe tear · floating heart balloon let go · speechless moved blush · lonely corner puddle · heart cushion relieved sigh · watery eyes do not leave me · joyful tears burst · sudden twist happy smile · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px",\n'
     '     "pSLw0", None, "CRY99"),\n]'),

    ('    30: "Sprout Gamer", 31: "Sprout Shopping", 32: "Sprout Pet Butler",\n}',
     '    30: "Sprout Gamer", 31: "Sprout Shopping", 32: "Sprout Pet Butler",\n'
     '    33: "Sprout Yes or No", 34: "Sprout Sorry & Apology", 35: "Sprout Healing & Deep Sleep",\n'
     '    36: "Sprout Angry & Grumpy", 37: "Sprout Crying & Emotional",\n}'),

    ('TITLE = "COU Panda Digital Sticker Packs — 32 packs for GoodNotes, iPad and chat | Gomgomhi"',
     'TITLE = "COU Panda Digital Sticker Packs — 37 packs for GoodNotes, iPad and chat | Gomgomhi"'),
    ('DESC = ("32 COU Panda digital sticker packs by Myeongeun Oh (Gomgomhi): the 38-sticker pack, eleven seasonal 16-sticker "',
     'DESC = ("37 COU Panda digital sticker packs by Myeongeun Oh (Gomgomhi): the 38-sticker pack, eleven seasonal 16-sticker "'),
    ('        "Mexico, Gamer, Shopping, Pet Butler, Office Woman, Family, Gen Z, Men). US$2.99 on Payhip, US$0.99 with the launch code.")',
     '        "Mexico, Gamer, Shopping, Pet Butler, Office Woman, Family, Gen Z, Men) and five 21 December Sprout editions "\n'
     '        "(Yes or No, Sorry, Healing & Deep Sleep, Angry, Crying). US$2.99 on Payhip, US$0.99 with the launch code.")'),

    ("<h1>COU Panda Digital Sticker Packs — 32 packs for GoodNotes, iPad and chat</h1>",
     "<h1>COU Panda Digital Sticker Packs — 37 packs for GoodNotes, iPad and chat</h1>"),
    ("<p class=\"lead\">Thirty-two digital sticker packs made from the COU Panda illustrations.",
     "<p class=\"lead\">Thirty-seven digital sticker packs made from the COU Panda illustrations."),
    ("with the same launch code: US$2.99 → US$0.99 (first 100 orders).</p>",
     "with the same launch code: US$2.99 → US$0.99 (first 100 orders). Five more 16-sticker Sprout editions went live on 21 December 2026: <b>Yes or No &amp; Okay &amp; Refuse</b> (YESNO99), <b>Sorry &amp; Apology</b> (SORRY99), <b>Healing, Deep Sleep &amp; Mindfulness</b> (SLEEP99), <b>Angry &amp; Grumpy</b> (ANGRY99) and <b>Crying &amp; Emotional</b> (CRY99).</p>"),

    ("<h2 id=\"cou-review-status\">Also submitted for review — not on sale yet (20 December 2026, 21:30 KST)</h2>",
     "<h2 id=\"cou-review-status\">Also submitted for review — not on sale yet (21 December 2026, 11:00 KST)</h2>"),
    ("  <li><b>LINE Creators Market</b> · 50 packs are 審査待ち (under review). Packs 35 to 50 were added on 20 December 2026, using all 30 of 30 daily submissions:",
     "  <li><b>LINE Creators Market</b> · <b>64 packs</b> are 審査待ち (under review). Packs 35 to 50 were added on 20 December 2026, using all 30 of 30 daily submissions:"),
    ("Packs 51 on follow after the midnight reset on 21 December 2026.</li>",
     LINE_51_64_EN + "</li>"),
], "_build_cou_stickers_page_1219.py")

if s != orig:
    write("_build_cou_stickers_page_1219.py", s)
    changed["_build_cou_stickers_page_1219.py"] = 1

# ================================================================ _cou_tabs_1220.py
s = read("_cou_tabs_1220.py")
orig = s

s = sub(s, [
    ("<li><b>LINE Creators Market</b>: <b>50팩 심사 대기</b>(審査待ち). 12월 20일 35~50호를 하루 만에 더했습니다:",
     "<li><b>LINE Creators Market</b>: <b>64팩 심사 대기</b>(審査待ち). 12월 20일 35~50호를 하루 만에 더했습니다:"),
    ("오늘 일일 제출 한도 30/30회를 다 써 51호부터는 12월 21일 00:00 리셋 뒤 이어 올립니다</li>",
     LINE_51_64_KO_TABS + "</li>"),
    ("<li><b>LINE Creators Market</b>: <b>50 packs under review (審査待ち)</b>. Packs 35 to 50 were added on 20 December 2026:",
     "<li><b>LINE Creators Market</b>: <b>64 packs under review (審査待ち)</b>. Packs 35 to 50 were added on 20 December 2026:"),
    ("Today's 30 of 30 daily submissions are used; packs from 51 on follow after the midnight reset on 21 December 2026</li>",
     "Packs 51 to 64 were added on 21 December 2026: 51 Sprout Animated 1 (50409530) · 52 Sprout Animated 2 (50409622) · 53 Sprout Animated 3 (50409728) · 54 World Food Tour (50409856) · 55 Cafe, Dessert &amp; Street Food (50409994) · 56 Lifestyle, Shopping, Beauty &amp; Care (50410103) · 57 Culture, Campus, Nature &amp; Space (50410194) · 58 Developer, IT &amp; AI (50410304) · 59 Solo Home, Chores &amp; Cooking (50410472) · 60 Flight &amp; Overseas Travel (50410644) · 61 Church, Faith, Gratitude &amp; Blessing (50410876) · 62 Catholic, Rosary &amp; Peace (50410974) · 63 Temple, Zen &amp; Lotus (50411097) · 64 Peace, Comfort &amp; Mindfulness (50411197). 14 of 30 daily submissions used on 21 December 2026</li>"),
], "_cou_tabs_1220.py")

if s != orig:
    write("_cou_tabs_1220.py", s)
    changed["_cou_tabs_1220.py"] = 1

# ---------------------------------------------------------------- rebuild cou-stickers.html
r = subprocess.run([sys.executable, os.path.join(ROOT, "_build_cou_stickers_page_1219.py")],
                   cwd=ROOT, capture_output=True, text=True)
print("rebuild cou-stickers:", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:200])
assert r.returncode == 0
changed["cou-stickers.html"] = 1

# ---------------------------------------------------------------- index.html
sys.path.insert(0, ROOT)
import _cou_tabs_1220
importlib.reload(_cou_tabs_1220)

s = read("index.html")
orig = s
START = "<!-- cou-tabs-1220:start -->"
END = "<!-- cou-tabs-1220:end -->"
a = s.index(START)
b = s.index(END) + len(END)
block = START + "\n" + _cou_tabs_1220.section_ko() + "\n" + END
s = s[:a] + block + s[b:]
s = sub(s, [
    ("쿠우 디지털 스티커팩 — 12월 19일 12종 + 12월 20일 신작 20종 · US$2.99 → 런칭 코드 US$0.99</p>",
     "쿠우 디지털 스티커팩 — 12월 19일 12종 + 12월 20일 신작 20종 + 12월 21일 신규 5종(37팩) · US$2.99 → 런칭 코드 US$0.99</p>"),
    ("새싹 반려동물 집사(PAW99) 20종이 Payhip에 라이브입니다.",
     "새싹 반려동물 집사(PAW99) 20종, 12월 21일 새싹 글로벌 Yes/No·OK(YESNO99) · 새싹 사과·미안(SORRY99) · 새싹 힐링·딥슬립(SLEEP99) · 새싹 화남·삐짐(ANGRY99) · 새싹 눈물·감동(CRY99) 5종이 Payhip에 라이브입니다."),
    ("LINE은 50팩이 심사 대기(審査待ち · 오늘 30/30회 한도 소진, 51호부터 내일 이어 올림)이고,",
     "LINE은 64팩이 심사 대기(審査待ち · 12-21 요청 14/30회 사용)이고,"),
], "index.html")
if s != orig:
    write("index.html", s)
    changed["index.html"] = 1

# ---------------------------------------------------------------- sitemap.xml
s = read("sitemap.xml")
orig = s
s = sub(s, [
    ("<url><loc>https://newlife0214509-ome.github.io/cou-stickers.html</loc><lastmod>2026-12-20</lastmod>",
     "<url><loc>https://newlife0214509-ome.github.io/cou-stickers.html</loc><lastmod>2026-12-21</lastmod>"),
    ("<url><loc>https://newlife0214509-ome.github.io/</loc><lastmod>2026-12-20</lastmod>",
     "<url><loc>https://newlife0214509-ome.github.io/</loc><lastmod>2026-12-21</lastmod>"),
], "sitemap.xml")
if s != orig:
    write("sitemap.xml", s)
    changed["sitemap.xml"] = 1

print("changed:", changed)
