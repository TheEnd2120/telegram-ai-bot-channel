import json
import random
from datetime import datetime
from typing import List, Dict

class ContentGenerator:
    def __init__(self, config_path: str = "config/config.json"):
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = json.load(f)

        self.topics = self.config['content']['topics']
        self.post_types = self.config['content']['post_types']

    def generate_tech_news_post(self, topic: str) -> str:
        """Генерація поста з tech новинами"""
        templates = [
            "🔥 <b>{topic}</b>\n\n{content}\n\n💡 {insight}\n\n#tech #news",
            "⚡️ <b>Новина дня: {topic}</b>\n\n{content}\n\n🤔 {insight}\n\n#технології",
            "📱 <b>{topic}</b>\n\n{content}\n\n✨ {insight}\n\n#IT #Ukraine"
        ]

        return random.choice(templates).format(
            topic=topic,
            content="[Тут буде контент згенерований AI]",
            insight="[Тут буде інсайт від AI]"
        )

    def generate_tutorial_post(self, topic: str) -> str:
        """Генерація навчального поста"""
        template = """📚 <b>Туторіал: {topic}</b>

🎯 Що дізнаєшся:
• [Пункт 1]
• [Пункт 2]
• [Пункт 3]

💻 Приклад коду:
<code>[Код тут]</code>

🔗 Корисні ресурси: [посилання]

#tutorial #coding #learn"""

        return template.format(topic=topic)

    def generate_tips_post(self, topic: str) -> str:
        """Генерація поста з порадами"""
        template = """💡 <b>Лайфхак: {topic}</b>

⚡️ Швидка порада:
{tip}

✅ Чому це працює:
{explanation}

🚀 Спробуй сьогодні!

#tips #productivity #dev"""

        return template.format(
            topic=topic,
            tip="[Порада від AI]",
            explanation="[Пояснення від AI]"
        )

    def generate_tools_post(self, topic: str) -> str:
        """Генерація поста про інструменти"""
        template = """🛠 <b>Інструмент дня: {topic}</b>

📌 Що це:
{description}

✨ Основні фічі:
• [Фіча 1]
• [Фіча 2]
• [Фіча 3]

💰 Ціна: {price}
🔗 Посилання: {link}

#tools #productivity #dev"""

        return template.format(
            topic=topic,
            description="[Опис від AI]",
            price="[Безкоштовно/Платно]",
            link="[Посилання]"
        )

    def generate_post(self) -> Dict:
        """Генерація випадкового поста"""
        topic = random.choice(self.topics)
        post_type = random.choice(self.post_types)

        generators = {
            "news": self.generate_tech_news_post,
            "tutorial": self.generate_tutorial_post,
            "tips": self.generate_tips_post,
            "tools": self.generate_tools_post,
            "memes": self.generate_tech_news_post
        }

        content = generators.get(post_type, self.generate_tech_news_post)(topic)

        return {
            "type": post_type,
            "topic": topic,
            "content": content,
            "timestamp": datetime.now().isoformat()
        }

if __name__ == "__main__":
    generator = ContentGenerator()
    post = generator.generate_post()
    print(json.dumps(post, ensure_ascii=False, indent=2))
