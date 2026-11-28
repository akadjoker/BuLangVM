#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../../docs/html"
python3 -m http.server 8080
