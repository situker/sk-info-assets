#!/bin/bash
# ─────────────────────────────────────────────
# 作者:司徒K  |  版本:V3.0  |  www.situking.com
# 把 sk-info-assets/ 打包成 .skill 文件(本质是一个 zip)
# ─────────────────────────────────────────────
#
# 用法:
#   bash package.sh
# 产物:
#   ./sk-info-assets.skill  ← 可上传到 Claude.ai 或分发

set -euo pipefail

SKILL_DIR="sk-info-assets"
OUTPUT="${SKILL_DIR}.skill"

# 跳到脚本所在目录,确保相对路径正确
cd "$(dirname "$0")"

if [ ! -d "$SKILL_DIR" ]; then
    echo "❌ Error: $SKILL_DIR/ 目录不存在(应在仓库根目录运行此脚本)"
    exit 1
fi

if [ ! -f "$SKILL_DIR/SKILL.md" ]; then
    echo "❌ Error: $SKILL_DIR/SKILL.md 不存在,目录结构异常"
    exit 1
fi

# 清理旧产物
rm -f "$OUTPUT"

# 打包(排除常见垃圾文件)
echo "📦 Packaging $SKILL_DIR/ ..."
zip -r "$OUTPUT" "$SKILL_DIR" \
    -x "*.pyc" \
    -x "*/__pycache__/*" \
    -x "*/.DS_Store" \
    -x "*/Thumbs.db" \
    > /dev/null

# 报告
SIZE=$(du -h "$OUTPUT" | awk '{print $1}')
COUNT=$(unzip -l "$OUTPUT" | tail -1 | awk '{print $2}')

echo ""
echo "✅ Packaged successfully"
echo "   📁 file:  $(pwd)/$OUTPUT"
echo "   💾 size:  $SIZE"
echo "   📄 files: $COUNT"
echo ""
echo "下一步:"
echo "  • Claude.ai → 设置 → Skills → 上传 $OUTPUT"
echo "  • Claude Code → 解压到 ~/.claude/skills/"
echo "  • 分发给他人 → 直接发送 $OUTPUT 文件"
