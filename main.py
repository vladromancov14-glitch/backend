import asyncio
import logging
import sys
from pathlib import Path
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
import uvicorn
from threading import Thread

# Добавляем корень проекта в sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from backend.config import BOT_TOKEN, API_HOST, API_PORT, LOGS_DIR, DEBUG
from backend.bot.bot import router
from backend.api.routes import app as fastapi_app

# Настройка логирования
logging.basicConfig(
    level=logging.DEBUG if DEBUG else logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOGS_DIR / 'bot.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

async def start_bot():
    """Запуск Telegram бота"""
    try:
        bot = Bot(token=BOT_TOKEN)
        storage = MemoryStorage()
        dp = Dispatcher(storage=storage)
        
        dp.include_router(router)
        
        await bot.delete_webhook(drop_pending_updates=True)
        logger.info("🤖 Telegram бот запущен")
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"❌ Ошибка запуска бота: {e}")
        raise

def start_api():
    """Запуск FastAPI сервера"""
    try:
        logger.info(f"🌐 FastAPI запускается на {API_HOST}:{API_PORT}")
        uvicorn.run(
            fastapi_app, 
            host=API_HOST, 
            port=API_PORT,
            log_level="debug" if DEBUG else "info"
        )
    except Exception as e:
        logger.error(f"❌ Ошибка запуска API: {e}")
        raise

if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════╗
    ║  Telegram Mini App - Ремонт электроники  ║
    ╚════════════════════════════════════════╝
    """)
    
    # Запуск API в отдельном потоке
    api_thread = Thread(target=start_api, daemon=True)
    api_thread.start()
    
    # Небольшая задержка перед запуском бота
    import time
    time.sleep(2)
    
    # Запуск бота
    try:
        asyncio.run(start_bot())
    except KeyboardInterrupt:
        logger.info("⏹️  Остановка приложения...")
