#!/usr/bin/env bash
set -euo pipefail

ROOT="${1:-.}"
LEARN_DIR="$ROOT/.learnings"

mkdir -p "$LEARN_DIR/review-history"

touch \
  "$LEARN_DIR/inbox.md" \
  "$LEARN_DIR/errors.md" \
  "$LEARN_DIR/preferences.md" \
  "$LEARN_DIR/decisions.md" \
  "$LEARN_DIR/working-state.md" \
  "$LEARN_DIR/review-candidates.md"

echo "Initialized learning workspace at: $LEARN_DIR"
