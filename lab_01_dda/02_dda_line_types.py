import matplotlib.pyplot as plt


def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    if steps == 0:
        return [x1], [y1]
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    xs, ys = [], []
    for _ in range(int(steps) + 1):
        xs.append(round(x))
        ys.append(round(y))
        x += x_inc
        y += y_inc
    return xs, ys


cases = [
    ("Horizontal", 1, 2, 10, 2),
    ("Vertical", 3, 1, 3, 10),
    ("Diagonal", 1, 1, 9, 9),
    ("Steep", 2, 1, 5, 10),
    ("Shallow", 1, 2, 10, 5),
]
for label, x1, y1, x2, y2 in cases:
    xs, ys = dda(x1, y1, x2, y2)
    plt.plot(xs, ys, marker="o", label=label)
plt.title("DDA Line Types")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)
plt.show()
