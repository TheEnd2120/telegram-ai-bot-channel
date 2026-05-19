# 🚀 Швидкий старт

Цей файл допоможе тобі запустити бота за 5 хвилин!

## Крок 1: Встанови Python

Переконайся що встановлено Python 3.8 або новіше:

```bash
python --version
```

Якщо немає, завантаж з [python.org](https://www.python.org/downloads/)

## Крок 2: Встанови залежності

```bash
pip install -r requirements.txt
```

## Крок 3: Створи ботів

1. Відкрий [@BotFather](https://t.me/BotFather) в Telegram
2. Створи **2 боти** командою `/newbot`:
   - Основний бот (для публікацій)
   - Адмін-бот (для керування)
3. Збережи обидва токени

## Крок 4: Налаштуй канал

1. Створи Telegram канал
2. Додай основного бота як адміністратора
3. Дай права на публікацію
4. Отримай ID каналу через [@userinfobot](https://t.me/userinfobot)

## Крок 5: Отримай Gemini API ключ

1. Перейди на [aistudio.google.com/apikey](https://aistudio.google.com/apikey)
2. Створи API ключ (безкоштовно)
3. Скопіюй ключ

## Крок 6: Налаштуй .env

```bash
cp .env.example .env
```

Відредагуй `.env`:

```env
GEMINI_API_KEY=твій_ключ_тут
TELEGRAM_BOT_TOKEN=токен_основного_бота
TELEGRAM_CHANNEL_ID=-1001234567890
ADMIN_BOT_TOKEN=токен_адмін_бота
ADMIN_USER_ID=твій_user_id
```

## Крок 7: Налаштуй config.json

Відредагуй `config/config.json`:

```json
{
  "channel": {
    "name": "Твій канал",
    "username": "@твій_канал",
    "bot_token": "токен_основного_бота",
    "channel_id": "-1001234567890"
  },
  "admin": {
    "bot_token": "токен_адмін_бота",
    "allowed_user_id": твій_user_id
  }
}
```

## Крок 8: Тестовий запуск

```bash
python run.py --test
```

Якщо все ОК, побачиш пост в каналі!

## Крок 9: Запуск в продакшн

```bash
python run.py
```

Бот працює! Натисни Ctrl+C для зупинки.

## Крок 10: Запусти адмін-панель

В іншому терміналі:

```bash
python run_admin.py
```

Тепер напиши адмін-боту `/start` в Telegram!

---

## 🎉 Готово!

Тепер ти можеш:
- Керувати ботом через адмін-бот
- Змінювати розклад командою `/setschedule`
- Публікувати пости командою `/post`
- Переглядати статистику `/stats`

## 📚 Що далі?

- Прочитай [README.md](README.md) для детальної інформації
- Налаштуй промпти в [CONFIGURATION.md](CONFIGURATION.md)
- Додай автозапуск з папки `examples/`

## ❓ Проблеми?

1. Перевір логи: `logs/bot.log`
2. Перевір що бот є адміном каналу
3. Перевір токени в `.env`
4. Відкрий Issue на GitHub

**Успіхів! 🚀**
