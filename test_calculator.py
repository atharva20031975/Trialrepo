import pytest
from calculator import add, divide

def test_add():
    assert add(3, 4) == 7

def test_divide():
    assert divide(10, 2) == 5

def test_divide_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
