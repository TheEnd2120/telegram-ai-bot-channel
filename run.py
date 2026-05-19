#!/usr/bin/env python3
"""
Головний скрипт запуску Telegram каналу з Gemini AI
"""
import sys
import os

# Додаємо scripts до шляху
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scripts'))

from scripts.automation_gemini import ChannelAutomation

if __name__ == "__main__":
    automation = ChannelAutomation()

    # Перевірка аргументів
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        print("🧪 Запуск тестової публікації...")
        automation.test_post()
    else:
        try:
            automation.run()
        except KeyboardInterrupt:
            print("\n\n👋 Бот зупинено")
