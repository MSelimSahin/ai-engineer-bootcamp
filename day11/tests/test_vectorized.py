import pytest
from day11.vectorized import mean, variance, std, dot, distance, min_max_scale, count_above
import numpy as np
from day04 import stats

@pytest.mark.parametrize("values, expected", [
    ([1, 2, 3], 2.0),
    ([10], 10.0),
    ([-1, 1], 0.0),
])
def test_mean(values, expected):
    assert mean(np.array(values)) == pytest.approx(expected)

@pytest.mark.parametrize("values, expected", [
    ([2, 4, 4, 4, 5, 5, 7, 9], 4.0),
    ([1, 2, 3], 2 / 3),
])
def test_variance(values, expected):
    assert variance(np.array(values)) == pytest.approx(expected)

@pytest.mark.parametrize("values, expected", [
    ([1, 2, 3], (2 / 3) ** 0.5),
    ([2, 4, 4, 4, 5, 5, 7, 9], 2.0),
])
def test_std(values, expected):
    assert std(np.array(values)) == pytest.approx(expected)

@pytest.mark.parametrize("a, b, expected", [
    ([1, 2, 3], [4, 5, 6], 32.0),
    ([1, 0], [0, 1], 0.0),
    ([2], [3], 6.0),
])
def test_dot(a, b, expected):
    assert dot(np.array(a), np.array(b)) == pytest.approx(expected)

@pytest.mark.parametrize("a, b, expected", [
    ([0, 0], [3, 4], 5.0),
    ([0, 0, 0, 0], [1, 1, 1, 1], 2.0),
    ([1, 2, 3, 4], [1, 2, 3, 4], 0.0),
])
def test_distance(a, b, expected):
    assert distance(np.array(a), np.array(b)) == pytest.approx(expected)

@pytest.mark.parametrize("values, expected", [
    ([10, 20, 30], [0., 0.5, 1.]),
    ([[1, 100], [3, 300], [5, 200]], [[0, 0], [0.5, 1], [1, 0.5]])
])
def test_min_max_scale(values, expected):
    np.testing.assert_allclose(min_max_scale(np.array(values)), expected)

@pytest.mark.parametrize("a, threshold, expected", [
    ([1, 5, 3, 8, 2], 3, 2),
    ([1, 2, 3], 10, 0),
    ([4, 5, 6], 0, 3),
    ([-2, -1, 0, 1], -1, 2),
    ([], 5, 0),
])
def test_count_above(a, threshold, expected):
    assert count_above(np.array(a), threshold) == pytest.approx(expected)

def test_mean_edge():
    with pytest.raises(ValueError, match="empty"):
        mean(np.array([]))

def test_variance_edge():
    with pytest.raises(ValueError, match="empty"):
        variance(np.array([]))

def test_std_edge():
    with pytest.raises(ValueError, match="empty"):
        std(np.array([]))

def test_dot_mismatch_edge():
    with pytest.raises(ValueError, match="mismatch"):
        dot(np.array([1, 2]), np.array([1, 2, 3]))

def test_dot_empty_edge():
    with pytest.raises(ValueError, match="empty"):
        dot(np.array([]), np.array([]))

def test_distance_mismatch_edge():
    with pytest.raises(ValueError, match="mismatch"):
        distance(np.array([1, 2]), np.array([1, 2, 3]))

def test_min_max_same_edge():
    with pytest.raises(ValueError, match="same"):
        min_max_scale(np.array([10, 10, 10]))

def test_eq_mean():
    assert stats.mean([1, 2, 3]) == pytest.approx(mean(np.array([1, 2, 3])))

def test_eq_variance():
    assert stats.variance([1, 2, 3]) == pytest.approx(variance(np.array([1, 2, 3])))

def test_eq_std():
    assert stats.std([1, 2, 3]) == pytest.approx(std(np.array([1, 2, 3])))