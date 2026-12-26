import matplotlib.pyplot as plt


def int_round(v):
    return int(v + 0.5) if v >= 0 else int(v - 0.5)


def dda_int_round(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    if steps == 0:
        return [x1], [y1]
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = float(x1), float(y1)
    xs, ys = [], []
    for _ in range(int(steps) + 1):
        xs.append(int_round(x))
        ys.append(int_round(y))
        x += x_inc
        y += y_inc
    return xs, ys


xs, ys = dda_int_round(2, 3, 12, 8)
print(list(zip(xs, ys)))
plt.plot(xs, ys, marker="s", color="green")
plt.title("DDA Integer-Only Rounding")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
