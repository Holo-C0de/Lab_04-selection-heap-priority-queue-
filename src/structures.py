from .errors import EmptyStructureError
from .sorts import _sift_down


class PriorityQueue:
    """Очередь с приоритетом на основе max-кучи."""

    def __init__(self) -> None:
        self._heap = []  # куча

    def __len__(self) -> int:
        return len(self._heap)

    def __bool__(self) -> bool:  # проверка,что очередь не пуста
        return bool(self._heap)

    def peek(self):
        """Возвращает элемент с максимальным приоритетом, не удаляя его.

        Исключения:
            EmptyStructureError: если очередь пуста.
        """
        if not self._heap:
            raise EmptyStructureError("Очередь с приоритетом пуста")
        return self._heap[0]  # В max-куче максимум всегда лежит в начале корня

    def push(self, item) -> None:
        """
        поднятие нового элемента вверх, пока он больше родителя
        """
        self._heap.append(item)
        index = len(self._heap) - 1  # индекс нового элемента в куче

        while index > 0:  # пока не дошли до корня, поднятие вверх
            parent = (index - 1) // 2  # находим родителя
            if self._heap[index] > self._heap[parent]:  # если елемент больше родителя
                self._heap[index], self._heap[parent] = (
                    self._heap[parent],
                    self._heap[index],
                )
                index = parent  # поднять на место родителя
            else:
                break

    def pop(self):
        """Извлекает и возвращает элемент с максимальным приоритетом."""
        if len(self._heap) == 0:
            raise EmptyStructureError("Очередь пуста")
        max_el = self._heap[0]  # максимум
        last_el = self._heap.pop()  # последний элемент
        if len(self._heap) != 0:
            self._heap[0] = last_el
            # восстановление кучи
            _sift_down(self._heap, 0, len(self._heap))
        return max_el
