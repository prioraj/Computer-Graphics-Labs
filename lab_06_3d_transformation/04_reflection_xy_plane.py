import numpy as np


def reflect_xy(points):
    r = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, -1, 0],
        [0, 0, 0, 1],
    ], dtype=float)
    return np.array([r @ p for p in points])


cube = np.array([
    [0, 0, 1, 1],
    [1, 0, 1, 1],
    [1, 1, 1, 1],
    [0, 1, 1, 1],
    [0, 0, 2, 1],
    [1, 0, 2, 1],
    [1, 1, 2, 1],
    [0, 1, 2, 1],
], dtype=float)

mirrored = reflect_xy(cube)
print("Original:")
print(cube[:, :3])
print("Reflected XY:")
print(mirrored[:, :3])
