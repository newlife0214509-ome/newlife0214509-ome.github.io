#!/usr/bin/env bash
# 배포 주소(도메인)를 바꿉니다. 예: ./set-domain.sh https://fixu-cheonan.pages.dev
set -euo pipefail
NEW="${1:-}"
if [ -z "$NEW" ]; then
  echo "사용법: ./set-domain.sh https://실제-주소   (끝의 / 는 없어도 됩니다)" >&2
  exit 1
fi
NEW="${NEW%/}"
OLD="https://newlife0214509-ome.github.io"
cd "$(dirname "$0")"

python3 - "$OLD" "$NEW" <<'PY'
import os, sys
old, new = sys.argv[1], sys.argv[2]
exts = ('.html', '.txt', '.xml', '.py', '.webmanifest')
changed = 0
for root, _, files in os.walk('.'):
    for f in files:
        if f.endswith(exts):
            p = os.path.join(root, f)
            s = open(p, encoding='utf-8').read()
            if old in s:
                open(p, 'w', encoding='utf-8').write(s.replace(old, new))
                changed += 1
print(f"{changed}개 파일의 주소를 {old} → {new} 로 바꿨습니다.")
PY
echo "확인: grep -rl '$OLD' . || echo '남은 옛 주소 없음'"
