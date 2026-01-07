@echo off
chcp 65001 >nul
title 配置编辑器
color 0B
echo.
echo ========================================
echo           配置编辑器 v1.0              
echo ========================================
echo.
echo 正在启动配置编辑器...
echo.

cd /d "%~dp0"

if not exist "config_editor.py" (
    echo ❌ 找不到 config_editor.py 文件
    pause
    exit /b 1
)

echo 🔍 检查Python环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 未找到Python，请先安装Python
    pause
    exit /b 1
)

echo ✅ Python环境正常
echo.
echo 🚀 启动配置编辑器...
echo.

set PYTHONIOENCODING=utf-8
python config_editor.py

if %errorlevel% neq 0 (
    echo.
    echo ❌ 配置编辑器异常退出
    echo.
)

echo.
echo 按任意键关闭窗口...
pause >nul
