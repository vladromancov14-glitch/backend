import os
from pathlib import Path
from dotenv import load_dotenv

# Определяем корень проекта (на 1 уровень выше backend/)
BASE_DIR = Path(__file__).resolve().parent.parent

# Загружаем .env из корня проекта
env_path = BASE_DIR / '.env'
load_dotenv(dotenv_path=env_path)

# Telegram Bot
BOT_TOKEN = os.getenv('BOT_TOKEN')
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден в .env файле!")

WEBAPP_URL = os.getenv('WEBAPP_URL')

# YooKassa
YOOKASSA_SHOP_ID = os.getenv('YOOKASSA_SHOP_ID')
YOOKASSA_SECRET_KEY = os.getenv('YOOKASSA_SECRET_KEY')

# Администраторы (преобразуем строку в список)
ADMIN_IDS_STR = os.getenv('ADMIN_IDS', '').split(',')
ADMIN_IDS = [int(id.strip()) for id in ADMIN_IDS_STR if id.strip()]

# API настройки
API_HOST = os.getenv('API_HOST', '0.0.0.0')
API_PORT = int(os.getenv('API_PORT', 8000))

# Environment
ENV = os.getenv('ENV', 'development')
DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'

# Пути
INSTRUCTIONS_DIR = BASE_DIR / 'backend' / 'instructions'
LOGS_DIR = BASE_DIR / 'backend' / 'logs'

# Создаем директории если их нет
INSTRUCTIONS_DIR.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# Цены
PRICES = {
    'screen_replacement': 100,
    'battery_replacement': 100,
    'software_issues': 50,
    'camera_speakers': 100,
    'other': 100
}

print(f"✅ Конфигурация загружена из: {env_path}")
print(f"✅ Режим: {ENV}")
print(f"✅ Debug: {DEBUG}")
