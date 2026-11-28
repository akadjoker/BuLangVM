#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT_DIR"

if [ ! -d .venv-docs ]; then
  python3 -m venv .venv-docs
fi

.venv-docs/bin/pip install -q -r docs/requirements.txt

.venv-docs/bin/sphinx-build -b html docs/source docs/html/reference

echo "\nBuilt full docs at: docs/html/reference/index.html"
