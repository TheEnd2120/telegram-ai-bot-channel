# Автозапуск Telegram Bot через Windows Task Scheduler
# Запускай цей скрипт від імені адміністратора

param(
    [string]$ProjectPath = (Get-Location).Path
)

Write-Host "🚀 Налаштування автозапуску Telegram Bot..." -ForegroundColor Cyan

# Перевірка прав адміністратора
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    Write-Host "❌ Запусти скрипт від імені адміністратора!" -ForegroundColor Red
    exit 1
}

# Шляхи до скриптів
$botScript = Join-Path $ProjectPath "run.py"
$adminScript = Join-Path $ProjectPath "scripts\admin_panel.py"

# Перевірка наявності Python
try {
    $pythonPath = (Get-Command pythonw).Source
    Write-Host "✅ Python знайдено: $pythonPath" -ForegroundColor Green
} catch {
    Write-Host "❌ Python не знайдено! Встанови Python 3.8+" -ForegroundColor Red
    exit 1
}

# Створення завдання для основного бота
$action1 = New-ScheduledTaskAction -Execute $pythonPath -Argument "`"$botScript`"" -WorkingDirectory $ProjectPath
$trigger1 = New-ScheduledTaskTrigger -AtStartup
$principal1 = New-ScheduledTaskPrincipal -UserId "$env:USERNAME" -LogonType S4U -RunLevel Highest
$settings1 = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1)

Register-ScheduledTask -TaskName "TelegramBotAutostart" -Action $action1 -Trigger $trigger1 -Principal $principal1 -Settings $settings1 -Force | Out-Null
Write-Host "✅ Завдання 'TelegramBotAutostart' створено" -ForegroundColor Green

# Створення завдання для адмін-панелі
$action2 = New-ScheduledTaskAction -Execute $pythonPath -Argument "`"$adminScript`"" -WorkingDirectory $ProjectPath
$trigger2 = New-ScheduledTaskTrigger -AtStartup
$principal2 = New-ScheduledTaskPrincipal -UserId "$env:USERNAME" -LogonType S4U -RunLevel Highest
$settings2 = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1)

Register-ScheduledTask -TaskName "TelegramAdminAutostart" -Action $action2 -Trigger $trigger2 -Principal $principal2 -Settings $settings2 -Force | Out-Null
Write-Host "✅ Завдання 'TelegramAdminAutostart' створено" -ForegroundColor Green

Write-Host "`n🎉 Автозапуск налаштовано!" -ForegroundColor Green
Write-Host "`nКоманди для керування:" -ForegroundColor Yellow
Write-Host "  Запустити зараз:  Start-ScheduledTask -TaskName 'TelegramBotAutostart'"
Write-Host "  Зупинити:         Stop-ScheduledTask -TaskName 'TelegramBotAutostart'"
Write-Host "  Перевірити:       Get-ScheduledTask -TaskName 'TelegramBot*'"
Write-Host "  Видалити:         Unregister-ScheduledTask -TaskName 'TelegramBotAutostart' -Confirm:`$false"
