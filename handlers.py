"""
Модуль обработки входящих сообщений и команд от пользователей.
"""
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram import F  # <--- Импорт фильтра для обработки текста

from api_client import fetch_random_dtf_article

router = Router()

@router.message(Command("start"))
async def cmd_start(message: Message):
    """Обработка команды /start"""
    await message.answer(
        "👋 Привет! Я бот для любителей DTF!\n\n"
        "Я подключен к популярному сайту DTF.ru и могу прислать случайную статью "
        "из мира игр, кино и технологий.\n\n"
        "👉 Отправь команду /dtf_random, чтобы получить интересную статью!"
    )

@router.message(Command("help"))
async def cmd_help(message: Message):
    """Обработка команды /help"""
    await message.answer(
        "📖 <b>Список доступных команд:</b>\n\n"
        "• /start — Приветствие и запуск бота\n"
        "• /dtf_random — Получить случайную статью с DTF.ru\n"
        "• /help — Показать это сообщение\n\n"
        "💡 DTF — это сообщество об играх, кино и технологиях!"
    )

@router.message(Command("dtf_random"))
async def cmd_dtf_random(message: Message):
    """Обработка команды /dtf_random: запрос к API DTF и отформатированный ответ"""
    status_msg = await message.answer("🔍 Ищу интересную статью на DTF...")

    article = await fetch_random_dtf_article()

    if article:
        # Формируем красивый ответ с использованием HTML-разметки
        text = (
            f"{article['type']} <b>{article['title']}</b>\n\n"
            f"{article['description']}\n\n"
            f" <a href='{article['url']}'>Читать на DTF</a>"
        )
        # Используем HTML parse_mode, так как мы вставляли <b> и <a>
        await status_msg.edit_text(text, parse_mode="HTML")
    else:
        await status_msg.edit_text(
            "❌ Не удалось получить данные с DTF.\n"
            "Возможные причины: временная недоступность сервиса или проблемы с сетью.\n"
            "Пожалуйста, попробуйте через пару минут."
        )

# --- НОВЫЙ БЛОК: Обработка неверного ввода ---
@router.message(F.text)
async def handle_invalid_input(message: Message):
    """
    Срабатывает на любое текстовое сообщение, которое не попало в другие обработчики.
    Закрывает требование: 'Корректная обработка ... неверного ввода пользователя'
    """
    await message.answer(
        "🤔 Я не понимаю эту команду.\n"
        "Пожалуйста, используйте кнопки меню или введите /help для списка команд."
    )
