import turtle as tr
from math import pi
from random import uniform


def is_hit(x, y, r):
    left = -r <= x <= 0 and y >= 0 and (x + r) ** 2 + y ** 2 <= r ** 2
    right = 0 <= x <= r and y <= 0 and (x - r) ** 2 + y ** 2 <= r ** 2
    return left or right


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


r = float(input("Радиус R = "))
n = int(input("Число испытаний (1-10000) = "))

if r <= 0 or not 1 <= n <= 10000:
    print("Ошибка: нужно R > 0 и 1 <= N <= 10000")
else:
    tr.setup(0.8, 0.8)
    tr.update()
    ratio = tr.window_width() / tr.window_height()
    half_x = r * max(ratio, 1)
    half_y = r * max(1 / ratio, 1)
    setup_plot(-half_x, half_x, -half_y, half_y, "Метод Монте-Карло")
    hits = 0
    for _ in range(n):
        x = uniform(-r, r)
        y = uniform(-r, r)
        tr.goto(x, y)
        if is_hit(x, y, r):
            hits += 1
            tr.dot(3, "green")
        else:
            tr.dot(3, "pink")
    area = 4 * r ** 2 * hits / n
    real = pi * r ** 2 / 2
    text = (f"N = {n}, попаданий = {hits}\n"
            f"S (Монте-Карло) = {area:.4f}\n"
            f"S (точная) = {real:.4f}\n"
            f"Оценка = {area / real * 100:.2f}% от точной\n"
            f"Погрешность = {abs(area - real) / real * 100:.2f}%")
    print(text)
    tr.color("black")
    tr.goto(r * 0.1, r * 0.35)
    tr.write(text, font=("Arial", 12, "bold"))
    tr.update()
    tr.done()
