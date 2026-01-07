@echo off
echo 正在修复中文显示问题...
echo.

REM 设置控制台代码页为UTF-8
chcp 65001

echo.
echo 控制台编码已设置为UTF-8
echo 现在您可以正常看到中文字符了
echo.

REM 设置环境变量
set PYTHONIOENCODING=utf-8
set PYTHONLEGACYWINDOWSSTDIO=utf-8

echo Python输出编码已设置为UTF-8
echo.

echo 修复完成！现在可以运行程序了。
echo.
echo 按任意键继续...
pause >nul

REM 启动主程序
python auto_key_trigger.py

pause
