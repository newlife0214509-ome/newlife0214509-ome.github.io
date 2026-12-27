#!/usr/bin/env python3
"""site_guard.py — 0원 콘텐츠 품질 게이트 (표준 라이브러리만 사용, 2026-12-27)

설치 위치(메인 사이트 저장소): scripts/site_guard.py
실행: python3 scripts/site_guard.py --site .

검사 항목
  1. llms.txt 16KB(16,384B) 상한 — 초과 시 FAIL (2026-12-27 기준 16,212B / 여유 172B)
  2. sitemap.xml — XML 유효, <loc> 중복 없음, https://newlife0214509-ome.github.io/ 로 시작, lastmod 형식
  3. feed.xml — XML 유효, item 100개 이상
  4. 루트 *.html (404.html 제외) —
       title / meta description / canonical / h1 정확히 1개 / img alt·width·height /
       JSON-LD 파싱 성공 / 중복 '?'·공백·http 내부 링크 없음 / slice-guide bare URL 금지
  5. 내부 상대 링크가 실제 파일로 존재 (디렉터리는 index.html)
종료 코드: 실패 0개면 0, 있으면 1.
"""
import argparse, glob, json, os, re, sys, xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote

SITE = "https://newlife0214509-ome.github.io"
LLMS_LIMIT = 16384
GUIDE_PREFIX = "/cheonan-asan-iphone-repair-guide"


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self.meta_desc = False
        self.canonical = None
        self.h1 = 0
        self.imgs = []
        self.ld = []
        self._in_ld = False
        self._ld_buf = []
        self.hrefs = []
        self.srcs = []
        self.in_head = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description" and (a.get("content") or "").strip():
            self.meta_desc = True
        elif tag == "link" and "canonical" in (a.get("rel") or "").split():
            self.canonical = a.get("href")
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._in_ld = True
            self._ld_buf = []
        if tag in ("a", "link", "area") and a.get("href"):
            self.hrefs.append(a["href"])
        for k in ("src", "action"):
            if a.get(k):
                self.srcs.append(a[k])
        if tag in ("img", "source") and a.get("srcset"):
            for part in a["srcset"].split(","):
                u = part.strip().split(" ")[0]
                if u:
                    self.srcs.append(u)
        if tag == "meta" and a.get("property") in ("og:image", "og:url") and a.get("content"):
            self.hrefs.append(a["content"])
        if tag == "link" and a.get("href", "").startswith(SITE):
            self.hrefs.append(a["href"])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._in_ld:
            self._in_ld = False
            self.ld.append("".join(self._ld_buf))

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_ld:
            self._ld_buf.append(data)


def target_exists(site, href):
    p = urlparse(href)
    if p.scheme in ("mailto", "tel", "javascript"):
        return True
    path = unquote(p.path)
    if path.startswith(GUIDE_PREFIX):
        return True  # FAQ guide lives in its own repository (cheonan-asan-iphone-repair-guide/docs)
    if path.startswith("/"):
        rel = path.lstrip("/")
    else:
        rel = path
    if rel == "":
        return os.path.exists(os.path.join(site, "index.html"))
    fp = os.path.join(site, rel)
    if os.path.isfile(fp):
        return True
    if os.path.isdir(fp) and os.path.isfile(os.path.join(fp, "index.html")):
        return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default=".")
    ap.add_argument("--json", dest="json_out")
    args = ap.parse_args()
    site = os.path.abspath(args.site)
    fails, warns, info = [], [], {}

    # 1. llms.txt
    llms = os.path.join(site, "llms.txt")
    if not os.path.isfile(llms):
        fails.append("llms.txt 없음")
    else:
        sz = os.path.getsize(llms)
        info["llms_txt_bytes"] = sz
        info["llms_txt_headroom"] = LLMS_LIMIT - sz
        if sz > LLMS_LIMIT:
            fails.append(f"llms.txt {sz}B > 16,384B 상한 (초과 {sz-LLMS_LIMIT}B) — 새 내용은 llms-changelog.txt로")
        elif LLMS_LIMIT - sz < 120:
            warns.append(f"llms.txt 여유 {LLMS_LIMIT - sz}B — 다음 추가는 llms-changelog.txt로")

    # 2. sitemap.xml
    sm = os.path.join(site, "sitemap.xml")
    locs = []
    if not os.path.isfile(sm):
        fails.append("sitemap.xml 없음")
    else:
        try:
            root = ET.parse(sm).getroot()
            ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
            for u in root.findall(ns + "url"):
                loc = (u.findtext(ns + "loc") or "").strip()
                lm = (u.findtext(ns + "lastmod") or "").strip()
                locs.append(loc)
                if not loc.startswith(SITE + "/"):
                    fails.append(f"sitemap loc가 사이트 밖: {loc[:80]}")
                if lm and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", lm):
                    fails.append(f"sitemap lastmod 형식 오류: {loc} -> {lm}")
            info["sitemap_urls"] = len(locs)
            if len(locs) != len(set(locs)):
                fails.append("sitemap <loc> 중복 있음")
            if len(locs) < 100:
                fails.append(f"sitemap URL {len(locs)}개 — 100개 미만(누락 의심)")
        except Exception as e:
            fails.append(f"sitemap.xml 파싱 실패: {e}")

    # 3. feed.xml
    feed = os.path.join(site, "feed.xml")
    if os.path.isfile(feed):
        try:
            items = ET.parse(feed).getroot().findall(".//item")
            info["feed_items"] = len(items)
            if len(items) < 100:
                fails.append(f"feed.xml item {len(items)}개 — 100개 미만")
        except Exception as e:
            fails.append(f"feed.xml 파싱 실패: {e}")
    else:
        warns.append("feed.xml 없음")

    # 4/5. root html pages
    # 2026-12-27: Google·Naver 소유확인 파일(google*.html·naver*.html — 본문 한 줄짜리)은 페이지가 아니므로
    #   validate_site.py 와 같은 기준으로 제외한다(사이트 페이지 110쪽 그대로 검사).
    def _is_verify_file(p):
        head = open(p, encoding="utf-8", errors="replace").read(200)
        return bool(re.match(r"^(google|naver)-site-verification:", head))
    pages = sorted(p for p in glob.glob(os.path.join(site, "*.html"))
                   if os.path.basename(p) != "404.html" and not _is_verify_file(p))
    info["html_pages"] = len(pages)
    bad_url_re = re.compile(r"\?[^\"'#\s]*\?")
    for fp in pages:
        rel = os.path.basename(fp)
        html = open(fp, encoding="utf-8", errors="replace").read()
        pg = Page(); pg.feed(html)
        if not pg.title.strip():
            fails.append(f"{rel}: <title> 없음")
        if not pg.meta_desc:
            fails.append(f"{rel}: meta description 없음")
        if not pg.canonical:
            fails.append(f"{rel}: canonical 없음")
        if pg.h1 != 1:
            fails.append(f"{rel}: <h1> {pg.h1}개 (정확히 1개여야 함)")
        for i, a in enumerate(pg.imgs):
            if a.get("alt") is None:
                fails.append(f"{rel}: img[{i}] alt 없음")
            if not (a.get("width") and a.get("height")):
                fails.append(f"{rel}: img[{i}] width/height 없음 ({a.get('src','')[:50]})")
        for j, block in enumerate(pg.ld):
            try:
                json.loads(block)
            except Exception as e:
                fails.append(f"{rel}: JSON-LD[{j}] 파싱 실패: {str(e)[:80]}")
        for u in pg.hrefs + pg.srcs:
            u = u.strip()
            if bad_url_re.search(u):
                fails.append(f"{rel}: 중복 '?' URL: {u[:100]}")
            if " " in u and not u.startswith("data:"):
                fails.append(f"{rel}: 공백 포함 URL: {u[:100]}")
            if u.startswith("http://"):
                fails.append(f"{rel}: http:// 링크: {u[:100]}")
            if (u == GUIDE_PREFIX or u.startswith(GUIDE_PREFIX + "#") or u.startswith(GUIDE_PREFIX + "?")
                    or u == SITE + GUIDE_PREFIX or u.startswith(SITE + GUIDE_PREFIX + "#")
                    or u.startswith(SITE + GUIDE_PREFIX + "?")):
                fails.append(f"{rel}: FAQ 허브 링크에 끝 슬래시 없음: {u}")
            if u.startswith("/") and not u.startswith("//") and not target_exists(site, u):
                fails.append(f"{rel}: 내부 링크 대상 파일 없음: {u[:100]}")

    passed = not fails
    out = {"passed": passed, "fails": fails, "warnings": warns, "info": info}
    for k, v in info.items():
        print(f"  {k}: {v}")
    for w in warns:
        print(f"  WARN {w}")
    for f in fails:
        print(f"  FAIL {f}")
    print("RESULT:", "PASS" if passed else f"FAIL ({len(fails)})")
    if args.json_out:
        json.dump(out, open(args.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
