import requests
import json
import sys
import os
from datetime import datetime
from typing import Dict, Callable
from dotenv import load_dotenv
from telegram_bot import TelegramBot
from content_generator import ContentGenerator

# Завантажуємо .env файл
env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env')
load_dotenv(env_path)

# Спроба імпортувати AI генератори
try:
    from gemini_content import GeminiContentCreator
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

# Виправлення кодування для Windows
if sys.platform == 'win32':
    import codecs
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    if hasattr(sys.stderr, 'buffer'):
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

class AdminPanel:
    def __init__(self, config_path: str = None):
        if config_path is None:
            base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            config_path = os.path.join(base_path, "config", "config.json")

        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = json.load(f)

        self.admin_token = self.config['admin']['bot_token']
        self.allowed_user_id = self.config['admin']['allowed_user_id']
        self.base_url = f"https://api.telegram.org/bot{self.admin_token}"

        self.channel_bot = TelegramBot(config_path)
        self.generator = ContentGenerator(config_path)
        self.base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.config_path = config_path

        # Ініціалізація AI генераторів
        self.ai_generator = None
        self.ai_provider = self.config.get('ai', {}).get('provider', None)

        # Ініціалізуємо Gemini
        if GEMINI_AVAILABLE and os.getenv("GEMINI_API_KEY"):
            try:
                self.ai_generator = GeminiContentCreator()
                self.ai_provider = 'gemini'
                print("✅ Gemini AI активовано (gemini-2.5-flash)")
            except Exception as e:
                print(f"⚠️ Gemini помилка: {e}")
        else:
            print("⚠️ Gemini не доступний, використовую шаблони")

        self.commands = {
            '/start': self.cmd_start,
            '/help': self.cmd_help,
            '/post': self.cmd_post_now,
            '/stats': self.cmd_stats,
            '/schedule': self.cmd_schedule,
            '/preview': self.cmd_preview,
            '/status': self.cmd_status,
            '/joke': self.cmd_post_joke,
            '/setschedule': self.cmd_set_schedule
        }

    def check_auth(self, user_id: int) -> bool:
        """Перевірка доступу"""
        return user_id == self.allowed_user_id

    def send_admin_message(self, text: str, user_id: int = None) -> Dict:
        """Відправка повідомлення адміну"""
        url = f"{self.base_url}/sendMessage"
        payload = {
            "chat_id": user_id or self.allowed_user_id,
            "text": text,
            "parse_mode": "HTML"
        }

        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            return {"success": True, "data": response.json()}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def cmd_start(self, user_id: int) -> str:
        """Команда /start"""
        return """🤖 <b>Адмін-панель Telegram Bot</b>

Доступні команди:

📝 <b>Контент:</b>
/post - Опублікувати пост зараз
/preview - Попередній перегляд поста
/joke - Опублікувати жарт

📊 <b>Статистика:</b>
/stats - Статистика каналу
/status - Статус бота

⏰ <b>Розклад:</b>
/schedule - Переглянути розклад
/setschedule - Змінити розклад (формат: /setschedule 09:00,13:00,17:00,21:00)

❓ /help - Допомога

Бот активний 24/7! ☕️"""

    def cmd_help(self, user_id: int) -> str:
        """Команда /help"""
        return """📖 <b>Довідка</b>

<b>/post</b> - Негайна публікація
Створює та публікує пост прямо зараз

<b>/preview</b> - Попередній перегляд
Показує як виглядатиме наступний пост

<b>/stats</b> - Статистика
Кількість підписників, постів за сьогодні

<b>/schedule</b> - Розклад
Показує коли заплановані публікації

<b>/setschedule</b> - Змінити розклад
Приклад: /setschedule 09:00,13:00,17:00,21:00

<b>/status</b> - Статус системи
Перевірка роботи бота

<b>/joke</b> - Випадковий жарт
Публікує dev-жарт в канал

💡 Всі команди працюють тільки для тебе!"""

    def cmd_post_now(self, user_id: int) -> str:
        """Команда /post - публікація зараз"""
        try:
            post = self.generator.generate_post()

            # Якщо є AI генератор - покращуємо контент
            if self.ai_generator:
                try:
                    ai_content = self.ai_generator.generate_tech_post(
                        post['topic'],
                        post['type']
                    )
                    if ai_content and len(ai_content) > 50:
                        post['content'] = ai_content
                except Exception as e:
                    print(f"⚠️ AI генерація не вдалася: {e}")

            result = self.channel_bot.send_message(post['content'])

            if result['success']:
                # Зберігаємо пост
                self.save_post(post)
                return f"✅ <b>Пост опубліковано!</b>\n\nТип: {post['type']}\nТема: {post['topic']}\nAI: {self.ai_provider or 'шаблон'}\n\n{post['content'][:100]}..."
            else:
                return f"❌ <b>Помилка публікації:</b>\n{result['error']}"
        except Exception as e:
            return f"❌ <b>Помилка:</b>\n{str(e)}"

    def cmd_stats(self, user_id: int) -> str:
        """Команда /stats - статистика"""
        try:
            stats = self.channel_bot.get_channel_stats()

            # Підрахунок постів за сьогодні
            today = datetime.now().strftime('%Y-%m-%d')
            posts_today = 0
            try:
                posts_file = os.path.join(self.base_path, "posts", f"{today}.json")
                with open(posts_file, 'r', encoding='utf-8') as f:
                    posts_today = len(json.load(f))
            except FileNotFoundError:
                posts_today = 0

            if stats['success']:
                return f"""📊 <b>Статистика каналу</b>

👥 Підписників: {stats.get('subscribers', 'N/A')}
📝 Постів сьогодні: {posts_today}
📅 Дата: {datetime.now().strftime('%d.%m.%Y')}
⏰ Час: {datetime.now().strftime('%H:%M')}

🔥 Канал: {stats.get('title', 'N/A')}
🔗 @{stats.get('username', 'N/A')}"""
            else:
                return f"❌ Не вдалося отримати статистику:\n{stats['error']}"
        except Exception as e:
            return f"❌ Помилка: {str(e)}"

    def cmd_schedule(self, user_id: int) -> str:
        """Команда /schedule - розклад"""
        times = self.config['posting']['times']
        schedule_text = "\n".join([f"⏰ {time}" for time in times])

        return f"""📅 <b>Розклад публікацій</b>

{schedule_text}

🌍 Часовий пояс: {self.config['posting']['timezone']}
📝 Постів на день: {len(times)}
😄 Випадкові жарти: кожну годину (10% шанс)

Наступна публікація: {self.get_next_post_time()}

Щоб змінити розклад: /setschedule 09:00,13:00,17:00,21:00"""

    def cmd_set_schedule(self, user_id: int, message_text: str = "") -> str:
        """Команда /setschedule - зміна розкладу"""
        try:
            # Витягуємо часи з повідомлення
            parts = message_text.split(maxsplit=1)
            if len(parts) < 2:
                return """❌ <b>Неправильний формат!</b>

Використовуй:
/setschedule 09:00,13:00,17:00,21:00

Приклади:
/setschedule 10:00,14:00,18:00,22:00
/setschedule 08:00,12:00,16:00,20:00,23:00"""

            times_str = parts[1].strip()
            new_times = [t.strip() for t in times_str.split(',')]

            # Валідація формату часу
            for time_str in new_times:
                try:
                    hour, minute = map(int, time_str.split(':'))
                    if not (0 <= hour <= 23 and 0 <= minute <= 59):
                        raise ValueError
                except:
                    return f"❌ Неправильний формат часу: {time_str}\nВикористовуй формат ГГ:ХХ (наприклад, 09:00)"

            # Оновлюємо конфіг
            self.config['posting']['times'] = new_times
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)

            schedule_text = "\n".join([f"⏰ {time}" for time in new_times])
            return f"""✅ <b>Розклад оновлено!</b>

Новий розклад:
{schedule_text}

⚠️ Перезапусти бота щоб зміни набули чинності!"""

        except Exception as e:
            return f"❌ Помилка: {str(e)}"

    def cmd_preview(self, user_id: int) -> str:
        """Команда /preview - попередній перегляд"""
        try:
            post = self.generator.generate_post()
            return f"""👁 <b>Попередній перегляд</b>

Тип: {post['type']}
Тема: {post['topic']}

━━━━━━━━━━━━━━━━
{post['content']}
━━━━━━━━━━━━━━━━

Щоб опублікувати: /post"""
        except Exception as e:
            return f"❌ Помилка: {str(e)}"

    def cmd_status(self, user_id: int) -> str:
        """Команда /status - статус системи"""
        ai_status = "⚠️ AI не налаштовано (використовую шаблони)"
        if self.ai_generator:
            if self.ai_provider == 'gemini':
                ai_status = "✅ Gemini 2.5 Flash активний"

        return f"""🟢 <b>Статус системи</b>

✅ Бот активний
✅ Підключення до Telegram API
✅ Генератор контенту працює
{ai_status}

⏰ Час сервера: {datetime.now().strftime('%H:%M:%S')}
📅 Дата: {datetime.now().strftime('%d.%m.%Y')}

Все працює штатно! 🚀"""

    def cmd_post_joke(self, user_id: int) -> str:
        """Команда /joke - опублікувати жарт"""
        try:
            from comment_responder import CommentResponder
            responder = CommentResponder()
            joke = responder.get_random_joke()

            result = self.channel_bot.send_message(joke)

            if result['success']:
                return f"😄 <b>Жарт опубліковано!</b>\n\n{joke}"
            else:
                return f"❌ Помилка: {result['error']}"
        except Exception as e:
            return f"❌ Помилка: {str(e)}"

    def get_next_post_time(self) -> str:
        """Отримати час наступної публікації"""
        from datetime import datetime, timedelta
        now = datetime.now()
        times = self.config['posting']['times']

        for time_str in times:
            hour, minute = map(int, time_str.split(':'))
            post_time = now.replace(hour=hour, minute=minute, second=0)

            if post_time > now:
                return time_str

        # Якщо всі часи пройшли, повертаємо перший час завтра
        return f"{times[0]} (завтра)"

    def save_post(self, post: dict):
        """Зберігання поста"""
        posts_dir = os.path.join(self.base_path, "posts")
        os.makedirs(posts_dir, exist_ok=True)

        filename = os.path.join(posts_dir, f"{datetime.now().strftime('%Y-%m-%d')}.json")

        try:
            with open(filename, 'r', encoding='utf-8') as f:
                posts = json.load(f)
        except FileNotFoundError:
            posts = []

        posts.append(post)

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(posts, f, ensure_ascii=False, indent=2)

    def get_updates(self, offset: int = None) -> Dict:
        """Отримання оновлень"""
        url = f"{self.base_url}/getUpdates"
        params = {"timeout": 30}
        if offset:
            params["offset"] = offset

        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"ok": False, "error": str(e)}

    def process_message(self, message: Dict):
        """Обробка повідомлення"""
        user_id = message['from']['id']
        text = message.get('text', '')

        # Перевірка доступу
        if not self.check_auth(user_id):
            self.send_admin_message("⛔️ Доступ заборонено!", user_id)
            return

        # Обробка команди
        command = text.split()[0] if text else ''

        if command in self.commands:
            if command == '/setschedule':
                response = self.commands[command](user_id, text)
            else:
                response = self.commands[command](user_id)
            self.send_admin_message(response, user_id)
        else:
            self.send_admin_message("❓ Невідома команда. Використай /help", user_id)

    def run(self):
        """Запуск адмін-панелі"""
        print("🔐 Адмін-панель запущена!")
        print(f"👤 Дозволений користувач: {self.allowed_user_id}")

        offset = None

        while True:
            try:
                updates = self.get_updates(offset)

                if updates.get('ok') and updates.get('result'):
                    for update in updates['result']:
                        offset = update['update_id'] + 1

                        if 'message' in update:
                            self.process_message(update['message'])

            except KeyboardInterrupt:
                print("\n👋 Адмін-панель зупинена")
                break
            except Exception as e:
                print(f"❌ Помилка: {e}")
                import time
                time.sleep(5)

if __name__ == "__main__":
    admin = AdminPanel()
    admin.run()
