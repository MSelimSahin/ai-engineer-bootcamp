from day10.fixes import normalize, timer, check
import pytest

def test_normalize():
    assert normalize([1, 3, 5]) == [0.0, 0.5, 1.0]

def test_normalize_error():
    with pytest.raises(ValueError, match="empty"):
        normalize([])
    with pytest.raises(ValueError, match="numbers"):
        normalize([1, 1, 1])

def test_check():
    assert check([1, -5, 0, 1.5]) == [1, 1.5]

def test_check_error():
    with pytest.raises(AssertionError, match="positive"):
        check([-3, 0, -1.5])

def test_timer_returns_result():
    @timer
    def add(a, b):
        return a + b
    assert add(2, 3) == 5

def test_timer_kwargs():
    @timer
    def greet(name, punct="!"):
        return "Hi " + name + punct
    assert greet("KOC", punct='?') == "Hi KOC?"

def test_timer_error():
    @timer
    def calculate_age(birth, year=2027):
        if birth < 0:
            raise ValueError("Birth date must be positive integer")
        return year - birth
    with pytest.raises(ValueError, match="Birth"):
        calculate_age(-100)