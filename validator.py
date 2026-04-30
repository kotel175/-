def validate_year(year_str: str) -> bool:
    """
    Проверяет, что строка является корректным годом выпуска (числом от 1888 до 2100).

    Args:
        year_str: Строка с годом.

    Returns:
        bool: True если значение является допустимым годом.
    """
    try:
        year = int(year_str.strip())
        return 1888 <= year <= 2100
    except ValueError:
        return False


def validate_rating(rating_str: str) -> bool:
    """
    Проверяет, что строка является числом от 0 до 10 (рейтинг фильма).

    Args:
        rating_str: Строка с рейтингом.

    Returns:
        bool: True если значение в диапазоне [0, 10].
    """
    try:
        value = float(rating_str.strip().replace(",", "."))
        return 0.0 <= value <= 10.0
    except ValueError:
        return False
