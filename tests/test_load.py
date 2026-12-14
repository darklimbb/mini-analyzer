"""Тесты модуля загрузки и очистки данных."""
import pandas as pd
import pytest

from src.load import clean, load_csv


def test_clean_removes_nan():
    data = pd.DataFrame({"x": [1.0, None, 3.0]})
    result = clean(data)
    assert len(result) == 2
    assert result["x"].tolist() == [1.0, 3.0]


def test_clean_resets_index():
    data = pd.DataFrame({"x": [1.0, None, 3.0]})
    result = clean(data)
    assert list(result.index) == [0, 1]


def test_load_csv_reads_file(tmp_path):
    path = tmp_path / "ok.csv"
    path.write_text("x,y\n1,2\n3,4\n", encoding="utf-8")
    assert len(load_csv(str(path))) == 2


def test_load_csv_missing_file():
    with pytest.raises(FileNotFoundError, match="Файл не найден"):
        load_csv("data/no_such_file.csv")


def test_load_csv_empty_file(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="пустой"):
        load_csv(str(path))


def test_clean_keeps_table_without_gaps():
    data = pd.DataFrame({"x": [1.0, 2.0, 3.0]})
    assert len(clean(data)) == 3
