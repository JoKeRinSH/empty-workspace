#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

git config --local filter.onboardfmt.clean "bash \"$repo_root/scripts/onboardfmt.sh\""
git config --local filter.onboardfmt.smudge cat

echo "Repository formatter registered."
