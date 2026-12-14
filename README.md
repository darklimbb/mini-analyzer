# Мини-анализатор данных

Учебный сквозной проект по дисциплине «Процессы разработки ПО» (ОП.09).
Приложение загружает набор данных (CSV), очищает его, считает статистику
и строит график распределения.

## Возможности (MVP)

- загрузка и очистка данных из CSV;
- расчёт статистики (среднее, минимум, максимум, количество);
- три графика: распределение, изменение по времени, диаграмма рассеяния;
- текстовый отчёт с выводами.

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python main.py
```

По умолчанию обрабатывается `data/sample.csv`, столбец `temperature`.
Свой файл и столбец можно передать аргументами:

```bash
python main.py data/sample.csv humidity
```

Результат: текстовый отчёт в консоли и три графика в папке `output/`
(`distribution.png`, `timeline.png`, `scatter.png`). Если файла или столбца
нет, программа печатает понятную ошибку.

## Тесты

```bash
pytest
```

## Проверка стиля

```bash
flake8 src tests main.py
```

## Структура проекта

```
mini-analyzer/
  README.md
  requirements.txt
  main.py                  # точка входа
  data/sample.csv          # пример данных
  src/
    load.py                # загрузка и очистка
    analyze.py             # расчёт метрик
    report.py              # отчёт и график
  tests/                   # модульные тесты (pytest)
  docs/                    # бэклог, требования, архитектура, ретро
  .github/workflows/ci.yml # CI: линтер + тесты
```

## Документация

- [Бэклог продукта](docs/backlog.md)
- [Доска и лимит WIP](docs/board.md)
- [План спринтов](docs/sprint-plan.md)
- [Требования (user stories)](docs/requirements.md)
- [Архитектура](docs/architecture.md)
- [Ретроспектива](docs/retro.md)
- [Настройка Git](docs/git-setup.md)
