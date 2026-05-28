import aiohttp
import logging
import random
from typing import Optional, Dict

DTF_API_URL = "https://dtf.ru/api/content/top/period/day"

async def fetch_random_dtf_article() -> Optional[Dict[str, str]]:
    """
    Логика обращения к API вынесена сюда (отдельный модуль).
    Реализует HTTP GET запрос и парсинг JSON.
    """
    timeout = aiohttp.ClientTimeout(total=10)
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    
    async with aiohttp.ClientSession(timeout=timeout, headers=headers) as session:
        try:
            async with session.get(DTF_API_URL) as response:
                # Проверка статуса (4xx, 5xx)
                response.raise_for_status()
                
                # Парсинг ответа JSON
                data = await response.json()

                items = data.get('items', [])
                
                if not items:
                    return None
                
                # Случайный выбор статьи
                article = random.choice(items)
                
                # Извлечение данных (безопасное через .get)
                title = article.get("title", "Без названия")
                description = article.get("lead") or article.get("description", "Описание отсутствует")
                article_id = article.get("id")
                
                url = f"https://dtf.ru/{article_id}" if article_id else "https://dtf.ru"
                
                content_type = article.get("type", "article")
                type_emoji = {"news": "📰", "article": "📝", "video": ""}.get(content_type, "")

                return {
                    "title": title,
                    "description": description,
                    "url": url,
                    "type": type_emoji
                }

        except aiohttp.ClientError as e:
            # Обработка сетевых проблем
            logging.error(f"Ошибка сети при запросе к DTF: {e}")
            return None
        except Exception as e:
            logging.error(f"Неизвестная ошибка: {e}")
            return None
