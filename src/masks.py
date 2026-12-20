import logging

logger = logging.getLogger("masks")
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler("logs/masks.log", mode="w", encoding="utf-8")
file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s: %(message)s")
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)


def get_mask_card_number(num_card: str) -> str:
    """Функция которая маскирует номер карты пользователя"""

    if num_card.isdigit() and len(num_card) == 16:
        source_string = num_card.replace(num_card[6:-4], "******")
        logger.info("Номер карты успешно замаскирован")
    else:
        logger.warning("Введен некорректный номер карты")
        return "Ошибка, некорректный номер карты. Карта должна содержать 16 цифр"

    new_list_nums = []
    for i in range(0, len(source_string), 4):
        new_list_nums.append(source_string[i: i + 4])
    result = " ".join(new_list_nums)
    logger.info("Номер карты успешно замаскирован и разбит на группы")
    return result


def get_mask_account(bank_account: str) -> str:
    """Функция которая маскирует номер счета пользователя"""
    if bank_account.isdigit() and len(bank_account) >= 6:
        bank_account_mask = bank_account.replace(bank_account[:-4], "**")
        logger.info("Номер счета успешно замаскирован")
    else:
        logger.warning("Введен некорректный номер счета")
        bank_account_mask = "Ошибка, некорректный номер счета. Счет должен содержать не менее 6 цифр"

    return bank_account_mask
