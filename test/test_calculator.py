from src.calculator import add_func, sub_func


def test_add_func():
    assert add_func(1, 2) == 3


def test_sub_func():
    assert sub_func(5, 3) == 2