import pytest
import numpy as np

from day11.iris_numpy import fit_centroids_np, load_iris
from day05.iris_analysis import load_csv
from day08.models import NearestCentroidClassifier

def test_load_iris_shapes():
    X, y = load_iris("day05/iris.csv")
    fit_centroids_np(X, y)
    assert X.shape == (150, 4)
    assert y.shape == (150,)
    assert X.dtype == float

def test_setosa_centroid():
    _, rows = load_csv("day05/iris.csv")
    raw = np.array(rows)
    X = raw[:, :4].astype(float)
    y = raw[:, -1]
    _, centroids = fit_centroids_np(X, y)
    np.testing.assert_allclose(centroids[0], [5.006, 3.428, 1.462, 0.246], err_msg="It is not the same")

def test_matches_old_classifier():
    _, rows = load_csv("day05/iris.csv")
    X, y = load_iris("day05/iris.csv")
    species, centroids = fit_centroids_np(X, y)

    old = NearestCentroidClassifier().fit(rows)

    for i, name in enumerate(species):
        np.testing.assert_allclose(old.centroids[name], centroids[i])

def test_fit_centroids_np_err():
    with pytest.raises(ValueError, match="mismatch"):
        fit_centroids_np(np.array([1, 2, 3]), np.array([4, 5]))