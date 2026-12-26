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


segments = [(1, 1, 9, 1), (9, 1, 9, 7), (9, 7, 1, 7), (1, 7, 1, 1), (1, 1, 9, 7)]
for x1, y1, x2, y2 in segments:
    xs, ys = bresenham_all(x1, y1, x2, y2)
    plt.plot(xs, ys, marker="o")
plt.title("Multiple Lines Using Bresenham")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
