import numpy as np

from day05.iris_analysis import load_csv

def rows_to_arrays(rows):
    raw = np.array(rows)
    X = raw[:, :-1].astype(float)
    y = raw[:, -1]
    return X, y

def load_iris(path):
    _, rows = load_csv(path)
    return rows_to_arrays(rows)

def fit_centroids_np(X, y):
    if len(X) != len(y):
        raise ValueError(f"Length mismatch {len(X)} vs {len(y)}")
    species = np.unique(y)
    centroids_list = [X[y == specie].mean(axis=0) for specie in species]
    centroids = np.array(centroids_list)
    return species, centroids

if __name__ == "__main__":
    X, y = load_iris("day05/iris.csv")
    mask = y == "setosa"
    species, centroids = fit_centroids_np(X, y)
    
    print(f"X: {X.shape} {X.dtype}")
    print(f"y: {y.shape}")
    print(f"setosa mask: {mask.shape} -> True count: {mask.sum()}")
    print(f"X[mask]: {X[mask].shape}")
    print(f"setosa centroid: {X[mask].mean(axis=0).shape}")
    print(f"centroids: {centroids.shape}")