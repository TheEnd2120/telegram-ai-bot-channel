import requests
import random
from typing import Dict

class ImageGenerator:
    def __init__(self):
        # Unsplash API для безкоштовних якісних фото
        self.unsplash_access_key = "YOUR_UNSPLASH_KEY"  # Опціонально

        # Теми для пошуку зображень
        self.image_topics = {
            "AI та машинне навчання": ["artificial intelligence", "machine learning", "neural network", "ai technology"],
            "Програмування та розробка": ["programming", "coding", "developer workspace", "code screen"],
            "Нові технології та гаджети": ["technology", "gadgets", "innovation", "tech devices"],
            "Кібербезпека": ["cybersecurity", "hacker", "security", "encryption"],
            "Стартапи та tech новини": ["startup", "tech news", "innovation", "business technology"],
            "Web3 та blockchain": ["blockchain", "cryptocurrency", "web3", "digital currency"],
            "DevOps та інфраструктура": ["devops", "servers", "cloud computing", "infrastructure"],
            "Mobile розробка": ["mobile development", "smartphone", "app development", "mobile apps"]
        }

    def get_unsplash_image(self, topic: str) -> str:
        """Отримати зображення з Unsplash"""
        keywords = self.image_topics.get(topic, ["technology"])
        query = random.choice(keywords)

        # Використовуємо Source API (не потребує ключа)
        url = f"https://source.unsplash.com/800x600/?{query}"
        return url

    def get_placeholder_image(self, topic: str) -> str:
        """Отримати placeholder зображення"""
        keywords = self.image_topics.get(topic, ["technology"])
        query = random.choice(keywords).replace(" ", "+")

        # Picsum для placeholder (якісні фото)
        return f"https://picsum.photos/800/600"

    def get_tech_image(self, topic: str, post_type: str) -> str:
        """Отримати зображення для поста"""

        # Спеціальні зображення для різних типів постів
        if post_type == "tutorial":
            return self.get_unsplash_image(topic)
        elif post_type == "tools":
            return self.get_unsplash_image(topic)
        elif post_type == "news":
            return self.get_unsplash_image(topic)
        else:
            # Для tips та memes можна без зображення
            return None

    def should_add_image(self, frequency: float = 0.6) -> bool:
        """Чи додавати зображення до поста"""
        return random.random() < frequency

if __name__ == "__main__":
    generator = ImageGenerator()

    # Тест
    topic = "AI та машинне навчання"
    image_url = generator.get_tech_image(topic, "news")
    print(f"Image URL: {image_url}")
