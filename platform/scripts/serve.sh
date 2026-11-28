#!/usr/bin/env bash
# Serve the course root so /platform/ and /Homeworks/ share one origin
# (needed for Further-reading chips that open the HW1 theory guide).
set -euo pipefail
PLATFORM="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="$(cd "$PLATFORM/.." && pwd)"
PORT="${1:-8765}"
cd "$ROOT"
echo "MLT deck  → http://127.0.0.1:${PORT}/platform/"
echo "HW1 guide → http://127.0.0.1:${PORT}/Homeworks/HW1/study/hw1-theory-guide.html"
echo "Stop with Ctrl-C"
exec python3 -m http.server "$PORT" --bind 127.0.0.1
