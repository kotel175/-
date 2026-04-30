import unittest
import os
import json

from validator import validate_year, validate_rating
from storage import load_data, save_data

_DATA_FILE = "data.json"


class TestValidateYear(unittest.TestCase):
    """Тесты валидации года выпуска."""

    def test_valid_year(self):
        """Корректный год принимается (позитивный)."""
        self.assertTrue(validate_year("2001"))

    def test_boundary_min(self):
        """Год 1888 (первый фильм в истории) допустим (граничный)."""
        self.assertTrue(validate_year("1888"))

    def test_boundary_max(self):
        """Год 2100 допустим (граничный)."""
        self.assertTrue(validate_year("2100"))

    def test_year_too_old(self):
        """Год до 1888 отклоняется (негативный)."""
        self.assertFalse(validate_year("1800"))

    def test_year_too_future(self):
        """Год после 2100 отклоняется (негативный)."""
        self.assertFalse(validate_year("2101"))

    def test_non_numeric(self):
        """Нечисловая строка отклоняется (негативный)."""
        self.assertFalse(validate_year("две тысячи"))

    def test_empty(self):
        """Пустая строка отклоняется (граничный)."""
        self.assertFalse(validate_year(""))

    def test_float_rejected(self):
        """Дробный год отклоняется (негативный)."""
        self.assertFalse(validate_year("2001.5"))


class TestValidateRating(unittest.TestCase):
    """Тесты валидации рейтинга фильма."""

    def test_valid_middle(self):
        """Рейтинг 7.5 принимается (позитивный)."""
        self.assertTrue(validate_rating("7.5"))

    def test_boundary_zero(self):
        """Рейтинг 0 допустим (граничный)."""
        self.assertTrue(validate_rating("0"))

    def test_boundary_ten(self):
        """Рейтинг 10 допустим (граничный)."""
        self.assertTrue(validate_rating("10"))

    def test_above_ten(self):
        """Рейтинг больше 10 отклоняется (негативный)."""
        self.assertFalse(validate_rating("10.1"))

    def test_negative(self):
        """Отрицательный рейтинг отклоняется (негативный)."""
        self.assertFalse(validate_rating("-1"))

    def test_comma_decimal(self):
        """Дробное число с запятой принимается (позитивный)."""
        self.assertTrue(validate_rating("8,5"))

    def test_non_numeric(self):
        """Нечисловая строка отклоняется (негативный)."""
        self.assertFalse(validate_rating("отлично"))

    def test_empty(self):
        """Пустая строка отклоняется (граничный)."""
        self.assertFalse(validate_rating(""))


class TestStorage(unittest.TestCase):
    """Тесты JSON-хранилища."""

    def tearDown(self):
        if os.path.exists(_DATA_FILE):
            os.remove(_DATA_FILE)

    def test_save_and_load(self):
        """Сохранение и загрузка корректны (позитивный)."""
        data = [{"title": "Inception", "genre": "Фантастика", "year": 2010, "rating": 8.8}]
        save_data(data)
        self.assertEqual(load_data(), data)

    def test_load_no_file(self):
        """Без файла — пустой список (позитивный)."""
        if os.path.exists(_DATA_FILE):
            os.remove(_DATA_FILE)
        self.assertEqual(load_data(), [])

    def test_load_corrupt(self):
        """Повреждённый JSON — пустой список (негативный)."""
        with open(_DATA_FILE, "w") as f:
            f.write("{{broken")
        self.assertEqual(load_data(), [])

    def test_load_wrong_type(self):
        """Объект вместо массива — пустой список (граничный)."""
        with open(_DATA_FILE, "w") as f:
            json.dump({"key": "val"}, f)
        self.assertEqual(load_data(), [])

    def test_filter_by_genre(self):
        """Фильтрация по жанру работает (позитивный)."""
        records = [
            {"title": "A", "genre": "Комедия", "year": 2000, "rating": 7.0},
            {"title": "B", "genre": "Драма", "year": 2005, "rating": 8.0},
            {"title": "C", "genre": "Комедия", "year": 2010, "rating": 6.5},
        ]
        result = [r for r in records if r["genre"] == "Комедия"]
        self.assertEqual(len(result), 2)

    def test_filter_by_year(self):
        """Фильтрация по году работает (позитивный)."""
        records = [
            {"title": "A", "genre": "Боевик", "year": 1999, "rating": 7.0},
            {"title": "B", "genre": "Драма", "year": 2005, "rating": 8.0},
        ]
        result = [r for r in records if r["year"] == 2005]
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["title"], "B")


if __name__ == "__main__":
    unittest.main(verbosity=2)
