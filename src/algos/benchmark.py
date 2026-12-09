from collections.abc import Callable
from time import perf_counter

from algos.constants import GENERATORS, REPEATS, SEED, SIZES, SORTS
from algos.generation import (
    almost_sort_list,
    dub_list,
    random_list,
)


def benchmark(sort: Callable[[list[int]], list[int]], mas: list[int]) -> float:
    """Измерение среднего времени выполнения алгоритма сортировки

    Проходимся 6 раз считаем время начала и конца в список таймс добавляем конец - начало
    и вычисляем среднее по формуле сумма / кол-во

    """

    times = []

    for _ in range(REPEATS):
        mas_copy = mas.copy()
        start = perf_counter()
        sort(mas_copy)
        end = perf_counter()
        times.append(end - start)

    return sum(times) / len(times)


def run_benchmark() -> list[dict]:
    """Запуск бенчмарка и генератор словаря с данными"""

    result = []

    for size in SIZES:
        for generator in GENERATORS:
            if generator is random_list:
                mas = random_list(size, seed=SEED)
            elif generator is almost_sort_list:
                mas = almost_sort_list(size, seed=SEED)
            elif generator is dub_list:
                mas = dub_list(size, seed=SEED)
            else:
                mas = generator(size)

            for sort in SORTS:
                data = benchmark(sort, mas)
                res = {
                    "name": sort.__name__,
                    "generator": generator.__name__,
                    "size": size,
                    "time": data
                }
                result.append(res)

    return result


def save_auto_report(result: list[dict]) -> None:
    """Сохранение отчета в .md из данных run_benchmark"""

    with open("report.md", "w", encoding="utf-8") as file:
        file.write("## Отчет\n\n")
        file.write(f'Seed: {SEED}\n')
        file.write("Seed выставляется в ручную в constanst.py\n")
        file.write(f'Кол-во повторов {REPEATS}\n')
        file.write('Аналогично с seed\n')
        file.write("\n| Сортировка | Генератор | Размер | Время |\n")
        file.write("|---|---|---|---|\n")

        file.writelines(f"|{row['name']} | {row['generator']} |"
                f" {row['size']} | {row['time']:.5f} |\n" for row in result)

        file.write("## Примерная сложность\n")
        file.write('Selection sort: O(n^2)\n')
        file.write('Quick sort: O(n log n) в среднем \n')


if __name__ == '__main__':
    results = run_benchmark()
    save_auto_report(results)
