from collections.abc import Callable, Iterable
from typing import TypeVar

from .errors import InvalidTypeError

Elem = TypeVar("Elem")  # тип элементов списка
Key_f = TypeVar("Key_f")  # тип ключа (результат функции key)


def _to_list(el: Iterable[Elem]) -> list[Elem]:
    """
    Делает и возвращает копию списка пользователя в виде `list`
    """
    if isinstance(el, (str, bytes, bool)):
        raise InvalidTypeError(
            "Ожидались итерируемые список/коллекция, а не строка/bool"
        )
    try:
        return list(el)
    except TypeError as ex:
        raise InvalidTypeError(
            "Ожидались итерируемые список/коллекция, а не строка/bool"
        ) from ex


def _make_key(key: Callable[[Elem], Key_f] | None) -> Callable[[Elem], Key_f]:
    """
    Возвращает функцию для получения ключа сравнения.
    Если key не передан, то возвращается эта же функция'
    """
    if key is None:
        return lambda x: x  # type: ignore
    if not callable(key):  # проверка, что функция не зашита, а не просто str/int
        raise InvalidTypeError("Параметр key должен быть функцией или None")
    return key


def selection_sort(
    elements: Iterable[Elem], key: Callable[[Elem], Key_f] | None = None
) -> list[Elem]:
    """Стабильная сортировка выбором. Возвращает новый список."""
    arr = _to_list(elements)
    key_func = _make_key(key)  # функция извлечения ключа
    n_len = len(arr)

    for i in range(n_len):  # минимальный эл из [i, n_len) на позиции i
        min_indx = i  # предположение,что мин элемент уже под инддексом i
        for j in range(i + 1, n_len):  # подготовка к сортировке. меньший....больший
            if key_func(arr[j]) < key_func(arr[min_indx]):  # type: ignore
                min_indx = j
        curr = arr[min_indx]
        for k in range(
            min_indx, i, -1
        ):  # сдвинуть правую часть списка вправо,чтобы вставить наименьшее знач слева
            arr[k] = arr[k - 1]
        arr[i] = curr
    return arr


def _sift_down(arr: list, root: int, end: int) -> None:
    """Просеивает элемент из root вниз в пределах [root, end),
    восстанавливая свойство max-кучи.

    Для узла root:
      левый ребёнок  = 2*root + 1
      правый ребёнок = 2*root + 2
    """
    # arr сама куча
    # root индекс, который сейчас проверяем
    # end длина кучи, не считая end. (правая граница кучи)
    while True:
        child = root * 2 + 1  # левый индекс
        if child >= end:  # нечего проверять
            break
        largest = child
        # поиск большего
        # если правый существует и больше левого
        if child + 1 < end and arr[child + 1] > arr[child]:
            largest = child + 1

        # сравнение большего с родителями (root)
        if arr[largest] > arr[root]:
            # если да, то меняются местами
            arr[root], arr[largest] = arr[largest], arr[root]
            root = largest
        else:
            break


def heap_sort(
    elements: Iterable[Elem], key: Callable[[Elem], Key_f] | None = None
) -> list[Elem]:
    """
    Сортировка (max-куча). Возвращает новый список
    """
    arr = _to_list(elements)
    key_func = _make_key(key)
    n_len = len(arr)

    if n_len <= 1:
        return arr
    # обертка элементов в кортежи ()
    items = [(key_func(v), i, v) for i, v in enumerate(arr)]

    # постройка кучи. #есть дети (индексы 0 .. n_len//2 - 1), справа налево
    for start in range(n_len // 2 - 1, -1, -1):
        _sift_down(items, start, n_len)

    # нахождение максимумов
    for end in range(n_len - 1, 0, -1):
        items[0], items[end] = items[end], items[0]
        _sift_down(items, 0, end)
    return [val for _, _, val in items]
