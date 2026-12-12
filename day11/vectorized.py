import numpy as np

err_msg = "Values must not be empty"
def mean(values):
    if values.size == 0:
        raise ValueError(err_msg)
    result = values.sum() / len(values)
    return result

def variance(values):
    if values.size == 0:
        raise ValueError(err_msg)
    calculated_mean = mean(values)
    total = ((values - calculated_mean) ** 2).sum()
    result = total / len(values)
    return result

def std(values):
    if values.size == 0:
        raise ValueError(err_msg)
    result = variance(values) ** 0.5
    return result

def dot(a, b):
    if len(a) != len(b):
        raise ValueError(f"Length mismatch: {len(a)} vs {len(b)}")
    if len(a) == 0 or len(b) == 0:
        raise ValueError(err_msg)
    result = (a * b).sum()
    return result

def distance(a, b):
    if len(a) != len(b):
        raise ValueError(f"Length mismatch: {len(a)} vs {len(b)}")
    result = ((b - a) ** 2).sum()
    total = result ** 0.5
    return total

def min_max_scale(X):
    minimum = X.min(axis=0)
    maximum = X.max(axis=0)
    diff = maximum - minimum
    if np.any(diff == 0):
        raise ValueError("min and max must not be the same")
    result = (X - minimum) / diff
    return result

def count_above(a, threshold):
    result = a[a > threshold]
    return result

print(count_above(np.array([1, 5, 3, 8, 2]), 3))