# 安裝 Windows 工作排程：每天自動跑 DailyPaperCut（預設 07:30 台北時間＝本機時間）
# 用法（系統管理員 PowerShell 較穩）：
#   cd DailyPaperCut
#   .\install_daily_task.ps1
#   .\install_daily_task.ps1 -Time "08:00"
#   .\install_daily_task.ps1 -Unregister

param(
    [string]$TaskName = "MingxuDailyPaperCut",
    [string]$Time = "07:30",
    [switch]$Unregister
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Bat = Join-Path $Root "run_daily_auto.bat"

if ($Unregister) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false -ErrorAction SilentlyContinue
    Write-Host "已移除排程：$TaskName"
    exit 0
}

if (-not (Test-Path $Bat)) {
    throw "找不到 $Bat"
}

Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false -ErrorAction SilentlyContinue

$action = New-ScheduledTaskAction -Execute $Bat -WorkingDirectory $Root
$trigger = New-ScheduledTaskTrigger -Daily -At $Time
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

Register-ScheduledTask `
    -TaskName $TaskName `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Principal $principal `
    -Description "名序 DailyPaperCut：檢查未來7天缺口並預產；今天發 YouTube／官網" `
    -Force | Out-Null

Write-Host "已建立排程：$TaskName"
Write-Host "  每天 $Time 執行：$Bat"
Write-Host "  日誌目錄：$Root\logs"
Write-Host "  立刻試跑：schtasks /Run /TN $TaskName"
Write-Host "  移除排程：.\install_daily_task.ps1 -Unregister"
