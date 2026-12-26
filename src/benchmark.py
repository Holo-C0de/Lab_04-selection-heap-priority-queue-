"""Бенчмарк сортировок."""

import csv
import time
from collections.abc import Callable

from .generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from .sorts import heap_sort, selection_sort

SIZES = [100, 1000, 10000]  # размеры входов
REPEATS = 5  # повторы
SEED = 42  # размеры входов

# Словари -------------------------------
# имя генератора -> функция-генератор
GENERATORS = {
    "random": generate_random,
    "sorted": generate_sorted,
    "reversed": generate_reversed,
    "nearly_sorted": generate_nearly_sorted,
    "duplicates": generate_duplicates,
}
# имя сортировки -> (функция, строка сложности)
SORTERS = {
    "selection": (selection_sort, "O(n^2)"),
    "heap": (heap_sort, "O(n log n)"),
}
# Словари -------------------------------


def measure(sort_func: Callable, data: list[int], repeats: int = REPEATS) -> float:
    """Среднее время сортировки за кол-во повторов (вход вне замера, копия на повтор)."""
    total = 0.0
    for _ in range(repeats):
        copy = data.copy()  # независимая копия на каждый повтор
        start = time.perf_counter()  # старт таймера
        sort_func(copy)  # сортировка, которая замеряется
        total += time.perf_counter() - start  # стоп таймера + накопление
    return total / repeats


def run_benchmark() -> list[dict]:
    """Прогоняет все комбинации и печатает строки."""
    arr = []
    for gen_name, gen_func in GENERATORS.items():
        for size in SIZES:
            # Генерация входа ДО замера — не входит в измеряемое время
            data = gen_func(size, seed=SEED)
            for sort_name, (sort_func, coml) in SORTERS.items():
                av = measure(sort_func, data)
                # Строка отчета
                row = {
                    "generator": gen_name,
                    "size": size,
                    "sort": sort_name,
                    "complexity": coml,
                    "avg_time_sec": round(av, 6),
                }
                arr.append(row)

                print(f"{gen_name} | {size} | {sort_name} | {av:.6f} сек")

    return arr


def save_csv(rows: list[dict], path: str = "benchmark_results.csv") -> None:
    """Сохраняет результаты в CSV отчёт."""
    fields = ["generator", "size", "sort", "complexity", "avg_time_sec"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def save_markdown(rows: list[dict], path: str = "benchmark_results.md") -> None:
    """Сохраняет результаты в Markdown-таблицу на русском."""
    lines = [
        "| Генератор | Размер | Сортировка | Сложность | Среднее время, с |",
        "|---|---:|---|---|---:|",
    ]
    for r in rows:
        lines.append(
            f"| {r['generator']} | {r['size']} | {r['sort']} | "
            f"{r['complexity']} | {r['avg_time_sec']:.6f} |"
        )
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    results = run_benchmark()
    save_csv(results)
    save_markdown(results)
    print("Готово: benchmark_results.csv, benchmark_results.md")
