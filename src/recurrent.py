"""НОД"""

from .errors import InvalidTypeError, InvalidValueError


def _validate(a: int, b: int) -> None:
    """Проверяет, что a и b — неотрицательные int (не bool)."""
    if isinstance(a, bool) or isinstance(b, bool):
        raise InvalidTypeError("Аргументы НОД не могут быть bool")
    if not isinstance(a, int) or not isinstance(b, int):
        raise InvalidTypeError("Переданные элементы должены быть: int")
    if a < 0 or b < 0:
        raise InvalidValueError("Переданные аргументы НОД не могут быть отрицательными")


def gcd_iterative(a: int, b: int) -> int:
    """Итеративный алгоритм Евклида."""
    _validate(a, b)
    while b != 0:
        a, b = b, a % b
    return a


def gcd_recursive(a: int, b: int) -> int:
    """Рекурсивный алгоритм Евклида."""
    _validate(a, b)
    if b == 0:
        return a

    return gcd_recursive(b, a % b)
