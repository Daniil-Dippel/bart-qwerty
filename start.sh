#!/usr/bin/env sh
cd -- "$(dirname -- "$0")" || exit 1
if command -v node >/dev/null 2>&1; then exec node start.cjs; fi
if command -v python3 >/dev/null 2>&1; then exec python3 start.py; fi
printf '%s\n' 'Please install Node.js or Python 3, or open index.html directly.'
