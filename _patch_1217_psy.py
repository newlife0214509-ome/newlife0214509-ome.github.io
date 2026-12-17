# -*- coding: utf-8 -*-
"""2026-12-17 11:xx — 초설 구매 동기부여(NLP·소비자심리·정신분석·일반심리 4종) 랜딩페이지 보완
+ en-choseol.html 시문 7차 확정본(choseol-en.md) 동기화.

작성 원칙: 새로 넣는 문장은 엠대시(—) 0·세미콜론(;) 0, 과장·세일즈 문구 없이 담백한 시적 톤.
"""
import io, sys


def patch(path, edits):
    s = io.open(path, encoding="utf-8").read()
    for old, new, label, n in edits:
        c = s.count(old)
        if c != n:
            print("!! ANCHOR %s in %s: %d hits (want %d)" % (label, path, c, n))
            sys.exit(1)
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8").write(s)
    print("ok", path, len(edits))


# ===================================================================== en-choseol.html
E = []

# --- 7차 확정본 시문 동기화 (First Snow · Letting Go · The Grammar of Love) ---
E.append((
    "<blockquote class=\"verse\">A funeral of white darkness.\nThe color of you—a warmth—\nbleeds across my world.",
    "<blockquote class=\"verse\">A funeral of white darkness.\nA warmth the color of you\nbleeds across my world.",
    "first-snow-7th", 1,
))
E.append((
    "<blockquote class=\"verse\">The snow is falling.\nThe sky, quietly,\nis letting something go.",
    "<blockquote class=\"verse\">The snow is falling.\nWithout a word the sky\nis letting something go.",
    "letting-go-7th", 1,
))
E.append((
    "  <blockquote class=\"verse\">Not a conjunction—it joins without touch.\n"
    "Hands let go,\nthe subject dropped, still one—\na relative pronoun.\n\n"
    "I never learned the grammar.\nStill\nI reach you\nwith not one typo.\n\n"
    "Sa-rang—\ntwo syllables—\ntears know it first.\nBrimming.</blockquote>",
    "  <blockquote class=\"verse\">Not a conjunction. It joins without touch.\n"
    "Hands let go,\nthe subject dropped, still one,\na relative pronoun.\n\n"
    "I never learned the grammar.\nStill\nI reach you\nwith not one typo.\n\n"
    "Sa-rang.\nTwo syllables.\nTears know it first.\nBrimming.</blockquote>",
    "grammar-of-love-7th", 1,
))

# --- 7차 확정본 부 제사(epigraph) 동기화 ---
E.append((
    "사랑의 문법 · “It is not a conjunction that needs contact to connect.”",
    "사랑의 문법 · “Not a conjunction. It joins without touch.”",
    "part4-epigraph", 1,
))
E.append((
    "낮은 것들의 노래 · “Life always takes the side of small things.”",
    "낮은 것들의 노래 · “Don’t tread on the earthworm, planter of life under the ground.”",
    "part5-epigraph", 1,
))
E.append((
    "which begins “Not a conjunction—it joins without touch.”",
    "which begins “Not a conjunction. It joins without touch.”",
    "faq-grammar-quote", 2,
))

# --- ① 히어로 하단: 그 밤의 등불 (정신분석·NLP·소비자심리·일반심리) ---
E.append((
    "      </ul>\n      <p class=\"note\" style=\"margin-top:16px\"><b>한국어</b>",
    "      </ul>\n"
    "      <p style=\"margin:16px 0 0;padding:14px 16px;border-left:4px solid var(--blue);border-radius:10px;background:#f6f9ff;font-size:15.5px;line-height:1.7;color:#1e293b\">"
    "If the house is quiet tonight and the lamp is the only thing still awake, this book was written for that hour. "
    "You do not have to begin at page one. Open it anywhere, read one poem, and let your shoulders come down. "
    "The next page will be there when you want it.</p>\n"
    "      <p class=\"note\" style=\"margin-top:16px\"><b>한국어</b>",
    "hero-bottom", 1,
))

# --- ② 시 읽기 직후 전환 브릿지 ---
E.append((
    "    </div>\n    <p style=\"margin:14px 0 8px;font-size:15.5px;line-height:1.6;color:#111827\"><b>Ends Dec 17, 11:59 PM PT",
    "    </div>\n"
    "    <p style=\"margin:16px 0 4px;font-size:15.5px;line-height:1.7;color:#111827\">"
    "If one of these lines is still resting in your palm a moment after you read it, the other 130 poems are speaking in the same voice. "
    "They do not hurry you. Open the book anywhere and read one more to see whether the night feels a little less loud. "
    "When the free window closes on Dec 17 at 11:59 PM PT (Dec 18, 16:59 in Seoul), the Kindle edition returns to US$2.99. "
    "Until then, the whole book can be yours for nothing.</p>\n"
    "    <p style=\"margin:14px 0 8px;font-size:15.5px;line-height:1.6;color:#111827\"><b>Ends Dec 17, 11:59 PM PT",
    "reading-bridge", 1,
))

# --- ③ 페이퍼백(선물용) ---
E.append((
    "contain the same 132 poems in Korean.</p>",
    "contain the same 132 poems in Korean.</p>\n"
    "  <p style=\"margin:14px 0 0;font-size:15.5px;line-height:1.7;color:#111827\"><b>The paperback, and the person you thought of.</b> "
    "At US$8.99 and 178 pages, it is a book with weight in the hand and a spine that will still be on a shelf years from now. "
    "Leave it on the bedside table. Carry it onto the train. When a poem reminds you of someone, that is the copy you hand them, "
    "their name written on the first page. The Kindle edition costs US$2.99, less than a coffee, and holds the same 132 poems in your pocket tonight.</p>",
    "paperback-gift", 1,
))

# --- ④ OST 섹션 ---
E.append((
    "Read a page, then hear it sung, and the same sentence arrives at a different temperature.</p>",
    "Read a page, then hear it sung, and the same sentence arrives at a different temperature.</p>\n"
    "  <p style=\"margin:12px 0 0;font-size:15.5px;line-height:1.7;color:#111827\">"
    "A song lasts about three minutes. That is enough to hold a night. Listen first on YouTube, where the songs cost nothing, "
    "and if one of them stays with you, the nine-track album is US$6.99 on Gumroad (US$4.89 with the code WINTER30 through December 31). "
    "The voice is warmer than the page, and it reads the poem back to you.</p>",
    "ost-note", 1,
))

# --- ⑤ 하단 CTA ---
E.append((
    "  <div class=\"cta\" style=\"margin-top:36px\">",
    "  <div id=\"keep-it\" style=\"margin-top:34px;border:1px solid var(--line);border-radius:14px;padding:20px 22px;background:#fbfcfe\">\n"
    "    <h2 style=\"margin-top:0\">If you have read this far</h2>\n"
    "    <p style=\"margin:0 0 8px\">You already know whether one of these poems knows the night you have had. If it does, keep it in the way that suits you. "
    "The Kindle edition is free until Dec 17, 11:59 PM PT (Dec 18, 16:59 KST) and US$2.99 after that. "
    "The paperback is US$8.99 and can be carried on to someone else. "
    "The DRM-free EPUB and PDF start at US$1, and they stay in your own library in the years the internet forgets. "
    "If this is not your night, that is all right too. Thank you for reading the two poems, and may the snow fall gently on your week.</p>\n"
    "    <p style=\"margin:0;font-size:13.5px;color:#64748b\">No account is needed to read the sample. Nothing is asked of you here.</p>\n"
    "  </div>\n\n"
    "  <div class=\"cta\" style=\"margin-top:36px\">",
    "bottom-keep-it", 1,
))

# --- 언어권 문장: 이 페이지에 실린 시 5편 기준으로 정정 ---
E.append((
    "Drie gedichten staan volledig op deze pagina, dus u kunt eerst lezen en dan beslissen.",
    "Vijf gedichten staan volledig op deze pagina, dus u kunt eerst lezen en dan beslissen.",
    "nl-five-poems", 1,
))
E.append((
    "このページに3編の全文があります。",
    "このページに5編の全文があります。",
    "ja-five-poems", 1,
))

patch("en-choseol.html", E)

# ===================================================================== book-choseol.html
K = []

# --- ① 책 소개 뒤: 오늘 밤 등불 (NLP 감각·소비자심리 결정 마비 제거·일반심리 안전감) ---
K.append((
    "  규격(EPUB 2.0)으로 같은 132편을 담았습니다. 표지와 삽화는 AI 이미지 생성 도구로 만들었습니다.</p>\n\n  <h2>6부 구성</h2>",
    "  규격(EPUB 2.0)으로 같은 132편을 담았습니다. 표지와 삽화는 AI 이미지 생성 도구로 만들었습니다.</p>\n"
    "  <p style=\"margin:16px 0 0;padding:14px 16px;border-left:4px solid var(--blue);border-radius:10px;background:#f6f9ff;font-size:15.5px;line-height:1.7;color:#1e293b\">"
    "오늘 밤 집 안이 조용하고, 등불 하나만 아직 깨어 있다면, 이 시들은 바로 그 시간에 쓰였습니다. "
    "어디서부터 읽어야 할지 고민하지 않으셔도 됩니다. 132편이 각각 한 쪽에 완결되어 있어 어느 쪽을 펼쳐도 그날의 밤이 됩니다. "
    "한 편을 읽고 책을 덮으세요. 어깨에 힘을 빼면 다음 쪽이 조용히 기다리고 있을 겁니다.</p>\n\n  <h2>6부 구성</h2>",
    "book-intro-night", 1,
))

# --- ② 수록 시 3편 뒤 브릿지 ---
K.append((
    "  <h2 id=\"ost\">수록 시로 만든 공식 OST — 곰곰히 뮤직</h2>",
    "  <p style=\"margin:16px 0 0;padding:14px 16px;border-left:4px solid var(--blue);border-radius:10px;background:#f6f9ff;font-size:15.5px;line-height:1.7;color:#1e293b\">"
    "세 편 중 한 줄이 아직 마음에 남아 있다면, 나머지 129편도 같은 목소리로 기다리고 있습니다. "
    "이 시들은 당신에게 더 나아지라고 요구하지 않습니다. 그저 곁에 앉아 있습니다. "
    "종이책은 부크크 서점에서 15,000원(A5 160쪽)이고, 영문판 Kindle은 지금 아마존에서 무료(12월 18일 16:59 KST까지)이며 이후 $2.99입니다. "
    "생각나는 사람에게 건네는 책으로도 좋습니다. 첫 장에 그 사람 이름을 적어 두면, 말로 다 하지 못한 인사를 대신하게 됩니다.</p>\n\n"
    "  <h2 id=\"ost\">수록 시로 만든 공식 OST — 곰곰히 뮤직</h2>",
    "book-reading-bridge", 1,
))

# --- ③ 출간 정보 뒤: 소장 가치 ---
K.append((
    "  이 페이지의 쪽수와 인용 쪽번호는 판매본(160쪽) 기준입니다.</p>\n\n  <p class=\"note\" style=\"margin-top:10px\"><b>무료 기간(12/13~17 미국 태평양시간, 한국시간 12/18 16:59까지)을 알린 곳</b>",
    "  이 페이지의 쪽수와 인용 쪽번호는 판매본(160쪽) 기준입니다.</p>\n"
    "  <p style=\"margin:14px 0 0;font-size:15.5px;line-height:1.7;color:#111827\"><b>한 권을 몇 해 곁에 두는 값.</b> "
    "종이책 15,000원, 전자책 4,900원(유페이퍼 승인 대기)입니다. "
    "160쪽에 132편이 담긴 책은 책장에 꽂아 두면 몇 해가 지나도 같은 자리에 있고, 같은 쪽을 다시 펼칠 수 있습니다. "
    "지금 급하지 않다면, 마음에 남는 시 한 편이 생겼을 때 한 권 곁에 두어도 늦지 않습니다.</p>\n\n"
    "  <p class=\"note\" style=\"margin-top:10px\"><b>무료 기간(12/13~17 미국 태평양시간, 한국시간 12/18 16:59까지)을 알린 곳</b>",
    "book-keep-value", 1,
))

# --- ④ OST 노트 ---
K.append((
    "  <div class=\"btnrow\" style=\"margin-top:18px\">\n    <a class=\"btn primary\" href=\"https://gomgomhimusic.gumroad.com/l/choseol-ost\"",
    "  <p style=\"margin:12px 0 0;font-size:15.5px;line-height:1.7;color:#111827\">"
    "노래 한 곡은 3분쯤 됩니다. 그 3분이면 밤 하나를 충분히 데웁니다. "
    "유튜브에서 먼저 들어 보시고, 마음에 남는 곡이 있으면 9곡 앨범을 US$6.99에 받으실 수 있습니다(연말 코드 WINTER30을 넣으면 US$4.89, 12월 31일까지). "
    "목소리는 종이보다 조금 더 따뜻하고, 시를 다시 한 번 읽어 줍니다.</p>\n"
    "  <div class=\"btnrow\" style=\"margin-top:18px\">\n    <a class=\"btn primary\" href=\"https://gomgomhimusic.gumroad.com/l/choseol-ost\"",
    "book-ost-note", 1,
))

# --- ⑤ 하단 마무리 ---
K.append((
    "  <div class=\"cta\" style=\"margin-top:36px\">\n    <h2>시집 이야기나 수리 문의는 전화로</h2>",
    "  <div id=\"keep-it\" style=\"margin-top:34px;border:1px solid var(--line);border-radius:14px;padding:20px 22px;background:#fbfcfe\">\n"
    "    <h2 style=\"margin-top:0\">여기까지 읽으셨다면</h2>\n"
    "    <p style=\"margin:0 0 8px\">이 시 중 어느 한 편이 오늘 밤의 마음을 알아보았는지, 이미 아실 겁니다. "
    "알아보았다면 오늘 한 권 곁에 두어 보세요. 영문판 Kindle은 12월 18일 16:59 KST까지 0원이고 이후 $2.99입니다. "
    "종이책 『초설』은 15,000원, 읽고 손으로 옮겨 적는 『초설 필사 노트』는 2,900원입니다. "
    "아니면 그냥 오늘 밤 시 한 편만 읽고 잠자리에 드셔도 좋습니다. 눈은 천천히 내려도 괜찮습니다.</p>\n"
    "    <p style=\"margin:0;font-size:13.5px;color:#64748b\">여기서는 아무것도 요구하지 않습니다. 계정도 필요 없습니다.</p>\n"
    "  </div>\n\n"
    "  <div class=\"cta\" style=\"margin-top:36px\">\n    <h2>시집 이야기나 수리 문의는 전화로</h2>",
    "book-bottom-keep-it", 1,
))

patch("book-choseol.html", K)

# ===================================================================== en-books.html
B = []
B.append((
    "  </ul>\n\n  <h2>Frequently asked</h2>",
    "  </ul>\n"
    "  <p style=\"margin:14px 0 0;padding:14px 16px;border-left:4px solid var(--blue);border-radius:10px;background:#f6f9ff;font-size:15.5px;line-height:1.7;color:#1e293b\"><b>If you do not know where to begin, begin with one poem.</b> "
    "Open <em>CHOSEOL: The First Snow</em> at any page. Each of the 132 poems is complete on its page, so you cannot fall behind, and one poem ends before your coffee cools. "
    "The Kindle edition is free through December 17, 11:59 PM Pacific (December 18, 16:59 KST) and US$2.99 after that. "
    "The US$8.99 paperback is the copy to leave on a table for someone you thought of while reading, their name written on the first page.</p>\n\n"
    "  <h2>Frequently asked</h2>",
    "enb-where-to-start", 1,
))
patch("en-books.html", B)

# ===================================================================== books.html
B2 = []
B2.append((
    "  </ul>\n\n  <h2>자주 묻는 질문</h2>",
    "  </ul>\n"
    "  <p style=\"margin:14px 0 0;padding:14px 16px;border-left:4px solid var(--blue);border-radius:10px;background:#f6f9ff;font-size:15.5px;line-height:1.7;color:#1e293b\"><b>어디서부터 읽을지 모르겠다면 시 한 편부터.</b> "
    "『초설』은 어느 쪽을 펼쳐도 됩니다. 132편이 각각 한 쪽에 완결되어 있어 한 편은 커피가 식기 전에 끝나고, 앞의 시를 기억하지 못해도 다음 시가 이어집니다. "
    "종이책 15,000원은 한 권을 몇 해 곁에 두는 값이고, 생각나는 사람에게 건네는 책으로도 좋습니다. "
    "첫 장에 그 사람 이름을 적어 두면 내키는 대로 한 권을 건넬 수 있습니다.</p>\n\n"
    "  <h2>자주 묻는 질문</h2>",
    "books-where-to-start", 1,
))
patch("books.html", B2)
