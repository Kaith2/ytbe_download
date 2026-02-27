#!/bin/zsh
# setup.sh — one-time setup + run for the YouTube downloader
# Usage:  chmod +x setup.sh && ./setup.sh

set -e  # stop on any error

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR="$SCRIPT_DIR/.venv"

# ── 1. Create virtual environment (only if it doesn't exist yet) ──────────────
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
    echo "Virtual environment created at $VENV_DIR"
else
    echo "Virtual environment already exists, skipping creation."
fi

# ── 2. Activate the venv ──────────────────────────────────────────────────────
source "$VENV_DIR/bin/activate"

# ── 3. Install / upgrade dependencies ─────────────────────────────────────────
echo "Installing dependencies..."
pip install --quiet --upgrade pip
pip install --quiet -r "$SCRIPT_DIR/requirements.txt"
echo "Dependencies installed."

# ── 4. Run the downloader ─────────────────────────────────────────────────────
echo ""
echo "Running downloader... (edit download.py to change the URL)"
python "$SCRIPT_DIR/download.py"
