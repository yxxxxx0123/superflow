# Superflow 一键安装脚本 (Windows PowerShell)
# 用法: irm https://raw.githubusercontent.com/yxxxxx0123/superflow/main/install.ps1 | iex

$ErrorActionPreference = "Stop"

Write-Host ""
Write-Host "  Superflow Installer" -ForegroundColor Cyan
Write-Host "  ===================" -ForegroundColor Cyan
Write-Host ""

# 1. 检查 Python
try {
    $pyVersion = python --version 2>&1
    Write-Host "  [OK] $pyVersion" -ForegroundColor Green
} catch {
    Write-Host "  [ERROR] 未检测到 Python，请先安装 Python >= 3.9" -ForegroundColor Red
    Write-Host "  下载地址: https://www.python.org/downloads/" -ForegroundColor Yellow
    exit 1
}

# 2. 安装 pipx（如果没有）
Write-Host ""
$pipxExists = Get-Command pipx -ErrorAction SilentlyContinue
if (-not $pipxExists) {
    Write-Host "  正在安装 pipx..." -ForegroundColor Yellow
    pip install pipx 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "  [ERROR] pipx 安装失败" -ForegroundColor Red
        exit 1
    }
    python -m pipx ensurepath 2>&1 | Out-Null
    # 刷新当前会话的 PATH
    $env:PATH = [Environment]::GetEnvironmentVariable("PATH", "Machine") + ";" + [Environment]::GetEnvironmentVariable("PATH", "User")
    Write-Host "  [OK] pipx 安装成功" -ForegroundColor Green
} else {
    Write-Host "  [OK] pipx 已安装" -ForegroundColor Green
}

# 3. 安装 superflow
Write-Host ""
Write-Host "  正在安装 superflow..." -ForegroundColor Yellow
pipx install superflow 2>&1 | Out-Null

if ($LASTEXITCODE -ne 0) {
    # 若已安装则升级
    pipx upgrade superflow 2>&1 | Out-Null
}

Write-Host "  [OK] superflow 安装成功!" -ForegroundColor Green

Write-Host ""
Write-Host "  快速开始:" -ForegroundColor Cyan
Write-Host "    cd your-project" -ForegroundColor White
Write-Host "    superflow init" -ForegroundColor White
Write-Host ""
