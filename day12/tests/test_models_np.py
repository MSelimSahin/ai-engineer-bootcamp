import pytest
import numpy as np

from day05.iris_analysis import load_csv, train_test_split
from day08.models import KNNClassifier, NearestCentroidClassifier
from day12.models_np import KNNClassifierNP, NearestCentroidNP
from day11.iris_numpy import rows_to_arrays

@pytest.fixture
def iris_split():
    _, rows = load_csv("day05/iris.csv")
    train, test = train_test_split(rows)
    return train, test

@pytest.mark.parametrize("k", [1, 3, 5, 15])
def test_knn_matches_old(iris_split, k):
    train, test = iris_split
    X_train, y_train = rows_to_arrays(train)
    X_test, _ = rows_to_arrays(test)

    old = KNNClassifier(k).fit(train)
    new = KNNClassifierNP(k).fit(X_train, y_train)

    for row, x in zip(test, X_test):
        assert old.predict(row[:-1]) == new.predict(x)

def test_nc_matches_old(iris_split):
    train, test = iris_split
    X_train, y_train = rows_to_arrays(train)
    X_test, y_test = rows_to_arrays(test)

    old = NearestCentroidClassifier().fit(train)
    new = NearestCentroidNP().fit(X_train, y_train)

    for row, x in zip(test, X_test):
        assert old.predict(row[:-1]) == pytest.approx(new.predict(x))

@pytest.mark.parametrize("k, point, expected", [
    (1, [1, 1], "a"),
    (3, [1, 1], "a"),
    (3, [9, 9], "b"),
    (3, [9, 9], "b"),
])
def test_knn_working(k, point, expected):
    X = np.array([[0, 0], [0, 1], [10, 10], [10, 11]])
    y = np.array(["a", "a", "b", "b"])

    model = KNNClassifierNP(k).fit(X, y)
    assert model.predict(np.array(point)) == expected

def test_knn_predict_before_fit():
    with pytest.raises(RuntimeError, match="fit()"):
        KNNClassifierNP().predict([1, 1])

def test_nc_predict_before_fit():
    with pytest.raises(RuntimeError, match="fit()"):
        NearestCentroidNP().predict([1, 1])

def test_knn_zero():
    with pytest.raises(ValueError, match="positive"):
        KNNClassifierNP(k=0)

def test_knn_length_mismatch():
    with pytest.raises(ValueError, match="mismatch"):
        KNNClassifierNP().fit([1, 2], [3, 4, 5])

def test_nc_length_mismatch():
    with pytest.raises(ValueError, match="mismatch"):
        NearestCentroidNP().fit([1, 2], [3, 4, 5])