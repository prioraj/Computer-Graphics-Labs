import matplotlib.pyplot as plt


def midpoint_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    x, y = x1, y1
    xs, ys = [x], [y]
    if dy <= dx:
        d = dy - dx / 2
        while x < x2:
            x += 1
            if d < 0:
                d += dy
            else:
                d += dy - dx
                y += 1
            xs.append(x)
            ys.append(y)
    else:
        d = dx - dy / 2
        while y < y2:
            y += 1
            if d < 0:
                d += dx
            else:
                d += dx - dy
                x += 1
            xs.append(x)
            ys.append(y)
    return xs, ys


xs, ys = midpoint_line(1, 1, 5, 12)
print(list(zip(xs, ys)))
plt.plot(xs, ys, marker="o", color="teal")
plt.title("Mid-Point Line (1, 1) to (5, 12)")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
