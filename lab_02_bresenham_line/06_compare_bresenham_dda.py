import matplotlib.pyplot as plt


def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = float(x1), float(y1)
    xs, ys = [], []
    for _ in range(int(steps) + 1):
        xs.append(round(x))
        ys.append(round(y))
        x += x_inc
        y += y_inc
    return xs, ys


def bresenham(x1, y1, x2, y2):
    x, y = x1, y1
    dx = x2 - x1
    dy = y2 - y1
    d = 2 * dy - dx
    xs, ys = [x], [y]
    while x < x2:
        if d < 0:
            d += 2 * dy
        else:
            d += 2 * (dy - dx)
            y += 1
        x += 1
        xs.append(x)
        ys.append(y)
    return xs, ys


dx_pts, dy_pts = dda(1, 2, 11, 7)
bx_pts, by_pts = bresenham(1, 2, 11, 7)
plt.plot(dx_pts, dy_pts, marker="s", label="DDA")
plt.plot(bx_pts, by_pts, marker="o", linestyle="--", label="Bresenham")
plt.title("DDA vs Bresenham")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)
plt.show()
