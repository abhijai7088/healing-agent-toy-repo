import pytest
from app.calc import add, safe_div

def test_add():
    assert add(2, 3) == 5

def test_safe_div_normal():
    assert safe_div(10, 2) == 5

def test_safe_div_zero():
    with pytest.raises(ZeroDivisionError):
        safe_div(10, 0)
