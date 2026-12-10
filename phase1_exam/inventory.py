class OutOfStockError(Exception):
    pass

class Inventory:

    def __init__(self):
        self.stock = {}

    def add(self, name, qty):
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("Number must be a positive integer.")
        if name in self.stock:
            self.stock[name] += qty
        else:
            self.stock.update({name: qty})
        return self

    def remove(self, name, qty):
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("Number must be a positive integer.")
        if name not in self.stock:
            raise KeyError("Name is not defined yet.")
        if self.stock[name] < qty:
            raise OutOfStockError("Not enough stock for given number.")
        self.stock[name] -= qty
        if self.stock[name] == 0:
            self.stock.pop(name)

    def total(self):
        result = 0
        for _, v in self.stock.items():
            result += v
        return result

    def low_stock(self, threshold):
        lowers = [k for k, v in self.stock.items() if threshold > v]
        return sorted(lowers)

    def __repr__(self):
        return f"Inventory(names={self.stock.keys()!r}, pieces={self.stock.values()!r})"

def chunks(items, size):
    if size <= 0:
        raise ValueError("Size must be a positive integer.")
    for i in range(0, len(items), size):
        yield items[i:i + size]

if __name__ == "__main__":
    inv = Inventory()
    print(inv.add("a", 2).add("b", 3))
    for k, v in inv.stock.items():
        print(f"{k}: {v}")
    print(inv.__repr__())
    print(inv.total())
    print(inv.low_stock(5))
    list(chunks([1, 2, 3, 4, 5, 6], 1))
    inv.remove("b", 1)
    print(inv.total())
    