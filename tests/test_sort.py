import pytest

from algos.constants import SORTS
from algos.sort import quick_select


def test_empty_list():
    for sort in SORTS:
        assert sort([]) == []


def test__almost_empty_list():
    for sort in SORTS:
        assert sort([67]) == [67]


def test_sort_sorted():
    for sort in SORTS:
        assert sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_sort_reversed():
    for sort in SORTS:
        assert sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_sort_duplicate():
    for sort in SORTS:
        assert sort([1, 1, 6, 6, 3, 3, 5, 2, 3, 1]) == [1, 1, 1, 2, 3, 3, 3, 5, 6, 6]


def test_sort():
    for sort in SORTS:
        assert sort([2, 4, 1, 3, 5]) == [1, 2, 3, 4, 5]


def test_sort_minus():
    for sort in SORTS:
        assert sort([-2, 4, -1, 3, 5]) == [-2, -1, 3, 4, 5]


def test_type_error():
    for sort in SORTS:
        with pytest.raises(TypeError):
            assert sort([26, "MAI"])


def test_quick_select():
    assert quick_select([1, 2, 3, 4, 5], 3) == 3
    assert quick_select([5], 1) == 5
    assert quick_select([2, 2, 2], 2) == 2


def test_quick_select_error():
    with pytest.raises(ValueError):
        quick_select([1, 2, 3], 0)

    with pytest.raises(ValueError):
        quick_select([1, 2, 3, 4, 5], 67)
