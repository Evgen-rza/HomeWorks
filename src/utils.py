import json
import os
import logging

logger = logging.getLogger('news')
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler('logs/news.log', mode='w', encoding='utf-8')
file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s: %(message)s')
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)


def read_file(file_path: str) -> list:
    """Функция чтения файла со списком операций. Если файл пустой, содержит не список или не найден,
    возвращает пустой список.
    """
    if not os.path.exists(file_path):
        logger.warning(f'Файл не найден: {file_path}')
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read().strip()
            logger.info('Чтение файла выполнено успешно')
            if not content:
                logger.info('Файл оказался пустой')
                return []

            data_list = json.loads(content)

            if isinstance(data_list, list):
                logger.info('Данные в файле корректные')
                return data_list
            logger.warning("Данные в файле не являются списком")
            return []
    except json.JSONDecodeError as ex:
        logger.error(f'Произошла ошибка: {ex}')
        return []


