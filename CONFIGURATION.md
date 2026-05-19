# ⚙️ Детальна конфігурація Telegram Bot

Цей документ пояснює всі налаштування бота та як їх змінювати.

## 📋 Зміст

- [Файл .env](#файл-env)
- [Файл config.json](#файл-configjson)
- [Налаштування промптів AI](#налаштування-промптів-ai)
- [Розклад публікацій](#розклад-публікацій)
- [Теми та типи контенту](#теми-та-типи-контенту)
- [Зображення](#зображення)
- [Монетизація](#монетизація)

---

## 📄 Файл .env

Файл `.env` містить секретні ключі та токени. **Ніколи не коммить його в Git!**

### Структура .env

```env
# Google Gemini API
GEMINI_API_KEY=your_gemini_api_key_here

# Telegram Bot (основний канал)
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHANNEL_ID=your_channel_id_here

# Admin Bot (для керування)
ADMIN_BOT_TOKEN=your_admin_bot_token_here
ADMIN_USER_ID=your_telegram_user_id_here
```

### Де отримати ключі?

#### 1. GEMINI_API_KEY

1. Перейди на [Google AI Studio](https://aistudio.google.com/apikey)
2. Увійди через Google акаунт
3. Натисни "Get API Key" або "Create API Key"
4. Скопіюй ключ (формат: `AIzaSy...`)

**Безкоштовні ліміти:**
- 15 запитів на хвилину
- 1500 запитів на день
- Достатньо для більшості каналів

#### 2. TELEGRAM_BOT_TOKEN

1. Відкрий [@BotFather](https://t.me/BotFather) в Telegram
2. Відправ `/newbot`
3. Введи назву бота (наприклад: "My Channel Bot")
4. Введи username бота (має закінчуватись на `bot`, наприклад: `my_channel_bot`)
5. Скопіюй токен (формат: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`)

#### 3. TELEGRAM_CHANNEL_ID

**Варіант 1: Через @userinfobot**
1. Перешли будь-яке повідомлення з каналу в [@userinfobot](https://t.me/userinfobot)
2. Бот покаже ID каналу (формат: `-1001234567890`)

**Варіант 2: Через @getidsbot**
1. Додай [@getidsbot](https://t.me/getidsbot) в канал як адміністратора
2. Бот надішле ID каналу
3. Видали бота з каналу

**Варіант 3: Вручну**
1. Відкрий канал в web-версії Telegram
2. URL буде виглядати як `https://web.telegram.org/k/#-1234567890`
3. ID каналу: `-1234567890`

#### 4. ADMIN_BOT_TOKEN

Створи другого бота через [@BotFather](https://t.me/BotFather) (аналогічно до п.2)

#### 5. ADMIN_USER_ID

1. Напиши [@userinfobot](https://t.me/userinfobot) в Telegram
2. Бот покаже твій User ID (формат: `123456789`)

---

## 📄 Файл config.json

Основний конфігураційний файл. Знаходиться в `config/config.json`.

### Повна структура з поясненнями

```json
{
  "channel": {
    "name": "Назва твого каналу",
    "username": "@твій_канал",
    "bot_token": "токен_з_.env_або_тут",
    "channel_id": "id_каналу"
  },
  "admin": {
    "bot_token": "токен_адмін_бота",
    "allowed_user_id": 123456789
  },
  "posting": {
    "frequency": "multiple_daily",
    "times": ["09:00", "13:00", "17:00", "21:00"],
    "timezone": "Europe/Kiev"
  },
  "content": {
    "topics": [
      "AI та машинне навчання",
      "Програмування та розробка"
    ],
    "post_types": ["news", "tutorial", "tips", "tools", "memes"],
    "language": "uk",
    "use_images": false,
    "image_frequency": 0.6
  },
  "ai": {
    "provider": "gemini",
    "model": "gemini-2.5-flash",
    "fallback_to_templates": true
  },
  "monetization": {
    "enabled": false,
    "methods": ["ads", "affiliate", "paid_posts", "donations"]
  }
}
```

### Секція: channel

| Параметр | Тип | Опис |
|----------|-----|------|
| `name` | string | Назва каналу (для логів) |
| `username` | string | Username каналу (з @) |
| `bot_token` | string | Токен основного бота |
| `channel_id` | string | ID каналу (з мінусом) |

### Секція: admin

| Параметр | Тип | Опис |
|----------|-----|------|
| `bot_token` | string | Токен адмін-бота |
| `allowed_user_id` | number | Твій Telegram User ID |

**Важливо:** Тільки користувач з цим ID зможе керувати ботом!

### Секція: posting

| Параметр | Тип | Опис | Приклад |
|----------|-----|------|---------|
| `frequency` | string | Частота публікацій | `"multiple_daily"` |
| `times` | array | Час публікацій (24-год формат) | `["09:00", "13:00"]` |
| `timezone` | string | Часовий пояс | `"Europe/Kiev"` |

**Доступні часові пояси:**
- `Europe/Kiev` - Київ
- `Europe/London` - Лондон
- `America/New_York` - Нью-Йорк
- `Asia/Tokyo` - Токіо
- Повний список: [timezones](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones)

### Секція: content

| Параметр | Тип | Опис | Значення |
|----------|-----|------|----------|
| `topics` | array | Теми для постів | Список тем |
| `post_types` | array | Типи постів | `news`, `tutorial`, `tips`, `tools`, `memes` |
| `language` | string | Мова контенту | `uk`, `en`, `ru` |
| `use_images` | boolean | Додавати зображення | `true`/`false` |
| `image_frequency` | number | Частота зображень (0.0-1.0) | `0.6` = 60% постів |

**Типи постів:**
- `news` - Новини та актуальні події
- `tutorial` - Навчальні матеріали з прикладами коду
- `tips` - Короткі поради та лайфхаки
- `tools` - Огляди інструментів та сервісів
- `memes` - Легкий контент (використовує шаблон news)

### Секція: ai

| Параметр | Тип | Опис | Значення |
|----------|-----|------|----------|
| `provider` | string | AI провайдер | `gemini` |
| `model` | string | Модель AI | `gemini-2.5-flash` |
| `fallback_to_templates` | boolean | Використовувати шаблони при збої AI | `true`/`false` |

**Доступні моделі Gemini:**
- `gemini-2.5-flash` - Швидка, безкоштовна (рекомендовано)
- `gemini-2.0-flash` - Попередня версія
- `gemini-1.5-pro` - Більш потужна (платна)

### Секція: monetization

| Параметр | Тип | Опис |
|----------|-----|------|
| `enabled` | boolean | Увімкнути монетизацію |
| `methods` | array | Методи монетизації |

**Методи монетизації:**
- `ads` - Рекламні пости
- `affiliate` - Партнерські посилання
- `paid_posts` - Платні публікації
- `donations` - Донати

---

## 🤖 Налаштування промптів AI

Промпти знаходяться в файлі `scripts/gemini_content.py` в методі `generate_tech_post()`.

### Структура промпту

```python
prompts = {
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
}
```

### Що можна налаштувати?

#### 1. Довжина поста

```python
# Короткі пости (Twitter-style)
"- 100-150 символів"

# Середні пости (рекомендовано)
"- 200-300 символів"

# Довгі пости (детальні)
"- 400-600 символів"
```

#### 2. Стиль написання

```python
# Формальний стиль
"- Професійний тон
- Без сленгу
- Офіційна термінологія"

# Неформальний стиль (рекомендовано)
"- Дружній тон
- Можна використовувати сленг
- Розмовний стиль"

# Технічний стиль
"- Технічні терміни
- Для досвідчених розробників
- З прикладами коду"
```

#### 3. Мова контенту

```python
# Українська
"- Українською мовою"

# Англійська
"- In English language"

# Російська
"- На русском языке"

# Мікс мов
"- Українською мовою, технічні терміни англійською"
```

#### 4. Структура поста

```python
# Мінімалістична
"Структура:
🔥 Заголовок
Короткий опис
#хештег"

# Детальна (рекомендовано)
"Структура:
🔥 <b>Заголовок</b>
Основний текст з фактами
💡 Інсайт або висновок
#хештеги"

# З прикладом коду
"Структура:
📚 <b>Заголовок</b>
Пояснення
<code>код тут</code>
💡 Висновок"
```

#### 5. Емодзі

```python
# Багато емодзі (для молодої аудиторії)
"- З емодзі (використовуй 5-7 емодзі)"

# Помірно емодзі (рекомендовано)
"- З емодзі (2-3 емодзі)"

# Без емодзі (для серйозних каналів)
"- Без емодзі"
```

### Приклад: Налаштування для англомовного каналу

```python
"news": f"""Create a short post for Telegram channel about tech news on topic: {topic}

Requirements:
- In English language
- 150-200 characters
- Engaging and informative
- Use emojis (2-3)
- HTML format for Telegram (use <b> for bold)
- Add relevant hashtags

Structure:
🔥 <b>Headline</b>
Main content with facts
💡 Key insight
#hashtags

Generate ONLY the post text, no additional explanations.{date_context}"""
```

### Приклад: Налаштування для бізнес-каналу

```python
"news": f"""Створи пост для бізнес-каналу про {topic}

Вимоги:
- Українською мовою
- 250-350 символів
- Професійний тон
- Мінімум емодзі (1-2)
- Фокус на практичній цінності
- HTML формат

Структура:
<b>Заголовок</b>

Основний текст з конкретними фактами та цифрами

Практичний висновок або рекомендація

#бізнес #технології

Генеруй ТІЛЬКИ текст поста.{date_context}"""
```

---

## 📅 Розклад публікацій

### Зміна через адмін-бот (рекомендовано)

```
/setschedule 10:00,14:00,18:00,22:00
```

Після зміни **перезапусти бота** щоб зміни набули чинності.

### Зміна через config.json

```json
"posting": {
  "times": ["10:00", "14:00", "18:00", "22:00"]
}
```

### Популярні розклади

**4 рази на день (рекомендовано):**
```json
"times": ["09:00", "13:00", "17:00", "21:00"]
```

**3 рази на день:**
```json
"times": ["10:00", "15:00", "20:00"]
```

**2 рази на день:**
```json
"times": ["09:00", "18:00"]
```

**Кожні 3 години:**
```json
"times": ["09:00", "12:00", "15:00", "18:00", "21:00"]
```

**Тільки робочі години:**
```json
"times": ["09:00", "12:00", "15:00", "18:00"]
```

### Випадкові жарти

Бот автоматично публікує жарти **кожну годину з 10% шансом**.

Щоб змінити частоту, відредагуй `scripts/comment_responder.py`:

```python
def should_post_joke(self) -> bool:
    """Чи варто запостити жарт?"""
    return random.random() < 0.1  # Зміни 0.1 на 0.2 для 20% шансу
```

---

## 📝 Теми та типи контенту

### Додавання нових тем

Відредагуй `config/config.json`:

```json
"topics": [
  "AI та машинне навчання",
  "Програмування та розробка",
  "Твоя нова тема 1",
  "Твоя нова тема 2",
  "Ще одна тема"
]
```

**Поради:**
- Використовуй конкретні теми (не "Технології", а "AI та машинне навчання")
- 5-10 тем оптимально
- Теми мають бути релевантні твоїй аудиторії

### Додавання нових типів постів

1. Додай тип в `config.json`:

```json
"post_types": ["news", "tutorial", "tips", "tools", "review"]
```

2. Додай промпт в `scripts/gemini_content.py`:

```python
"review": f"""Створи огляд продукту на тему: {topic}

Вимоги:
- Українською мовою
- 300-400 символів
- Плюси та мінуси
- Рейтинг (з 5)

Структура:
⭐️ <b>Огляд: [назва]</b>

✅ Плюси:
• [плюс 1]
• [плюс 2]

❌ Мінуси:
• [мінус 1]

Рейтинг: ⭐️⭐️⭐️⭐️⭐️ X/5

#огляд #review

Генеруй ТІЛЬКИ текст поста.{date_context}"""
```

---

## 🖼 Зображення

### Увімкнення зображень

```json
"content": {
  "use_images": true,
  "image_frequency": 0.6
}
```

- `use_images: true` - увімкнути зображення
- `image_frequency: 0.6` - 60% постів матимуть зображення

### Джерела зображень

Бот використовує **Unsplash** (безкоштовні якісні фото).

Налаштування в `scripts/image_generator.py`:

```python
self.image_topics = {
    "AI та машинне навчання": ["artificial intelligence", "machine learning"],
    "Твоя тема": ["keyword1", "keyword2"]
}
```

### Власні зображення

Щоб використовувати власні зображення, відредагуй `get_tech_image()`:

```python
def get_tech_image(self, topic: str, post_type: str) -> str:
    # Повертай URL свого зображення
    return "https://your-domain.com/images/image.jpg"
```

---

## 💰 Монетизація

### Увімкнення монетизації

```json
"monetization": {
  "enabled": true,
  "methods": ["ads", "affiliate"]
}
```

### Додавання рекламних постів

Створи файл `config/ads.json`:

```json
[
  {
    "type": "ad",
    "content": "🔥 <b>Реклама</b>\n\nТекст реклами\n\n🔗 Посилання",
    "frequency": 0.1
  }
]
```

Інтегруй в `scripts/automation_gemini.py`:

```python
def should_post_ad(self):
    return random.random() < 0.1  # 10% шанс

def create_and_post(self):
    if self.should_post_ad():
        # Публікуй рекламу
        pass
    else:
        # Звичайний пост
        pass
```

---

## 🔧 Додаткові налаштування

### Логування

Логи зберігаються в `logs/`:
- `bot.log` - основний бот
- `admin.log` - адмін-панель

Налаштування рівня логування в скриптах:

```python
import logging

logging.basicConfig(
    level=logging.INFO,  # DEBUG, INFO, WARNING, ERROR
    format='%(asctime)s - %(levelname)s - %(message)s'
)
```

### Історія постів

Пости зберігаються в `posts/YYYY-MM-DD.json`:

```json
[
  {
    "type": "news",
    "topic": "AI та машинне навчання",
    "content": "Текст поста...",
    "timestamp": "2026-05-19T12:00:00"
  }
]
```

---

## 📞 Підтримка

Якщо щось незрозуміло:
1. Перечитай цей документ
2. Перевір [README.md](README.md)
3. Відкрий Issue на GitHub
4. Перевір логи в `logs/`

---

**Успішної автоматизації! 🚀**
