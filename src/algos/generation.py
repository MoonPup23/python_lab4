import random


def random_list(n: int, min_size: int = -5200, max_size: int = 6700, seed: int | None = None) -> list[int]:
    """Генератор рандомных чисел"""

    gen = random.Random(seed)
    return [gen.randint(min_size, max_size) for i in range(n)]


def sort_list(n: int) -> list[int]:
    """Генератор отсортированного списка"""

    return [i for i in range(n)]


def sorted_flip_list(n: int) -> list[int]:
    """Генератор обратного отсортированного списка"""

    return sort_list(n)[::-1]


def almost_sort_list(n: int, seed: int | None = None) -> list[int]:
    """Генератор почти отсортированного списка
    Процент случайных перестановок 6.7
    """

    gen = random.Random(seed)
    mas = sort_list(n)

    change = n * 67 // 1000

    for i in range(change):
        first, second = gen.sample(range(n), 2)

        value = mas[first]
        mas[first] = mas[second]
        mas[second] = value

    return mas


def dub_list(n: int, seed: int | None = None) -> list[int]:
    """Генератор списка с дубликатами
    значения, которые будут повторяться заданы уже: от 1 до 4
    """

    return random_list(n, 1, 4, seed)
