import matplotlib.pyplot as plt


def bresenham_neg(x1, y1, x2, y2):
    if x1 > x2:
        x1, y1, x2, y2 = x2, y2, x1, y1
    dx = x2 - x1
    dy = abs(y2 - y1)
    y_step = 1 if y2 >= y1 else -1
    x, y = x1, y1
    d = 2 * dy - dx
    d_s = 2 * dy
    d_t = 2 * (dy - dx)
    xs, ys = [x], [y]
    while x < x2:
        if d < 0:
            d += d_s
        else:
            d += d_t
            y += y_step
        x += 1
        xs.append(x)
        ys.append(y)
    return xs, ys


xs, ys = bresenham_neg(0, 8, 10, 2)
print(list(zip(xs, ys)))
plt.plot(xs, ys, marker="o", color="crimson")
plt.title("Bresenham Negative Slope")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
