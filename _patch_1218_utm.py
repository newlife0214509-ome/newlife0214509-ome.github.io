# -*- coding: utf-8 -*-
"""2026-12-18 — 공식 사이트의 Gumroad 링크에 official_site UTM 부착(멱등).

배경: Gumroad Referrer가 Direct 140뷰(95%)로만 잡혀 어느 채널이 실제로 눌렀는지
구분할 수 없었다(work/kpi/2026-12-18-channel-effectiveness-audit.md §2-3).
공식 사이트에서 나가는 Gumroad 링크에 utm_source=official_site 를 붙여,
Gumroad Analytics › Referrer / Links 에서 'official_site' 로 집계되게 한다.

규칙(감사 §4-3):
  utm_source=official_site · utm_medium=referral
  utm_campaign = 상품군 (choseol_1218 / fieldkit_first99 / hangul_workbooks / official_site)
  utm_content  = 페이지 이름(파일명 stem)

안전장치:
  - <a href="..."> 속성만 바꾼다. JSON-LD의 "url" 값은 validate_site.py가
    정확히 일치하는지 검사하므로 건드리지 않는다.
  - 이미 utm_이 붙은 링크는 건너뛴다(여러 번 실행해도 결과 동일).
  - _build.py로 사이트를 다시 생성하면 href가 UTM 없이 재생성되므로,
    재빌드 뒤에는 이 스크립트를 한 번 더 실행한다.
"""
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "work/gh-deploy"
HOST = "https://gomgomhimusic.gumroad.com"

CAMPAIGNS = [
    ("choseol_1218", ("choseol",)),
    ("fieldkit_first99", ("used-iphone", "field-kit", "iphone")),
    ("hangul_workbooks", ("learn-hangul", "kwave", "cou-", "-cou", "cozy-korea",
                          "hanok", "read-korea", "cats-dogs", "first-snow-winter",
                          "color")),
]


def campaign_for(url):
    path = url[len(HOST):].lower()
    for name, keys in CAMPAIGNS:
        for k in keys:
            if k in path:
                return name
    return "official_site"


def main():
    changed = {}
    total = 0
    for fn in sorted(os.listdir(ROOT)):
        if not fn.endswith(".html"):
            continue
        path = os.path.join(ROOT, fn)
        src = open(path, encoding="utf-8").read()
        stem = fn[:-5]

        def repl(m):
            url = m.group(1)
            if "utm_" in url:
                return m.group(0)
            sep = "&amp;" if "?" in url else "?"
            # 사이트의 기존 링크 표기와 맞춰 &는 &amp;로 쓴다(HTML 표준·브라우저 동일 동작).
            utm = "%sutm_source=official_site&amp;utm_medium=referral&amp;utm_campaign=%s&amp;utm_content=%s" % (
                sep, campaign_for(url), stem)
            new = 'href="%s%s"' % (url, utm)
            changed[campaign_for(url)] = changed.get(campaign_for(url), 0) + 1
            return new

        out = re.sub(r'href="(%s[^"]*)"' % re.escape(HOST), repl, src)
        if out != src:
            open(path, "w", encoding="utf-8").write(out)
            total += 1
    print("파일 수정: %d개 HTML" % total)
    for k in sorted(changed):
        print("  %-18s %d개 링크" % (k, changed[k]))
    print("총 링크: %d" % sum(changed.values()))


if __name__ == "__main__":
    main()
