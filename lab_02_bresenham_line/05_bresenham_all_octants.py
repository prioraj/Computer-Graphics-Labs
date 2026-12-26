import matplotlib.pyplot as plt


def bresenham_all(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy
    xs, ys = [], []
    while True:
        xs.append(x1)
        ys.append(y1)
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy
    return xs, ys


lines = [
    (0, 0, 8, 3),
    (0, 0, 3, 8),
    (0, 0, -3, 8),
    (0, 0, -8, 3),
    (0, 0, -8, -3),
    (0, 0, -3, -8),
    (0, 0, 3, -8),
    (0, 0, 8, -3),
]
for x1, y1, x2, y2 in lines:
    xs, ys = bresenham_all(x1, y1, x2, y2)
    plt.plot(xs, ys, marker="o", markersize=4)
plt.title("Bresenham All 8 Octants")
plt.xlabel("X")
plt.ylabel("Y")
plt.gca().set_aspect("equal")
plt.grid(True)
plt.show()
