"""Точка входа: загрузка -> анализ -> отчёт и графики."""
import sys

from src.analyze import basic_stats
from src.load import clean, load_csv
from src.report import (
    make_line_plot, make_plot, make_scatter_plot, text_report)


def run(path="data/sample.csv", column="temperature"):
    """Прогоняет весь конвейер обработки данных."""
    data = clean(load_csv(path))
    stats = basic_stats(data, column)
    print(text_report(stats, column))
    print(f"График распределения: {make_plot(data, column)}")
    print(f"График по времени: {make_line_plot(data, 'date', column)}")
    print(f"Диаграмма рассеяния: {make_scatter_plot(data, column, 'humidity')}")


def main(argv):
    """Разбирает аргументы командной строки и показывает понятные ошибки."""
    path = argv[1] if len(argv) > 1 else "data/sample.csv"
    column = argv[2] if len(argv) > 2 else "temperature"
    try:
        run(path, column)
    except (FileNotFoundError, ValueError, KeyError) as error:
        print(f"Ошибка: {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
