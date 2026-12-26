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


x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
color = input().strip() or "red"
thickness = float(input())
xs, ys = dda(x1, y1, x2, y2)
plt.plot(xs, ys, marker="o", color=color, linewidth=thickness)
plt.title("DDA Custom Color and Thickness")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
