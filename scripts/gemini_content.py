import os
import json
import sys
from typing import List, Dict

# Виправлення кодування для Windows
if sys.platform == 'win32':
    import codecs
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    if hasattr(sys.stderr, 'buffer'):
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

try:
    from google import genai
    from google.genai import types
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False
    print("⚠️ google-genai не встановлено. Встанови: pip install google-genai")

class GeminiContentCreator:
    def __init__(self, api_key: str = None):
        """
        Ініціалізація з Google Gemini API
        Отримати безкоштовний API ключ: https://aistudio.google.com/apikey
        """
        if not GENAI_AVAILABLE:
            raise ImportError("google-genai бібліотека не встановлена")

        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY не знайдено в змінних оточення")

        self.client = genai.Client(api_key=self.api_key)
        self.model = 'gemini-2.5-flash'

    def _call_api(self, prompt: str) -> str:
        """Виклик Gemini API"""
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )
            return response.text.strip()
        except Exception as e:
            print(f"❌ Помилка Gemini API: {e}")
            return self._get_fallback_content()

    def _get_fallback_content(self) -> str:
        """Запасний контент якщо API не працює"""
        return """🔥 <b>Технологічні новини</b>

Сьогодні ми розглянемо цікаві технологічні тренди та інновації.

💡 Слідкуйте за оновленнями!

#tech #news #ukraine"""

    def generate_tech_post(self, topic: str, post_type: str = "news") -> str:
        """Генерація якісного контенту через Gemini API"""

        # Отримуємо поточну дату та день тижня
        from datetime import datetime
        import locale

        try:
            locale.setlocale(locale.LC_TIME, 'uk_UA.UTF-8')
        except:
            try:
                locale.setlocale(locale.LC_TIME, 'Ukrainian')
            except:
                pass

        now = datetime.now()
        current_date = now.strftime('%d.%m.%Y')
        weekday_names = ['понеділок', 'вівторок', 'середа', 'четвер', 'п\'ятниця', 'субота', 'неділя']
        current_weekday = weekday_names[now.weekday()]
        current_time = now.strftime('%H:%M')

        date_context = f"\n\nВАЖЛИВО: Сьогодні {current_weekday}, {current_date}, час {current_time}. Використовуй цю інформацію якщо потрібно згадати день тижня або дату."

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

Генеруй ТІЛЬКИ текст поста, без додаткових пояснень.{date_context}""",

            "tutorial": f"""Створи короткий туторіал для Telegram каналу на тему: {topic}

Вимоги:
- Українською мовою
- Практичний приклад
- Покроковий формат
- З емодзі
- HTML формат (використовуй <b> для жирного, <code> для коду)
- Приклад коду якщо потрібно

Структура:
📚 <b>Туторіал: [назва]</b>

🎯 Що дізнаєшся:
• [пункт 1]
• [пункт 2]
• [пункт 3]

💻 Приклад коду:
<code>[код]</code>

🔗 Корисні ресурси: [посилання]

#хештеги

Генеруй ТІЛЬКИ текст поста, без додаткових пояснень.{date_context}""",

            "tips": f"""Створи лайфхак пост для Telegram каналу на тему: {topic}

Вимоги:
- Українською мовою
- Короткий та корисний
- Легко застосувати
- З емодзі
- HTML формат (використовуй <b> для жирного тексту)

Структура:
💡 <b>Лайфхак: [назва]</b>

⚡️ Швидка порада:
[порада]

✅ Чому це працює:
[пояснення]

🚀 Спробуй сьогодні!

#хештеги

Генеруй ТІЛЬКИ текст поста, без додаткових пояснень.{date_context}""",

            "tools": f"""Створи огляд інструменту для Telegram каналу на тему: {topic}

Вимоги:
- Українською мовою
- Опис інструменту
- Основні фічі
- Ціна якщо відомо
- З емодзі
- HTML формат (використовуй <b> для жирного тексту)

Структура:
🛠 <b>Інструмент дня: [назва]</b>

📌 Що це:
[опис]

✨ Основні фічі:
• [фіча 1]
• [фіча 2]
• [фіча 3]

💰 Ціна: [ціна]
🔗 Посилання: [лінк]

#хештеги

Генеруй ТІЛЬКИ текст поста, без додаткових пояснень.{date_context}"""
        }

        prompt = prompts.get(post_type, prompts["news"])
        return self._call_api(prompt)

    def generate_daily_content(self, topics: list, count: int = 4) -> list:
        """Генерація контенту на день"""
        import random

        post_types = ["news", "tutorial", "tips", "tools"]
        posts = []

        for i in range(count):
            topic = random.choice(topics)
            post_type = post_types[i % len(post_types)]

            print(f"🔄 Генерую {post_type} пост про {topic}...")
            content = self.generate_tech_post(topic, post_type)

            posts.append({
                "type": post_type,
                "topic": topic,
                "content": content,
                "order": i + 1
            })

        return posts

if __name__ == "__main__":
    # Тест
    print("🧪 Тестування Gemini Content Creator\n")

    try:
        creator = GeminiContentCreator()

        print("📝 Генерую тестовий пост...\n")
        post = creator.generate_tech_post("Штучний інтелект та машинне навчання", "news")

        print("✅ Результат:")
        print("-" * 50)
        print(post)
        print("-" * 50)
    except Exception as e:
        print(f"❌ Помилка: {e}")
        print("\nПереконайся що:")
        print("1. Встановлено google-genai: pip install google-genai")
        print("2. Встановлено GEMINI_API_KEY в змінних оточення")
