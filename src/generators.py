import random

from .errors import InvalidTypeError, InvalidValueError


def _check_size(size: int) -> None:
    """Проверяет, что size — неотрицательный int (не bool)."""
    if isinstance(size, bool):
        raise InvalidTypeError("size не может быть bool")
    if not isinstance(size, int):
        raise InvalidTypeError("size должен быть int")
    if size < 0:
        raise InvalidValueError("size должен быть неотрицательным")


def generate_random(size: int, seed: int | None = None) -> list[int]:
    """Случайный список целых чисел."""
    # seed стартовое число для генератора
    _check_size(size)
    rng = random.Random(seed)
    return [rng.randint(-1000, 1000) for _ in range(size)]


def generate_sorted(size: int, seed: int | None = None) -> list[int]:
    """Отсортированный по возрастанию список."""
    _check_size(size)
    rng = random.Random(seed)
    return sorted(rng.randint(-1000, 1000) for _ in range(size))


def generate_reversed(size: int, seed: int | None = None) -> list[int]:
    """Отсортированный по убыванию список."""
    return generate_sorted(size, seed)[::-1]


def generate_nearly_sorted(size: int, seed: int | None = None) -> list[int]:
    _check_size(size)
    rng = random.Random(seed)  # для перестановок
    arr = generate_sorted(size, seed)
    # кол-во перестановок
    swaps = max(1, size // 10) if size > 1 else 0
    for _ in range(swaps):
        i = rng.randint(0, size - 2)  # индекс пары
        arr[i], arr[i + 1] = arr[i + 1], arr[i]
    return arr


def generate_duplicates(size: int, seed: int | None = None) -> list[int]:
    """Много дубликатов: значения берутся из маленького пула."""
    _check_size(size)
    rng = random.Random(seed)  # для перестановок
    pool = [rng.randint(-10, 10) for _ in range(5)]  # т.к 5 чисел, будет много повторов
    return [rng.choice(pool) for _ in range(size)]
