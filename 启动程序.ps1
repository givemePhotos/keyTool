# PowerShell启动脚本
param()

# 设置控制台编码
chcp 65001 | Out-Null
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding = [System.Text.Encoding]::UTF8

# 设置环境变量
$env:PYTHONIOENCODING = 'utf-8'
$env:PYTHONLEGACYWINDOWSSTDIO = 'utf-8'

Write-Host "🚀 自动按键触发器启动脚本" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# 检查Python
Write-Host "🔍 检查Python环境..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Python环境正常: $pythonVersion" -ForegroundColor Green
    } else {
        throw "Python未安装"
    }
} catch {
    Write-Host "❌ 未找到Python，请先安装Python" -ForegroundColor Red
    Write-Host "下载地址：https://www.python.org/downloads/" -ForegroundColor Yellow
    Read-Host "按Enter键退出"
    exit 1
}

# 检查依赖
Write-Host "🔍 检查依赖库..." -ForegroundColor Yellow
try {
    python -c "import keyboard" 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ keyboard库已安装" -ForegroundColor Green
    } else {
        Write-Host "📦 正在安装keyboard库..." -ForegroundColor Yellow
        pip install keyboard
        if ($LASTEXITCODE -ne 0) {
            throw "依赖安装失败"
        }
        Write-Host "✅ 依赖安装完成" -ForegroundColor Green
    }
} catch {
    Write-Host "❌ 依赖安装失败" -ForegroundColor Red
    Read-Host "按Enter键退出"
    exit 1
}

Write-Host ""
Write-Host "🚀 启动程序..." -ForegroundColor Green
Write-Host "⚠️  注意：程序需要管理员权限才能监听全局按键" -ForegroundColor Yellow
Write-Host "💡 如果程序无法正常工作，请以管理员身份运行PowerShell" -ForegroundColor Cyan
Write-Host ""

# 启动主程序
try {
    python auto_key_trigger.py
} catch {
    Write-Host ""
    Write-Host "❌ 程序异常退出" -ForegroundColor Red
    Write-Host "可能原因：" -ForegroundColor Yellow
    Write-Host "  1. 权限不足（需要管理员权限）" -ForegroundColor White
    Write-Host "  2. 其他程序占用了热键" -ForegroundColor White  
    Write-Host "  3. 系统兼容性问题" -ForegroundColor White
    Write-Host ""
}

Write-Host ""
Read-Host "按Enter键关闭窗口"
