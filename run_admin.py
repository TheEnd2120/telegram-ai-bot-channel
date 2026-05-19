import sys
import os

# Додаємо scripts до шляху
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scripts'))

from scripts.admin_panel import AdminPanel

if __name__ == "__main__":
    admin = AdminPanel()
    admin.run()
