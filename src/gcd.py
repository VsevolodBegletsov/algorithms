import sys


def check_error(x: int, y: int) -> None:
    """Проверка типа данных аргументов"""
    if not isinstance(x, int) or not isinstance(y, int):
        raise TypeError("Неподдерживаемый тип данных")


def gcd_iter(x: int, y: int) -> int:
    """Итерационный поиск НОД"""
    check_error(x, y)
    while y:
        x, y = y, x % y
    return abs(x)


def gcd_rec(x: int, y: int, depth: int = 0) -> int:
    """Рекурсивный поиск НОД"""
    check_error(x, y)
    if depth >= sys.getrecursionlimit():
        raise RecursionError("Достигнут предел рекурсии")
    if y == 0:
        return abs(x)
    return gcd_rec(y, x % y, depth + 1)
