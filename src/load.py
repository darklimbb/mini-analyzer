"""Загрузка и очистка данных."""
import pandas as pd


def load_csv(path):
    """Читает CSV-файл и возвращает таблицу данных (DataFrame).

    При ошибке чтения поднимает исключение с понятным сообщением:
    FileNotFoundError, если файла нет, ValueError, если файл пустой.
    """
    try:
        data = pd.read_csv(path)
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл не найден: {path}") from None
    except pd.errors.EmptyDataError:
        raise ValueError(f"Файл пустой: {path}") from None
    return data


def clean(data):
    """Удаляет строки с пропусками и сбрасывает индекс."""
    return data.dropna().reset_index(drop=True)
