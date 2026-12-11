import pytest
from phase1_exam.inventory import Inventory, OutOfStockError, chunks

def test_add():
    inv = Inventory()
    inv.add("a", 3)
    assert inv.stock == {"a": 3}

def test_add_error():
    inv = Inventory()
    with pytest.raises(ValueError, match="positive"):
        inv.add("a", -1)

def test_add_twice():
    inv = Inventory()
    inv.add("a", 2).add("a", 3)
    assert inv.stock["a"] == 5

def test_add_invalid_qty():
    inv = Inventory()
    for bad in [0, -1, 1.5, "3"]:
        with pytest.raises(ValueError, match="integer"):
            inv.add("a", bad)

def test_remove():
    inv = Inventory()
    with pytest.raises(KeyError, match="defined"):
        inv.remove("a", 10)

def test_remove_stock():
    inv = Inventory()
    inv.add("a", 3)
    with pytest.raises(OutOfStockError, match="stock"):
        inv.remove("a", 5)

def test_remove_subtracting():
    inv = Inventory()
    inv.add("a", 5)
    inv.remove("a", 2)
    assert inv.stock["a"] == 3

def test_remove_zero():
    inv = Inventory()
    inv.add("a", 3)
    inv.remove("a", 3)
    assert inv.stock == {}

def test_remove_invalid_qty():
    inv = Inventory()
    inv.add("a", 5)
    for bad in [0, -2, 1.5, "3"]:
        with pytest.raises(ValueError, match="integer"):
            inv.remove("a", bad)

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
    with pytest.raises(ValueError, match="positive"):
        next(chunks(items, 0))

def test_chunks_working():
    assert next(chunks([1, 2, 3], 1)) == [1]