#!/bin/bash
# 配置编辑器 - Linux/MacOS 启动脚本

echo ""
echo "============================================"
echo "         配置编辑器 v2.0"
echo "============================================"
echo ""

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# 检查Python
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ 未找到Python，请先安装Python 3"
    exit 1
fi

echo "🔍 检查Tkinter..."

# 检查tkinter
$PYTHON_CMD -c "import tkinter" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ 未找到Tkinter"
    echo ""
    echo "请安装Tkinter:"
    echo "   Ubuntu/Debian: sudo apt install python3-tk"
    echo "   Fedora: sudo dnf install python3-tkinter"
    echo "   MacOS: brew install python-tk"
    exit 1
fi

echo "✅ Tkinter已安装"
echo ""
echo "🚀 启动配置编辑器..."
echo ""

$PYTHON_CMD config_editor.py
