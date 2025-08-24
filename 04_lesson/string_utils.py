class StringUtils:
    """
    Класс для работы со строками.
    Содержит методы для очистки, форматирования и анализа строк.
    """

    def capitalize(self, string: str) -> str:
        """Возвращает строку с заглавной буквы."""
        if not string:
            return ""
        return string.capitalize()

    def trim(self, string: str) -> str:
        """Удаляет пробелы в начале и конце строки."""
        if not string:
            return ""
        return string.strip()

    def to_list(self, string: str, delimiter: str = ",") -> list:
        """Преобразует строку в список по указанному разделителю."""
        if not string:
            return []
        return [item.strip() for item in string.split(delimiter)]

    def contains(self, string: str, substring: str) -> bool:
        """Проверяет, содержит ли строка подстроку."""
        if not string or not substring:
            return False
        return substring in string

    def delete_symbol(self, string: str, symbol: str) -> str:
        """Удаляет все вхождения символа (или подстроки) из строки."""
        if not string or not symbol:
            return string
        return string.replace(symbol, "")

    def starts_with(self, string: str, symbol: str) -> bool:
        """Проверяет, начинается ли строка с указанного символа."""
        if not string or not symbol:
            return False
        return string.startswith(symbol)

    def ends_with(self, string: str, symbol: str) -> bool:
        """Проверяет, заканчивается ли строка указанным символом."""
        if not string or not symbol:
            return False
        return string.endswith(symbol)

    def is_empty(self, string: str) -> bool:
        """Проверяет, пустая ли строка или состоит только из пробелов."""
        return not string or string.strip() == ""

    def list_to_string(self, lst: list, joiner: str = ", ") -> str:
        """Преобразует список в строку, объединяя элементы через разделитель."""
        if not lst:
            return ""
        return joiner.join(map(str, lst))

    def are_equal(self, str1: str, str2: str) -> bool:
        """Сравнивает две строки (с учётом пробелов и регистра)."""
        return str1 == str2

    def are_equal_ignore_case(self, str1: str, str2: str) -> bool:
        """Сравнивает строки без учёта регистра."""
        if not str1 and not str2:
            return True
        if not str1 or not str2:
            return False
        return str1.lower() == str2.lower()

    def count_substring(self, string: str, substring: str) -> int:
        """Считает количество вхождений подстроки в строку."""
        if not string or not substring:
            return 0
        return string.count(substring)
