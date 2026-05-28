"""
Точка входа приложения. Инициализация бота, диспетчера и запуск polling.
"""
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.bot import DefaultBotProperties

from config import BOT_TOKEN
from handlers import router

async def main():
    # Настройка логирования
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Инициализация бота и диспетчера
    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()

    # Подключение роутера с обработчиками
    dp.include_router(router)

    logging.info("🤖 Бот запущен и готов принимать сообщения...")
    
    # Запуск долгосрочного опроса Telegram API
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("⏹️ Бот остановлен пользователем.")
