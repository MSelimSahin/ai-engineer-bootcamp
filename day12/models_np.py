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
        pass