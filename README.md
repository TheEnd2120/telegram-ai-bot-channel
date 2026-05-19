# 🤖 Telegram Bot з AI генерацією контенту

Автоматизований Telegram бот для публікації контенту з підтримкою Google Gemini AI. Ідеально підходить для tech-каналів, новинних каналів та автоматизації контенту.

## ✨ Можливості

- 🤖 **AI генерація контенту** через Google Gemini 2.5 Flash
- 📅 **Автоматичний розклад** публікацій (налаштовується)
- 🎮 **Адмін-панель** через Telegram бота
- 😄 **Випадкові жарти** для розваги аудиторії
- 📊 **Статистика каналу** в реальному часі
- 🔄 **Автоперезапуск** при збоях
- 🌍 **Підтримка української мови**
- 📝 **Різні типи контенту**: новини, туторіали, поради, огляди інструментів

## 📋 Вимоги

- Python 3.8 або новіше
- Telegram Bot Token (отримай через [@BotFather](https://t.me/BotFather))
- Google Gemini API Key (безкоштовно на [AI Studio](https://aistudio.google.com/apikey))
- Telegram канал (де бот буде адміністратором)

## 🚀 Швидкий старт

### 1. Клонування репозиторію

```bash
git clone https://github.com/yourusername/telegram-bot-tutorial.git
cd telegram-bot-tutorial
```

### 2. Встановлення залежностей

```bash
pip install -r requirements.txt
```

### 3. Налаштування

#### 3.1. Створи Telegram ботів

1. Відкрий [@BotFather](https://t.me/BotFather) в Telegram
2. Створи **два боти**:
   - **Основний бот** (для публікацій в канал): `/newbot`
   - **Адмін-бот** (для керування): `/newbot`
3. Збережи токени обох ботів

#### 3.2. Налаштуй канал

1. Створи Telegram канал (якщо ще немає)
2. Додай **основного бота** як адміністратора каналу
3. Дай йому права на публікацію повідомлень
4. Отримай ID каналу:
   - Перешли будь-яке повідомлення з каналу в [@userinfobot](https://t.me/userinfobot)
   - Скопіюй ID (наприклад: `-1001234567890`)

#### 3.3. Отримай Gemini API ключ

1. Перейди на [Google AI Studio](https://aistudio.google.com/apikey)
2. Натисни "Get API Key"
3. Створи новий ключ або використай існуючий
4. Скопіюй ключ

#### 3.4. Налаштуй конфігурацію

**Створи `.env` файл:**

```bash
cp .env.example .env
```

**Відредагуй `.env`:**

```env
# Google Gemini API
GEMINI_API_KEY=твій_gemini_api_ключ

# Telegram Bot (основний канал)
TELEGRAM_BOT_TOKEN=токен_основного_бота
TELEGRAM_CHANNEL_ID=id_твого_каналу

# Admin Bot (для керування)
ADMIN_BOT_TOKEN=токен_адмін_бота
ADMIN_USER_ID=твій_telegram_user_id
```

**Відредагуй `config/config.json`:**

```json
{
  "channel": {
    "name": "Назва твого каналу",
    "username": "@твій_канал",
    "bot_token": "токен_основного_бота",
    "channel_id": "id_каналу"
  },
  "admin": {
    "bot_token": "токен_адмін_бота",
    "allowed_user_id": твій_user_id
  },
  "posting": {
    "times": ["09:00", "13:00", "17:00", "21:00"]
  }
}
```

> 💡 **Як дізнатися свій User ID?** Напиши [@userinfobot](https://t.me/userinfobot) в Telegram

### 4. Запуск

#### Тестовий запуск (одна публікація):

```bash
python run.py --test
```

#### Повний запуск (автоматичний режим):

```bash
python run.py
```

#### Запуск адмін-панелі:

```bash
python scripts/admin_panel.py
```

## 📁 Структура проекту

```
telegram-bot-tutorial/
├── config/
│   └── config.json          # Основна конфігурація
├── scripts/
│   ├── automation_gemini.py # Головний скрипт автоматизації
│   ├── admin_panel.py       # Адмін-панель
│   ├── telegram_bot.py      # Telegram API
│   ├── gemini_content.py    # Gemini AI генератор
│   ├── content_generator.py # Базовий генератор (без AI)
│   ├── comment_responder.py # Жарти та відповіді
│   └── image_generator.py   # Генератор зображень
├── examples/                # Приклади автозапуску
│   ├── ecosystem.config.js  # PM2 конфігурація
│   ├── telegram-bot.service # systemd сервіс
│   └── install_autostart_windows.ps1
├── posts/                   # Історія опублікованих постів
├── logs/                    # Логи роботи
├── .env.example             # Приклад змінних оточення
├── .gitignore
├── requirements.txt         # Python залежності
├── run.py                   # Точка входу
└── README.md
```

## 🎮 Команди адмін-бота

Напиши адмін-боту в Telegram:

- `/start` - Початок роботи, список команд
- `/post` - Опублікувати пост зараз
- `/preview` - Попередній перегляд наступного поста
- `/stats` - Статистика каналу (підписники, пости)
- `/status` - Статус системи
- `/schedule` - Переглянути розклад публікацій
- `/setschedule` - Змінити розклад (приклад: `/setschedule 09:00,13:00,17:00,21:00`)
- `/joke` - Опублікувати випадковий жарт
- `/help` - Довідка

## ⚙️ Налаштування

### Зміна розкладу публікацій

**Через адмін-бот:**
```
/setschedule 10:00,14:00,18:00,22:00
```

**Через config.json:**
```json
"posting": {
  "times": ["10:00", "14:00", "18:00", "22:00"],
  "timezone": "Europe/Kiev"
}
```

### Налаштування тем контенту

Відредагуй `config/config.json`:

```json
"content": {
  "topics": [
    "AI та машинне навчання",
    "Програмування та розробка",
    "Твоя тема 1",
    "Твоя тема 2"
  ],
  "post_types": ["news", "tutorial", "tips", "tools"],
  "language": "uk"
}
```

### Налаштування промптів для AI

Промпти для Gemini знаходяться в `scripts/gemini_content.py` в методі `generate_tech_post()`.

**Приклад налаштування промпту для новин:**

```python
"news": f"""Створи короткий пост для Telegram каналу про tech новини на тему: {topic}

Вимоги:
- Українською мовою
- 200-300 символів
- Цікавий та інформативний
- З емодзі
- Формат HTML для Telegram (використовуй <b> для жирного тексту)
- Додай релевантні хештеги

Структура:
🔥 <b>Заголовок</b>
Основний текст з фактами
💡 Інсайт або висновок
#хештеги

Генеруй ТІЛЬКИ текст поста, без додаткових пояснень.{date_context}"""
```

**Що можна змінити:**
- Довжину поста (200-300 символів)
- Стиль написання (формальний/неформальний)
- Структуру поста
- Вимоги до контенту
- Мову (змінити "Українською мовою" на іншу)

Детальніше про налаштування див. [CONFIGURATION.md](CONFIGURATION.md)

## 🔄 Автозапуск

### Windows (Task Scheduler)

```powershell
# Запусти PowerShell від імені адміністратора
cd examples
.\install_autostart_windows.ps1
```

### Linux (systemd)

```bash
sudo cp examples/telegram-bot.service /etc/systemd/system/
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot
```

### PM2 (всі платформи)

```bash
npm install -g pm2
pm2 start examples/ecosystem.config.js
pm2 save
pm2 startup
```

Детальніше див. [examples/README.md](examples/README.md)

## 📊 Моніторинг

### Логи

```bash
# Логи основного бота
tail -f logs/bot.log

# Логи адмін-панелі
tail -f logs/admin.log
```

### Статистика

Відправ `/stats` адмін-боту для перегляду:
- Кількість підписників
- Кількість постів за сьогодні
- Статус системи

## 🛠 Розширення функціоналу

### Додавання нових типів постів

1. Відкрий `scripts/gemini_content.py`
2. Додай новий промпт в словник `prompts`:

```python
"your_type": f"""Твій промпт тут..."""
```

3. Додай тип в `config/config.json`:

```json
"post_types": ["news", "tutorial", "tips", "tools", "your_type"]
```

### Додавання нових команд в адмін-бот

1. Відкрий `scripts/admin_panel.py`
2. Додай метод команди:

```python
def cmd_your_command(self, user_id: int) -> str:
    """Опис команди"""
    return "Відповідь боту"
```

3. Зареєструй команду:

```python
self.commands = {
    # ...
    '/yourcommand': self.cmd_your_command
}
```

## ❓ FAQ

**Q: Бот не публікує пости**
- Перевір що бот є адміністратором каналу
- Перевір токени в `.env` та `config.json`
- Перевір логи: `logs/bot.log`

**Q: AI не генерує контент**
- Перевір `GEMINI_API_KEY` в `.env`
- Перевір квоту API на [AI Studio](https://aistudio.google.com/)
- Бот автоматично використає шаблони якщо AI недоступний

**Q: Як змінити мову постів?**
- Відредагуй промпти в `scripts/gemini_content.py`
- Зміни "Українською мовою" на потрібну мову

**Q: Як додати зображення до постів?**
- Встанови `use_images: true` в `config.json`
- Налаштуй `image_frequency` (0.0-1.0)

**Q: Бот публікує не вчасно**
- Перевір часовий пояс в `config.json`
- Перевір системний час на сервері

## 🤝 Внесок

Contributions are welcome! Відкривай Issues та Pull Requests.

## 📄 Ліцензія

MIT License - використовуй вільно для своїх проектів.

## 🔗 Корисні посилання

- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Google Gemini API](https://ai.google.dev/)
- [Python Schedule](https://schedule.readthedocs.io/)
- [python-dotenv](https://github.com/theskumar/python-dotenv)

## 💡 Підтримка

Якщо проект був корисним:
- ⭐️ Постав зірку на GitHub
- 🐛 Повідом про баги через Issues
- 💬 Поділись з друзями

---

**Зроблено з ❤️ для автоматизації Telegram каналів**
