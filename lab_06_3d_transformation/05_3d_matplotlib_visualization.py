import numpy as np
import matplotlib.pyplot as plt


def transform_cube(vertices):
    t = np.array([
        [1, 0, 0, 2],
        [0, 1, 0, 1],
        [0, 0, 1, 1],
        [0, 0, 0, 1],
    ], dtype=float)
    s = np.array([
        [1.5, 0, 0, 0],
        [0, 1.5, 0, 0],
        [0, 0, 1.5, 0],
        [0, 0, 0, 1],
    ], dtype=float)
    a = np.radians(35)
    rz = np.array([
        [np.cos(a), -np.sin(a), 0, 0],
        [np.sin(a), np.cos(a), 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ], dtype=float)
    m = t @ rz @ s
    return np.array([m @ v for v in vertices])


def draw_edges(ax, pts, edges, color, label):
    for idx, (i, j) in enumerate(edges):
        xs = [pts[i, 0], pts[j, 0]]
        ys = [pts[i, 1], pts[j, 1]]
        zs = [pts[i, 2], pts[j, 2]]
        ax.plot(xs, ys, zs, color=color, label=label if idx == 0 else None)


cube = np.array([
    [0, 0, 0, 1],
    [1, 0, 0, 1],
    [1, 1, 0, 1],
    [0, 1, 0, 1],
    [0, 0, 1, 1],
    [1, 0, 1, 1],
    [1, 1, 1, 1],
    [0, 1, 1, 1],
], dtype=float)

edges = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7),
]

moved = transform_cube(cube)
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")
draw_edges(ax, cube, edges, "blue", "Original")
draw_edges(ax, moved, edges, "red", "Transformed")
ax.scatter(cube[:, 0], cube[:, 1], cube[:, 2], color="blue")
ax.scatter(moved[:, 0], moved[:, 1], moved[:, 2], color="red")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("3D Cube Transformation")
ax.legend()
plt.show()
