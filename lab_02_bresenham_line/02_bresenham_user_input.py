import matplotlib.pyplot as plt


def bresenham(x1, y1, x2, y2):
    x, y = x1, y1
    dx = x2 - x1
    dy = y2 - y1
    d_t = 2 * (dy - dx)
    d_s = 2 * dy
    d = 2 * dy - dx
    xs, ys = [x], [y]
    while x < x2:
        if d < 0:
            d += d_s
        else:
            d += d_t
            y += 1
        x += 1
        xs.append(x)
        ys.append(y)
    return xs, ys


x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
xs, ys = bresenham(x1, y1, x2, y2)
plt.plot(xs, ys, marker="o")
plt.title("Bresenham User Input")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
