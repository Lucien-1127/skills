#!/usr/bin/env bash
# opencodeskill 安裝腳本：把 skills 複製到 OpenCode 的 skills 目錄。
set -euo pipefail

SRC_DIR="$(cd "$(dirname "$0")" && pwd)"
DEST="${HOME}/.config/opencode/skills"
mkdir -p "$DEST"

skills=(agy-adb-bridge artex-blue-team compose-preview device-hub github review-helper skill-testing systematic-debugging test-driven-development writer-compiler zhiyan-legal)

echo "安裝 opencodeskill 到 $DEST"
for s in "${skills[@]}"; do
  if [ -d "$SRC_DIR/$s" ]; then
    rm -rf "$DEST/$s"
    cp -r "$SRC_DIR/$s" "$DEST/$s"
    echo "  ✓ $s"
  else
    echo "  - 略過 $s（目錄不存在）"
  fi
done
echo "完成：共 ${#skills[@]} 個 skills"
