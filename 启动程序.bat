@echo off
chcp 65001 >nul
title 自动按键触发器
color 0A
echo.
echo ========================================
echo           自动按键触发器 v1.0          
echo ========================================
echo.
echo 正在启动程序...
echo.

cd /d "%~dp0"

if not exist "auto_key_trigger.py" (
    echo ❌ 找不到 auto_key_trigger.py 文件
    echo 请确保所有文件都在同一目录下
    pause
    exit /b 1
)

echo 🔍 检查Python环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 未找到Python，请先安装Python
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python环境正常
echo.
echo 🔍 检查依赖库...
python -c "import keyboard" >nul 2>&1
if %errorlevel% neq 0 (
    echo 📦 正在安装keyboard库...
    pip install keyboard
    if %errorlevel% neq 0 (
        echo ❌ 依赖安装失败
        pause
        exit /b 1
    )
)

echo ✅ 依赖库正常
echo.
echo 🚀 启动程序...
echo.
echo ⚠️  请注意：程序需要管理员权限才能监听全局按键
echo 💡 如果程序无法正常工作，请右键"以管理员身份运行"
echo.

set PYTHONIOENCODING=utf-8
python auto_key_trigger.py

if %errorlevel% neq 0 (
    echo.
    echo ❌ 程序异常退出
    echo 可能原因：
    echo   1. 权限不足（需要管理员权限）
    echo   2. 其他程序占用了热键
    echo   3. 系统兼容性问题
    echo.
)

echo.
echo 按任意键关闭窗口...
pause >nul
