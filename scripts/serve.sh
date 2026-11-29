#!/usr/bin/env sh
# Serve Deezi GTA Secret Mapz locally. Works on Linux, Chromebook (Crostini), macOS and Android (Termux).
# Usage: sh scripts/serve.sh [port]
PORT="${1:-8080}"
cd "$(dirname "$0")/.." || exit 1
[ -f data/index.json ] || { echo "data/index.json missing. Run: python3 tools/build.py"; exit 1; }
if command -v python3 >/dev/null 2>&1; then PY=python3
elif command -v python >/dev/null 2>&1; then PY=python
else PY=""; fi
echo "Deezi GTA Secret Mapz -> http://localhost:$PORT  (Ctrl+C to stop)"
if [ -n "$PY" ]; then exec "$PY" -m http.server "$PORT" --bind 127.0.0.1; fi
if command -v npx >/dev/null 2>&1; then exec npx --yes http-server -p "$PORT" -a 127.0.0.1 -c-1 .; fi
if command -v busybox >/dev/null 2>&1; then exec busybox httpd -f -p "127.0.0.1:$PORT"; fi
echo "No web server found. Install one:"
echo "  Termux:            pkg install python"
echo "  Debian/Ubuntu/ChromeOS Linux: sudo apt install python3"
exit 1
