#!/usr/bin/env bash
# Set up the fixit development environment on macOS and Linux.
# Usage: ./scripts/setup_dev.sh  (run it from anywhere, it finds the project root)

set -euo pipefail

# --- Move to the project root (the folder that contains this script) ---
cd "$(dirname "$0")/.."

echo
echo "=== fixit dev setup ==="
echo

# --- 1. Find Python 3.8 or newer ---
PYTHON=""
for candidate in python3 python; do
    if command -v "$candidate" >/dev/null 2>&1 &&
        "$candidate" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' >/dev/null 2>&1; then
        PYTHON="$candidate"
        break
    fi
done

if [ -z "$PYTHON" ]; then
    echo "[ERROR] Python 3.8 or newer was not found."
    echo "        Install it with your package manager, for example:"
    echo "          macOS:  brew install python"
    echo "          Ubuntu: sudo apt install python3 python3-venv"
    echo "        Then run this script again."
    exit 1
fi

echo "[1/4] Using $("$PYTHON" --version)"
echo

# --- 2. Create the virtual environment (skip it if it already exists) ---
VENV=".venv"
if [ -x "$VENV/bin/python" ]; then
    echo "[2/4] Reusing the virtual environment in $VENV."
else
    echo "[2/4] Creating the virtual environment in $VENV ..."
    "$PYTHON" -m venv "$VENV"
fi
echo

# --- 3. Install the project and its dev dependencies ---
echo '[3/4] Installing the project with pip install -e ".[dev]" ...'
"$VENV/bin/python" -m pip install -e ".[dev]"
echo

# --- 4. Run the test suite ---
echo "[4/4] Running the tests ..."
"$VENV/bin/python" -m pytest
echo

echo "All done! The virtual environment is in $VENV."
echo "To use it in this shell, run: source $VENV/bin/activate"
echo 'Then try: fixit wc "hello world"'
