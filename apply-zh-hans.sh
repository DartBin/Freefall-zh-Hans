#!/bin/sh
# Apply the Freefall Simplified Chinese patch to a Freefall checkout and build it.
#
#   ./apply-zh-hans.sh /path/to/freefall
#   SKIP_BUILD=1 ./apply-zh-hans.sh /path/to/freefall   # only apply the patch
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
PATCH="$HERE/freefall-zh-Hans.patch"
TARGET="${1:-}"
if [ -z "$TARGET" ] || [ ! -f "$TARGET/pyproject.toml" ] || ! grep -q 'name = "freefall"' "$TARGET/pyproject.toml"; then
  echo "usage: $0 /path/to/freefall" >&2
  exit 2
fi
TARGET="$(cd "$TARGET" && pwd)"
cd "$TARGET"
if git apply --reverse --check "$PATCH" >/dev/null 2>&1; then
  echo "汉化补丁已经应用过：$TARGET" >&2
else
  git apply --check "$PATCH"
  git apply "$PATCH"
  echo "已应用汉化补丁到 $TARGET"
fi
if [ "${SKIP_BUILD:-0}" = 1 ]; then
  echo "SKIP_BUILD=1：跳过 make app"
  exit 0
fi
echo "开始构建中文版 Freefall（make app）..."
make app
echo "完成：$TARGET/app/build/Freefall.app"
