from algos.constants import GENERATORS, SEED
from algos.generation import (
    almost_sort_list,
    dub_list,
    random_list,
    sort_list,
    sorted_flip_list,
)


def test_gen():
    for generator in GENERATORS:
        assert len(generator(100)) == 100


def test_seed():
    for generator in (random_list, almost_sort_list, dub_list):
        assert generator(100, seed=SEED) == generator(100, seed=SEED)


def test_empty():
    for generator in GENERATORS:
        assert generator(0) == []


def test_random():
    mas = random_list(100, seed=SEED)
    assert all(-5200 <= x <= 6700 for x in mas)

def test_sort_list():
    assert sort_list(6) == [0,1,2,3,4,5]

def test_sorted_flip_list():
    assert sorted_flip_list(6) == [5,4,3,2,1,0]

def test_dub_list():
    mas = dub_list(67, seed=SEED)
    assert all(1 <= x <= 4 for x in mas)
