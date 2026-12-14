"""Тесты модуля вывода результатов."""
import os

import pandas as pd
import pytest

from src.report import (
    make_line_plot, make_plot, make_scatter_plot, text_report)


def test_text_report_contains_values():
    stats = {"mean": 4.0, "min": 2.0, "max": 6.0, "count": 3}
    report = text_report(stats, "x")
    assert "среднее: 4.00" in report
    assert "количество значений: 3" in report


def test_make_plot_creates_file(tmp_path):
    data = pd.DataFrame({"x": [1, 2, 3, 4]})
    out = tmp_path / "plot.png"
    result = make_plot(data, "x", str(out))
    assert os.path.exists(result)


def test_text_report_has_conclusion():
    stats = {"mean": 4.0, "min": 2.0, "max": 6.0, "count": 3}
    assert "Вывод:" in text_report(stats, "x")


def test_make_line_plot_creates_file(tmp_path):
    data = pd.DataFrame({"d": ["a", "b", "c"], "x": [1, 3, 2]})
    out = tmp_path / "line.png"
    assert os.path.exists(make_line_plot(data, "d", "x", str(out)))


def test_make_scatter_plot_creates_file(tmp_path):
    data = pd.DataFrame({"x": [1, 2, 3], "y": [3, 2, 1]})
    out = tmp_path / "scatter.png"
    assert os.path.exists(make_scatter_plot(data, "x", "y", str(out)))


def test_make_plot_missing_column(tmp_path):
    data = pd.DataFrame({"x": [1, 2]})
    with pytest.raises(KeyError):
        make_plot(data, "y", str(tmp_path / "p.png"))
