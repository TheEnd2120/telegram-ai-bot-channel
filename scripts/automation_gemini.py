import schedule
import time
import json
import random
import os
import sys
from datetime import datetime
from dotenv import load_dotenv
from telegram_bot import TelegramBot
from content_generator import ContentGenerator
from comment_responder import CommentResponder
from image_generator import ImageGenerator

# Завантажуємо .env файл
env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env')
load_dotenv(env_path)

# Імпортуємо Gemini генератор
try:
    from gemini_content import GeminiContentCreator
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    print("⚠️ Gemini модуль не знайдено, використовую базовий генератор")

# Виправлення кодування для Windows
if sys.platform == 'win32':
    import codecs
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    if hasattr(sys.stderr, 'buffer'):
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

class ChannelAutomation:
    def __init__(self):
        # Визначаємо базовий шлях
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_path = os.path.join(base_path, "config", "config.json")

        self.bot = TelegramBot(config_path)
        self.generator = ContentGenerator(config_path)
        self.responder = CommentResponder()
        self.image_gen = ImageGenerator()

        # Ініціалізуємо Gemini генератор якщо доступний
        if GEMINI_AVAILABLE and os.getenv("GEMINI_API_KEY"):
            try:
                self.gemini_generator = GeminiContentCreator()
                self.use_ai_generation = True
                print("✅ Gemini AI генератор активовано (gemini-2.5-flash)")
            except Exception as e:
                print(f"⚠️ Помилка ініціалізації Gemini: {e}")
                self.gemini_generator = None
                self.use_ai_generation = False
        else:
            self.gemini_generator = None
            self.use_ai_generation = False
            print("⚠️ AI генератор недоступний, використовую шаблони")

        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = json.load(f)

        self.posting_times = self.config['posting']['times']
        self.use_images = self.config['content'].get('use_images', True)
        self.image_frequency = self.config['content'].get('image_frequency', 0.6)
        self.base_path = base_path

    def create_and_post(self):
        """Створення та публікація поста"""
        print(f"[{datetime.now()}] Генерую контент...")

        # Генеруємо пост
        base_post = self.generator.generate_post()

        # Якщо доступний AI генератор - використовуємо його для покращення контенту
        if self.use_ai_generation and self.gemini_generator:
            try:
                print(f"🤖 Генерую AI контент для теми: {base_post['topic']}")
                ai_content = self.gemini_generator.generate_tech_post(
                    base_post['topic'],
                    base_post['type']
                )

                # Замінюємо шаблонний контент на AI-згенерований
                if ai_content and len(ai_content) > 50:
                    base_post['content'] = ai_content
                    print("✅ AI контент згенеровано")
                else:
                    print("⚠️ AI контент занадто короткий, використовую шаблон")

            except Exception as e:
                print(f"⚠️ Помилка AI генерації: {e}")
                print("📝 Використовую шаблонний контент")

        # Перевіряємо чи додавати зображення
        add_image = self.use_images and self.image_gen.should_add_image(self.image_frequency)

        # Зберігаємо пост
        self.save_post(base_post)

        # Публікуємо
        if add_image:
            image_url = self.image_gen.get_tech_image(base_post['topic'], base_post['type'])
            if image_url:
                result = self.bot.send_photo(image_url, base_post['content'])
                print(f"📸 Пост з фото")
            else:
                result = self.bot.send_message(base_post['content'])
        else:
            result = self.bot.send_message(base_post['content'])

        if result['success']:
            print(f"✅ Пост опубліковано: {base_post['type']} - {base_post['topic']}")
        else:
            print(f"❌ Помилка: {result['error']}")

        return result

    def save_post(self, post: dict):
        """Зберігання поста в історію"""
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

    def post_random_joke(self):
        """Випадковий жарт (10% шанс кожну годину)"""
        self.responder.post_random_joke()

    def setup_schedule(self):
        """Налаштування розкладу публікацій"""
        for time_slot in self.posting_times:
            schedule.every().day.at(time_slot).do(self.create_and_post)
            print(f"📅 Заплановано публікацію о {time_slot}")

        # Випадкові жарти кожну годину (з 10% шансом)
        schedule.every().hour.do(self.post_random_joke)
        print(f"😄 Випадкові жарти активовано")

    def test_post(self):
        """Тестова публікація для перевірки"""
        print("\n🧪 ТЕСТОВИЙ РЕЖИМ")
        print("=" * 50)
        return self.create_and_post()

    def run(self):
        """Запуск автоматизації"""
        print("🚀 Запуск автоматизації Telegram каналу...")
        print(f"📊 Канал: {self.config['channel']['name']}")
        print(f"⏰ Час публікацій: {', '.join(self.posting_times)}")

        if self.use_ai_generation:
            print(f"🤖 AI генератор: Google Gemini 2.5 Flash")
        else:
            print(f"📝 Генератор: Шаблони")

        self.setup_schedule()

        print("\n✅ Бот запущено! Очікую часу публікації...")
        print("Натисни Ctrl+C для зупинки\n")

        while True:
            schedule.run_pending()
            time.sleep(60)

if __name__ == "__main__":
    automation = ChannelAutomation()

    # Перевірка аргументів командного рядка
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        print("🧪 Запуск тестової публікації...")
        automation.test_post()
    else:
        try:
            automation.run()
        except KeyboardInterrupt:
            print("\n\n👋 Бот зупинено")
