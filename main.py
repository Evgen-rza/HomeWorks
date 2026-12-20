from src.utils import read_file
from src.masks import get_mask_card_number, get_mask_account


def main_utils():
    return read_file("data/operations.json")


def main_masks():
    return get_mask_card_number('1234567891234567'), get_mask_account('123456')


if __name__ == "__main__":
    main_utils()
    main_masks()
