#!/usr/bin/env bash
# Pembungkus tipis: satu logika di tools/install_skills.py.
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if [ "${1:-}" != "" ]; then
  exec python3 "$REPO_ROOT/tools/install_skills.py" --target "$1"
fi
exec python3 "$REPO_ROOT/tools/install_skills.py"
