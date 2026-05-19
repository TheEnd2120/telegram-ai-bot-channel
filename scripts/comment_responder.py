import time
import random
import os
from datetime import datetime
from telegram_bot import TelegramBot

class CommentResponder:
    def __init__(self, config_path=None):
        if config_path is None:
            base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            config_path = os.path.join(base_path, "config", "config.json")

        self.bot = TelegramBot(config_path)

        # Шаблони відповідей на коментарі
        self.responses = {
            "thanks": [
                "Дякую! ☕️",
                "Радий, що корисно! 💻",
                "Завжди радий допомогти! 🚀",
                "Дякую за фідбек! ⚡️"
            ],
            "question": [
                "Цікаве питання! Дай подумаю... 🤔",
                "Хороше питання! Зараз розберемо 💡",
                "О, це цікаво! Давай розглянемо детальніше 👀"
            ],
            "positive": [
                "Так! Саме так! 🔥",
                "Точно помітив! 👍",
                "Абсолютно згоден! ✨",
                "Саме це я мав на увазі! 💯"
            ],
            "joke": [
                "Хаха, добра! 😄",
                "Це вже мем-рівень! 🤣",
                "Зберіг собі цей жарт! 😂"
            ]
        }

        # Випадкові жарти для каналу
        self.random_jokes = [
            "☕️ Кава готова, код - ні. Класична п'ятниця!",
            "💻 Працює на моєму комп'ютері = працює скрізь. Так? ТАК?!",
            "🐛 Bug - це не помилка, це недокументована фіча!",
            "⚡️ Ctrl+Z - найкраща функція після кави",
            "🚀 Деплой в п'ятницю? Я ж не самогубець!",
            "💡 Коментарі в коді? Код і є коментар!",
            "🔥 Git commit -m 'fixed stuff' - поезія сучасності",
            "☕️ Кава: перетворює код в функції з 1994 року",
            "💻 Я не лінивий, я просто оптимізую свій час",
            "🎯 Код без тестів як кава без кофеїну - навіщо?"
        ]

    def get_random_joke(self) -> str:
        """Отримати випадковий жарт"""
        return random.choice(self.random_jokes)

    def should_post_joke(self) -> bool:
        """Чи варто запостити жарт? (10% шанс)"""
        return random.random() < 0.1

    def get_response(self, comment_text: str) -> str:
        """Згенерувати відповідь на коментар"""
        text_lower = comment_text.lower()

        # Визначаємо тип коментаря
        if any(word in text_lower for word in ["дяку", "спасибі", "круто", "супер", "класно"]):
            return random.choice(self.responses["thanks"])
        elif "?" in comment_text:
            return random.choice(self.responses["question"])
        elif any(word in text_lower for word in ["так", "згоден", "правда", "точно"]):
            return random.choice(self.responses["positive"])
        elif any(word in text_lower for word in ["хаха", "лол", "😂", "🤣", "😄"]):
            return random.choice(self.responses["joke"])
        else:
            return random.choice(self.responses["thanks"])

    def monitor_and_respond(self):
        """Моніторинг коментарів та відповіді (заглушка для майбутньої реалізації)"""
        print("💬 Моніторинг коментарів активовано...")
        print("⚠️ Для повної роботи потрібна інтеграція з Telegram Bot API")

    def post_random_joke(self):
        """Запостити випадковий жарт"""
        if self.should_post_joke():
            joke = self.get_random_joke()
            result = self.bot.send_message(joke)

            if result['success']:
                print(f"😄 Жарт запощено: {joke}")
            else:
                print(f"❌ Помилка: {result['error']}")

if __name__ == "__main__":
    responder = CommentResponder()

    # Тест
    print("Тестові відповіді:")
    print(responder.get_response("Дякую, дуже корисно!"))
    print(responder.get_response("А як це працює?"))
    print(responder.get_random_joke())
