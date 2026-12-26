import random

import pytest

from src.errors import EmptyStructureError, InvalidTypeError, InvalidValueError
from src.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from src.recurrent import gcd_iterative, gcd_recursive
from src.sorts import heap_sort, selection_sort
from src.structures import PriorityQueue

SORTERS = [selection_sort, heap_sort]


# --- Сортировки ---
@pytest.mark.parametrize("sort_func", SORTERS)
@pytest.mark.parametrize(
    "data",
    [
        [],
        [42],
        [-5],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, -1, 2, 2, 0, -1],
        [0, 0, 0, 0],
    ],
)
def test_sort_edge_cases(sort_func, data):
    original = data.copy()
    result = sort_func(data)
    assert result == sorted(original)
    assert data == original  # вход не мутируется


@pytest.mark.parametrize("sort_func", SORTERS)
def test_sort_random(sort_func):
    rng = random.Random(123)
    for _ in range(15):
        data = [rng.randint(-100, 100) for _ in range(rng.randint(0, 40))]
        assert sort_func(data) == sorted(data)


@pytest.mark.parametrize("sort_func", SORTERS)
def test_sort_key(sort_func):
    words = ["bbb", "a", "cc", "dddd"]
    assert sort_func(words, key=len) == ["a", "cc", "bbb", "dddd"]


@pytest.mark.parametrize("sort_func", SORTERS)
def test_sort_invalid_type(sort_func):
    with pytest.raises(InvalidTypeError):
        sort_func("abc")
    with pytest.raises(InvalidTypeError):
        sort_func(123)
    with pytest.raises(InvalidTypeError):
        sort_func([1, 2], key=5)


@pytest.mark.parametrize("sort_func", SORTERS)
def test_sort_stability(sort_func):
    # Пары (значение, ключ). При равных ключах порядок должен сохраниться
    data = [("a", 1), ("b", 1), ("c", 0), ("d", 1), ("e", 0)]
    result = sort_func(data, key=lambda pair: pair[1])
    assert result == [("c", 0), ("e", 0), ("a", 1), ("b", 1), ("d", 1)]


# --- PriorityQueue ---
def test_pq_basic():
    pq = PriorityQueue()
    assert len(pq) == 0 and not pq
    for x in [3, 1, 5, 2]:
        pq.push(x)
    assert len(pq) == 4 and bool(pq)
    assert pq.peek() == 5
    assert pq.pop() == 5
    assert pq.pop() == 3
    assert pq.pop() == 2
    assert pq.pop() == 1
    assert not pq


def test_pq_empty_errors():
    pq = PriorityQueue()
    with pytest.raises(EmptyStructureError):
        pq.pop()
    with pytest.raises(EmptyStructureError):
        pq.peek()


def test_pq_invariant():
    """Инвариант max-кучи: родитель >= детей."""
    rng = random.Random(7)
    pq = PriorityQueue()
    for _ in range(50):
        pq.push(rng.randint(-100, 100))
    heap = pq._heap
    for i in range(1, len(heap)):
        parent = (i - 1) // 2
        assert heap[parent] >= heap[i]


# --- НОД ---
@pytest.mark.parametrize(
    "a,b,exp", [(48, 18, 6), (0, 5, 5), (7, 13, 1), (100, 0, 100), (0, 0, 0)]
)
def test_gcd(a, b, exp):
    assert gcd_iterative(a, b) == exp
    assert gcd_recursive(a, b) == exp


def test_gcd_invalid():
    with pytest.raises(InvalidTypeError):
        gcd_iterative(True, 5)
    with pytest.raises(InvalidTypeError):
        gcd_recursive(3.5, 2)
    with pytest.raises(InvalidValueError):
        gcd_iterative(-4, 6)
    with pytest.raises(InvalidValueError):
        gcd_recursive(4, -6)


# --- Генераторы ---
def test_generators_seed():
    gens = [
        generate_random,
        generate_sorted,
        generate_reversed,
        generate_nearly_sorted,
        generate_duplicates,
    ]
    for gen in gens:
        assert gen(20, seed=42) == gen(20, seed=42)
        assert gen(20, seed=42) != gen(20, seed=43)


def test_generators_bad_size():
    with pytest.raises(InvalidValueError):
        generate_random(-5, seed=1)
    with pytest.raises(InvalidTypeError):
        generate_sorted(True, seed=1)
