class OutOfStockError(Exception):
    pass

class Inventory:

    def __init__(self):
        self.dict = {}

    def add(self, name, qty):
        if qty < 0:
            raise ValueError("Number must be positive.")
        if name in self.dict:
            self.dict[name] = qty
        else:
            self.dict.update({name: qty})
        return self

    def remove(self, name, qty):
        if name not in self.dict:
            raise KeyError("Name is not defined yet.")
        if self.dict[name] < qty:
            raise OutOfStockError("Not enough stock for given number.")
        if self.dict[name] == 0:
            self.dict.pop(name)

    def total(self):
        result = 0
        for _, v in self.dict.items():
            result += v
        return result

    def low_stock(self, threshold):
        lowers = [k for k, v in self.dict.items() if threshold > v]
        return sorted(lowers)

    def __repr__(self):
        return f"Inventory(names={self.dict.keys()!r}, pieces={self.dict.values()!r})"

def chunks(items, size):
    if size <= 0:
        raise ValueError("Size must be a positive integer.")
    for i in range(0, len(items), size):
        yield items[i:i + size]

if __name__ == "__main__":
    inv = Inventory()
    print(inv.add("a", 2).add("b", 3))
    for k, v in inv.dict.items():
        print(f"{k}: {v}")
    print(inv.__repr__())
    print(inv.total())
    print(inv.low_stock(5))
    list(chunks([1, 2, 3, 4, 5, 6], 0))