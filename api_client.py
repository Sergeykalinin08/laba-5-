"""
Модуль для работы с RSS лентой DTF.
Получает статьи через RSS feed
"""
import aiohttp
import logging
from typing import Optional, Dict
import random
import feedparser

# RSS лента DTF
DTF_RSS_URL = "https://dtf.ru/rss"

async def fetch_random_dtf_article() -> Optional[Dict[str, str]]:
    """
    Выполняет асинхронный GET-запрос к RSS ленте DTF.
    Возвращает словарь с заголовком, описанием и ссылкой на статью.
    """
    timeout = aiohttp.ClientTimeout(total=10)
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    async with aiohttp.ClientSession(timeout=timeout, headers=headers) as session:
        try:
            async with session.get(DTF_RSS_URL) as response:
                response.raise_for_status()
                rss_content = await response.text()
                
                # Парсим RSS ленту
                feed = feedparser.parse(rss_content)
                
                if not feed.entries:
                    logging.error("RSS лента DTF пуста")
                    return None
                
                # Выбираем случайную статью из ленты
                entry = random.choice(feed.entries)
                
                # Извлекаем данные
                title = entry.get("title", "Без названия")
                description = entry.get("description", "Описание отсутствует")
                url = entry.get("link", "https://dtf.ru")
                
                # Очищаем описание от HTML тегов
                from bs4 import BeautifulSoup
                soup = BeautifulSoup(description, 'html.parser')
                clean_description = soup.get_text(strip=True)
                
                # Ограничиваем длину описания
                if len(clean_description) > 400:
                    clean_description = clean_description[:400] + "..."
                
                # Определяем тип контента по URL
                type_emoji = "📰"  # По умолчанию новость
                
                return {
                    "title": title,
                    "description": clean_description,
                    "url": url,
                    "type": type_emoji
                }

        except aiohttp.ClientError as e:
            logging.error(f"Ошибка запроса к RSS DTF: {e}")
            return None
        except Exception as e:
            logging.error(f"Ошибка парсинга RSS: {e}")
            return None
