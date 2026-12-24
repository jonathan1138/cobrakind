#!/bin/sh
# Dec 24 colour revamp, rebuilt from index.html at the commit before it (6ceff5d, or the commit given as $1):
set -e
cd "$(dirname "$0")/../.."
git show ${1:-6ceff5d}:index.html > index.html
python3 tools/theme/deadcss.py --apply
python3 tools/theme/overridden.py --apply
python3 tools/theme/tokens.py index.html
python3 tools/theme/winpatch.py tools/theme/fixes/t1.py | tail -1
python3 tools/theme/revamp_edits.py
python3 tools/theme/cleanup.py
python3 tools/theme/overridden.py --apply
python3 tools/theme/deadcss.py --apply | tail -1
python3 tools/theme/apply_standard.py
