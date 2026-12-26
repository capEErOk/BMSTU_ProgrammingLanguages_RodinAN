import turtle as tr


def ln_series(x, eps=1e-3):
    q = (x - 1) / x
    term = q
    total = term
    count = 1
    while abs(term) >= eps:
        term *= q * count / (count + 1)
        total += term
        count += 1
    return total


def draw_line(x1, y1, x2, y2):
    tr.up()
    tr.goto(x1, y1)
    tr.down()
    tr.goto(x2, y2)
    tr.up()


def setup_plot(x_min, x_max, y_min, y_max, title):
    tr.setup(0.8, 0.8)
    tr.title(title)
    tr.tracer(0, 0)
    pad_x = (x_max - x_min) * 0.1
    pad_y = (y_max - y_min) * 0.15
    tr.setworldcoordinates(x_min - pad_x, y_min - pad_y,
                           x_max + pad_x, y_max + pad_y)
    tr.hideturtle()
    axis_y = min(max(0, y_min), y_max)
    axis_x = min(max(0, x_min), x_max)
    tr.color("black")
    draw_line(x_min, axis_y, x_max + pad_x / 2, axis_y)
    draw_line(axis_x, y_min, axis_x, y_max + pad_y / 3)
    for i in range(11):
        x = x_min + i * (x_max - x_min) / 10
        draw_line(x, axis_y, x, axis_y + pad_y / 10)
        tr.goto(x, axis_y - pad_y / 3)
        tr.write(f"{x:.2f}", align="center")
        y = y_min + i * (y_max - y_min) / 10
        draw_line(axis_x, y, axis_x + pad_x / 10, y)
        tr.goto(axis_x - pad_x / 10, y)
        tr.write(f"{y:.2f}", align="right")
    tr.goto(x_max + pad_x / 2, axis_y + pad_y / 5)
    tr.write("X", font=("Arial", 14, "bold"))
    tr.goto(axis_x + pad_x / 5, y_max + pad_y / 3)
    tr.write("Y", font=("Arial", 14, "bold"))
    tr.goto((x_min + x_max) / 2, y_max + pad_y * 0.6)
    tr.write(title, align="center", font=("Arial", 14, "bold"))


x_beg = float(input("Xbeg (> 0.5) = "))
x_end = float(input("Xend = "))

if not 0.5 < x_beg < x_end:
    print("Ошибка: нужно 0.5 < Xbeg < Xend")
else:
    points = []
    for i in range(501):
        x = x_beg + (x_end - x_beg) * i / 500
        points.append((x, ln_series(x)))
    values = [y for _, y in points]
    setup_plot(x_beg, x_end, min(values), max(values),
               "ln(x), вычисленный через ряд (eps = 0.001)")
    tr.color("blue")
    tr.width(3)
    tr.goto(points[0])
    tr.down()
    for point in points:
        tr.goto(point)
    tr.update()
    tr.done()
