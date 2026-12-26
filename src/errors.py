class AlgoPackageError(Exception):
    """Базовое исключение для всех ошибок пакета."""


class InvalidTypeError(AlgoPackageError, TypeError):
    """Передан недопустимый тип данных."""


class InvalidValueError(AlgoPackageError, ValueError):
    """Передано недопустимое значение при правильном типе."""


class EmptyStructureError(AlgoPackageError, LookupError):  # если pop у пустой очереди
    """Попытка извлечь или посмотреть элемент в пустой структуре."""
