@echo off
chcp 65001 >nul
echo 正在安装依赖...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo 依赖安装失败，请检查Python和pip是否正确安装
    pause
    exit /b 1
)

echo 依赖安装完成！
echo 正在启动程序...
set PYTHONIOENCODING=utf-8
python auto_key_trigger.py

pause
