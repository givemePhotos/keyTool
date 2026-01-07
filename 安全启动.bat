@echo off
chcp 65001 >nul
title 自动按键触发器 - 安全启动
color 0A

echo.
echo [自动按键触发器 v1.0]
echo 安全启动模式
echo.

cd /d "%~dp0"

echo 检查Python环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到Python
    echo 请先安装Python: https://www.python.org/downloads/
    pause
    exit /b 1
)
echo Python环境正常

echo.
echo 检查依赖库...
python -c "import keyboard" >nul 2>&1
if %errorlevel% neq 0 (
    echo 正在安装keyboard库...
    pip install keyboard
    if %errorlevel% neq 0 (
        echo 错误: 依赖安装失败
        pause
        exit /b 1
    )
)
echo 依赖库正常

echo.
echo 启动程序...
echo 注意: 程序需要管理员权限才能监听全局按键
echo 如果热键无效，请以管理员身份运行
echo.

set PYTHONIOENCODING=utf-8
python auto_key_trigger.py

if %errorlevel% neq 0 (
    echo.
    echo 程序异常退出
    echo 错误代码: %errorlevel%
    echo.
    echo 可能原因:
    echo   1. 权限不足 ^(需要管理员权限^)
    echo   2. 其他程序占用了热键
    echo   3. 系统兼容性问题
    echo.
)

echo.
echo 按任意键关闭窗口...
pause >nul
