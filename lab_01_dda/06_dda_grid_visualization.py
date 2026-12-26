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


xs, ys = dda(1, 2, 11, 7)
plt.figure(figsize=(6, 6))
plt.scatter(xs, ys, s=260, marker="s", color="cyan", edgecolor="black")
plt.plot(xs, ys, color="navy", linewidth=1.5)
plt.xticks(range(0, 13))
plt.yticks(range(0, 10))
plt.grid(True, which="both", color="gray", linestyle="--", linewidth=0.7)
plt.gca().set_aspect("equal")
plt.title("DDA Pixel Grid Visualization")
plt.show()
