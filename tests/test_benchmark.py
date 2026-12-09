from algos.benchmark import benchmark
from algos.constants import SORTS


def test_benchmark():
    for sort in SORTS:
        mas = [3, 2, 1]

        assert benchmark(sort, mas) >= 0
        assert mas == [3, 2, 1]
