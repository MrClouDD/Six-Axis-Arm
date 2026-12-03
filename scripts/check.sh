#!/usr/bin/env bash
# The site check: build with the production baseurl, run the checker, then htmlproofer.
set -euo pipefail
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/share/gem/ruby/3.2.0/bin:$PATH"
python3 -m unittest discover -s tests -q
JEKYLL_ENV=production bundle exec jekyll build --quiet
python3 scripts/check_site.py . _site
bundle exec htmlproofer _site --disable-external --swap-urls '^/six-axis-arm:' --no-enforce-https
echo "check: all passed"
