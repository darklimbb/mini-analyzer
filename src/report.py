"""Вывод результатов: текстовый отчёт и графики."""
import os

import matplotlib.pyplot as plt


def text_report(stats, column):
    """Формирует текстовый отчёт со статистикой и коротким выводом."""
    spread = stats["max"] - stats["min"]
    return (
        f"Отчёт по столбцу '{column}':\n"
        f"  количество значений: {stats['count']}\n"
        f"  среднее: {stats['mean']:.2f}\n"
        f"  минимум: {stats['min']:.2f}\n"
        f"  максимум: {stats['max']:.2f}\n"
        f"Вывод: значения лежат в диапазоне от {stats['min']:.2f} "
        f"до {stats['max']:.2f} (размах {spread:.2f}), "
        f"в среднем {stats['mean']:.2f}.\n"
    )


def _save(out_path):
    """Сохраняет текущий график в файл и закрывает его."""
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()
    return out_path


def _prepare(out_path):
    """Создаёт папку для графика и включает режим без окон."""
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    plt.switch_backend("Agg")
    plt.figure()


def _check_columns(data, *columns):
    """Проверяет, что все нужные столбцы есть в таблице."""
    for column in columns:
        if column not in data.columns:
            raise KeyError(f"Столбец не найден: {column}")


def make_plot(data, column, out_path="output/distribution.png"):
    """Строит гистограмму распределения и сохраняет её в файл.

    Возвращает путь к сохранённому графику.
    """
    _check_columns(data, column)
    _prepare(out_path)
    data[column].plot(kind="hist", bins=10, edgecolor="black")
    plt.title(f"Распределение: {column}")
    plt.xlabel(column)
    plt.ylabel("Частота")
    return _save(out_path)


def make_line_plot(data, x_column, y_column, out_path="output/timeline.png"):
    """Строит линейный график изменения значения по столбцу x."""
    _check_columns(data, x_column, y_column)
    _prepare(out_path)
    plt.plot(data[x_column], data[y_column], marker="o")
    plt.title(f"{y_column} по столбцу {x_column}")
    plt.xlabel(x_column)
    plt.ylabel(y_column)
    plt.xticks(rotation=45)
    return _save(out_path)


def make_scatter_plot(data, x_column, y_column, out_path="output/scatter.png"):
    """Строит диаграмму рассеяния для двух числовых столбцов."""
    _check_columns(data, x_column, y_column)
    _prepare(out_path)
    plt.scatter(data[x_column], data[y_column])
    plt.title(f"Связь: {x_column} и {y_column}")
    plt.xlabel(x_column)
    plt.ylabel(y_column)
    return _save(out_path)
