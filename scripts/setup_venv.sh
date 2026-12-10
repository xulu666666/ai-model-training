#!/usr/bin/env bash
set -euo pipefail
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
TORCH_INDEX_URL="${TORCH_INDEX_URL:-https://download.pytorch.org/whl/cpu}"
python -m pip install torch --index-url "$TORCH_INDEX_URL"
python -m pip install -r requirements.txt
python -m pip install -e .
echo "Ready. Activate: source .venv/bin/activate"
