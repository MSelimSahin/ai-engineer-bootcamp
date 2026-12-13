import numpy as np

from day11.iris_numpy import fit_centroids_np

class KNNClassifierNP:

    def __init__(self, k=3):
        if not isinstance(k, int) or k <= 0:
            raise ValueError(f"k must be a positive integer, got {k}")
        self.k = k
        self.X = None
        self.y = None

    def fit(self, X, y):
        if len(X) != len(y):
            raise ValueError(f"Length mismatch: {len(X)} vs {len(y)}")
        self.X = X
        self.y = y
        return self

    def predict(self, x):
        if self.X is None or self.y is None:
            raise RuntimeError("Model is not fitted yet. Call fit() first.")
        distances = np.sqrt(((self.X - x) ** 2).sum(axis=1))
        k_idx = np.argsort(distances, kind="stable")[:self.k]
        k_labels = self.y[k_idx]
        u, c = np.unique(k_labels, return_counts=True)
        return u[c.argmax()]

    def score(self, X, y):
        predictions_list = [self.predict(x) for x in X]
        predictions = np.array(predictions_list)
        return (predictions == y).mean()

    def __repr__(self):
        return f"KNNClassifierNP(k={self.k})"

class NearestCentroidNP:

    def __init__(self):
        self.species = None
        self.centroids = None

    def fit(self, X, y):
        self.species, self.centroids = fit_centroids_np(X, y)
        return self

    def predict(self, x):
        if self.species is None or self.centroids is None:
            raise RuntimeError("Model is not fitted yet. Call fit() first.")
        distances = np.sqrt(((self.centroids - x) ** 2).sum(axis=1))
        closest_idx = np.argmin(distances)
        return self.species[closest_idx]

    def score(self, X, y):
        predictions_list = [self.predict(x) for x in X]
        predictions = np.array(predictions_list)
        return (predictions == y).mean()

    def __repr__(self):
        return "NearestCentroidNP()"