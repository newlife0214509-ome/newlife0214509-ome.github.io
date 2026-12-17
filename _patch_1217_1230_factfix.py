#!/usr/bin/env python3
# 2026-12-17 12:30 팩트체크 정정 — 사이트 라벨(하드커버·무료 부문 순위)
import io, sys

def rep(path, pairs):
    s = io.open(path, encoding='utf-8').read()
    for old, new, n in pairs:
        c = s.count(old)
        if c != n:
            print(f'!! {path}: expected {n} got {c} :: {old[:90]}')
            sys.exit(1)
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8').write(s)
    print('ok', path)

rep('en-choseol.html', [
 ('<b>#1 in Asian Poetry</b> on the Kindle Store bestseller list on 15 December 2026 (also #2 in Contemporary Poetry and #3 in Poetry About Death that day; Amazon ranks change hourly).',
  '<b>#1 in Asian Poetry (Free Kindle Store)</b> on the Kindle Store bestseller list at 14:36 KST on 15 December 2026 (also #2 in Contemporary Poetry and #3 in Poetry About Death at that time; Amazon ranks change hourly).', 1),
 ('>Hardcover edition (ISBN 9798148726630, 178 pages, added 17 December 2026)</a>',
  '>Hardcover.app book page (ISBN 9798148726630, 178 pages, added 17 December 2026)</a>', 1),
])

rep('en-books.html', [
 ('stood <b>#1 in Asian Poetry</b> on the Kindle Store bestseller list ·',
  'stood <b>#1 in Asian Poetry (Free Kindle Store)</b> on the Kindle Store bestseller list (15 December 2026, 14:36 KST) ·', 1),
])

rep('books.html', [
 ('>Hardcover 도서 페이지</a> — 2026-12-17 등재(',
  '>Hardcover.app 도서 페이지</a> — 2026-12-17 등재(', 1),
])

rep('book-choseol.html', [
 ('>Hardcover(2026-12-17 등재 · ISBN 9798148726630 · 178쪽 · 리뷰 0)</a>',
  '>Hardcover.app 도서 페이지(2026-12-17 등재 · ISBN 9798148726630 · 178쪽 · 리뷰 0)</a>', 1),
])

rep('channels.html', [
 ('페이퍼백 $8.99(ISBN 979-8-14872-663-0)에 하드커버 등재 소식까지.',
  '페이퍼백 $8.99(ISBN 979-8-14872-663-0)에 Hardcover.app 등재 소식까지.', 1),
])

rep('llms.txt', [
 ('페이퍼백 $8.99와 하드커버 등재를 숫자 그대로 공개',
  '페이퍼백 $8.99와 Hardcover.app 등재를 숫자 그대로 공개', 1),
])
