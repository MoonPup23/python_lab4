import pytest

from algos.fibonachi import fibonacci_iterative, fibonacci_recursive


def test_fibonacci_recursive():
    assert fibonacci_recursive(0) == 0
    assert fibonacci_recursive(1) == 1
    assert fibonacci_recursive(6) == 8
    assert fibonacci_recursive(7) == 13

def test_fibonacci_iterative():
    assert fibonacci_iterative(0) == 0
    assert fibonacci_iterative(1) == 1
    assert fibonacci_iterative(6) == 8
    assert fibonacci_iterative(7) == 13


def test_error_negative_num():
    with pytest.raises(ValueError):
        fibonacci_iterative(-2)

    with pytest.raises(ValueError):
        fibonacci_recursive(-1)


def test_type_n():
    with pytest.raises(TypeError):
        fibonacci_iterative("1")

    with pytest.raises(TypeError):
        fibonacci_recursive(6.7)
