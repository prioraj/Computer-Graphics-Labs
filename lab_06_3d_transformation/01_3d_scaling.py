import numpy as np


def scale_point(point, sx, sy, sz):
    s = np.array([
        [sx, 0, 0, 0],
        [0, sy, 0, 0],
        [0, 0, sz, 0],
        [0, 0, 0, 1],
    ], dtype=float)
    return s @ point


x, y, z = map(float, input().split())
sx, sy, sz = map(float, input().split())
p = np.array([x, y, z, 1.0])
print("Original:", p[:3])
print("Scaled:", scale_point(p, sx, sy, sz)[:3])
