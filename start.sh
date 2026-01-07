#!/bin/bash
# 自动按键触发器 v2.0 - Linux/MacOS 启动脚本

echo ""
echo "============================================"
echo "     自动按键触发器 v2.0 - 键盘 & 鼠标"
echo "============================================"
echo ""

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# 检查Python
echo "🔍 检查Python环境..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ 未找到Python，请先安装Python 3"
    echo "   Ubuntu/Debian: sudo apt install python3 python3-pip"
    echo "   MacOS: brew install python3"
    exit 1
fi

echo "✅ Python环境正常: $($PYTHON_CMD --version)"

# 检查依赖
echo ""
echo "🔍 检查依赖库..."

check_module() {
    $PYTHON_CMD -c "import $1" 2>/dev/null
    return $?
}

MISSING_DEPS=""

if ! check_module "keyboard"; then
    MISSING_DEPS="$MISSING_DEPS keyboard"
fi

if ! check_module "pynput"; then
    MISSING_DEPS="$MISSING_DEPS pynput"
fi

if [ -n "$MISSING_DEPS" ]; then
    echo "📦 正在安装缺失的依赖:$MISSING_DEPS"
    $PYTHON_CMD -m pip install $MISSING_DEPS
    if [ $? -ne 0 ]; then
        echo "❌ 依赖安装失败"
        echo "请尝试: sudo pip3 install$MISSING_DEPS"
        exit 1
    fi
fi

echo "✅ 依赖库正常"

# 检查权限
echo ""
echo "🔍 检查权限..."

if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    # Linux
    if [ "$EUID" -ne 0 ]; then
        echo "⚠️  Linux系统需要root权限来监听全局按键"
        echo "   请使用: sudo $0"
        echo ""
        echo "或者将用户添加到input组:"
        echo "   sudo usermod -a -G input \$USER"
        echo "   (需要重新登录生效)"
        echo ""
        read -p "是否尝试以当前权限运行？[y/N] " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 1
        fi
    fi
elif [[ "$OSTYPE" == "darwin"* ]]; then
    # MacOS
    echo "⚠️  MacOS系统需要授予辅助功能权限"
    echo "   请在 系统偏好设置 -> 安全性与隐私 -> 隐私 -> 辅助功能"
    echo "   中添加终端应用程序"
fi

# 启动程序
echo ""
echo "🚀 启动程序..."
echo ""

$PYTHON_CMD auto_key_trigger.py

echo ""
echo "按Enter键退出..."
read
