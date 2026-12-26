import matplotlib.pyplot as plt


def bresenham_steps(x1, y1, x2, y2):
    x, y = x1, y1
    dx = x2 - x1
    dy = y2 - y1
    d_t = 2 * (dy - dx)
    d_s = 2 * dy
    d = 2 * dy - dx
    xs, ys = [x], [y]
    print(f"x={x}, y={y}, d={d}")
    while x < x2:
        if d < 0:
            d += d_s
        else:
            d += d_t
            y += 1
        x += 1
        xs.append(x)
        ys.append(y)
        print(f"x={x}, y={y}, d={d}")
    return xs, ys


xs, ys = bresenham_steps(0, 0, 8, 5)
plt.plot(xs, ys, marker="o")
plt.title("Bresenham Step Trace")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
