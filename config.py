"""
Модуль конфигурации. Загружает переменные окружения из .env файла.
"""
import os
from dotenv import load_dotenv

# Загружаем переменные из файла .env в окружение
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("❌ Переменная BOT_TOKEN не найдена в .env файле. Проверьте конфигурацию.")
