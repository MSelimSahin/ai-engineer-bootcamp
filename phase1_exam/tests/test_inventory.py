import pytest
from phase1_exam.inventory import Inventory, OutOfStockError, chunks

def test_add():
    inv = Inventory()
    inv.add("a", 3)
    assert inv.dict == {"a": 3}

def test_add_error():
    inv = Inventory()
    with pytest.raises(ValueError):
        inv.add("a", -1)

def test_remove():
    inv = Inventory()
    with pytest.raises(KeyError):
        inv.remove("a", 10)

def test_remove_stock():
    inv = Inventory()
    inv.add("a", 3)
    with pytest.raises(OutOfStockError):
        inv.remove("a", 5)

def test_total():
    inv = Inventory()
    inv.add("a", 3).add("b", 3)
    assert inv.total() == 6

def test_low_stock():
    inv = Inventory()
    inv.add("a", 3).add("b", 2)
    assert inv.low_stock(4) == ["a", "b"]

def test_chunks():
    items = [1, 2, 3]
    with pytest.raises(ValueError):
        next(chunks(items, 0))

def test_chunks_working():
    assert next(chunks([1, 2, 3], 1)) == [1]