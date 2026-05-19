# 📋 Приклади автозапуску

Ця папка містить приклади скриптів для автоматичного запуску бота на різних платформах.

## 🪟 Windows

### Варіант 1: Task Scheduler (рекомендовано)

**Автоматичне встановлення:**
```powershell
# Запусти PowerShell від імені адміністратора
cd examples
.\install_autostart_windows.ps1
```

**Ручне встановлення:**
1. Відкрий Task Scheduler (`taskschd.msc`)
2. Створи нове завдання
3. Тригер: При запуску системи
4. Дія: Запустити програму `pythonw.exe` з аргументом `run.py`
5. Налаштування: Дозволити запуск при живленні від батареї

**Керування:**
```powershell
# Запустити
Start-ScheduledTask -TaskName "TelegramBotAutostart"

# Зупинити
Stop-ScheduledTask -TaskName "TelegramBotAutostart"

# Перевірити статус
Get-ScheduledTask -TaskName "TelegramBot*"

# Видалити
Unregister-ScheduledTask -TaskName "TelegramBotAutostart" -Confirm:$false
```

### Варіант 2: Простий запуск

Подвійний клік на `start_bot_windows.bat` - бот запуститься у фоні.

---

## 🐧 Linux

### Варіант 1: systemd (рекомендовано)

1. Відредагуй `telegram-bot.service`:
   - Заміни `YOUR_USERNAME` на своє ім'я користувача
   - Заміни `/path/to/telegram-bot-tutorial` на повний шлях до проекту

2. Встанови сервіс:
```bash
sudo cp telegram-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot
```

3. Керування:
```bash
# Статус
sudo systemctl status telegram-bot

# Зупинити
sudo systemctl stop telegram-bot

# Перезапустити
sudo systemctl restart telegram-bot

# Логи
sudo journalctl -u telegram-bot -f
```

### Варіант 2: Простий скрипт

```bash
chmod +x start_bot_linux.sh
./start_bot_linux.sh
```

---

## 🔄 PM2 (Node.js Process Manager)

PM2 працює на Windows, Linux та macOS.

### Встановлення PM2:
```bash
npm install -g pm2
```

### Запуск:
```bash
cd telegram-bot-tutorial
pm2 start examples/ecosystem.config.js
```

### Керування:
```bash
# Статус
pm2 status

# Логи
pm2 logs telegram-bot

# Перезапуск
pm2 restart telegram-bot

# Зупинка
pm2 stop telegram-bot

# Автозапуск при старті системи
pm2 startup
pm2 save
```

---

## 🍎 macOS

### Варіант 1: launchd

Створи файл `~/Library/LaunchAgents/com.telegram.bot.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.telegram.bot</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/local/bin/python3</string>
        <string>/path/to/telegram-bot-tutorial/run.py</string>
    </array>
    <key>WorkingDirectory</key>
    <string>/path/to/telegram-bot-tutorial</string>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>StandardOutPath</key>
    <string>/path/to/telegram-bot-tutorial/logs/bot.log</string>
    <key>StandardErrorPath</key>
    <string>/path/to/telegram-bot-tutorial/logs/bot.log</string>
</dict>
</plist>
```

Завантаж сервіс:
```bash
launchctl load ~/Library/LaunchAgents/com.telegram.bot.plist
```

### Варіант 2: Простий скрипт

```bash
chmod +x start_bot_linux.sh
./start_bot_linux.sh
```

---

## 🐳 Docker (опціонально)

Якщо хочеш запускати в Docker, створи `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "run.py"]
```

Запуск:
```bash
docker build -t telegram-bot .
docker run -d --name telegram-bot --restart unless-stopped telegram-bot
```

---

## 📝 Примітки

- Переконайся що `.env` файл налаштований перед запуском
- Логи зберігаються в папці `logs/`
- Для зупинки бота використовуй відповідні команди для твоєї платформи
- При зміні конфігурації потрібно перезапустити бота
