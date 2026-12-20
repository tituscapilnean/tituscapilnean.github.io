#!/usr/bin/env bash
# Production build into public/, then the same site check pull requests run.
set -euo pipefail
cd "$(dirname "$0")/.."

rm -rf public
hugo
python3 tools/check_site.py public
