#!/usr/bin/env bash
# Zero-token local skill lookup wrapper
set -euo pipefail
if [ $# -eq 0 ]; then
  echo "Usage: skill-find <query>"
  exit 2
fi
npx -y skills find "$*" 2>&1 | sed -r "s/\x1B\[[0-9;]*[A-Za-z]//g"
