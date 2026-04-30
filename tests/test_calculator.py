from src.calculator import add
from src.calculator import sub

def test_add():
    assert add(1, 2) == 3
    assert add(-2, 2) == 0
    assert add(0, 0) == 0

def test_sub():
    assert sub(5,3) == 2
    assert sub(2,2) == 0
    assert sub(0,0) == 0
    assert sub(-2,2) == -4