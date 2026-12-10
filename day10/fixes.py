import time
# exam corrections
# C2)
def normalize(values: list) -> list:
    if values == []:
        raise ValueError("Values must not be empty")
    lo, hi = min(values), max(values)
    if hi == lo:
        raise ValueError("Values must not be same numbers")
    results = [(v - lo) / (hi - lo) for v in values]
    return results

# C3)
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        value = func(*args, **kwargs)
        print(time.perf_counter() - start)
        return value
    return wrapper

# C4)
def check(items):
    positives = [x for x in items if x > 0]
    assert len(positives) > 0, "no positive items"
    return positives
