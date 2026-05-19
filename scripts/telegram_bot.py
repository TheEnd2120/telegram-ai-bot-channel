import os
import json
import requests
from datetime import datetime
from typing import List, Dict

class TelegramBot:
    def __init__(self, config_path: str = "config/config.json"):
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = json.load(f)

        self.bot_token = self.config['channel']['bot_token']
        self.channel_id = self.config['channel']['channel_id']
        self.allowed_user_id = self.config['admin']['allowed_user_id']
        self.base_url = f"https://api.telegram.org/bot{self.bot_token}"

    def check_auth(self, user_id: int) -> bool:
        """Перевірка доступу"""
        return user_id == self.allowed_user_id

    def send_message(self, text: str, parse_mode: str = "HTML") -> Dict:
        """Відправка повідомлення в канал"""
        url = f"{self.base_url}/sendMessage"
        payload = {
            "chat_id": self.channel_id,
            "text": text,
            "parse_mode": parse_mode
        }

        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            return {"success": True, "data": response.json()}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def send_photo(self, photo_url: str, caption: str = "") -> Dict:
        """Відправка фото в канал"""
        url = f"{self.base_url}/sendPhoto"
        payload = {
            "chat_id": self.channel_id,
            "photo": photo_url,
            "caption": caption,
            "parse_mode": "HTML"
        }

        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            return {"success": True, "data": response.json()}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_channel_stats(self) -> Dict:
        """Отримання статистики каналу"""
        url = f"{self.base_url}/getChat"
        payload = {"chat_id": self.channel_id}

        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            data = response.json()
            return {
                "success": True,
                "subscribers": data['result'].get('member_count', 0),
                "title": data['result'].get('title', ''),
                "username": data['result'].get('username', '')
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

if __name__ == "__main__":
    bot = TelegramBot()
    print("Telegram Bot initialized successfully!")
