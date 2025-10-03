from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton
import logging

from backend.config import WEBAPP_URL

router = Router()
logger = logging.getLogger(__name__)


@router.message(CommandStart())
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="🔧 Открыть приложение",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )],
        [InlineKeyboardButton(
            text="ℹ️ О боте",
            callback_data="about"
        )]
    ])
    
    await message.answer(
        "👋 Добро пожаловать в сервис ремонта электроники!\n\n"
        "📱 Нажмите кнопку ниже, чтобы открыть приложение и получить "
        "пошаговые инструкции по ремонту вашего устройства.",
        reply_markup=keyboard
    )
    
    logger.info(f"Пользователь {message.from_user.id} запустил бота")


@router.callback_query(F.data == "about")
async def about_bot(callback):
    """Информация о боте"""
    await callback.message.edit_text(
        "ℹ️ О сервисе:\n\n"
        "🔧 Пошаговые инструкции по ремонту\n"
        "📱 Поддержка всех популярных брендов\n"
        "💡 Простой и понятный интерфейс\n"
        "🆘 Техподдержка 24/7\n\n"
        "Для начала работы нажмите /start"
    )
    await callback.answer()
