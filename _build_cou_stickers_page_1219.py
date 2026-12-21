# -*- coding: utf-8 -*-
"""2026-12-19 16:30 회차 판매 돌파 — 쿠우 스티커팩 전용 공식 랜딩 페이지 `cou-stickers.html` 생성.

- 2026-12-20 개편: 12/20 라이브 6종(도쿄 sZyKo · 교토 874dF · 태국·대만 3sj8t · 두바이 KrUJ6 ·
  K-POP y7SXR · K-푸드 ta876)을 18팩 표에 더하고, 상단에 쿠우 탄생 스토리 + 탭 섹션
  (`_cou_tabs_1220.section_en()` — 새싹 감동·로맨스 / 세계여행 / K-한류·K-푸드 / 플래너·번들)을 넣는다.
- 12팩 표·디지털 팩 표의 Payhip 링크에 UTM 부착 (utm_source=official_site, utm_medium=referral,
  utm_campaign=cou_stickers_page_1219, utm_content=cou-stickers).
- JSON-LD: ipad-cheonan.html의 Organization/LocalBusiness/WebSite 노드를 그대로 쓰고
  WebPage(#person author) + ItemList(18팩) + ItemList(2026-12-19 디지털 팩 3종) + BreadcrumbList를 더한다.
- 멱등: 매번 같은 파일을 다시 만든다. (이전 패치가 넣었던 디지털 팩 절·Redbubble·핀 문단·탭 섹션을 모두 템플릿에 포함)
"""
import io, json, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from _cou_tabs_1220 import section_en

BASE = "https://newlife0214509-ome.github.io"
PERSON_ID = BASE + "/#person"
PAGE = BASE + "/cou-stickers.html"
CAMPAIGN = "cou_stickers_page_1219"
UTM = "utm_source=official_site&utm_medium=referral&utm_campaign=%s&utm_content=cou-stickers" % CAMPAIGN

src = io.open(os.path.join(D, "ipad-cheonan.html"), encoding="utf-8").read()
m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', src, re.S)
graph = json.loads(m.group(1))["@graph"]
org, lb, site = graph[0], graph[1], graph[2]
assert org["@type"] == "Organization" and lb["@type"] == "LocalBusiness" and site["@type"] == "WebSite"

# (name, inside, payhip code, gumroad slug or None, launch code)
PACKS = [
    ("Cou Panda Digital Sticker Pack — 38 stickers",
     "23 full-color stickers (New Year · cafe · work · seasonal friends) + 15 color-your-own line-art stickers · 1024 px PNG + 512 px white-border die-cut (38 each)",
     "snRYM", "cou-panda-digital-sticker-pack", "STICKER99"),
    ("Cou Panda Christmas Digital Sticker Pack — 16 Kawaii Korean Panda PNGs",
     "Santa hat, tree decorating, snowman, reindeer headband, hot chocolate, Christmas cake, sledding, candle wish",
     "JUiy1", "cou-panda-christmas-sticker-pack", "XMAS99"),
    ("Cou Panda Japanese New Year (Oshogatsu) Digital Sticker Pack — 16 Kawaii PNGs",
     "Haregi kimono, kagami mochi, kotatsu and mikan, omikuji, otoshidama, first sunrise over Mt. Fuji, maneki-neko, daruma",
     "HMI8Q", "cou-panda-oshogatsu-sticker-pack", "NEWYEAR99"),
    ("Cou Panda Kawaii Office &amp; Toilet Reaction Sticker Pack — 16 PNGs",
     "10 office scenes (Monday morning, meeting sweat, payday, overtime collapse, vacation) + 6 toilet scenes",
     "4Mu39", "cou-panda-office-reaction-sticker-pack", "OFFICE99"),
    ("Cou Panda Kawaii Convenience Store &amp; Daily Sticker Pack — 16 PNGs",
     "Rice ball, cup noodles, soft-serve, snack basket, clear umbrella, tangerines, parcel, laundry, kitten cuddle",
     "f6TJe", "cou-panda-convenience-daily-sticker-pack", "DAILY99"),
    ("Cou Panda Kawaii Lunar New Year &amp; Seollal Sticker Pack — 16 PNGs",
     "Sebae bow, lucky pouch, rice cake soup, red envelope, lantern, yutnori, dumplings, yuja tea",
     "ZCl8B", "cou-panda-lunar-new-year-sticker-pack", "LUNAR99"),
    ("Cou Panda Korean Autumn Moon (Chuseok) Digital Sticker Pack — 16 Kawaii PNGs",
     "Full moon wish, songpyeon, hanbok big bow, ganggangsullae, jeon frying, cheongsachorong lantern, cosmos walk",
     "1EF3m", "cou-panda-chuseok-sticker-pack", "MOON99"),
    ("Cou Panda Kawaii Spring &amp; Sakura Picnic Sticker Pack — 16 PNGs",
     "Sakura bento, strawberry parfait, picnic mat, matcha latte, three-color dango, cherry tree nap, night sakura lanterns",
     "3a7Uf", "cou-panda-spring-sakura-picnic-sticker-pack", "SPRING99"),
    ("Cou Panda Kawaii Summer &amp; Beach Vacation Sticker Pack — 16 PNGs",
     "Watermelon bite, kakigori, round uchiwa fan, wind chime, ramune, yukata and fireworks, swim ring, sandcastle, hammock nap",
     "A6spm", "cou-panda-summer-beach-fireworks-sticker-pack", "SUMMER99"),
    ("Cou Panda Kawaii Autumn Maple &amp; Reading Sticker Pack — 16 PNGs",
     "Maple leaves, roasted sweet potato, pumpkin spice latte, plaid scarf, acorn basket, mont blanc cake, moon gazing",
     "QIR8P", "cou-panda-autumn-maple-reading-sticker-pack", "AUTUMN99"),
    ("Cou Panda Kawaii Winter Snow &amp; Onsen Sticker Pack — 16 PNGs",
     "Snowman, yuzu onsen, kotatsu with mandarin, taiyaki, steamed bun, knit socks, snow angel, aurora wish",
     "AptBj", "cou-panda-winter-snow-onsen-sticker-pack", "WINTER99"),
    ("Cou Panda Kawaii Military &amp; Salute Sticker Pack — 16 PNGs",
     "Beret salute, helmet wave, mess tin ramen, choco pie, PX snack basket, night watch, discharge bouquet",
     "9JMaV", "cou-panda-pastel-military-salute-sticker-pack", "MILITARY99"),
    # --- 2026-12-20 라이브 6종 ---
    ("Cou Panda Kawaii Tokyo Stroll &amp; Sweets Sticker Pack: 16 PNGs",
     "Cherry blossom avenue walk, rolled crepe bite, Tokyo Tower night view, matcha parfait, retro streetcar window, tiny bookstore, caramel pudding, flower market bouquet, calico cat hello, sunset bench, strawberry shortcake, crescent moon night walk",
     "sZyKo", None, "TOKYO99"),
    ("Cou Panda Kawaii Kyoto Kimono &amp; Matcha Sticker Pack: 16 PNGs",
     "Kimono bow, matcha teacup, three-color dango, torii walk, bamboo breath, nerikiri wagashi, paper umbrella, stone lane lookback, matcha ice cream, tatami nap, uji kintoki shaved ice, lantern evening, petal catching, yukata goldfish, moon night greeting",
     "874dF", None, "KYOTO99"),
    ("Cou Panda Thailand and Taiwan Lucky Edition Digital Sticker Pack: 16 Kawaii PNGs",
     "Songkran water splash with a tiny rainbow, water gun fun, elephant pants, mango sticky rice, coconut with pink paper umbrella, lotus bloom, Muay Thai cheer, wai greeting · Jiufen red lanterns, bubble milk tea, night market chicken cutlet, sky lantern wish, lucky beckoning cat, golden tangerine, red envelope, lucky pouch",
     "3sj8t", None, "LUCKY99"),
    ("Cou Panda Dubai &amp; Middle East Digital Sticker Pack: 16 Kawaii PNGs",
     "Coral supercar drift, Burj Khalifa selfie, rooftop cafe coffee, white thobe and keffiyeh welcome, camel ride, desert 4WD safari, falcon friend, gahwa and dates, Gold Souk treasure chest, luxury yacht, palm island hammock, fanous lantern, attar and incense, shukran thank-you, desert night stars",
     "KrUJ6", None, "DUBAI99"),
    ("Cou Panda K-POP Concert &amp; Lightstick Digital Sticker Pack: 16 Kawaii PNGs",
     "Glow lightstick cheer, tears of joy, big heart pose, finger heart wink, ticketing success, concert goods shopping, photocard pull, idol stage dance, mic singing, ending fairy confetti, fan meeting autograph, slogan sing-along, encore shout, overnight queue, headphones loop, goods unboxing",
     "y7SXR", None, "KPOP99"),
    ("Cou Panda Global K-Food &amp; Mukbang Digital Sticker Pack: 16 Kawaii PNGs",
     "Chimaek toast, buldak ramen fire breath, tteokbokki, samgyeopsal grill, lettuce wrap, fresh gimbap roll, bibimbap mix, bungeoppang, hotteok, strawberry bingsu, mango bingsu, dalgona candy, iced Americano and salt bread, kimchi jjigae, Korean corn dog cheese pull, full belly pat",
     "ta876", None, "KFOOD99"),
    # --- 2026-12-20 새싹 3종 · 인도네시아 (10:40 KST 라이브 확인) ---
    ("Cou Sprout: Heart-Comfort &amp; Healing Digital Sticker Pack (16 Kawaii PNGs)",
     "Pat pat you did great today · sit beside you quietly · big reassuring heart hug · party popper congrats · it is OK to cry · warm tea after work · lucky four-leaf clover · thank you heart · let us rest a moment · sparkling bright idea · smile is contagious · love and endless cheer · heart bandage · grow slowly it is OK · paper plane courage · you already shine · transparent PNG 1000 px + white-background JPG 1000 px + white-border die-cut 512 px + preview sheet",
     "EzL5v", None, "SPROUT99"),
    ("Cou Panda Sprout Romance 16 Digital Sticker Pack: 16 Kawaii PNGs",
     "Heart-thumping bouquet confession · missing you by the window · sorry and forgive me · sulking hmph · cozy heart-cushion hug · good night sweet dreams · date day · only you the best · let us eat · get home safe · jealous · love you · look at me · thank you · hurry I am waiting · my side · transparent PNG 1000 px + white-border die-cut 512 px (32 PNG files in two sets)",
     "LrhbF", None, "ROMANCE99"),
    ("Cou Sprout 365: Everyday &amp; Anniversary Digital Sticker Pack (16 Kawaii PNGs)",
     "Happy birthday cupcake · perfect OK sign · gatsaeng morning start · weekend blanket burrito · rainy day mood · pass and promotion luck · really?! surprise! · fighting! you can do it · wait a moment please · totally my style · be rich! golden piggy · let us go travel! · beat the Monday blues · good morning sunshine · my small happiness · always thank you · transparent PNG 1000 px + white-background JPG 1000 px + white-border die-cut 512 px + preview sheet",
     "BxSzZ", None, "SPROUT365"),
    ("Cou Panda Indonesia Ramadan and Bali Hallyu Edition Digital Sticker Pack: 16 Kawaii PNGs",
     "Ramadan crescent lantern · kolak takjil · Eid ketupat · batik shirt · nasi goreng · chicken satay · Bali temple gate · Bali beach surf · frangipani crown · Komodo dragon plush · orangutan plush hug · Javanese coffee · Hallyu heart greeting · rainbow cloud rest · wayang kulit puppet · becak ride · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px (32 PNG files in two sets)",
     "pt5v9", None, "INDO99"),
    ("Cou Panda Brazil Carnival and Football Edition Digital Sticker Pack: 16 Kawaii PNGs",
     "Rio carnival feather headdress · samba dance · maracas · football dribble · goal celebration · golden trophy · green and yellow supporter scarf · Copacabana beach · acai bowl · Brazilian cheese bread pao de queijo · macaw plush · toucan plush · Iguazu Falls · Brazilian coffee · warm heart hug · cheer reaction · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px (32 PNG files in two sets)",
     "NY9OP", None, "BRAZIL99"),
    # --- 2026-12-20 11:55 추가: 멕시코 · 새싹 유머·텐션 · 203040 남성 ---
    ("Cou Panda Mexico Taco Mariachi and Fiesta Edition Digital Sticker Pack: 16 Kawaii PNGs",
     "Pastel sombrero and rainbow serape wave · mariachi guitar in a turquoise traje · tacos in both paws · guacamole and nachos · star pinata · papel picado jump · terracotta cactus pot hug · marigold garland · pink axolotl plush · churros and hot chocolate · Maya step pyramid · Cancun hammock nap · tamale and burrito · amigo finger heart · fiesta fireworks · starlight goodnight · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px (32 PNG files in two sets)",
     "XC6VB", None, "MEXICO99"),
    ("Cou Sprout: Global Humor &amp; High-Tension Reaction Digital Sticker Pack (16 Kawaii PNGs)",
     "Rolling belly laugh on a cushion · jaw-drop shock with spiky sprout · scheming round glasses smirk · popcorn watch · cold sweat shiver · puffed cheeks pout · disco ball dance · cool shades thumbs up · rainbow happy faint · big drink chug · pillow kick · tiptoe standing ovation · golden star shower · detective magnifying glass · soul float · rocket launch · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px (32 PNG files in two sets)",
     "lhRuK", None, "HUMOR99"),
    ("Cou Panda 203040 Men's Hoesik Gym &amp; Dad Joke Digital Sticker Pack: 16 Kawaii PNGs",
     "Gym dumbbell curl · protein shake chug · hoesik beer toast · sleepy ride home · Monday commute · dad joke wink · dad joke cringe · sauna refresh · campfire fishing stare · soccer sprint · baseball swing · sofa lazy · cold sweat please · bonus heart eyes · spicy jjamppong · Friday high five jump · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px (32 PNG files in two sets)",
     "uqTjQ", None, "MEN99"),
    # --- 2026-12-20 14:00 추가: 2030 여성 직장인 · 405060 가족 · 1020 Z세대 ---
    ("Cou Sprout: 2030 Office Woman &amp; Gatsaeng Digital Sticker Pack (16 Kawaii PNGs)",
     "Iced americano transfusion before work · lunch menu dilemma · sweating under the boss's eye · clock-out cheer at the clock · overtime daze with dark circles · payday sparkle · salad vs midnight snack temptation · weekend bed sticky · gatsaeng pilates stretch · gatsaeng night run · parcel unboxing joy · vacation airplane · late rush with toast in mouth · struggling not to doze in a meeting · group chat laugh · self-hug after work · transparent PNG 1024 px with ivory-white die-cut border + white-bg JPG + white-border chat 512 px",
     "5c4HU", None, "OFFICE2030"),
    ("Cou Panda: 405060 Family Group Chat &amp; Filial Love Digital Sticker Pack (16 Kawaii PNGs)",
     "Warm morning hello wave · citron tea tray · hiking yahoo cheer · bojagi bundle of side dishes · grateful bow · carnation bouquet · seaweed soup table · pat pat with heart · umbrella care · vitamins thumbs up · flower bench calm · family photo album · safe drive wink · birthday cake joy · sunset goodnight · four-leaf clover · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px (32 PNG files in two sets)",
     "0dqo7", None, "FAMILY99"),
    ("Cou Panda: 1020 Gen Z Exam & Part-Time & Meme Digital Sticker Pack (16 Kawaii PNGs)",
     "Exam cram night · exam pass jump · exam result meltdown · part-time counter wave · part-time soul drain · payday treasure box · headphones vibe · mirror selfie · tanghulu and bubble tea · suspicious squint · laser focus · thumbs up happy tears · class yawn doze · vacation bag toss · 10-minute dash · 3 AM phone giggle · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px (32 PNG files in two sets)",
     "5asRL", None, "GENZ99"),
    # --- 2026-12-20 15:45 추가: 새싹 쿠우 게이머 · 쇼핑 · 반려동물 집사 ---
    ("Cou Sprout: Gamer &amp; All-Nighter &amp; Midnight Snack Digital Sticker Pack (16 Kawaii PNGs)",
     "Headset focus · victory crown trophy · defeat rain cloud · lag rage glare · 2 AM cup noodle · chicken cola tray · energy cans spark · click frenzy · queue doze · gacha jackpot · empty wallet · nice play wink · stretch break · sunrise shock · blanket burrow · one more game · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px (32 PNG files in two sets)",
     "steWT", None, "GAMER99"),
    ("Cou Sprout: Shopping Haul &amp; Flex &amp; Smart Thrifty Digital Sticker Pack (16 Kawaii PNGs)",
     "Cart overload push · checkout button hesitation · flex haul runway pose · empty piggy bank shock · delivery box mountain · unboxing glow · thrift coin star piggy bank · sold out despair · bargain tag wink · impulse buy regret · half price free shipping dance · empty cart meditation · wishlist treasure hunt · one plus one double ice cream · payday online shopping · long receipt ribbon · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px (32 PNG files in two sets)",
     "WfrlG", None, "SHOP99"),
    ("Cou Sprout: Pet Butler Digital Sticker Pack (16 Kawaii Pet PNGs)",
     "Walk leash pull · cat knead on my belly · squeeze treat joy · lint roller fur · cat box claim · muddy paw wipe · post-walk sploot · pet selfie · begging puppy eyes · vet day nerves · welcome home puppy · lap cat sleep · cat head bunt · night zoomies · bath shake splash · gotcha day cake · transparent PNG 1024 px + white-background JPG 1024 px + white-border die-cut 512 px + preview sheet",
     "M3XWF", None, "PAW99"),
    # --- 2026-12-21 라이브 5종 (새싹 쿠우) ---
    ("Cou Sprout: Yes or No &amp; Okay &amp; Refuse Digital Sticker Pack (16 Kawaii PNGs)",
     "Yes and no · okay sign · stop palm · of course yes · pretend not to hear · it is your fault point · shy polite decline · promise heart · green approval flag · coral objection card · big happy nod with sprout · firm head shake no · wink and okay hand sign · doubtful crossed arms · double thumbs up and down · thumbs-down grumpy pout · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px",
     "R6UcO", None, "YESNO99"),
    ("Cou Sprout: Sorry &amp; Apology Digital Sticker Pack (16 Kawaii PNGs)",
     "Deep polite bow · lying flat sorry reflection · watery puppy eyes plea · awkward oops head scratch · paws over mouth gasp · yellow flower peace offering · bandage heart sorry · late hello-sorry run · kneeling forgive me · peeking from behind blanket · tipped cup spill · guilty paws up · macaron make-up treat · wide reconciliation hug · shy blushing fan · relieved thank you for forgiving me · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px",
     "NOvfi", None, "SORRY99"),
    ("Cou Sprout: Healing, Deep Sleep &amp; Mindfulness Digital Sticker Pack (16 Kawaii PNGs)",
     "Deep sleep quilt · warm chamomile tea · aroma candle meditation · gentle yoga stretch · rainy window daydream · warm self-hug comfort · digital detox phone off · relaxing bubble bath · floating on a cloud · morning sun stretch · deep breath eyes closed · warm fuzzy sleep socks · sleep mask · sleepy nod · stargazing · morning smile · transparent PNG 1024 px + white-background JPG 1024 px + white-border die-cut 512 px",
     "IKUr2", None, "SLEEP99"),
    ("Cou Sprout: Angry &amp; Grumpy Digital Sticker Pack (16 Kawaii PNGs)",
     "Steam from both ears · folded arms grumpy glance · fist stomp tantrum · pastel table flip · chili flame eyes · lavender blanket sulk · pointing it is your fault · squeezing plush bunny · tiny thundercloud gloom · puffed cheek do not talk to me · temples red stress mark · desk slam · cold sidelong glare · cushion punch · spicy annoyed snort · tsundere side peek · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px",
     "1YdMh", None, "ANGRY99"),
    ("Cou Sprout: Crying &amp; Emotional Digital Sticker Pack (16 Kawaii PNGs)",
     "Waterfall tears bawling · tissue sniffle wipe · starry happy tears · single teardrop pout · rainy cloud corner crouch · sad movie ice cream · peeking while crying · heart letter happy tears · shooting star awe tear · floating heart balloon let go · speechless moved blush · lonely corner puddle · heart cushion relieved sigh · watery eyes do not leave me · joyful tears burst · sudden twist happy smile · transparent PNG 1024 px with ivory-white die-cut border + white-border chat 512 px",
     "pSLw0", None, "CRY99"),
]

# Gumroad: 12-19 첫 12팩 모두 라이브(겨울·온천 12-20 12:20 KST · 군대·충성 12-20 14:40 KST). 대기 중인 팩 없음.
GUMROAD_WAITING = {}

TITLE = "COU Panda Digital Sticker Packs — 37 packs for GoodNotes, iPad and chat | Gomgomhi"
DESC = ("37 COU Panda digital sticker packs by Myeongeun Oh (Gomgomhi): the 38-sticker pack, eleven seasonal 16-sticker "
        "editions and twenty new 20 December editions (Tokyo, Kyoto, Dubai, K-POP, K-Food, Sprout, Indonesia, Brazil, "
        "Mexico, Gamer, Shopping, Pet Butler, Office Woman, Family, Gen Z, Men) and five 21 December Sprout editions "
        "(Yes or No, Sorry, Healing & Deep Sleep, Angry, Crying). US$2.99 on Payhip, US$0.99 with the launch code.")
OGIMG = BASE + "/assets/cou-sticker-pack-preview.png"

rows = []
for name, inside, ph, gm, code in PACKS:
    pay = "https://payhip.com/b/%s?%s" % (ph, UTM)
    if gm:
        g = ('<a href="https://gomgomhimusic.gumroad.com/l/%s?%s" target="_blank" rel="noopener">Gumroad</a>' % (gm, UTM))
    elif code in GUMROAD_WAITING:
        g = '<span style="color:#64748b">%s</span>' % GUMROAD_WAITING[code]
    else:
        g = '<span style="color:#64748b">Gumroad: not listed</span>'
    rows.append(
        '      <tr><td><strong>%s</strong></td><td>%s</td><td>US$2.99 · code <b>%s</b> → <b>US$0.99</b> (first 100 orders)</td>'
        '<td><a href="%s" target="_blank" rel="noopener">Payhip</a> · %s</td></tr>' % (name, inside, code, pay, g)
    )
rows_html = "\n".join(rows)

# <head> 9.3KB 상한 유지: 12-20 신규 17종(position 13~29)은 ItemList 이름을 짧게 쓴다(상품명 전문은 각 행·JSON-LD 밖에 있음).
SHORT_NAMES = {
    2: "Christmas 16 PNGs", 3: "Oshogatsu 16",
    7: "Chuseok 16",
    13: "Tokyo Stroll", 14: "Kyoto Kimono", 15: "Thailand & Taiwan",
    16: "Dubai", 17: "K-POP", 18: "K-Food",
    19: "Sprout Healing", 20: "Sprout Romance", 21: "Sprout 365",
    22: "Indonesia", 23: "Brazil", 24: "Mexico",
    25: "Sprout Humor", 26: "203040 Men", 27: "2030 Office Woman",
    28: "405060 Family", 29: "1020 Gen Z",
    30: "Sprout Gamer", 31: "Sprout Shopping", 32: "Sprout Pet Butler",
    33: "Yes or No 16", 34: "Sorry 16", 35: "Deep Sleep 16",
    36: "Angry 16", 37: "Crying 16",
}
items = []
for i, (name, inside, ph, gm, code) in enumerate(PACKS, 1):
    nm = re.sub("&amp;", "&", name)
    if i in SHORT_NAMES:
        nm = SHORT_NAMES[i]
    items.append({"@type": "ListItem", "name": nm,
                  "url": "https://payhip.com/b/%s" % ph})

DIGITAL_1219 = [
    ("Cou Panda All-in-One Mega Bundle: 2027 Digital Planner + Coloring & Hangul Sampler + 3 Sticker Packs (96 PNGs)", "1quLU"),
    ("Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad & Desktop 4K", "E76AB"),
    ("2027 Cou Panda Digital Planner & Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers", "w6rWK"),
]
ditems = [{"@type": "ListItem", "position": i, "name": n, "url": "https://payhip.com/b/%s" % ph}
          for i, (n, ph) in enumerate(DIGITAL_1219, 1)]

webpage = {"@type": "WebPage", "@id": PAGE + "#webpage", "name": TITLE.split(" | ")[0],
           "inLanguage": "en", "isPartOf": {"@id": BASE + "/#website"},
           "about": {"@id": PAGE + "#stickers"},
           "author": {"@type": "Person", "@id": PERSON_ID, "name": "오명은", "alternateName": "곰곰히"}}
itemlist = {"@type": "ItemList", "@id": PAGE + "#stickers", "name": "COU Panda Digital Sticker Packs",
            "numberOfItems": len(PACKS), "itemListElement": items}
itemlist2 = {"@type": "ItemList", "@id": PAGE + "#digital-packs-1219", "name": "COU Panda digital packs (19 December 2026)",
             "numberOfItems": len(DIGITAL_1219), "itemListElement": ditems}
crumbs = {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
    {"@type": "ListItem", "position": 2, "name": "Book list", "item": BASE + "/en-books.html"},
    {"@type": "ListItem", "position": 3, "name": "COU Panda digital sticker packs", "item": PAGE},
]}
ld = json.dumps({"@context": "https://schema.org", "@graph": [org, lb, site, webpage, itemlist, itemlist2, crumbs]},
                ensure_ascii=False, separators=(",", ":"))

HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(page)s">
<link rel="alternate" type="application/rss+xml" title="FIX U RSS" href="%(base)s/feed.xml">
<link rel="author" href="/author-oh-myeongeun.html">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="FIX U — 픽스유 천안 아이폰수리점">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(page)s">
<meta property="og:image" content="%(ogimg)s">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/images/fixu-logo.jpg">
<link rel="apple-touch-icon" href="/images/fixu-logo.jpg">
<link rel="stylesheet" href="/assets/style.css?v=20261220a">
<script type="application/ld+json">%(ld)s</script>
<script defer src="/assets/cou-tabs.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <div class="wrap hd">
    <a class="brand" href="/">
      <img class="mark" src="/images/fixu-logo.jpg" alt="FIX U logo" width="38" height="38">
      <span><b>FIX U</b><span>픽스유 천안 아이폰수리점</span></span>
    </a>
    <nav class="main" aria-label="Main menu"><a href="/">홈</a><a href="/services.html">수리 항목</a><a href="/books.html">책</a><a href="/en-books.html">Books (EN)</a><a href="/channels.html">채널</a></nav>
    <a class="call" href="tel:+821082228289">📞 010-8222-8289</a>
  </div>
</header>
<main id="main">
<div class="wrap breadcrumb"><a href="/">Home</a> › <a href="/en-books.html">Books</a> › COU Panda digital sticker packs</div>
<article class="wrap">

<h1>COU Panda Digital Sticker Packs — 37 packs for GoodNotes, iPad and chat</h1>
<p class="lead">Thirty-seven digital sticker packs made from the COU Panda illustrations. The first twelve were released on 19 December 2026: the 38-sticker <b>Cou Panda Digital Sticker Pack</b> and eleven 16-sticker seasonal and everyday editions — Christmas, Oshogatsu (Japanese New Year), Office &amp; Toilet reactions, Convenience Store &amp; Daily, Lunar New Year &amp; Seollal, Chuseok, Spring Sakura Picnic, Summer Beach &amp; Fireworks, Autumn Maple &amp; Reading, Winter Snow &amp; Onsen and Military &amp; Salute. Twenty more 16-sticker editions went live on 20 December 2026: <b>Tokyo Stroll &amp; Sweets</b>, <b>Kyoto Kimono &amp; Matcha</b>, <b>Thailand &amp; Taiwan Lucky</b>, <b>Dubai &amp; Middle East</b>, <b>K-POP Concert &amp; Lightstick</b>, <b>Global K-Food &amp; Mukbang</b>, the four Sprout packs — <b>Heart-Comfort &amp; Healing</b>, <b>Sprout Romance</b>, <b>Sprout 365</b> and <b>Global Humor &amp; High-Tension Reaction</b> — <b>Indonesia Ramadan &amp; Bali Hallyu</b>, <b>Brazil Carnival &amp; Football</b>, <b>Mexico Taco, Mariachi &amp; Fiesta</b>, <b>203040 Men's Hoesik, Gym &amp; Dad Joke</b>, <b>2030 Office Woman &amp; Gatsaeng</b>, <b>405060 Family Group Chat &amp; Filial Love</b>, <b>1020 Gen Z Exam, Part-Time &amp; Meme</b>, and three more Sprout editions — <b>Gamer &amp; All-Nighter &amp; Midnight Snack</b>, <b>Shopping Haul, Flex &amp; Smart Thrifty</b> and <b>Pet Butler</b>. Each pack is <b>US$2.99</b> on Payhip; the launch code entered at checkout brings it to <b>US$0.99</b> (first 100 orders, one code per pack). All twelve packs from 19 December are also live on Gumroad (the Winter Snow &amp; Onsen pack since 20 December 12:20 KST and Military &amp; Salute since 14:40 KST), with the same launch code: US$2.99 → US$0.99 (first 100 orders). Five more 16-sticker Sprout editions went live on 21 December 2026: <b>Yes or No &amp; Okay &amp; Refuse</b> (YESNO99), <b>Sorry &amp; Apology</b> (SORRY99), <b>Healing, Deep Sleep &amp; Mindfulness</b> (SLEEP99), <b>Angry &amp; Grumpy</b> (ANGRY99) and <b>Crying &amp; Emotional</b> (CRY99).</p>
%(cou_tabs)s

<h2 id="cou-packs-12">The original 12 COU Panda sticker packs (19 December 2026)</h2>
<p style="margin:10px 0 0"><img src="/assets/cou-sticker-pack-preview.png" width="1200" height="800" loading="lazy" alt="Preview sheet of the 38-sticker Cou Panda digital sticker pack — 23 full-color and 15 color-your-own line-art panda stickers" style="max-width:100%;height:auto;border:1px solid #e2e8f0;border-radius:12px"></p>
<div style="overflow-x:auto"><table class="tbl" style="min-width:640px">
  <thead><tr><th>Sticker pack</th><th>What's inside</th><th>Price · launch code</th><th>Buy</th></tr></thead>
  <tbody>
%(rows)s
  </tbody>
</table></div>
<p class="note" style="margin-top:12px">Prices and codes are as displayed on the live product pages. The first 12 packs were checked on 19 December 2026 (16:30 KST), the six travel and K-Wave packs on 20 December 2026 (09:45 KST), the three Sprout packs and Indonesia on 20 December 2026 (10:40 KST), Brazil on 20 December 2026 (10:50 KST), Mexico, Sprout Humor and 203040 Men on 20 December 2026 (11:55 KST, reader), Office Woman, 405060 Family, 1020 Gen Z and the Gumroad edition of Winter Snow &amp; Onsen on 20 December 2026 (14:05 KST, browser), and the three late Sprout editions — Gamer, Shopping and Pet Butler — on 20 December 2026 (15:41 KST, browser 200 · US$2.99 · launch code to US$0.99); the Gumroad editions of the Wallpapers 30-Pack, the 2027 Planner, the 30-Second Defect Check, the Vietnamese Classroom Pack and Military &amp; Salute were checked on 20 December 2026 around 14:55 KST (curl 200). Each pack holds transparent 1000 to 1024 px PNG stickers (300 dpi) plus a 512 px white-border die-cut set for dark-mode chat, with a preview sheet. The stickers carry no text, so they work in any language; the art is AI-generated, then cut out and cleaned by hand. Cou Panda is Myeongeun Oh's registered trademark character (Korean trademark registration no. 40-2407604). Links from this page carry UTM tags so the owner can see which page sends the visits.</p>

<h2 id="cou-review-status">Also submitted for review — not on sale yet (21 December 2026, 11:00 KST)</h2>
<ul>
  <li><b>LINE Creators Market</b> · <b>64 packs</b> are 審査待ち (under review). Packs 35 to 50 were added on 20 December 2026, using all 30 of 30 daily submissions: <b>2030 Office Woman</b> (50371503, pack 35), <b>405060 Family</b> (50371901, pack 36), <b>Cou Panda 1020 Gen Z</b> (50372563, pack 37), <b>Cou Sprout: Gamer</b> (50372779, pack 38), <b>Cou Sprout: Shopping Haul</b> (50373015, pack 39), <b>Pet Butler</b> (50373434, pack 40), <b>Healing &amp; Deep Sleep</b> (50373656, pack 41), <b>Yes No OK Decline</b> (50373871, pack 42), <b>Sorry &amp; Apology</b> (50374106, pack 43), <b>Pout &amp; Grumpy</b> (50374383, pack 44), <b>Crying &amp; Emotional</b> (50374895, pack 45), <b>Good Morning &amp; Night</b> (50375144, pack 46), <b>Shy &amp; Thank You</b> (50375363, pack 47), <b>Stock &amp; Crypto</b> (50376824, pack 48), <b>Clinic &amp; Checkup</b> (50377253, pack 49) and <b>Drive &amp; Parking</b> (50377477, pack 50). Also in review: Mexico (50370155, pack 32), Sprout Humor (50370434, pack 33), 203040 Men (50371000, pack 34), Tokyo (50338452), Kyoto (50338655), Dubai &amp; Middle East (50365309), Thailand &amp; Taiwan (50365616), K-POP (50365815), K-Food &amp; Mukbang (50366124) and <b>Cou Sprout: Heart-Comfort</b> (50367209, pack 25), <b>Sprout Romance</b> (50367508, pack 26), <b>Sprout 365</b> (50368009, pack 27) and <b>Indonesia</b> (50368499, pack 28). Packs 51 to 64 were added on 21 December 2026: <b>51 Sprout Animated 1 Everyday &amp; Reaction</b> (50409530, pack 51) · <b>52 Sprout Animated 2 Crush &amp; Romance</b> (50409622, pack 52) · <b>53 Sprout Animated 3 Good Morning &amp; Night</b> (50409728, pack 53) · <b>54 World Food Tour</b> (50409856, pack 54) · <b>55 Cafe, Dessert &amp; Street Food</b> (50409994, pack 55) · <b>56 Lifestyle, Shopping, Beauty &amp; Care</b> (50410103, pack 56) · <b>57 Culture, Campus, Nature &amp; Space</b> (50410194, pack 57) · <b>58 Developer, IT &amp; AI</b> (50410304, pack 58) · <b>59 Solo Home, Chores &amp; Cooking</b> (50410472, pack 59) · <b>60 Flight &amp; Overseas Travel</b> (50410644, pack 60) · <b>61 Church, Faith, Gratitude &amp; Blessing</b> (50410876, pack 61) · <b>62 Catholic, Rosary &amp; Peace</b> (50410974, pack 62) · <b>63 Temple, Zen &amp; Lotus</b> (50411097, pack 63) · <b>64 Peace, Comfort &amp; Mindfulness</b> (50411197, pack 64). 14 of 30 daily submissions were used on 21 December 2026.</li>
  <li><b>Stipop Studio</b> · 45 packs are Reviewing (41 static + 4 animated): Office Reaction (ID 30321 · US$0.99), Convenience Daily (30346 · US$0.99), Animated Everyday (30373 · US$1.99), Dubai Middle East (31101 · US$0.99), Thailand &amp; Taiwan (31109), K-POP (31133), K-Food (31158), Sprout Heart Comfort (31168), Sprout Romance (31182), Sprout 365 Everyday (31191), Indonesia Ramadan (31205), Brazil Carnival (31213), Philippines Fiesta (31223), Paris K-Beauty (31248), Mexico (31266), Sprout Humor (31279), 203040 Men's Moments (31289), Office Woman (31301), 405060 Family Love (31332), 1020 Gen Z Moments (31341), Pet Butler (31370 · pack 21), Deep Sleep Calm (31383 · pack 22), Clinic &amp; Recovery (31397), Drive &amp; Parking (31408), World Food Tour (31424), Dessert &amp; Eats (31433), Life Shopping Care (31442 · pack 27), Culture Space (31450 · pack 28), Developer IT Meme (31459 · pack 29) and Solo Home Chores (31468 · pack 30) · Flight &amp; Duty Free (31480 · pack 31) · Church &amp; Blessing (31487 · pack 32) · Catholic &amp; Rosary (31499 · pack 33) · Temple &amp; Lotus (31508 · pack 34) · Peace &amp; Comfort (31517 · pack 35) · Yes, No &amp; Okay (31529 · pack 36) · Sorry &amp; Apology (31538 · pack 37) · Angry &amp; Grumpy (31546 · pack 38) · Crying &amp; Emotional (31556 · pack 39) · Sleepy &amp; Good Night (31564 · pack 40) · Shy &amp; Thank You (31571 · pack 41) · Stock &amp; Crypto (31578 · pack 42) · Cou Sprout Reaction Anim (31685 · pack 43 · Animated · US$1.99) · Cou Sprout Romance Anim (31696 · pack 44 · Animated · US$1.99) · Cou Sprout Greeting Anim (31704 · pack 45 · Animated · US$1.99).</li>
  <li><b>NAVER OGQ Market</b> · volumes 1 to 30 (24 stickers each · 720 stickers in all) have been emailed to the store's NAVER mailbox and uploaded to NAVER OGQ Market (the latest are Vol.23 World Food &amp; Cafe Dessert at 13:45 KST, Vol.24 Lifestyle Care &amp; Culture Space at 13:53 KST, Vol.25 Developer &amp; Home at 14:51 KST, Vol.26 Overseas Travel &amp; Airport plus Church Faith at 15:35 KST, Naver Mail uid 2114 · 2115, Vol.27 Catholic · Temple · Peace at 15:40 KST, Naver Mail uid 2116, Vol.28 Sprout Reaction animation at 19:41 KST · uid 2117, Vol.29 Sprout Romance animation at 19:43 KST · uid 2118 and Vol.30 Sprout Greeting animation at 19:46 KST · uid 2120; uploaded to OGQ from the owner's PC at 20:05 KST). 30 packs are in review (27 static + 3 animated · 0 rejected). No pack has been approved yet.</li>
</ul>
<p class="note">None of these are on sale on those platforms until approved. Status details are kept on the <a href="/channels.html">channels page</a>, and the Korean story-and-tabs view of the whole Cou line is on the <a href="/#cou">main home page</a>.</p>

<h2 id="cou-digital-packs-1219">More COU Panda digital packs: Mega Bundle, wallpapers and the 2027 planner (19 December 2026)</h2>
<p class="lead">Three larger COU Panda downloads went live on Payhip on 19 December 2026: the <b>All-in-One Mega Bundle</b> (the 2027 planner, a 22-page coloring and Hangul sampler and three sticker packs in one 17.5 MB ZIP), the <b>Aesthetic Wallpapers 30-Pack</b> for iPhone, iPad and desktop 4K, and the <b>2027 Cou Panda Digital Planner &amp; Poem Diary</b> on its own. Each launch code is limited to 100 orders.</p>
<div style="overflow-x:auto"><table class="tbl" style="min-width:640px">
  <thead><tr><th>Product</th><th>What's inside</th><th>Price · launch code</th><th>Buy</th></tr></thead>
  <tbody>
    <tr><td><strong>Cou Panda All-in-One Mega Bundle: 2027 Digital Planner + Coloring &amp; Hangul Sampler + 3 Sticker Packs (96 PNGs)</strong></td><td>56-page hyperlinked 2027 digital planner (A4 · 643 links) + 24 planner decor sticker designs as die-cut and plain PNG (48 files) + 22-page Coloring &amp; Hangul Sampler + 3 themed sticker packs (Cafe &amp; Oshikatsu · Christmas · Oshogatsu · 48 designs · 96 PNG) · 72 sticker designs and 144 PNG files in all · ZIP 17.5 MB · 150 files</td><td>US$9.99 · code <b>MEGA399</b> → <b>US$3.99</b> ($6 off · first 100 orders)</td><td><a href="https://payhip.com/b/1quLU?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Payhip</a> · <a href="https://gomgomhimusic.gumroad.com/l/cou-panda-all-in-one-mega-bundle?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Gumroad</a></td></tr>
    <tr><td><strong>Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad &amp; Desktop 4K</strong></td><td>10 pastel themes × 3 sizes: iPhone 10 JPG 1290×2796 (top kept clear for the lock-screen clock) · iPad 10 JPG 2048×2732 · Desktop 4K 10 JPG 3840×2160 · one preview sheet of all 30 · ZIP 16 MB</td><td>US$2.99 · code <b>WALL99</b> → <b>US$0.99</b> (first 100 orders)</td><td><a href="https://payhip.com/b/E76AB?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Payhip</a> · <a href="https://gomgomhimusic.gumroad.com/l/cou-panda-aesthetic-wallpapers-30-pack?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Gumroad</a></td></tr>
    <tr><td><strong>2027 Cou Panda Digital Planner &amp; Poem Diary: 56-Page Hyperlinked PDF + 24 Stickers</strong></td><td>56-page A4 hyperlinked planner: 12 monthly planners with 2027 Korean public holidays · weekly and daily pages · habit trackers · 12 CHOSEOL poem notes in Korean and English · 2 coloring pages · 4 note pages · 24 decor sticker designs (die-cut and plain PNG) · ZIP 9 MB</td><td>US$6.99 · code <b>PLAN2027</b> → <b>US$2.99</b> (first 100 orders)</td><td><a href="https://payhip.com/b/w6rWK?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Payhip</a> · <a href="https://gomgomhimusic.gumroad.com/l/2027-cou-panda-digital-planner?utm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=cou_digital_packs_1219&amp;utm_content=cou-stickers" target="_blank" rel="noopener">Gumroad</a></td></tr>
  </tbody>
</table></div>
<p class="note" style="margin-top:12px">Prices and codes are as shown on the live Payhip pages, checked 19 December 2026 (21:10 KST). All three are also live on Gumroad: the All-in-One Mega Bundle (published 20 December 2026 at 13:50 KST; US$9.99 → US$3.99 with MEGA399 applied at checkout, first 100 orders), the Aesthetic Wallpapers 30-Pack (US$2.99 → US$0.99 with WALL99, first 100 orders) and the 2027 Planner (published 20 December 2026 at 14:29 KST; US$6.99 → US$2.99 with PLAN2027, first 100 orders). Two more FIX U and COU downloads are on Gumroad too: the <a href="https://gomgomhimusic.gumroad.com/l/used-iphone-30-second-defect-check" target="_blank" rel="noopener">Used iPhone 30-Second Defect Check</a> (US$3.99 → US$0.99 with CHECK99) and the <a href="https://gomgomhimusic.gumroad.com/l/cou-panda-hangul-classroom-pack-vietnamese" target="_blank" rel="noopener">Cou Panda Hangul Classroom Pack · Vietnamese Edition</a> (US$14.99 → US$9.99 with VNCLASS99). All are instant digital downloads; the art is AI-generated and arranged by hand. Cou Panda is Myeongeun Oh's registered trademark character (Korean trademark registration no. 40-2407604).</p>
<p class="note" id="redbubble-1219" style="margin-top:8px"><b>COU Panda print-on-demand goods on Redbubble</b> · ten designs are uploaded to the <a href="https://gomgomhi.redbubble.com" target="_blank" rel="noopener">gomgomhi Redbubble shop</a> for T-shirts, stickers, mugs, tote bags, phone cases and more. The shop page is live, but the account is in Redbubble's new-artist review (up to 5 business days), so nothing is listed for sale there yet. The ten designs will be linked here once the shop opens.</p>
<p class="note" id="cou-pins-1219-2316" style="margin-top:12px"><b>Two new pins and a Japanese write-up (19 December 2026)</b> · two pins on the <a href="https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/" target="_blank" rel="noopener">Cou Panda Digital Stickers</a> board link straight to the digital packs above: <a href="https://www.pinterest.com/pin/286823070015436179/" target="_blank" rel="noopener">“Cou Panda All-in-One Mega Bundle: 2027 Digital Planner Coloring &amp; Hangul Sampler 3 Sticker Packs (96 PNGs)”</a> (US$9.99 · code <b>MEGA399</b> → US$3.99) and <a href="https://www.pinterest.com/pin/286823070015436209/" target="_blank" rel="noopener">“Cou Panda Aesthetic Wallpapers: 30-Pack for iPhone iPad &amp; Desktop 4K”</a> (US$2.99 · code <b>WALL99</b> → US$0.99). A Japanese walkthrough of the 2027 planner, the Mega Bundle and the wallpaper pack is on note.com: <a href="https://note.com/gomgomhi/n/n00d44e4e90a9" target="_blank" rel="noopener">クウの2027年手帳ができました。56ページのデジタルプランナーと壁紙30枚・オールインワンセットの使い方</a> (19 December 2026, 21:13 KST).</p>
<p class="note" id="cou-pins-1219-2355" style="margin-top:12px"><b>Three more pins and a Japanese article (19 December 2026)</b> · three pins on the <a href="https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/" target="_blank" rel="noopener">Cou Panda Digital Stickers</a> board link to the 16-sticker editions above: <a href="https://www.pinterest.com/pin/286823070015438041/" target="_blank" rel="noopener">“Cou Panda Lunar New Year and Seollal sticker pack: 16 kawaii PNGs for US$0.99 with code LUNAR99”</a> (payhip.com/b/ZCl8B) · <a href="https://www.pinterest.com/pin/286823070015438079/" target="_blank" rel="noopener">“Cou Panda Military and Salute sticker pack: 16 pastel army PNGs for US$0.99 with code MILITARY99”</a> (payhip.com/b/9JMaV) · <a href="https://www.pinterest.com/pin/286823070015438125/" target="_blank" rel="noopener">“Cou Panda Chuseok and Hangawi sticker pack: 16 harvest moon PNGs for US$0.99 with code MOON99”</a> (payhip.com/b/1EF3m). The eighth Japanese note.com article previews the Japanese edition of CHOSEOL (Amazon.co.jp · 20 December 2026 09:05 KST), the Choseol OST BGM pack and the Tokyo and Kyoto sticker packs: <a href="https://note.com/gomgomhi/n/n35f292c4c3de" target="_blank" rel="noopener">明日12月20日9時5分。『初雪』132篇のなかから二篇と『初雪 OST』と東京・京都のクウのステッカー</a> (19 December 2026, 23:43 KST).</p>
<p class="note" id="cou-pins-1220-0922" style="margin-top:12px"><b>Three paradise video pins and three YouTube Shorts (20 December 2026)</b> · the Cou Panda Paradise 9:16 clips are on YouTube Shorts (<a href="https://www.youtube.com/shorts/0B0e8v2QngU" target="_blank" rel="noopener">Dubai &amp; Middle East</a> · <a href="https://www.youtube.com/shorts/NZaPM1fJlvw" target="_blank" rel="noopener">Thailand &amp; Taiwan</a> · <a href="https://www.youtube.com/shorts/QRC15FbKVGU" target="_blank" rel="noopener">Korea K-POP</a>) and as video pins on <a href="https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/" target="_blank" rel="noopener">Cou Panda Digital Stickers</a>: <a href="https://www.pinterest.com/pin/286823070015446869/" target="_blank" rel="noopener">Dubai</a> · <a href="https://www.pinterest.com/pin/286823070015446918/" target="_blank" rel="noopener">Thailand &amp; Taiwan</a> (links to payhip.com/b/3sj8t · code LUCKY99) · <a href="https://www.pinterest.com/pin/286823070015446986/" target="_blank" rel="noopener">Korea K-POP</a>.</p>

<p class="note" id="cou-pins-1220-1000" style="margin-top:12px"><b>Three more pins: classroom pack, K-Food and K-POP (20 December 2026)</b> · three new pins link to the <a href="https://payhip.com/b/wmyIf" target="_blank" rel="noopener">Cou Panda Hangul Classroom Pack | Vietnamese Edition</a> (payhip.com/b/wmyIf) and to the <a href="https://payhip.com/b/ta876" target="_blank" rel="noopener">Global K-Food &amp; Mukbang</a> (payhip.com/b/ta876 · code KFOOD99) and <a href="https://payhip.com/b/y7SXR" target="_blank" rel="noopener">K-POP Concert &amp; Lightstick</a> (payhip.com/b/y7SXR · code KPOP99) sticker packs on the <a href="https://www.pinterest.com/myeongeuno/cou-panda-digital-stickers/" target="_blank" rel="noopener">Cou Panda Digital Stickers</a> board: <a href="https://www.pinterest.com/pin/e1_AfqPShz73vXrcPZLuSAVEAy8Lec5PpxSrEF3fiWZIoBorOami9C0/" target="_blank" rel="noopener">Vietnam classroom pack</a> · <a href="https://www.pinterest.com/pin/e1_AfqPShwMVssfVPAnmer9h-luYoy78ly1ftDrOSwvTcrpqi-3i8oD/" target="_blank" rel="noopener">K-Food</a> · <a href="https://www.pinterest.com/pin/e1_AfqPShwTlRUty2kyw30EWje0dr5e6_pNWK112lTmdue_kIX_rkW-/" target="_blank" rel="noopener">K-POP</a>.</p>

<h2>More</h2>
<ul>
  <li><a href="/en-books.html#cou-sticker-packs">Full English book and sticker list</a> — every edition, price and storefront</li>
  <li><a href="/books.html#cou-sticker-packs">국문 판매처·가격 안내</a></li>
  <li><a href="/channels.html">Official channels</a> · <a href="/author-oh-myeongeun.html">About the author (Myeongeun Oh)</a></li>
</ul>
</article>
</main>
<footer class="site">
  <div class="wrap fgrid">
    <div>
      <strong style="font-size:17px">픽스유 천안 아이폰수리점</strong>
      <p style="margin:8px 0 0">충남 아산시 배방읍 광장로 177-10 펜타폴리스 2층 202호<br>전화 <a href="tel:+821082228289">010-8222-8289</a></p>
      <p style="margin:12px 0 0;font-size:13.5px;color:#93a1bb">사업자등록번호 709-66-00651 · 대표 오명은</p>
    </div>
    <div>
      <strong>바로가기</strong>
      <ul style="margin-top:8px">
        <li><a href="/books.html">책 전체 목록</a></li>
        <li><a href="/en-books.html">Books (English)</a></li>
        <li><a href="/channels.html">공식 채널 모아보기</a></li>
        <li><a href="/author-oh-myeongeun.html">대표 소개(오명은)</a></li>
        <li><a href="/visit.html">오시는 길·주차</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap copy">
    수리 비용은 기종·증상·부품 수급에 따라 달라 매장에서 확인 후 안내드립니다. 본 사이트에는 수리 금액을 표시하지 않습니다. 책·스티커 가격은 각 판매처의 표시를 따릅니다.<br>
    © 2026 픽스유 천안 아이폰수리점. All rights reserved.
  </div>
</footer>
</body>
</html>
'''
for _k, _v in {"title": TITLE, "desc": DESC, "page": PAGE, "base": BASE, "ogimg": OGIMG,
               "ld": ld, "rows": rows_html, "cou_tabs": section_en()}.items():
    HTML = HTML.replace("%(" + _k + ")s", _v)

out = os.path.join(D, "cou-stickers.html")
io.open(out, "w", encoding="utf-8", newline="\n").write(HTML)
head = HTML.split("</head>")[0].encode()
print("wrote", out, len(HTML.encode()), "bytes · head", len(head), "bytes · packs", len(PACKS))
